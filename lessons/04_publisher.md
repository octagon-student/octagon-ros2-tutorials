# 4. Your first publisher

In lesson 2 you typed a message by hand. Now a program sends it, ten times a second.

## Build the code

You downloaded it in [lesson 3](03_vscode_and_github.md). Now ROS 2 must learn about it:

```bash
cd ~/ros2_ws && colcon build --symlink-install
```

**You should see** a `Summary` line without the word `failed`. Then open a new terminal, so it finds the packages. Always build in `~/ros2_ws`.

A **package** is a folder with your programs and two files about them: `package.xml` says what it needs, and `setup.py` lists its commands.

## Make your own package

In a terminal in VS Code:

```bash
cd ~/ros2_ws/src/octagon-ros2-tutorials
ros2 pkg create --build-type ament_python --license Apache-2.0 --node-name hello my_package
cd ~/ros2_ws && colcon build --symlink-install
ros2 run my_package hello
```

**You should see** `Package 'my_package' not found`. That is no accident: this terminal was opened before the build, so it does not know the new
package. Open a new terminal with **+**, and run the last line again. Now it says `Hi from my_package.`

**Add a second program.** In the Explorer, right-click the inner `my_package` folder, choose **New File**, and name it `counter.py`:

```python
"""Count upward, once a second."""
import rclpy
from rclpy.node import Node


class Counter(Node):
    """A node with one timer."""

    def __init__(self):
        super().__init__('counter')
        self.count = 0
        self.create_timer(1.0, self.on_timer)

    def on_timer(self):
        """Run once a second."""
        self.count += 1
        self.get_logger().info(f'Count: {self.count}')


def main():
    """Start the node."""
    rclpy.init()
    rclpy.spin(Counter())
```

Save it, and run `ros2 run my_package counter`. **You should see** `No executable found`: ROS 2 knows the package, but not the new command. Add
the command to `setup.py`. Mind the comma after the first line:

```python
        'console_scripts': [
            'hello = my_package.hello:main',
            'counter = my_package.counter:main',
        ],
```

Build again, and run it again. Now it counts. Stop it with Ctrl+C. The long text that follows ends with `KeyboardInterrupt`: that is only your Ctrl+C.

## Run it

Open the folder in VS Code (`code .`), and open two terminals there.

```bash
ros2 run turtlesim turtlesim_node        # terminal 1
ros2 run turtle_basics circle            # terminal 2
```

**You should see** the turtle drive a circle, again and again.

## Read it

Open [circle.py](../turtle_basics/turtle_basics/circle.py). Three lines do the work:

| Line | What it does |
|---|---|
| `self.create_publisher(Twist, '/turtle1/cmd_vel', 10)` | "I will send `Twist` messages to this topic" |
| `self.create_timer(0.1, self.on_timer)` | "Call `on_timer` every 0.1 seconds" |
| `self.publisher.publish(...)` | Send one message |

The size of the circle is speed divided by turning: 2.0 / 1.0 gives a radius of 2.

**Try it:** change `angular.z` to 2.0 and run it again. What is the radius now?

## Your turn: a figure eight

Write a program that drives one full circle to the left, then one to the right, and so on.

1. In the Explorer, copy `circle.py`, paste it in the same folder, and rename it to `figure_eight.py`. Change the class name and the node name.
2. Replace `circle_command()` with a function `command_at(seconds)`. It gets the seconds since the start and returns a `Twist`. Forward speed is
   always 2.0. Turning is 1.0 for the left circle and -1.0 for the right circle.
3. In the node, use the time since the start.
4. Build, open a new terminal, and run `ros2 run turtle_basics figure_eight`.

**Hints**

- At 1 radian per second, a full circle takes `2 * math.pi` seconds, about 6.28.
- `self.get_clock().now()` is the time now. Save it once at the start. The difference between two times has `.nanoseconds`.

## Check it and send it in

```bash
cd ~/ros2_ws/src/octagon-ros2-tutorials/turtle_basics
python3 -m pytest -k figure_eight        # your score
```

Then open Source Control in VS Code: write a message, **Commit**, and **Sync Changes** ([how](03_vscode_and_github.md#5-send-in-your-first-change)). Look at the
**Actions** tab on GitHub.

**Extra:** find and repair [bug 4](fix_the_bug.md).

Next: [your first subscriber](05_subscriber.md).
