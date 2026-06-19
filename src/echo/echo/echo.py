import rclpy
from rclpy.node import Node

from std_msgs.msg import String


class Echo(Node):

    def __init__(self):
        super().__init__('echo')
        self.subscription = self.create_subscription(
            String,
            'talk',
            self.listener_callback,
            10)
        self.subscription  # prevent unused variable warning
        self.publisher_ = self.create_publisher(String, 'echo', 10)
    
    def listener_callback(self, msg):
        self.publisher_.publish(msg)


def main(args=None):
    rclpy.init(args=args)

    echo_node = Echo()

    rclpy.spin(echo_node)

    # Destroy the node explicitly
    # (optional - otherwise it will be done automatically
    # when the garbage collector destroys the node object)
    echo_node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()