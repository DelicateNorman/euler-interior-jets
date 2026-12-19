# Returning to physical scales

Holomorphy gives $|a_n|\le M^n$ on smaller fixed parameter disks, also for first $s$ and $\xi$ derivatives (for the latter allow variable $\xi$).

In fact $a_n(\epsilon,0;x)$ is a polynomial of degree at most $n$. The right side of (8) is affine in $\epsilon$ when $q,p$ are held fixed, so each coefficient of order $k$ in $v$ of the solution has degree at most $k$, by induction and finite composition. The observer path and matrix use $\epsilon v$. Thus the kernel quotient at $s=0$ has the same degree property. Induct in the linear equation for $Y$: the extra factor $\epsilon$ in its matrix term is paid for by integration in $v$.

Fix $A_0$ large. Use
$$
 \epsilon_j=\frac{1+j/n}{2 A_0 n},\qquad
 s_j=\exp(-1/\epsilon_j),\quad 0\le j\le n .
$$
At these nodes replacing $s_j$ by zero costs at most $M^n e^{-A_0 n}$ for large $n$.

On scaling the nodes to $1+j/n$ the sum of absolute Lagrange weights for the derivative at zero is at most
$$
     n2^{n-1}\sum_{j=0}^n n^n/(j!(n-j)!)\le n(4e)^n .
$$
The original derivative costs an additional factor $2A_0 n$. Therefore for every sufficiently large odd $n$,
$$
       \max_j |a_n(\epsilon_j,s_j;x)|\ge d_1^n
                   \quad(x\in K)
$$
for some $d_1>0$. First choose $A_0$ so $4eM e^{-A_0}<d/4$, then $4e d_1<d/4$. The replacement error and putative smaller samples together would give less than $d^n$ after interpolation.

On the physical curve this coefficient equals
$$
              i^n\epsilon_j^{n-1} s_j^{-2}
                      [t^n]B_-(t,x,s_j(1,1)).
$$
In particular it is a coefficient of the actual response, not just of the limiting system.
