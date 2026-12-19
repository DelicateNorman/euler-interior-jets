# The product estimate

For $1/p=1/q+1/r$ with $p\ge8$, put $B_\delta=\delta^{-3/2}$. We have
$$
 N_p(fg)\le C\left(1+B_\delta\frac p{qr}\right)
                         N_q(f) N_r(g). \tag{4}
$$
To prove it, on each ball use the constant $\langle f\rangle_B\langle g\rangle_B$ to bound the oscillation, and split the difference by adding and subtracting $\langle f\rangle_B g$. Then
$$
 S(fg)\le S_4 f\,\{\mathcal M(|g|^4)\}^{1/4}
         +S_4 g\,\{\mathcal M(|f|^4)\}^{1/4}.
$$
Hölder, maximal averages and (2) bound $p\|S(fg)\|_p$ by $C N_q(f) N_r(g)$ times
$$
 \frac p q(1+B_\delta/r)+\frac p r(1+B_\delta/q)
       =1+2 B_\delta p/(qr).
$$
The global piece $p\sqrt\delta\|fg\|_2$ is bounded using the two $L^4$ estimates, costing at most $C\delta^{-1/2}p/(qr)$ times the product.

### Differentiated products

For a field $Y$ let $A_p(Y)=N_p(Y)+N_p(DY)$. The same estimate holds with $A$ in place of $N$ by the first derivative product rule, and the smooth multiplier estimate holds for smooth $b$ by applying it to $b$ and its derivatives. We need only these first-order estimates.

The weight makes the norm of a bounded continuous input divided by $p$ small as $\delta$ decreases. The extra cost in (4) then becomes large. The position of $p/(qr)$ in this formula is what permits the two limits to coexist.
