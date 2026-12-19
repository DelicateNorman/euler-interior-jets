# Closing the upper estimate

If $Y$ has zero normal component, p. 18 and the two potentials of p. 3 bound $N_p(DY)$ by
$$
               C\big(N_p(\operatorname{div}Y)+N_p(\operatorname{curl}Y)\big).
$$
The same bound holds for $A_p(Y)$. Indeed the mean is controlled by $\int_D Y_i=-\int_D x_i\operatorname{div}Y$, and Poincaré handles the global part. Morrey gives $\mathcal S_2Y\le C\|DY\|_8$ by $r^{3/4}\le C\mu(r)$, so apply p. 16.

Fix $N$, set $p_j=8N/j$, $a_j=A_{p_j}(Y_j)$ through order $N$. Use (2), subtracting the lift and applying p. 17 to its divergence, curl and full $A_{p_j}$ norm. Thus
$$
 a_1\le C B(8N)\|f\|_\Omega,\qquad
 a_k\le C\sum_{i+j=k} a_i a_j\quad (k>1).
$$
These estimates apply directly to (2) at finite orders by the integral and product bounds, starting with finite $N_{8N}(f)$. The Catalan bound and Morrey at the root give
$$
                  \|P_N(f;\cdot)\|_\infty\le(C S_N\|f\|_\Omega)^N .
$$

For a compact time interval the inverse flow has a uniform Hölder bound $H r^\gamma$, $0<\gamma\le1$, by bounded-curl log-Lipschitz continuity. Restart with the transported curl and modulus $\widetilde\Omega(r)=\Omega(\min(2,Hr^\gamma))$, enlarging $H\ge2$. It has the same required monotonicities. Its sums are at most $C_{H,\gamma} S_N$ by grouping $\gamma j-\log H$ by integer parts, bounding the nonpositive prefix separately. The transported norm is bounded by the original one. This proves the theorem.
