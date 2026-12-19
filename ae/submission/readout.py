"""Independent check of the logarithmic singularity in the forcing.
Keep the limiting Q fixed; test local jets as P tends to zero. Not an ODE solve.
"""

import mpmath as m


def F(x):
    t = 4 * x**4
    return x / m.pi * (m.log(2 * x * x) - (1 + 1 / t) * m.log1p(t) / 2)


def test(z):
    q = m.mpf("0.003")
    Z = (1 + 1j) * q
    predicted = (
        4
        * z
        * Z
        * ((z * z - Z * Z) ** (-2) - (1 - z * z * Z * Z) ** (-2))
        * (1 + 1j)
        * (-2 / m.pi)
        * F(q)
    )

    def second(p):
        dq = -F(p) - q / 2
        dp = F(q) + p / 2
        d2q = -m.diff(F, p) * dp - dq / 2
        d2p = m.diff(F, q) * dq + dp / 2

        def obs(t):
            a = z * m.exp(1j * t)
            Z = (1 + 1j) * (q + dq * t + d2q * t * t / 2)
            W = (1 - 1j) * (p + dp * t + d2p * t * t / 2)

            def term(x, y):
                return 1 / (a - x) + y / (1 - a * y)

            return term(Z, W) - term(W, Z) + term(-Z, -W) - term(-W, -Z)

        return m.diff(obs, 0, 2)

    p = m.mpf("1e-16")
    got = (second(p * p) - second(p)) / m.log(p)
    err = abs((got - predicted) / predicted)
    print(m.mp.dps, m.nstr(z, 7), "relative coefficient discrepancy", m.nstr(err, 6))
    assert err < m.mpf("1e-9")
    assert abs((got + predicted) / predicted) > 1


for prec in [55, 95]:
    m.mp.dps = prec
    for z in (m.mpc(".4", ".3"), m.mpc(".6", ".8"), m.mpc("-.28", ".96")):
        test(z)
