import threading
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from rclpy.exceptions import ROSInterruptException
from numpy import pi
import signal


class Rectangular(Node):
    def __init__(self):
        super().__init__('rectangular')
        self.publisher = self.create_publisher(Twist, '/cmd_vel', 10)
        self.rate = self.create_rate(10)  # 10 Hz

    def move(self):
        desired_velocity = Twist()
        desired_velocity.linear.x = 0.2  # Forward with 0.2 m/s

        for _ in range(50):  # Stop for a brief moment
            self.publisher.publish(desired_velocity)
            self.rate.sleep()
            
        self.rotate90()
        
    def rotate90(self):
        desired_rotation = Twist()
        desired_rotation.angular.z = pi / 2  # Rotate with (pi / 2) rad/s --> 90 deg/s
        
        for _ in range(10):  # Stop for a brief moment
            self.publisher.publish(desired_rotation)
            self.rate.sleep() # 10 * 0.1s = 1s --> theta = (pi / 2) * 1s = (pi / 2) radians

    def stop(self):
        desired_velocity = Twist()
        desired_velocity.linear.x = 0.0  # Send zero velocity to stop the robot
        self.publisher.publish(desired_velocity)

def main():
    def signal_handler(sig, frame):
        rectangular.stop()
        rclpy.shutdown()

    rclpy.init(args=None)
    rectangular = Rectangular()

    signal.signal(signal.SIGINT, signal_handler)
    thread = threading.Thread(target=rclpy.spin, args=(rectangular,), daemon=True)
    thread.start()

    try:
        while rclpy.ok():
            rectangular.move()
    except ROSInterruptException:
        pass


if __name__ == "__main__":
    main()
