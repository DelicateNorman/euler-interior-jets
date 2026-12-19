"""Eulerian coefficient check of the small-scale prediction on the disk.
Use z=x+iy, w=x-iy, formal time s=i*t; all coefficients are rational.
"""

from math import comb
from flint import fmpq as Q


def add(p, a, b, c):
    if c:
        p[a, b] = p.get((a, b), 0) + c


def clean(p):
    return {k: v for k, v in p.items() if v}


def velocity(f):
    # 4*d_z*d_w stream = f; subtract the harmonic extension of its wall value.
    h = {}
    for (a, b), c in f.items():
        d = c / (4 * (a + 1) * (b + 1))
        add(h, a + 1, b + 1, d)
        add(h, a - min(a, b), b - min(a, b), -d)
    assert {
        (a - 1, b - 1): 4 * a * b * c for (a, b), c in h.items() if a * b and c
    } == f
    edge = {}
    for (a, b), c in h.items():
        edge[a - b] = edge.get(a - b, 0) + c
    assert not any(edge.values())
    return (
        {(a, b - 1): 2 * b * c for (a, b), c in h.items() if b and c},
        {(a - 1, b): -2 * a * c for (a, b), c in h.items() if a and c},
    )


def rhs(out, V, p):
    for (a, b), c in p.items():
        if a:
            for (i, j), d in V[0].items():
                add(out, a - 1 + i, b + j, -a * c * d)
        if b:
            for (i, j), d in V[1].items():
                add(out, a + i, b - 1 + j, -b * c * d)


def run(n, q):
    f = [{(2, 0): Q(1, 2), (0, 2): Q(1, 2)}]
    m = 2 * n - 1
    h = [
        {
            key: Q((-1) ** k * comb(q, k), 2)
            for k in range(q + 1)
            for key in [(m + k, k), (k, m + k)]
        }
    ]
    U = []
    V = []
    Path = [(Q(0), Q(0))]
    for k in range(n):
        U.append(velocity(f[k]))
        V.append(velocity(h[k]))
        assert all((0, 0) not in row for row in U[-1])  # center stays fixed
        if not k:
            assert U[0][0][0, 1] == Q(-1, 6)
        P = [w.get((0, 0), 0) for w in V[k]]
        for j in range(k):
            for l in range(2):
                v = U[j][l]
                P[l] += (
                    v.get((1, 0), 0) * Path[k - j][0]
                    + v.get((0, 1), 0) * Path[k - j][1]
                )
        Path.append(tuple(Q(v) / (k + 1) for v in P))
        if k == n - 1:
            break
        df = {}
        dh = {}
        for j in range(k + 1):
            rhs(df, U[j], f[k - j])
            rhs(dh, U[j], h[k - j])
            rhs(dh, V[j], f[k - j])  # full active feedback
        for arr, p in [(f, df), (h, dh)]:
            arr.append({key: v / (k + 1) for key, v in clean(p).items()})
    # radial mass integral r^(2n-1) (1-r^2)^q dr
    mass = Q(1, 2 * n * comb(q + n, n))
    pred = mass / (2 * n * 6 ** (n - 1))
    return Path[-1][1] / pred


if __name__ == "__main__":
    for n in [1, 2, 3, 4, 5]:
        vals = [run(n, q) for q in [0, 8, 32, 128, 512]]
        assert all(0 <= a < b < 1 for a, b in zip(vals, vals[1:]))
        assert vals[-1] > Q(24, 25)
        if n == 2:
            assert vals[0] == 0
        print(
            n,
            "full response / local prediction:",
            *(round(float(v), 8) for v in vals),
            flush=True
        )
    print("complete cancellation at n=2, q=0; all final ratios > 0.96")
