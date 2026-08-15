import rclpy
from rclpy.node import Node
from status_interfaces.msg import SystemStatus
import psutil
import platform

class SysStatusPub(Node):
    def __init__(self, node_name):
        super().__init__(node_name)
        self.status_publisher_ = self.create_publisher(SystemStatus, 'sys_status', 10)
        self.timers_ = self.create_timer(1.0, self.timer_callback)

    def timer_callback(self):
        cpu_percent = psutil.cpu_percent()              #cpu使用率
        memory_info = psutil.virtual_memory()           #
        net_io_counters = psutil.net_io_counters()

        msg = SystemStatus()
        msg.stamp = self.get_clock().now().to_msg()                 #记录时间戳
        msg.host_name = platform.node()                             #主机名字
        msg.cpu_percent = cpu_percent                               #cpu使用率
        msg.memory_percent = memory_info.percent                    #内存使用率
        msg.memory_total = memory_info.total /1024 / 1024           #内存总大小
        msg.memory_available = memory_info.available /1024 / 1024   #剩余内存
        msg.net_sent = net_io_counters.bytes_sent /1024 / 1024      #网络发送数据总量 1MB = 8Mb
        msg.net_recv = net_io_counters.bytes_recv /1024 / 1024      #网络接收数据总量 MB

        self.get_logger().info(f'发布：{str(msg)}')
        self.status_publisher_.publish(msg)

def main():
    rclpy.init()
    node = SysStatusPub('sys_status_pub')
    rclpy.spin(node)
    rclpy.shutdown()
