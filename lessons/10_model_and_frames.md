# 10. The robot model and frames

"There is an obstacle at 2 meters." 2 meters from what? From the lidar, the camera, or the middle of the robot? Every measurement needs a
place. In ROS 2 such a place is called a **frame**.

## Look at the model

Close the simulation first. Then:

```bash
ros2 launch octagon_sim view_robot.launch.py
```

**You should see** the robot in RViz, with a small cross at every frame. Red is x (forward), green is y (left), and blue is z (up). The sliders turn the wheels.

| Frame | Where it is |
|---|---|
| `base_link` | In the middle of the robot, on the floor |
| `lidar_link` | In the lidar |
| `camera_link` | In the camera. It looks down a little |

When you stop it with Ctrl+C, red lines say `process has died`. That is only your Ctrl+C.

## Read the model

The robot is one text file: [octagon.urdf.xacro](../octagon_sim/urdf/octagon.urdf.xacro). A **link** is a part. A **joint** says where a part sits on another one:

```xml
<joint name="lidar_joint" type="fixed">
  <parent link="base_link"/><child link="lidar_link"/>
  <origin xyz="${lidar_x} 0 ${lidar_z}"/>
</joint>
```

**Try it:** near the top of the file, change `lidar_z` from 0.41 to 0.90. Save, and start the view again. Then change it back.

## Ask ROS 2 where something is

Close the view, and start the simulation:

```bash
ros2 launch octagon_sim sim.launch.py rviz:=frames
ros2 run tf2_ros tf2_echo base_link lidar_link        # in a second terminal
```

**You should see** `Translation: [0.300, 0.000, 0.410]`. The lidar is 30 cm in front of the middle, and 41 cm above the floor.

One more frame appears here: `odom`. It stays where the robot started, while the robot moves away from it. So "where is the robot?" means "where is
`base_link` in `odom`?"

```bash
ros2 run robot_basics robot_position
```

Drive, and watch the numbers. In [robot_position.py](../robot_basics/robot_basics/robot_position.py), `lookup_transform('odom', 'base_link', ...)` asks this question. The system
that answers it is called **tf2**.

`odom` comes from counting wheel turns. When the wheels slip, it is wrong, and nobody notices. Part 3 is about that.

## Your turn: where is the obstacle?

The lidar gives a distance and an angle, measured from the lidar. Find the same point, measured from `base_link`.

1. Copy `nearest_obstacle.py` to `obstacle_position.py`. Change the class name and the node name.
2. Write `in_base_link(distance, angle)`. It returns x and y in meters.
3. Find the nearest reading in **all** directions, and print its x and y once a second.

**Hints**

- From the lidar: x is `distance * math.cos(angle)`, and y is `distance * math.sin(angle)`.
- The lidar sits 0.30 m in front of `base_link`, and is not turned.

**Check it:** at the start point, the nearest obstacle is the green pillar, at about x = 2.35 and y = 1.75.

```bash
cd ~/ros2_ws/src/octagon-ros2-tutorials/robot_basics
python3 -m pytest -k obstacle_position
```

**Extra:** find and repair [bug 10](fix_the_bug.md).

**That was part 2.** Your robot drives, sees and knows where its parts are. In part 3, it finds out where it is, and draws a map.
