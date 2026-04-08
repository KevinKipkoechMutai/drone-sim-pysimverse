from pysimverse import Drone
import time

def run_obstacle_avoidance():
    drone = Drone()
    print("Mission: Obstacle Avoidance Simulation Starting...")
    drone.connect()
    drone.take_off()
    time.sleep(2)

    print("Approaching potential obstacle...")
    drone.move_forward(30)
    time.sleep(2)
    
    print("Sensing obstacle! Diverting path...")
    drone.move_left(15)
    time.sleep(1)
    
    print("Clearing obstacle...")
    drone.move_forward(40)
    time.sleep(2)
    
    print("Returning to flight path...")
    drone.move_right(15)
    time.sleep(1)
    
    print("Path clear. Landing...")
    drone.land()

if __name__ == "__main__":
    run_obstacle_avoidance()
