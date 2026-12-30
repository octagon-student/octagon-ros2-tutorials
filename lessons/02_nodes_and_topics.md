# 2. Nodes and topics

A **node** is a running program. A **topic** is a named stream of messages between nodes. One node **publishes** (sends) and another
**subscribes** (listens). They never need to know about each other.

## Try it

Open two terminals.

```bash
ros2 run turtlesim turtlesim_node        # terminal 1: a blue window with a turtle
ros2 run turtlesim turtle_teleop_key     # terminal 2: click here, then press the arrow keys
```

Leave both running. In a third terminal, ask ROS 2 what is going on:

```bash
ros2 node list
ros2 topic list
ros2 topic info /turtle1/cmd_vel
```

**You should see** two nodes, `/teleop_turtle` and `/turtlesim`, and a list of topics. The keyboard node publishes to `/turtle1/cmd_vel`, and the
turtle subscribes to it. So `info` shows one publisher and one subscription.

## Look at the messages

```bash
ros2 topic echo --once /turtle1/pose     # where the turtle is
ros2 topic hz /turtle1/pose              # about 60 times a second. Stop with Ctrl+C
```

`x` and `y` are the position. `theta` is the direction in radians: 0 is to the right, and 1.57 is up.

## Drive without the keyboard

Stop the keyboard node with Ctrl+C. Now you publish the message yourself:

```bash
ros2 topic pub --once /turtle1/cmd_vel geometry_msgs/msg/Twist "{linear: {x: 2.0}, angular: {z: 1.5}}"
```

**You should see** the turtle drive a short curve and stop. `linear.x` is forward speed, and `angular.z` is turning speed. The turtle did not
notice that the message came from you and not from the keyboard.

## See the picture

Start the keyboard node again, then run `rqt_graph`. Choose **Nodes/Topics (active)** and press the refresh button.

## Your turn

Make the turtle drive **backward and to the right** with one `ros2 topic pub` command. Which two numbers must be negative? Try it and see
whether you were right.

Next: [VS Code and GitHub](03_vscode_and_github.md).
