from spikepy import *

hub = PrimeHub()

left_port = Port.F
right_port = Port.A

left_actuator_port = Port.D
right_actuator_port = Port.B

track_port = Port.C

wheel_rad = 24
axel_len = 95

track_sens = ColorSensor(track_port)
colors = {'Lime': Color(h=89, s=64, v=93), 'Yellow': Color(h=56, s=61, v=100), 'White': Color(h=0, s=0, v=100), 'Blue': Color(h=218, s=92, v=78), 'Red': Color(h=354, s=90, v=86), 'Orange': Color(h=16, s=73, v=100), 'Green': Color(h=159, s=75, v=60), 'None': Color.NONE}
track_sens.detectable_colors(list(colors.values()))

left_wheel = Wheel(left_port, wheel_rad)
right_wheel = Wheel(right_port, wheel_rad)

actuator_left = Actuator(left_actuator_port)
actuator_right = Actuator(right_actuator_port)

bot = Robot(hub, left_wheel, right_wheel, axel_len, battery_low= 7450, battery_high= 8500, verbose= True)


def lime():
    lime_settings = Setting(
        move_acc= 600,
        turn_acc= 300,
        move_pid= Pid(3, 1, 3),
        turn_pid= Pid(0.5, 0, 0.5),
        align_pid= Pid(5, 5, 1),
        move_bias= 0,
        turn_bias= 0,
        min_speed= 50
    )
    bot.set_settings(lime_settings)

    actuator_right.set_actuator(2.8, 90, 0)

    bot.reset_angle()

    actuator_right.actuate(500, 100, False)
    bot.move(450, 420)

    actuator_right.actuate(100, -10, False)
    bot.move(260, 120, one_time_acc= 400)

    bot.move(480, -150, one_time_acc= 1000)

    actuator_right.actuate(500, 100, False)
    bot.move(300, -400)

def blue():
    blue_settings = Setting(
        move_acc= 300,
        turn_acc= 150,
        move_pid= Pid(2, 1, 2),
        turn_pid= Pid(3, 2, 0),
        align_pid= Pid(5, 5, 1),
        move_bias= 0,
        turn_bias= 0,
        min_speed= 50
    )
    bot.set_settings(blue_settings)

    actuator_left.set_actuator(-2.8, 60, -35)
    actuator_right.set_actuator(1.67, 360, 128)
    
    bot.reset_angle()

    actuator_left.actuate(300, 100, False)
    actuator_right.actuate(300, 6, False)

    bot.move(350, 465, one_time_acc= 200)

    bot.move(350, -60)
    bot.turn(300, 90)
    bot.move(300, 185)
    bot.turn(300, -90)
    bot.move(350, 512, one_time_acc= 200)

    # bot.align()

    actuator_right.actuate(600, 140, True)
    
    # bot.move(350, 25)
    # wait(1000)

    bot.move(350, -98)
    bot.turn(300, -45)
    bot.move(350, -20)
    actuator_left.actuate(300, 5)
    bot.move(360, 50)
    actuator_left.actuate(300, 100)
    bot.move(350, -150)
    bot.turn(300, 60)

    actuator_right.actuate(300, 100, False)
    bot.move(400, -790)
    # bot.turn(300, -15)
    # bot.move(350, -200)


def orange():
    orange_settings = Setting(
        move_acc= 350,
        turn_acc= 200,
        move_pid= Pid(3, 1, 3),
        turn_pid= Pid(0.5, 0, 0.5),
        align_pid= Pid(5, 5, 1),
        move_bias= 0,
        turn_bias= 0,
        min_speed= 50
    )
    bot.set_settings(orange_settings)

    actuator_right.set_actuator(2.88, 55, 0)
    actuator_left.set_actuator(1.67, 53, 0)

    bot.reset_angle()

    bot.move(350, 75)

    bot.turn(300, -45)

    bot.move(280, 375)

    actuator_right.actuate(100, 100)

    wait(300)

    bot.move(300, -30)

    actuator_left.actuate(100, 100)

    bot.move(300, 30)

    bot.turn(300, -80, radius= bot.WHEEL_ROTATION)
    bot.move(330, 170)
    bot.turn(300, 90, radius= bot.WHEEL_ROTATION)

    bot.move(350, 50)
    bot.turn(350, 120)
    bot.move(360, -620)
    actuator_left.actuate(200, 0, False)
    bot.turn(350, -45)
    bot.move(350, 105)
    actuator_left.actuate(200, 130, False)
    wait(1000)
    bot.move(100, -410)

    actuator_left.motor.brake()
    actuator_left.actuate(350, 0)
    actuator_left.actuate(350, 100)


    bot.turn(350, 50)

    bot.move(200, 650)
    bot.turn(300, -50, 200)
    bot.turn(300, 50, 200, direction= Direction.BACKWARD)
    bot.move(300, -680)
    bot.turn(300, -90)











def green():
    green_settings = Setting(
        move_acc= 350,
        turn_acc= 200,
        move_pid= Pid(3, 1, 3),
        turn_pid= Pid(0.5, 0, 0.5),
        align_pid= Pid(5, 5, 1),
        move_bias= 0,
        turn_bias= 0,
        min_speed= 50
    )
    bot.set_settings(green_settings)

    actuator_left.set_actuator(-2.88, 40, 0)

    bot.reset_angle()

    bot.move(300, 750)
    
    actuator_left.actuate(200, 100)

    bot.move(100, -100)
    bot.move(100, 20)
    actuator_left.actuate(200, 0)

    bot.move(300, -150)

    bot.turn(200, -45)

    bot.move(280, 380)

    bot.turn(200, -90)

    bot.move(100, -105)

    bot.move(300, 120)
    bot.turn(200, -90)
    bot.move(300, 500)

    bot.turn(200, -135)

    bot.move(300, -370)



def red():
    red_settings = Setting(
        move_acc= 350,
        turn_acc= 200,
        move_pid= Pid(3, 1, 3),
        turn_pid= Pid(0.5, 0, 0.5),
        align_pid= Pid(5, 5, 1),
        move_bias= 0,
        turn_bias= 0,
        min_speed= 50
    )
    bot.set_settings(red_settings)

    actuator_left.set_actuator(-2.88, 100, 120)
    actuator_right.set_actuator(2.88, 60, -20)

    bot.reset_angle()

    actuator_left.actuate(500, 0, False)
    actuator_right.actuate(500, 0, False)

    bot.move(300, 620)
    bot.turn(200, 90)
    bot.move(300, 270)
    bot.turn(200, -90)
    bot.move(300, 135)

    actuator_right.actuate(200, 100)
    actuator_right.actuate(200, 0)

    actuator_left.actuate(300, 100)
    actuator_left.actuate(300, 20)

    bot.move(300, -135)
    bot.turn(200, -90)
    bot.move(300, 280)
    bot.turn(200, 90)
    bot.move(300, -620)



def yellow():
    yellow_settings = Setting(
        move_acc= 350,
        turn_acc= 200,
        move_pid= Pid(3, 1, 3),
        turn_pid= Pid(0.5, 0, 0.5),
        align_pid= Pid(5, 5, 1),
        move_bias= 0,
        turn_bias= 0,
        min_speed= 50
    )
    bot.set_settings(yellow_settings)

    
    actuator_right.set_actuator(-2.88, 30)
    actuator_left.set_actuator(2.88, 180)

    bot.reset_angle()

    bot.move(300, 690)
    bot.turn(100, -35)
    bot.move(300, -230)
    print("negr")
    actuator_right.actuate(300, 150)

    print("negr2")
    bot.turn(100, 37)
    bot.move(300, -100)
    actuator_right.actuate(300, -10)

    bot.turn(100, -35)
    bot.move(300, 300)
    bot.turn(100, 89)
    bot.move(300, 240)
    actuator_left.actuate(300, 100)
    actuator_left.actuate(300, 0)
    bot.turn(100, -87, bot.WHEEL_ROTATION, Direction.BACKWARD)
    bot.move(300, -38)




def yellow():
    yellow_settings = Setting(
        move_acc= 350,
        turn_acc= 200,
        move_pid= Pid(3, 1, 3),
        turn_pid= Pid(0.5, 0, 0.5),
        align_pid= Pid(5, 5, 1),
        move_bias= 0,
        turn_bias= 0,
        min_speed= 50
    )
    bot.set_settings(yellow_settings)

    
    actuator_right.set_actuator(-2.88, 30)
    actuator_left.set_actuator(2.88, 180)

    bot.reset_angle()

    bot.move(300, 690)
    bot.turn(100, -35)
    bot.move(300, -227)
    print("negr")
    actuator_right.actuate(300, 150)
    print("negr2")
    bot.move(300, 25)
    bot.turn(100, 37)
    bot.move(300, -100)
    actuator_right.actuate(300, -10)
    bot.move(300, -30)

    bot.turn(100, -35)
    bot.move(300, 330)
    bot.turn(100, 89)
    bot.move(300, 260)
    actuator_left.actuate(300, 100)
    actuator_left.actuate(300, 0)
    bot.turn(100, -87, bot.WHEEL_ROTATION, Direction.BACKWARD)
    bot.move(300, -38)
    bot.turn(100, -87, bot.WHEEL_ROTATION, Direction.FORWARD)
    #bot.move(300, 38)
    #bot.turn(100, 87, bot.WHEEL_ROTATION, Direction.BACKWARD)
    #bot.move(300, -240)







def template():
    _settings = Setting(
        move_acc= 350,
        turn_acc= 200,
        move_pid= Pid(3, 1, 3),
        turn_pid= Pid(0.5, 0, 0.5),
        align_pid= Pid(5, 5, 1),
        move_bias= 0,
        turn_bias= 0,
        min_speed= 50
    )
    bot.set_settings(_settings)

    bot.reset_angle()
    
def do_track():
    check = True
    while check:
        bot.wait_for_button(freq= None, delay_after= 50) # freq = 500

        # left_motor.run(-400)
        # right_motor.run(-400)
        # wait(100)

        bot.stop()

        check = False

        track_color = track_sens.color()

        # print(track_color)
        # print(color_sensor.hsv())
        # print()
        # return

        # await orange_track()

        if track_color == colors["Lime"]:
            lime()
        elif track_color == colors["Blue"]:
            blue()
        elif track_color == colors["Orange"]:
            orange()
        elif track_color == colors["Green"]:
            green()
        elif track_color == colors["Red"]:
            red()
        elif track_color == colors["Yellow"]:
            yellow()
        else:
            bot.hub.speaker.beep(700, 400)
            wait(100)
            bot.hub.speaker.beep(700, 400)
            check = True
    bot.free()


while True:
    do_track()