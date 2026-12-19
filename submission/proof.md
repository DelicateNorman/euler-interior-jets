# No exceptional interior label

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)\
Equal contributions / 19 December 2026 / PC-10035 / For review

**Theorem.** Let $\Omega$ be any connected bounded planar domain with smooth boundary. Prescribe arbitrary circulations around its inner walls, and fix any $a\in\Omega$. Consider unforced incompressible Euler with impermeable walls. In each of
$$
                  C(\bar\Omega),\qquad L^\infty(\Omega)
$$
with its norm topology, the initial vorticities for which the trajectory from $a$ has **zero time Taylor radius at zero** form a dense $G_\delta$. One may even fix a background and vary it only by zero-integral functions supported in any positive-radius closed ball about $a$ contained in $\Omega$, using the relative norm topology. This also fixes the outer circulation by Stokes.

In particular, the universal question of [PC-10035](https://openrsi.foundation/openrsi-physics/#commons/p/PC-10035) has a negative answer even with an analytic wall and continuous initial curl. The conclusion is for each fixed label; countably many labels may be imposed together in the unrestricted spaces. It is not a simultaneous assertion for every label of one flow.

### What changes

[Latocca and Zodji](https://arxiv.org/abs/2612.23978v1) established the torus theorem. [Denis Titov](https://github.com/OpenRSI-Foundation/physics-commons/issues/3364) already answered the universal question in the negative via the disk outside exceptional radii. [Our review](https://github.com/OpenRSI-Foundation/physics-commons/issues/3380) shrank the exception to logarithmic capacity zero, still allowing singletons. We remove the exception, including the center, and the disk restriction. We use the prior cross and polynomial arguments and give a different transfer proof.

# A local test for a global question

Write $J(x,y)=(-y,x)$ and $X(t,b)$ for the trajectory from $b$. Write
$$
 P_n(f,\gamma;b)=\frac{\partial_t^n X(0,b)}{n!},\quad n\ge1
$$
for initial vorticity $f$ and inner circulations $\gamma$. The core statement is that for no finite $M$ can
$$
                 |P_n(g,0;a)|\le M^n \tag{1}
$$
hold for all $n$ and all smooth zero-integral $g$ of sup norm at most one supported inside the specified ball.

1. A norm ball of data with a common exponential jet bound implies (1) by polynomiality. Baire then reduces the theorem to contradicting (1).
2. Concentrate vorticity about $a$ at scale $\lambda$. For each fixed order $n$ the **rescaled** jet extends holomorphically in $\lambda$ across zero, with value a whole-plane jet. An interior polynomial estimate controls the missing factor of $\lambda$ in (1). We need only a very coarse bound at complex scales.
3. In the plane, translation and restarting turn the transferred bound into genuine uniform analyticity for smooth data approaching a compact quadrant cross. The cross persists locally, although the distant fluid can move.
4. A moving contour recovers the harmonic correction with holomorphic time dependence. It is then too small near the crossing to prevent the imaginary-time singularity of the local model.

The two analytic parameters play different roles. No holomorphic dependence of a rough Euler solution on spatial scale is assumed, and a bound on a Taylor series at one time alone is never used to identify that series with a real path.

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

# Passage to bounded vorticity

For each fixed $p>4$, div, curl, normal trace and periods bound the $W^{1,p}$ norm by a constant times their $L^p$, $L^p$, $W^{1-1/p,p}$ and Euclidean norms. To see this, subtract a gradient obtained by Neumann inversion of the divergence with the given normal derivative, then a rotated gradient obtained by zero-Dirichlet inversion of the curl. Periods determine the remaining tangential harmonic field. Use the usual $W^{2,p}$ estimates and trace bounds.

The wall products are controlled by the interior $W^{1,p}$ algebra. In the period row one can extend the integrand as the one-form $\chi X_{n-j}\cdot dX_j$ with a smooth cutoff equal to one near $C_i$ and zero near all other walls. Stokes gives only first derivatives. With Hölder at $2p$ in (2), induction for all $p>4$ gives bounds at each fixed order depending only on that order, the domain, $p$, $\|f\|_\infty$ and $|\gamma|$. It also gives convergence in those spaces for uniformly bounded data converging in all finite $L^p$, with convergent periods.

To identify the limits, approximate by smooth data preserving a common bound. Restart at each real time: vorticity transport and Kelvin's law give uniform bounds on path derivatives through each fixed order. The velocities are bounded in spatial $W^{1,p}$ and have time derivative bounded in $L^2$ by $\|u\|_\infty\|\nabla u\|_2$ by Leray projection. Compact embedding in $C^0$ and this time estimate give uniform compactness on bounded time intervals. Each limit solves Euler with the prescribed initial velocity and bounded curl, hence is the Yudovich solution. Equicontinuity and ODE uniqueness identify the limiting paths. Bounds through order $n+1$ give convergence in time $C^n$. This justifies (2) by approximation and gives norm continuity of the evaluated coefficients.

# Reduction by polynomiality

For smooth data the linear reconstruction in the preceding pages proves inductively that each coefficient is a homogeneous polynomial of degree $n$ in vorticity and periods together, on any finite-dimensional data family. Simultaneously approximating finitely many generating data and interpolating at finitely many parameter values gives the same statement for bounded data. In particular the coefficient of $s^n$ in
$$
                    P_n(f+s g,\gamma;a)
$$
is $P_n(g,0;a)$, even with nonzero prescribed circulations.

In either Banach space, or in the closed affine subspace with fixed exterior data and total integral, put
$$
 E_m=\{f: |P_n(f,\gamma;a)|\le m^n\text{ for all }n\ge1\}
 \quad (m=1,2,\ldots).
$$
These sets are closed. Their union is exactly the set of positive Taylor radius by the root formula, absorbing finitely many indices by increasing $m$.

If an $E_m$ contains a relative ball of radius $\epsilon>0$ about $f$, the displayed polynomial is bounded by $m^n$ for $|s|\le\epsilon/2$ for every smooth $g$ allowed in (1). Lagrange interpolation at $n+1$ equally spaced points gives
$$
 |P_n(g,0;a)|\le m^n(n/\epsilon)^n\,2^n/n!
 \le(2em/\epsilon)^n.
$$
Indeed the absolute node denominators are $(\epsilon/n)^n j!(n-j)!$. Thus failure of (1) for every $M$ proves the theorem by Baire. There is no approximation of a jump in essential sup norm in this argument.

What remains is to disprove (1) at **one arbitrary fixed label**, with smooth localized tests.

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

# Coarse complex control

We prove that the rescaled jets extend holomorphically to $|\lambda|<2b$, including the indicated plane values, with
$$
            \sup_{|\lambda|\le b}|Y_n(0\text{ in space})|
               \le \exp(C n^2). \tag{4}
$$
Fix a target order $N$ and use $p_j=4N/j$ for $1\le j\le N$. The norm at level $j$ is the sum of the $W^{1,p_j}(B_2)$ norm and the $C^1$ norm along the circle. These spaces with the trace condition are Banach spaces. Sup norms are controlled with one constant by embedding through $W^{1,4}$.

At each step, compute the full boundary coefficient by dividing the order $j-1$ term in (3) by $j$. The two arguments have constant terms $z,w$; every factor of a positive time order uses an earlier coefficient. One tangential derivative costs at most the number of factors plus one, using only the earlier circle traces. All integrations are bounded since $|f|\le1$. For (2), products are bounded by Hölder since $1/p_i+1/p_{j-i}=1/p_j$.

Use the normal part of the computed trace and (2) to reconstruct on the simply connected ball. The sole compatibility relation is equality of the integrals of divergence and outward flux. It holds identically by holomorphic continuation from real scales. The inverse is linear and bounded. The reconstructed trace equals the computed full trace by the same identity principle, first as Sobolev traces. Thus the pair is holomorphic also in the sum norm. Induction proves holomorphy. Uniqueness of reconstruction identifies the coefficients at zero with those of the plane, by the same recursion for smooth plane solutions.

# Accounting for order

For clarity, the estimate on $B_2$ from [Sueur, Lemma 7](https://arxiv.org/abs/1004.1718v1) costs at most $Cp_j$ times the sum of the two bulk $L^{p_j}$ norms and the $W^{1,p_j}$ norm of an extension of the normal datum. There is no harmonic summand here. Extend along a fixed collar with a smooth cutoff, at cost at most $C$ times the $C^1$ circle norm. Complex data use real and imaginary parts.

Let $A_j$ be the sup of the sum norm on $|\lambda|\le b$, increased to at least one. For $j=1$ it is at most $CN$. For $2\le j\le N$,
$$
 A_j\le CN C^j
 \max_{\substack{i_\ell\ge1,\ i_\ell<j\\\sum i_\ell\le j}}
             \prod_\ell A_{i_\ell}, \tag{5}
$$
including the empty product. Indeed (3) uses compositions of $j-1$ (at most $2^{j-1}$ choices) with at most four coordinate choices per factor, the coefficient bound and the derivative cost. The bulk sums have $j-1$ terms with bounded scalar factors after division in the curl equation.

Expand a maximizing choice into a tree rooted at $N$. Child orders sum to at most their parent and decrease strictly. At each depth the order sum is at most $N$ and there are at most $N$ depths, so all orders sum to at most $N^2$. For the factor $CN$ count nodes more carefully. Leaves and unary nodes each consume at least one unit of total order drop (parent minus sum of children); the drops telescope to $N$. Branching nodes number at most the number of leaves minus one. Thus there are at most $2N$ nodes. Taking logarithms proves (4), uniformly over smooth data without derivative bounds.

# Extracting the plane coefficient

Assume (1). Consider one component of
$$
                  A(\lambda)=\lambda Y_n(0\text{ in space}).
$$
On the real interval $[-b/2,b/2]$ its absolute value is at most $M^n$ by (1), including zero by continuity. On $|\lambda|\le b$ use (4). Truncate its Taylor series in $\lambda$ at degree $D=\lceil C_1 n^2\rceil$ with $C_1$ large. By the geometric tail the resulting polynomial differs from $A$ by at most one on the real interval. Its derivative at zero agrees **exactly** with $A'(0)$.

For a polynomial bounded by $B$ on $[-1,1]$, all Chebyshev coefficients are bounded by $2B$ by cosine orthogonality. Since $|T_j'(0)|\le j$, the derivative at zero costs at most $D(D+1)B$. Rescaling the interval gives
$$
           |A'(0)|\le (2/b)D(D+1)(M^n+1).
$$
This is at most $C_2^n$. But $A'(0)$ is precisely the corresponding component of the order $n$ plane jet at the origin.

Consequently every smooth zero-integral plane vorticity of sup norm at most one supported compactly in a ball $B_R(z)$ has
$$
                      |P_n^{\rm plane}(f;z)|\le R C_3^n . \tag{6}
$$
Indeed spatial dilation by $R$ multiplies velocities and path displacements by $R$, preserves curl amplitude and leaves time unchanged. Translations are available now, on the plane. Uniformity over all profiles in (1) is essential for using (6) at later times with their changed vorticities.

# The plane consequence

Take real plane initial vorticity
$$
          f_*(x,y)=\operatorname{sgn}x\,\operatorname{sgn}y\,
                                \mathbf1_{\{x^2+y^2<1\}},
$$
approximated by smooth compactly supported functions of the same symmetries by radial mollification. Use sup bound one and support in $B_2$. The integral is zero by oddness and stays zero by transport. The plane Biot–Savart velocity then decays at least quadratically at infinity.

On a common real time interval about zero, all speeds are bounded, by splitting the kernel integral at distance one and using transport of $L^\infty$ and $L^1$ norms. Shrink the interval so displacements are below $1/16$. The vorticity support remains in $B_3$. Restart the smooth plane flow at any time there. For initial labels in $B_2$, use (6) with $R=7$ centered at the current particle. Thus
$$
                |\partial_t^n X(t,z)|/n!\le7 C_3^n
$$
on this interval. Taylor's theorem with remainder gives genuine holomorphic extensions near time zero for both coordinates, on a common time disk with a uniform bound. The same holds for time derivatives on smaller disks.

### Taking a limit

The velocities have a uniform spatial log-Lipschitz modulus on bounded sets. For distance $d<1/4$ integrate the kernel difference within $2d$ of the points, at cost $O(d)$, then use $O(d/r^2)$ out to radius two and $O(d)$ against the remaining mass. This gives equicontinuity of the paths in labels by integrating the scalar modulus. The same bound works for the inverse real flows.

# A locally stationary cross

Extract real flows converging locally uniformly in label and time. Their inverses also converge locally uniformly along a subsequence: the displacement bound controls the required compact sets, and the inverse spatial modulus and forward speed give inverse time equicontinuity. The limits are inverse homeomorphisms preserving area by passage against compactly supported continuous functions.

At each real time the transported vorticities converge in $L^1$ to $f_*$ composed with the limiting inverse. Indeed the initial approximation error is unchanged by transport, and for the remaining composition use almost everywhere continuity of $f_*$ and area preservation. Velocities therefore converge uniformly in space at each time by splitting at a small fixed kernel radius and then shrinking it. Dominated convergence in time identifies the limiting real paths. The velocity is continuous in time by the same argument. For **every** fixed label in $B_2$, normal families and uniqueness of holomorphic limits on the real interval now give the common bounded holomorphic extension in time. This conclusion uses (6).

Oddness of the transported curl across either axis is preserved: reflecting the velocity reflects and negates the scalar curl. Thus the axes are invariant and the quadrants preserved. By the small displacement, in $B_{1/2}$ the real curl is exactly $\operatorname{sgn}x\,\operatorname{sgn}y$ almost everywhere. Interchanging coordinates $S(x,y)=(y,x)$ and reversing time gives
$$
                  u(t,Sz)=-S u(-t,z)
$$
by symmetry of the initial curl and uniqueness for the smooth approximations.

Let $u_*=J\nabla\psi_*$ denote the static Dirichlet cross field in the unit disk, $\Delta\psi_*=\operatorname{sgn}x\,\operatorname{sgn}y$. On $B_{1/2}$ the difference $U=u-u_*$ has zero curl and divergence. Hence $U_1-iU_2$ is holomorphic in the spatial coordinate $x+iy$ at each real time. We next need joint analyticity.

# Recovering the moving correction

Follow the circle of labels $z(\theta)=(\cos\theta,\sin\theta)/4$. Its image is a positively oriented Jordan curve enclosing $B_{1/8}$, contained in $3/16\le |z|\le5/16$. It is Lipschitz in $\theta$, uniformly at small real times. Indeed $U$ has uniformly bounded derivatives on a slightly larger annulus by interior harmonic estimates and the speed bound. The static field is Lipschitz there and extends analytically **from each closed quadrant piece** to a neighborhood of that piece.

To justify the latter assertion, in a quadrant the Poisson right side is constant. Near a nonzero point of an axis subtract half that signed constant times the squared normal coordinate from $\psi_*$ on that side. The remainder is harmonic with zero boundary value on the axis and extends by odd reflection. Compactness gives uniform local analytic neighborhoods on the relevant arc sections. The piecewise bounds and continuous velocity imply the Lipschitz estimate, hence the assertion on the real flow by Gronwall.

Write $X^{(1)},X^{(2)}$ for the path coordinates at a circle label. Put
$$
 Z=X^{(1)}+iX^{(2)},\qquad
 V=\partial_t(X^{(1)}-iX^{(2)})-\big((u_*)_1-i(u_*)_2\big)(X).
$$
For complex time use the two holomorphic coordinate extensions separately. Use the static field's local extension from the initial quadrant, choosing either side on an axis. These formulas agree with the real ones since quadrants are preserved. The uniform path and derivative bounds permit a single smaller complex time disk $|t|\le T$ where $Z,V$ are holomorphic and bounded for every sample and $|Z|>1/8$. This step does not assume holomorphic spatial dependence of the trajectories.

# Cauchy sums in time

For $|\zeta|\le1/16$ and real time, Cauchy's formula gives
$$
 (U_1-iU_2)(t,\zeta)
      =\frac1{2\pi i}\oint \frac{V}{Z-\zeta}\,dZ .
$$
Use dyadic left sums $S_k$ with $2^k$ equal $\theta$ intervals, multiplying each left value by the difference of the endpoint $Z$ values. The real error is $O(2^{-k})$: the integrand is uniformly Lipschitz along the parametrization and the length is bounded. At complex times we only know $|S_k|\le C2^k$ and holomorphy in $t,\zeta$.

Set $D_k=S_{k+1}-S_k$. Truncate its time series at degree $k$. On $|t|\le T/16$ the omitted part is bounded by $C2^k16^{-k}$. The polynomial is thus $O(2^{-k})$ on the **real** interval of this radius, uniformly for the allowed complex $\zeta$. Expand it in Chebyshev polynomials after scaling that interval to $[-1,1]$. The coefficients are $O(2^{-k})$. On $|w|\le1/4$ the two numbers $w\pm\sqrt{w^2-1}$ have moduli below $3/2$, so $|T_j(w)|\le(3/2)^j$ by the two-root formula. On $|t|\le T/64$ the resulting bound
$$
               |D_k|\le C(k+1)(3/4)^k+C(1/8)^k
$$
is summable. Thus the Cauchy sums give a jointly holomorphic extension there in the interior.

For real variables the reflected conjugate series supplies $U_1+iU_2$ as a function of $x-iy$. Together these give analytic components in $t,x,y$. Integrate $-JU$ along radii to obtain a jointly analytic harmonic stream correction $h$, normalized by $h(t,0)=0$.

# Imaginary time in a quadrant

By the reflection identities, $h$ is odd in each spatial coordinate and $h(t,y,x)=h(-t,x,y)$. Its spatial gradient vanishes at zero for all small complex times.

Start at $(s,s)$ for small $s>0$. Use the imaginary-time change of [Latocca–Zodji §7](https://arxiv.org/abs/2612.23978v1):
$$
 t=i\tau,\qquad
 x=\alpha Q+\beta P,\quad y=\beta Q+\alpha P,\qquad
 \alpha=(1+i)/2,\quad\beta=(1-i)/2 .
$$
Write $H=\psi_*(x,y)+h(i\tau,x,y)$ as a germ. The substitution has determinant $i$, so $Q'=-H_P,\ P'=H_Q$, with prime in $\tau$, initially $Q=P=s$. Its mixed spatial derivative is $H_{QP}=1/2$: the two pure derivatives of the stream enter with weight $1/2$ each, and the mixed one cancels.

For the static part, subtract $QP/2$ and evaluate the separated derivatives on the diagonal. Both are given by
$$
                 F(z)=(\psi_*)_x(z,z)-z/2 .
$$
In distributions near zero $(\psi_*)_{xy}=\pi^{-1}\log(x^2+y^2)+\text{harmonic}$, since applying $\Delta$ gives $4\delta_0$ on both sides for the singular parts. On the positive diagonal $(\psi_*)_{xx}=1/2$ by symmetry. With $c=2/\pi$ we have
$$
       F'(z)=c\log z+O(1),\qquad F(z)=cz\log z+O(z)
$$
as $z\downarrow0$, using the vanishing gradient at zero. This real analytic $F$ on the positive interval continues the separated germ.

# The exit still forces a singularity

For real $\tau,Q,P$ the transformed correction is real: conjugation swaps $x,y$ and sends $i\tau$ to $-i\tau$. Its mixed derivative is zero, so its two derivatives are real analytic functions $A(\tau,P),B(\tau,Q)$ bounded by $C|P|,C|Q|$, respectively. The germ thus continues in the small positive square by
$$
\begin{aligned}
 Q'&=-F(P)-Q/2-A(\tau,P),\\
 P'&= F(Q)+P/2+B(\tau,Q).
\end{aligned}
$$
In particular this continuation needs no global complex extension of the static stream across its axes.

Set $(Q,P)=R(\cos\theta,\sin\theta)$. Uniformly up to first exit for small $\tau$,
$$
           (\log R)'=O(1),\qquad \theta'=c\log R+O(1).
$$
Indeed the radial logarithms give $c\cos\theta\sin\theta\log(\cot\theta)$; the angular errors use bounded $v^2\log v$ for $0<v\le1$. Both corrections contribute bounded terms. Thus $R$ stays comparable to $s$ and the angle decreases from $\pi/4$ to zero by time $O(1/|\log s|)$, well within the common time disk for small $s$.

At this exit $Q\to q>0$ and $P'\to F(q)+B(\tau_e,q)<0$ because $q$ is small. Now
$$
        Q''=-F'(P)P'-Q'/2-A_\tau-A_P P'
$$
diverges to $-\infty$. But the limiting paths have a common bounded holomorphic time disk by (6). Their real germs near zero solve this system after the substitution, hence agree up to exit by uniqueness of analytic continuation. The divergent derivative is impossible. This disproves (1) and completes the proof.

# Sources and scope

1. [Drivas–Elgindi](https://arxiv.org/abs/2203.17221v2), Remark 2.7, and [Khesin–Misiołek–Shnirelman](https://arxiv.org/abs/2205.01143v2), Remark 6.2, ask about time analyticity at bounded vorticity. We use the fixed-vessel formulation of [PC-10035](https://openrsi.foundation/openrsi-physics/#commons/p/PC-10035).
2. [Sueur](https://arxiv.org/abs/1004.1718v1), Theorems 1, 3 and 12 and Lemmas 7–8: smoothness in time, bounded-vorticity theory, harmonic fields and div-curl estimates. Our period convention uses $J\nu$ also on the inner walls. We use the standard classical facts of global smooth planar Euler evolution for smooth initial fields in a smooth bounded vessel and for smooth compactly supported vorticity in the plane. For plane bounded-vorticity theory see also [Crippa–Stefani](https://arxiv.org/abs/2110.15648v3), Theorems 1.6 and 1.8. The local cross limit above was obtained directly.
3. [Latocca–Zodji](https://arxiv.org/abs/2612.23978v1), Theorem 1.12 and §7, give the torus non-analyticity theorem, stationary cross argument and polynomial category strategy. [Titov's proof](https://github.com/DTitovAI/physics-commons-research/blob/36b44dc6c04b159abbe6dca8cb9a99eb79f6e30c/pc-10035-disk-trajectories/proof.md) gives the disk almost-every-radius result, fixed-order reconstruction and disk adaptation of the exit. We use these ideas. The scale extraction and moving-contour step here replace the need for many good radii or stationarity of the entire cross.
4. [Burgués–Mateu](https://arxiv.org/abs/1907.13407v2), Theorem 2, treat regular patch boundaries. The intersecting jump lines of the plane test do not have that regularity.

The conclusion concerns interior labels and zero time. It makes no claim for a prescribed wall point or for the exceptional times of one trajectory.
