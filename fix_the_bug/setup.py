"""Build settings of this package."""
from setuptools import setup

package_name = 'fix_the_bug'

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
    description='Small broken programs to repair, one for each lesson.',
    license='Apache-2.0',
    entry_points={
        'console_scripts': [
            # command name = package.file:function
            'bug_5 = fix_the_bug.bug_5:main',
            'bug_6 = fix_the_bug.bug_6:main',
            'bug_7 = fix_the_bug.bug_7:main',
            'bug_8 = fix_the_bug.bug_8:main',
            'bug_9 = fix_the_bug.bug_9:main',
            'bug_10 = fix_the_bug.bug_10:main',
        ],
    },
)
