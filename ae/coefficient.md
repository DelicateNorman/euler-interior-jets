# Extracting a mixed coefficient

An elementary estimate will keep the constants independent of the block sizes. Suppose a vector polynomial of degree at most $n\ge1$ on $[-1,1]$ has norm bounded by $M^n$ on a closed subset of relative length $\eta>0$. Every monomial coefficient has norm at most
$$
                         (2eM/\eta)^n .
$$
Take $n+1$ ordered quantiles of the set with spacing at least $2\eta/n$. Each Lagrange numerator has coefficient sum in absolute value at most $2^n$, and the absolute denominators are at least $(2\eta/n)^n k!(n-k)!$. Sum and use $n!\ge(n/e)^n$.

For two variables on the product square and a closed good set of probability at least $\eta$, at least a fraction $\eta/2$ of first coordinates have good fibers of relative length at least $\eta/2$. This set of first coordinates is closed by upper semicontinuity of the fiber measure. Apply the previous bound twice. Each coefficient is bounded by
$$
                         (16 e^2 M/\eta^2)^n . \tag{5}
$$
The degree in each variable need only be at most $n$. No other parameters enter (5).

### The event

Fix **any** bounded background $f$, a real $\lambda\ne0$ and a label $x$. If the radius for $f+\lambda G$ there were positive with positive probability, for some integer $M\ge1$ the closed event
$$
            |P_n(f+\lambda G;x)|\le M^n \quad\forall n\ge1
$$
would have probability $\eta>0$. For any chosen pair of coordinates we may fix the others so that the good section has probability at least $\eta/2$, by Fubini. The fixed choices can depend on the pair.
