"""Moving-source derivative versus Eulerian transport at a remote observer.

Use the actual static disk cross and four signed copies of a compact test bump.
Quadrature is diagnostic; in the argument the identity is by transport.
"""

import numpy as np
from numpy.polynomial.legendre import leggauss


def base(x, y):
    # The formula from review #3380, via separated variables in quadrant I.
    a, b = (1 + 1j) / 2, (1 - 1j) / 2
    Q = b * x + a * y
    P = a * x + b * y

    def F(z):
        T = 4 * z**4
        return z / np.pi * (np.log(2 * z**2) - (1 + 1 / T) * np.log1p(T) / 2)

    A, B = F(Q) + P / 2, F(P) + Q / 2
    return -(a * A + b * B).real + 1j * (b * A + a * B).real


def compare(n, z):
    t, w = leggauss(n)
    dx = 0.019
    x = 0.067 + dx * t[:, None]
    y = 0.072 + dx * t[None, :]
    U = base(x, y)
    # Compact C^4 test on the reference square.
    g = (1 - t * t) ** 5
    d = -10 * t * (1 - t * t) ** 4 / dx
    h = g[:, None] * g[None, :]
    ht = -U.real * d[:, None] * g[None, :] - U.imag * g[:, None] * d[None, :]
    weight = w[:, None] * w[None, :] * dx**2
    moved = 0j
    advected = 0j
    wrong = 0j
    for sx in (-1, 1):
        for sy in (-1, 1):
            W = sx * x + 1j * sy * y
            V = sx * U.real + 1j * sy * U.imag
            # Physical conjugate velocity, divided by -i/(2 pi).
            image = W.conj() / (1 - z * W.conj())
            K = 1 / (z - W) + image
            DK = V / (z - W) ** 2 + V.conj() / (1 - z * W.conj()) ** 2
            moved += sx * sy * np.sum(weight * h * DK)
            advected += sx * sy * np.sum(weight * ht * K)
            wrong += (
                sx
                * sy
                * np.sum(
                    weight * h * (V / (z - W) ** 2 - V.conj() / (1 - z * W.conj()) ** 2)
                )
            )
    mass = np.sum(weight * h)
    return moved / mass, advected / mass, wrong / mass


for z in (0.37 + 0.29j, 0.6 + 0.8j, 0.28 + 0.96j):
    data = [compare(n, z) for n in (24, 48, 80)]
    for moved, transport, bad in data:
        assert abs(moved - transport) < 2e-12
        assert abs(moved - bad) > 1e-7
    assert max(abs(row[0] - data[-1][0]) for row in data) < 2e-12
    print(
        "observer",
        z,
        "source derivative",
        data[-1][0],
        "transport discrepancy",
        max(abs(row[0] - row[1]) for row in data),
    )
