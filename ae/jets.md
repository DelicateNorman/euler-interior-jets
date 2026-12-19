# Fixed-order input

Let $J(a,b)=(-b,a)$, $u=J\nabla\psi$, $\Delta\psi=f$ with zero Dirichlet data at the initial time. Set $X(0,x)=x$ and
$$
                 P_n(f;x)=[t^n]X(t,x),\quad n\ge1,
$$
where brackets mean derivatives divided by factorials, not assumed convergent. At each fixed order the following properties extend to the closed disk.

- The jets are continuous in the label. On bounded vorticity sets, convergence in every finite $L^p$ gives uniform convergence of each jet. In fact bounded weak-star convergence suffices.
- On any finite-dimensional data space they are homogeneous polynomials of degree $n$. Write $DP_n(w;x)[h]$ for the coefficient of $\epsilon$ in $P_n(w+\epsilon h;x)$.

For details see [Titov §1](https://github.com/DTitovAI/physics-commons-research/blob/36b44dc6c04b159abbe6dca8cb9a99eb79f6e30c/pc-10035-disk-trajectories/proof.md) and [our reconstruction, pp. 3–5](https://github.com/DelicateNorman/euler-interior-jets/blob/8971e9061112c1be6653cc6ab75b6a564891dbb8/proof.pdf). In brief, for smooth data expand
$$
 \det DX=1,\quad \operatorname{curl}_x((DX)^T X_t)=f,
 \quad |X|^2=1\text{ on the wall}.
$$
At order $n$ these prescribe div, curl (use order $n-1$) and normal trace from earlier products of total order $n$, with initial curl input at $n=1$. Mixed second derivatives cancel. Dirichlet and Neumann inversion, Hölder with doubled exponents and the Sobolev algebra give uniform $W^{1,p}$ bounds at each fixed order for finite $p>2$. No harmonic ambiguity remains on the disk.
