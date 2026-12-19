"""Reflections, wall tangency and the coefficient of the singular derivative."""

import sympy as S

z, Z, W, Q, P = S.symbols("z Z W Q P")
i = S.I


def velocity(z, Z, W):
    return 1 / (z - Z) + W / (1 - z * W)


def reflected(z, Z, W):
    return (
        velocity(z, Z, W)
        + velocity(z, -Z, -W)
        - velocity(z, W, Z)
        - velocity(z, -W, -Z)
    )


v = reflected(z, Z, W)
g = 4 * z * Z * (1 - z**4) * (1 - Z**4) / ((z**2 - Z**2) ** 2 * (1 - z**2 * Z**2) ** 2)
assert S.cancel(S.diff(v, Z) - g) == 0
assert S.cancel(S.diff(v, W).subs(W, 0)) == 0
assert S.cancel(z * v - reflected(1 / z, W, Z) / z) == 0
assert S.cancel(v.subs(z, 1)) == 0
assert S.cancel(v.subs(z, i)) == 0
a = (1 + i) / 2
b = (1 - i) / 2
x = a * Q + b * P
y = b * Q + a * P
assert S.expand(x + i * y - (1 + i) * Q) == S.expand(x - i * y - (1 - i) * P) == 0
print("four images; derivative; wall tangency; the two wall axes; Q,P transform OK")
