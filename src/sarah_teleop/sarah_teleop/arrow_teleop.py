import sys, termios, tty, select
import rclpy
from geometry_msgs.msg import Twist

def read_key(settings):
    tty.setraw(sys.stdin.fileno())
    rlist, _, _ = select.select([sys.stdin], [], [], 0.1)
    seq = ''
    if rlist:
        seq += sys.stdin.read(1)
        while select.select([sys.stdin], [], [], 0.02)[0]:
            seq += sys.stdin.read(1)
    termios.tcsetattr(sys.stdin, termios.TCSADRAIN, settings)
    return seq

def main():
    settings = termios.tcgetattr(sys.stdin)
    rclpy.init()
    node = rclpy.create_node('arrow_teleop')
    pub = node.create_publisher(Twist, '/cmd_vel', 10)
    twist = Twist()
    print("SETAS ou W/A/S/D | ESPACO para | q sai")
    try:
        while rclpy.ok():
            key = read_key(settings)
            if key in ('\x1b[A', '\x1bOA', '[A\x1b', 'w', 'W'):
                twist.linear.x, twist.angular.z = 0.2, 0.0
                print(f"\rFrente   -> lin={twist.linear.x:.2f} ang={twist.angular.z:.2f}   ", end='', flush=True)
            elif key in ('\x1b[B', '\x1bOB', '[B\x1b', 's', 'S'):
                twist.linear.x, twist.angular.z = -0.2, 0.0
                print(f"\rTras     -> lin={twist.linear.x:.2f} ang={twist.angular.z:.2f}   ", end='', flush=True)
            elif key in ('\x1b[D', '\x1bOD', '[D\x1b', 'a', 'A'):
                twist.linear.x, twist.angular.z = 0.0, 0.7
                print(f"\rEsquerda -> lin={twist.linear.x:.2f} ang={twist.angular.z:.2f}   ", end='', flush=True)
            elif key in ('\x1b[C', '\x1bOC', '[C\x1b', 'd', 'D'):
                twist.linear.x, twist.angular.z = 0.0, -0.7
                print(f"\rDireita  -> lin={twist.linear.x:.2f} ang={twist.angular.z:.2f}   ", end='', flush=True)
            elif key == ' ':
                twist.linear.x, twist.angular.z = 0.0, 0.0
                print("\rParado   -> lin=0.00 ang=0.00   ", end='', flush=True)
            elif key in ('q', 'Q', '\x03'):
                print()
                break
            elif key:
                print(f"\rTecla nao mapeada: {repr(key)}   ", end='', flush=True)
            pub.publish(twist)
    finally:
        pub.publish(Twist())
        termios.tcsetattr(sys.stdin, termios.TCSADRAIN, settings)
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
