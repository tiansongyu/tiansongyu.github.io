双臂、ROS 2 与运动完成条件
================================

十四个数怎么排
---------------

单臂 ``Dou3ArmClient`` 接收七轴向量。若左右臂要在同一段规划时长内到达，使用作用范围为 ``both`` 的会话，将两侧目标放进同一个请求。顺序固定为右 J1–J7，随后左 J1–J7；两台电机在各自 CAN 总线上使用相同地址时，侧别也是识别信息。

下面只构造请求数据。这个例子便于检查形状和单位，运行它不会连接 Driver。

.. code-block:: python

   right_rad = [0.0] * 7
   left_rad = [0.0] * 7
   target = right_rad + left_rad
   assert len(target) == 14
   motion = {
       "target": "both",
       "joints_rad": target,
       "duration_s": 6.0,
   }

会话级 ``request("move_js", ...)`` 接收上述字段。跨臂动作使用同一条 Driver 规划；先后调用两个单臂客户端会引入两次独立调度，还可能争用控制租约。多个时刻的路点可查 ``submit_trajectory()`` 、``wait_command()`` 和 ``cancel_command()`` 。流式 MIT 参考可查 ``move_mit_positions()`` 和 ``stream_mit_positions()`` 。选择前先核对当前控制路由。

同一个任务有三只时钟
----------------------

以“回到零位，保持五秒，再返回起点”为例：

#. 记录两臂各自的起点，确认 14 轴反馈新鲜、范围正确、现场路径可行。
#. 提交 14 轴零目标。**规划时长** 决定目标沿途如何变化。
#. 轨迹命令返回后读取各轴位置与速度。**到位窗口** 用来等待实物收敛。
#. 全部关节达到要求后启动 **保持计时**。在这五秒内继续检查位置、速度、反馈年龄和保护状态。
#. 返回先前记录的 14 轴起点。根据硬件支撑和现场流程确认最终状态。

``0 rad`` 表示标定坐标中的关节零位。将关节移到零位与写入新的编码器零点是两种操作；后者属于维护工作台，会改变坐标基准。左臂单个关节超差，就足以使一个要求 14 轴全部到位的任务停止。两侧都在软件限位内，仍需检查手臂相互之间、工具和周边工装之间的间隙。

接入 ROS 2 时如何选择
-------------------------

.. list-table::
   :header-rows: 1
   :widths: 22 40 38

   * - 对象
     - Dou3 示例（相对节点命名空间）
     - 适用任务
   * - 话题
     - ``feedback/joint_states`` 、``control/move_js``
     - 订阅角度反馈、发送已命名关节目标。消息发布成功后仍要看反馈。
   * - 服务
     - ``get_dou3_arm_status`` 、``sdk/call``
     - 查询状态或执行一次指定 SDK 调用。服务返回时检查成功标志与错误信息。
   * - 动作
     - ``bimanual_controller/follow_joint_trajectory``
     - 在具备双臂动作服务的部署中，提交带时间点的轨迹、观察反馈、取得结果或取消。可与 MoveIt 配合。

使用实际命名空间补全名称。双臂消息应列全 ``right_joint_1`` 至 ``right_joint_7`` 和 ``left_joint_1`` 至 ``left_joint_7`` 。只按末尾的数字匹配会把左右 J1 当成同一个关节。节点提供哪些接口，还受启动时的侧别和只读设置影响。

Dou3 实现见 :ref:`src-ros` 。ROS 的目标、反馈、结果与取消机制见 `ROS 2 Actions <https://github.com/ros2/ros2_documentation/blob/humble/source/Concepts/Basic/About-Actions.rst>`_ 。
