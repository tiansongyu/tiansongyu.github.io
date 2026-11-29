#!/usr/bin/env python3
"""Generate original diagrams and ideal teaching-model plots, never hardware data.

Rendering requires requirements-figures.txt and a CJK font. simulate_rl uses only
the standard library so check_models.py can validate it without plotting packages.
"""
from math import cos, exp, pi, sqrt
from pathlib import Path


def simulate_rl(dt=0.5e-6, total=0.1, keep=0.02):
    """Symmetric floating-star RL load; ideal center-aligned natural-sampled PWM.

    R=1 ohm, L=2 mH, Vdc=24 V, f1=100 Hz, fsw=20 kHz, duty amplitude=0.4.
    Treat switching voltage as constant within each dt. Solve RL exactly over
    that interval, ignoring BEMF, mutual inductance, deadtime and feedback.
    """
    R, L, vdc, f1, fsw = 1.0, 0.002, 24.0, 100.0, 20000.0
    decay = exp(-R * dt / L)
    offsets = (0, -2 * pi / 3, 2 * pi / 3)
    currents = [0.0, 0.0, 0.0]
    result = {name: [] for name in ('t', 'ia', 'ib', 'ic', 'va', 'vavg')}
    max_sum = 0.0
    steps = round(total / dt)
    for k in range(steps):
        midpoint = (k + 0.5) * dt
        theta = 2 * pi * f1 * midpoint
        carrier_phase = (midpoint * fsw) % 1
        carrier = 1 - abs(2 * carrier_phase - 1)
        pole = [vdc if 0.5 + 0.4 * cos(theta + o) > carrier else 0.0 for o in offsets]
        neutral = sum(pole) / 3
        phase = [v - neutral for v in pole]
        currents = [i * decay + v / R * (1 - decay) for i, v in zip(currents, phase)]
        max_sum = max(max_sum, abs(sum(currents)))
        t = (k + 1) * dt
        if t > total - keep:
            for name, value in zip(('t', 'ia', 'ib', 'ic', 'va', 'vavg'),
                                   (t, *currents, phase[0], 0.4 * vdc * cos(theta))):
                result[name].append(value)
    result['max_sum'] = max_sum
    result['rms'] = sqrt(sum(i * i for i in result['ia']) / len(result['ia']))
    result['analytic_rms'] = 0.4 * vdc / sqrt(R * R + (2 * pi * f1 * L) ** 2) / sqrt(2)
    return result


def main():
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    from matplotlib import font_manager
    from matplotlib.patches import FancyBboxPatch
    import numpy as np

    root = Path(__file__).resolve().parents[1]
    out = root / 'docs' / '_static'
    out.mkdir(parents=True, exist_ok=True)
    font = Path('/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc')
    if font.exists():
        font_manager.fontManager.addfont(str(font))
        family = font_manager.FontProperties(fname=font).get_name()
    else:
        family = 'sans-serif'
    plt.rcParams.update({'font.family': family, 'font.size': 11, 'axes.unicode_minus': False,
                         'svg.fonttype': 'path', 'svg.hashsalt': 'learning-foc',
                         'axes.spines.top': False, 'axes.spines.right': False})
    colors = ('#17669b', '#a24e00', '#26734d')
    def save(fig, name):
        fig.savefig(out / name, bbox_inches='tight', facecolor='white', metadata={'Date': None})
        plt.close(fig)

    phi = np.linspace(0, 360, 721)
    fig, ax = plt.subplots(figsize=(9, 3.4), layout='constrained')
    for phase, offset, color, style in zip('abc', (0, -120, 120), colors, ('-', '--', ':')):
        ax.plot(phi, np.cos(np.deg2rad(phi + offset)), label=f'i{phase}', color=color, linestyle=style, linewidth=2)
    ax.set(xlabel='电流矢量角 φ / °', ylabel='相电流 / A', xlim=(0, 360), ylim=(-1.2, 1.2))
    ax.set_xticks(range(0, 361, 60))
    ax.grid(alpha=.2)
    ax.legend(ncol=3, loc='upper right')
    save(fig, 'three-phase.svg')

    result = simulate_rl()
    time = np.array(result['t'])
    t_ms = (time - .08) * 1000
    # Detail centered away from a voltage peak so both zero and active states show.
    detail = (time >= .081) & (time < .0814)
    fig, axes = plt.subplots(2, 1, figsize=(9, 6.3), layout='constrained')
    axes[0].step(t_ms[detail], np.array(result['va'])[detail], where='mid', linewidth=1.2, color=colors[0], label='绕组相电压 vAN')
    axes[0].plot(t_ms[detail], np.array(result['vavg'])[detail], color=colors[1], linewidth=2, linestyle='--', label='周期平均目标')
    axes[0].set(xlabel='时间 / ms（局部放大）', ylabel='电压 / V', title='高频开关电压：20 kHz PWM')
    axes[0].legend(fontsize=9, loc='upper right')
    for name, color, style in zip(('ia', 'ib', 'ic'), colors, ('-', '--', ':')):
        axes[1].plot(t_ms, result[name], color=color, linewidth=1.5, linestyle=style, label=name)
    axes[1].set(xlabel='时间 / ms（两个基波周期）', ylabel='电流 / A', title='R-L 负载电流：100 Hz 基波，叠加开关纹波', xlim=(0, 20))
    axes[1].legend(ncol=3, fontsize=10, loc='upper right')
    for ax in axes:
        ax.grid(alpha=.18)
    save(fig, 'pwm-rl.svg')

    def box(ax, xy, w, h, text, fill='#eef5fa', fontsize=11):
        x, y = xy
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0.02,rounding_size=.08',
                                   edgecolor='#78909c', facecolor=fill, linewidth=1))
        ax.text(x + w / 2, y + h / 2, text, ha='center', va='center', fontsize=fontsize, linespacing=1.6)
    def arrow(ax, start, end, dashed=False, color='#52616b'):
        ax.annotate('', xy=end, xytext=start, arrowprops={'arrowstyle': '->', 'lw': 1.5,
                     'color': color, 'linestyle': '--' if dashed else '-'})

    fig, ax = plt.subplots(figsize=(10, 4.5))
    ax.set(xlim=(0, 10), ylim=(0, 4.4))
    ax.axis('off')
    rows = [(3.4, ['三相电网', '三相电机']),
            (2.1, ['电池 / 直流', '逆变桥', '三相电机']),
            (.8, ['交流电网', '整流器', '直流母线', '逆变器', '三相电机'])]
    for y, labels in rows:
        n = len(labels)
        xs = np.linspace(.1, 8.1, n)
        for x, label in zip(xs, labels):
            box(ax, (x, y), 1.7, .6, label)
        for a, b in zip(xs[:-1], xs[1:]):
            arrow(ax, (a + 1.72, y + .3), (b - .04, y + .3))
    ax.text(5, .13, 'FOC → PWM 调制 → 逆变桥开关指令（控制信号，不是电能路径）', ha='center', fontsize=11, color=colors[1])
    save(fig, 'power-paths.svg')

    fig, ax = plt.subplots(figsize=(10, 5.0))
    ax.set(xlim=(0, 10), ylim=(0, 5.0))
    ax.axis('off')
    top = [(0.1, '电流目标\nid*、iq*'), (2.1, '比较与 PI\n输出 vd、vq'), (4.1, '逆 Park\n与 PWM'), (6.1, '三相\n逆变桥'), (8.1, 'PMSM\n电机')]
    for x, label in top:
        box(ax, (x, 3.45), 1.7, .9, label)
    for x in (.1, 2.1, 4.1, 6.1):
        arrow(ax, (x + 1.72, 3.9), (x + 1.97, 3.9))
    box(ax, (6.1, 1.7), 3.7, .7, '电流采样 → Clarke → Park', '#edf7f1')
    arrow(ax, (8.95, 3.42), (8.95, 2.45))
    ax.plot([6.08, 2.95], [2.05, 2.05], color='#52616b', linewidth=1.5)
    arrow(ax, (2.95, 2.05), (2.95, 3.42))
    ax.text(3.4, 2.16, '实测 id、iq 反馈', fontsize=10)
    box(ax, (.1, .3), 4.7, .65, '转子磁场角 θe：传感器或观测器', '#fff6e9', fontsize=10)
    ax.plot([4.82, 5.3, 5.3], [.62, .62, 2.9], color=colors[1], linestyle='--')
    arrow(ax, (5.3, 2.9), (5.3, 3.42), True, colors[1])
    ax.plot([5.3, 7.5], [.62, .62], color=colors[1], linestyle='--')
    arrow(ax, (7.5, .62), (7.5, 1.66), True, colors[1])
    ax.text(5, 4.7, 'FOC 电流闭环（教学框图）', ha='center', fontsize=14)
    save(fig, 'foc-loop.svg')
    print(f'Generated 4 SVG figures in {out}; RL RMS = {result["rms"]:.4f} A')


if __name__ == '__main__':
    main()
