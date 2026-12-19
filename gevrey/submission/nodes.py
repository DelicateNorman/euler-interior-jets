"""Interval calculation of actual scaled coefficients at physical nodes.
Use acb Taylor series. Keep both moving coordinates of the observer.
"""

from flint import acb, arb, acb_series as series, ctx
from math import factorial

I = acb(0, 1)


def solve(n, L, observer, real_source=True, motion=True):
    # Y=B/(eps*s^2) for the q,p observer coordinates.
    eps = arb(1) / L
    s = (-arb(L)).exp() if real_source else arb(0)
    pi = arb.pi()
    c = 2 / pi

    def F(z):
        T = 4 * z**4
        return z / pi * ((2 * z * z).log() - (1 + 1 / T) * (1 + T).log() / 2)

    def dF(z):
        T = 4 * z**4
        return ((2 * z * z).log() + (3 / T - 1) * (1 + T).log() / 2) / pi

    def Fsrc(z):
        if real_source:
            # Direct unscaled log, independently of formula (8).
            return F(s * z) * eps / s
        return -c * z + eps * z * (c * z.log() + (arb(2).log() - arb(1) / 2) / pi)

    q, p = [acb(1)], [acb(1)]
    u, v = [observer / (1 + I)], [observer.conjugate() / (1 - I)]
    a, b = [acb(0)], [acb(0)]
    for k in range(n):
        ctx.cap = k + 1
        Q, P, U, V, A, B = map(series, [q, p, u, v, a, b])

        def kernel(z):
            z2 = z * z
            t = 2 * I * s**2 * Q**2
            w = -2 * I * s**2 * P**2
            return (
                c
                * z
                * (Q**2 + P**2)
                * (1 / ((z2 - t) * (z2 - w)) - 1 / ((1 - z2 * t) * (1 - z2 * w)))
            )

        def step(dst, rhs):
            dst.append(rhs[k] / (k + 1))

        step(q, -Fsrc(P) - eps * Q / 2)
        step(p, Fsrc(Q) + eps * P / 2)
        step(u, -eps * (F(V) + U / 2))
        step(v, eps * (F(U) + V / 2))
        step(
            a,
            -eps * (A / 2 + dF(V) * B) * int(motion)
            + I * kernel((1 - I) * V) / (1 + I),
        )
        step(
            b,
            eps * (B / 2 + dF(U) * A) * int(motion) + I * kernel((1 + I) * U) / (1 - I),
        )
    return (1 - I) * b[n]


def prediction(n, z):
    from fractions import Fraction as F

    k = n - 2
    A = [F(0), F(1)]
    t = [F(0)]
    for j in range(k):
        t.append((int(j == 0) + sum(t[l] * t[j - l] for l in range(j + 1))) / (j + 1))
        A.append((-t[j] - A[j]) / ((j + 1) * (j + 2)))
    c = 2 / arb.pi()
    a = arb(A[k].numerator) / A[k].denominator
    return (
        I
        * c
        * (1 / z**3 - z)
        * (2 * c) ** k
        * (2 * c * a - 2 * ((-1) ** ((k - 1) // 2)) / arb(factorial(k)))
        / (n * (n - 1))
    )


def extract(n, z, physical=True, motion=True):
    # epsilon=(1+j/n)/(2*K*n); integer 1/eps not required
    K = 8
    e = [arb(n + j) / (2 * K * n * n) for j in range(n + 1)]
    values = [solve(n, 1 / y, z, physical, motion) for y in e]
    total = acb(0)
    for j, y in enumerate(e):
        w = arb(1)
        d = arb(0)
        for k, u in enumerate(e):
            if j != k:
                w *= -u / (y - u)
                d -= 1 / u
        total += w * d * values[j]
    assert total.is_finite()
    return total


def run(n, bits):
    ctx.prec = bits
    z = acb(arb(2) / 5, arb(1) / 5)
    got = extract(n, z)
    target = prediction(n, z)
    err = abs((got - target) / target)
    print(
        "n",
        n,
        "bits",
        bits,
        "prediction",
        target.str(7),
        "rel difference",
        err.str(7),
        flush=True,
    )
    assert err < arb(10) ** (-5 * n)
    assert abs((got + target) / target) > 1
    return got


if __name__ == "__main__":
    for n, bits in [(5, 1300), (7, 1710), (11, 2200), (17, 3100)]:
        current = run(n, bits)
        if n == 11:
            fine = run(n, bits + 400)
            assert current.overlaps(fine)
    ctx.prec = 900
    z = acb(arb(2) / 5, arb(1) / 5)
    for n in [5, 7, 11]:
        exact = prediction(n, z)
        limit = extract(n, z, physical=False)
        assert (limit - exact).contains(0)
        assert abs((limit - exact) / exact) < arb("1e-100")
        assert not (limit + exact).contains(0)
        # Integrating without the observer matrix should not alter the
        # first epsilon derivative beyond degree two, but changes the samples.
        assert (extract(n, z, physical=False, motion=False) - exact).contains(0)
        assert not (
            solve(n, 8 * n, z, False) - solve(n, 8 * n, z, False, False)
        ).contains(0)
    print(
        "limit polynomial, higher precision, observer motion and reversed sign controls OK"
    )
