# xArm6 Workspace Analysis using MoveIt (ROS2)

## Overview

This project computes and visualizes the reachable workspace of the
**xArm6 robotic manipulator** using MoveIt2 in ROS2 (Jazzy).

The workspace is estimated by:

-   Randomly sampling joint configurations within joint limits
-   Computing Forward Kinematics using MoveIt's `/compute_fk` service
-   saving end-effector positions
-   approximating the reachable boundary using a Convex Hull
-   computing bounding box dimensions and workspace volume

The result is a 3D geometric approximation of the robot's reachable
space.

------------------------------------------------------------------------

## Repository Structure

    .
    ├── xarm_ros2/                # Git submodule (robot description + MoveIt config)
    └── workspace_sampler/
        ├── fk_workspace.py       # FK sampling using MoveIt /compute_fk service
        ├── plot.py               # 3D visualization + convex hull + bounding box
        └── sample_workspace.py   # Alternative MoveGroup-based sampling

------------------------------------------------------------------------

## Working

The reachable workspace is approximated as:

W = { FK(q) \| q ∈ joint_limits }

Where:

-   q is a valid joint configuration
-   FK(q) is the forward kinematics result from MoveIt

### Steps

1.  Randomly sample N joint configurations
2.  Call `/compute_fk`
3.  Record end-effector position (x, y, z)
4.  Compute:
    -   Axis-Aligned Bounding Box
    -   Convex Hull of sampled points
5.  Estimate workspace dimensions and volume

------------------------------------------------------------------------

### Axis-Aligned Bounding Box (rectangular box along the extremes)

Width = xmax - xmin\
Depth = ymax - ymin\
Height = zmax - zmin\
Volume = width × depth × height

This provides a rectangular enclosure of the workspace.

------------------------------------------------------------------------

### Convex Hull Volume

hull = ConvexHull(points)\
volume = hull.volume

The convex hull provides a tighter approximation of the reachable
volume.

Note: Convex hull may slightly overestimate if the workspace is
non-convex.
------------------------------------------------------------------------

## Setup

### Clone repository with submodules
```
git clone --recurse-submodules `<repo_url>`
```
### Build workspace
```
colcon build\
source install/setup.bash
```
### Launch xArm6 MoveIt configuration
```
ros2 launch xarm_moveit_config demo.launch.py
```
Verify FK service:
```
ros2 service list \| grep compute_fk
```
------------------------------------------------------------------------

## Running Workspace Sampling
```
python3 fk_workspace.py
```
This will:
-   Sample `n` number of joint configurations
-   Call MoveIt FK service
-   Save end-effector positions to: `workspace_points.csv`

------------------------------------------------------------------------

## Visualizing Results
```
python3 plot.py
```
This will:
-   Plot 3D point cloud (blue)
-   Draw convex hull (red)
-   Draw bounding box (green)
-   Print workspace dimensions and volumes

------------------------------------------------------------------------

## Limitations

-   Sampling-based approximation
-   Service-based FK introduces overhead
-   Collision constraints are not considered
-   Convex hull slightly overestimates true workspace if concavities (unreachable space/outliers)
    exist

------------------------------------------------------------------------

## Can be done

-   Parallelized FK sampling
-   Direct RobotState-based FK (C++ implementation) (faster apparently)
-   Oriented minimum-volume bounding box
-   Collision-aware reachable workspace