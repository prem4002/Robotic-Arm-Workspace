import rclpy
from rclpy.node import Node
import random
import numpy as np

from moveit_commander import RobotCommander
from moveit_commander import MoveGroupCommander

class Workspace_sampler(Node):

    def __init__(self):
        super().__init__('workspace_sampler')

        self.robot = RobotCommander()
        self.group = MoveGroupCommander("xarm6")  #check group name and change accordingly

        self.joint_names = self.group.get_active_joints()
        self.joint_limits = self.robot.get_joint_limits()

        self.samples = []

        self.sample_workspace(20000)   #change points as needed
        self.save_points()

    def sample_workspace(self, n_samples):

        for _ in range(n_samples):

            joint_values = []

            for name in self.joint_names:
                limits = self.joint_limits[name]
                q = random.uniform(limits.min_position,
                                   limits.max_position)
                joint_values.append(q)

            self.group.set_joint_value_target(joint_values)

            pose = self.group.get_current_pose().pose

            self.samples.append([
                pose.position.x,
                pose.position.y,
                pose.position.z
            ])

    def save_points(self):
        np.savetxt("workspace_points.csv",
            np.array(self.samples),
                delimiter=",")


def main():
    rclpy.init()
    node = Workspace_sampler()
    rclpy.shutdown()

if __name__ == "__main__":
    main()