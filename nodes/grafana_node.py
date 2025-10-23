
import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32
from influxdb_client import InfluxDBClient, Point, WritePrecision
from influxdb_client.client.write_api import SYNCHRONOUS
from rclpy.qos import QoSProfile, ReliabilityPolicy, HistoryPolicy, DurabilityPolicy
import time


class GrafanaNode(Node):
    def __init__(self):
        super().__init__('grafana_node')

# --- QoS Profile configurado ---
        qos_profile = QoSProfile(
            reliability=ReliabilityPolicy.RELIABLE,
            history=HistoryPolicy.KEEP_LAST,
            depth=10,
            durability=DurabilityPolicy.VOLATILE
        )

        # Suscripción al tópico de temperatura procesada
        self.subscription = self.create_subscription(
            Float32,
            'temperature_celsius',
            self.callback,
            qos_profile
        )




        self.token = "7l_ntBVgw-uGtN3zKy6QDjr4nM6rah1gUTbt_4SyAzzt8ycqFcKF0KuHEBZQFVRU0eC-JkjW3UGFbj5JOi9Yuw=="
        self.org = "wsn_org"
        self.bucket = "wsn_bucket"
        self.client = InfluxDBClient(url="http://influxdb:8086", token=self.token, org=self.org)
        self.write_api = self.client.write_api(write_options=SYNCHRONOUS)
        self.get_logger().info("Conectado correctamente a InfluxDB v2 desde ROS2")

    def callback(self, msg):
        temperature = msg.data
        point = Point("temperature").field("value", temperature)
        self.write_api.write(bucket=self.bucket, org=self.org, record=point)
        self.get_logger().info(f"Temperatura enviada a InfluxDB: {temperature:.2f} °C")

def main(args=None):
    rclpy.init(args=args)
    node = GrafanaNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
