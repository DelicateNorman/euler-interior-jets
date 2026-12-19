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
