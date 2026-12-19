"""Extract U^(n-1) V by two independent methods with nonzero frozen terms."""

from fractions import Fraction as F
from math import factorial, comb


def P(n, X, Y):
    return (X - 2 * Y) ** n + X * (X + Y) ** (n - 1)


def DP(n, x, y, h, k):
    r = n * (x - 2 * y) ** (n - 1) * (h - 2 * k) + h * (x + y) ** (n - 1)
    return r + ((n - 1) * x * (x + y) ** (n - 2) * (h + k) if n > 1 else 0)


def extract(n, j, u0, v0):
    scale = F(1, 2**j)
    step = F(1, 2**n)

    def value(u, v):
        x = u0 + scale * (3 * u + step * v)
        y = v0 + scale * (u - 3 * step * v)
        return P(n, x, y)

    # For total degree <= n use first differences in V and order n-1 in U.
    l = F(1, n + 1)
    d = sum(
        (-1) ** (n - 1 - i) * comb(n - 1, i) * (value(i * l, 1) - value(i * l, 0))
        for i in range(n)
    )
    got = d / (l ** (n - 1) * factorial(n - 1))
    expected = DP(n, 3, 1, 1, -3) * scale**n * step
    assert got == expected and expected != 0
    assert got != DP(n, 3, 1, 1, -3) * scale**n


for j in (1, 3, 8):
    for n in range(1, 25):
        for c in [(F(5, 7), -3), (-1, F(4, 9))]:
            extract(n, j, *c)
print("144 mixed coefficient checks including n=1; missing probe weight rejected")
