"""Independent Cartesian Lagrangian div-curl check against Eulerian transport."""

from pathlib import Path
import sys
from math import comb
from disk import run

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "gevrey" / "submission"))
from finite import jets, poly, x, y, S

p = poly(x * x - y * y)
for n in (1, 2, 3):
    m = 2 * n - 1
    for q in (0, 1, 2):
        h = poly(
            sum(
                comb(m, j) * (-1) ** (j // 2) * x ** (m - j) * y**j
                for j in range(0, m + 1, 2)
            )
            * (1 - x * x - y * y) ** q
        )

        # Centered difference for degrees one and two; for three use Richardson.
        def diff(k):
            def coeff(t):
                u, v = jets(p + h.mul_ground(t), n)[n]
                return u.eval({x: 0, y: 0}) - S.I * v.eval({x: 0, y: 0})

            return (coeff(k) - coeff(-k)) / (2 * k)

        c = diff(1)
        if n == 3:
            c = (4 * c - diff(2)) / 3
        pred = S.I**n * S.Rational(1, 4 * n * n * comb(n + q, n) * 6 ** (n - 1))
        ratio = S.expand(c / pred)
        assert ratio == S.Rational(str(run(n, q)))
        print("matched", n, q, "ratio", ratio)
