# Drone OS - Missions

This repository contains drone configuration and flight mission scripts using the `pysimverse` library.

## Getting Started

To run these missions, follow the steps below to set up the project on your local machine.

### Prerequisites

- Python 3.7+
- `pysimverse` library installed

### Installation

1.  **Fork the repository** from GitHub to your own account.
2.  **Clone your fork** to your local machine:
    ```bash
    git clone https://github.com/YOUR_USERNAME/drone-os.git
    cd drone-os
    ```
3.  **Install dependencies**:
    ```bash
    pip install pysimverse
    ```

## Available Missions

The following missions are available in the `missions/` directory:

1.  **Square Patrol** (`missions/square_patrol.py`): The drone takes off and flies in a square pattern, returning to its starting point before landing.
2.  **Spiral Ascent** (`missions/spiral_ascent.py`): A flight path where the drone continuously rotates while climbing to a target altitude.
3.  **Obstacle Avoidance Simulation** (`missions/obstacle_test.py`): Simulates a drone detecting an obstacle in its path, maneuvering around it, and then returning to its original trajectory.
4.  **RC Control Sequence** (`missions/rc_demo.py`): Demonstrates the use of raw RC (Remote Control) values to control the drone's velocity and rotation simultaneously.
5.  **Perimeter Check** (`missions/perimeter_check.py`): A high-altitude perimeter patrol around a rectangular area, including a safe return-to-base maneuver.

## How to Run a Mission

To execute a specific mission, run the corresponding Python script from the root of the project:

```bash
python missions/square_patrol.py
```

Replace `square_patrol.py` with any of the other mission filenames to run different scenarios.

## Development

You can also refer to the root scripts for basic controls:
- `first_flight.py`: Basic movements and lateral controls.
- `rc-control.py`: Continuous RC signal simulation.
