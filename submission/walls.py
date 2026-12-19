"""Independent exact checks of signed zoom, circulation and jet estimates."""

import sympy as S

s, x, y, z, w = S.symbols("s x y z w", real=True)
# Disk Green function: log |Z-W| - log |1-Z conjugate(W)|,
# with the 2 pi prefactor suppressed. Test both signs of the scale.
u, v, p, q = S.symbols("u v p q", real=True)
dist = (u - p) ** 2 + (v - q) ** 2
image = (1 - u * p - v * q) ** 2 + (v * p - u * q) ** 2
assert S.expand(dist - image + (1 - u**2 - v**2) * (1 - p**2 - q**2)) == 0
vel = lambda h: S.Matrix([-S.diff(h, v), S.diff(h, u)])
K = vel(S.log(dist) / 2)
H = -vel(S.log(image) / 2)
for field in [K, H]:
    assert S.cancel(field[0].diff(u) + field[1].diff(v)) == 0
    assert S.cancel(field[1].diff(u) - field[0].diff(v)) == 0
free = K.subs({u: x, v: y, p: z, q: w})
for a, c in [(S.Rational(2, 5), S.Rational(-1, 3)), (0, 0)]:
    d = {u: a + s * x, v: c + s * y, p: a + s * z, q: c + s * w}
    assert (s * K.subs(d) - free).applyfunc(S.cancel) == S.zeros(2, 1)
    assert image.subs(d).subs(s, 0) == (1 - a**2 - c**2) ** 2
    # A directional-derivative check for a nonsymmetric source and target.
    pt = {x: 0, y: 2, z: S.Rational(1, 2), w: S.Rational(-1, 4)}
    phys = (s**2 * (K + H).subs(d).subs(pt)).applyfunc(S.cancel)
    assert phys.diff(s).subs(s, 0) == free.subs(pt)
    assert phys.diff(s, 2).subs(s, 0) == 2 * H.subs({u: a, v: c, p: a, q: c})
    assert phys.subs(s, S.Rational(-1, 100)) != S.zeros(2, 1)
    assert phys.diff(s).subs(s, 0) != -free.subs(pt)
print("disk: free/image, center and eccentric jets, signed dilation OK")

# Inner circle has clockwise orientation. Use radial vorticity r^j.
r, h = S.symbols("r h", positive=True)
for j in range(13):
    A = (1 - h ** (j + 2)) / ((j + 2) ** 2 * S.log(h))
    psi = (r ** (j + 2) - 1) / (j + 2) ** 2 + A * S.log(r)
    assert psi.subs(r, 1) == 0 and S.simplify(psi.subs(r, h)) == 0
    period = -h * psi.diff(r).subs(r, h)
    density = S.integrate(r ** (j + 1) * S.log(r) / S.log(h), (r, h, 1))
    assert S.simplify(period - density) == 0
    corrected = S.simplify(psi.diff(r) + density / r)
    assert S.simplify(corrected.subs(r, h)) == 0
    assert S.simplify((r * corrected).diff(r) - r ** (j + 1)) == 0
    assert S.simplify(period.subs(h, S.Rational(1, 2))) != 0
print("13 annulus source moments: inner periods and harmonic correction OK")
