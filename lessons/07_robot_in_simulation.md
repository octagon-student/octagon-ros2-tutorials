# 7. A robot in simulation

The turtle was flat. Now you drive a robot with wheels, weight, a lidar and a camera, in a simulated room. The program that simulates it is
called **Gazebo**.

## Get ready

```bash
sudo apt install -y ros-jazzy-ros-gz ros-jazzy-xacro ros-jazzy-joint-state-publisher-gui ros-jazzy-teleop-twist-keyboard python3-numpy
cd ~/ros2_ws && colcon build --symlink-install
```

This downloads several hundred megabytes. Then open a new terminal.

*Did you make your copy before January 2027? Then it has no `octagon_sim` folder yet. Make a new copy, as in [lesson 3](03_vscode_and_github.md).*

## Look around in Gazebo

```bash
gz sim shapes.sdf
```

| Where | What it does |
|---|---|
| Top row of buttons | Adds a box, a ball or another shape. Click the button, then click in the world |
| Second row | Arrow: select. Cross: move. Circle: rotate |
| **Entity Tree**, lower right | Everything in the world. Click a name to select it |
| **Component Inspector**, upper right | The numbers of what you selected. Open **Pose** to see x, y and z |
| Bottom left | Play or pause, one step, reset |
| Three dots, upper right | More panels, with a search box |

| Mouse in Gazebo | |
|---|---|
| Hold left | Move the view |
| Hold middle (press the wheel) | Turn the view |
| Roll the wheel | Zoom |

**Try it:** press play. One shape falls over at once: this world has gravity. Add a box. Then choose the move tool, click the blue ball, and pull its
blue arrow up. Let go, and it falls.

## Start it

```bash
ros2 launch octagon_sim sim.launch.py
```

**You should see** a room with an orange box, a green pillar, a low blue box, and the robot. The number at the bottom right is the speed of the
simulation. Near 100 % is perfect. Much less is fine, too: everything just happens more slowly.

The terminal also prints yellow warnings about `gz_frame_id`. They are harmless.

This window has fewer panels, to keep it simple. With the three dots you can add the Entity Tree and the Component Inspector here, too.

## Drive it

In a second terminal:

```bash
ros2 run teleop_twist_keyboard teleop_twist_keyboard --ros-args -p speed:=0.3 -p turn:=0.6
```

**Hold** `i` to drive forward, `,` for backward, `j` and `l` to turn, and `k` to stop.

Let go, and the robot stops after half a second. A small node called `watchdog` does that: when no commands arrive, it stops the wheels. Real
robots have this, too.

## Look behind it

```bash
ros2 node list
ros2 topic list
ros2 topic info /cmd_vel
```

`/cmd_vel` carries a `Twist`: **the same message that moved the turtle.** Only the meaning is more exact now: meters per second, and radians per second.

| Topic | What it carries |
|---|---|
| `/cmd_vel` | How the robot should move |
| `/odom` | Where the wheels think it is |
| `/lidar/scan` | Distances all around (lesson 8) |
| `/camera/image`, `/camera/depth_image`, `/camera/points` | What the camera sees (lesson 9) |
| `/tf` | Where every part is (lesson 10) |

## A program that drives

```bash
ros2 run robot_basics there_and_back
```

Read [there_and_back.py](../robot_basics/robot_basics/there_and_back.py). It works like `circle.py`, with one new idea: `use_sim_time`. The node reads
the clock of the simulation, so it still drives the right distance when the simulation is slow.

**Look closely:** the robot does not come back to exactly the same point. A heavy robot needs time to speed up and to brake.

## Your turn: a square

Drive a square with sides of 1 meter: ahead, turn left, ahead, turn left, and so on. After the fourth corner, stop.

1. In `robot_basics/robot_basics`, copy `there_and_back.py` to `square.py`. Change the class name and the node name.
2. Write `command_at(seconds)`. Drive at most 0.5 m/s, and turn at most 1.0 rad/s.
3. Build, open a new terminal, start the simulation, and run `ros2 run robot_basics square`.

**Hints**

- Time is distance divided by speed. 1 meter at 0.25 m/s takes 4 seconds.
- A quarter turn is `math.pi / 2` radians. At 0.5 rad/s it takes about 3.14 seconds.
- `seconds % 7` is the time since the last multiple of 7. That helps with things that repeat.

```bash
cd ~/ros2_ws/src/octagon-ros2-tutorials/robot_basics
python3 -m pytest -k square
```

Commit and sync it, as in lesson 3.

### If it does not work

- **`Package 'octagon_sim' not found`:** open a new terminal after the build.
- **The robot does not move:** is the simulation paused? Press the play button at the bottom left.
- **Gazebo closes at once or stays black:** try `LIBGL_ALWAYS_SOFTWARE=1 ros2 launch octagon_sim sim.launch.py`. It uses the processor instead of the graphics card.

**Extra:** find and repair [bug 7](fix_the_bug.md).

Next: [lidar](08_lidar.md).
