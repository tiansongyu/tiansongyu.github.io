---
file_format: mystnb
kernelspec:
  name: python3
  display_name: Python 3
  language: python
---

# 算一遍，再做自测

用同一份 V1.1 规格做单位换算、理解额定点、检验通讯量化。下面的 Python 在构建站点时执行，只进行本地算术。

## 单位与轴侧换算

输入包括 9∶1、21 极对、80 µH、0.145 Ω 和 16 位编码这些公开数值。机械侧换算假设刚性传动。功率计算假设 20 N·m 与相应额定转速在同一工况。CAN 位置量程 ±12.5 rad 来自手册的示例。 {ref}`厂商说明书第 5、9–11 页 <official-manual>`

```{code-cell} ipython3
from math import degrees, isclose, pi

gear_ratio = 9
pole_pairs = 21
rated_torque_nm = 20
phase_inductance_h = 80e-6
phase_resistance_ohm = 0.145
encoder_bits = 16

for bus_voltage, rated_output_rpm in [(24, 100), (48, 200)]:
    motor_rpm = gear_ratio * rated_output_rpm
    electrical_hz = pole_pairs * motor_rpm / 60
    output_rad_s = rated_output_rpm * 2 * pi / 60
    power_w = rated_torque_nm * output_rad_s
    print(f"{bus_voltage} V  电机轴 {motor_rpm} rpm  电频率 {electrical_hz:.1f} Hz  假设输出功率 {power_w:.1f} W")

electrical_time_ms = 1000 * phase_inductance_h / phase_resistance_ohm
encoder_step_deg = 360 / 2**encoder_bits
example_can_step_deg = degrees(25 / (2**16 - 1))
assert isclose(electrical_time_ms, 0.551724, abs_tol=1e-6)
assert isclose(encoder_step_deg, 0.0054931640625)
assert isclose(example_can_step_deg, 0.0218579, abs_tol=1e-6)
print(f"电气时间常数 {electrical_time_ms:.3f} ms")
print(f"单圈编码步进 {encoder_step_deg:.6f}°  CAN 示例步进 {example_can_step_deg:.5f}°")
```

对比最后两个数。编码器把一圈划成 65,536 等份。CAN 示例量程总宽度是 25 rad，两端码值之间有 65,535 个间隔。角度覆盖范围与位数共同决定量化大小，实际传感和机械精度还需要测量。

## 把负载换成转矩需求

用一组教学假设。水平连杆末端有 3 kg 负载，重心距关节轴 0.35 m。先忽略连杆自身质量、摩擦与加速，只有重力做静态力矩。算出约 10.30 N·m 后，再加上连杆自重的重力矩和运动时的惯性力矩。此处只有估算起点，没有做完轴承、散热和峰值工况选型。

```{code-cell} ipython3
payload_kg = 3.0
load_arm_m = 0.35
gravity_m_s2 = 9.81
holding_nm = payload_kg * gravity_m_s2 * load_arm_m
print(f"末端负载静态重力矩 {holding_nm:.2f} N·m")
assert isclose(holding_nm, 10.3005)
```

## 自测

1. **24 V 下，输出 100 rpm。** 在一秒内完成多少电周期？电机轴转速是多少？
2. **静止的执行器正在托住负载。** 机械输出功率和电流各是什么状态？
3. **用 40 N·m 乘 335 rpm。** 能否据此选峰值供电功率？
4. **输出轴断电时被转了整整一圈。** 重新上电，单圈绝对编码器能否恢复转过的整圈数？
5. **位置速度模式和速度模式都给 1 rad/s。** 两个模式会怎样解释这个数字？
6. **力位混控写 0.25。** 若实际最大相电流为 40 A，驱动器请求的电流限制是多少？能否由此读取手端实际接触力？
7. **CAN 报 C，同时 `T_Rotor` 上升。** 是哪一侧温度？120 °C 是这一路的阈值吗？
8. **图上两端都写 Ø90。** 能否用同一螺钉长度而无需检查深度？

````{admonition} 答案
1. **315 个电周期，900 rpm。** 先用减速比 9 把输出转速变成电机转速，再用 21 极对和每分钟 60 秒换成电频率。
2. **机械输出功率为零，仍可能有保持电流。** 转速为零时 $\tau\omega=0$，但抵抗负载所需的转矩和铜耗仍存在。
3. **需要额外数据。** 335 rpm 是 48 V 的空载点，40 N·m 是峰值转矩。能同时达到的转矩与速度应查曲线，电源侧还需核算损耗和瞬态。
4. **只能恢复圈内角度。** 整圈计数需多圈测量或状态恢复机制。
5. **在位置速度模式是速度上限，在速度模式是跟踪目标。**
6. **10 A。** 电流限制约束的是驱动器的电流需求，手端接触力还取决于机构和传感。
7. **C 是电机线圈过温。** 120 °C 对应驱动保护。手册建议电机过温阈值不超过 100 °C。
8. **要分别读螺纹孔深度。** Ø90 给出孔中心分布圆，左、右外圈 M4 孔的深度标注分别为 4 mm 和 6 mm。
````
