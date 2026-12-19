# Quantitative lower test

Let $w(x)=\operatorname{sgn}x_1\operatorname{sgn}x_2$. Fix any compact $K$ in the closed disk avoiding both axes. We prove that for some $\alpha_K>0$ and every sufficiently large **odd** $n$ there are at most $n+1$ smooth real zero-integral tests $h_{n,j}$ of sup norm at most one such that
$$
      \inf_{x\in K}\max_j |DP_n(w;x)[h_{n,j}]|
                        \ge (\alpha_K n)^n. \tag{7}
$$
The test index may depend on $x$. Our earlier response proof had arbitrarily large orders but no such quantitative order control.

Take $h$ supported away from the axes and $K$, odd separately in both coordinates. Under initial curl $w+\alpha h$ the axes remain invariant, so the cross is unchanged and the perturbation transported. In the integral for path velocity the perturbation term has prefactor $\alpha$. Take finite time jets, then the term linear in $\alpha$. Only the unperturbed trajectories occur inside that integral. Thus, writing $X$ for the stationary cross flow, $u_*$ for its velocity, and $D_+$ for the first quadrant inside $D$,
$$
 DP_n(w;x)[h]=\int_{D_+}[t^n]B(t,x,y)\,h(y)\,dy,
$$
$$
 B_t=(\nabla u_*)(X(t,x))B+\mathcal L(t,x,y),\qquad B(0)=0.
$$
Here $\mathcal L$ is the velocity at $X(t,x)$ from the four images of $X(t,y)$ under coordinate reflections, with weights the determinants of those reflections. These formulas hold for the support under consideration by separation at time zero and the uniform finite-order bounds. This is an equation for a response germ, not a point-vortex model.
