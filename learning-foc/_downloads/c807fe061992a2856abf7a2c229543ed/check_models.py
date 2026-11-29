#!/usr/bin/env python3
"""Numerical verification of the educational model, using only standard Python."""
from math import cos, sin, sqrt, pi, isclose
from generate_figures import simulate_rl


def main():
    for degree in range(361):
        theta = degree * pi / 180
        for amplitude in (0, 1, 2, 5):
            phi = theta + pi / 2
            ia = amplitude * cos(phi)
            ib = amplitude * cos(phi - 2 * pi / 3)
            ic = amplitude * cos(phi + 2 * pi / 3)
            beta = (ia + 2 * ib) / sqrt(3)
            id_ = ia * cos(theta) + beta * sin(theta)
            iq = -ia * sin(theta) + beta * cos(theta)
            assert abs(ia + ib + ic) < 1e-12
            assert abs(id_) < 1e-12
            assert abs(iq - amplitude) < 1e-12
    assert 4 * 1500 / 60 == 100
    assert 7 * 600 / 60 == 70
    coarse = simulate_rl(dt=1e-6)
    normal = simulate_rl(dt=.5e-6)
    fine = simulate_rl(dt=.25e-6)
    for result in (coarse, normal, fine):
        assert result['max_sum'] < 1e-10
        assert isclose(result['rms'], result['analytic_rms'], rel_tol=.02)
    relative_change = abs(normal['rms'] - fine['rms']) / fine['rms']
    assert relative_change < .01
    print('Model checks passed: 1,444 angle/current cases, pole-pair examples, balanced RL load.')
    print(f'RL RMS at 1 / 0.5 / 0.25 us: {coarse["rms"]:.5f}, {normal["rms"]:.5f}, {fine["rms"]:.5f} A')
    print(f'Analytic fundamental RMS: {fine["analytic_rms"]:.5f} A; last-step relative change: {relative_change:.3%}')


if __name__ == '__main__':
    main()
