# from pybricks.hubs import InventorHub
from pybricks.hubs import PrimeHub


# from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
# from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch


# hub = InventorHub()
hub = PrimeHub()

hub.light.on(Color.GREEN)
wait(1*1000)
hub.light.on(Color.YELLOW)
wait(1*1000)

hub.light_matrix.set_color('red')
wait(1000)

hub.light.on(Color.)
wait(1*1000)


while True:
    hub.light.on(Color.RED)


# Turn the hub LED red
# hub.light.on(Color.RED)

# Initialize motors for the left and right wheels
# left_motor = Motor(Port.A)
# right_motor = Motor(Port.B)

# Set up the DriveBase: wheel_diameter in mm, axle_track in mm
# wheel_diameter = 56     # typical LEGO Technic wheel diameter (mm)
# axle_track = 120        # distance between the centers of the wheels (mm) 
# robot = DriveBase(left_motor, right_motor, wheel_diameter, axle_track)

# Move forward 1 cm
distance_mm = 10        # 1 cm = 10 mm
# robot.straight(distance_mm)

