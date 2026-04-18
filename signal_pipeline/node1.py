import rclpy
from rclpy.node import Node
from std_msgs.msg import Int32

class RawSignalPublisher(Node):
    def __init__(self):
        super().__init__('node1')
        self.publisher_ = self.create_publisher(Int32, '/raw_signal', 10)
        self.timer = self.create_timer(1.0, self.timer_callback)
        self.counter = 2

    def timer_callback(self):
        msg = Int32()
        msg.data = self.counter
        self.publisher_.publish(msg)
        self.get_logger().info(f'Publishing: {msg.data}')
        self.counter += 2

def main(args=None):
    rclpy.init(args=args)
    rclpy.spin(RawSignalPublisher())
    rclpy.shutdown()
