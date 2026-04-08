from pysimverse import Drone
import time

def run_rc_demo():
    drone = Drone()
    print("Mission: RC Control Sequence...")
    drone.connect()
    drone.take_off()
    time.sleep(1)

    # RC Control parameters: (left_right, forward_backward, up_down, yaw)
    print("Moving Forward-Left...")
    drone.send_rc_control(-30, 30, 0, 0)
    time.sleep(2)
    
    print("Rotating while Ascending...")
    drone.send_rc_control(0, 0, 20, 45)
    time.sleep(2)
    
    print("Stationary Hover...")
    drone.send_rc_control(0, 0, 0, 0)
    time.sleep(1)
    
    print("Landing...")
    drone.land()

if __name__ == "__main__":
    run_rc_demo()
