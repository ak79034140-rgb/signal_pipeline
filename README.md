# ROS 2 Signal Processing Pipeline
This project implements a multi-node mathematical data pipeline using ROS 2 and Python.

# ## Pipeline Architecture
The pipeline consists of three nodes:
1. **Node 1 (Publisher):** Generates multiples of 2 (2, 4, 6, 8...) at 1 Hz and publishes to `/raw_signal`.
2. **Node 2 (Processor):** Subscribes to `/raw_signal`, multiplies the input by 5, and publishes to `/processed_signal`.
3. **Node 3 (Output):** Subscribes to `/processed_signal`, adds 10 to the incoming number, and logs the final result.

 # ## How to Run

 # 1.Build the Workspace
cd ~/pipeline_ws

colcon build --packages-select signal_pipeline

source install/setup.bash

# 2.Run the nodes

Open three separate terminals, source the workspace in each, and run:

Terminal 1: ros2 run signal_pipeline node1

Terminal 2: ros2 run signal_pipeline node2

Terminal 3: ros2 run signal_pipeline node3


# Expected output

Node 3 will output values in the sequence: 20, 30, 40, 50...
