import rclpy
from rclpy.node import Node
from std_msgs.msg import Int32

class SignalProcessor(Node):
    def __init__(self):
        super().__init__('node2')
        self.subscription = self.create_subscription(Int32, '/raw_signal', self.listener_callback, 10)
        self.publisher_ = self.create_publisher(Int32, '/processed_signal', 10)

    def listener_callback(self, msg):
        processed_val = msg.data * 5
        new_msg = Int32()
        new_msg.data = processed_val
        self.publisher_.publish(new_msg)
        self.get_logger().info(f'Processed {msg.data} to {processed_val}')

def main(args=None):
    rclpy.init(args=args)
    rclpy.spin(SignalProcessor())
    rclpy.shutdown()
