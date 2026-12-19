"""Checks for the disk upper estimate. Assertions must be enabled."""

from fractions import Fraction as F
import sympy as s

x, y, l, a, b = s.symbols("x y l a b", real=True)
A = (x - a) ** 2 + (y - b) ** 2
B = (1 - x * a - y * b) ** 2 + (y * a - x * b) ** 2
R = x * x + y * y
assert s.expand(B - A - (1 - R) * (1 - a * a - b * b)) == 0
# Radial derivative of log distances on the wall.
d = (x * s.diff(A, x) + y * s.diff(A, y)) / (2 * A) + (
    x * s.diff(B, x) + y * s.diff(B, y)
) / (2 * B)
assert (
    s.cancel((d - 1).subs(y, 2 * l / (1 + l * l)).subs(x, (1 - l * l) / (1 + l * l)))
    == 0
)
assert s.diff(-R / 2, x, 2) + s.diff(-R / 2, y, 2) == -2
# Boundary term in the integrated Hessian identity, using a local normal frame.
p, q, Hnn, Hnt, Htt = s.symbols("p q Hnn Hnt Htt")
boundary = (Hnn + Htt) * p - Hnn * p - Hnt * q
assert s.expand(boundary.subs({q: 0, Htt: p})) == p**2
assert s.expand(boundary.subs({p: 0, Hnt: -q})) == q**2
print("disk kernel identity, normalized Neumann correction, both Hessian wall terms OK")

# Compute worst cost over every ordered binary split by dynamic programming.
cost = [0, 0]
for k in range(2, 193):
    cost.append(max(cost[i] + cost[k - i] + F(i * (k - i), k) for i in range(1, k)))
    assert cost[k] <= k * (k - 1).bit_length()
print("maximum sum ij/(i+j) at 192 leaves:", cost[192])
for n in range(2, 121):
    p = F(8)
    for i in range(1, n):
        j = n - i
        q, r = F(8 * n, i), F(8 * n, j)
        assert p / q + p / r == 1 and p / q / r == F(i * j, 8 * n * n)
print("7140 exponent triples; both product costs checked")
# Reserve one difference leaf. Parent and child exponents include the same
# reserve exactly once, also for the maximally unbalanced splits.
splits = 0
for N in (2, 7, 23, 96):
    for n in range(2, N + 1):
        for i in range(1, n):
            j = n - i
            for first in (0, 1):
                u = F(i, 16 * N) + F(first, 16)
                v = F(j, 16 * N) + F(1 - first, 16)
                assert u + v == F(n, 16 * N) + F(1, 16) <= F(1, 8)
                assert u + v != F(n, 16 * N)
                splits += 1
print("difference-leaf splits with reserve:", splits)
