from setuptools import find_packages, setup

package_name = 'pe_pubsub'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='paulinho',
    maintainer_email='paulinho@todo.todo',
    description='TODO: Package description',
    license='Apache-2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'sensor_node = pe_pubsub.sensor_node:main',
            'filter_node = pe_pubsub.filter_node:main',
            'planner_node = pe_pubsub.planner_node:main',
            'controller_node = pe_pubsub.controller_node:main',
        ],
    },
)
