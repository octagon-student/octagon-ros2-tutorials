# 1. Install Ubuntu and ROS 2

You need no ROS experience. At the end, two ROS 2 programs talk to each other on your computer.

**How well tested is this?** In December 2026, steps 3 to 6 were run from start to finish on an empty virtual computer, with Ubuntu 24.04.5
and Secure Boot on. Its disk was laid out like a Windows disk, but held no real Windows. An earlier version of all steps was used on a Lenovo Legion 5 with Windows.

**Back up your files first.** Steps 1 to 4 change your disk. Already have Ubuntu 24.04? Go to step 5.

## 1. Prepare Windows

1. **Turn off disk encryption.** Go to Settings > Privacy & security > Device encryption, save your recovery key, then switch it off, and wait until it finishes.
   No such page? Search Windows for *BitLocker*.
   If you skip this, Windows may ask for a recovery key and lock you out. On a work or school computer, ask the owner first.
2. **Turn off fast startup.** Press Win + R and run `powercfg.cpl`. Click *Choose what the power buttons do*, then *Change settings
   that are currently unavailable*, untick *Turn on fast startup*, and save.
3. **Make free space.** Right-click the Start button and open *Disk Management*. Right-click `C:` and choose *Shrink Volume*. Enter the
   size in MB: `102400` gives 100 GB, enough for this course. Leave the new space "Unallocated".

## 2. Make the USB stick

Everything on the USB stick will be erased. It must hold at least 8 GB.

1. Download the **Ubuntu 24.04 desktop** file (its name ends in `desktop-amd64.iso`) from <https://releases.ubuntu.com/24.04/>. A newer Ubuntu
   version will not work with ROS 2 Jazzy.
2. Download [Rufus](https://rufus.ie) and open it. Choose your USB stick and the Ubuntu file, then *GPT* and *UEFI (non CSM)*.
3. Click *Start*. If it asks, choose *Write in ISO Image mode (Recommended)*. Wait for *READY*.

## 3. Start from the USB stick

The keys below are for Lenovo Legion laptops. For another computer, search for its name and "boot menu key".

1. Leave the stick in the computer and restart. Press **F12** repeatedly, and choose the USB stick. (Often **F9** on HP.)
2. Ubuntu works with *Secure Boot* on. Only if your computer refuses the stick: press **F2** while it starts, set *Secure Boot* to *Disabled* under
   *Security*, and press **F10** to save.

## 4. Install Ubuntu

1. Choose *Try or Install Ubuntu*. Choose your language and keyboard, and connect to the internet. You can skip the installer update. Then
   choose *Install Ubuntu*, *Interactive installation* and *Default selection*.
2. Tick *Install third-party software for graphics and Wi-Fi hardware*, and the box for media formats.
3. Choose ***Install Ubuntu alongside Windows***. Do **not** choose *Erase disk*: it deletes Windows and your files.
   No *alongside*? Close the installer. Usually the encryption is still on, or there is no unallocated space. Go back to step 1.
4. Finish, remove the USB stick, and restart. A menu now lets you choose Ubuntu or Windows.
5. Only if the installer asked for a Secure Boot password: a blue page appears. Press any key within ten seconds, then choose *Enroll MOK*,
   *Continue*, *Yes*, type that password, and reboot.

**You should see:** `lsb_release -d` in a terminal (Ctrl + Alt + T) prints `Ubuntu 24.04` and a number.

## 5. Install ROS 2 Jazzy

These commands follow the [official guide](https://docs.ros.org/en/jazzy/Installation/Ubuntu-Install-Debs.html). Paste one block at a time.

```bash
sudo apt update && sudo apt upgrade -y
sudo apt install -y software-properties-common curl git
sudo add-apt-repository -y universe
```

**Does Ubuntu offer an upgrade to 26.04? Click *Don't Upgrade*.** ROS 2 Jazzy is made for 24.04.

Tell Ubuntu where to find ROS 2:

```bash
VERSION=$(curl -fsSL -o /dev/null -w '%{url_effective}' https://github.com/ros-infrastructure/ros-apt-source/releases/latest | awk -F/ '{print $NF}')
curl -fL -o /tmp/ros2-apt-source.deb "https://github.com/ros-infrastructure/ros-apt-source/releases/download/$VERSION/ros2-apt-source_$VERSION.noble_all.deb"
sudo dpkg -i /tmp/ros2-apt-source.deb
```

Install it. This downloads several GB:

```bash
sudo apt update
sudo apt install -y ros-jazzy-desktop ros-dev-tools
```

Load ROS 2 in every new terminal, and make a **workspace**, the folder for your own programs:

```bash
cat >> ~/.bashrc <<'EOF'
if [ -f /opt/ros/jazzy/setup.bash ]; then source /opt/ros/jazzy/setup.bash; fi
if [ -f ~/ros2_ws/install/setup.bash ]; then source ~/ros2_ws/install/setup.bash; fi
export ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST
EOF
mkdir -p ~/ros2_ws/src
```

Run that block only once. Its third line keeps ROS messages on your own computer.

## 6. Test ROS 2

Close the terminal and open two new ones.

| Terminal | Run | You should see |
|---|---|---|
| 1 | `ros2 run demo_nodes_cpp talker` | `Publishing: 'Hello World: 1'` |
| 2 | `ros2 run demo_nodes_py listener` | `I heard: [Hello World: 1]` |

Stop both with Ctrl + C. **ROS 2 is ready.** Continue with [lesson 2](02_nodes_and_topics.md).

### If it does not work

- **Windows shows the wrong time after you used Ubuntu:** run `timedatectl set-local-rtc 1` once in Ubuntu.
- **`ros2: command not found`:** open a new terminal, and check the last block of step 5.
- **Windows is missing in the start menu:** your files are still there. Press the boot menu key and choose *Windows Boot Manager*.

## 7. Optional: ROS 1 on the same computer

Skip this unless you have old ROS 1 programs to run. ROS 1 Noetic is no longer supported, and Ubuntu 24.04 has no packages for it. So we run
it in a **container**: a small Ubuntu 20.04 inside your Ubuntu 24.04. Jazzy stays outside and is not changed.

On your normal system:

```bash
sudo apt install -y distrobox docker.io
sudo usermod -aG docker $USER
newgrp docker
distrobox create --name ros1 --image ubuntu:20.04
distrobox enter ros1
```

Your container shares your home folder, so tell it to load ROS 1 instead of ROS 2. Run this once, on your normal system.
The container may then print one harmless `not found` line about Jazzy when it opens.

```bash
cat >> ~/.bashrc <<'EOF'
if [ -f /.dockerenv ] || [ -f /run/.containerenv ]; then
    unset ROS_DISTRO AMENT_PREFIX_PATH COLCON_PREFIX_PATH CMAKE_PREFIX_PATH PYTHONPATH LD_LIBRARY_PATH
    if [ -f /opt/ros/noetic/setup.bash ]; then source /opt/ros/noetic/setup.bash; fi
fi
EOF
```

The `docker` group gives your user full control of the computer, so use it only on your own machine. The first `enter` takes a few
minutes and may ask you to choose a password for the container.

Your prompt now ends in `@ros1`. **Inside the container:**

```bash
sudo apt update
sudo apt install -y curl gnupg2 build-essential
echo "deb http://packages.ros.org/ros/ubuntu focal main" | sudo tee /etc/apt/sources.list.d/ros-latest.list
curl -s https://raw.githubusercontent.com/ros/rosdistro/master/ros.asc | sudo apt-key add -
sudo apt update
sudo apt install -y ros-noetic-desktop-full
```

It takes 30 to 60 minutes. If it asks for a keyboard, choose English (US) with the arrow keys, then Tab and Enter. Type `exit` when done.

Test it in three terminals. Run `distrobox enter ros1` first in each:

| Terminal | Run | You should see |
|---|---|---|
| 1 | `roscore` | `started core service [/rosout]` |
| 2 | `rosrun turtlesim turtlesim_node` | A blue window with a turtle |
| 3 | `rosrun turtlesim turtle_teleop_key` | The arrow keys move the turtle |

### Using both

| | ROS 2 Jazzy | ROS 1 Noetic |
|---|---|---|
| Where | A normal terminal | After `distrobox enter ros1` |
| Check with `echo $ROS_DISTRO` | `jazzy` | `noetic` |
| Workspace | `~/ros2_ws`, built with `colcon build` | `~/ros1_ws`, built with `catkin_make` |

- The container shares your home folder, so both can see the same files. Never build one version's workspace with the other.
- Never load both in one terminal.
- ROS 1 and ROS 2 programs do not hear each other. This setup is for running and reading old code while you move it to ROS 2.
