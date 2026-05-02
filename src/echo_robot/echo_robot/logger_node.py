import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from std_msgs.msg import String
import os
from datetime import datetime


class LoggerNode(Node):
    def __init__(self):
        super().__init__('logger_node')

        log_dir = os.path.expanduser('~/ros2_echo_robot/logs')
        os.makedirs(log_dir, exist_ok=True)
        log_file = os.path.join(log_dir, 'robot_log.txt')

        self.file = open(log_file, 'a')
        self.get_logger().info(f'📝 Logger actif → {log_file}')

        self.sub_cmd = self.create_subscription(
            String, '/cmd_text', self.log_cmd, 10)

        self.sub_resp = self.create_subscription(
            Twist, '/robot_response', self.log_response, 10)

    def log_cmd(self, msg):
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        line = f'[{timestamp}] CMD: {msg.data}\n'
        self.file.write(line)
        self.file.flush()

    def log_response(self, msg):
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        line = (f'[{timestamp}] RESPONSE: '
                f'linear.x={msg.linear.x:.2f}, angular.z={msg.angular.z:.2f}\n')
        self.file.write(line)
        self.file.flush()

    def destroy_node(self):
        self.file.close()
        super().destroy_node()


def main(args=None):
    rclpy.init(args=args)
    node = LoggerNode()
    rclpy.spin(node)
    rclpy.shutdown()


if __name__ == '__main__':
    main()
