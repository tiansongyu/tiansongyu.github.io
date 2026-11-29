1. 电机里的交流从哪里来
=======================

把电源、驱动器、电机分开
------------------------

“三相”描述电机绕组和电量之间的关系；“直流供电”描述驱动器输入；FOC 则是控制方法。这几个标签可以同时出现在一个系统里。

.. list-table:: 三种常见供电路径
   :header-rows: 1
   :widths: 24 48 28

   * - 场景
     - 电能路径
     - 谁决定输出频率
   * - 电网直接供电
     - 三相电网 → 电机
     - 电网
   * - 电池供电的三相无刷驱动
     - 电池直流 → 三相逆变桥 → 电机
     - 电子驱动器
   * - 常见工业变频驱动
     - 电网交流 → 整流器 → 直流母线 → 逆变器 → 电机
     - 变频器

第三行是常见的交—直—交结构，并不涵盖所有变频器拓扑。
ABB 对变频驱动器的介绍明确区分了整流、直流环节和逆变输出。
参见 `ABB：What is a variable speed drive? <https://www.abb.com/global/en/areas/motion/drives/expertise-technology/what-is-a-variable-speed-drive>`_。

.. figure:: _static/power-paths.svg
   :alt: 三条供电路径：电网直接供电、电池经逆变桥供电、电网经整流和逆变供电；FOC 在控制侧向调制器和逆变桥发出指令。
   :width: 100%

   电能路径与控制信号是两类不同的连接。控制算法本身不提供功率。

为什么“合成交流”仍然是交流
--------------------------

交流不要求波形必须是完美正弦。对正在旋转的三相无刷电机，某一相绕组中的电流可以先向一个方向流动，再反向流动。这个电流是真实存在、能够测量的。

逆变桥通过不同的开关组合改变绕组两端的电压。电源虽然只有正、负两条直流母线，绕组两端的电位差仍然可以改变符号。理解时要看“两点之间的电压”，不要只看某个开关节点相对直流负端的电压。

在正弦驱动中，PWM 电压使绕组电流接近正弦。电压与电流不是同一种波形，详见 :doc:`03-pwm`。
参见 `Microchip：Three-Phase Sinusoidal Control <https://onlinedocs.microchip.com/oxy/GUID-3AFF556D-77AD-488F-9A04-CD7AAB8F7DBC-en-US-1/GUID-F6B9EFD1-43EC-4FAB-8BE7-6D28F940DF39.html>`_。

“无刷直流”的直流指什么
----------------------

常见 BLDC 使用永磁转子，由电子电路完成换相，并从直流电源取电。“直流”不能理解成“每相绕组永远只流单向电流”。Microchip 从这一供电与换相方式解释 BLDC 的名称，并将其归入永磁同步电机的广义类别。
参见 `Microchip：Brushless DC Motor Controllers <https://www.microchip.com/en-us/solutions/technologies/motor-control-and-drive/motor-types/brushless-dc-motors>`_。

实际资料有时把 BLDC 专指适合梯形换相的设计，把 PMSM 用于正弦反电动势的设计。后续章节会保留这个区别；不能只凭商品名称判断绕组和反电动势波形。

停下来想一想
------------

一套系统由“24 V 电池、三相逆变桥、三相永磁电机”组成。称它“直流供电系统”和“绕组中有三相交流”是否矛盾？

答案是不矛盾：两个说法描述的是不同位置的电量。
