import rclpy
from rclpy.node import Node
from std_msgs.msg import Int32
import serial

class SensorNode(Node):
    def __init__(self):
        super().__init__('sensor_node')
        # Puerto de Arduino
        self.ser = serial.Serial('/dev/ttyACM0', 9600,timeout=1)
        # Topic sensor_data
        self.publisher_ = self.create_publisher(Int32, 'sensor_data', 10)
        # Timer para publicar cada 1 segundo
        self.timer = self.create_timer(1.0, self.publish_data)

    def publish_data(self):
        line = self.ser.readline().decode('utf-8').strip()
        if line.isdigit():  # asegurarse que es solo números
            value = int(line)
            msg = Int32()
            msg.data = value
            self.publisher_.publish(msg)
            self.get_logger().info(f'Publicando crudo: {value}')
        else:
            self.get_logger().warn(f'Dato inválido: "{line}"')

def main(args=None):
    rclpy.init(args=args)
    node = SensorNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()



