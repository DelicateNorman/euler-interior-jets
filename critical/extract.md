# Excluding cancellation

If a vector polynomial of degree at most $n$ is bounded in norm by $M$ on a closed subset of relative length $b>0$ in $[-1,1]$, each coefficient has norm at most $M(2e/b)^n$. Indeed choose $n+1$ ordered quantiles including the two extremes, with successive gaps at least $2b/n$. Lagrange numerators have coefficient sums in absolute value at most $2^n$, denominators at least $(2b/n)^n j!(n-j)!$ in modulus. Sum and use $n!\ge(n/e)^n$.

On a closed subset of relative area $b$ in the square at least a fraction $b/2$ of first coordinates have vertical sections of relative length at least $b/2$. These coordinates form a closed set by reverse Fatou. Apply the estimate first along these sections, then to the resulting coefficient polynomials in the first variable. Each coefficient now costs at most
$$
                          M(16e^2/b^2)^n.
$$

Fix $\ell$. If the limsup in (1) were zero on an event of probability $\eta>0$, for any $\epsilon>0$ some closed event
$$
                 |P_n(g;a_\ell)|\le(\epsilon S_n)^n
                           \quad\text{for all }n\ge N
$$
would have probability at least $\eta/2$. Closedness follows from pp. 4 and 12. At any chosen order for this point above $N$, freeze the other parameters so that this event has section of relative area at least $\eta/4$, by Fubini. By (10) and the preceding two-variable bound,
$$
             c_\ell c_1 S_n\le(256e^2/\eta^2)\epsilon S_n.
$$
Choosing $\epsilon$ sufficiently small is impossible under this inequality. Thus (1) holds almost surely at each fixed point and hence simultaneously by countable intersection. This completes the lower proof.
