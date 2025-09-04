from ucb_interfaces.srv import Ie2
import numpy as np

import rclpy
from rclpy.node import Node

def matrixrotx(angle):
  angle=np.deg2rad(angle)
  rot_array = np.array([[1, 0, 0, 0],
                        [0, np.cos(angle), -np.sin(angle), 0],
                        [0, np.sin(angle), np.cos(angle), 0],
                        [0, 0, 0, 1]])
  return rot_array

def matrixroty(angle):
  angle=np.deg2rad(angle)
  rot_array = np.array([[np.cos(angle), 0, np.sin(angle), 0],
                        [0, 1, 0, 0],
                        [-np.sin(angle), 0, np.cos(angle), 0],
                        [0, 0, 0, 1]])
  return rot_array

def matrixrotz(angle):
    angle = np.deg2rad(angle)
    rot_array = np.array([[np.cos(angle), -np.sin(angle), 0, 0],
                          [np.sin(angle),  np.cos(angle), 0, 0],
                          [0, 0, 1, 0],
                          [0, 0, 0, 1]])
    return rot_array

def traslationz(z):
    tras_array = np.array([[1, 0, 0, 0],
                           [0, 1, 0, 0],
                           [0, 0, 1, z],
                           [0, 0, 0, 1]])
    return tras_array

class MinimalService(Node):

    def __init__(self):
        super().__init__('service')
        self.srv = self.create_service(Ie2, 'Rotations_and_Translations', self.service_Ie2_callback)

    def service_Ie2_callback(self, request, response):

        matrizRx = matrixrotx(request.phi1)
        matrizRy1 = matrixroty(request.phi2)
        matrizRy2 = matrixroty(request.phi3)
        matrizTz1 = traslationz(-69.5)
        matrizTz2 = traslationz(-71.5)

        m = matrizRx @ matrizRy1 @ matrizTz1 @ matrizRy2 @ matrizTz2

        response.x = float(m[0][3])
        response.y = float(m[1][3])
        response.z = float(m[2][3])

        self.get_logger().info(
            f"=> ({response.x:.3f}, {response.y:.3f}, {response.z:.3f})"
        )
        return response


def main():
    rclpy.init()

    minimal_service = MinimalService()

    rclpy.spin(minimal_service)

    rclpy.shutdown()


if __name__ == '__main__':
    main()