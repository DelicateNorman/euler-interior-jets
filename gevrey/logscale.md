# A scale of logarithmic moduli

We give a more precise version for data with a prescribed modulus. For $a>0$, let $\mathcal X_a$ denote the continuous functions on the closed disk with finite norm
$$
 \|f\|_\infty+\sup_{x\ne y} W(|x-y|)|f(x)-f(y)|,\qquad
 W(r)=(1+\log(2/r))^a .
$$
Write $\mathcal X_a^0$ for the closed subspace where the weighted differences vanish uniformly at small distances. Define
$$
 P(p)=1+\sum_{j=1}^{\lceil p\rceil}(1+j)^{-a}.
$$
This is comparable, with constants depending on $a$, to $p^{1-a}$ for $0<a<1$, to $1+\log p$ for $a=1$, and to one for $a>1$. We distinguish the scalar $P(p)$ from the jet $P_n$.

**Theorem.** On compact real time intervals, uniformly in the label, data in $\mathcal X_a$ give
$$
                 |\partial_t^n X|\le C^n n! P(n)^n . \tag{10}
$$
For $a\le1$ the $n$-th root after division by $n! P(n)^n$ tends to zero on $\mathcal X_a^0$. For $a>1$ the paths are time analytic.

For $0<a<1$ the scale in (10) is attained: given any $\nu$ as on p. 2, there exists a zero-integral $g\in\mathcal X_a$ with
$$
        \limsup_n |P_n(g;x)|^{1/n}/n^{1-a}>0
                      \quad\text{for }\nu\text{-a.e. }x . \tag{11}
$$
The lower construction does not assert (11) with denominator $\log(n+1)$ at $a=1$.
