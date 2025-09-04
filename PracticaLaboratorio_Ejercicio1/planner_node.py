import rclpy
from rclpy.node import Node
from geometry_msgs.msg import PoseStamped, Twist
import math

class PlannerNode(Node):
    def __init__(self):
        super().__init__('planner_node')
        self.sub = self.create_subscription(PoseStamped, '/scan_filtered', self.callback, 10)
        self.pub = self.create_publisher(Twist, '/cmd_vel', 10)

        self.safe_distance = 1 

    def callback(self, msg):
        # Obtener posición del obstáculo
        x = msg.pose.position.x
        y = msg.pose.position.y

        # Calcular distancia euclidiana
        distance = math.sqrt(x**2 + y**2)

        twist_msg = Twist()

        if distance < self.safe_distance:
            twist_msg.linear.x = 0.0
            twist_msg.angular.z = 0.5
            self.get_logger().info(f"Obstáculo cercano ({distance:.2f} m). Girando...")
        else:
            twist_msg.linear.x = 0.5
            twist_msg.angular.z = 0.0
            self.get_logger().info(f"Camino libre ({distance:.2f} m). Avanzando...")

        self.pub.publish(twist_msg)

def main(args=None):
    rclpy.init(args=args)
    node = PlannerNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()