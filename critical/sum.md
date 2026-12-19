# One curl for infinitely many orders

For a fixed point $a$ and its chosen orders, write $F_n$ for the corresponding background. Form
$$
                 g_a=\sum_n (U_n F_n+V_n h_n)
$$
with independent parameters uniform in $[-1,1]$. Each individual shell, including any test, with basic scale $\rho=e^{-j}$ or $\rho=d$ has
$$
       \|\text{shell}\|_\infty\le C\Omega(\rho),\qquad
       \|\nabla\text{shell}\|_\infty\le C\Omega(\rho)/\rho .
$$
For the test this uses $(2n-1)/n\le2$. At distance $s$ its difference is bounded by $C'\Omega(s)$ by monotonicity of $\Omega$ and of $\Omega(r)/r$ in opposite directions. At a pair of points at most two shells contribute. Thus the norm is uniformly bounded, even across the gaps. The sum converges uniformly in space and parameters since the supports are disjoint and $\Omega(\rho)\to0$. Each shell has zero integral by its angular mode.

For $E=\{a_\ell\}$ finite or countable, use independent copies of the entire construction with center $a_\ell$ and take
$$
                    g=\sum_\ell c_\ell g_{a_\ell}.
$$
Use positive constants with $\sum_\ell c_\ell\sup\|g_{a_\ell}\|_\Omega\le1$, chosen summable as well. The series converges uniformly, continuously from the product cube to the uniform norm, with integral zero. Shell families belonging to different centers need not be disjoint.

For a chosen order at $a_\ell$, freeze all except the two parameters of that block. In $P_n(g;a_\ell)$ the coefficient of $U_n^{n-1}V_n$ is exactly $c_\ell^n DP_n(F_n;a_\ell)[h_n]$ by degree $n$ homogeneity. It is unaffected by the entire frozen background.
