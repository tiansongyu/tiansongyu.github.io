# 来源、版本与规格边界

## 本文以哪一版为准

| 资料 | 用途 |
|---|---|
| [达妙 DM-J8009P-2EC V1.1 产品页](https://www.mdmbot.com/index.php?c=show&id=137) | 产品型号、主要特性、公开规格入口。 |
| [规格表原图](https://www.mdmbot.com/uploadfile/ueditor/image/202609/178911957223813b.png) | 对照原表逐项核查。 |
| [产品页尺寸图](https://www.mdmbot.com/uploadfile/ueditor/image/202609/178911957274f389.png) | 安装孔、分布圆、台阶和外形。 |
| [达妙产品资料库](https://github.com/dmBots/DM-J8009P-2EC) | 厂商发布的手册、2D 图纸和模型。 |

(official-manual)=
## V1.1 产品说明书

[DM-J8009P-2EC V1.1 减速电机说明书 V1.0（2026-09-10）](https://github.com/dmBots/DM-J8009P-2EC/blob/42eaaf7f05cccba18d182b51504ee0349e16cff6/manual/DM-J8009P-2EC%20V1.1%20%E5%87%8F%E9%80%9F%E7%94%B5%E6%9C%BA%E8%AF%B4%E6%98%8E%E4%B9%A6%20V1.0%202026-09-10.pdf)

- 第 4 页说明双编码器、集成驱动、上位机、CAN、双温度保护与梯形加减速。
- 第 5 页列出铭牌、四项电机特征值、安装外形、编码器、通信、模式和保护数值。
- 第 6 页给出随附线材、接口视角和安装尺寸。
- 第 7–11 页说明灯态、工作模式、反馈字段、量化和命令含义。

同一发布库还有[型号标题未标 V1.1 的说明书 V1.3](https://github.com/dmBots/DM-J8009P-2EC/blob/42eaaf7f05cccba18d182b51504ee0349e16cff6/manual/DM-J8009P-2EC%20%E5%87%8F%E9%80%9F%E7%94%B5%E6%9C%BA%E8%AF%B4%E6%98%8E%E4%B9%A6%20V1.3%202026-09-10.pdf)，其中质量约 963 g、编码器 14 位。流传的[2024 年说明书 V1.0](https://doc.switch-science.com/media/files/0eacb9ba-85e6-4761-93df-92773000fddb.pdf)还出现过 50 A 峰值电流。V1.1 产品页与对应说明书一致写明约 950 g、16 位、峰值相电流 40 A。这里的 V1.3 与 V1.0 是文档版本，不决定电机硬件版本。

(official-cad)=
## 2D 图纸和模型

- [厂商 2D 图纸 PDF](https://github.com/dmBots/DM-J8009P-2EC/blob/42eaaf7f05cccba18d182b51504ee0349e16cff6/drawings/2d/8009-rau%205005-20240809.PDF)
- [厂商 STEP 模型](https://github.com/dmBots/DM-J8009P-2EC/blob/42eaaf7f05cccba18d182b51504ee0349e16cff6/models/3d/8009-RAU_5005_%E5%A4%96%E5%BD%A2%E5%B0%BA%E5%AF%B8-20240809.stp)

工程图的发布文件名含 2024-08-09。本文以 V1.1 产品页和同版说明书尺寸图解读为主。加工前按实物批次复核图纸、孔深、接口和基准。

## 原理参考

- [Microchip MCAF 9.0.2 的 FOC 基础](https://microchiptech.github.io/mcaf-doc/9.0.2/algorithms/foc/fundamentals.html)支持电角度、dq 电压方程及电流闭环的说明。
- [maxon 输入电流与电机电流](https://support.maxongroup.com/hc/en-us/articles/360016161594-Motor-controllers-Input-current-versus-Motor-current-Power-Conversion)、[电机常数](https://support.maxongroup.com/hc/en-us/articles/360005873794-Motor-constants)和[电机数据的测量口径](https://support.maxongroup.com/hc/en-us/articles/360013761160-Motor-data-and-simulation)用于区分供电、电流与传动量。
- [THK 交叉滚子轴承](https://www.thk.com/us/en/products/cross_roller_ring/cross_roller_ring/)解释这种支承的载荷方向。
- [ODrive 供电与再生说明](https://docs.odriverobotics.com/v/latest/articles.html)解释制动时母线电压为何可能抬升。具体制动硬件需按达妙版本确认。

## 公开资料未给出的数据

厂家在上述 V1.1 规格和说明书中未发布完整的扭矩–转速曲线、峰值持续时间、完整热工况、编码器绝对精度、齿隙、传动效率、扭转刚度及轴承许用载荷。需要知道这些量时，按{doc}`protection`中的问题向厂商确认或在对应工况实测。

资料核对日期为 2026-11-29。原图和原版说明书通过链接查阅。
