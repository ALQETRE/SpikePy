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

bot = Robot(hub, left_wheel, right_wheel, axel_len, battery_low= 7470, verbose= True)

dist_sens = UltrasonicSensor(Port.E)

dist_avg = []

def until_wall(bot, target_dist):
    dist = dist_sens.distance()
    return dist - target_dist


settings = Setting(
    move_acc = 450,
    turn_acc = 100,
    follow_acc = None,
    move_pid = Pid(4, 5, 3),
    turn_pid = Pid(0.5, 0.3, 0),
    follow_pid = None,
    align_pid = None,
    move_bias = 0,
    turn_bias = 0,
    min_speed = None
)

heavy_pid = Pid(7, 8, 4)

bot.set_settings(settings)

actuator.set_actuator(1, 75, 80)

bot.wait_for_button(freq= None)


def domino():
    global dist_avg

    bot.reset_angle()

    bot.move(300, 1050)

    # collected first (0°)

    actuator.actuate(400, 0)

    bot.move(300, -506, one_time_pid= heavy_pid)
    bot.turn(170, -57)

    bot.until(-100, bot.move_loop, until_wall, bot.move_pid, 350, [60])

    actuator.actuate(400, 100)

    bot.move(300, 258)

    # first done (-57°)

    bot.move(300, -255)
    bot.turn(170, 57)

    # backedout first (0°)

    bot.move(300, 648)

    bot.turn(120, -92, 150)
    bot.move(300, 630, one_time_pid= heavy_pid)

    # collected seceond (-2°)

    actuator.actuate(400, 0)

    bot.move(300, -530, one_time_pid= heavy_pid)
    bot.turn(170, -54.5)

    bot.until(-100, bot.move_loop, until_wall, bot.move_pid, 350, [60])

    actuator.actuate(300, 110)

    bot.move(300, 505)

    # Two done (-56.5°)

    bot.move(300, -310)
    bot.turn(170, 56.5)

    # backedout seceond (0°)

    bot.move(300, 395)

    bot.turn(170, -91.5, 200)

    bot.move(300, 780)

    # collected third (-1.5°)

    actuator.actuate(300, 0)

    bot.move(300, -470, one_time_pid= heavy_pid)
    bot.turn(120, -51.5)

    dist_avg = []
    bot.until(-100, bot.move_loop, until_wall, bot.move_pid, 350, [55])

    actuator.actuate(400, 105)

    bot.move(300, 237)

    # done three (-53°)

    bot.move(300, -235)
    bot.turn(170, 53)

    # backedout third (0°)

    bot.move(300, 525)


    bot.turn(170, -93, 200)
    bot.move(300, 540)


    # collected fourth (-3°)

    actuator.actuate(400, 0)

    bot.move(300, -482, one_time_pid= heavy_pid)
    bot.turn(170, -55)

    dist_avg = []
    bot.until(-100, bot.move_loop, until_wall, bot.move_pid, 350, [60])

    actuator.actuate(300, 100)

    bot.move(300, 440, one_time_pid= heavy_pid, one_time_acc= 100)

    # four done (-55°)


domino()

# bot.reset_angle()
# bot.turn(150, 90)

wait(500)

print("Done")