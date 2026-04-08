from pysimverse import Drone
import time

def run_perimeter_check():
    drone = Drone()
    print("Mission: Perimeter Check Initiated...")
    drone.connect()
    drone.take_off()
    time.sleep(2)
    
    # Square path with variable speed simulation
    lengths = [50, 30, 50, 30]
    
    for length in lengths:
        print(f"Patrolling segment of length {length}...")
        drone.move_forward(length)
        time.sleep(2)
        print("Turning 90 degrees...")
        drone.rotate(90)
        time.sleep(1)
        
    print("Perimeter Check complete. Proceeding to base...")
    drone.move_up(20) # Fly higher to clear potential obstacles on return
    drone.move_backward(50)
    
    print("Landing at base...")
    drone.land()

if __name__ == "__main__":
    run_perimeter_check()
