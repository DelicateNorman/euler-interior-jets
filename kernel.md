# Looking near the label

Let $K(z)=Jz/(2\pi |z|^2)$ be the plane velocity kernel. In the vessel with **zero inner periods** the kernel has the local form
$$
                  K_\Omega(x,y)=K(x-y)+H(x,y),
$$
where $H$ is jointly real analytic in a neighborhood of $(a,a)$.

Indeed the Dirichlet Green function for $\Delta$ minus $(2\pi)^{-1}\log|x-y|$ is harmonic in each variable across the diagonal (in distributions, by symmetry). It is therefore harmonic in four variables for the sum Laplacian and real analytic there. Take $J\nabla_x$. To correct the periods, let $h_i$ be harmonic with boundary value one on $C_i$ and zero elsewhere. Green's identity for the Dirichlet stream function shows that its velocity period on $C_i$ is $\int h_i f$. Subtract $\sum_i U_i(x)h_i(y)$ from the Dirichlet velocity kernel, where the tangential harmonic fields $U_i$ have period vectors the coordinate basis. They are harmonic in the interior. This proves the assertion without an analytic boundary assumption.

Fix real $f\in C_c^\infty(B_1)$ of integral zero and sup norm at most one; $B_R$ is the ball about zero of radius $R$. Take $g_\lambda(x)=f((x-a)/\lambda)$, zero off its scaled support. For all small nonzero **real** $\lambda$ this is allowed in (1), for both signs. Write the flow as
$$
       X(t,a+\lambda z)=a+\lambda Y(t,z),\quad |z|\le2.
$$
Area contributes $\lambda^2$ and velocity is divided by $\lambda$. Since $\lambda K(\lambda z)=K(z)$, the kernel seen in these variables is
$$
       K_\lambda(z,w)=K(z-w)+\lambda H(a+\lambda z,a+\lambda w).
$$
