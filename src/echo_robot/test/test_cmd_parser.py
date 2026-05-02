import unittest
from geometry_msgs.msg import Twist


def parse_command_logic(text):
    """Logique de parsing extraite pour les tests (sans ROS)."""
    text = text.strip().lower()
    twist = Twist()
    recognized = True

    if text.startswith('avance'):
        parts = text.split()
        twist.linear.x = float(parts[1]) if len(parts) > 1 else 1.0

    elif text.startswith('recule'):
        parts = text.split()
        twist.linear.x = -(float(parts[1]) if len(parts) > 1 else 1.0)

    elif text.startswith('tourne_gauche'):
        parts = text.split()
        twist.angular.z = float(parts[1]) if len(parts) > 1 else 1.0

    elif text.startswith('tourne_droite'):
        parts = text.split()
        twist.angular.z = -(float(parts[1]) if len(parts) > 1 else 1.0)

    elif text == 'stop':
        pass  # tout à zéro

    else:
        recognized = False

    return twist, recognized


class TestCmdParser(unittest.TestCase):

    def test_avance(self):
        twist, ok = parse_command_logic('avance 2.5')
        self.assertTrue(ok)
        self.assertAlmostEqual(twist.linear.x, 2.5)
        self.assertAlmostEqual(twist.angular.z, 0.0)

    def test_recule(self):
        twist, ok = parse_command_logic('recule 1.0')
        self.assertTrue(ok)
        self.assertAlmostEqual(twist.linear.x, -1.0)

    def test_tourne_gauche(self):
        twist, ok = parse_command_logic('tourne_gauche 0.5')
        self.assertTrue(ok)
        self.assertAlmostEqual(twist.angular.z, 0.5)

    def test_tourne_droite(self):
        twist, ok = parse_command_logic('tourne_droite 1.2')
        self.assertTrue(ok)
        self.assertAlmostEqual(twist.angular.z, -1.2)

    def test_stop(self):
        twist, ok = parse_command_logic('stop')
        self.assertTrue(ok)
        self.assertAlmostEqual(twist.linear.x, 0.0)
        self.assertAlmostEqual(twist.angular.z, 0.0)

    def test_valeur_par_defaut(self):
        twist, ok = parse_command_logic('avance')
        self.assertTrue(ok)
        self.assertAlmostEqual(twist.linear.x, 1.0)

    def test_commande_inconnue(self):
        twist, ok = parse_command_logic('bonjour')
        self.assertFalse(ok)


if __name__ == '__main__':
    unittest.main()
