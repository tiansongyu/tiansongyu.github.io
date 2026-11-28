Python 接口速查
====================

``arm`` 表示单侧 ``Dou3ArmClient`` ，``session`` 表示 ``DriverSession`` 。下表是查方法的索引。只读查询的完整例子见 :doc:`observation` ；运动输入和控制模式的对应关系见 :doc:`motion` 。

.. list-table::
   :header-rows: 1
   :widths: 22 43 35

   * - 任务
     - 常用入口
     - 使用时核对
   * - 建立、关闭会话
     - ``arm.connect()`` 、``arm.disconnect()`` ；会话层用 ``session.close()``
     - 观察设备时创建只读客户端；上下文管理器能在退出时清理单臂客户端。
   * - 取得和释放运动控制权
     - ``session.acquire_control()`` 、``session.release_control()``
     - 使用可写会话。一般由 SDK 续租；断线、租约到期及普通释放会触发 Driver 的收尾策略。
   * - 使能与失能
     - ``arm.enable()`` 、``arm.disable()`` ；会话层可在使能请求中指定逻辑控制模式
     - 先确认 Driver 的活动侧、负载支撑和实际反馈。失能会移除驱动力。
   * - 读取位置和状态
     - ``get_joint_angles()`` 、``get_arm_status()`` 、``get_motor_states(i)`` 、``get_joints_enable_status_list()``
     - 同时查看位置、生命周期与时间戳；轴编号 i 的范围为 1–7。
   * - 覆盖哪些控制模式
     - ``get_firmware()`` 、``get_motion_mode()`` 、``get_arm_role()``
     - 三项分别回答固件能力、运动意图和机械臂角色。normal、leader、follower 是角色。
   * - 限位与倍率
     - ``get_joint_angle_vel_limits(i)`` 、``get_joint_acc_limits(i)`` 、``get_flange_vel_acc_limits()`` 、``get_speed_percent()``
     - 关节与法兰的单位不同。读取运行中的值可以发现临时调整。
   * - 坐标和运动学
     - ``get_tcp_pose()`` 、``get_flange_pose()`` 、``fk(q)`` 、``get_ik_joint_angles(pose)``
     - 用当前机械模型、目标参考系和工具偏移解释结果。
   * - 离散与连续运动
     - ``move_j`` 、``move_js`` 、``move_p`` 、``move_l`` 、``move_c`` ；``move_mit`` 、``move_cpv_pos`` 、``move_cpv_vel``
     - 离散运动提交终点或路径，连续控制提交随时间更新的参考。
   * - 取消、软件急停与恢复
     - ``session.cancel_command(command_id)`` 、``arm.electronic_emergency_stop()`` 、``arm.reset_collision_stop()``
     - 取消涉及指定命令；急停和碰撞锁存影响后续命令。先确认根因及支撑，再按对应恢复流程处理。
   * - 读取运动证据
     - ``session.get_command_status(command_id)`` 、``session.wait_command(command_id, timeout_s=...)`` 、``session.stream_state()``
     - 命令状态回答“执行到哪一步”，关节反馈回答“实物在哪里”。SDK 同步方法和异步提交接口的返回类型不同。

双臂只读会话
----------------

下面只查询 Driver 报告的活动侧和两侧的原生能力。已有 Driver 且安装了相应 SDK 时，可在 Python 中运行：

.. code-block:: python

   from dou3_arm_sdk import DriverSession

   session = DriverSession(side="both", read_only=True)
   try:
       session.connect(acquire_control=False)
       state = session.request("get_state")
       print(state["active_arms"])
       for side in ("right", "left"):
           firmware = session.request("get_firmware", target=side)["firmware"]
           print(side, firmware["native_control_modes"], firmware["control_routes"])
   finally:
       session.close()

方法定义和参数签名见 :ref:`src-sdk` 。
