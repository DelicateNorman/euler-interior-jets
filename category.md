# Reduction by polynomiality

For smooth data the linear reconstruction in the preceding pages proves inductively that each coefficient is a homogeneous polynomial of degree $n$ in vorticity and periods together, on any finite-dimensional data family. Simultaneously approximating finitely many generating data and interpolating at finitely many parameter values gives the same statement for bounded data. In particular the coefficient of $s^n$ in
$$
                    P_n(f+s g,\gamma;a)
$$
is $P_n(g,0;a)$, even with nonzero prescribed circulations.

In either Banach space, or in the closed affine subspace with fixed exterior data and total integral, put
$$
 E_m=\{f: |P_n(f,\gamma;a)|\le m^n\text{ for all }n\ge1\}
 \quad (m=1,2,\ldots).
$$
These sets are closed. Their union is exactly the set of positive Taylor radius by the root formula, absorbing finitely many indices by increasing $m$.

If an $E_m$ contains a relative ball of radius $\epsilon>0$ about $f$, the displayed polynomial is bounded by $m^n$ for $|s|\le\epsilon/2$ for every smooth $g$ allowed in (1). Lagrange interpolation at $n+1$ equally spaced points gives
$$
 |P_n(g,0;a)|\le m^n(n/\epsilon)^n\,2^n/n!
 \le(2em/\epsilon)^n.
$$
Indeed the absolute node denominators are $(\epsilon/n)^n j!(n-j)!$. Thus failure of (1) for every $M$ proves the theorem by Baire. There is no approximation of a jump in essential sup norm in this argument.

What remains is to disprove (1) at **one arbitrary fixed label**, with smooth localized tests.
