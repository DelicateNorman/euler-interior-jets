# Actual derivatives, including at the wall

For completeness, at each fixed order standard div-curl reconstruction and Hölder products at doubled exponents give $W^{1,p}$ bounds for every finite $p>2$ by induction. Use the same wall lift. With uniformly bounded smooth initial curls converging in all finite $L^p$, this induction gives convergence of the initial coefficients in these spaces. The estimates just proved are for these coefficients.

To identify them, restart each smooth flow at every real time. The curl sup bound is preserved. Velocities are bounded in spatial $W^{1,p}$, with $L^2$ time derivative bound by Leray projection of convection. Compact embedding into $C^0$ and the time estimate give uniform compactness on compact time intervals. Bounded-curl uniqueness identifies the limit. ODE uniqueness and equicontinuity identify the paths, also for converging labels on the closed disk. Uniform bounds through the next time order give convergence in $C^n$ in time at every fixed $n$. This proves the assertions on jets and justifies passing the uniform factorial-square bound to the limit.

For continuous curls, the transported curls on compact time intervals are uniformly equicontinuous by continuity of the inverse flow. Thus (6), with the supremum over the interval inside the limit, gives vanishing type. The restart is always at the **current position** of the particle.

### Polynomiality

The recursion also gives homogeneity and polynomial dependence of $P_n$ on finite-dimensional data spaces, of degree $n$. This passes from smooth to bounded by simultaneous approximation of the generators and finite interpolation. In particular $DP_n(w;x)[h]$ denotes the linear coefficient in $P_n(w+\alpha h;x)$ without assuming any norm differentiability of the solution map. These fixed-order facts are also in [Titov §1](https://github.com/OpenRSI-Foundation/physics-commons/issues/3364) and [our first paper](https://github.com/OpenRSI-Foundation/physics-commons/issues/3384).
