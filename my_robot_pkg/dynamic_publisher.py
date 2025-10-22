import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class DynamicPublisher(Node):
    def __init__(self):
        super().__init__('dynamic_publisher')
        self.declare_parameter('initial_rate', 1.0)   # Hz
        rate = self.get_parameter('initial_rate').value
        self.current_period = 1.0 / rate               # seconds

        self.publisher_ = self.create_publisher(String, 'chatter', 10)
        self.timer = self.create_timer(self.current_period, self.publish_message)
        self.create_subscription(String, 'feedback', self.feedback_callback, 10)

        self.msg_count = 0
        self.get_logger().info(f"Publishing at {1/self.current_period:.2f} Hz")

    def publish_message(self):
        msg = String()
        msg.data = f"Message {self.msg_count}"
        self.publisher_.publish(msg)
        self.msg_count += 1

    def feedback_callback(self, msg):
        if msg.data == "backlog" and self.current_period < 2.0:  # slow down
            self.current_period += 0.2
        elif msg.data == "ok" and self.current_period > 0.2:     # speed up
            self.current_period -= 0.2

        self.timer.cancel()
        self.timer = self.create_timer(self.current_period, self.publish_message)
        self.get_logger().warn(f"Adjusted to {1/self.current_period:.2f} Hz")
        

def main():
    rclpy.init()
    node = DynamicPublisher()
    rclpy.spin(node)
    rclpy.shutdown()
