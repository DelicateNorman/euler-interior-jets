"""Moving-circle diagnostics. Values compared with independent Cauchy recovery."""

import mpmath as m


def field(t, z):
    return (1 + t) / (1 - z / 2) + t**2 * z**3


def polygon(t, zeta, n):
    # Area-preserving, nonlinear, piecewise differentiable motion.
    cos0, sin0 = m.cos(t), m.sin(t)

    def curve(j):
        a = 2 * m.pi * j / n
        x, y = m.cos(a) / 4, m.sin(a) / 4
        # The absolute value is taken only at a fixed real label.
        u = x + t * abs(y)
        v = y + t * u * u
        return (cos0 + 1j * sin0) * (u + 1j * v)

    points = [curve(j) for j in range(n)]
    return sum(
        field(t, z) * (w - z) / (z - zeta)
        for z, w in zip(points, points[1:] + points[:1])
    ) / (2 * m.pi * 1j)


for prec in (30, 55):
    m.mp.dps = prec
    zeta = m.mpc(1, 1) / 32
    for t in [m.mpf("-0.12"), m.mpf("0.08"), m.mpc("0.02", "0.08")]:
        v = field(t, zeta)
        vals = [polygon(t, zeta, 2**j) for j in range(5, 10)]
        errors = [abs(b - v) for b in vals]
        assert all(errors[j + 1] < m.mpf("0.55") * errors[j] for j in range(4))
        assert abs(2 * vals[-1] - vals[-2] - v) < m.mpf("0.00008")
        assert abs(-vals[-1] - v) > 1
        print(
            prec,
            m.nstr(t, 5),
            "scaled errors",
            *[m.nstr(2 ** (5 + j) * b, 5) for j, b in enumerate(errors)]
        )
