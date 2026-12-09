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
    turn_acc = 150,
    follow_acc = None,
    move_pid = Pid(5,6, 3),
    turn_pid = Pid(2.5, 1, 1),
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

    # collected first

    actuator.actuate(400, 0)

    bot.move(300, -503, one_time_pid= heavy_pid)
    bot.turn(170, -57)

    dist_avg = []
    bot.until(-100, bot.move_loop, until_wall, bot.move_pid, 350, [60])

    actuator.actuate(400, 100)

    bot.move(300, 240)

    # first done

    bot.move(300, -252)
    bot.turn(170, 57)
    bot.move(300, 645)

    bot.turn(170, -91.5, 150)
    bot.move(300, 625, one_time_pid= heavy_pid)

    # collected seceond

    actuator.actuate(400, 0)

    bot.move(300, -528, one_time_pid= heavy_pid)
    bot.turn(170, -54.5)

    dist_avg = []
    bot.until(-100, bot.move_loop, until_wall, bot.move_pid, 350, [60])

    actuator.actuate(300, 110)

    bot.move(300, 510)

    # Two done

    bot.move(300, -310)
    bot.turn(170, 56)

    bot.move(300, 410)

    bot.turn(170, -91, 200)

    bot.move(300, 780)

    # collected third

    actuator.actuate(300, 0)

    bot.move(300, -460, one_time_pid= heavy_pid)
    bot.turn(120, -53)

    dist_avg = []
    bot.until(-100, bot.move_loop, until_wall, bot.move_pid, 350, [55])

    actuator.actuate(400, 105)

    bot.move(300, 243)

    # done three

    bot.move(300, -235)
    bot.turn(170, 54)
    bot.move(300, 520)


    bot.turn(170, -92.5, 200)
    bot.move(300, 520)


    # collected fourth

    actuator.actuate(400, 0)

    bot.move(300, -464, one_time_pid= heavy_pid)
    bot.turn(170, -54.5)

    dist_avg = []
    bot.until(-100, bot.move_loop, until_wall, bot.move_pid, 350, [60])

    actuator.actuate(300, 100)

    bot.move(300, 435, one_time_pid= heavy_pid, one_time_acc= 100)



domino()

# bot.reset_angle()
# bot._default_gyro = 4
# bot.move(300, 500)

wait(500)

print("Done")