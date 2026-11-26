# The code below contains the basis for a robot class
# Follow along the motorkit examples, which you can find on:
# https://github.com/adafruit/Adafruit_CircuitPython_MotorKit
# to populate it

import time
from adafruit_motorkit import MotorKit

class Robot():
    
    current_direction = 'stop'

    def __init__(self):
        # constructor code will go here
        # the constructor should initialise the the MotorKit
        # and store the MotorKit into a self.kit object
        self.kit = MotorKit()
        print("function not yet defined")

    def set_motors(self, left_speed, right_speed):
        # set motors should set the left / right speed of the jetbot mottor to appropriate values
        # check the example code on the link above to figure out how to do that
        print("new print")
        # accessing the self.kit object
        self.kit.motor1.throttle = left_speed
        self.kit.motor2.throttle = right_speed
        print("function not yet defined")
                
    def forward(self, speed=1.0):
        # forward should set the motor to move forward
        # check the example code on the link above to figure out how to do that
        print("asking forward?")
        self.kit.motor1.throttle = speed
        self.kit.motor2.throttle = speed
        # accessing the self.kit object
        print("function not yet defined")
        

    def backward(self, speed=1.0):
        # backward should set the motor to move back
        # check the example code on the link above to figure out how to do that
        # accessing the self.kit object
        print("function not yet defined")
        

    def left(self, speed=1.0):
        # left should set the motor to rotate towards the left
        # check the example code on the link above to figure out how to do that
        # accessing the self.kit object
        print("function not yet defined")
        

    def right(self, speed=1.0):
        # right should set the motor to rotate towards the right
        # check the example code on the link above to figure out how to do that
        # accessing the self.kit object
        print("function not yet defined")

    def drive(self, direction, speed):
        self.current_direction = direction
        if direction == 'forward':
            self.forward(speed)
        elif direction == 'backward':
            self.backward(speed)
        elif direction == 'left':
            self.left(speed)
        elif direction == 'right':
            self.right(speed)
        else:
            self.stop()
        

    def stop(self):
        # stop should stop the robot's movement
        # check the example code on the link above to figure out how to do that
        # accessing the self.kit object
        self.kit.motor1.throttle = 0
        self.kit.motor2.throttle = 0
        print("function not yet defined")
        
