Dou3 机械臂控制手册
==========================

同一个任务“让双臂回到零位并保持五秒”，至少要回答三个问题：零位在哪个坐标系里？谁负责走到那里？谁根据反馈开始计时？本手册沿着这个任务介绍 Dou3 的接口。读完后，你应当能选择运动方法、读出设备支持的控制模式，并解释一次提前停止。

如果你会读简单的 Python，就可以从第一章开始。离线练习只用 Python 标准库；只读观察需要已安装的 Dou3 SDK 和可访问的 Driver。

.. toctree::
   :maxdepth: 2
   :caption: 学习路径

   chain
   observation
   modes
   motion
   bimanual
   diagnostics
   reference
   practice
   sources

按问题查阅
----------

* 想看某个关节现在在哪里？从 :doc:`observation` 的只读示例开始。
* 已经知道目标，拿不准该选哪个方法？查 :doc:`motion` 的接口选择表。
* 界面上有按钮，调用时却提示模式不支持？看 :doc:`modes` 中的固件能力查询。
* 脚本设置了保持时间却提前退出？看 :doc:`diagnostics` 中的故障判读例题。

本文依据 Python SDK 0.6.0 和 Driver 0.4.0 的实现。型号、固件和现场标定可能不同；可用控制路由由正在连接的 Driver 返回。版本和核对位置见 :doc:`sources` 。
