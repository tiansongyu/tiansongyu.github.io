"""离线练习。全部输入都是教学假设，只使用 Python 标准库。"""
from math import isfinite


def can_start_hold(target, measured, velocity, *, angle_tol, speed_tol):
    if not (len(target) == len(measured) == len(velocity) == 14):
        raise ValueError("双臂输入需要 14 个关节")
    if not all(isfinite(x) for xs in (target, measured, velocity) for x in xs):
        raise ValueError("反馈包含无效数值")
    if not all(isfinite(x) and x > 0 for x in (angle_tol, speed_tol)):
        raise ValueError("容差必须是有限正数")
    errors = [abs(q - ref) for q, ref in zip(measured, target)]
    return max(errors) <= angle_tol and max(map(abs, velocity)) <= speed_tol


if __name__ == "__main__":
    target = [0.0] * 14
    measured = [0.0] * 14
    velocity = [0.0] * 14
    measured[7] = 0.077
    velocity[13] = 0.037
    print(can_start_hold(target, measured, velocity, angle_tol=0.05, speed_tol=0.07))
    measured[7] = 0.025
    print(can_start_hold(target, measured, velocity, angle_tol=0.05, speed_tol=0.07))
