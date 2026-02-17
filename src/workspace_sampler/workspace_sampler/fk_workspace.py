import rclpy
import random
import numpy as np

from rclpy.node import Node
from sensor_msgs.msg import JointState
from moveit_msgs.srv import GetPositionFK
from moveit_msgs.msg import RobotState


class FKSampler(Node):

    def __init__(self):
        super().__init__('fk_sampler')

        self.client = self.create_client(GetPositionFK, '/compute_fk')

        while not self.client.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('Waiting for /compute_fk service...')

        self.samples = []
        self.sample_workspace(20000)
        self.save_points()

    def sample_workspace(self, N):

        joint_limits = { #for xarm6, check and change if needed
            "joint1": (-3.1101767270538954, 3.1101767270538954),
            "joint2": (-2.059, 2.0944),
            "joint3": (-3.1101767270538954, 0.19198),
            "joint4": (-3.1101767270538954, 3.1101767270538954),
            "joint5": (-1.69297, 3.1101767270538954),
            "joint6": (-3.1101767270538954, 3.1101767270538954),
        }

        joint_names = list(joint_limits.keys())

        for i in range(N):

            joint_state = JointState()
            joint_state.name = joint_names
            joint_state.position = [
                random.uniform(*joint_limits[name])
                for name in joint_names
            ]

            robot_state = RobotState()
            robot_state.joint_state = joint_state

            request = GetPositionFK.Request()
            request.fk_link_names = ['link_eef']
            request.robot_state = robot_state
            request.header.frame_id = 'link_base'

            future = self.client.call_async(request)
            rclpy.spin_until_future_complete(self, future)

            result = future.result()

            if result is not None and len(result.pose_stamped) > 0:
                pose = result.pose_stamped[0].pose
                self.samples.append([
                    pose.position.x,
                    pose.position.y,
                    pose.position.z
                ])

            if i % 1000 == 0:
                print(f"Sample {i}")

    def save_points(self):
        points = np.array(self.samples)
        np.savetxt("workspace_points.csv", points, delimiter=",")
        print("Saved workspace_points.csv")
        print("Max radial reach:",
              np.max(np.linalg.norm(points, axis=1)))


def main():
    rclpy.init()
    node = FKSampler()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
