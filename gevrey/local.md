# Returning to the disk

For each disk ball of radius $r$ its preimage fits in a square inside the original square of side comparable to $r$ (enlarge the side by a fixed factor, capped at two). Its image lies in a concentric enlarged ball. A dyadic descendant of side $h$ fits after mapping inside a ball centered at any of its image points of radius at most $Ch$ and comparable area. Comparison with the ball mean therefore bounds $F^\#$ on the initial square by $C Sf/w(r)$, in corresponding coordinates.

Apply (3) with $a=4$ and compare means with bounded area ratios. This gives
$$
              S_4 f\le C\{\mathcal M[(Sf)^4]\}^{1/4}.
$$
The first line of (2) follows. For the second use the whole square in (3) at $a=4$; all weights are at least $\sqrt{\delta/2}$. For the third, partition into squares of side comparable to $\delta$. On each, the sharp function is bounded by $CSf$ and the mean by $C\delta^{-1}\|f\|_2$. Apply (3) with $a=p$ and sum in $L^p$, giving exactly the stated cost.

### A smooth multiplier

For any fixed Lipschitz multiplier $b$,
$$
                N_p(b f)\le C_b N_p(f).
$$
Indeed compare with $b(x)\langle f\rangle_B$. Besides the term controlled by $S f$ there is a contribution bounded by
$$
 C_b w(r) r\,m_2(f;B)\le C_b w(r)\sqrt r\,\|f\|_4
             \le C_b\sqrt\delta\|f\|_4 .
$$
Use (2). In particular multiplying by a coordinate does not cost an extra factor of the large exponent.
