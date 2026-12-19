# A subexponential price

The proof of (4) now gives
$$
 N'_p(fg)\le C_a
       \left(1+\frac{\delta^{-1/2}}{P(\max(q,r))}\right)
               N'_q(f)N'_r(g).
$$
In fact $P(p)\le\min(P(q),P(r))$, so the extra term with denominator $P(q)P(r)$ and numerator $P(p)$ costs at most $1/P(\max(q,r))$. The same argument applies to the global $L^2$ piece by the eighth moments. Repeat the jet recursion with $p_i=8N/i$ and leaf cost at most
$$
            C_a P(8N)\left(\sqrt\delta\|f\|_2+
                                              \|S'f\|_\infty\right).
$$
At $\delta=1$ this gives (10) at zero: $P(8N)\lesssim_a P(N)$ and the weighted oscillations are bounded by the modulus.

If $a\le1$, fix $\delta$ first. A vertex with smaller child size below $\sqrt N$ pays at most $1+\delta^{-1/2}/P(8\sqrt N)$ besides the constant. The other vertices number at most $\sqrt N\log_2 N$ by the charging argument. Thus the extra factors multiply to $\exp(o(N))$. For little-modulus data the displayed leaf cost divided by $P(8N)$ can now be made arbitrarily small as $\delta\downarrow0$, splitting at a fixed small radius as in (6). All estimates apply directly at finite orders, since the weighted estimates propagate finite norms from the initial curl.

For the restart, the flow and its inverse have uniform Hölder moduli on compact time intervals by the bounded-curl log-Lipschitz estimate. For $r$ small, $W(r)/W(Cr^\theta)$ stays bounded for any fixed $C>0,\theta>0$. Hence the transported curls retain the corresponding modulus, including the uniform little condition. This proves the time-uniform assertion. For $a>1$ Taylor's theorem with remainder gives analyticity.
