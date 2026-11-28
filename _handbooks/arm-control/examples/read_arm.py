"""读取右臂角度、有效模式和软件限位。需已运行且可访问的 Dou3 Driver。"""
from dou3_arm_sdk import DEFAULT_DRIVER_ENDPOINT, Dou3ArmFactory, create_dou3_arm_config


def main(endpoint=DEFAULT_DRIVER_ENDPOINT):
    config = create_dou3_arm_config(side="right", driver_endpoint=endpoint, read_only=True)
    with Dou3ArmFactory.create_robot(config) as arm:
        angles = arm.get_joint_angles()
        print("右臂角度 (rad):", angles.value)
        firmware = arm.get_firmware()
        print("可用模式:", firmware["supported_control_modes"])
        print("控制路由:", firmware["control_routes"])
        for index in range(1, 8):
            bounds = arm.get_joint_angle_vel_limits(index)
            print(f"J{index}: [{bounds.lower_rad}, {bounds.upper_rad}] rad")


if __name__ == "__main__":
    main()
