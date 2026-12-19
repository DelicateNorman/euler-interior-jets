# Wall lift and time recursion

For zero normal fields the same divergence and curl control $A_p(Y)$. Indeed
$$
 \int_D Y_i=-\int_D x_i\operatorname{div}Y,\qquad
 S Y\le C\sqrt\delta\|DY\|_4
$$
by integration by parts and the $1/2$-Hölder Morrey estimate. Use Poincaré for the global piece and (2) for the gradient. Thus no further $p$ loss occurs.

Work first with smooth data. Write $Y_n=P_n(f;\cdot)$, $Y_0(x)=x$. Expanding $\det DX=1$, the pullback identity $\operatorname{curl}((DX)^TX_t)=f$ and $|X|^2=1$ on the wall gives, summing over positive $i+j=n$,
$$
\begin{aligned}
 \operatorname{div}Y_n
  &=-\sum\det(\partial_1Y_i,\partial_2Y_j),\\
 \operatorname{curl}Y_n
  &=\mathbf1_{n=1} f-\sum(j/n)
                      \operatorname{curl}((DY_i)^T Y_j),\\
 x\cdot Y_n&=-\tfrac12\sum Y_i\cdot Y_j
                          \quad (|x|=1).
\end{aligned}
$$
Mixed second derivatives cancel. Subtract the field $-x\sum Y_i\cdot Y_j/2$ throughout the disk to get zero normal component. Bound the lift and its div and curl by (4) and the smooth multiplier bound.

Fix $N$, let $p_i=8N/i$, $a_i=A_{p_i}(Y_i)$, $1\le i\le N$. With $E_\delta(f)=\sqrt\delta\|f\|_2+\|Sf\|_\infty$ we have
$$
 a_1\le C N E_\delta(f),\quad
 a_n\le C\sum_{i+j=n}
      (1+B_\delta ij/(Nn)) a_i a_j\quad(n>1).
$$
