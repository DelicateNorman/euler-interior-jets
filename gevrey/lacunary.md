# Regular tests on widely spaced orders

Fix $0<a<1$ and one compact observer set $K=K_{k,l}$. In its rotated coordinates replace the cross at order $n$ by an odd smoothing $w_n$ equal to the cross outside strips of width $\eta=e^{-C_K n}$ along the axes. For instance multiply two smooth odd sign cutoffs at this scale. The $L^{16}$ error is $O(\eta^{1/16})$. By taking $C_K$ large in (12) we retain (7) with constant $\alpha_k/2$. Uniformly over node indices,
$$
 \|w_n\|_\infty,\ \|h_{n,j}\|_\infty\le1,\qquad
 \operatorname{Lip}(w_n),\ \operatorname{Lip}(h_{n,j})\le e^{B_K n}
$$
for a fixed $B_K\ge1$, by the radius formula on p. 18. Every test has integral zero.

For an infinite sequence of these odd orders with successive ratios at least two, form
$$
       G_K=\sum_n n^{-a}\left(U_n w_n+
                 \frac1{n+1}\sum_{j=0}^n V_{n,j} h_{n,j}\right).
$$
All parameters vary independently in $[-1,1]$. The series converges uniformly and its $\mathcal X_a$ norm is bounded independently of the parameters. Indeed at distance $r$ put $L=\log(2/r)$. Terms with $n\le L/(2B_K)$ have combined difference at most $C_a r e^{L/2}$ by summability of $n^{-a}$ along the sequence. The rest have difference bounded by $C_{a,K}(1+L)^{-a}$ by geometric decay of the weights. This proves the bound even though convergence in $\mathcal X_a$ norm is not required.

There is no uniformity requirement on $B_K$ as the compact sets approach the center or the axes.
