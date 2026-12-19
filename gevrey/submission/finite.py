"""Exact one-order tests for polynomial data on the disk. No asymptotic verdict."""

import json
from sys import argv, exit
import sympy as S

x, y = S.symbols("x y")


def poly(f):
    return S.Poly(f, x, y, domain=S.QQ)


X, Y, zero = map(poly, (x, y, 0))
wall = X**2 + Y**2 - 1


class Reject(Exception):
    pass


def require(b, s):
    if not b:
        raise Reject(s)


def particular(f):
    # Right inverse for Delta: integrate twice in x, remove y-error.
    u = zero
    while not f.is_zero:
        h = f.integrate(x).integrate(x)
        u += h
        f = -h.diff(y).diff(y)
    return u


def harmonic(d):
    # The remainder has x-degree <=1: C(y)+x D(y).
    # On the wall (y+i x)^k is T_k(y)+i x U_{k-1}(y);
    # both leading coefficients are 2^(k-1).
    r = d.rem(wall)
    ans = zero
    a, b = poly(1), zero
    modes = []
    for k in range(1, int(max(0, r.total_degree())) + 1):
        a, b = Y * a - X * b, X * a + Y * b
        modes.append((k, a, b))
    for k, a, b in reversed(modes):
        c = r.coeff_monomial(y**k)
        e = r.coeff_monomial(x * y ** (k - 1))
        u = (a * c + b * e).mul_ground(S.Rational(1, 2 ** (k - 1)))
        r -= u.rem(wall)
        ans += u.mul_ground(S.Rational(1, k))
    require(r.is_zero, "incompatible normal trace")
    return ans


def reconstruct(div, curl, g):
    h = particular(div)
    k = particular(curl)
    u = h.diff(x) - k.diff(y)
    v = h.diff(y) + k.diff(x)
    p = harmonic(g - X * u - Y * v)
    return u + p.diff(x), v + p.diff(y)


def jets(f, n):
    U = [(X, Y)]
    for k in range(1, n + 1):
        div, curl, g = zero, (f if k == 1 else zero), zero
        for j in range(1, k):
            a, b = U[k - j]
            c, d = U[j]
            div -= a.diff(x) * d.diff(y) - b.diff(x) * c.diff(y)
            cross = (
                a.diff(y) * c.diff(x)
                + b.diff(y) * d.diff(x)
                - a.diff(x) * c.diff(y)
                - b.diff(x) * d.diff(y)
            )
            curl -= cross.mul_ground(S.Rational(j, k))
            g -= (a * c + b * d).mul_ground(S.Rational(1, 2))
        u, v = reconstruct(div, curl, g)
        require(u.diff(x) + v.diff(y) == div, "divergence")
        require(v.diff(x) - u.diff(y) == curl, "curl")
        require((X * u + Y * v - g).rem(wall).is_zero, "wall")
        U.append((u, v))
    return U


def size_bound(f):
    A = sum(map(abs, f.coeffs()))
    if not A:
        return S.Integer(0)
    D = sum((i + j) * abs(a) for (i, j), a in f.terms())
    if D <= A:
        return A + 2 * D
    k = 0
    while A * 2**k < D:
        k += 1
    return A + 2 * A * (1 + k)


def verify(obj):
    require(type(obj) is dict and set(obj) == {"order", "terms", "ratio"}, "fields")
    n, terms, ratio = obj["order"], obj["terms"], obj["ratio"]
    require(type(n) is int and n > 0, "order")

    def row(v, k):
        return type(v) is list and len(v) == k and all(type(z) is int for z in v)

    require(row(ratio, 2) and min(ratio) > 0, "positive ratio")
    require(type(terms) is list and terms, "terms")
    f = zero
    for r in terms:
        require(row(r, 4) and min(r[0:2]) >= 0 and r[3] > 0, "coefficient")
        i, j, a, b = r
        f += poly(S.Rational(a, b) * x**i * y**j)
    budget = size_bound(f)
    require(budget <= 1, "norm budget")
    v = jets(f, n)[-1]
    point = {x: S.Rational(1, 2), y: S.Rational(1, 4)}
    result = [z.eval(point) for z in v]
    sq = sum(z * z for z in result)
    weight = 1 + (n - 1).bit_length()
    require(sq >= (weight * S.Rational(*ratio)) ** (2 * n), "one-order threshold")
    return dict(
        finite_order_certified=n,
        budget=str(budget),
        vector=list(map(str, result)),
        squared=str(sq),
    )


if __name__ == "__main__":
    try:
        with open(argv[1]) as f:
            result = verify(json.load(f))
    except (OSError, ValueError, IndexError, Reject) as e:
        print(json.dumps({"finite_order_certified": False, "reason": str(e)}))
        exit(1)
    print(json.dumps(result))
