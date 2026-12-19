"""Independent exact series arithmetic for the tangent signal."""

from fractions import Fraction as F
from math import factorial as fac
import mpmath as mp

N = 101
sin = [F((-1) ** (j // 2), fac(j)) if j % 2 else F(0) for j in range(N + 1)]
cos = [F((-1) ** (j // 2), fac(j)) if j % 2 == 0 else F(0) for j in range(N + 1)]
# A = cos(u) integral_0^u sec(t) dt
sec = [F(1)]
for k in range(1, N + 1):
    sec.append(-sum(cos[i] * sec[k - i] for i in range(1, k + 1)))
A = [
    sum((cos[k - j] * sec[j - 1] / j for j in range(1, k + 1)), F(0))
    for k in range(N + 1)
]
# Independently use Riccati recursion and A''+A=-tan.
tan = [F(0)]
B = [F(0), F(1)]
for k in range(N):
    tan.append((int(k == 0) + sum(tan[i] * tan[k - i] for i in range(k + 1))) / (k + 1))
    if k + 2 <= N:
        B.append((-tan[k] - B[k]) / ((k + 2) * (k + 1)))
assert A == B and A[3] == -F(1, 3)
assert all(A[j] == 0 for j in range(0, N + 1, 2))
assert A[5] == 0 and A[7] == -F(1, 315)
assert all(A[j] < 0 for j in range(7, N + 1, 2))
print("Two exact recursions agree through order", N)
mp.mp.dps = 60
for k in [7, 13, 25, 51, 101]:
    val = mp.mpf(A[k].numerator) / A[k].denominator
    ratio = val * k * (k - 1) / (-2) * (mp.pi / 2) ** (k - 1)
    print(k, "pole ratio", mp.nstr(ratio, 14))
    assert abs(ratio - 1) < 8 / (k - 2) ** 2
