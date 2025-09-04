import sys

from ucb_interfaces.srv import Ie2
import rclpy
from rclpy.node import Node
import numpy as np


class MinimalClientAsync(Node):

    def __init__(self):
        super().__init__('client')
        self.cli = self.create_client(Ie2, 'Rotations_and_Translations')
        while not self.cli.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('service not available, waiting again...')
        self.req = Ie2.Request()

    def send_request(self, phi1, phi2, phi3):
        self.req.phi1 = phi1
        self.req.phi2 = phi2
        self.req.phi3 = phi3
        return self.cli.call_async(self.req)


def main():
    rclpy.init()
    minimal_client = MinimalClientAsync()

    phi1 = int(sys.argv[1])
    phi2 = int(sys.argv[2])
    phi3 = int(sys.argv[3])

    future = minimal_client.send_request(phi1, phi2, phi3)
    rclpy.spin_until_future_complete(minimal_client, future)

    response = future.result()
    
    minimal_client.get_logger().info(
        f"Respuesta del servicio: fx={response.x:.3f}, fy={response.y:.3f}, fz={response.z:.3f}"
    )

    minimal_client.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()