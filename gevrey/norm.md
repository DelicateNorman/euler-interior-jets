# A weighted oscillation norm

Use normalized area in $D$, $0<\delta\le1$, and balls $B=B_r(x)\cap D$ with $x\in\bar D$, $0<r\le2$. Write $\langle f\rangle_B$ for averages, $m_q(f;B)$ for the $q$-mean of $|f|$, and $o_q(f;B)=m_q(f-\langle f\rangle_B;B)$. Put
$$
 w(r)=\min(1,\sqrt{\delta/r}),\quad
 S_q f(x)=\sup_r w(r)o_q(f;B),\quad S=S_2.
$$
For $p\ge8$ use the norm
$$
             N_p(f)=p\big(\sqrt\delta\|f\|_2+\|Sf\|_p\big).
$$
The suppressed parameter is always the same throughout a recursion. Use sums of component norms for arrays. Constants denoted by $C$ are independent of exponents and $\delta$ unless specified.

We will need
$$
\begin{aligned}
 \|S_4 f\|_p&\le C\|Sf\|_p,\\
 \|f\|_4&\le C\delta^{-1/2} N_p(f)/p,\\
 \|f\|_p&\le C(1+\delta^{-3/2}/p) N_p(f).
\end{aligned} \tag{2}
$$
We prove these estimates directly for the integrable inputs with finite right sides used below. The power of $\delta$ in the last estimate is deliberately coarse. The essential feature is the division by $p$ in the extra cost.

### Maximal averages

The centered maximal average $\mathcal M$ on these balls is bounded on $L^a$ uniformly for $a\ge2$. Indeed the ball areas are comparable to $r^2$ so one may extend by zero and use the ordinary maximal theorem and interpolation with $L^\infty$.
