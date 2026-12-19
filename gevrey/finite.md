# One-order verifier for the logarithmic question

[Question](endpoint.md) · [Code](submission/finite.py) · [Sample](submission/example.json) · [Controls](submission/controls.py)

From the directory containing this file, using Python 3 and SymPy:

~~~sh
python3 -B submission/finite.py submission/example.json
~~~

Supply a JSON object with exactly three keys:

- **order**: integer $n\ge1$.
- **terms**: nonempty list of integer lists $[i,j,a,b]$ specifying the sum of $a x^i y^j/b$, with nonnegative exponents and $b>0$.
- **ratio**: two positive integers specifying $q$ as numerator divided by denominator.

Exit 0 certifies the norm budget of the question and $|P_n|^2\ge(q L_n)^{2n}$ at the single order specified, with $L_n=1+\lceil\log_2 n\rceil$ and fixed point $(1/2,1/4)$. The vector and squared length are output as exact rationals. The sample passes at $n=6,q=1/10000$. A rejection may mean that the simple sufficient budget failed; the code is not a complete norm test. Large orders or degrees can be expensive. There is no asymptotic acceptance branch.

### The norm test

Let $A$ be the sum of absolute coefficients after collection, and $B$ the same sum weighted by total monomial degree. The sup norm is at most $A$ and the Lipschitz constant is at most $B$. For radius $r\in(0,2]$, the modulus is at most $\min(2A,Br)$. The function $r(1+\log(2/r))$ is increasing. For $B\le A$ it suffices to charge $A+2B$. Otherwise split at $r=2A/B$ and charge $A+2A(1+k)$, with the smallest nonnegative integer $k$ such that $2^k A\ge B$. This is rational and conservative since $\log(B/A)\le k$.

### Exact jet reconstruction

The recursion on p. 10 gives polynomial divergence, curl and normal datum. Solve polynomial Poisson equations by integrating twice in $x$, then correcting the remaining source of lower $y$ degree. Add a gradient and a rotated gradient to get the prescribed divergence and curl. The residual wall datum is reduced modulo $x^2+y^2-1$ to $C(y)+xD(y)$. For degree $k\ge1$ the real and imaginary parts of $(y+i x)^k$ restrict to $T_k(y)$ and $x U_{k-1}(y)$, each with leading factor $2^{k-1}$. Subtract in descending order, dividing by $k$ in the harmonic potential since its normal derivative at radius one is $k$ times its value. Reject a nonzero constant residual. The code checks divergence, curl and trace again after reconstruction. Uniqueness follows from simple connectivity.

A sequence of accepted polynomials at different orders need not correspond to one admissible limiting datum. Even convergence of the polynomials needs an error estimate at the increasing orders. Conversely failure of one test cannot settle the question negatively. The code is a proposed auxiliary tool, not an official checker.
