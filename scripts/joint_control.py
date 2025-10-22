import rclpy
from rclpy.node import Node
from sensor_msgs.msg import JointState
from std_msgs.msg import Header

rclpy.init()
node = Node('joint_publisher')
pub = node.create_publisher(JointState, 'joint_states', 10)

msg = JointState()
msg.name = ['joint1', 'joint2']
msg.position = [0.0, 0.0]

print("Enter joint angles in radians (e.g., 0.5 -0.3) or 'q' to quit")

while rclpy.ok():
    user_input = input("Joint angles> ")
    if user_input.lower() == 'q':
        break
    try:
        angles = [float(a) for a in user_input.strip().split()]
        if len(angles) != 2:
            print("Enter exactly 2 numbers")
            continue
        msg.position = angles
        msg.header = Header()
        msg.header.stamp = node.get_clock().now().to_msg()
        pub.publish(msg)
    except ValueError:
        print("Invalid input. Use numbers.")
