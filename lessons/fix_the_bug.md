# Fix the bug

Seven small programs, one for each lesson from 4 to 10. Each has **one** mistake that every beginner makes. Repairing a program teaches at least
as much as writing one.

**How it works**

1. Build once: `cd ~/ros2_ws && colcon build --symlink-install`. Then open a new terminal.
2. Run the program and look at what happens. Say what is wrong **before** you open the file.
3. Repair it in `fix_the_bug/fix_the_bug/`. One or two changed words are enough.
4. Check it, then commit and sync:

```bash
cd ~/ros2_ws/src/octagon-ros2-tutorials/fix_the_bug
python3 -m pytest
```

| Bug | Run this first | What goes wrong | Where to look |
|---|---|---|---|
| `bug_4` | | `ros2 run fix_the_bug bug_4` says `No executable found` | [Lesson 4](04_publisher.md): where does a package list its commands? |
| `bug_5` | turtlesim | It never prints anything. There is no error either | [Lesson 5](05_subscriber.md): compare with `ros2 topic list` |
| `bug_6` | turtlesim | `ros2 param set /bug_6 speed 1.5` fails | [Lesson 6](06_services_parameters_launch.md): read the error message aloud |
| `bug_7` | the simulation | The robot jerks: it turns, stops, turns, stops | [Lesson 7](07_robot_in_simulation.md): what does the watchdog do? |
| `bug_8` | the simulation | It says 2.7 m, but straight ahead the way is free for 3.4 m | [Lesson 8](08_lidar.md): degrees or radians? |
| `bug_9` | the simulation | It crashes with `IndexError` | [Lesson 9](09_camera.md): which number comes first in a table? |
| `bug_10` | the simulation | It says x = 3.1, but the box is at 3.7 | [Lesson 10](10_model_and_frames.md): on which side of `base_link` is the lidar? |

"The simulation" is `ros2 launch octagon_sim sim.launch.py`.
