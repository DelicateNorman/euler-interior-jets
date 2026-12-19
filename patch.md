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
