# Extrapolation with physical tests

Set $d=e^{-12n}$, $u_j=1+j/n$ for $0\le j\le n$. Let $\lambda_j$ be the Lagrange weights for evaluating at 0 from the nodes $u_j$. They satisfy
$$
 \sum_j|\lambda_j|\le \sum_j\frac{(2n)^n}{j!(n-j)!}
                   \le(4e)^n .
$$
Choose smooth $\psi$ supported in $(1,2)$ with integral one and nonnegative. Use
$$
    I(u)=\int_1^2\psi(s) Z_n(dus)\,ds .
$$
For $1\le u\le2$ we have $dus\le4d<R/16$ at large $n$. Cauchy's inequality on $|r|=R/16$ and p. 8 bound the tail of degree $>n$ in the expansion of $I$ in $u$ by
$$
           2C T^{-n}(64d/R)^{n+1}.
$$
The truncated polynomial extrapolates exactly. Hence
$$
 \left|Z_n(0)-\sum_j\lambda_j I(u_j)\right|
   \le 2C(4e)^n T^{-n}(64d/R)^{n+1}
   \le e^{-6n^2} \tag{8}
$$
for all sufficiently large $n$: the quadratic exponent is $4-11=-7$ before absorbing linear terms.

If $|\beta|\ge1$, (7) and (8) imply some $u=u_j$ gives
$$
              |I(u)|\ge\frac{|\beta|^{n-1}}{4n(4e)^n}.
$$
The test radius is positive, and the whole annulus of relative radii $s\in(1,2)$ was integrated before selecting the node. No use of an infinitesimal point vortex as an admissible initial curl is necessary.
