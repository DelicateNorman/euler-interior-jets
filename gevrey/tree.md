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
