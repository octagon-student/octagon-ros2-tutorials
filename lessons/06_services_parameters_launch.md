# 6. Services, parameters and launch files

| | Use it for | Example |
|---|---|---|
| **Topic** | Data that keeps coming | The turtle's position |
| **Service** | One question, one answer | "Add a second turtle" |
| **Parameter** | A setting of a node | The speed of the circle |
| **Launch file** | Starting several nodes at once | Turtle, circle and alarm |

## One command starts everything

```bash
ros2 launch turtle_basics circle.launch.py
```

**You should see** the turtle drive its circle. `ros2 node list` in a second terminal shows three nodes. Leave it running.

## Services

```bash
ros2 service list
ros2 service call /turtle1/set_pen turtlesim/srv/SetPen "{r: 255, g: 200, b: 0, width: 6}"
ros2 service call /spawn turtlesim/srv/Spawn "{x: 2.0, y: 2.0, name: 'anna'}"
ros2 service call /clear std_srvs/srv/Empty
```

**You should see** the line turn thick and yellow, a second turtle appear, and the drawing disappear. Each call prints a `response`.

## Parameters

```bash
ros2 param list /circle_params
ros2 param get /circle_params speed          # Double value is: 2.0
ros2 param set /circle_params speed 1.0      # Set parameter successful
```

**You should see** the circle shrink at once, without a restart.

Write `1.0`, not `1`. ROS 2 is strict about types, and answers `Wrong parameter type, expected 'Type.DOUBLE' got 'Type.INTEGER'`.

## Read it

- [circle_params.py](../turtle_basics/turtle_basics/circle_params.py): `declare_parameter` creates the setting, and `get_parameter` reads it.
- [circle.launch.py](../turtle_basics/launch/circle.launch.py): one `Node(...)` for each program.

## Your turn: a small circle

1. Copy `circle.launch.py` to `small_circle.launch.py`, in the same `launch` folder.
2. Set `speed` to 1.0 and `turn` to 2.0. Before you run it: what will the radius be?
3. Build, open a new terminal, and run `ros2 launch turtle_basics small_circle.launch.py`.

```bash
cd ~/ros2_ws/src/octagon-ros2-tutorials/turtle_basics
python3 -m pytest -k small_circle
```

This test starts your launch file for real and measures what the turtle does.

**That was part 1.** You know nodes, topics, services, parameters and launch files. A real robot uses the same five ideas.

**Extra:** find and repair [bug 6](fix_the_bug.md).

Next, in part 2: [a robot in simulation](07_robot_in_simulation.md).
