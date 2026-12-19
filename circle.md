# A circle separated from the source

On $|z|=2$ the transported integral for small real times gives
$$
 \partial_tY(t,z)=\int_{B_1}
 K_\lambda(Y(t,z),Y(t,w))f(w)\,dw . \tag{3}
$$
Only derivatives at zero are used. In the scaled ball (2) holds for $Y_j=[t^j]Y$ with initial vorticity $f$. We will reconstruct $Y_n$ from (2) and the **normal trace from (3)**, not from a singular integral near a moving diagonal.

Take $b>0$ small enough that the real data above are admissible on $0<|\lambda|\le 2b$. By shrinking $b$, on $|\lambda|\le2b$ in the complex plane and $|z|=2,\ |w|\le1$, the kernel has an expansion
$$
 K_\lambda(z+\xi,w+\zeta)=\sum_{\alpha\in\mathbb N^4}
                c_\alpha(\lambda,z,w)(\xi,\zeta)^\alpha .
$$
Both the coefficients and their tangential $z$ derivatives are holomorphic in $\lambda$ and bounded by $C^{1+|\alpha|}$ independently of $f$. This follows from uniform complex neighborhoods and the Cauchy inequalities. In complex variables the free kernel uses the polynomial $z_1^2+z_2^2$, nonzero near the compact separated real differences. No complex conjugation of the parameter occurs.

At $\lambda=0$ the formulas are precisely those for smooth Euler flow on the plane with velocity $K*f$ initially. In particular there is no rigid drift from the walls.
