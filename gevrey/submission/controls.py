"""Independent symbolic controls for the finite-order test."""

import json
from pathlib import Path
from math import factorial
from finite import (
    S,
    X,
    Y,
    x,
    y,
    poly,
    wall,
    zero,
    Reject,
    jets,
    verify,
    harmonic,
    size_bound,
)

obj = json.loads(Path(__file__).with_name("example.json").read_text())


def bad(d, word):
    try:
        verify(d)
    except Reject as e:
        assert word in str(e)
        print("rejected", e)
    else:
        raise AssertionError("invalid test accepted")


bad(dict(obj, ratio=[1, 10]), "threshold")
bad(dict(obj, terms=[[0, 0, 11, 10]]), "budget")
bad(dict(obj, order=True), "order")
bad(dict(obj, ratio=[0, 1]), "ratio")
bad(dict(obj, terms=[[1, -1, 3, 7]]), "coefficient")
bad(dict(obj, terms=[[1, 0, 3, 0]]), "coefficient")
bad(dict(obj, point=[0, 0]), "fields")
bad(dict(obj, terms=[[0, 0, 0, 1]]), "threshold")
try:
    harmonic(poly(3))
except Reject as e:
    assert "incompatible" in str(e)
else:
    raise AssertionError("invalid mean flux accepted")
f = poly(2 + 4 * (x * x + y * y))
R = jets(f, 9)
for j, (u, v) in enumerate(R):
    a, b = [(X, Y), (-Y, X), (-X, -Y), (Y, -X)][j % 4]
    c = ((X**2 + Y**2 + 1) ** j).mul_ground(S.Rational(1, factorial(j)))
    assert (u, v) == (a * c, b * c)
print("incompatible flux rejected, differential rotations match through order 9")
# Independent check on the nonlinear example: form the time polynomials,
# differentiate the pulled velocity one-form BEFORE extracting coefficients.
t = S.Symbol("t")
f = poly(x / 12 + y * y / 17 - x * y / 35)
assert size_bound(f) == S.Rational(1219, 1428)


def full(R):
    u, v = [
        S.Poly(sum(z.as_expr() * t**i for i, z in enumerate(row)), t, x, y)
        for row in zip(*R)
    ]
    det = u.diff(x) * v.diff(y) - u.diff(y) * v.diff(x)
    p = u.diff(x) * u.diff(t) + v.diff(x) * v.diff(t)
    q = u.diff(y) * u.diff(t) + v.diff(y) * v.diff(t)
    rot = q.diff(x) - p.diff(y)

    def coef(z, n):
        return S.Poly.from_dict(
            {(i, j): a for (k, i, j), a in z.terms() if k == n}, x, y, domain=S.QQ
        )

    return [
        all(coef(det - 1, n) == zero for n in range(7)),
        all(coef(rot, n) == (f if n == 0 else zero) for n in range(6)),
        all(coef(u * u + v * v - 1, n).rem(wall).is_zero for n in range(7)),
    ]


R = jets(f, 6)
assert all(full(R))
for dv in [(X, zero), (-Y, X), (poly(1), zero)]:
    S1 = R[:-1] + [tuple(a + b for a, b in zip(R[-1], dv))]
    assert not all(full(S1))
print("assembled nonlinear jets verified; three last-order mutations rejected")
