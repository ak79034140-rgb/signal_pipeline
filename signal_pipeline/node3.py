import rclpy
from rclpy.node import Node
from std_msgs.msg import Int32

class SignalOutput(Node):
    def __init__(self):
        super().__init__('node3')
        self.subscription = self.create_subscription(Int32, '/processed_signal', self.callback, 10)

    def callback(self, msg):
        final_result = msg.data + 10
        self.get_logger().info(f'FINAL OUTPUT: {final_result}')

def main(args=None):
    rclpy.init(args=args)
    rclpy.spin(SignalOutput())
    rclpy.shutdown()
