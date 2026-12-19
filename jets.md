# Coarse complex control

We prove that the rescaled jets extend holomorphically to $|\lambda|<2b$, including the indicated plane values, with
$$
            \sup_{|\lambda|\le b}|Y_n(0\text{ in space})|
               \le \exp(C n^2). \tag{4}
$$
Fix a target order $N$ and use $p_j=4N/j$ for $1\le j\le N$. The norm at level $j$ is the sum of the $W^{1,p_j}(B_2)$ norm and the $C^1$ norm along the circle. These spaces with the trace condition are Banach spaces. Sup norms are controlled with one constant by embedding through $W^{1,4}$.

At each step, compute the full boundary coefficient by dividing the order $j-1$ term in (3) by $j$. The two arguments have constant terms $z,w$; every factor of a positive time order uses an earlier coefficient. One tangential derivative costs at most the number of factors plus one, using only the earlier circle traces. All integrations are bounded since $|f|\le1$. For (2), products are bounded by Hölder since $1/p_i+1/p_{j-i}=1/p_j$.

Use the normal part of the computed trace and (2) to reconstruct on the simply connected ball. The sole compatibility relation is equality of the integrals of divergence and outward flux. It holds identically by holomorphic continuation from real scales. The inverse is linear and bounded. The reconstructed trace equals the computed full trace by the same identity principle, first as Sobolev traces. Thus the pair is holomorphic also in the sum norm. Induction proves holomorphy. Uniqueness of reconstruction identifies the coefficients at zero with those of the plane, by the same recursion for smooth plane solutions.
