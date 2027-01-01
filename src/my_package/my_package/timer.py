import rclpy
from rclpy.node import Node

def main():
    rclpy.init()
    node = Node('my_timer_node')

    # every 1 second, print log message
    node.create_timer(1.0, lambda: node.get_logger().info('Timer callback triggered'))

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()