"""Generate exact curve data for Figure fig:starplot (N=5). Run with python3 -B check/star_plot_data.py."""
import os
from mpmath import mp, besseli, findroot, mpf

# 高精度计算，保证交点位置到小数点后 6 位以上可靠
mp.dps = 40
N = 5
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'figures', 'data')


def consts(t):
    """按引理 8.1 的定义返回 (D6, Dsq, D+, D*)。"""
    t = mpf(t)
    # u_N(t) = I_{N/2}(t) / I_{N/2-1}(t)
    u = besseli(mpf(N) / 2, t) / besseli(mpf(N) / 2 - 1, t)
    # h = u'/u = 1/u - (N-1)/t - u，见式 (gnode)
    h = 1 / u - (N - 1) / t - u
    r = u**3 / (u + h)
    w = u + h * r / (1 + r)
    R = u * w**2 / (u + h)

    def d(s):
        return (20 * s + 12 * s**2) / (3 + 10 * s + 3 * s**2)

    d6 = 1 / u + 5 * u
    dsq = d6 + 20 * h * u**3 / (3 * (u + h) + 10 * u**3)
    return d6, dsq, d6 + h * d(r), d6 + h * d(R)


def crossing(k, guess):
    """求第 k 个常数等于 6 的位置。"""
    return findroot(lambda t: consts(t)[k] - 6, guess)


def write(name, rows):
    with open(os.path.join(OUT, name), 'w') as f:
        f.write('beta D6 Dsq Dplus Dstar\n')
        for row in rows:
            f.write(' '.join(f'{float(x):.8f}' for x in row) + '\n')


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    roots = {name: crossing(k, 1.04) for k, name in enumerate(['beta5', 'tsq', 'tplus', 'tstar'])}
    # 检查与正文 (gnstarrange) 和表 2 一致：t_sq < t_+ < 1.0428 < t_*
    assert roots['tsq'] < roots['tplus'] < mpf('1.0428') < roots['tstar']
    for key, val in roots.items():
        print(f'{key} = {float(val):.6f}')

    # (a) 全局视图：beta in [0.99, 1.06]
    grid = [mpf('0.99') + mpf('0.07') * i / 140 for i in range(141)]
    write('star_wide.dat', [(t, *consts(t)) for t in grid])

    # (b) 局部放大：beta in [1.0416, 1.0432]，纵轴取 1e3 (D - 6)
    grid = [mpf('1.0416') + mpf('0.0016') * i / 80 for i in range(81)]
    write('star_zoom.dat', [(t, *[1000 * (x - 6) for x in consts(t)]) for t in grid])

    # 表 2 第一行的数值复核：D*(1.0428) - 6 应为正，Dsq, D+ 应为负
    vals = consts('1.0428')
    print('1e8 (D - 6) at 1.0428:', [round(float(1e8 * (x - 6))) for x in vals])
