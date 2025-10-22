import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class SmartSubscriber(Node):
    def __init__(self):
        super().__init__('smart_subscriber')
        self.create_subscription(String, 'chatter', self.callback, 10)
        self.publisher_feedback = self.create_publisher(String, 'feedback', 10)
        self.last_msg_time = self.get_clock().now()
        self.threshold = 0.7  # seconds delay tolerance

    def callback(self, msg):
        now = self.get_clock().now()
        delay = (now - self.last_msg_time).nanoseconds / 1e9
        self.last_msg_time = now

        if delay > self.threshold:
            fb = "backlog"
        else:
            fb = "ok"
            
        feedback = String()
        feedback.data = fb
        self.publisher_feedback.publish(feedback)
        self.get_logger().info(f"Received: {msg.data}  | Feedback: {fb}")

def main():
    rclpy.init()
    node = SmartSubscriber()
    rclpy.spin(node)
    rclpy.shutdown()
