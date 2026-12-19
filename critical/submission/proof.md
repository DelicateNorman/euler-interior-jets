# The Dini threshold for Euler particles

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)\
Equal contributions / 19 December 2026 / Proposed proof for review

Let $D$ be the unit disk. We use the unforced planar Euler flow $X$ from the initial scalar curl $f$, with velocity $J\nabla\Delta_D^{-1}\omega$ for the Dirichlet inverse and $J(x,y)=(-y,x)$. Set
$$
      P_n(f;a)=\partial_t^n X(0,a)/n! .
$$
Let $\Omega$ be continuous nondecreasing on $[0,2]$ with $\Omega(0)=0$, $\Omega(2)=1$ and $\Omega(r)/r$ nonincreasing for $r>0$. Define
$$
 \|f\|_\Omega=\|f\|_\infty+
    \sup_{x\ne y\in\bar D}\frac{|f(x)-f(y)|}{\Omega(|x-y|)},\qquad
 S_n=1+\sum_{j=1}^n\Omega(e^{-j}).
$$

**Theorem.** On each compact real time interval, for each real $f$ of finite norm, uniformly in $a\in\bar D$,
$$
                    |\partial_t^n X(t,a)|\le n!\,(C S_n)^n.
$$
If $S_n\to\infty$, given any nonempty countable or finite set $E\subset D$, there is a **single** real continuous $g$ with zero integral and $\|g\|_\Omega\le1$ such that
$$
               \limsup_{n\to\infty}
               |P_n(g;a)|^{1/n}/S_n>0
                 \quad\text{for every }a\in E. \tag{1}
$$
The positive lower value can depend on $a$. For a single point the data can be supported in any prescribed neighborhood inside the disk.

# Consequences and scope

**Answer to [#3390](https://github.com/OpenRSI-Foundation/physics-commons/issues/3390): yes.** Take
$$
 \Omega(r)=1/(1+\log(2/r)),\qquad E=\{(1/2,1/4)\}.
$$
The function $r(1+\log(2/r))$ is nondecreasing up to 2. The norm in the question is exactly ours, and
$$
 S_n=1+\sum_{j=1}^n(1+\log 2+j)^{-1}
           \asymp 1+\lceil\log_2 n\rceil .
$$
Thus (1) gives the required existence. The lower argument does not need our earlier upper estimate. The proof does not identify numerical Fourier coefficients of an individual successful datum.

More generally, $S_n$ stays bounded precisely when $\int_0^1\Omega(r)\,dr/r<\infty$, by comparison on consecutive logarithmic intervals. In this case the upper estimate and Taylor's theorem give analytic paths in real time. In the divergent case (1) gives zero Taylor radius at the specified labels. This distinguishes **classes** of data; a non-Dini modulus does not force divergence for each member. For example, a continuous radial curl gives uniform rotation on each circle.

The lower argument uses a moving background, finite-radius smooth tests and a single infinite superposition. It includes the center of the disk. It makes no simultaneous assertion on uncountable sets or at the wall. The last part provides a general upper estimate by adapting the oscillation method of our [earlier supplement](https://github.com/DelicateNorman/euler-interior-jets/blob/a856c23f32942b7f548445071feebd7b12be947a/gevrey/proof.pdf).

# Finite jets and their two bounds

Write $Y_n=P_n(f;\cdot)$ and $Y_0(x)=x$. For smooth data use $\det DX=1$, $\operatorname{curl}((DX)^TX_t)=f$ and $|X|^2=1$ on the circle. The middle identity follows by differentiating in time: the derivative of the one-form is exact by Euler's equation. Equating coefficients, with all sums over positive $i+j=n$, gives
$$
\begin{aligned}
 \operatorname{div}Y_n&=-\sum\det(\partial_1Y_i,\partial_2Y_j),\\
 \operatorname{curl}Y_n&=\mathbf1_{n=1} f-
        \sum (j/n)\operatorname{curl}((DY_i)^TY_j),\\
 x\cdot Y_n&=-\tfrac12\sum Y_i\cdot Y_j\qquad (|x|=1).
\end{aligned} \tag{2}
$$
Mixed second derivatives cancel. Subtract $-x\sum Y_i\cdot Y_j/2$ as a lift. The rest is the gradient of a Neumann potential for its divergence plus a rotated gradient of a Dirichlet potential for its curl, uniquely by simple connectivity. This gives homogeneous degree $n$ polynomial dependence on any finite-dimensional span of smooth data.

At fixed order, $W^{2,p}$ Poisson estimates and products at doubled exponents give $W^{1,p}$ bounds on $Y_n$ for every finite $p>2$ from a sup bound on $f$. This induction also gives convergence in each such space for uniformly bounded approximations converging in every finite $L^p$. For the smooth backgrounds below, Schauder estimates instead give, with $b_n=\|Y_n\|_{C^{1,1/2}}$,
$$
 b_1\le C\|f\|_{C^{0,1/2}},\quad b_n\le C\sum b_i b_j
       \quad(n>1).
$$
Hence $b_n\le(C'\|f\|_{C^{0,1/2}})^n$ by the Catalan bound.

# Passing to continuous data

We record why the finite coefficients agree with actual derivatives. Approximate continuous curls uniformly by smooth ones. On each compact time interval the smooth velocities are uniformly bounded in spatial $W^{1,p}$ for every finite $p>2$ by conservation of the curl sup norm. The time derivative is bounded in $L^2$ by orthogonal projection of the convection term. Compact embedding and the time estimate give compactness in space-time $C^0$ (the spatial velocity profiles lie in a common compact subset of $C^0$, on which the $L^2$ and uniform topologies coincide). The weak equation passes to the limit with bounded curl. Bounded-vorticity uniqueness identifies the velocity. The usual log-Lipschitz estimate gives uniqueness of the limiting ODE, also on the wall. Compactness of the paths identifies their limits even for converging labels.

Restart (2) at any real time with the current smooth curl and current position. The finite-order bounds through order $n+1$ give convergence in $C^n$ in time at each fixed $n$ by compactness. Thus $P_n$ is indeed the limit given by (2), is continuous in the uniform norm and label, and has degree $n$ homogeneity and polynomiality as above by approximation of finitely many generators and interpolation. Restart at transported continuous curls is valid by uniqueness.

### Use of complex time

For a smooth background the Schauder estimate on p. 3 supplies a converging series in complex time. We only need a function representing its jets. In the formulas below all identities with the physical evolution can be read at the level of finite Taylor coefficients at zero. No smooth Eulerian field is assumed analytic in space on its support, nor is convergence in a complex parameter describing the initial data needed.

# Input annuli and strain

Fix $a\in D$. Use ordinary area for integrals with the disk kernel $K$. For vectors $v$ write $v^\pm=v_1\pm i v_2$. With $z=x^+$ and $Z=y^+$ the stream Green function is $(\log|z-Z|-\log|1-z y^-|)/(2\pi)$, so
$$
 K^-(x,y)=\frac{-i}{2\pi}
        \left(\frac1{z-Z}+\frac{y^-}{1-z y^-}\right). \tag{3}
$$
Conjugate for $K^+$ on real points, then continue the two components rationally, treating plus and minus separately.

Choose $0\le\phi\le1$ smooth with compact support in $(1,2)$ and positive integral. In polar coordinates $(r,\theta)$ about $a$, set
$$
 F=\sum_{j=m}^n\Omega(e^{-j})\phi(e^jr)\cos(2\theta),
 \qquad R=e^{-n}.
$$
Take $m$ large enough for all supports to lie in a fixed compact subdisk about $a$. The shells are disjoint, at distance at least $R$ from $a$. Thus $\|F\|_\infty\le1$ and $\|F\|_{C^1}\le C/R$. Let
$$
 \beta=\partial_{\bar z} u^+(0,a),\qquad
       \partial_{\bar z}=(\partial_1+i\partial_2)/2 .
$$
Differentiating the conjugate of (3) gives
$$
 \beta=-\frac i2\left(\int_1^2\phi(s)\frac{ds}s\right)
                 \sum_{j=m}^n\Omega(e^{-j})+O_a(1). \tag{4}
$$
Indeed the direct derivative uses $-r^{-2} e^{2i\theta}$, with angular integral $-\pi$ after removing $r^{-2}$. The wall part has bounded derivative on this compact set. Constants below may depend on $a,\phi$, not on $m,n$.

# Analytic motion inside the hole

Put $A=\operatorname{supp} F$ and $X(t,b)=b+\sum_{k\ge1}t^k Y_k(b)$ for this background. By p. 3 we can work on
$$
 |t|\le T=cR^4
$$
with $c>0$ sufficiently small, throughout on a slightly larger open disk if needed. The $C^1$ displacement is at most $C|t|/R$. In particular, $|X^\pm(t,b)-X^\pm(t,b')|\ge |b-b'|/2$ for real labels, and image denominators stay separated from zero on our compact subdisk. Here and below complex vector norms are ordinary Euclidean norms of complex entries.

For $q$ complex with $|q-a|<R/4$, the function
$$
              U(t,q)=\int_A K(q,X(t,b)) F(b)\,db
$$
is holomorphic, $|U|\le C/R$, $|D_qU|\le C/R^2$ by the gap and (3). The real equation for trajectories in the hole uses exactly this velocity, by area preservation and transport, in the sense of jets. Solve
$$
       Q_t=U(t,Q),\qquad Q(0,x)=x,\quad |x-a|<R/8.
$$
Picard iteration works on $|t|\le T$ since $CT/R<R/8$ and $CT/R^2$ can be made small. It gives joint holomorphy and $\|D_xQ-I\|\le C T/R^2$. For real labels here $Q$ has the background jets, hence equals the convergent $X$ series. In particular $M(t)=D_xQ(t,a)$ equals $D X(t,a)$. For a real unit vector $e_\theta=(\cos\theta,\sin\theta)$ put
$$
       Q_0=Q(t,a),\qquad Q_r=Q(t,a+r e_\theta).
$$
Uniformly for complex $|r|<R/8$, $(Q_r^\pm-Q_0^\pm)/r$ is holomorphic and within $1/2$ of $e^{\pm i\theta}$.

# The active variation

Let $h$ be smooth supported in $0<|y-a|<R/8$. Write $DP_n(F;a)[h]$ for the coefficient of $\lambda$ at data $F+\lambda h$. We use the linearized vorticity $\eta$ and velocity $v=K\eta$:
$$
 (\partial_t+u\cdot\nabla)\eta=-v\cdot\nabla\omega,\quad
 \eta(0)=h .
$$
These identities require only finite jets: recursively differentiate the smooth vorticity equation in time at zero and take the coefficient of $\lambda$. Composition with background paths then gives
$$
 \eta(t,X(t,b))=h(b)+G(t,b),\quad
 G_t(t,b)=-v(t,X(t,b))\cdot L(t,b),
$$
where $L=(DX)^{-T}\nabla F$ and $G(0,b)=0$. Thus $G$ is supported in $A$ in label space. The variation $B$ of the trajectory from $a$ solves
$$
            B_t=D_qU(t,Q_0)B+v(t,Q_0),\qquad B(0)=0.
$$
The coefficient at order $n$ of $B$ is the desired variation.

The velocity at each evaluation point is an integral in background labels with density $h+G$. This change of variables for the linearized velocity uses the background flow, not the perturbed flow. For finite jets, differentiating the kernel on two moving labels inside $A$ is legitimate: every differentiated direct denominator has a difference of smooth path derivatives in its numerator, $O(|b-b'|)$ per extra reciprocal factor, uniformly on a small real time interval at fixed order. The bound $C_k/|b-b'|$ is integrable. Equivalently the convergent background series gives the same integrable bound on a complex time disk by p. 6. Evaluation points in the hole and on $A$ are separated from the support of $h$ when the former point is $Q_0$.

# A regularized response kernel

For each $r,\theta$ solve first for a scalar $H$ on $A$, then for a vector $W$:
$$
\begin{aligned}
 H_t(b)=-L(t,b)\cdot\bigg(&rK(X(t,b),Q_r)\\
 &+\int_A K(X(t,b),X(t,b'))H(b')\,db'\bigg),\\
 W_t={}&D_qU(t,Q_0) W+rK(Q_0,Q_r)\\
 &+\int_A K(Q_0,X(t,b')) H(b')\,db' .
\end{aligned} \tag{5}
$$
Both initial values are zero; dot products are bilinear. Here $H,W$ are responses **multiplied by $r$**. By superposition in the equations of p. 7, for real tests
$$
 DP_n(F;a)[h]=\int_0^{R/8}\int_0^{2\pi}
       [t^n]W(t,r,\theta)\ h(a+r e_\theta)\,d\theta\,dr . \tag{6}
$$
Indeed $r$ absorbs the polar Jacobian. Integrating (5) with this weight $h\,d\theta\,dr$ gives the equations for $G,B$, whose Taylor coefficients are unique by recursion.

On $|r|<R/8$, $|t|\le T$, the direct forcing of the $H$ equation is bounded by $C/R$ including $L$. Its integral operator on bounded functions has norm $\le C/R$, since $|L|\le C/R$ and the kernel is dominated by $C/|b-b'|$. The direct term $rK(Q_0,Q_r)$ extends holomorphically across zero, uniformly bounded by p. 6; the last operator in (5) costs at most $C/R$. Picard iteration thus gives holomorphic responses with $|H|+|W|\le C$ uniformly. Indeed $T/R^2$ is small; dominated integration or uniform convergence of iterations justifies parameter holomorphy. Consequently $[t^n]W$ is bounded by $C T^{-n}$ throughout this radius disk.

# The highest angular frequency

At $r=0$ the exterior forcing vanishes, so $H=0$. Also the wall term in $rK(Q_0,Q_r)$ disappears. The remaining minus component is
$$
   \frac{i}{2\pi}\frac{1}{(M(t)e_\theta)^+}
   =\frac{i}{2\pi}\frac{1}{A_0(t)e^{i\theta}+B_0(t)e^{-i\theta}}.
$$
Here $A_0(0)=1$, $B_0(0)=0$, and $B_0'(0)=\beta$ by $M'(0)=Du(0,a)$. The plus component is conjugate for real time coefficients.

Expand the reciprocal as
$$
 \sum_{k\ge0}(-B_0)^k A_0^{-k-1}e^{-i(2k+1)\theta}.
$$
At time order $j$ the absolute frequencies are at most $2j+1$. At frequency $-(2j+1)$ the reciprocal has exactly $(-\beta)^j$ there, while the opposite extreme is absent. In (5) the matrix multiplying $W$ is independent of $\theta$. Induction from $W(0)=0$ therefore bounds the frequencies of $[t^j]W(t,0,\theta)$ by $2j-1$ for $j\ge1$. At order $n-1$ of the right side this matrix term cannot contribute either extreme $2n-1$ in absolute value.

Define the scalar, holomorphic in radius,
$$
 Z_n(r)=\int_0^{2\pi}[t^n]W^-(t,r,\theta)
                         \cos((2n-1)\theta)\,d\theta .
$$
Integrating the time equation and using the angular factor $\pi$ gives
$$
                 Z_n(0)=\frac{i}{2n}(-\beta)^{n-1}. \tag{7}
$$
Only the instantaneous strain enters this coefficient. Neither the motion of the observation point nor later variations of the strain are assumed small relative to it.

# Extrapolation with physical tests

Set $d=e^{-12n}$, $u_j=1+j/n$ for $0\le j\le n$. Let $\lambda_j$ be the Lagrange weights for evaluating at 0 from the nodes $u_j$. They satisfy
$$
 \sum_j|\lambda_j|\le \sum_j\frac{(2n)^n}{j!(n-j)!}
                   \le(4e)^n .
$$
Choose smooth $\psi$ supported in $(1,2)$ with integral one and nonnegative. Use
$$
    I(u)=\int_1^2\psi(s) Z_n(dus)\,ds .
$$
For $1\le u\le2$ we have $dus\le4d<R/16$ at large $n$. Cauchy's inequality on $|r|=R/16$ and p. 8 bound the tail of degree $>n$ in the expansion of $I$ in $u$ by
$$
           2C T^{-n}(64d/R)^{n+1}.
$$
The truncated polynomial extrapolates exactly. Hence
$$
 \left|Z_n(0)-\sum_j\lambda_j I(u_j)\right|
   \le 2C(4e)^n T^{-n}(64d/R)^{n+1}
   \le e^{-6n^2} \tag{8}
$$
for all sufficiently large $n$: the quadratic exponent is $4-11=-7$ before absorbing linear terms.

If $|\beta|\ge1$, (7) and (8) imply some $u=u_j$ gives
$$
              |I(u)|\ge\frac{|\beta|^{n-1}}{4n(4e)^n}.
$$
The test radius is positive, and the whole annulus of relative radii $s\in(1,2)$ was integrated before selecting the node. No use of an infinitesimal point vortex as an admissible initial curl is necessary.

# A large mixed coefficient

Use the successful node of p. 10 and the smooth real test
$$
      h_n(a+r e_\theta)=\frac{\Omega(d)}{n}
           \psi\!\left(\frac r{du}\right)\cos((2n-1)\theta).
$$
By (6), the minus component of $DP_n(F;a)[h_n]$ equals $du\,\Omega(d) I(u)/n$. Since $d/2\le\Omega(d)$, we have
$$
      |DP_n(F;a)[h_n]|\ge
           \frac{e^{-24n}|\beta|^{n-1}}{8n^2(4e)^n}. \tag{9}
$$
The norm equals the modulus of the minus component on real data. The factor from the small area and limited amplitude costs at most an exponential, even with our weakest modulus bound.

Suppose $S_n\to\infty$. Choose $m$ sufficiently large and then $n$ arbitrarily large with
$$
                   S_n\ge 2 S_{m-1}.
$$
Then (4) ensures $|\beta|\ge c_0 S_n\ge1$ after enlarging $n$. From (9) and $S_n\le n+1$, with $c_1>0$ independent of these choices for this $a$,
$$
                    |DP_n(F;a)[h_n]|\ge(c_1 S_n)^n . \tag{10}
$$

Choose the next $m>12n+2$ and repeat. All annuli in the resulting blocks, including the test annuli, are pairwise disjoint: the larger radii for $h_n$ are below $4e^{-12n}$, its inner radius at least $e^{-12n}$. Within the main shells $2/e<1$. This construction permits arbitrarily slow divergence of $S_n$; no fixed ratio between consecutive chosen orders is required.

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

# Excluding cancellation

If a vector polynomial of degree at most $n$ is bounded in norm by $M$ on a closed subset of relative length $b>0$ in $[-1,1]$, each coefficient has norm at most $M(2e/b)^n$. Indeed choose $n+1$ ordered quantiles including the two extremes, with successive gaps at least $2b/n$. Lagrange numerators have coefficient sums in absolute value at most $2^n$, denominators at least $(2b/n)^n j!(n-j)!$ in modulus. Sum and use $n!\ge(n/e)^n$.

On a closed subset of relative area $b$ in the square at least a fraction $b/2$ of first coordinates have vertical sections of relative length at least $b/2$. These coordinates form a closed set by reverse Fatou. Apply the estimate first along these sections, then to the resulting coefficient polynomials in the first variable. Each coefficient now costs at most
$$
                          M(16e^2/b^2)^n.
$$

Fix $\ell$. If the limsup in (1) were zero on an event of probability $\eta>0$, for any $\epsilon>0$ some closed event
$$
                 |P_n(g;a_\ell)|\le(\epsilon S_n)^n
                           \quad\text{for all }n\ge N
$$
would have probability at least $\eta/2$. Closedness follows from pp. 4 and 12. At any chosen order for this point above $N$, freeze the other parameters so that this event has section of relative area at least $\eta/4$, by Fubini. By (10) and the preceding two-variable bound,
$$
             c_\ell c_1 S_n\le(256e^2/\eta^2)\epsilon S_n.
$$
Choosing $\epsilon$ sufficiently small is impossible under this inequality. Thus (1) holds almost surely at each fixed point and hence simultaneously by countable intersection. This completes the lower proof.

# Upper bound: a larger modulus

For the upper estimate, define
$$
 \mu(r)=\sum_{i\ge0}2^{-i/4}\Omega(\min(2,2^i r)),\quad
 B(p)=1+\sum_{j=1}^{\lceil p\rceil}\mu(2^{-j}).
$$
Then $\mu\ge\Omega$ is nondecreasing, $\mu(2r)\le 2^{1/4}\mu(r)$ for $r\le1$, and $\mu(r)\ge c r^{1/4}$ for $0<r\le2$ by the saturated tail. For integer $N\ge1$,
$$
                        B(8N)\le C S_N.
$$
Indeed summing a shifted sequence $\Omega(\min(2,2^{i-j}))$ over $1\le j\le8N$ costs at most $i$ extra ones beyond the original sum, and $\sum_i(i+1)2^{-i/4}<\infty$. The unshifted sum is bounded by $C S_N$ by grouping $j\log 2$ by integer parts and using monotonicity to bound the tail past $N$.

Use normalized area for norms. For $Q=B_r(x)\cap D$, $0<r\le2$, write $m_l(f;Q)$ for the $l$-mean of $|f|$, $f_Q$ for the ordinary mean, $o_l(f;Q)=m_l(f-f_Q;Q)$. Define
$$
 \mathcal S_l f(x)=\sup_r o_l(f;Q)/\mu(r),\qquad
 N_p(f)=B(p)\big(\|f\|_2+\|\mathcal S_2 f\|_p\big).
$$
Take $p\ge8$ finite. We use component sums for arrays. A bounded $\Omega$ norm immediately gives $N_p(f)\le C B(p)\|f\|_\Omega$ by comparison with the value at the center. The aim is to pay $B(8N)$ on each initial leaf of (2) and no exponent-dependent factor at any product or elliptic inversion.

# Oscillation and high moments

We need, with $p\ge8$ and constants independent of $p$,
$$
 \|\mathcal S_4 f\|_p\le C\|\mathcal S_2 f\|_p,\qquad
 \|f\|_p\le C N_p(f). \tag{11}
$$
Use the bi-Lipschitz map from the square $[-1,1]^2$ onto the disk given by $u\mapsto u\|u\|_\infty/|u|$, fixing zero. The map and its inverse have bounded Lipschitz angular factors. Pulled area is comparable to area. Inside any square $Q$ in these coordinates, take dyadic descendants including the square itself. For the pulled function $v$, let $v^\#=\sup_{R\ni x}o_1(v;R)$ over those descendants with the pulled measure. Then for $b\ge2$,
$$
       m_b(v-v_Q;Q)\le C b\,m_b(v^\#;Q).
$$
Indeed start at $Q$. For each selected $R$ choose maximal dyadic descendants where the average of $|v-v_R|$ exceeds twice its mean on $R$. They cover at most half of $R$ in measure. The jump in means is at most $C o_1(v;R)$ by testing the parent. By telescoping and differentiation,
$$
             |v-v_Q|\le C\sum_R o_1(v;R)\mathbf1_R
$$
almost everywhere, summing over selected squares. Pair with $|h|$ and replace each integral of $|h|$ over $R$ by at most twice the integral of its dyadic maximal function over the part of $R$ left over. These parts are disjoint, with $v^\#\ge o_1(v;R)$ there. Hölder and the dyadic maximal bound $b$ at exponent $b/(b-1)$ give the claim. The latter bound follows by integrating the maximal-square inequality $s\,|\{M_dh>s\}|\le\int_{\{M_dh>s\}}|h|$.

# Summing the scales

The preimage of a disk ball of radius $r$ fits in a square inside the original square with side comparable to $r$, by the Lipschitz inverse. Its image lies in an enlarged concentric ball. Each dyadic descendant of side $h$ maps into a disk ball about any of its image points of radius at most $Ch$ and comparable area. Comparison with that ball mean bounds $v^\#$ on the initial square by $C\mu(r)\mathcal S_2f$ in corresponding coordinates. Here we use the doubling bound on $\mu$, with all radii capped at 2.

Apply p. 15 at $b=4$ on the initial square and compare to the given ball by area ratios. This gives
$$
 \mathcal S_4f\le C\{\mathcal M[(\mathcal S_2 f)^4]\}^{1/4}
$$
with the disk maximal operator. Its norm on $L^{p/4}$ is uniformly bounded since $p/4\ge2$ (equivalently extend by zero and use comparable areas). This proves the first part of (11).

For the second, descend on the whole square to depth $k=\lceil p\rceil$. The jump in means from depth $j$ to $j+1$ is bounded pointwise on each child by $C\mu(2^{-j})\mathcal S_2 f$, by the same comparison. At depth $k$, p. 15 with $b=p$ bounds the remaining $L^p$ error on summing over final cells by
$$
                 C p\,\mu(2^{-k})\|\mathcal S_2f\|_p .
$$
This costs at most $C B(p)\|\mathcal S_2 f\|_p$ since $\mu$ is nondecreasing and $k\ge p$. Add the jumps and the initial mean to obtain (11). Applying the argument at exponent 8 also gives
$$
       \|f\|_8\le C N_p(f)/B(p)
$$
because $B(8)$ is bounded and the measure is normalized.

# Products and smooth factors

For $1/p=1/q+1/s$ with $p\ge8$ we have
$$
                         N_p(fg)\le C N_q(f)N_s(g). \tag{12}
$$
Indeed compare $fg$ on a ball $Q$ with $f_Qg_Q$. Splitting the difference at $f_Qg$ and using Hölder gives
$$
\begin{aligned}
 \mathcal S_2(fg)\le {}&
      \mathcal S_4 f\{\mathcal M(|g|^4)\}^{1/4}\\
   &+\mathcal S_4 g\{\mathcal M(|f|^4)\}^{1/4}.
\end{aligned}
$$
The $L^p$ bound follows from Hölder, maximal averages and (11), since $B(p)\le\min(B(q),B(s))$. For example the first term costs $C B(p)N_q(f)N_s(g)/B(q)$ after multiplying by $B(p)$. The global $L^2$ piece follows from the eighth moments on p. 16 and the same comparison of $B$ factors.

For any fixed Lipschitz function $b$ one also has
$$
                     N_p(bf)\le C_b N_p(f).
$$
Compare with $b(x)f_Q$ on a ball of radius $r$ about $x$. The extra term beyond $C_b\mathcal S_2 f$ is bounded by
$$
         C_b r\,m_2(f;Q)/\mu(r)
             \le C'_b r^{3/4}\|f\|_8/\mu(r)
             \le C''_b\|f\|_8
$$
by the area lower bound and p. 14. Use p. 16 again. In particular, coordinate multiplication does not cost a factor of $B(p)$.

With $A_p(Y)=N_p(Y)+N_p(DY)$ the first derivative product rule gives the corresponding product estimates for fields, using smooth multipliers where needed. The wall lift on p. 3 uses just these bounds.

# Elliptic inversion

Let $T_0$ be a Cartesian Hessian entry of the inverse Laplacian for zero Dirichlet data or zero Neumann data after deleting the mean. We claim
$$
                      N_p(T_0 f)\le C N_p(f).
$$
Both operators are bounded on $L^2$ by Poisson estimates. Also $T_0 1$ is constant (use $(|x|^2-1)/4$ or zero). The kernels off the diagonal have $x$ derivative bounded by $C|x-y|^{-3}$. Indeed in complex coordinates the scalar Green functions up to terms independent of $x$ are
$$
 \frac{\log|x-y|-\log|1-x\bar y|}{2\pi},
 \quad
 \frac{\log|x-y|+\log|1-x\bar y|-|x|^2/2}{2\pi}.
$$
For the second, the log radial derivatives sum to one on the circle. Use $|1-x\bar y|\ge |x-y|$ on the disk.

For $Q$ centered at $x$ of radius $r$, let $Q_j$ have radius $\min(2,2^j r)$ about $x$. Subtract $f_{Q_1}$ from the input, harmless for oscillations of the output. The part in $Q_1$ costs $C o_2(f;Q_1)$ in output oscillation on $Q$ by $L^2$ boundedness. For the part on $Q_{j+1}\setminus Q_j$, $j\ge1$, compare the output with its value at $x$ using the derivative estimate. The cost is at most
$$
 C2^{-j}m_1(f-f_{Q_1};Q_{j+1})
       \le C'2^{-j}\sum_{i=1}^{j+1} o_2(f;Q_i)
$$
by telescoping means. Divide by $\mu(r)$ and sum using $\mu(\min(2,2^i r))/\mu(r)\le 2^{i/4}$ (extend $\mu$ constantly above 2). This bounds the sharp function by $C\mathcal S_2 f$ as desired.

# Closing the upper estimate

If $Y$ has zero normal component, p. 18 and the two potentials of p. 3 bound $N_p(DY)$ by
$$
               C\big(N_p(\operatorname{div}Y)+N_p(\operatorname{curl}Y)\big).
$$
The same bound holds for $A_p(Y)$. Indeed the mean is controlled by $\int_D Y_i=-\int_D x_i\operatorname{div}Y$, and Poincaré handles the global part. Morrey gives $\mathcal S_2Y\le C\|DY\|_8$ by $r^{3/4}\le C\mu(r)$, so apply p. 16.

Fix $N$, set $p_j=8N/j$, $a_j=A_{p_j}(Y_j)$ through order $N$. Use (2), subtracting the lift and applying p. 17 to its divergence, curl and full $A_{p_j}$ norm. Thus
$$
 a_1\le C B(8N)\|f\|_\Omega,\qquad
 a_k\le C\sum_{i+j=k} a_i a_j\quad (k>1).
$$
These estimates apply directly to (2) at finite orders by the integral and product bounds, starting with finite $N_{8N}(f)$. The Catalan bound and Morrey at the root give
$$
                  \|P_N(f;\cdot)\|_\infty\le(C S_N\|f\|_\Omega)^N .
$$

For a compact time interval the inverse flow has a uniform Hölder bound $H r^\gamma$, $0<\gamma\le1$, by bounded-curl log-Lipschitz continuity. Restart with the transported curl and modulus $\widetilde\Omega(r)=\Omega(\min(2,Hr^\gamma))$, enlarging $H\ge2$. It has the same required monotonicities. Its sums are at most $C_{H,\gamma} S_N$ by grouping $\gamma j-\log H$ by integer parts, bounding the nonpositive prefix separately. The transported norm is bounded by the original one. This proves the theorem.

# Context and inputs

- [Problem #3390](https://github.com/OpenRSI-Foundation/physics-commons/issues/3390) was proposed by us. It arose from the gap at exponent one in our [logarithmic estimates](https://github.com/OpenRSI-Foundation/physics-commons/issues/3384#issuecomment-7860924154). The present proof replaces that lower construction. Pages 14–19 adapt the upper argument from that paper to general moduli. No solution of #3390 is assumed.
- We use classical smooth Euler theory, bounded-vorticity transport, uniqueness and the log-Lipschitz estimate; see [Drivas and Elgindi](https://arxiv.org/abs/2203.17221v2), Remark 2.7 and Theorem 2.12, and [Sueur](https://arxiv.org/abs/1004.1718v1), including Theorem 1 on time regularity. Standard tools include the disk Poisson estimates in Sobolev and Hölder spaces, dyadic and ball maximal inequalities and Morrey embedding.
- [Khesin, Misiołek and Shnirelman](https://arxiv.org/abs/2205.01143v2), Remark 6.2, discuss bounded-curl analyticity and Gevrey order. [Latocca and Zodji](https://arxiv.org/abs/2612.23978v1), Remark 1.5, Theorem 1.12 and §7, address the torus and use polynomiality for non-analyticity. Related disk work on [PC-10035](https://openrsi.foundation/openrsi-physics/#commons/p/PC-10035) includes [Titov #3364](https://github.com/OpenRSI-Foundation/physics-commons/issues/3364) and [our #3384](https://github.com/OpenRSI-Foundation/physics-commons/issues/3384).
- The [DataCite abstract of Zixuan He](https://api.datacite.org/dois/10.5281/zenodo.24871483) reports sharp Gevrey order two for bounded curls and results on larger gauges. We could check the abstract but not the removed [version](https://zenodo.org/records/24871484). We do not claim priority for non-analyticity or the Gevrey index, or rule out overlap with unavailable proofs. The present statement concerns **smaller classes** of continuous data.
