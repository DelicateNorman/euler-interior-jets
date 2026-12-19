# A large mixed coefficient

Use the successful node of p. 10 and the smooth real test
$$
      h_n(a+r e_\theta)=\frac{\Omega(d)}{n}
           \psi\!\left(\frac r{du}\right)\cos((2n-1)\theta).
$$
By (6), the minus component of $DP_n(F;a)[h_n]$ equals $du\,\Omega(d) I(u)/n$. Since $d/2\le\Omega(d)$, we have
$$
      |DP_n(F;a)[h_n]|\ge
           \frac{e^{-24n}|\beta|^{n-1}}{8n^2(4e)^n}. \tag{9}
$$
The norm equals the modulus of the minus component on real data. The factor from the small area and limited amplitude costs at most an exponential, even with our weakest modulus bound.

Suppose $S_n\to\infty$. Choose $m$ sufficiently large and then $n$ arbitrarily large with
$$
                   S_n\ge 2 S_{m-1}.
$$
Then (4) ensures $|\beta|\ge c_0 S_n\ge1$ after enlarging $n$. From (9) and $S_n\le n+1$, with $c_1>0$ independent of these choices for this $a$,
$$
                    |DP_n(F;a)[h_n]|\ge(c_1 S_n)^n . \tag{10}
$$

Choose the next $m>12n+2$ and repeat. All annuli in the resulting blocks, including the test annuli, are pairwise disjoint: the larger radii for $h_n$ are below $4e^{-12n}$, its inner radius at least $e^{-12n}$. Within the main shells $2/e<1$. This construction permits arbitrarily slow divergence of $S_n$; no fixed ratio between consecutive chosen orders is required.
