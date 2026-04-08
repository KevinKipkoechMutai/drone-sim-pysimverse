from pysimverse import Drone
import time

def run_square_patrol():
    drone = Drone()
    print("Connecting to drone...")
    drone.connect()
    
    print("Taking off...")
    drone.take_off()
    time.sleep(2)
    
    side_length = 20
    
    for side in range(4):
        print(f"Flying side {side + 1}...")
        drone.move_forward(side_length)
        time.sleep(2)
        print("Turning 90 degrees...")
        drone.rotate(90)
        time.sleep(1)
        
    print("Mission complete. Landing...")
    drone.land()

if __name__ == "__main__":
    run_square_patrol()
