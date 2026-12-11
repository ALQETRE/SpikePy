from spikepy import *

hub = PrimeHub()

left_port = Port.A
right_port = Port.B
actuator_port = Port.C

wheel_rad = 28.5
axel_len = 126

left_wheel = Wheel(left_port, wheel_rad)
right_wheel = Wheel(right_port, wheel_rad)
actuator = Actuator(actuator_port)

bot = Robot(hub, left_wheel, right_wheel, axel_len, battery_low= 7470, verbose= False)

dist_sens = UltrasonicSensor(Port.E)

dist_avg = []

def until_wall(bot, target_dist):
    dist = dist_sens.distance()
    return dist - target_dist


settings = Setting(
    move_acc = 400,
    turn_acc = 100,
    follow_acc = None,
    move_pid = Pid(1, 0.1, 4),
    turn_pid = Pid(2, 0.3, 0),
    follow_pid = None,
    align_pid = Pid(6, 5, 1),
    move_bias = 0,
    turn_bias = 0,
    min_speed = None
)

heavy_pid = Pid(5, 0.2, 4)

bot.set_settings(settings)

actuator.set_actuator(1, 75, 80)

bot.wait_for_button(freq= None)


# x1 = 36
# x2 = 41
# y = 45

# x1 = 42
# x2 = 37
# y = 45

# x1 = 39
# x2 = 40
# y = 45

x1 = 39
x2 = 40
y = 45

def domino():
    global dist_avg

    bot.reset_angle()

    bot.move(250, 1055 - x1 + x2)

    # collected first (0°)

    actuator.actuate(400, 0)

    bot.move(250, -506, one_time_pid= heavy_pid)
    bot.turn(170, -57)

    bot.align(deviation= 0.6)
    bot.until(-50, bot.move_loop, until_wall, bot.move_pid, 200, [14 + y])

    actuator.actuate(400, 100)

    bot.move(250, 250)

    # first done (-57°)

    bot.move(250, -253)
    bot.turn(170, 57)

    # backedout first (0°)

    bot.move(250, 648, one_time_pid= heavy_pid)

    bot.turn(120, -92, 150)
    bot.align(deviation= 0.6)

    bot.move(250, 628, one_time_pid= heavy_pid)

    # collected seceond (-2°)

    actuator.actuate(400, 0)

    bot.move(250, -515, one_time_pid= heavy_pid)
    bot.turn(170, -54.5)

    bot.align(deviation= 0.6)
    bot.until(-50, bot.move_loop, until_wall, bot.move_pid, 200, [23 + x2])

    actuator.actuate(300, 110)

    bot.move(180, 500)

    # Two done (-56.5°)

    bot.move(250, -310)
    bot.turn(170, 56.5)

    # backedout seceond (0°)

    bot.move(250, 410)

    bot.turn(170, -91.5, 200)
    bot.align(deviation= 0.6)

    bot.move(250, 780)

    # collected third (-1.5°)

    actuator.actuate(300, 0)

    bot.move(250, -468, one_time_pid= heavy_pid)
    bot.turn(120, -54)

    dist_avg = []
    bot.until(-50, bot.move_loop, until_wall, bot.move_pid, 200, [55])
    bot.align(deviation= 0.6)


    actuator.actuate(400, 105)

    bot.move(250, 240)

    # done three (-56°)

    bot.move(250, -243)
    bot.turn(170, 55.5)

    # backedout third (0°)

    bot.move(250, 556)


    bot.turn(170, -93, 150)
    bot.align(deviation= 0.6)

    bot.move(250, 665)

    # collected fourth (-3°)

    actuator.actuate(400, 0)

    bot.move(250, -553, one_time_pid= heavy_pid)
    bot.turn(170, -55, 80)

    dist_avg = []
    bot.until(-50, bot.move_loop, until_wall, bot.move_pid, 200, [18 + x1])
    bot.align(deviation= 0.6)


    actuator.actuate(300, 100)

    bot.move(250, 428, one_time_pid= heavy_pid, one_time_acc= 100)  # changed here 1 300 440

    # four done (-60°)


domino()

# bot.reset_angle()
# bot.move(200, 500)

# bot.reset_angle()
# bot.turn(150, 90)

wait(500)

print("Done")