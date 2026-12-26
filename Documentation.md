# About SpikePy:
SpikePy is a robotics library made for PyBricks with the SPIKE Prime hub, adding simple, precise, fast, reliable, and customizable movement for two-wheeled systems. It achieves this by using the onboard sensors in the hub and calculating corrections in real time for the best results.

# Installation:
First download the files from github, then place the downloaded ```spikepy.py``` into your project folder. Open the folder with VSCode, in the extension tab search "Pybricks Runner" and install if you haven't already. Then open the terminal and do ```pip install pybricksdev```. Now you can import everything in your ```main.py``` by doing ```from spikepy import *``` then just connect the hub with pybricks runner and make sure to always run the code when you have your ```main.py``` file open.

### Simplification:

1. Download ```spikepy.py``` and place it into your project.
2. Download "Pybricks Runner" extension in vscode.
3. Run ```pip install pybricksdev``` in your terminal.
4. In your ```main.py``` do ```from spikepy import *```.
5. Connect to the hub and run using the "Pybricks Runner".


# Code:

## class Robot:

This is the main robot object, used to execute all movements.

```python
    class Robot(
        hub: PrimeHub,
        left_wheel: Wheel,
        right_wheel: Wheel,
        axle_len: int,
        direction: Direction = Direction.FORWARD,
        verbose: bool = True,
        battery_low: int = 7380,
        battery_high:int = 8500
    )
```

| Name | Type | Desc |
| -- | -- | -- |
| hub | PrimeHub | The hub object. |
| left_wheel | Wheel | The left wheel of the bot. |
| right_wheel | Wheel | The right wheel of the bot. |
| axel_len | int | Distance between the center of wheels in mm. |
| **-Optional-** |
| direction | Direction | The direction the robot considers forward. |
| verbose | bool | If true the robot will send inforamtion to the pc. This is ILLEGAL in most competitions if connected with bluetooth, so turn it off before competing, by default it is `True`. |
| battery_low | int | Level in mV at which to toggle low level battery warning. |
| battery_high | int | Level in mV at which to toggle high level battery warning. By default it is set 8500mV and the max of the battery is 8400mV. |

## Methods:

### move()

Moves the robot in a straight line for a set distance in mm with a max speed and acceleration.

```python
    def move(
        speed: int,
        dist: int,
        stop_end: bool = True,
        one_time_pid: Pid = None,
        one_time_acc: float = None,
        one_time_min_speed: int = None,
        verbose: bool = None
    )
```

| Name | Type | Desc |
| -- | -- | -- |
| speed | int | The max speed of the movement in mm/s. |
| dist | int | The distance to travel in mm, negative means backward. |
| **-Optional-** |
| stop_end | bool | If ```True``` the robot will slow down and stop at the end. |
| one_time_pid | Pid | It will use the given ```Pid()``` as the curent move_pid and then revert back. |
| one_time_acc | float | It will use the given acceleration as the curent move_acc and then revert back. |
| one_time_min_speed | int | It will use the given speed as the curent min_speed and then revert back. |
| verbose | bool | Used to owerwrite verbose mode to ```False``` for a single move. |

---

### turn()

Turns the robot along an arc with a set angle in degrees (°) and radius in mm with a max speed and acceleration.

```python
    def turn(
        speed: int,
        angle: int,
        radius: int = 0,
        direction: Direction = Direction.FORWARD,
        stop_end: bool = True,
        one_time_pid: Pid = None,
        one_time_acc: float = None,
        one_time_min_speed: int = None,
        verbose: bool = None
    )
```

| Name | Type | Desc |
| -- | -- | -- |
| speed | int | The max speed of the movement in mm/s. |
| angle | int | The angle to travel in degrees (°). |
| **-Optional-** |
| radius | int | The radius of the arc to travel on in mm. |
| direction | Direction | The direction to travel in (FORWARD/BACKWARD) |
| stop_end | bool | If ```True``` the robot will slow down and stop at the end. |
| one_time_pid | Pid | It will use the given ```Pid()``` as the curent turn_pid and then revert back. |
| one_time_acc | float | It will use the given acceleration as the curent turn_acc and then revert back. |
| one_time_min_speed | int | It will use the given speed as the curent min_speed and then revert back. |
| verbose | bool | Used to owerwrite verbose mode to ```False``` for a single move. |

---

### aign()

Aligns the robot to the intendet heading +- deviation.

```python
    def align(
        deviation: float = 1,
        one_time_pid: Pid = None,
        verbose: bool = None
    )
```
| Name | Type | Desc |
| -- | -- | -- |
| **-Optional-** |
| deviation | float | Sets the max deviation to reach before ending, default is +- 1°. |
| one_time_pid | Pid | It will use the given ```Pid()``` as the curent align_pid and then revert back. |
| verbose | bool | Used to owerwrite verbose mode to ```False``` for a single move. |

---

### follow()

Moves the robot in a straight line for a set distance in mm with a max speed and acceleration.

```python
    def follow(
        speed: int,
        dist: int,
        follow_func: function,
        follow_func_args: list = [],
        stop_end: bool = True,
        one_time_pid: Pid = None,
        one_time_acc: float = None,
        one_time_min_speed: int = None,
        verbose: bool = None
    )
```

| Name | Type | Desc |
| -- | -- | -- |
| speed | int | The max speed of the movement in mm/s. |
| dist | int | The distance to travel in mm, negative means backward. |
| follow_func | function | A function that is ran each frame and used as error for pid, the robot will try to make it 0. |
| **-Optional-** |
| follow_func_args | list | List of positional arguments passed into follow_func. |
| stop_end | bool | If ```True``` the robot will slow down and stop at the end. |
| one_time_pid | Pid | It will use the given ```Pid()``` as the curent move_pid and then revert back. |
| one_time_acc | float | It will use the given acceleration as the curent move_acc and then revert back. |
| one_time_min_speed | int | It will use the given speed as the curent min_speed and then revert back. |
| verbose | bool | Used to owerwrite verbose mode to ```False``` for a single move. |

---

### until()

Repeats the loop function until the return value of stop_func <= 0.

```python
    def until(
        speed: int,
        loop: function,
        stop_func: function,
        pid: Pid,
        acc: float,
        stop_func_args: list = [],
        radius: int = 0,
        direction: Direction = Direction.CLOCKWISE,
        follow_func: function = None,
        follow_func_args: list = [],
        stop_end: bool = True,
        one_time_min_speed: int = None,
        verbose: bool = None
    )
```

| Name | Type | Desc |
| -- | -- | -- |
| speed | int | The max speed of the movement in mm/s. |
| loop | function | Function to repeat, takes always these arguments dist_to_target, dt, pid, acc. |
| stop_function | function | Function that is ran every cycle and return a dist_to_target. |
| pid | Pid | Pid to pass into the loop function. |
| acc | float | Acc to pass into the loop function. |
| **-Optional-** |
| stop_func_args | list | List of argumkents to pass into the loop function. |
| radius | int | The radius of the arc to travel on in mm. |
| direction | Direction | The direction to travel in a turn (FORWARD/BACKWARD) |
| follow_func | function | A function that is ran each frame and used as error for pid, the robot will try to make it 0. |
| follow_func_args | list | List of positional arguments passed into follow_func. |
| stop_end | bool | If ```True``` the robot will slow down and stop at the end. |
| one_time_min_speed | int | It will use the given speed as the curent min_speed and then revert back. |
| verbose | bool | Used to owerwrite verbose mode to ```False``` for a single move. |

---

### reset_angle()

Resets the gyro to 0°, use when the robot is aligned.

```python
    def reset_angle()
```

---

### set_setting()

Applies all settings stored in the ```Setting()``` class.

```python
    def set_settings(setting : Setting)
```
| Name | Type | Desc |
| -- | -- | -- |
| setting | Setting | The setting object. |

---

### set_pid()

Sets any pid inside the robot for more precise movement execution.

```python
    def set_pid(
        pid_type: PidType,
        Kp: float = None,
        Ki: float = None,
        Kd: float = None
    )
```

| Name | Type | Desc |
| -- | -- | -- |
| pid_type | PidType | Type of pid to set. |
| **-Optional-** |
| Kp | float | The kp component, if ```None``` it will be unchanged. |
| Ki | float | The ki component, if ```None``` it will be unchanged. |
| Kd | float | The kd component, if ```None``` it will be unchanged. |

---

### stop()

Breaks the motors and stops the robot.

```python
    def stop()
```

---

### free()

Lets the motors spin freely and stops the robot.

```python
    def free()
```

---

### wait_for_button()

Waits for any side button to be pressed.

```python
    def wait_for_button(
        delay_after: int = 200,
        freq: int = None
    )
```

| Name | Type | Desc |
| -- | -- | -- |
| **-Optional-** |
| delay_after | int | Delay in ms that the robot will wait after the press before continuing. |
| freq | int | If set it will beep at that frequency untill pressed. |

---

## Attributes:


### hub: PrimeHub

The hub object.

---

### verbose: bool

If true the robot will send inforamtion to the pc. This is ILLEGAL in most competitions if connected with bluetooth, so turn it off before competing, by default it is `True`.

---

### left_wheel: Wheel

The left wheel object.

---

### right_wheel: Wheel

The right wheel object.

---

### min_speed: int

Sets to which point will the robot decelerate to.

---

### move_bias: int

The distance the robot will stop early to account for absolute wheel slip, in mm.

---

### turn_bias: int

The angle the robot will stop early to account for absolute slip, in degrees (°)

---

### move_acc: int

Acceleration used for ```move()```

---

### turn_acc: int

Acceleration used for ```turn()```

---

### follow_acc: int

Acceleration used for ```follow()```

---

### move_pid: Pid

The pid object used for ```move()```, Default is ```Pid(3, 1, 3)```.

---

### turn_pid: Pid

The pid object used for ```turn()```, Default is ```Pid(0.5, 0, 0.5)```.

---

### follow_pid: Pid

The pid object used for ```follow()```, Default is ```Pid(0, 0, 0)```.

---

### align_pid: Pid

The pid object used for ```align()```, Default is ```Pid(5, 5, 1)```.

---

### battery_low: int

Level in mV at which to toggle low level battery warning.

---

### battery_high: int

Level in mV at which to toggle high level battery warning. By default it is set 8500mV and the max of the battery is 8400mV.

---

## Constants:

### WHEEL_ROTATION: float

The distance between a wheel and the center of the robot in mm, use this as the radius in a turn for rotation around one wheel.

---

## class Wheel:

The Wheel class is used to store all the information about a wheel and to execute moves.

```python
class Wheel(
    port: Port,
    rad: int,
    ratio: float = 1)
```

| Name | Type | Desc |
| -- | -- | -- |
| port | Port | Port the motor is connected into. |
| rad | int | Radius of the wheel in mm. |
| **-Optional-** |
| ratio | float | The ratio between the motor and the wheel. |

## class Pid:

Pid objects are passed to the robot to be used to accurately calculate the correction from gyro deviation.

```python
    class Pid(
        kp: float,
        ki: float,
        kd: float
    )
```

---

## enum PidType:

```PidType.MOVE``` - used for keeping the robot facing forward in a straight line, when using ```move(...)```.

```PidType.TURN``` - used for keeping the robot facing along the arc, when using ```turn(...)```.

```PidType.FOLLOW``` - used for keeping the robot following the target function, when using ```follow(...)```.

```PidType.ALIGN``` - used for make the robot facing in the correct direction, when using ```align(...)```.

---

## enum Direction:

```Direction.FORWARD``` - A positive speed value should make the motor move forward.

```Direction.BACKWARD``` - A positive speed value should make the motor move backward.

```Direction.RIGHT```

```Direction.LEFT```

```Direction.CLOCKWISE``` - A positive speed value should make the motor move clockwise.

```Direction.COUNTERCLOCKWISE``` - A positive speed value should make the motor move counterclockwise.

---

## class Setting:

This Settings class can store all configurable values for the robot, it is used to calibrate only a part of the code, by applying it with ```Robot.set_setting(...)```.

```python
    class Setting(
        move_acc: float = None,
        turn_acc: float = None,
        follow_acc: float = None,
        move_pid: Pid = None,
        turn_pid: Pid = None,
        follow_pid: Pid = None,
        align_pid: Pid = None,
        move_bias: float = None,
        turn_bias: float = None,
        min_speed: float = None
    )
```

| Name | Type | Desc |
| -- | -- | -- |
| **-Optional-** |
| move_acc | float | Acceleration used for ```move(...)```. |
| turn_acc | float | Acceleration used for ```turn(...)```. |
| move_pid | Pid | Pid used for ```move(...)```. |
| turn_pid | Pid | Pid used for ```turn(...)```. |
| follow_pid | Pid | Pid used for ```follow(...)```. |
| align_pid | Pid | Pid used for ```align(...)```. |
| move_bias | float | Bias used to stop ```move(...)``` set millimeters before the end to balance absolute overshoting. |
| turn_bias | float | Bias used to stop ```turn(...)``` set degrees before the end to balance absolute overshoting. |
| min_speed | float | The minimal speed the robot will slow down to. |

---

## class Actuator:

    Actuators are used for controling other motors than wheels.
    They allow you to move in a given range or indefinetly at a set speed.

    ```python
        class Actuator(
            port: Port,
            ratio: float = 1,
            range: float = 0,
            current_angle: float = 0
        )
    ```

| Name | Type | Desc |
| -- | -- | -- |
| port | Port | Port the motor is connected into. |
| **-Optional-** |
| ratio | float | The ratio between the motor and the moving part, default is 1, negative is backward. |
| range | float | The range in °, in which the moving part will operate in. |
| current_angle | float | The current angle of the moving part, at the time of initilazation, relative to the 0% value, default is 0°. |

---

## Methods:

### actuate()

Moves the connected moving part in a range to an %.
100% means it will be at the end of the range and 0% means it will be at 0°.

```python
    def actuate(
        speed: int,
        travel: float,
        wait: bool = True
    )
```

| Name | Type | Desc |
| -- | -- | -- |
| speed | int | The max speed of the movement in °/s. |
| travel | float | The absolute % to travel to. |
| **-Optional-** |
| wait | bool | If `True` the code waits for the movement to finish, default is `True`. |

### rotate()

Rotates the actuator at a set speed for an angle.

```python
    def rotate(
        speed: int, 
        angle: float,
        wait: bool = True
    )
```

| Name | Type | Desc |
| -- | -- | -- |
| speed | int | The max speed of the movement in °/s. |
| angle | float | Angle by which to rotate. Can be negative. |
| **-Optional-** |
| wait | bool | If `True` the code waits for the movement to finish, default is `True`. |

### set_actuator()

Sets the actuator parameters. If set to `None` it will remain unchanged.

```python
    def set_actuator(
        ratio: float = None,
        range: float = None,
        current_angle: float = None
    )
```

| Name | Type | Desc |
| -- | -- | -- |
| **-Optional-** |
| ratio | float | The ratio between the motor and the moving part, default is 1, negative is backward. |
| range | float | The range in °, in which the moving part will operate in. |
| current_angle | float | The current angle of the moving part, at the time of initilazation, relative to the 0% value, default is 0°. |