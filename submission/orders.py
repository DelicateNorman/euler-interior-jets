"""Exact arithmetic: tree accounting, Chebyshev and order extraction."""

from fractions import Fraction as F
from math import comb, factorial

# All possible ordered forests of total root order j formed from previous trees.
# Derive maxima by a knapsack recurrence, not a depth estimate.
A = [0]
B = [0]
for n in range(1, 97):

    def root(v):
        w = [0]
        for m in range(1, n + 1):
            w.append(
                max([w[m - 1]] + [w[m - j] + v[j] for j in range(1, min(m, n - 1) + 1)])
            )
        return w[n]

    A.append(n + root(A))
    B.append(1 + root(B))
    assert A[n] <= n * n and B[n] <= 2 * n - 1
    assert B[n] == 2 * n - 1  # full binary trees
    if n >= 4:
        assert A[n] > 2 * n - 1
    for i in range(1, n):
        assert F(i, 4 * n) + F(n - i, 4 * n) == F(n, 4 * n)
print("root order 96: worst total order and node count", A[-1], B[-1])
# Normalized jet on a data line. Include nonzero lower powers (background).
for n in range(1, 49):
    nodes = [F(-1, 2) + F(j, n) for j in range(n + 1)]
    coeff = [F((-1) ** (n - j) * comb(n, j) * n**n, factorial(n)) for j in range(n + 1)]
    got = sum(w * (7 + 3 * t) ** n for t, w in zip(nodes, coeff))
    assert got == 3 ** n and sum(map(abs, coeff)) == F((2 * n) ** n, factorial(n))
    assert got - coeff[0] * (7 + 3 * nodes[0]) ** n != got
print("48 affine leading coefficients; dropped node detected for each")
# Degree loss and two-root estimate on the small complex disk:
# use an independent absolute coefficient recurrence for T_j on |w| <= 1/4.
P = [1]
Q = [0, 1]
for j in range(1, 161):
    assert Q[1] == (j * (-1) ** ((j - 1) // 2) if j % 2 else 0)
    assert sum(abs(c) * 4 ** (j - i) for i, c in enumerate(Q)) <= 6**j
    P, Q = Q, [-P[0]] + [
        2 * Q[i - 1] - (P[i] if i < len(P) else 0) for i in range(1, j + 2)
    ]
print("Chebyshev derivative and complex majorant through degree 160")
