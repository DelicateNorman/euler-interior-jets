# The Dini threshold for Euler particles

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)\
Equal contributions / 19 December 2026 / Proposed proof for review

Let $D$ be the unit disk. We use the unforced planar Euler flow $X$ from the initial scalar curl $f$, with velocity $J\nabla\Delta_D^{-1}\omega$ for the Dirichlet inverse and $J(x,y)=(-y,x)$. Set
$$
      P_n(f;a)=\partial_t^n X(0,a)/n! .
$$
Let $\Omega$ be continuous nondecreasing on $[0,2]$ with $\Omega(0)=0$, $\Omega(2)=1$ and $\Omega(r)/r$ nonincreasing for $r>0$. Define
$$
 \|f\|_\Omega=\|f\|_\infty+
    \sup_{x\ne y\in\bar D}\frac{|f(x)-f(y)|}{\Omega(|x-y|)},\qquad
 S_n=1+\sum_{j=1}^n\Omega(e^{-j}).
$$

**Theorem.** On each compact real time interval, for each real $f$ of finite norm, uniformly in $a\in\bar D$,
$$
                    |\partial_t^n X(t,a)|\le n!\,(C S_n)^n.
$$
If $S_n\to\infty$, given any nonempty countable or finite set $E\subset D$, there is a **single** real continuous $g$ with zero integral and $\|g\|_\Omega\le1$ such that
$$
               \limsup_{n\to\infty}
               |P_n(g;a)|^{1/n}/S_n>0
                 \quad\text{for every }a\in E. \tag{1}
$$
The positive lower value can depend on $a$. For a single point the data can be supported in any prescribed neighborhood inside the disk.
