import rclpy
from rclpy.node import Node
from geometry_msgs.msg import PoseStamped, Twist
import math

class ControllerNode(Node):
    def __init__(self):
        super().__init__('controller_node')
        self.sub = self.create_subscription(Twist, '/cmd_vel', self.cmd_callback, 10)
        self.pub = self.create_publisher(PoseStamped, '/pose', 10)

        self.x = 0.0
        self.y = 0.0
        self.theta = 0.0

        self.linear_velocity = 0.0
        self.angular_velocity = 0.0

        # Timer de simulación (10 Hz → cada 0.1 s)
        self.dt = 0.1
        self.timer = self.create_timer(self.dt, self.update_pose)

    def cmd_callback(self, msg):
        self.linear_velocity = msg.linear.x
        self.angular_velocity = msg.angular.z
        self.get_logger().info(
            f"Recibido cmd_vel: linear={self.linear_velocity:.2f}, angular={self.angular_velocity:.2f}"
        )

    def update_pose(self):
        self.theta += self.angular_velocity * self.dt

        self.x += self.linear_velocity * math.cos(self.theta) * self.dt
        self.y += self.linear_velocity * math.sin(self.theta) * self.dt

        pose_msg = PoseStamped()
        pose_msg.header.stamp = self.get_clock().now().to_msg()
        pose_msg.pose.position.x = self.x
        pose_msg.pose.position.y = self.y

        self.get_logger().info(
            f"Pose simulada → x={self.x:.2f}, y={self.y:.2f}, θ={math.degrees(self.theta):.1f}°"
        )

        self.pub.publish(pose_msg)

def main(args=None):
    rclpy.init(args=args)
    node = ControllerNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
