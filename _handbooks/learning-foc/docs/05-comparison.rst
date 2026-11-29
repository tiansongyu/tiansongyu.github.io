5. 无刷电机与工业三相电机怎样对应
=================================

大小与供电名称不足以区分电机
----------------------------

工业三相电机包含感应电机、永磁同步电机等类型。常见三相无刷永磁电机与永磁同步电机在基本物理结构上关系更近，不能笼统地说它是“缩小版感应电机”。

.. list-table:: 两类电机的关键区别
   :header-rows: 1
   :widths: 25 38 37

   * - 比较项
     - 三相永磁同步电机
     - 常见鼠笼式三相感应电机
   * - 转子磁场来源
     - 转子永磁体
     - 转子导体中的感应电流
   * - 正常稳态电动运行
     - 转子与定子基波旋转磁场同步
     - 需要转差，转子略慢于同步磁场
   * - 能否使用 FOC
     - 可以
     - 可以，模型和磁链定向方式不同
   * - 能否用逆变器供电
     - 可以
     - 可以

感应电机的结构、转差与同步速度可参照 `Microchip AN887：AC Induction Motor Fundamentals <https://ww1.microchip.com/downloads/en/AppNotes/00887a.pdf>`_；FOC 在感应电机中的应用见 `Microchip：ACIM Controllers <https://www.microchip.com/en-us/solutions/technologies/motor-control-and-drive/motor-types/ac-induction-motors>`_。

BLDC 与 PMSM 的命名边界
-----------------------

广义上，常见 BLDC 属于永磁同步机器。工程资料又常按反电动势和预期驱动波形区分：BLDC 偏向梯形反电动势、六步换相；PMSM 偏向正弦反电动势、正弦电流驱动。

这不是“给同一台电机换个算法，绕组结构就改变了”。实际选择控制方式，应核对反电动势、绕组、电感和转矩纹波要求。商品名称有混用，不能认为所有标为 BLDC 的电机配上正弦 FOC 后都会具有同样的平滑程度。
参见 `Microchip：PMSM 与 BLDC 的结构和驱动差别 <https://www.microchip.com/en-us/about/media-center/blog/2022/lx7720-motor-drivers-part-6>`_。

六步、正弦驱动与 FOC
--------------------

.. list-table:: 控制方式的比较
   :header-rows: 1
   :widths: 23 42 35

   * - 方式
     - 基本做法
     - 需要避免的误解
   * - 六步换相
     - 每个电周期切换六个主要导通状态，常叠加 PWM 调节
     - 它也会改变绕组电流方向
   * - 正弦驱动
     - 让电压或电流基波按正弦关系变化
     - 仅看正弦波不能判定是否实现 FOC
   * - 电流闭环 FOC
     - 按磁场方向变换坐标，调节 d、q 电流，再驱动逆变桥
     - PWM/SVPWM 是实现输出的调制环节，不等于完整 FOC

正弦反电动势电机采用合适的正弦电流，可减少电磁转矩纹波；实际结果仍受采样与控制误差、磁场谐波等影响，不能保证绝对无纹波。
参见 `TI：Commutation / Electromagnetic Torque Ripple in PMSMs <https://www.ti.com/document-viewer/lit/html/ssztbm0>`_。

回到最初的问题
--------------

“FOC 用直流电合成三相电”包含了两个环节：逆变器完成电能转换，FOC 决定如何调节电流。合成后的三相电流和旋转磁场是真实的，工业变频驱动也经常采用相似的功率变换路径。

更准确的说法是：**直流供电的三相无刷驱动，通过逆变桥产生交流绕组电流；FOC 根据磁场方向和电流反馈控制转矩。**
