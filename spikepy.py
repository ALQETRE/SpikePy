from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor

from pybricks.parameters import Axis, Color, Port
from pybricks.tools import wait, StopWatch

from umath import pi, cos, degrees, radians, sqrt


class BatteryException(Exception):
    pass

class Direction:
    FORWARD = 1
    """A positive speed value should make the motor move forward."""

    BACKWARD = -1
    """A positive speed value should make the motor move backward."""

    RIGHT = 1
    LEFT = -1

    CLOCKWISE = 1
    """Rotate clockwise."""

    COUNTERCLOCKWISE = -1
    """Rotate counterclockwise."""


class PidType:
    MOVE = 0
    """Move PID - used for keeping the robot facing forward in a straight line, when using ```move(...)```."""

    TURN = 1
    """Turn PID - used for keeping the robot facing along the arc, when using ```turn(...)```."""

    FOLLOW = 2
    """Follow PID - used for keeping the robot following the target function, when using ```follow(...)```."""

    ALIGN = 3
    """Align PID - used for make the robot facing in the correct direction, when using ```align(...)```."""



class Pid:
    def __init__(self, kp: float, ki: float, kd: float):
        """
        PID controler

        Arguments:
            Kp (float):
                The **proportional** term.
            Ki (float):
                The **integral** term.
            Kd (float):
                The **derivative** term.
        """

        self.kp = kp / 100
        self.ki = ki / 100
        self.kd = kd / 100

        self.max_total_error = 50

        self._last_error = 0
        self._total_error = 0

    def _calc(self, error: float, dt: float) -> float:
        if dt == 0:
            return 0
                
        output = 0
        output += self.kp * error
        output += self.ki * self._total_error
        output += self.kd * (error - self._last_error) / dt

        self._last_error = error
        self._total_error += error * dt

        if abs(self._total_error) > self.max_total_error:
            self._total_error = self.max_total_error * (1 if self._total_error > 0 else -1)

        return output
    
    def _reset(self, error= 0):
        self._last_error = error
        self._total_error = 0

class Wheel:
    def __init__(self, port: Port, rad: int, ratio: float = 1):
        """
        The Wheel class is used to store all
        information about a wheel and to execute moves.

        Arguments:
            port (Port):
                Port the motor is connected into.
            rad (int):
                Radius of the wheel in mm.
            ratio (float, optional):
                The ratio between the motor and the wheel, default is 1.
        """

        self.motor = Motor(port)
        self._port = port

        self._radius = rad
        self.ratio = ratio

        self._circ = 2 * pi * rad
        self._mm_to_deg = 1 / self._circ * 360 # To translate from  mm -> deg

        self._zero_speed = 25
        self._min_speed = 60
        self._max_speed = 1050

        self._speed = 0
        self._dist = 0
        self._last_dist = 0

        self.verbose = False
        self._max_speed_alert = False

        self._dist_reset = 0

    def _run(self, speed):
        speed *= self.ratio * self._mm_to_deg

        if abs(speed) <= self._zero_speed:
            speed = 0
        elif abs(speed) <= self._min_speed:
            speed = self._min_speed * (1 if speed > 0 else -1)
        elif abs(speed) > self._max_speed:
            if self.verbose and not self._max_speed_alert:
                if abs(speed) > self._max_speed + 100:
                    print(f"Max Speed Reached ({speed})")
                self._max_speed_alert = True
            speed = self._max_speed * (1 if speed > 0 else -1)

        self.motor.run(speed)
        self._speed = speed

    def _stop(self):
        self.motor.brake()
        self._max_speed_alert = False

    def _free(self):
        self.motor.stop()
        self._max_speed_alert = False

    def _get_dist(self, angle= None):
        scale = 1
        if angle is not None:
            clamped_angle = radians(min(abs(angle), 90))
            scale = cos(clamped_angle)
        self._dist += (((self.motor.angle() - self._dist_reset) / self._mm_to_deg / self.ratio) - self._last_dist) * scale
        self._last_dist = self._dist

        return self._dist
    
    def _reset(self, no_stop= False):
        if no_stop:
            self._dist_reset = self.motor.angle()
        else:
            self.motor.reset_angle(0)
            self._dist_reset = 0
        self._dist = 0
        self._last_dist = 0
        self._max_speed_alert = False

class Setting:
    def __init__(self, move_acc: float = None, turn_acc: float = None, follow_acc: float = None, move_pid: Pid = None, turn_pid: Pid = None, follow_pid: Pid = None, align_pid: Pid = None, move_bias: float = None, turn_bias: float = None, min_speed: float = None):
        """
        This Settings class can store all configurable values for the robot,
        it is used to calibrate only a part of the code, by applying it with ```Robot.set_setting(...)```.

        Arguments:
            move_acc (float, optional):
                Acceleration used for ```move(...)```.
            turn_acc (float, optional):
                Acceleration used for ```turn(...)```.
            move_pid (Pid, optional):
                Pid used for ```move(...)```.
            turn_pid (Pid, optional):
                Pid used for ```turn(...)```.
            follow_pid (Pid, optional):
                Pid used for ```follow(...)```.
            align_pid (Pid, optional):
                Pid used for ```align(...)```.
            move_bias (float, optional):
                Bias used to stop ```move(...)``` set millimeters before the end to balance absolute overshoting.
            turn_bias (float, optional):
                Bias used to stop ```turn(...)``` set degrees before the end to balance absolute overshoting.
            min_speed (float, optional):
                The minimal speed the robot will slow down to.
        """
        
        
        self.min_speed = min_speed
        self.move_bias = move_bias
        self.turn_bias = turn_bias

        self.move_acc = move_acc
        self.turn_acc = turn_acc
        self.follow_acc = follow_acc

        self.move_pid = move_pid
        self.turn_pid = turn_pid
        self.follow_pid = follow_pid
        self.align_pid = align_pid


class Robot:
    def __init__(self, hub: PrimeHub, left_wheel: Wheel, right_wheel: Wheel, axle_len: int, direction: Direction = Direction.FORWARD, verbose: bool = True, battery_low: int = 7390, battery_high:int = 8500):
        """
        This is the main robot object, used to execute all movements.

        Arguments:
            hub (PrimeHub):
                The hub object.
            left_wheel (Wheel):
                The left wheel of the bot.
            right_wheel (Wheel):
                The right wheel of the bot.
            axle_len (int):
                Distance between the center of wheels in mm.
            direction (Direction, optional):
                The direction the robot considers forward.
            verbose (bool, optional):
                If true the robot will send inforamtion to the pc.
                This is ILLEGAL in most competitions if connected with bluetooth, so turn it off before competing, by default it is `True`.
            battery_low (int, optional):
                Level in mV at which to toggle low level battery warning.
            battery_high (int, optional):
                Level in mV at which to toggle high level battery warning.
                By default it is set 8500mV and the max of the battery is 8400mV.
        """

        self.hub = hub
        self.verbose = verbose

        if verbose:
            print(f"VERBOSE mode is turned on, this is illegal in most competitons!\n")

        self.battery_low = battery_low
        self.battery_high = battery_high # Max of the battery is 8.4V

        self._battery_check()

        self.left_wheel = left_wheel
        self.right_wheel = right_wheel

        self.left_wheel.verbose = self.verbose
        self.right_wheel.verbose = self.verbose

        self.left_wheel.ratio *= -1 * direction # Swap direction for one wheel to drive forwards
        self.right_wheel.ratio *= direction

        self._dir = direction

        self._axle_len = axle_len
        self.WHEEL_ROTATION = axle_len / 2

        self._default_gyro = 0

        self._left_speed = 0
        self._right_speed = 0

        self.min_speed = 50

        self.move_bias = 0
        self.turn_bias = 0

        self.move_acc = 600
        self.turn_acc = 300
        self.follow_acc = 500

        self._last_stop_end = True

        self.move_pid = Pid(3, 1, 3)
        self.turn_pid = Pid(0.5, 0, 0.5)
        self.follow_pid = Pid(0, 0, 0)
        self.align_pid = Pid(5, 5, 1)

    def _battery_check(self):
        battery_voltage = self.hub.battery.voltage()
        if battery_voltage > self.battery_high:
            if self.verbose:
                raise BatteryException(f"HIGH battery! ({battery_voltage}mV)")
            self.hub.light.blink(Color.VIOLET, [400, 200])

        if battery_voltage < self.battery_low:
            if self.verbose:
                raise BatteryException(f"LOW battery! ({battery_voltage}mV)")
            self.hub.light.blink(Color.RED, [400, 200])

    def stop(self):
        """
        Breaks the motors and stops the robot.
        """

        self.left_wheel._stop()
        self.right_wheel._stop()

        self._left_speed = 0
        self._right_speed = 0
        wait(200)

    def free(self):
        """
        Lets the motors spin freely and stops the robot.
        """

        self.left_wheel._free()
        self.right_wheel._free()

        self._left_speed = 0
        self._right_speed = 0
        wait(200)

    def _angle(self, absolute= False):
        angle = self.hub.imu.heading()
        angle -= self._default_gyro

        if not absolute:
            angle = ((angle + 180) % 360) - 180

        wait(3)
        return angle
    
    def _angular_vel(self):
        angular_vel = self.hub.imu.angular_velocity(Axis.Z)
        return angular_vel

    def _linear_acc(self):
        linear_acc = self.hub.imu.acceleration(Axis.Y) * self._dir
        return linear_acc

    def reset_angle(self):
        """
        Resets the gyro to 0°, use when the robot is aligned.
        """
        wait(500)
        self.hub.imu.reset_heading(0)
        self._default_gyro = 0

    def wait_for_button(self, delay_after: int = 200, freq: int = None):
        """
        Waits for any side button to be pressed.

        Arguments:
            delay_after (int, optional):
                Delay in ms that the robot will wait after the press before continuing.
            freq (int, optional):
                If set it will beep at that frequency untill pressed.
        """

        while not self.hub.buttons.pressed():
            wait(50)
            if freq is not None:
                self.hub.speaker.beep(freq, 50)
                wait(30)
        wait(delay_after)

    def set_pid(self, pid_type: PidType, Kp: float = None, Ki: float = None, Kd: float = None):
        """
        Sets any pid inside the robot for more precise movement execution.

        Arguments:
            pid_type (PidType):
                What pid to edit.
            Kp (float, optional):
                The new proportional term, if ```None``` then will be left unchanged.
            Ki (float, optional):
                The new integral term, if ```None``` then will be left unchanged.
            Kd (float, optional):
                The new derivative term, if ```None``` then will be left unchanged.
        """


        if pid_type == PidType.MOVE:
            if not Kp is None:
                self.move_pid.kp = Kp
            if not Ki is None:
                self.move_pid.ki = Ki
            if not Kd is None:
                self.move_pid.kd = Kd
        elif pid_type == PidType.TURN:
            if not Kp is None:
                self.turn_pid.kp = Kp
            if not Ki is None:
                self.turn_pid.ki = Ki
            if not Kd is None:
                self.turn_pid.kd = Kd
        elif pid_type == PidType.FOLLOW:
            if not Kp is None:
                self.follow_pid.kp = Kp
            if not Ki is None:
                self.follow_pid.ki = Ki
            if not Kd is None:
                self.follow_pid.kd = Kd
        elif pid_type == PidType.ALIGN:
            if not Kp is None:
                self.align_pid.kp = Kp
            if not Ki is None:
                self.align_pid.ki = Ki
            if not Kd is None:
                self.align_pid.kd = Kd

        # TODO: Add support for more types of pids

    def set_settings(self, setting : Setting):
        """
        Applies all settings stored in the ```Setting()``` class.

        Arguments:
            setting (Setting):
                The setting object.
        """

        if not setting.min_speed is None:
            self.min_speed = setting.min_speed
        if not setting.move_bias is None:
            self.move_bias = setting.move_bias
        if not setting.turn_bias is None:
            self.turn_bias = setting.turn_bias

        if not setting.move_acc is None:
            self.move_acc = setting.move_acc
        if not setting.turn_acc is None:
            self.turn_acc = setting.turn_acc
        if not setting.follow_acc is None:
            self.follow_acc = setting.follow_acc

        if not setting.move_pid is None:
            self.move_pid = setting.move_pid
        if not setting.turn_pid is None:
            self.turn_pid = setting.turn_pid
        if not setting.follow_pid is None:
            self.follow_pid = setting.follow_pid
        if not setting.align_pid is None:
            self.align_pid = setting.align_pid

    def _get_dist(self, angle: int = None):
        left_dist = self.left_wheel._get_dist(angle)
        right_dist = self.right_wheel._get_dist(angle)
        wait(3)

        return (left_dist + right_dist) / 2
    
    def _reset_dist(self, no_stop= False):
        self.left_wheel._reset(no_stop)
        self.right_wheel._reset(no_stop)

    def _acc_combine(self, left: float, right: float) -> float:
        return max(abs(left), abs(right)) # TODO: Try avg
    
    def _calc_t_from_acc(self, left_diff: int, right_diff: int, acc: int):
        t_left = abs(left_diff) / acc
        t_right = abs(right_diff) / acc

        t = self._acc_combine(t_left, t_right)
        
        return t

    def _acceleration(self, left_speed: int, right_speed: int, acc: int, dt: float):
        left_diff = left_speed - self._left_speed
        right_diff = right_speed - self._right_speed

        t = self._calc_t_from_acc(left_diff, right_diff, acc)
        if t == 0:
            self._left_speed = left_speed
            self._right_speed = right_speed
            return 0

        left_acc = left_diff / t
        right_acc = right_diff / t


        self._left_speed += left_acc * dt
        self._right_speed += right_acc * dt

        accelerating = True

        if left_diff > 0 and self._left_speed > left_speed:
            self._left_speed = left_speed
            accelerating = False
        elif left_diff < 0 and self._left_speed < left_speed:
            self._left_speed = left_speed
            accelerating = False

        if right_diff > 0 and self._right_speed > right_speed:
            self._right_speed = right_speed
            accelerating = False
        elif right_diff < 0 and self._right_speed < right_speed:
            self._right_speed = right_speed
            accelerating = False

        return (acc if accelerating else 0) * (1 if (left_diff + right_diff) > 0 else -1)

    def _speed_scale(self, error: float) -> float:
        clamped_angle = radians(min(abs(error) * 2, 90))
        scale = cos(clamped_angle)
        return scale

    def get_dist_to_target_from_angle(self, angle_to_target):
        return (angle_to_target / 180) * pi * self._big_rad



    def move(self, speed: int, dist: int, stop_end: bool = True, one_time_pid: Pid = None, one_time_acc: float = None, one_time_min_speed: int = None, verbose: bool = None):
        """
        Moves the robot in a straight line for a set distance in mm with a max speed and acceleration.

        Arguments:
            speed (int):
                The max speed of the movement in mm/s.
            dist (int):
                The distance to travel in mm, negative means backward.
            stop_end (bool, optional):
                If ```True``` the robot will slow down and stop at the end.
            one_time_pid (Pid, optional):
                It will use the given ```Pid()``` as the curent move_pid and then revert back.
            one_time_acc (float, optional):
                It will use the given acceleration as the curent move_acc and then revert back.
            one_time_min_speed (int, optional):
                It will use the given speed as the curent min_speed and then revert back.
            verbose (bool, optional):
                Used to owerwrite verbose mode to ```False``` for a single move.
        """
        
        old_pid = self.move_pid
        if not one_time_pid is None:
            self.move_pid = one_time_pid

        old_acc = self.move_acc
        if not one_time_acc is None:
            self.move_acc = one_time_acc

        old_min_speed = self.min_speed
        if not one_time_min_speed is None:
            self.min_speed = one_time_min_speed

        old_verbose = self.verbose
        if not verbose is None and not verbose:
            self.verbose = verbose
            self.left_wheel.verbose = verbose
            self.right_wheel.verbose = verbose

        true_dist = abs(dist) - self.move_bias
        self.dist_traveled = 0
        dist_to_target = true_dist


        self._speed = speed * (1 if dist > 0 else -1)
        self._stop_end = stop_end


        self.move_pid._reset(-self._angle())
        self._reset_dist(not self._last_stop_end)

        if not self._last_stop_end:
            avg = (self._left_speed + self._right_speed) / 2
            self._left_speed = avg
            self._right_speed = avg

        i = 1
        stopwatch = StopWatch()

        while dist_to_target > 0:
            dt = stopwatch.time() / 1000 / i
            i += 1

            self.move_loop(dist_to_target, dt, self.move_pid, self.move_acc)

            dist_to_target = true_dist - abs(self.dist_traveled)

        if self._stop_end:
            self.stop()

        self._last_stop_end = self._stop_end
        
        self.move_pid = old_pid
        self.move_acc = old_acc
        self.min_speed = old_min_speed

        self.verbose = old_verbose
        self.left_wheel.verbose = old_verbose
        self.right_wheel.verbose = old_verbose

    def move_loop(self, dist_to_target, dt, pid, acc):
        self._acceleration(self._speed, self._speed, acc, dt)

        angle = self._angle()
        correction = pid._calc(-angle, dt) * self._axle_len / 2

        # print(f"Angle: {angle}")
        # print(f"Correction: {correction}")
        # print(f"Speed scale: {self._speed_scale(-angle)}")
        # print(f"Left Speed (no correction): {self._left_speed}")
        # print(f"Right Speed (no correction): {self._right_speed}")

        speed_scale = self._speed_scale(-angle)

        left_speed = (self._left_speed * speed_scale) + correction
        right_speed = (self._right_speed * speed_scale) - correction

        # print(f"Left Speed: {left_speed}")
        # print(f"Right Speed: {right_speed}")

        wait(3)

        self.left_wheel._run(left_speed)
        self.right_wheel._run(right_speed)

        self.dist_traveled = self._get_dist(angle)

        # print(f"Distance: {dist_traveled}")

        if self._stop_end:
            t_to_stop = self._calc_t_from_acc(self._speed, self._speed, acc)
            dist_to_stop = abs(self._speed * t_to_stop) / 2

            self._speed = sqrt(2 * acc * min(dist_to_target, dist_to_stop)) * (1 if self._speed > 0 else -1)

            





    def turn(self, speed: int, angle: int, radius: int = 0, direction: Direction = Direction.FORWARD, stop_end: bool = True, one_time_pid: Pid = None, one_time_acc:int = None, one_time_min_speed: int = None, verbose: bool = None):
        """
        Turns the robot along an arc with a set angle in degrees (°) and radius in mm with a max speed and acceleration.

        Arguments:
            speed (int):
                The max speed of the movement in mm/s.
            angle (int):
                The angle to travel in degrees (°).
            radius (int, optional):
                The radius of the arc to travel on in mm.
            direction (Direction, optional):
                The direction to travel in (FORWARD/BACKWARD)
            stop_end (bool, optional):
                If ```True``` the robot will slow down and stop at the end.
            one_time_pid (Pid, optional):
                It will use the given ```Pid()``` as the curent turn_pid and then revert back.
            one_time_acc (float, optional):
                It will use the given acceleration as the curent turn_acc and then revert back.
            one_time_min_speed (int, optional):
                It will use the given speed as the curent min_speed and then revert back.
            verbose (bool, optional):
                Used to owerwrite verbose mode to ```False``` for a single move.
        """
        
        old_pid = self.turn_pid
        if not one_time_pid is None:
            self.turn_pid = one_time_pid

        old_acc = self.turn_acc
        if not one_time_acc is None:
            self.turn_acc = one_time_acc

        old_min_speed = self.min_speed
        if not one_time_min_speed is None:
            self.min_speed = one_time_min_speed

        old_verbose = self.verbose
        if not verbose is None and not verbose:
            self.verbose = verbose
            self.left_wheel.verbose = verbose
            self.right_wheel.verbose = verbose

        true_angle = abs(angle) - self.turn_bias
        self.angle_traveled = 0

        self._stop_end = stop_end
        self._direction = direction
        self._turn_angle = angle

        small_rad = radius - (self._axle_len / 2)
        self._big_rad = radius + (self._axle_len / 2)
        self._turn_ratio = small_rad / self._big_rad

        if radius < 0:
            raise ValueError("Radius is negative, for going backwards use direction.")

        if angle * direction > 0:
            self._org_left_speed = speed * direction
            self._org_right_speed = speed * self._turn_ratio * direction
        else:
            self._org_left_speed = speed * self._turn_ratio * direction
            self._org_right_speed = speed * direction

        dist_to_target = self.get_dist_to_target_from_angle(true_angle)

        
        self.turn_pid._reset(-self._angle(absolute= True))
        self._reset_dist(not self._last_stop_end)

        i = 1
        stopwatch = StopWatch()

        while dist_to_target > 0:
            dt = stopwatch.time() / 1000 / i
            i += 1

            self.turn_loop(dist_to_target, dt, self.turn_pid, self.turn_acc)

            dist_to_target = self.get_dist_to_target_from_angle(true_angle - abs(self.angle_traveled))


        if self._stop_end:
            self.stop()
        else:
            self._left_speed = speed * (radius / self._big_rad)
            self._right_speed = speed * (radius / self._big_rad)

        self._last_stop_end = stop_end
        
        self.turn_pid = old_pid
        self.turn_acc = old_acc
        self.min_speed = old_min_speed

        self.verbose = old_verbose
        self.left_wheel.verbose = old_verbose
        self.right_wheel.verbose = old_verbose

        self._default_gyro += angle

    def turn_loop(self, dist_to_target, dt, pid, acc):
        self._acceleration(self._org_left_speed, self._org_right_speed, acc, dt)

        self.angle_traveled = self._angle(absolute= True)

        angle_calculated = None
        if self._turn_angle * self._direction > 0:
            angle_calculated = abs((self.left_wheel._get_dist() * 180)/(pi * self._big_rad)) * (1 if self._turn_angle > 0 else -1)
        else:
            angle_calculated = abs((self.right_wheel._get_dist() * 180)/(pi * self._big_rad)) * (1 if self._turn_angle > 0 else -1)

        wait(10)

        error = angle_calculated - self.angle_traveled
        correction = pid._calc(error, dt) * self._axle_len / 2

        left_speed = self._left_speed + correction
        right_speed = self._right_speed - correction


        self.left_wheel._run(left_speed)
        self.right_wheel._run(right_speed)

        self.angle_traveled = self._angle(absolute= True)

        if self._stop_end:
            t_to_stop = self._calc_t_from_acc(self._org_left_speed, self._org_right_speed, acc)
            dist_to_stop = (abs(self._acc_combine(self._org_left_speed, self._org_right_speed)) * t_to_stop) / 2

            speed = sqrt(2 * acc * min(dist_to_target, dist_to_stop))
            
            if self._turn_angle * self._direction > 0:
                self._org_left_speed = speed * self._direction
                self._org_right_speed = speed * self._turn_ratio * self._direction
            else:
                self._org_left_speed = speed * self._turn_ratio * self._direction
                self._org_right_speed = speed * self._direction




    def align(self, deviation: float = 1, one_time_pid: Pid = None, verbose: bool = None):
        """
        Aligns the robot to the intendet heading +- deviation.

        Arguments:
            deviation (float, optional):
                Sets the max deviation to reach before ending, default is +- 1°.
            one_time_pid (Pid, optional):
                It will use the given ```Pid()``` as the curent align_pid and then revert back.
            verbose (bool, optional):
                Used to owerwrite verbose mode to ```False``` for a single move.
        """


        old_pid = self.align_pid
        if not one_time_pid is None:
            self.align_pid = one_time_pid

        old_verbose = self.verbose
        if not verbose is None and not verbose:
            self.verbose = verbose
            self.left_wheel.verbose = verbose
            self.right_wheel.verbose = verbose
            
        self.align_pid._reset(-self._angle())

        angle = self._angle()


        self._reset_dist()

        i = 1
        stopwatch = StopWatch()

        while abs(angle) > deviation:

            dt = stopwatch.time() / 1000 / i
            i += 1

            angle = self._angle()
            correction = self.align_pid._calc(-angle, dt) * self._axle_len / 2

            # print(f"Angle: {angle}")
            # print(f"Correction: {correction}")
            # print(f"Speed scale: {self._speed_scale(-angle)}")

            left_speed = correction
            right_speed = -correction

            self.left_wheel._run(left_speed)
            self.right_wheel._run(right_speed)


        self.stop()

        self.align_pid = old_pid

        self.verbose = old_verbose
        self.left_wheel.verbose = old_verbose
        self.right_wheel.verbose = old_verbose

    def follow(self, speed: int, dist: int, follow_func: function, follow_func_args: list = [],  stop_end: bool = True, one_time_pid: Pid = None, one_time_acc: float = None, one_time_min_speed: int = None, verbose: bool = None):
        """
        Moves the robot based of the output of follow_func for a set distance in mm with a max speed and acceleration.

        Arguments:
            speed (int):
                The max speed of the movement in mm/s.
            dist (int):
                The distance to travel in mm, negative means backward.
            follow_func (function):
                A function that is ran each frame and used as error for pid, the robot will try to make it 0.
            follow_func_args: (list, optional).
                List of positional arguments passed into follow_func.
            stop_end (bool, optional):
                If ```True``` the robot will slow down and stop at the end.
            one_time_pid (Pid, optional):
                It will use the given ```Pid()``` as the curent follow_pid and then revert back.
            one_time_acc (float, optional):
                It will use the given acceleration as the curent follow_acc and then revert back.
            one_time_min_speed (int, optional):
                It will use the given speed as the curent min_speed and then revert back.
            verbose (bool, optional):
                Used to owerwrite verbose mode to ```False``` for a single move.
        """
        
        old_pid = self.follow_pid
        if not one_time_pid is None:
            self.follow_pid = one_time_pid

        old_acc = self.follow_acc
        if not one_time_acc is None:
            self.follow_acc = one_time_acc

        old_min_speed = self.min_speed
        if not one_time_min_speed is None:
            self.min_speed = one_time_min_speed

        old_verbose = self.verbose
        if not verbose is None and not verbose:
            self.verbose = verbose
            self.left_wheel.verbose = verbose
            self.right_wheel.verbose = verbose

        true_dist = abs(dist) - self.move_bias
        dist_to_target = true_dist
        self.dist_traveled = 0

        self._speed = speed * (1 if dist > 0 else -1)
        self._stop_end = stop_end

        self._follow_func = follow_func
        self._follow_func_args = follow_func_args


        self.follow_pid._reset(follow_func(*follow_func_args))
        self._reset_dist(not self._last_stop_end)

        if not self._last_stop_end:
            avg = (self._left_speed + self._right_speed) / 2
            self._left_speed = avg
            self._right_speed = avg

        i = 1
        stopwatch = StopWatch()

        while dist_to_target > 0:
            dt = stopwatch.time() / 1000 / i
            i += 1

            self.follow_loop(dist_to_target, dt, self.follow_pid, self.follow_acc)

            dist_to_target = true_dist - abs(self.dist_traveled)
            

        if stop_end:
            self.stop()
        self._last_stop_end = stop_end
        
        self.follow_pid = old_pid
        self.follow_acc = old_acc
        self.min_speed = old_min_speed

        self.verbose = old_verbose
        self.left_wheel.verbose = old_verbose
        self.right_wheel.verbose = old_verbose

    def follow_loop(self, dist_to_target, dt, pid, acc):
        self._acceleration(self._speed, self._speed, self.move_acc, dt)
        
        correction = self.move_pid._calc(self._follow_func(*self._follow_func_args), dt) * self._axle_len / 2

        # print(f"Angle: {angle}")
        # print(f"Correction: {correction}")
        # print(f"Speed scale: {self._speed_scale(-angle)}")
        # print(f"Left Speed (no correction): {self._left_speed}")
        # print(f"Right Speed (no correction): {self._right_speed}")

        speed_scale = self._speed_scale(self._follow_func(*self._follow_func_args))

        left_speed = (self._left_speed * speed_scale) + correction
        right_speed = (self._right_speed * speed_scale) - correction

        # print(f"Left Speed: {left_speed}")
        # print(f"Right Speed: {right_speed}")

        # left_speed, right_speed = self._slip_correction(left_speed, right_speed, current_acc, dt)

        wait(3)

        self.left_wheel._run(left_speed)
        self.right_wheel._run(right_speed)

        self.dist_traveled = self._get_dist()

        # print(f"Distance: {dist_traveled}")

        if self._stop_end:
            t_to_stop = self._calc_t_from_acc(self.min_speed - self._left_speed, self.min_speed - self._right_speed, self.move_acc)
            dist_to_stop = (abs(self._acc_combine(self._left_speed, self._right_speed)) * t_to_stop) / 2

            self._speed = sqrt(2 * acc * min(dist_to_target, dist_to_stop)) * (1 if self._speed > 0 else -1)



    def until(self, speed: int, loop: function, stop_func: function, pid: Pid, acc: float, stop_func_args: list = [], radius: int = 0, direction: Direction = Direction.CLOCKWISE, follow_func: function = None, follow_func_args: list = [], stop_end: bool = True, one_time_min_speed: int = None, verbose: bool = None):
        """
        Repeats the loop function until the return value of stop_func <= 0.

        Arguments:
            speed (int):
                The max speed of the movement in mm/s.
            loop (function):
                Function to repeat, takes always these arguments dist_to_target, dt, pid, acc.
            stop_function (function):
                Function that is ran every cycle and return a dist_to_target. 
            pid (Pid):
                Pid to pass into the loop function.
            acc (float):
                Acc to pass into the loop function.
            stop_func_args (list, optional):
                List of argumkents to pass into the loop function.
            radius (int, optional):
                The radius of the arc to travel on in mm.
            direction (Direction, optional):
                The direction to travel in a turn (FORWARD/BACKWARD)
            follow_func (function, optional):
                A function that is ran each frame and used as error for pid, the robot will try to make it 0.
            follow_func_args: (list, optional).
                List of positional arguments passed into follow_func.
            stop_end (bool, optional):
                If ```True``` the robot will slow down and stop at the end.
            one_time_min_speed (int, optional):
                It will use the given speed as the curent min_speed and then revert back.
            verbose (bool, optional):
                Used to owerwrite verbose mode to ```False``` for a single move.
        """
        

        old_min_speed = self.min_speed
        if not one_time_min_speed is None:
            self.min_speed = one_time_min_speed

        old_verbose = self.verbose
        if not verbose is None and not verbose:
            self.verbose = verbose
            self.left_wheel.verbose = verbose
            self.right_wheel.verbose = verbose


        # General settings:
        self._speed = speed
        self._stop_end = stop_end
        self.dist_traveled = 0
        self.angle_traveled = 0


        # Turn settings:
        self._direction = direction
        self._turn_angle = 1

        small_rad = radius - (self._axle_len / 2)
        self._big_rad = radius + (self._axle_len / 2)
        self._turn_ratio = small_rad / self._big_rad

        if radius < 0:
            raise ValueError("Radius is negative, for going backwards use direction.")

        if direction > 0:
            self._org_left_speed = speed * direction
            self._org_right_speed = speed * self._turn_ratio * direction
        else:
            self._org_left_speed = speed * self._turn_ratio * direction
            self._org_right_speed = speed * direction

        # Follow settings:
        self._follow_func = follow_func
        self._follow_func_args = follow_func_args
        

        dist_to_target = stop_func(self, *stop_func_args)


        pid._reset(-self._angle())
        self._reset_dist(not self._last_stop_end)

        if not self._last_stop_end:
            avg = (self._left_speed + self._right_speed) / 2
            self._left_speed = avg
            self._right_speed = avg

        i = 1
        stopwatch = StopWatch()

        while dist_to_target > 0:
            dt = stopwatch.time() / 1000 / i
            i += 1

            loop(dist_to_target, dt, pid, acc)

            dist_to_target = dist_to_target = stop_func(self, *stop_func_args)

        if self._stop_end:
            self.stop()

        self._last_stop_end = self._stop_end
        
        self.min_speed = old_min_speed

        self.verbose = old_verbose
        self.left_wheel.verbose = old_verbose
        self.right_wheel.verbose = old_verbose



class Actuator:
    def __init__(self, port: Port, ratio: float = 1, range: float = 0, current_angle: float = 0):
        """
        Actuators are used for controling other motors than wheels.
        They allow you to move in a given range or indefinetly at a set speed.

        Arguments:
            port (Port):
                Port the motor is connected into.
            ratio (float, optional):
                The ratio between the motor and the moving part, default is 1, negative is backward.
            range (float, optional):
                The range in °, in which the moving part will operate in.
            current_angle (float, optional).
                The current angle of the moving part, at the time of initilazation,
                relative to the 0% value, default is 0°.
        """
        self.motor = Motor(port)
        self._port = port

        self._ratio = ratio
        self._range = range
        self.current_angle = current_angle

        self._total_range = ((self._range // 360) + 1) * 360
        self._opp_center = ((range / 2) + 180) % self._total_range

        self._zero_speed = 25
        self.min_speed = 60
        self.max_speed = 1050

    def actuate(self, speed: int, travel: float, wait: bool = True):
        """
        Moves the connected moving part in a range to an %.
        100% means it will be at the end of the range and 0% means it will be at 0°.

        Arguments:
            speed (int):
                The max speed of the movement in °/s.
            travel (float):
                The absolute % to travel to.
            wait (bool, optional):
                If `True` the code waits for the movement to finish, default is `True`.
        """

        desired_angle = (self._range * travel) / 100
        angle_diff = desired_angle - self.current_angle
        self.current_angle = desired_angle

        speed *= abs(self._ratio)
        if abs(speed) <= self._zero_speed:
            speed = 0
        elif abs(speed) <= self.min_speed:
            speed = self.min_speed * (1 if speed > 0 else -1)
        elif abs(speed) > self.max_speed:
            # print(f"Max Speed Reached ({speed})")
            speed = self.max_speed * (1 if speed > 0 else -1)

        self.motor.run_angle(speed, angle_diff*self._ratio, wait= wait)

    def rotate(self, speed: int, angle: float, wait: bool = True):
        """
        Rotates the actuator at a set speed for an angle.

        Arguments:
            speed (int):
                The max speed of the movement in °/s.
            angle (float):
                Angle by which to rotate. Can be negative.
            wait (bool, optional):
                If `True` the code waits for the movement to finish, default is `True`.
        """


        speed *= abs(self._ratio)

        if abs(speed) <= self._zero_speed:
            speed = 0
        elif abs(speed) <= self.min_speed:
            speed = self.min_speed * (1 if speed > 0 else -1)
        elif abs(speed) > self.max_speed:
            # print(f"Max Speed Reached ({speed})")
            speed = self.max_speed * (1 if speed > 0 else -1)

        self.motor.run_angle(speed, angle*self._ratio, wait= wait)

        angle_change = angle * (1 if speed > 0 else -1)
        angle_change %= self._total_range
        if angle_change > self._opp_center:
            angle_change -= self._total_range
        self.current_angle += angle_change

    def set_actuator(self, ratio: float = None, range: float = None, current_angle: float = None):
        """
        Sets the actuator parameters. If set to `None` it will remain unchanged.

        Arguments:
            ratio (float, optional):
                The ratio between the motor and the moving part, default is 1.
            range (float, optional):
                The range in °, in which the moving part will operate in.
            current_angle (float, optional).
                The current angle of the moving part, at the time of initilazation,
                relative to the 0% value, default is 0°.
        """

        if not ratio is None:
            self._ratio = ratio
        if not range is None:
            self._range = range
        if not current_angle is None:
            self.current_angle = current_angle

        self._total_range = ((self._range // 360) + 1) * 360
        self._opp_center = ((range / 2) + 180) % self._total_range
