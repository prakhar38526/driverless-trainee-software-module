import rclpy
from rclpy.node import Node
from std_msgs.msg import String
import time


class VCUNode(Node):
    def __init__(self):
        super().__init__('vcu_node')

        self.subscription = self.create_subscription(
            String,
            'AI2VCU',
            self.callback,
            10
        )

        self.last_time = time.time()
        self.timer = self.create_timer(2.0, self.check_ai)

    def callback(self, msg):
        self.last_time = time.time()
        self.get_logger().info("Message received from AI")

    def check_ai(self):
        if time.time() - self.last_time > 3:
            self.get_logger().info("AI is NOT working")
        else:
            self.get_logger().info("AI is working")


def main(args=None):
    rclpy.init(args=args)
    node = VCUNode()
    rclpy.spin(node)
    rclpy.shutdown()
