from spikepy import *

hub = PrimeHub()

left_port = Port.A
right_port = Port.B
actuator_port = Port.C

wheel_rad = 28.5
axel_len = 140

left_wheel = Wheel(left_port, wheel_rad)
right_wheel = Wheel(right_port, wheel_rad)
actuator = Actuator(actuator_port)

bot = Robot(hub, left_wheel, right_wheel, axel_len, battery_low= 7450, verbose= True)

dist_sens = UltrasonicSensor(Port.E)

def until_wall(bot, target_dist):
    dist = dist_sens.distance()
    return dist - target_dist


settings = Setting(
    move_acc = 500,
    turn_acc = 250,
    follow_acc = None,
    move_pid = Pid(3, 3, 3),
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
    bot.reset_angle()

    bot.move(300, 1050)
    actuator.actuate(400, 0)

    bot.move(300, -500, one_time_pid= heavy_pid)
    bot.turn(200, -57.5)


    bot.until(-300, bot.move_loop, until_wall, bot.move_pid, 350, [100])

    actuator.actuate(400, 100)

    bot.move(300, 187)

    bot.move(300, -247)
    bot.turn(200, 57.5)
    bot.move(300, 785)


    bot.turn(200, -92)
    bot.move(300, 790)
    actuator.actuate(400, 0)

    bot.move(300, -530, one_time_pid= heavy_pid)
    bot.turn(200, -53)

    actuator.actuate(300, 100)

    bot.move(300, 410)


domino()


wait(500)

print("Done")