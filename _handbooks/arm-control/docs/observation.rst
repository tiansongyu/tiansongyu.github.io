第一次只读观察
======================

先读角度，再查这台机械臂能接收哪些指令。准备好已安装 Dou3 SDK 的 Python 环境，以及已经运行的 Driver。默认地址是本机回环端口 ``tcp://127.0.0.1:7633`` 。示例只建立观察会话。

.. literalinclude:: ../examples/read_arm.py
   :language: python

输出的第一行应有七个以弧度表示的角度。第二、三行给出允许的模式与实际执行路由。后面的七行是各关节上下限。改成 ``side="left"`` 可以读另一侧。某个端点为 ``None`` 时，该端点没有有效标定值。连接超时先核对 Driver 地址和服务状态。

怎么读反馈
-------------

.. list-table::
   :header-rows: 1
   :widths: 27 35 38

   * - 要回答的问题
     - 单臂接口
     - 返回信息
   * - 现在各关节在哪里？
     - ``get_joint_angles()``
     - ``.value`` 是 J1–J7 的角度元组，另有采样时间。
   * - 某轴是否失能或故障？
     - ``get_motor_states(1)``
     - 在 ``.value`` 中看 ``lifecycle`` 、位置、速度、力矩及温度。缺失值需单独处理。
   * - 工具尖端在哪里？
     - ``get_tcp_pose()``
     - 看返回位姿的参考坐标系和工具偏移。裸法兰位姿用 ``get_flange_pose()`` 。
   * - 有何保护记录？
     - ``get_collision_protection_status()``
     - 查看锁存状态、配置行为、触发时实际行为及最近事件。
   * - 想连续记录一段运动？
     - ``stream_state(rate_hz=...)``
     - 按帧记录状态与时间戳；提前结束时关闭迭代器，再关闭会话。

角度、单位和时钟
-------------------

单臂高层查询使用关节编号 1–7。工作台全局 Motor 0–6 对应右臂 J1–J7，Motor 7–13 对应左臂 J1–J7。角度用 rad，角速度用 rad/s，位置用 m，力矩用 N·m。将角度显示成度可用 ``math.degrees(q)`` 。

判断一帧有多旧时，在同一帧里用 Driver 的 ``observed_at_monotonic_ns`` 减去关节的 ``feedback_monotonic_ns`` ，再除以一百万得到毫秒。缺失或顺序异常的时间戳应记录为无效。跨机器不能直接相减两台主机的单调时钟。SDK 会话还提供映射到客户端时钟的状态时间及收到回复的时间。

核对依据见 :ref:`src-sdk` 。ROS 坐标和 SI 单位约定见 `REP 103 原文 <https://github.com/ros-infrastructure/rep/blob/master/rep-0103.rst>`_ 。
