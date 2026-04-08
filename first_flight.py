from pysimverse import Drone
import time

#initialize drone
drone = Drone()
drone.connect()
drone.take_off()

#lateral movements
drone.move_left(10)
drone.move_right(15)
drone.move_forward(20)
time.sleep(2)
drone.move_down(10)
time.sleep(2)
drone.move_up(10)
drone.move_backward(20)
drone.rotate(30)

drone.land()
