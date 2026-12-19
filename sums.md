# Cauchy sums in time

For $|\zeta|\le1/16$ and real time, Cauchy's formula gives
$$
 (U_1-iU_2)(t,\zeta)
      =\frac1{2\pi i}\oint \frac{V}{Z-\zeta}\,dZ .
$$
Use dyadic left sums $S_k$ with $2^k$ equal $\theta$ intervals, multiplying each left value by the difference of the endpoint $Z$ values. The real error is $O(2^{-k})$: the integrand is uniformly Lipschitz along the parametrization and the length is bounded. At complex times we only know $|S_k|\le C2^k$ and holomorphy in $t,\zeta$.

Set $D_k=S_{k+1}-S_k$. Truncate its time series at degree $k$. On $|t|\le T/16$ the omitted part is bounded by $C2^k16^{-k}$. The polynomial is thus $O(2^{-k})$ on the **real** interval of this radius, uniformly for the allowed complex $\zeta$. Expand it in Chebyshev polynomials after scaling that interval to $[-1,1]$. The coefficients are $O(2^{-k})$. On $|w|\le1/4$ the two numbers $w\pm\sqrt{w^2-1}$ have moduli below $3/2$, so $|T_j(w)|\le(3/2)^j$ by the two-root formula. On $|t|\le T/64$ the resulting bound
$$
               |D_k|\le C(k+1)(3/4)^k+C(1/8)^k
$$
is summable. Thus the Cauchy sums give a jointly holomorphic extension there in the interior.

For real variables the reflected conjugate series supplies $U_1+iU_2$ as a function of $x-iy$. Together these give analytic components in $t,x,y$. Integrate $-JU$ along radii to obtain a jointly analytic harmonic stream correction $h$, normalized by $h(t,0)=0$.
