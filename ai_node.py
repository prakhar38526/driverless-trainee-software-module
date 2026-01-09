import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class AINode(Node):
    def __init__(self):
        super().__init__('ai_node')

        self.publisher = self.create_publisher(String, 'AI2VCU', 10)
        self.timer = self.create_timer(1.0, self.publish_message)

    def publish_message(self):
        msg = String()
        msg.data = "AI is working"
        self.publisher.publish(msg)


def main(args=None):
    rclpy.init(args=args)
    node = AINode()
    rclpy.spin(node)
    rclpy.shutdown()
