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
