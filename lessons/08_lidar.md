# 8. Lidar

A **lidar** sends light in many directions, and measures how far it goes before it hits something. Ours looks 270 degrees around, 10 times a
second.

## Build your own view in RViz

**Gazebo** shows the world as it is. **RViz** shows only what the robot knows, and it works the same with a real robot. Start the simulation with
`ros2 launch octagon_sim sim.launch.py`, and in a second terminal:

```bash
rviz2
```

**You should see** a red error: `Frame [map] does not exist`. RViz needs a point from which it measures, and our robot has no map yet.

1. **Fix the error:** in **Displays**, at **Fixed Frame**, change `map` to `odom`. The error turns into OK.
2. **Add the lidar:** click **Add**, choose **By topic**, type `scan` in the filter, choose **LaserScan**, and click **OK**.
3. **Make it visible:** the points are tiny. Open **LaserScan** with its small arrow, and change **Size (m)** from 0.01 to 0.08.
4. **Add the robot:** click **Add**, stay at **By display type**, and choose **RobotModel**. Open it, and set **Description Topic** to
   `/robot_description`.
5. **Save it:** **File > Save Config As**, for example `my_view.rviz`. Next time, start with `rviz2 -d my_view.rviz`.

The check mark next to a display hides it and shows it again.

**Careful, the mouse works differently here:** hold **left to turn** the view, the **middle to move** it, and roll the wheel to zoom. At the bottom, RViz
reminds you.

## See what it sees

This lesson has a finished view, too:

```bash
ros2 launch octagon_sim sim.launch.py rviz:=lidar
```

**You should see** red points for the walls, the orange box and the green pillar. Drive around with the keyboard, and watch the points.

**One thing is missing:** where is the blue box? It is only 20 cm high, and the lidar looks straight ahead at a height of about 40 cm. It sees a flat
slice of the world, and nothing below or above. Remember that when you trust a lidar.

## Look at the message

```bash
ros2 topic echo --once /lidar/scan --field angle_min
ros2 topic echo --once /lidar/scan --field angle_increment
ros2 topic echo --once /lidar/scan --field ranges
```

`ranges` is a list of 541 distances in meters. There is no angle in the list, because you can calculate it:

```text
angle = angle_min + i * angle_increment
```

0 is straight ahead, positive is left, negative is right. `inf` means that nothing was hit.

## The nearest obstacle

```bash
ros2 run robot_basics nearest_obstacle
```

**You should see** about 3.4 m, once a second: that is the orange box. Drive closer, and the number gets smaller.

Read [nearest_obstacle.py](../robot_basics/robot_basics/nearest_obstacle.py). `nearest_ahead` goes through the list, keeps the readings up to 30 degrees to each
side, and returns the smallest one.

**Try it:** change 30 degrees to 90 and run it again. Which obstacle does it find now?

## Your turn: stop before the wall

Write a program that drives forward, and stops 1 meter before an obstacle. It listens **and** talks: a subscriber and a publisher in one node.

1. Copy `nearest_obstacle.py` to `stop_before_wall.py`. Change the class name and the node name.
2. Write `speed_for(distance)`. It returns 0.0 when the obstacle is closer than 1 meter, and 0.3 otherwise. Careful: the distance can be `None`.
3. In `on_scan`, publish a `Twist` with this speed to `/cmd_vel`.
4. Build, open a new terminal, and run `ros2 run robot_basics stop_before_wall`.

```bash
cd ~/ros2_ws/src/octagon-ros2-tutorials/robot_basics
python3 -m pytest -k stop_before_wall
```

**Think about it:** what happens when only the blue box is in the way?

**Extra:** find and repair [bug 8](fix_the_bug.md).

Next: [camera](09_camera.md).
