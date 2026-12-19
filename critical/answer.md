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
