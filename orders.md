# Fixed orders in a vessel

We use the classical smooth two-dimensional Euler theory and bounded-vorticity well-posedness (see Sources). Orient walls by $\tau=J\nu$ with $\nu$ outward. The initial velocity is determined by divergence zero, curl $f$, zero normal component and the prescribed periods.

For smooth data put $X_0(b)=b,\ X_j=P_j$ for $j>0$. In the label variables $\det DX=1$ and
$$
 \operatorname{curl}\big((DX)^T\partial_t X\big)=f.
$$
The latter is curl transport times the determinant. Expanding at time zero gives
$$
\begin{aligned}
 \operatorname{div}X_n
 &=-\sum_{j=1}^{n-1}\det(\partial_1X_j,\partial_2X_{n-j}),\\
 n\operatorname{curl}X_n
 &=\mathbf1_{n=1}f-
 \sum_{j=1}^{n-1}(n-j)\operatorname{curl}\big((DX_j)^TX_{n-j}\big).
\end{aligned} \tag{2}
$$
Mixed second derivatives cancel in the curl. Expanding the signed distance of $X$ to the wall, positive outside, gives $X_n\cdot\nu$ as a sum of products of lower coefficients of total order $n$, with smooth fixed multipliers. Integrating the pulled one-form instead, Kelvin's law on each inner wall $C_i$ gives
$$
 n\int_{C_i}X_n\cdot\tau\,d\ell=\mathbf1_{n=1}\gamma_i
 -\sum_{j=1}^{n-1}(n-j)\int_{C_i} X_{n-j}\cdot\partial_\tau X_j\,d\ell .
$$
An inner wall remains the same oriented curve under the flow. This last row is necessary in a vessel with holes.
