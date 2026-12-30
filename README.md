# ROS 2 from scratch

Learn ROS 2 step by step, first with a turtle on your screen and later with a simulated robot called Octagon. You don't need a robot or any
ROS experience.

**You need:** a computer that can run Ubuntu 24.04, a little Python (functions and classes), and basic math (angles, x and y).

## Lessons

**Part 1: the basics, with a turtle**

| Lesson | You learn | Exercise |
|---|---|---|
| [0. What we will build](lessons/00_what_we_build.md) | What ROS 2 is for | |
| [1. Install Ubuntu and ROS 2](lessons/01_setup.md) | From Windows to "Hello World" | |
| [2. Nodes and topics](lessons/02_nodes_and_topics.md) | How programs talk to each other | |
| [3. VS Code and GitHub](lessons/03_vscode_and_github.md) | Your editor, and how to send in your work | |
| [4. Your first publisher](lessons/04_publisher.md) | Make the turtle drive a circle | `figure_eight.py` |
| [5. Your first subscriber](lessons/05_subscriber.md) | React to where the turtle is | `distance_meter.py` |
| [6. Services, parameters, launch files](lessons/06_services_parameters_launch.md) | Start and change everything with one command | `small_circle.launch.py` |

**Part 2: a robot and its sensors**

| Lesson | You learn | Exercise |
|---|---|---|
| [7. A robot in simulation](lessons/07_robot_in_simulation.md) | Drive a robot in Gazebo | `square.py` |
| [8. Lidar](lessons/08_lidar.md) | Measure distances all around | `stop_before_wall.py` |
| [9. Camera](lessons/09_camera.md) | Colors, distances and 3D points | `find_orange.py` |
| [10. The robot model and frames](lessons/10_model_and_frames.md) | Where every measurement belongs | `obstacle_position.py` |

Part 3 will find out where the robot is, and draw maps.

**Extra: [fix the bug](lessons/fix_the_bug.md).** One small broken program for each lesson from 4 to 10. Can you repair them all?

## Get your score automatically

1. Make your own copy with **Use this template > Create a new repository**, and keep it **Public**. [Lesson 3](lessons/03_vscode_and_github.md) shows every step.
2. Do an exercise, commit it, and push it to your copy.
3. Open the **Actions** tab of your copy and click the newest run. After a few minutes you see, for example, `figure_eight: 6/8`.

The same page has a link to share your progress on LinkedIn or Facebook, in English or Arabic, and a badge with your progress. Copy its line into any page of yours on GitHub.

There are no deadlines: start any time, and try as often as you like. New lessons come into your copy with **Actions > Get new lessons > Run workflow**.

The same check runs on your computer, in the folder `turtle_basics` or `robot_basics`:

```bash
cd ~/ros2_ws/src/octagon-ros2-tutorials/turtle_basics
python3 -m pytest
```

## License

Copyright 2026 Mohammad S. Alzyout. Licensed under the [Apache License 2.0](LICENSE): you may use, change and share this code, if you keep the
copyright and license notices.
