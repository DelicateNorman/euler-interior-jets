"""Real Cartesian vector kernel, exact trigonometric integration by moments."""

from math import factorial
from functools import lru_cache
import sympy as s

x, y, t = s.symbols("x y t")


def pol(v):
    return s.Poly(v, x, y, domain=s.QQ)


X, Y, O = map(pol, [x, y, 0])


@lru_cache(None)
def moment(a, b):
    # (1/pi) integral of cos^a sin^b
    if a % 2 or b % 2:
        return 0
    j, k = a // 2, b // 2
    return s.Rational(
        2 * factorial(a) * factorial(b),
        4 ** (j + k) * factorial(j) * factorial(k) * factorial(j + k),
    )


def integrate(p):
    return sum(c * moment(j, k) for (j, k), c in p.terms())


def test(M, n):
    assert s.expand(M.det()) == 1 and M.subs(t, 0) == s.eye(2)
    D = (M.diff(t) * M.adjugate()).applyfunc(s.expand)
    A = D.subs(t, 0)
    I = s.I
    beta = (A[0, 0] - A[1, 1] + I * (A[0, 1] + A[1, 0])) / 2
    a, b = (M * s.Matrix([x, y])).applyfunc(s.expand)
    den = s.expand(a * a + b * b)
    # Forcing = -J M e / |M e|^2 on the unit circle, after multiplying by 2 pi.
    # Use den[0]=1 there. Compute the two real components by division.
    F = []
    W = [(O, O)]
    changed = False
    for j in range(n):
        q = [pol(b.coeff(t, j)), -pol(a.coeff(t, j))]
        for k in range(1, j + 1):
            h = pol(den.coeff(t, k))
            q = [u - h * v for u, v in zip(q, F[j - k])]
        F.append(q)
        r = q.copy()
        for k in range(j):
            B = D.applyfunc(lambda z: z.coeff(t, k))
            for l in range(2):
                for m in range(2):
                    r[l] += W[j - k][m].mul_ground(B[l, m])
        z = [v.mul_ground(s.Rational(1, j + 1)) for v in r]
        W.append(z)

        def proj(k):
            c = pol(s.chebyshevt(k, x))
            return integrate(c * z[0]) - I * integrate(c * z[1])

        actual = proj(2 * j + 1)
        expected = I * (-beta) ** j / (j + 1)
        assert s.expand(actual - expected) == 0 and proj(2 * j + 3) == 0
        if j == 1 and beta != 0:
            assert s.expand(actual + expected) != 0
            assert s.expand(actual - 2 * expected) != 0
        if j and proj(2 * j - 1) != 0:
            changed = True
    print("order", n, "beta", beta, "last", actual, "lower mode seen", changed)
    return changed


def shear(a, b):
    return s.Matrix([[1 + a * b, a], [b, 1]])


assert test(shear(2 * t - t**2, t + t**3), 12)
P = s.Matrix([[3, -4], [4, 3]]) / 5
assert test(P * shear(t + t**2, t - 2 * t**2) * P.T, 10)
assert test(shear(3 * t**2, -(t**3)), 9)
assert not test(s.eye(2), 8)
print("Cartesian moments, higher mode, sign and factor controls passed")
