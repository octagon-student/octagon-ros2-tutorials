"""Build settings of this package."""
from setuptools import setup

package_name = 'robot_basics'

setup(
    name=package_name,
    version='0.1.0',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Mohammad S. Alzyout',
    maintainer_email='TODO@example.com',
    description='First programs for a simulated robot.',
    license='Apache-2.0',
    entry_points={
        'console_scripts': [
            # command name = package.file:function
            'there_and_back = robot_basics.there_and_back:main',
            'nearest_obstacle = robot_basics.nearest_obstacle:main',
            'image_center = robot_basics.image_center:main',
            'robot_position = robot_basics.robot_position:main',
            # Your turn. Each command works once you create its file.
            'square = robot_basics.square:main',
            'stop_before_wall = robot_basics.stop_before_wall:main',
            'find_orange = robot_basics.find_orange:main',
            'obstacle_position = robot_basics.obstacle_position:main',
        ],
    },
)
