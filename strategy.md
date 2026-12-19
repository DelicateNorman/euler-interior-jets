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
