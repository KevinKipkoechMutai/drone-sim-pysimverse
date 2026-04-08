from pysimverse import Drone
import time

def run_spiral_ascent():
    drone = Drone()
    print("Initiating Spiral Ascent...")
    drone.connect()
    drone.take_off()
    time.sleep(2)
    
    steps = 10
    height_per_step = 5
    rotation_per_step = 36
    
    for step in range(steps):
        print(f"Step {step + 1}/{steps}: Climbing and rotating...")
        drone.move_up(height_per_step)
        drone.rotate(rotation_per_step)
        time.sleep(0.5)
        
    print("Reached target altitude. Descending safely...")
    drone.move_down(height_per_step * steps)
    time.sleep(2)
    
    print("Landing...")
    drone.land()

if __name__ == "__main__":
    run_spiral_ascent()
