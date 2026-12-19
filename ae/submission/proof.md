# One Euler flow, almost every label

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)\
Equal contributions / 19 December 2026 / Extension to PC-10035

Consider unforced two-dimensional Euler in the unit disk $D$ with no normal velocity. Use bounded initial scalar curl $f$, which determines the velocity uniquely. Include wall particles, and write $\rho(f,x)$ for the convergence radius of the time Taylor series at zero of the path starting at $x\in\bar D$.

**Theorem 1.** For any fixed Borel probability $\nu$ on $\bar D$ the set
$$
       \mathcal A_\nu=\{f:\rho(f,x)=0\text{ for }\nu\text{-almost every }x\}
$$
is dense $G_\delta$ in both $C(\bar D)$ and $L^\infty(D)$ with their own norms, also relative to each fixed total vorticity. Moreover there is a continuous zero-integral $g=g_\nu$ such that for **every** bounded $f$,
$$
        f+t g\in\mathcal A_\nu \quad\text{for Lebesgue-a.e. real }t .
$$
The scalar exceptional set may depend on $f$. The probability may be area, arclength, singular or atomic. We fix it before specifying the generic set. This does not assert that one flow works at every label.

**Theorem 2.** For a residual set of continuous initial vorticities, for area-almost every label the path has zero Taylor radius at **every rational time** and is nowhere real analytic in time. This also holds generically in any positive-radius closed $L^\infty$ ball centered at zero with its weak-star topology.

# The change of quantifiers

The torus theorem of [Latocca and Zodji](https://arxiv.org/abs/2612.23978v1), the disk result of [Denis Titov](https://github.com/OpenRSI-Foundation/physics-commons/issues/3364) and our [every-interior-label result](https://github.com/OpenRSI-Foundation/physics-commons/issues/3384) concern fixed labels. Even a dense countable family of successful labels might have area zero. Nor does category alone justify interchanging a residual set of data with a set of full measure in labels.

Here is the new mechanism:

1. Linearize the **finite jets** at the stationary quadrant cross. With odd perturbations in both coordinates the vorticity variation is passive. A distant observer detects four signed reflected sources through the disk Green kernel.
2. The cross forces a nearby diagonal source to encounter an imaginary-time singularity. We show that the reflected velocity response retains that singularity even at a distant observer, including at the wall. A quantitative lower bound on the time disk of the source germ makes localization affordable.
3. Use one probe per order, not one probe per observer. On a compact observer set, finitely many orders suffice at each target growth rate. This permits replacing the discontinuous cross by smooth backgrounds **after** obtaining the bounds.
4. Use independent coefficients in a convergent series. Two-variable polynomial extraction yields one law of continuous perturbations with a probability-one conclusion at each fixed observer. Fubini then gives the simultaneous result. For the center only, use the single-label theorem from #3384.

The analytic response argument is specific to the disk here. In Theorem 2 the transported measure is area, not wall arclength.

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

# A passive variation

Restarting at every real time bounds path derivatives at each fixed order by the initial curl bound, uniformly through the wall. For bounded weak-star convergence the velocities are uniformly bounded in spatial $W^{1,p}$ and their time derivatives in $L^2$ by Leray projection of convection. Compact embedding and time equicontinuity in $L^2$ give uniform compactness on bounded time intervals. Every limit solves Euler with the weak-star limiting curl initially; uniqueness identifies it. Uniform convergence of paths, also for converging labels, follows by ODE uniqueness. Bounds through order $n+1$ give convergence of the jets through $n$. This argument first passes the estimates from smooth to bounded data by mollification, then applies to general sequences. Polynomiality passes by finite interpolation. In particular no differentiability of the Euler solution map in the sup norm is needed.

Take $w(x)=\operatorname{sgn}(x_1)\operatorname{sgn}(x_2)$ and let $h$ be smooth, supported away from the axes, odd in each coordinate separately. For initial curl $w+\epsilon h$ the axes stay invariant by reflection and uniqueness. The transported cross is thus exactly $w$. Write $X^\epsilon$ for this flow, $X=X^0$, $u_*$ for the stationary cross velocity, and $K$ for the disk velocity kernel. At a label $x$ away from the axes and the support of $h$,
$$
 \partial_t X^\epsilon(t,x)=u_*(X^\epsilon(t,x))
 +\epsilon\int_D K(X^\epsilon(t,x),X^\epsilon(t,b))h(b)\,db .
$$
Indeed curl is transported and area preserved. On the support of the perturbation the kernel arguments stay separated for small real time. The static field is real analytic near $x$, including across a regular wall arc: subtract a local radial Poisson particular solution vanishing on the circle and reflect the zero-boundary harmonic remainder by inversion.

# The observer equation

Let $G$ consist of the four diagonal sign matrices, $D_+$ the first quadrant of $D$. For $y\in D_+$ with $Ry\ne x$ for all $R\in G$ put
$$
 \mathcal L(t,x,y)=\sum_{R\in G}(\det R)
                  K(X(t,x),R X(t,y)).
$$
Here $X(t,Ry)=R X(t,y)$. Define the vector response by its analytic germ
$$
 \partial_t B=(\nabla u_*)(X(t,x))B+\mathcal L(t,x,y),
 \qquad B(0,x,y)=0.
$$
For $B_n=[t^n]B$ one has exactly
$$
          DP_n(w;x)[h]=\int_{D_+}B_n(x,y)h(y)\,dy . \tag{1}
$$
Indeed take any finite number of time coefficients of the previous equation for $X^\epsilon$ and only then extract the coefficient linear in $\epsilon$. In the kernel term the prefactor already supplies that power, so both paths there are the unperturbed ones. Differentiation of the static term gives the displayed matrix. Separation and uniform fixed-order bounds justify integration and the resulting recursion proves (1). No point vortex dynamics are invoked.

Fix for now any compact observer set $K_0\subset\bar D$ avoiding the two axes. Its static paths and their coefficient matrices have a common bounded holomorphic time disk by the analytic ODE on neighborhoods of this compact set. We will prove
$$
 \forall H>0\quad \exists\,b,h_1,\ldots,h_N
 \quad \forall x\in K_0\quad \exists n\le N:
 \quad |DP_n(b;x)[h_n]|>H^n , \tag{2}
$$
where $b,h_j$ are smooth curls of integral zero and sup norm at most one. Both the finite list and $N$ may depend on $K_0,H$.

# A source approaching the cross

Take $y_s=(s,s)$, $L=\log(1/s)$, $s>0$ small. We recall the imaginary-time test of [Latocca–Zodji, §7](https://arxiv.org/abs/2612.23978v1) in its disk form. Write the moving source coordinates as
$$
 t=i\tau,\quad x_1=\alpha Q+\beta P,\quad x_2=\beta Q+\alpha P,
 \quad \alpha=(1+i)/2,\quad\beta=(1-i)/2.
$$
With $(Q,P)(0)=(s,s)$ the system becomes
$$
 \begin{gathered}
 Q'=-F(P)-Q/2,\qquad P'=F(Q)+P/2,\\
 F(z)=(\psi_*)_1(z,z)-z/2
 \end{gathered}
$$
where $(\psi_*)_1$ denotes a partial derivative and primes on the paths denote $\tau$ derivatives. Indeed the coordinate determinant is $i$, canceling the imaginary time factor. The transformed stream has mixed derivative $\Delta\psi_*/2=1/2$ near the initial point. Subtract $QP/2$ and determine its separated derivatives by symmetry on the diagonal.

Since $\Delta(\psi_*)_{12}=4\delta_0$ near zero, $(\psi_*)_{12}$ equals $\pi^{-1}\log |x|^2$ plus a harmonic function. The two pure second derivatives equal $1/2$ on the positive diagonal. Thus
$$
 F'(z)=(2/\pi)\log z+O(1),\qquad F(z)=(2/\pi)z\log z+O(z)
$$
for small positive $z$ by the vanishing gradient at zero. The bounded part of $F'$ extends holomorphically near zero, being the diagonal restriction of an analytic remainder. The separated equations continue the germ throughout the small positive square.

# Upper and lower time scales

With $Q=R\cos\theta,\ P=R\sin\theta$ the real imaginary-time evolution satisfies
$$
        (\log R)'=O(1),\qquad
        \theta'=(2/\pi)\log R+O(1).
$$
The radial logs leave the bounded term $(2/\pi)\cos\theta\sin\theta\log(\cot\theta)$; the angular remainder uses bounded $v^2\log v$. Thus $R$ stays comparable to $s$ and the angle drops from $\pi/4$ to zero by a time $\tau_s\le C/L$ for an absolute $C$ and all small $s$. At exit
$$
 Q\to q\asymp s,\quad P\to0,\quad P'\to F(q)<0,
 \quad Q''=-F'(P)P'-Q'/2\to-\infty .
$$
Both first derivatives and $P''$ stay bounded for each fixed $s$.

### Nearby starting points

There are constants $c,d>0$ independent of $s$ such that for complex initial coordinates $|y-y_s|<ds$ the source germ extends to $|t|\le c/L$ with coordinates $O(s)$. In fact in the bidisk of radii $s/2$ about $(Q,P)=(s,s)$ the logarithms have fixed branches and $|F|\le C_1 sL$, $|F'|\le C_1L$. The equations are the same for nearby initial positions, by analytic continuation of the spatial germ from the diagonal. Start within $s/8$ in transformed coordinates and integrate along radial time segments. The two bounds give a self-map and contraction in the $s/2$ ball of holomorphic pairs by choosing $c$ small. Choose $d$ first to account for the linear transformation.

We need only comparable scales, not an exact location of the nearest complex singularity.

# Does the observer see the exit?

Let $z=X_1(t,x)+iX_2(t,x)$ denote the observer coordinate, and $Z,W$ the two source coordinates $X_1(t,y)\pm iX_2(t,y)$. Here subscripts denote components. At complex times all are separately continued, so $W$ need not be the conjugate of $Z$.

For the complex velocity component $u_1-i u_2$, the kernel is
$$
 \frac{-i}{2\pi}\left(\frac1{z-Z}+\frac{W}{1-zW}\right),
$$
by differentiating the Dirichlet Green function $(2\pi)^{-1}\log|(z-Z)/(1-z\bar Z)|$ on real coordinates. The four reflected pairs are $(Z,W),(-Z,-W)$ with plus signs, and $(W,Z),(-W,-Z)$ with minus signs. Omitting $-i/(2\pi)$, the signed sum becomes
$$
 \Lambda=
 \frac{2z}{z^2-Z^2}-\frac{2z}{z^2-W^2}
 +\frac{2z W^2}{1-z^2 W^2}-\frac{2z Z^2}{1-z^2 Z^2}.
$$
For the diagonal source on the imaginary segment, $Z=(1+i)Q,\ W=(1-i)P$. In particular at exit $W=0$ and $Z\ne0$. The key derivative is
$$
 \partial_Z\Lambda
  =4zZ\frac{(1-z^4)(1-Z^4)}
                 {(z^2-Z^2)^2(1-z^2 Z^2)^2}.
$$
At time zero the observer coordinate on $K_0$ stays uniformly away from zero and the fourth roots of unity. This persists at small complex times. The source is $O(s)$ up to exit, so all denominators stay separated from zero and this derivative is nonzero at exit. This is where the wall image term matters.

# A distant response has small radius

Along the imaginary segment the second derivative of $\Lambda$ contains
$$
                \partial_Z\Lambda\,(1+i)Q''.
$$
All other terms stay bounded for fixed $s$. The forcing thus has a nonremovable singularity. If the vector Taylor series of $B$ had radius greater than $\tau_s$, its time derivative minus its product with the analytic observer matrix would continue that forcing across the exit. By uniqueness of continuation along the real $\tau$ segment this is impossible. Hence for each $x\in K_0$,
$$
          \limsup_n |B_n(x,y_s)|^{1/n}\ge L/C . \tag{3}
$$
No synchronization of the large coefficients in $n$ is assumed.

On the smaller time disk $|t|\le c/L$ and for $|y-y_s|<ds$, the source bounds keep the kernel denominators separated. The other complex velocity component follows by conjugation on real coordinates and then continuation. The observer matrix stays bounded; integrating the linear response equation bounds $B$ by a constant depending on $K_0$ alone. The response is jointly holomorphic there by the integral equations. Cauchy estimates, shrinking $c,d$ if necessary, give
$$
 \sup_{x\in K_0,\ |y-y_s|\le ds/2}|\nabla_y B_n(x,y)|
           \le C_2 s^{-1}(L/c)^n . \tag{4}
$$
All these statements hold for sufficiently small $s$, uniformly on the chosen compact set. In particular the ratio $C/c$ is independent of $s$. The factor $1/s$ outside the exponential will be harmless since we take large orders at fixed $s$ first.

# Paying for localization

Choose $D_0>\max(2,4C/c)$ and $0<\delta<\min(1/4,d/2)$. In the first quadrant put
$$
 r_n=\delta s D_0^{-n},\qquad
 h_n(y)=\chi((y-y_s)/r_n)
$$
for a fixed nonnegative smooth bump supported in the unit ball with positive mass $m$ and sup at most one. Extend oddly in both coordinates. For all small $s$ the four supports avoid the axes, wall and observer set. The full integral vanishes. By (1) and (4),
$$
 \left|\frac{DP_n(w;x)[h_n]}{m r_n^2}-B_n(x,y_s)\right|
          \le C_2\delta\left(\frac{L}{cD_0}\right)^n .
$$
For each $x$, (3) gives infinitely many $n$ with $|B_n(x,y_s)|>(L/(2C))^n$. Thus
$$
 \limsup_n|DP_n(w;x)[h_n]|^{1/n}
               \ge \frac{L}{2C D_0^2}.
$$
In particular we can choose $s$ so the right side exceeds $2H$. The small factor $m\delta^2s^2$ disappears in the root limit. The exponential loss $D_0^{2n}$ does not disappear and has been included.

The open sets $|DP_n(w;x)[h_n]|>(2H)^n$ cover $K_0$. A finite subcover has largest order $N$. Approximate the cross by smooth bounded odd backgrounds, for example $\tanh(k x_1)\tanh(k x_2)$. Finite interpolation in $\epsilon$ and jet continuity give uniform convergence of the variations for the finitely many tests. Choose a **single** approximation $b$ close enough to get (2). The test directions do not have to be analytic.

# One random perturbation

Choose compact sets of noncentral labels exhausting the closed disk minus the center, for instance $K_j=\{1/j\le|x|\le1\}$, $j\ge1$. Cover each $K_j$ by two compact sets each avoiding the axes of its own cross: take the original axes and their rotation through $\pi/4$, and require distance at least $1/(4j)$ from both lines of one pair. This works since $\sin(\pi/8)>1/4$. By rotational covariance apply (2) on each set with $H_j=4^j$, obtaining $b_{j,l}$ and $h_{j,l,n}$ for $l=1,2$ and $1\le n\le N_{j,l}$.

At the center we use only the failure of bound (1) of [#3384, pp. 2 and 5–16](https://github.com/DelicateNorman/euler-interior-jets/blob/8971e9061112c1be6653cc6ab75b6a564891dbb8/proof.pdf). For each $j$ choose a smooth zero-integral $b_{j,0}$ of sup norm at most one and an order $m_j$ with
$$
                 |P_{m_j}(b_{j,0};0)|> H_j^{m_j}.
$$
One may omit the center and this input for label laws without a central atom.

Take independent uniform random variables $U,V$ on $[-1,1]$, one per indicated index. Form
$$
 G=\sum_{j\ge1}2^{-j}\left(
   \sum_{l=0}^2 U_{j,l} b_{j,l}
   +\sum_{l=1}^2\sum_{n=1}^{N_{j,l}}2^{-n}V_{j,l,n}h_{j,l,n}
                   \right).
$$
This converges uniformly for every choice. Its values form a compact subset of the continuous zero-integral functions by continuity on the product cube. The law is independent of the observer and of any background.

# Extracting a mixed coefficient

An elementary estimate will keep the constants independent of the block sizes. Suppose a vector polynomial of degree at most $n\ge1$ on $[-1,1]$ has norm bounded by $M^n$ on a closed subset of relative length $\eta>0$. Every monomial coefficient has norm at most
$$
                         (2eM/\eta)^n .
$$
Take $n+1$ ordered quantiles of the set with spacing at least $2\eta/n$. Each Lagrange numerator has coefficient sum in absolute value at most $2^n$, and the absolute denominators are at least $(2\eta/n)^n k!(n-k)!$. Sum and use $n!\ge(n/e)^n$.

For two variables on the product square and a closed good set of probability at least $\eta$, at least a fraction $\eta/2$ of first coordinates have good fibers of relative length at least $\eta/2$. This set of first coordinates is closed by upper semicontinuity of the fiber measure. Apply the previous bound twice. Each coefficient is bounded by
$$
                         (16 e^2 M/\eta^2)^n . \tag{5}
$$
The degree in each variable need only be at most $n$. No other parameters enter (5).

### The event

Fix **any** bounded background $f$, a real $\lambda\ne0$ and a label $x$. If the radius for $f+\lambda G$ there were positive with positive probability, for some integer $M\ge1$ the closed event
$$
            |P_n(f+\lambda G;x)|\le M^n \quad\forall n\ge1
$$
would have probability $\eta>0$. For any chosen pair of coordinates we may fix the others so that the good section has probability at least $\eta/2$, by Fubini. The fixed choices can depend on the pair.

# Why the same law works at each label

For $x\ne0$ and every large $j$, choose a covering set indexed by $l$ and an order $n$ as in (2). Keep variables $U=U_{j,l}$ and $V=V_{j,l,n}$. The coefficient of $U^{n-1}V$ in $P_n(f+\lambda G;x)$ is
$$
       \lambda^n 2^{-jn-n}DP_n(b_{j,l};x)[h_{j,l,n}].
$$
Indeed it has total degree $n$, so no frozen term or background can contribute. Its norm exceeds
$$
                    (|\lambda|\,2^{j-1})^n .
$$
This contradicts (5) for the good section with probability at least $\eta/2$, by taking $j$ large. No independence between the different success events is required. At $x=0$, extract the top power of $U_{j,0}$ at order $m_j$ instead. The lower bound becomes $(|\lambda|2^j)^{m_j}$ and one-variable interpolation suffices.

Thus at each fixed label the radius vanishes almost surely. The event is Borel jointly in the cube and label by continuity of every finite jet. Integrating against any fixed $\nu$, we obtain
$$
               f+\lambda G\in\mathcal A_\nu\quad\text{almost surely}.
$$
The null set of cube outcomes may depend on the background. Taking $f=0,\lambda=1$ gives a continuous zero-integral realization $g\in\mathcal A_\nu$. For **each** bounded $f$ and each label where $g$ has zero radius, a positive-length set of good parameters for $f+t g$ would give a common exponential bound on a positive-length bounded subset. After rescaling, the one-variable estimate on the highest powers would bound $P_n(g;x)$ exponentially, impossible. Fubini proves the claimed line property.

# From one time to dense times

For fixed integer $M$, let $b_M(f)$ be the $\nu$-measure of the labels where $|P_n(f;x)|\le M^n$ for all $n\ge1$. It is upper semicontinuous by the closed conditions and reverse Fatou. This holds for both norms, and also on every weak-star closed bounded ball (metrizable by separability of $L^1$). Thus
$$
          \mathcal A_\nu=\bigcap_{M,k\ge1}\{b_M<1/k\}
$$
is $G_\delta$. The line property with arbitrarily small $|t|$ gives density, even with total vorticity fixed. In a positive-radius closed ball centered at zero first multiply the datum by a factor slightly below one, then perturb within the ball. This proves density there also in the weak-star topology.

For area measure the data-to-vorticity map at time $r$ is a homeomorphism on $C(\bar D)$ and on each weak-star ball. Indeed bounded weak-star convergence gives uniform convergence of velocities and flows as above; inverses converge by compactness and invertibility of the limiting flow. Test transport against continuous functions and use the uniform bound to get weak-star convergence. With continuous data converging uniformly, composition with the inverse flows gives uniform convergence. The inverse map uses time $-r$.

Intersect the inverse images of $\mathcal A_{\rm area}$ at all rational $r$. These spaces are Baire, so the intersection is residual. For each datum in it pull the full-area sets of starting points at those times back to time zero by the area-preserving flow. Their countable intersection has full area. By uniqueness, restarting gives the same trajectories and therefore zero Taylor radius at each rational time. Analyticity on any open interval is impossible. This last argument does not give zero radius at every irrational time.

# Scope and sources

1. [Drivas and Elgindi](https://arxiv.org/abs/2203.17221v2), Remark 2.7 and Theorem 2.12, and [Khesin, Misiołek and Shnirelman](https://arxiv.org/abs/2205.01143v2), Remark 6.2, give the question and background. We use bounded-curl well-posedness and transport on the disk. [Sueur](https://arxiv.org/abs/1004.1718v1), Theorems 1, 3 and Lemma 7, covers trajectory smoothness and the elliptic bounds. See also [PC-10035](https://openrsi.foundation/openrsi-physics/#commons/p/PC-10035).
2. [Latocca–Zodji v1](https://arxiv.org/abs/2612.23978v1), Theorem 1.12 and §7, is the source of the torus non-analyticity theorem, imaginary-time mechanism at the stationary cross, and polynomial category strategy. Its generic set is indexed by the label.
3. [Denis Titov #3364](https://github.com/OpenRSI-Foundation/physics-commons/issues/3364) supplies the disk adaptation outside exceptional radii. [Our review #3380](https://github.com/OpenRSI-Foundation/physics-commons/issues/3380) retains possible exceptions and analyzes the exit more precisely. Only an upper bound on exit time and a uniform small complex neighborhood at comparable scale are needed here.
4. [Our solution #3384](https://github.com/OpenRSI-Foundation/physics-commons/issues/3384) treats any prescribed interior label in a smooth bounded vessel. Its concentrated zero-integral test at the center supplies the single extra direction per block for an atom there.

The additional full-measure and line assertions here concern the unit disk. The fixed-time results include the circular wall. The rational restart statement uses area, not a general label probability. The category argument for restart does not require norm continuity of the solution map on $L^\infty$.
