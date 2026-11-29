资料、术语与模型说明
====================

阅读顺序
--------

正文在相应小节列出原始资料。基础章节链接于 2026-11-18 核对，新增的电流方程和三环控制资料于 2026-11-29 核对。

.. list-table:: 原始资料与用途
   :header-rows: 1
   :widths: 50 50

   * - 资料
     - 在本站的用途
   * - `ABB：What is a variable speed drive? <https://www.abb.com/global/en/areas/motion/drives/expertise-technology/what-is-a-variable-speed-drive>`_
     - 解释整流、直流母线和逆变的功率路径
   * - `Microchip：BLDC Motor Controllers <https://www.microchip.com/en-us/solutions/technologies/motor-control-and-drive/motor-types/brushless-dc-motors>`_
     - 说明 BLDC 名称、永磁转子与电子换相
   * - `Microchip：Three-Phase Sinusoidal Control <https://onlinedocs.microchip.com/oxy/GUID-3AFF556D-77AD-488F-9A04-CD7AAB8F7DBC-en-US-1/GUID-F6B9EFD1-43EC-4FAB-8BE7-6D28F940DF39.html>`_
     - 区分 PWM 电压和正弦电流
   * - `Microchip：三相 PWM 与空间矢量调制 <https://developerhelp.microchip.com/xwiki/bin/view/applications/motors/control-algorithms/zsm/intro/>`_
     - 理解逆变桥、电压参考和调制
   * - `Microchip：FOC 控制算法 <https://developerhelp.microchip.com/xwiki/bin/view/applications/motors/control-algorithms/bldc/foc/>`_
     - 从旋转磁场理解电流控制
   * - `Microchip：FOC 实现步骤 <https://onlinedocs.microchip.com/oxy/GUID-0A4BC4EE-29F5-4736-8125-17139B84E7B5-en-US-2/GUID-5CCF6974-52BB-4407-9796-20C86F178C71.html>`_
     - 了解采样、角度估计、变换和电流调节
   * - `Microchip：Clarke/Park 信号处理 <https://developerhelp.microchip.com/xwiki/bin/view/applications/motors/control-algorithms/bldc/processing/>`_
     - 理解坐标变换的物理含义
   * - `Microchip：Park 变换函数 <https://onlinedocs.microchip.com/oxy/GUID-0A4BC4EE-29F5-4736-8125-17139B84E7B5-en-US-2/GUID-731D588E-F7D0-4AF2-B8DB-6FCE9DBEE75A.html>`_
     - 核对本文采用的轴与角度约定
   * - `Microchip MCAF 9.0.2：Fundamentals of FOC <https://microchiptech.github.io/mcaf-doc/9.0.2/algorithms/foc/fundamentals.html>`_
     - 推导 dq 轴电压方程，理解电流调节、电压限幅与抗积分饱和
   * - `ODrive 0.6.12：Controller <https://docs.odriverobotics.com/v/latest/manual/control.html>`_
     - 对照位置、速度和电流串级控制的信号与模式
   * - `maxon：Dual Loop Control <https://www.maxongroup.us/medias/sys_master/root/8840002666526/Dual-Loop-Control.pdf?attachment=true>`_
     - 对照电机侧速度反馈与负载侧位置反馈
   * - `TI：TIDM-1003 设计指南 <https://www.ti.com/lit/ug/tidud29/tidud29.pdf>`_
     - 对照实际 FOC 框图、电流环和弱磁环节
   * - `TI：PMSM 转矩纹波 <https://www.ti.com/document-viewer/lit/html/ssztbm0>`_
     - 理解反电动势与电流波形的匹配
   * - `Microchip：AN887 感应电机基础 <https://ww1.microchip.com/downloads/en/AppNotes/00887a.pdf>`_
     - 对照转子感应电流、同步速度和转差

术语速查
--------

.. glossary::

   直流母线
      驱动器中的直流供电环节，通常标记为 DC link 或 DC bus。

   逆变器
      通过功率开关把直流电转换为交流输出的电路。

   PWM
      脉冲宽度调制。通过安排脉冲宽度控制一个开关周期内的平均输出。

   SVPWM
      空间矢量脉冲宽度调制。可用于实现 FOC 计算出的电压指令，但本身不构成完整 FOC。

   反电动势
      随电机运动、磁链变化而产生的感应电压，常缩写为 BEMF。

   电角度
      描述一个电磁周期内位置的角度；对同步永磁电机，与机械角度通过极对数关联。

   转差
      感应电机转子速度相对同步旋转磁场速度的差异，常用同步速度的比例表示。

   FOC
      磁场定向控制；在与磁场关联的坐标中调节电流分量。

本站模型的统一约定
------------------

电流采用 a、b、c 正相序、幅值不变的 Clarke 变换；α 轴沿 a 相磁轴，q 轴正向超前 d 轴 90°。交互图用 i_d = 0、i_q = I 的理想状态，I 是峰值，不是 RMS 值。图形箭头表示归一化电流矢量或坐标方向，不是实测磁通密度。

PWM 数值图采用独立的 R-L 负载模型，尚未引入转子磁链。两类图用于回答不同的问题，不能把 R-L 仿真的电流当成交互图中的闭环跟踪结果。

三环响应图使用独立的 q 轴电机模型，包含绕组的电阻、电感，随电机转速变化的反电动势，以及按刚性减速比折算到电机侧的惯量和负载。图中所有控制器增益和机电参数均为教学假设，见 :doc:`04-servo-loops`。

图表均由本站脚本生成；未复制厂商图像。示例没有使用当前工作区中的机器人或电机私有参数。
