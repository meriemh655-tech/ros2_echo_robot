import rclpy
from rclpy.node import Node
from std_msgs.msg import String
from geometry_msgs.msg import Twist
from std_srvs.srv import Trigger  # ✅ retourne success + message string


class CmdParserNode(Node):
    def __init__(self):
        super().__init__('cmd_parser')

        self.subscriber = self.create_subscription(
            String, '/cmd_text', self.parse_command, 10)

        self.publisher = self.create_publisher(Twist, '/robot_response', 10)

        self.history = []

        # ✅ Service Trigger : pas de requête, retourne success + message
        self.srv = self.create_service(
            Trigger, '/get_history', self.get_history_callback)

        self.get_logger().info('✅ cmd_parser démarré...')

    def parse_command(self, msg):
        text = msg.data.strip().lower()
        twist = Twist()
        recognized = True

        if text.startswith('avance'):
            parts = text.split()
            n = float(parts[1]) if len(parts) > 1 else 1.0
            twist.linear.x = n

        elif text.startswith('recule'):
            parts = text.split()
            n = float(parts[1]) if len(parts) > 1 else 1.0
            twist.linear.x = -n

        elif text.startswith('tourne_gauche'):
            parts = text.split()
            a = float(parts[1]) if len(parts) > 1 else 1.0
            twist.angular.z = a

        elif text.startswith('tourne_droite'):
            parts = text.split()
            a = float(parts[1]) if len(parts) > 1 else 1.0
            twist.angular.z = -a

        elif text == 'stop':
            pass

        else:
            recognized = False
            self.get_logger().warn(f'⚠️  Commande non reconnue : "{text}"')

        if recognized:
            self.publisher.publish(twist)
            self._add_to_history(text)
            self.get_logger().info(f'✅ Commande exécutée : {text}')

    def _add_to_history(self, cmd):
        self.history.append(cmd)
        if len(self.history) > 10:
            self.history.pop(0)

    def get_history_callback(self, request, response):
        if self.history:
            # Retourne les commandes numérotées dans le champ message
            lines = [f'{i+1}. {cmd}' for i, cmd in enumerate(self.history)]
            response.message = '\n'.join(lines)
        else:
            response.message = 'Aucune commande dans l\'historique.'
        response.success = True
        return response


def main(args=None):
    rclpy.init(args=args)
    node = CmdParserNode()
    rclpy.spin(node)
    rclpy.shutdown()


if __name__ == '__main__':
    main()
