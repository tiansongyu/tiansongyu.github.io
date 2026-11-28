版本与源码索引
=====================

本手册的 Dou3 方法名、参数和模式映射依据下列检出版本整理。读者有相应项目源码时，可按路径和函数名复核；现场结果以该设备的固件能力、当前生效的限位及反馈为准。手册中的练习数据用于教学。

.. _src-sdk:

Python SDK 0.6.0
-------------------

版本标识 ``466e1bf`` ，仓库 ``dou3_arm_sdk`` 。

* ``src/dou3_arm_sdk/client.py`` 中的 ``Dou3ArmClient`` 定义单臂方法、参数、使能检查与返回类型。
* ``src/dou3_arm_sdk/session.py`` 中的 ``DriverSession`` 定义只读会话、控制租约、状态流、轨迹提交与取消。
* ``src/dou3_arm_sdk/readings.py`` 和 ``_client_values.py`` 给出反馈字段、位姿表示及单位换算。
* 项目配套说明位于 ``docs/reference/python-api.md`` 和 ``docs/reference/protocol.md`` 。

.. _src-driver:

Driver 0.4.0
----------------

版本标识 ``6e067d6`` ，仓库 ``dou3_arm_driver`` 。

* ``src/dou3_arm_driver/core/models.py`` 定义电机控制模式；``core/operation.py`` 定义产品运动意图。
* ``core/robot/joint_motion.py`` 实现关节计划与到位检查；``core/robot/commands.py`` 实现笛卡尔和连续控制。
* ``core/collision.py`` 定义冲击、堵转和绝对力矩触发条件。可对照 ``docs/reference/safety.md`` 与 ``docs/reference/firmware-profiles.md`` 核查配置边界。

.. _src-ros:

ROS 2 接口及背景资料
-----------------------

Dou3 适配器代码在 SDK 仓库的 ``ros2/dou3_arm_ctrl/dou3_arm_ctrl/driver_node.py`` 和 ``sdk_bridge.py`` ，接口说明在 ``docs/guides/ros2.md`` 。

* `ROS 2 Humble：Actions <https://github.com/ros2/ros2_documentation/blob/humble/source/Concepts/Basic/About-Actions.rst>`_ 解释目标、反馈、结果与取消。
* `ROS 2 Humble：JointTrajectory 消息 <https://github.com/ros2/common_interfaces/blob/humble/trajectory_msgs/msg/JointTrajectory.msg>`_ 定义关节名及有时间顺序的轨迹点。
* `ROS REP 103 <https://github.com/ros-infrastructure/rep/blob/master/rep-0103.rst>`_ 定义单位和坐标系约定。
