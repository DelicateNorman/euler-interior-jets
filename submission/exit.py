"""Verify the imaginary-time reduction and diagnose a perturbed exit."""

import sympy as S
from math import pi, sin, cos, log, exp
from scipy.integrate import solve_ivp

x, y, t, p, q, h = S.symbols("x y t p q h", real=True)
a, b = (1 + S.I) / 2, (1 - S.I) / 2
M = S.Matrix([[a, b], [b, a]])
J = S.Matrix([[0, -1], [1, 0]])
assert M.det() == S.I
assert (M.inv() * S.I * J * M.inv().T - J).applyfunc(S.simplify) == S.zeros(2)
# Harmonic odd-odd, part odd in time and antisymmetric under interchange.
H = (1 + t * t) * x * y + t * x * y * (x * x - y * y)
assert H.diff(x, 2) + H.diff(y, 2) == 0
assert S.expand(H.xreplace({x: y, y: x, t: -t}) - H) == 0
R = S.expand(H.xreplace({t: S.I * h, x: a * q + b * p, y: b * q + a * p}))
assert S.im(R) == 0 and R.diff(p, q) == 0
assert R.diff(p).subs(p, 0) == R.diff(q).subs(q, 0) == 0
assert S.diff(R, p) == S.expand((1 - h * h) * p + 2 * h * p**3)
assert S.diff(R, q) == S.expand((1 - h * h) * q - 2 * h * q**3)
print("pulled correction", R)
wrong = S.expand((t * x * y).xreplace({t: S.I * h, x: a * q + b * p, y: b * q + a * p}))
assert S.im(wrong) != 0
assert (
    S.diff(
        S.expand((x * x + y * y).xreplace({x: a * q + b * p, y: b * q + a * p})), q, p
    )
    != 0
)


def exit_model(L, tol):
    # F(v) = 2/pi v log v; harmonic correction H above.
    def ode(theta, u):
        logR = -L + u[0]
        tau = u[1] / L
        x, y = cos(theta), sin(theta)

        def F(v):
            return 2 * v * (logR + log(v)) / pi if v else 0

        X = -F(y) - x / 2 - ((1 - tau * tau) * y + 2 * tau * exp(2 * logR) * y**3)
        Y = F(x) + y / 2 + ((1 - tau * tau) * x - 2 * tau * exp(2 * logR) * x**3)
        speed = x * Y - y * X
        assert speed < 0
        return ((x * X + y * Y) / speed, L / speed)

    w = solve_ivp(
        ode, (pi / 4, 0), (log(2) / 2, 0), method="DOP853", rtol=tol, atol=tol / 50
    )
    assert w.success
    m, v = w.y[:, -1]
    assert 2 * (-L + m) / pi + 1 - (v / L) ** 2 - 2 * (v / L) * exp(2 * (-L + m)) < 0
    return v


for L in [20, 200, 2000, 20000]:
    a, b = [exit_model(L, tol) for tol in (1e-9, 1e-12)]
    assert abs(a - b) < 1e-8 and abs(b - pi * pi / 8) < 5 / L
    print("L =", L, "L times model exit", round(b, 11))
