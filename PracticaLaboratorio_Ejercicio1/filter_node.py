import rclpy
from rclpy.node import Node
from geometry_msgs.msg import PoseStamped
from collections import deque
import math
import numpy as np  

class filterNode(Node):
    def __init__(self):
        super().__init__('filter_node')
        self.publisher = self.create_publisher(PoseStamped, '/scan_filtered', 10)
        self.subscriber = self.create_subscription(PoseStamped, '/pose', self.listener_callback, 10)

        self.window_size = 5
        self.x_buffer = deque(maxlen=self.window_size)
        self.y_buffer = deque(maxlen=self.window_size)

    def listener_callback(self, msg):
        self.x_buffer.append(msg.pose.position.x)
        self.y_buffer.append(msg.pose.position.y)

        filtered_x = sum(self.x_buffer) / len(self.x_buffer)
        filtered_y = sum(self.y_buffer) / len(self.y_buffer)

        filtered_msg = PoseStamped()
        filtered_msg.header.stamp = self.get_clock().now().to_msg()
        filtered_msg.pose.position.x = filtered_x
        filtered_msg.pose.position.y = filtered_y

        self.publisher.publish(filtered_msg)
        self.get_logger().info(f"Pose filtrada: x={filtered_x:.2f}, y={filtered_y:.2f}")

def main(args=None):
    rclpy.init(args=args)
    node = filterNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()