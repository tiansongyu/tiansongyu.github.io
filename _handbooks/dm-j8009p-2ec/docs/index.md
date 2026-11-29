# 达妙 DM-J8009P-2EC V1.1 参数手册

这是一份读懂关节执行器规格的学习文档。以 **DM-J8009P-2EC V1.1** 为例，从电源进驱动器开始，解释相电流怎样产生转矩、减速器怎样改变转速、双编码器怎样测量角度，以及控制器什么时候会退出使能。

先记住三个工作量。**24–48 V** 是驱动器的供电范围。**20 A / 40 A** 是厂家标列的额定 / 峰值相电流。**20 N·m / 40 N·m** 是关节额定 / 峰值转矩。三组数字分别对应供电、绕组和机械输出，使用时需要各自的工况和约束。 [达妙产品页](https://www.mdmbot.com/index.php?c=show&id=137) · {ref}`厂商 V1.1 说明书第 5 页 <official-manual>`

## 阅读路线

| 想看懂的问题 | 章节 |
|---|---|
| 铭牌上的电压、电流、扭矩、转速分别说明什么？ | {doc}`ratings` |
| 为什么 9∶1、21、80 µH、0.145 Ω 会影响控制？ | {doc}`motor-physics` |
| 怎么读安装图和 16 位双编码器规格？ | {doc}`mechanics` |
| 四种模式各发送什么，CAN 返回什么？ | {doc}`control` |
| 120 °C、52 V、39.2 A 和 15 V 该怎么理解？ | {doc}`protection` |
| 怎样从规格做一次换算，再检查自己是否理解？ | {doc}`examples` |

本站的规格值来自产品页图表和同型号手册。用公式得到的数值均注明假设。缺少峰值持续时间、扭矩–转速曲线或轴承载荷数据时，只做能由现有资料支持的计算。想先补 FOC 与三环基础，可读[从三相交流到 FOC](https://tiansongyu.github.io/learning-foc/)。

```{toctree}
:maxdepth: 2
:caption: 学习目录

ratings
motor-physics
mechanics
control
protection
examples
sources
```
