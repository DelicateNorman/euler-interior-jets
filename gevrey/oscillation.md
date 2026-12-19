# Constant subtraction

We give the details for (5) to keep its exponent dependence explicit. At $x\in\bar D$ take a ball $B$ of radius $h$ as above, and $B_j$ the concentric clipped balls of radii $\min(2,2^j h)$. Subtract $\langle f\rangle_{B_1}$ before applying $T$, harmless for the oscillation because $T1$ is constant. The part on $B_1$ contributes at most $C o_2(f;B_1)$ by the $L^2$ bound.

On the remaining annuli compare $T$ at each point of $B$ with its value at $x$. The off-support derivative estimate bounds the oscillation from $B_{j+1}\setminus B_j$, $j\ge1$, by
$$
 C 2^{-j}\big\langle |f-\langle f\rangle_{B_1}|\big\rangle_{B_{j+1}}
      \le C2^{-j}\sum_{i=1}^{j+1}o_2(f;B_i).
$$
For the second inequality telescope the means using the bounded area ratios. Since $w(h)/w(\min(2,2^i h))\le 2^{i/2}$, the weighted sum is bounded by $C Sf(x)$, a convergent geometric estimate independent of $\delta$. This proves (5).

### Zero normal fields

Let $Y\cdot\nu=0$ on the circle. Solve for a gradient with divergence $\operatorname{div}Y$ by Neumann inversion, then a rotated gradient with curl $\operatorname{curl}Y$ by Dirichlet inversion. Their sum equals $Y$ by simple connectivity. By (5),
$$
       N_p(DY)\le C\big(N_p(\operatorname{div}Y)
                        +N_p(\operatorname{curl}Y)\big).
$$
The next step handles the mean of $Y$ and the nonzero wall data produced by the time expansion.
