# The factorial-square threshold for Euler particles

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)\
Equal contributions / 19 December 2026 / PC-10035 / Further results for review

Consider unforced incompressible Euler in the unit disk $D$, with impermeable boundary and initial scalar curl $f$. Write $X(t,x)$ for the trajectory from $x\in\bar D$. Define
$$
 P_n(f;x)=\partial_t^n X(0,x)/n!,\qquad
 T(f;x)=\limsup_{n\to\infty}\frac{|P_n(f;x)|^{1/n}}{n}.
$$
The usual order-two type using $(n!)^2$ instead of $n!n^n$ is $eT$. We use $\sup_x$ **before** the root limit for the uniform type $T_*(f)$.

**Upper bound and vanishing type.** For all bounded curls,
$$
 \sup_{t\in\mathbb R,\,x\in\bar D}|\partial_t^n X(t,x)|
             \le C^n(n!)^2\|f\|_\infty^n .
$$
More precisely $T_*(f)$ is controlled by the small-scale quadratic mean oscillation of $f$. For every continuous $f$ the type vanishes uniformly in the label, also uniformly over compact real time intervals.

**Sharpness.** Bounded curls can have positive type at almost every label. Continuous curls cannot, yet no prescribed faster decay holds for all of them. See p. 2 for quantifiers. Pages 23–28 prove sharp exponents for logarithmic moduli below a critical threshold and give an upper estimate at the threshold.

# Simultaneous conclusions

Fix any Borel probability $\nu$ on $\bar D$ with $\nu(\{0\})=0$, for instance area or wall arclength, both normalized. We allow atoms away from the center.

**Bounded curls.** There exists a bounded real zero-integral $g$ such that for every $f\in L^\infty$ and Lebesgue-almost every real $t$,
$$
                    T(f+t g;x)>0\quad\text{for }\nu\text{-a.e. }x .
$$
In particular the conclusion holds on a dense set of bounded data, also with total vorticity prescribed. The exceptional parameters may depend on $f$.

**Continuous curls.** Fix *any* positive sequence $b_n=o(n)$. There is a continuous real zero-integral direction with the same line conclusion, now for the property
$$
              \limsup_n |P_n(f;x)|^{1/n}/b_n=\infty
                    \quad\text{for }\nu\text{-a.e. }x . \tag{1}
$$
Here (1) is applied to the perturbed datum. This property is dense $G_\delta$ in either norm, also with total vorticity prescribed. The direction can depend on $b$ and $\nu$. Neither a positive-type conclusion for continuous data nor a single continuous witness for all possible $b$ is intended.

Taking $b_n=n/\log(n+1)$ excludes every Gevrey index below two. For a residual set in $C(\bar D)$, area-almost every trajectory fails every such lower jet bound at **all rational times**, hence on every open time interval. The center exclusion concerns our lower tests only. The upper estimates include it.

# Prior work and route

**Prior-art note for PC-10035.** The [DataCite abstract for Zixuan He](https://api.datacite.org/dois/10.5281/zenodo.24871483), registered 5 December 2026, reports *Sharp time Gevrey order two for planar Yudovich trajectories*. It states an order-two upper bound on analytic-wall vessels, sharpness on a residual set of data-label pairs inside them and further results including gauges. This would already answer the universal analyticity question negatively. The [version page](https://zenodo.org/records/24871484) was a removal notice (HTTP 410) when checked on 19 December. We could read the metadata and abstract, not verify that proof. We make no priority claim for the order or the negative answer.

[Sueur, Theorem 1](https://arxiv.org/abs/1004.1718v1) gives order three on analytic vessels. [Latocca–Zodji v1, Remark 1.5](https://arxiv.org/abs/2612.23978v1) announces a Gevrey estimate without proof there; at uniform near-one Hölder–Zygmund bounds it points to order two. Their Theorem 1.12 and §7 prove generic non-analyticity on the torus.

We give a disk proof distinguishing **positive from vanishing type** and upgrading fixed-label or product-category quantifiers to full measure for any prescribed noncentral law. Our upper argument uses weighted local oscillations, not differentiation of the time-dependent singular kernel. The lower argument uses the passive variation in [our earlier disk supplement](https://github.com/OpenRSI-Foundation/physics-commons/issues/3384#issuecomment-7860622736). There, small complex singularity time alone gave no control on the orders at which the coefficients become large. Here a second parameter and a tangent-series calculation recover coefficients at each sufficiently large odd order, using a finite menu of tests.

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

# Proof of the local estimates

Use the bi-Lipschitz map from $[-1,1]^2$ onto the closed disk given by $u\mapsto u\|u\|_\infty/|u|$ and zero at zero. It and its inverse have bounded Lipschitz angular factors in polar coordinates. On the square use the pulled area measure, comparable to Lebesgue measure.

Inside any square $Q$ subdivide dyadically and put $F^\#=\sup_{R\ni x}o_1(F;R)$ for the corresponding local averages. Then for $a\ge2$,
$$
               m_a(F-\langle F\rangle_Q;Q)
                  \le Ca\,m_a(F^\#;Q). \tag{3}
$$
Here $F$ is the pulled scalar. Starting at $Q$, in each selected $R$ take the maximal dyadic descendants where the average of $|F-\langle F\rangle_R|$ exceeds twice its mean on $R$. They cover at most half the measure. Their mean jumps from $R$ are at most $C o_1(F;R)$ by the parent test and bounded parent-to-child ratio. Telescoping and differentiation bound the absolute difference pointwise almost everywhere by $C\sum_R o_1(F;R)\mathbf1_R$ over the selected squares.

Pair with $|g|$. Replace each integral of $|g|$ on $R$ by at most twice the integral of its dyadic maximal function on the portion left over. Those portions are disjoint, and $F^\#\ge o_1(F;R)$ there. Hölder and the dyadic maximal bound at $a'=a/(a-1)$ give (3): the latter norm is at most $a$, by integrating the maximal-cube inequality
$$
      t\,|\{M_d g>t\}|\le\int_{\{M_d g>t\}} |g|.
$$
All averages here use the same pulled measure.

# Returning to the disk

For each disk ball of radius $r$ its preimage fits in a square inside the original square of side comparable to $r$ (enlarge the side by a fixed factor, capped at two). Its image lies in a concentric enlarged ball. A dyadic descendant of side $h$ fits after mapping inside a ball centered at any of its image points of radius at most $Ch$ and comparable area. Comparison with the ball mean therefore bounds $F^\#$ on the initial square by $C Sf/w(r)$, in corresponding coordinates.

Apply (3) with $a=4$ and compare means with bounded area ratios. This gives
$$
              S_4 f\le C\{\mathcal M[(Sf)^4]\}^{1/4}.
$$
The first line of (2) follows. For the second use the whole square in (3) at $a=4$; all weights are at least $\sqrt{\delta/2}$. For the third, partition into squares of side comparable to $\delta$. On each, the sharp function is bounded by $CSf$ and the mean by $C\delta^{-1}\|f\|_2$. Apply (3) with $a=p$ and sum in $L^p$, giving exactly the stated cost.

### A smooth multiplier

For any fixed Lipschitz multiplier $b$,
$$
                N_p(b f)\le C_b N_p(f).
$$
Indeed compare with $b(x)\langle f\rangle_B$. Besides the term controlled by $S f$ there is a contribution bounded by
$$
 C_b w(r) r\,m_2(f;B)\le C_b w(r)\sqrt r\,\|f\|_4
             \le C_b\sqrt\delta\|f\|_4 .
$$
Use (2). In particular multiplying by a coordinate does not cost an extra factor of the large exponent.

# The product estimate

For $1/p=1/q+1/r$ with $p\ge8$, put $B_\delta=\delta^{-3/2}$. We have
$$
 N_p(fg)\le C\left(1+B_\delta\frac p{qr}\right)
                         N_q(f) N_r(g). \tag{4}
$$
To prove it, on each ball use the constant $\langle f\rangle_B\langle g\rangle_B$ to bound the oscillation, and split the difference by adding and subtracting $\langle f\rangle_B g$. Then
$$
 S(fg)\le S_4 f\,\{\mathcal M(|g|^4)\}^{1/4}
         +S_4 g\,\{\mathcal M(|f|^4)\}^{1/4}.
$$
Hölder, maximal averages and (2) bound $p\|S(fg)\|_p$ by $C N_q(f) N_r(g)$ times
$$
 \frac p q(1+B_\delta/r)+\frac p r(1+B_\delta/q)
       =1+2 B_\delta p/(qr).
$$
The global piece $p\sqrt\delta\|fg\|_2$ is bounded using the two $L^4$ estimates, costing at most $C\delta^{-1/2}p/(qr)$ times the product.

### Differentiated products

For a field $Y$ let $A_p(Y)=N_p(Y)+N_p(DY)$. The same estimate holds with $A$ in place of $N$ by the first derivative product rule, and the smooth multiplier estimate holds for smooth $b$ by applying it to $b$ and its derivatives. We need only these first-order estimates.

The weight makes the norm of a bounded continuous input divided by $p$ small as $\delta$ decreases. The extra cost in (4) then becomes large. The position of $p/(qr)$ in this formula is what permits the two limits to coexist.

# Inverting on the disk

Let $T$ be any Cartesian second derivative of the inverse Laplacian with zero Dirichlet data, or with zero Neumann data after deleting the input mean. In either case
$$
                     N_p(Tf)\le C N_p(f). \tag{5}
$$
First $T$ is bounded on $L^2$ by the standard Poisson estimate. For instance integrating the divergence of $(\Delta u)\nabla u-D^2u\,\nabla u$ on the unit disk gives
$$
       \int_D\big((\Delta u)^2-|D^2u|^2\big)\,dx
                         =\int_{\partial D}|\nabla u|^2\,d\ell
$$
for either homogeneous condition, by differentiating it tangentially and using curvature one. Also $T1$ is constant: for Dirichlet use $(|x|^2-1)/4$, for Neumann use zero.

Off the diagonal the derivative in $x$ of the kernel of $T$ is bounded by $C|x-y|^{-3}$. Indeed with complex coordinates the two scalar Green functions, up to terms independent of $x$, are
$$
 \frac{\log|x-y|-\log|1-x\bar y|}{2\pi},
 \quad
 \frac{\log|x-y|+\log|1-x\bar y|-|x|^2/2}{2\pi}.
$$
Here the kernels integrate against ordinary area. The first vanishes on the wall. For the second the radial derivatives of the logs sum to one there and the quadratic term subtracts the constant source $1/\pi$. The estimate follows since
$$
 |1-x\bar y|^2=|x-y|^2+(1-|x|^2)(1-|y|^2).
$$
We use the pointwise formula only off the support, so no local distributional term in the Hessian is omitted.

# Constant subtraction

We give the details for (5) to keep its exponent dependence explicit. At $x\in\bar D$ take a ball $B$ of radius $h$ as above, and $B_j$ the concentric clipped balls of radii $\min(2,2^j h)$. Subtract $\langle f\rangle_{B_1}$ before applying $T$, harmless for the oscillation because $T1$ is constant. The part on $B_1$ contributes at most $C o_2(f;B_1)$ by the $L^2$ bound.

On the remaining annuli compare $T$ at each point of $B$ with its value at $x$. The off-support derivative estimate bounds the oscillation from $B_{j+1}\setminus B_j$, $j\ge1$, by
$$
 C 2^{-j}\big\langle |f-\langle f\rangle_{B_1}|\big\rangle_{B_{j+1}}
      \le C2^{-j}\sum_{i=1}^{j+1}o_2(f;B_i).
$$
For the second inequality telescope the means using the bounded area ratios. Since $w(h)/w(\min(2,2^i h))\le 2^{i/2}$, the weighted sum is bounded by $C Sf(x)$, a convergent geometric estimate independent of $\delta$. This proves (5).

### Zero normal fields

Let $Y\cdot\nu=0$ on the circle. Solve for a gradient with divergence $\operatorname{div}Y$ by Neumann inversion, then a rotated gradient with curl $\operatorname{curl}Y$ by Dirichlet inversion. Their sum equals $Y$ by simple connectivity. By (5),
$$
       N_p(DY)\le C\big(N_p(\operatorname{div}Y)
                        +N_p(\operatorname{curl}Y)\big).
$$
The next step handles the mean of $Y$ and the nonzero wall data produced by the time expansion.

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

# Counting the losses

Each ordered full binary tree on $N$ leaves has $N-1$ internal vertices. There are at most $4^N$ shapes, for instance by the preorder word of leaves and internal nodes. At a vertex with child sizes $i,j$, bound $ij/(i+j)$ by $\min(i,j)$ and charge one unit to each leaf of a smaller child. Each charged leaf at least doubles its containing size at that step, so the sum of charges is at most $N\log_2 N$. Hence
$$
          a_N\le (C N E_\delta(f))^N
                           \exp(B_\delta\log_2 N).
$$
By Morrey embedding and (2), $\|Y_N\|_\infty\le C\delta^{-1/2}a_N$. Fixing $\delta=1$ gives the factorial-square estimate via $N^N\le e^N N!$. At fixed $\delta$ take the $N$-th root first. Letting $\delta$ decrease only afterwards gives
$$
 T_*(f)\le C\lim_{r\downarrow0}\sup_{x,\ h\le r}
                     o_2(f; B_h(x)\cap D). \tag{6}
$$
Indeed the contribution from $h>r$ to $Sf$ is bounded by $2\sqrt{\delta/r}\|f\|_\infty$. The order of limits avoids any need for a rate of continuity.

For bounded data the finite-order jets pass to the limit under bounded smooth approximation in finite $L^p$. To retain the oscillation bound without an approximation issue, use the same div-curl recursion directly at each order: the jets belong to all finite $W^{1,p}$, and (2)–(5) hold for the required functions by the same integral estimates. The fixed-order justification is recalled next.

# Actual derivatives, including at the wall

For completeness, at each fixed order standard div-curl reconstruction and Hölder products at doubled exponents give $W^{1,p}$ bounds for every finite $p>2$ by induction. Use the same wall lift. With uniformly bounded smooth initial curls converging in all finite $L^p$, this induction gives convergence of the initial coefficients in these spaces. The estimates just proved are for these coefficients.

To identify them, restart each smooth flow at every real time. The curl sup bound is preserved. Velocities are bounded in spatial $W^{1,p}$, with $L^2$ time derivative bound by Leray projection of convection. Compact embedding into $C^0$ and the time estimate give uniform compactness on compact time intervals. Bounded-curl uniqueness identifies the limit. ODE uniqueness and equicontinuity identify the paths, also for converging labels on the closed disk. Uniform bounds through the next time order give convergence in $C^n$ in time at every fixed $n$. This proves the assertions on jets and justifies passing the uniform factorial-square bound to the limit.

For continuous curls, the transported curls on compact time intervals are uniformly equicontinuous by continuity of the inverse flow. Thus (6), with the supremum over the interval inside the limit, gives vanishing type. The restart is always at the **current position** of the particle.

### Polynomiality

The recursion also gives homogeneity and polynomial dependence of $P_n$ on finite-dimensional data spaces, of degree $n$. This passes from smooth to bounded by simultaneous approximation of the generators and finite interpolation. In particular $DP_n(w;x)[h]$ denotes the linear coefficient in $P_n(w+\alpha h;x)$ without assuming any norm differentiability of the solution map. These fixed-order facts are also in [Titov §1](https://github.com/OpenRSI-Foundation/physics-commons/issues/3364) and [our first paper](https://github.com/OpenRSI-Foundation/physics-commons/issues/3384).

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

# Two independent parameters

Use a near-diagonal source with initial coordinates $y=s\xi$, near $\xi=(1,1)$. Put
$$
 L=\log(1/s),\quad \epsilon=1/L,\quad t=i\epsilon v,
 \quad X(t,y)=s(aq+bp,bq+ap),
$$
where $a=(1+i)/2,\ b=(1-i)/2$. Initially $q=p=1$ for the diagonal. The determinant of the unscaled linear map is $i$. For the Dirichlet cross stream $\psi$ the transformed stream in unscaled variables $Q=sq,P=sp$ has mixed derivative $1/2$ from $\Delta\psi=1$ in this quadrant. After subtracting $QP/2$ the separated derivatives on the diagonal both equal
$$
 F(z)=\psi_1(z,z)-z/2=c z\log z+z H(z),
                        \qquad c=2/\pi ,
$$
with $H$ analytic at zero. Indeed $\Delta\psi_{12}=4\delta_0$ near zero, so $\psi_{12}-\pi^{-1}\log|x|^2$ is harmonic. On the positive diagonal $\psi_{11}=1/2$. Integrate $F'$ using the vanishing gradient at zero. These germ identities hold for nearby initial points as well.

The scaled ODE, with prime in $v$, is
$$
\begin{aligned}
 q'&=c p-\epsilon(c p\log p+p H(sp)+q/2),\\
 p'&=-c q+\epsilon(c q\log q+q H(sq)+p/2).
\end{aligned} \tag{8}
$$
Its right side now extends with $\epsilon,s$ **independent** near $(0,0)$. There is no $\log s$ left. Use the logarithms near one. A fixed small complex $v$ disk gives bounded, jointly holomorphic solutions for both parameters and for $\xi$ near $(1,1)$ by Picard iteration on a fixed smaller neighborhood.

# Normalization of the response

Denote the complex observer coordinate by $z=X_1(t,x)+iX_2(t,x)$, its initial value by $z_0$. The observer path and its matrix in the response equation extend to a common small complex time disk uniformly on $K$. Near a circular wall arc subtract a radial particular solution of the local Poisson equation with zero boundary value, and reflect the harmonic remainder by inversion.

Put $Z=(1+i)s q,\ W=(1-i)s p$. These are the two source coordinates $X_1\pm iX_2$, continued separately. For the minus component $u_1-i u_2$ the disk kernel is $-i/(2\pi)$ times
$$
                    (z-Z)^{-1}+W/(1-zW)
$$
by the Dirichlet Green formula. Under the four reflections the arguments are $(Z,W),(-Z,-W)$ with plus signs, $(W,Z),(-W,-Z)$ with minus signs. Consequently
$$
 \mathcal L_-=\frac{-i}{2\pi}
 \left[\frac{2z}{z^2-Z^2}-\frac{2z}{z^2-W^2}
       +\frac{2zW^2}{1-z^2W^2}-\frac{2zZ^2}{1-z^2Z^2}\right].
$$
The quotient by $s^2$ is holomorphic, with value at $s=0$
$$
          c(z^{-3}-z)(q^2+p^2).
$$
The plus component behaves analogously by continuation from real coordinates. The coefficient $z_0^{-3}-z_0$ is separated from zero on $K$, including on the allowed wall arcs.

Define $Y=B(i\epsilon v,x,s\xi)/(\epsilon s^2)$ on the physical curve. The normalized equation
$$
           Y'=i\epsilon (\nabla u_*)(X(i\epsilon v,x))Y
                              +i\mathcal L/s^2,\qquad Y(0)=0
$$
gives a bounded holomorphic extension with independent parameters on a fixed small polydisk.

# A coefficient that cannot cancel

Set $\xi=(1,1)$, $s=0$. At $\epsilon=0$, $q_0=\cos(cv)+\sin(cv)$ and $p_0=\cos(cv)-\sin(cv)$. Write $R=q^2+p^2$ and $R_1=\partial_\epsilon R|_0$. Then $R_0=2$, and (8) gives, with $u=2cv$,
$$
 R_1'=2c\cos u\,\operatorname{atanh}(\sin u)-2\sin u . \tag{9}
$$
The two $H(0)$ terms cancel and $\log(q_0/p_0)=\operatorname{atanh}(\sin u)$.

Put $A(u)=\cos u\,\operatorname{atanh}(\sin u)$. Differentiation gives $A''+A=-\tan u$. For $a_0=\pi/2$ the function $A$ is continuous on the closed disk of radius $a_0$: its only singular candidates there are $\pm a_0$ and the zero of the cosine multiplies a logarithm. Hence $[u^k]A=o(a_0^{-k})$ by Fourier coefficient decay. Subtracting the two nearest simple poles of the tangent gives, for odd $k$,
$$
 [u^k]\tan u=2a_0^{-k-1}+O(\pi^{-k}).
$$
It follows that $[u^{k+2}]A\sim-2a_0^{-k-1}/((k+1)(k+2))$ along odd $k$.

For $a_n(\epsilon,s;x)=[v^n]Y_-$, $n>2$, we have
$$
 \partial_\epsilon a_n(0,0;x)=
 ic(z_0^{-3}-z_0)\frac{[v^{n-2}]R_1'}{n(n-1)} .
$$
Indeed the unperturbed $Y$ is linear in $v$ and differentiating the observer coordinate supplies only a linear term in $Y'$. Thus for all sufficiently large odd $n$, uniformly on $K$, the absolute derivative is at least $d^n$ for some $d>0$.

# Returning to physical scales

Holomorphy gives $|a_n|\le M^n$ on smaller fixed parameter disks, also for first $s$ and $\xi$ derivatives (for the latter allow variable $\xi$).

In fact $a_n(\epsilon,0;x)$ is a polynomial of degree at most $n$. The right side of (8) is affine in $\epsilon$ when $q,p$ are held fixed, so each coefficient of order $k$ in $v$ of the solution has degree at most $k$, by induction and finite composition. The observer path and matrix use $\epsilon v$. Thus the kernel quotient at $s=0$ has the same degree property. Induct in the linear equation for $Y$: the extra factor $\epsilon$ in its matrix term is paid for by integration in $v$.

Fix $A_0$ large. Use
$$
 \epsilon_j=\frac{1+j/n}{2 A_0 n},\qquad
 s_j=\exp(-1/\epsilon_j),\quad 0\le j\le n .
$$
At these nodes replacing $s_j$ by zero costs at most $M^n e^{-A_0 n}$ for large $n$.

On scaling the nodes to $1+j/n$ the sum of absolute Lagrange weights for the derivative at zero is at most
$$
     n2^{n-1}\sum_{j=0}^n n^n/(j!(n-j)!)\le n(4e)^n .
$$
The original derivative costs an additional factor $2A_0 n$. Therefore for every sufficiently large odd $n$,
$$
       \max_j |a_n(\epsilon_j,s_j;x)|\ge d_1^n
                   \quad(x\in K)
$$
for some $d_1>0$. First choose $A_0$ so $4eM e^{-A_0}<d/4$, then $4e d_1<d/4$. The replacement error and putative smaller samples together would give less than $d^n$ after interpolation.

On the physical curve this coefficient equals
$$
              i^n\epsilon_j^{n-1} s_j^{-2}
                      [t^n]B_-(t,x,s_j(1,1)).
$$
In particular it is a coefficient of the actual response, not just of the limiting system.

# The area factor

For node $j$, use a nonnegative smooth bump of unit height supported on a ball about $s_j(1,1)$ of radius $s_j D_0^{-n}$, extended oddly across both axes. The rescaled shape is fixed with positive mass $m$. For large $n$ its four supports are disjoint, away from the axes and away from $K$.

Choose $D_0$ large enough that averaging the normalized coefficient over the bump changes it by at most $d_1^n/2$. Indeed the source-coordinate derivative in $\xi$ is bounded by $M^n$ and the displacement in those coordinates is at most $D_0^{-n}$. For the successful index at a given $x$, the variation formula now gives
$$
 |DP_n(w;x)[h_{n,j}]|
 \ge \tfrac m2\,s_j^4 D_0^{-2n}\epsilon_j^{1-n}d_1^n.
$$
The minus component has the Euclidean norm for real time coefficients. Two powers of $s_j$ come from the reflected kernel and **two more** from the area. Since $s_j\ge e^{-2A_0 n}$ and $\epsilon_j\le 1/(A_0 n)$, this proves (7) with a possibly small positive $\alpha_K$.

### Two orientations

For each $k\ge1$ cover $\{x\in\bar D:|x|\ge1/k\}$ by two compact sets. Use the original axes and those rotated by $\pi/4$, requiring distance at least $1/(4k)$ from both lines of the chosen pair. This covers since $\sin(\pi/8)>1/4$. Use rotational covariance on the second set. Denote the sets by $K_{k,l}$ and their crosses by $w_l$, $l=1,2$. For each $k$ use a common lower constant $\alpha_k>0$ and sufficiently large odd orders for the two sets.

# A polynomial test for small jets

Here is the extraction principle used in both lower conclusions. Suppose a vector polynomial of degree at most $n$ is bounded by $M$ on a compact set of relative length $\eta>0$ in $[-1,1]$. Interpolating at $n+1$ ordered quantiles, spaced by at least $2\eta/n$, bounds each coefficient by $M(2e/\eta)^n$. Indeed the numerator coefficient sums are at most $2^n$ and node denominators at least $(2\eta/n)^n j!(n-j)!$ in absolute value.

If the bound holds on a closed set of relative area $\eta$ in the square, a fraction at least $\eta/2$ of first coordinates have good fibers of relative length at least $\eta/2$, a closed condition by reverse Fatou. Apply the result twice. Each coefficient costs at most $M(16e^2/\eta^2)^n$.

Consider a uniformly convergent series of bounded curls with scalar parameters in a countable product of copies of $[-1,1]$, continuous from the cube to the curl norm. Equip it with independent uniform coordinates. If an event imposing closed jet bounds has probability $\eta>0$, for each specified pair of coordinates we can freeze all others so its section has probability at least $\eta/2$. Each coefficient of the order $n$ jet on that plane then costs at most the imposed order $n$ bound times $(64 e^2/\eta^2)^n$.

In particular if the two directions are $aU w$ and $dV h$, the coefficient of $U^{n-1}V$ is exactly
$$
                   a^{n-1}d\, DP_n(w;x)[h].
$$
It is unaffected by any frozen background by homogeneity. Different tests may use different frozen sections, with the same probability bound.

# Positive type from bounded data

Choose disjoint infinite sets $I_k$ of odd orders, all large enough for their respective tests. This is possible by assigning the odd orders in an infinite schedule visiting every $k$ infinitely often, discarding finite prefixes per set. Write $h_{k,l,n,j}$ for the node tests. With all indicated coordinates independent, set
$$
 G=\sum_{l=1}^2 U_l w_l+
 \sum_{k,l}\sum_{n\in I_k}\sum_{j=0}^n 2^{-n} V_{k,l,n,j}h_{k,l,n,j}.
$$
The sum converges uniformly since $\sum_n (n+1)2^{-n}<\infty$. Its integral is zero.

Fix $x\ne0$, and a set $K_{k,l}$ containing it. Suppose $T(G;x)=0$ with probability $\eta>0$. For every $\delta_0>0$ some closed event
$$
              |P_n(G;x)|\le(\delta_0 n)^n
                              \quad\text{for all } n\ge n_0
$$
has probability at least $\eta/2$. At each sufficiently large $n\in I_k$ choose a successful node. The corresponding mixed coefficient has norm at least $(\alpha_k n/2)^n$. The extraction bound gives at most $(256e^2\delta_0 n/\eta^2)^n$, impossible for $\delta_0$ small enough. Thus positive type holds almost surely at each fixed noncentral observer.

The event is Borel jointly in cube and label by finite-order continuity. Fubini gives one realization $g$ with positive type for $\nu$-almost all labels. For any bounded $f$, at each such label the polynomial $P_n(f+t g;x)$ has highest coefficient $P_n(g;x)$. The same argument in one variable precludes zero type on any set of positive parameter length, first restricting to a bounded interval and rescaling. Fubini gives the claimed line assertion.

# Approaching the threshold continuously

Fix a positive $b_n=o(n)$. Choose strictly increasing successful test orders $n_k$ for $K_{k,1},K_{k,2}$ such that
$$
                    2^{-k}\alpha_k n_k/(2b_{n_k})>k .
$$
This uses (7) at arbitrarily large odd orders. For this finite menu replace the two crosses by smooth zero-mean approximants $w_{k,l}$ of sup norm at most one. Take products of two rescaled hyperbolic tangents in the rotated coordinates. The variations converge uniformly in the observer by finite jet convergence and polynomial interpolation. Hence the lower bound holds with $\alpha_k/2$ for these approximants.

Now use independent parameters in the continuous curl
$$
 G=\sum_{k\ge1}\sum_{l=1}^2 2^{-k}
   \left(U_{k,l}w_{k,l}
      +\frac1{n_k+1}\sum_{j=0}^{n_k}V_{k,l,j}h_{k,l,n_k,j}\right).
$$
This series converges uniformly with integral zero. If at a fixed noncentral observer (1) failed with positive probability, some event $|P_n|\le(M b_n)^n$ for all $n$ would have positive probability for a fixed $M$. For all large $k$ a selected mixed coefficient at $n=n_k$ has norm at least
$$
       (2^{-k}\alpha_k n_k/2)^{n_k}/(n_k+1).
$$
Dividing by $b_{n_k}^{n_k}$ and taking roots gives unbounded growth, contradicting extraction.

As before, Fubini yields a continuous realization successful for $\nu$-almost every label. Along any line with this direction failure on positive parameter length at a successful label would give a common exponential bound after dividing the jets by $b_n^n$, hence the same bound on the highest coefficients. This proves the continuous line assertion.

# Category and time shifts

For each integer $M\ge1$, the $\nu$-measure of labels satisfying $|P_n(f;x)|\le(M b_n)^n$ for every $n$ is upper semicontinuous in either curl norm. Indeed the conditions are closed jointly in data and label, so apply reverse Fatou. Requiring each such measure to be less than $1/j$ for every positive integer $j$ gives exactly the $G_\delta$ in (1). Density follows from arbitrarily small line parameters. The zero integral of the perturbation preserves the prescribed total vorticity. We do not need or claim the same category conclusion for positive type on $L^\infty$.

Take normalized area and $b_n=n/\log(n+1)$. A bound
$$
                   |\partial_t^n X(0,x)|\le A B^n(n!)^\sigma
$$
with $1\le\sigma<2$ would give $|P_n|^{1/n}\le C n^{\sigma-1}=o(b_n)$, contrary to (1). This single sequence suffices for all smaller exponents.

For continuous curls the time-$r$ evolution is a homeomorphism in the uniform topology. Indeed convergence of initial data gives uniform convergence of the flows on compact times by the compactness argument above. Their inverses converge uniformly by compactness and invertibility of the limiting homeomorphism. Use transport, uniform continuity of the limiting initial curl and the inverse evolution at $-r$.

Take the countable intersection of the inverse images of the residual set under all rational time maps. Each of the resulting data has full-area success at each of those times. Pulling the label sets back by the area-preserving flow and intersecting them gives the same full-area set of initial labels for the countably many tests. No open time interval on such a path admits a Gevrey bound of smaller order. This does not assert pointwise lower growth at every irrational time.

# A scale of logarithmic moduli

We give a more precise version for data with a prescribed modulus. For $a>0$, let $\mathcal X_a$ denote the continuous functions on the closed disk with finite norm
$$
 \|f\|_\infty+\sup_{x\ne y} W(|x-y|)|f(x)-f(y)|,\qquad
 W(r)=(1+\log(2/r))^a .
$$
Write $\mathcal X_a^0$ for the closed subspace where the weighted differences vanish uniformly at small distances. Define
$$
 P(p)=1+\sum_{j=1}^{\lceil p\rceil}(1+j)^{-a}.
$$
This is comparable, with constants depending on $a$, to $p^{1-a}$ for $0<a<1$, to $1+\log p$ for $a=1$, and to one for $a>1$. We distinguish the scalar $P(p)$ from the jet $P_n$.

**Theorem.** On compact real time intervals, uniformly in the label, data in $\mathcal X_a$ give
$$
                 |\partial_t^n X|\le C^n n! P(n)^n . \tag{10}
$$
For $a\le1$ the $n$-th root after division by $n! P(n)^n$ tends to zero on $\mathcal X_a^0$. For $a>1$ the paths are time analytic.

For $0<a<1$ the scale in (10) is attained: given any $\nu$ as on p. 2, there exists a zero-integral $g\in\mathcal X_a$ with
$$
        \limsup_n |P_n(g;x)|^{1/n}/n^{1-a}>0
                      \quad\text{for }\nu\text{-a.e. }x . \tag{11}
$$
The lower construction does not assert (11) with denominator $\log(n+1)$ at $a=1$.

# The upper bound with a modulus

Repeat the disk estimates with $w$ replaced by $wW$ and the prefactor $p$ in $N_p$ replaced by $P(p)$. Denote this norm by $N'_p$ and the resulting sharp operator by $S'$. All constants below may depend on $a$, not on $\delta$. We give the changes to avoid relying on continuity of estimates in the weight.

- The local fourth oscillation upgrade is identical: on radii up to $Cr$ the new decreasing weight is bounded below by a fixed multiple of its value at $r$. With the whole square and (3) at exponent eight,
$$
 \sqrt\delta\|f\|_8\le C_a N'_p(f)/P(p).
$$
- In the multiplier and zero-normal estimates use this last inequality, and Morrey exponent $3/4$ for $W^{1,8}$. Indeed $w(r)W(r)r^{3/4}\le C_a\sqrt\delta$. In the kernel estimate the ratio for radii $h,2^i h$ is at most $2^{i/2}(1+i)^a$ up to a fixed constant. The resulting sum still converges.
- For the high moment, decompose the square dyadically down to generation $m=\lceil p\rceil$. At a point of a descendant, the jump between means at generations $j,j+1$ is bounded by
$$
       C_a(1+j)^{-a}(1+\delta^{-1/2}2^{-j/2})\, S'f
$$
by the area ratios and comparison with a ball of radius comparable to $2^{-j}$ about that point. Within the final cells (3) bounds the remaining $L^p$ error by $p$ times the same cost at $j=m$, in norm. Summing, including the initial mean, gives
$$
       \|f\|_p\le C_a(1+\delta^{-1/2}/P(p))N'_p(f).
$$
Here $p(1+m)^{-a}\le C_a P(p)$ and $p2^{-m/2}$ is bounded.

# A subexponential price

The proof of (4) now gives
$$
 N'_p(fg)\le C_a
       \left(1+\frac{\delta^{-1/2}}{P(\max(q,r))}\right)
               N'_q(f)N'_r(g).
$$
In fact $P(p)\le\min(P(q),P(r))$, so the extra term with denominator $P(q)P(r)$ and numerator $P(p)$ costs at most $1/P(\max(q,r))$. The same argument applies to the global $L^2$ piece by the eighth moments. Repeat the jet recursion with $p_i=8N/i$ and leaf cost at most
$$
            C_a P(8N)\left(\sqrt\delta\|f\|_2+
                                              \|S'f\|_\infty\right).
$$
At $\delta=1$ this gives (10) at zero: $P(8N)\lesssim_a P(N)$ and the weighted oscillations are bounded by the modulus.

If $a\le1$, fix $\delta$ first. A vertex with smaller child size below $\sqrt N$ pays at most $1+\delta^{-1/2}/P(8\sqrt N)$ besides the constant. The other vertices number at most $\sqrt N\log_2 N$ by the charging argument. Thus the extra factors multiply to $\exp(o(N))$. For little-modulus data the displayed leaf cost divided by $P(8N)$ can now be made arbitrarily small as $\delta\downarrow0$, splitting at a fixed small radius as in (6). All estimates apply directly at finite orders, since the weighted estimates propagate finite norms from the initial curl.

For the restart, the flow and its inverse have uniform Hölder moduli on compact time intervals by the bounded-curl log-Lipschitz estimate. For $r$ small, $W(r)/W(Cr^\theta)$ stays bounded for any fixed $C>0,\theta>0$. Hence the transported curls retain the corresponding modulus, including the uniform little condition. This proves the time-uniform assertion. For $a>1$ Taylor's theorem with remainder gives analyticity.

# How much smoothing is allowed?

For $f,g,h$ of sup norm at most one we claim the stability estimate
$$
 \sup_x |DP_n(f;x)[h]-DP_n(g;x)[h]|
                 \le (Cn)^n\|f-g\|_{16}. \tag{12}
$$
To prove it, go back to the unweighted construction, $\delta=1$. The recursion with the wall lift writes each jet as a sum of ordered binary tree evaluations with linear leaves and bilinear internal maps. If a divergence is not compatible with zero normal data in an individual term, project it off its mean in the Neumann solve; this is a bounded linear extension and does not change the sum. The node estimates are unchanged: the solution is a sum of a lift and two potential fields. For the zero-normal part its divergence is the projected input, with mean subtraction bounded in $N_p$. No individual tree is required to solve Euler.

Differentiate by marking one leaf with $h$. Telescope the change of the other leaves from $g$ to $f$, marking a single difference leaf. At most $n(n-1)$ choices per shape occur. A subtree of size $j$ uses exponent $p$ with
$$
       1/p=j/(16n)+\mathbf1_{\text{contains difference}}/16 .
$$
Thus $p\ge8$, the reciprocals add, and every internal cost is bounded by an absolute constant by (4). Ordinary leaves cost at most $Cn$. The difference leaf costs $C\|f-g\|_{16}$ since its exponent lies in $[8,16]$ and its unweighted sharp function is controlled by the quadratic maximal average. Morrey at the root and the exponential count prove (12). For $n=1$ the difference is zero.

This argument uses only one reserved exponent per telescoping term, irrespective of tree depth.

# Regular tests on widely spaced orders

Fix $0<a<1$ and one compact observer set $K=K_{k,l}$. In its rotated coordinates replace the cross at order $n$ by an odd smoothing $w_n$ equal to the cross outside strips of width $\eta=e^{-C_K n}$ along the axes. For instance multiply two smooth odd sign cutoffs at this scale. The $L^{16}$ error is $O(\eta^{1/16})$. By taking $C_K$ large in (12) we retain (7) with constant $\alpha_k/2$. Uniformly over node indices,
$$
 \|w_n\|_\infty,\ \|h_{n,j}\|_\infty\le1,\qquad
 \operatorname{Lip}(w_n),\ \operatorname{Lip}(h_{n,j})\le e^{B_K n}
$$
for a fixed $B_K\ge1$, by the radius formula on p. 18. Every test has integral zero.

For an infinite sequence of these odd orders with successive ratios at least two, form
$$
       G_K=\sum_n n^{-a}\left(U_n w_n+
                 \frac1{n+1}\sum_{j=0}^n V_{n,j} h_{n,j}\right).
$$
All parameters vary independently in $[-1,1]$. The series converges uniformly and its $\mathcal X_a$ norm is bounded independently of the parameters. Indeed at distance $r$ put $L=\log(2/r)$. Terms with $n\le L/(2B_K)$ have combined difference at most $C_a r e^{L/2}$ by summability of $n^{-a}$ along the sequence. The rest have difference bounded by $C_{a,K}(1+L)^{-a}$ by geometric decay of the weights. This proves the bound even though convergence in $\mathcal X_a$ norm is not required.

There is no uniformity requirement on $B_K$ as the compact sets approach the center or the axes.

# Attainment on a full-measure set

Enumerate the compact sets of the two orientations as $K_i$. Choose constants $d_i>0$ so small that $\sum_i d_i\sup\|G_{K_i}\|_{\mathcal X_a}<\infty$, and take all parameter families independent. Then
$$
                       g=\sum_i d_i G_{K_i}
$$
is a continuous function of the product cube **into the uniform norm**, has zero integral and belongs to $\mathcal X_a$ for every realization.

At $x\ne0$ use just one $K_i$ containing it. For each order in its sequence a successful node supplies a coefficient of $U_n^{n-1}V_{n,j}$ of norm at least
$$
             (d_i\alpha_k n^{1-a}/2)^n/(n+1).
$$
If the limsup in (11) were zero with probability $\eta>0$, enforce the closed bounds $(\delta_0 n^{1-a})^n$ for all sufficiently large orders on an event of probability at least $\eta/2$. As on p. 20, extraction contradicts this for small $\delta_0$, since $(n+1)^{1/n}\to1$. Fubini gives (11), and the same one-variable argument gives it along almost every scalar translate in that chosen direction from each fixed background in $\mathcal X_a$.

### What is left at the endpoint?

At $a=1$ we get $C^n n! (1+\log n)^n$. The smoothing construction would pay $n^{-1}$ per input, leaving no growing factor beyond $n!$. It therefore gives no obstruction to analytic trajectories at this modulus.

All lower results here are existential. In particular the power-law match for $0<a<1$ does not identify a threshold constant or an explicit maximizing curl. The observer sets need not exclude wall labels, but they do omit the center.

# Context and inputs

- [Khesin, Misiołek and Shnirelman](https://arxiv.org/abs/2205.01143v2), Remark 6.2: the bounded-curl analyticity and sharpness questions. [Drivas and Elgindi](https://arxiv.org/abs/2203.17221v2), Remark 2.7 and Theorem 2.12: question, well-posedness and transport. We use classical smooth Euler theory and uniqueness in the bounded-curl class.
- [Sueur](https://arxiv.org/abs/1004.1718v1), Theorem 1 and Lemma 7: trajectory smoothness and div-curl estimates. Our estimate replaces the high-exponent cost with a weighted oscillation argument on the disk.
- [Latocca and Zodji](https://arxiv.org/abs/2612.23978v1), Remark 1.5, Theorem 1.12 and §7: announced Gevrey estimate, torus non-analyticity, stationary cross, imaginary-time transformation and polynomial category strategy.
- [Zixuan He, DataCite abstract](https://api.datacite.org/dois/10.5281/zenodo.24871483), *Sharp time Gevrey order two for planar Yudovich trajectories*. See the prior-art note on p. 3. We did not obtain the removed text and do not use its estimates as lemmas.
- [Denis Titov #3364](https://github.com/OpenRSI-Foundation/physics-commons/issues/3364) for the disk, and [our review #3380](https://github.com/OpenRSI-Foundation/physics-commons/issues/3380) for the explicit static formula used in the numerical checks. [Our #3384](https://github.com/OpenRSI-Foundation/physics-commons/issues/3384) covers single labels in smooth vessels. The [earlier disk supplement](https://github.com/DelicateNorman/euler-interior-jets/blob/4f6aaa0e3d6817cb774410e9a897ac5965debb04/ae/proof.pdf), pp. 4–14, supplies the passive test, localization and simultaneous-probe strategy for unquantified divergence.

The quantitative growth and type arguments here are self-contained modulo the stated standard facts. We do not deduce the sharpness of any larger gauge, arbitrary-domain simultaneous conclusion or a new verdict on another author's proof.
