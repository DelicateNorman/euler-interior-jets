"""Stress radial extrapolation and the loss budget using exact arithmetic."""

from fractions import Fraction as Q
from math import prod, comb


def check(n):
    u = [1 + Q(j, n) for j in range(n + 1)]
    w = [prod(y / (y - x) for y in u if x != y) for x in u]
    assert sum(map(abs, w)) <= 12**n

    def moment(k):
        return sum(a * x**k for x, a in zip(u, w))

    assert moment(0) == 1 and all(moment(k) == 0 for k in range(1, n + 1))
    # Degree n+1 is NOT removed; sign change in a weight is NOT harmless.
    assert moment(n + 1) == (-1) ** n * prod(u)
    assert sum(map(abs, w)) != 1 and sum(w) - 2 * w[n // 2] != 1
    # Rational model with high Taylor tail; exact residue evaluation at 0.
    for D in [Q(1, 64), Q(1, 2 ** (11 * n))]:
        v = sum(a / (1 - x * D) for x, a in zip(u, w))
        error = v - 1
        formula = (-1) ** n * D ** (n + 1) * prod(u) / prod(1 - x * D for x in u)
        assert error == formula != 0
        assert abs(error) < 2 * 12**n * (2 * D) ** (n + 1)
    print(n, "moment controls passed; norm <=", 12**n)


for n in (1, 2, 3, 8, 16, 32, 64):
    check(n)

# Check the upper-envelope dyadic shift claim on every decreasing
# nonnegative sequence of length 8N, via extreme rays (step sequences).
count = 0
for N in (1, 2, 7, 16, 64, 256):
    for i in (0, 1, 2, 3, 8, 19, 50, 500):
        for m in range(8 * N + 1):
            # unshifted first m terms 1 then 0; entries <=0 index equal 1
            shifted = min(i, 8 * N) + min(m, max(8 * N - i, 0))
            assert shifted <= m + i
            count += 1
print(count, "extreme step/shift cases")
for n in range(1, 257):
    # L_n = 1 + ceil(log2 n); powers of two matter.
    L = 1 + (n - 1).bit_length()
    assert 2 ** (L - 1) >= n and (L == 1 or 2 ** (L - 2) < n)
    h = sum(Q(1, j + 2) for j in range(1, n + 1)) + 1
    assert 3 * h >= L
print("ceiling and harmonic lower comparison through 256")
