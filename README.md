# SpikePy Documentation:
### About:
SpikePy is a robotics library made for PyBricks with the SPIKE Prime hub, adding simple, precise, fast, reliable, and customizable movement for two-wheeled systems. It achieves this by using the onboard sensors in the hub and calculating corrections in real time for the best results.

---

This **Documentation** serves as a step by step guide on how to use SpikePy while explaining everithing along the way. If you want more direct or can't find something in this Documentation click [here](Documentation.md).

### [[Advanced Documentation]](Documentation.md)

---

## How to install:
1. On github navigate to releases
![github pointing to releases](dosc_imgs/step_1.png)

2. Find the newest release (Bigger number newer version) and download the correct file (marked in red can be named slightly differently depending on the version)
![github releases pointing to a specific download](dosc_imgs/step_2.png)

3. Extract the downloaded zip file
![highlighting how to extract a zip file](dosc_imgs/step_3.png)

4. You should get a file containing few files (depending on the release version) there should always be a **spikepy.py**
![highlighting spikepy.py file](dosc_imgs/step_4.png)

5. Place the **spikepy.py** into your vscode project
![highlighting spikepy.py file](dosc_imgs/step_5.png)

6. Install the VS Code extension **Pybricks Runner** by going into Extensions and searching for it
![showing how to install pybricks runner extension](dosc_imgs/step_6.png)

7. Create a new file in which you will write code (for example main.py)
![creating a new file called main.py](dosc_imgs/step_7.png)

8. Click the top bar and press "Show and run commands"
![Click the top bar and press "Show and run commands"](dosc_imgs/step_8.png)

9. Find and click "Select LEGO Robot"
![Find and click "Select LEGO Robot" in the menu](dosc_imgs/step_9.png)

10. Click "Custom"
![highlighted "Custom" button](dosc_imgs/step_10.png)

11. You can run the currently oppened file by bressing "Run on ..."
![highlighted "Run on ..." button in the bottom menu](dosc_imgs/step_11.png)



## Code:

### Initialization:
Example:
```python
from spikepy import *

hub = PrimeHub()
left_port = Port.A
right_port = Port.E

wheel_rad = 29
axel_len = 96

left_wheel = Wheel(left_port, wheel_rad)
right_wheel = Wheel(right_port, wheel_rad)

bot = Robot(hub, left_wheel, right_wheel, axel_len)
```

---

#### 1. Importing:
The first thing is that you have to do is to import the library that you have installed.
```python
from spikepy import *
```
By doing this you will import everithing (*) from spikepy and that includes all pybrick functions so there is no need to import them.

#### 2. Setting up all parameters:
After importing the library we have to tell the code all our parameters.
```python
left_port = Port.A   # The left motor is pluged into port A
right_port = Port.E  # The right motor is pluged into port E

wheel_rad = 29  # The radius of the wheel is 29mm
axel_len = 96   # The distance between the wheels (from center to center) is 96mm
```

#### 3. Initilaze the robot:
When we have all the parameters, we can create the robot.
```python
hub = PrimeHub() # Create the hub with PyBricks

left_wheel = Wheel(left_port, wheel_rad)   # Create the wheels
right_wheel = Wheel(right_port, wheel_rad)

bot = Robot(hub, left_wheel, right_wheel, axel_len) # Combine everithing into a SpikePy robot
```

---

### Simple movement:

Example:
```python
from spikepy import *

hub = PrimeHub()
left_port = Port.A
right_port = Port.E

wheel_rad = 29
axel_len = 96

left_wheel = Wheel(left_port, wheel_rad)
right_wheel = Wheel(right_port, wheel_rad)

bot = Robot(hub, left_wheel, right_wheel, axel_len)

bot.move(300, 200)

print("Done")
```

#### 1. Initialization:

```python
from spikepy import *

hub = PrimeHub()
left_port = Port.A
right_port = Port.E

wheel_rad = 29
axel_len = 96

left_wheel = Wheel(left_port, wheel_rad)
right_wheel = Wheel(right_port, wheel_rad)

bot = Robot(hub, left_wheel, right_wheel, axel_len)
```

check the first example

#### 2. Bot movement:

Move forward
```python
bot.move(300, 200) # Move the bot at 300 mm/s, 200 mm forward.

print("Done") # Print done when the program finishes.
```

Move backward
```python
bot.move(300, -100) # Move the bot at 300 mm/s, 100 mm backward.

print("Done") # Print done when the program finishes.
```

Turn on the spot
```python
bot.turn(200, 90) # Turn on the spot 90° clockwise (Speed = 200 mm/s)
bot.turn(200, -90) # Turn on the spot 90° counterclockwise (Speed = 200 mm/s)

print("Done") # Print done when the program finishes.
```

Turn on an arc
```python
bot.turn(200, 90, 300) # Turn the robot along an arc with radius 300 mm, 90° (Speed = 200 mm/s)

bot.turn(200, 90, 300, direction= Direction.BACKWARD) # For the same thing backwards we need to use direction

print("Done") # Print done when the program finishes.
```

Turn on an arc to the right
```python
bot.turn(200, -90, 300) # Negative angle means that the body of the robot turns counterclockwise during the turn.

print("Done") # Print done when the program finishes.
```

Turn around a wheel
```python
# bot.WHEEL_ROTATION is the distance from a wheel to the center of the robot and it can be used as a radius to rotate around a wheel

bot.turn(200, 90, bot.WHEEL_ROTATION) # This turns around the right wheel

bot.turn(200, -90, bot.WHEEL_ROTATION) # This turns around the left wheel

print("Done") # Print done when the program finishes.
```