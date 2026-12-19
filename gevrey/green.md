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
