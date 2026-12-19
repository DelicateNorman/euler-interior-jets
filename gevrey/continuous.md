# Approaching the threshold continuously

Fix a positive $b_n=o(n)$. Choose strictly increasing successful test orders $n_k$ for $K_{k,1},K_{k,2}$ such that
$$
                    2^{-k}\alpha_k n_k/(2b_{n_k})>k .
$$
This uses (7) at arbitrarily large odd orders. For this finite menu replace the two crosses by smooth zero-mean approximants $w_{k,l}$ of sup norm at most one. Take products of two rescaled hyperbolic tangents in the rotated coordinates. The variations converge uniformly in the observer by finite jet convergence and polynomial interpolation. Hence the lower bound holds with $\alpha_k/2$ for these approximants.

Now use independent parameters in the continuous curl
$$
 G=\sum_{k\ge1}\sum_{l=1}^2 2^{-k}
   \left(U_{k,l}w_{k,l}
      +\frac1{n_k+1}\sum_{j=0}^{n_k}V_{k,l,j}h_{k,l,n_k,j}\right).
$$
This series converges uniformly with integral zero. If at a fixed noncentral observer (1) failed with positive probability, some event $|P_n|\le(M b_n)^n$ for all $n$ would have positive probability for a fixed $M$. For all large $k$ a selected mixed coefficient at $n=n_k$ has norm at least
$$
       (2^{-k}\alpha_k n_k/2)^{n_k}/(n_k+1).
$$
Dividing by $b_{n_k}^{n_k}$ and taking roots gives unbounded growth, contradicting extraction.

As before, Fubini yields a continuous realization successful for $\nu$-almost every label. Along any line with this direction failure on positive parameter length at a successful label would give a common exponential bound after dividing the jets by $b_n^n$, hence the same bound on the highest coefficients. This proves the continuous line assertion.
