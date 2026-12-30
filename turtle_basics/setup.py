"""Build settings of this package."""
from glob import glob

from setuptools import setup

package_name = 'turtle_basics'

setup(
    name=package_name,
    version='0.1.0',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch', glob('launch/*.launch.py')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Mohammad S. Alzyout',
    maintainer_email='TODO@example.com',
    description='First ROS 2 programs, with the turtle simulator.',
    license='Apache-2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            # command name = package.file:function
            'circle = turtle_basics.circle:main',
            'wall_alarm = turtle_basics.wall_alarm:main',
            'circle_params = turtle_basics.circle_params:main',
            # Your turn. Each command works once you create its file.
            'figure_eight = turtle_basics.figure_eight:main',
            'distance_meter = turtle_basics.distance_meter:main',
        ],
    },
)
