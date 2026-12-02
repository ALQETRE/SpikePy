from spikepy import *

hub = PrimeHub()

left_port = Port.A
right_port = Port.B
actuator_port = Port.C

wheel_rad = 28.5
axel_len = 128

left_wheel = Wheel(left_port, wheel_rad)
right_wheel = Wheel(right_port, wheel_rad)
actuator = Actuator(actuator_port)

bot = Robot(hub, left_wheel, right_wheel, axel_len, battery_low= 7430, verbose= True)

dist_sens = UltrasonicSensor(Port.E)

def until_wall(bot, target_dist):
    dist = dist_sens.distance()
    return dist - target_dist


bot.turn(200, 180)


wait(500)

print("Done")