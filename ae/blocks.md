# One random perturbation

Choose compact sets of noncentral labels exhausting the closed disk minus the center, for instance $K_j=\{1/j\le|x|\le1\}$, $j\ge1$. Cover each $K_j$ by two compact sets each avoiding the axes of its own cross: take the original axes and their rotation through $\pi/4$, and require distance at least $1/(4j)$ from both lines of one pair. This works since $\sin(\pi/8)>1/4$. By rotational covariance apply (2) on each set with $H_j=4^j$, obtaining $b_{j,l}$ and $h_{j,l,n}$ for $l=1,2$ and $1\le n\le N_{j,l}$.

At the center we use only the failure of bound (1) of [#3384, pp. 2 and 5–16](https://github.com/DelicateNorman/euler-interior-jets/blob/8971e9061112c1be6653cc6ab75b6a564891dbb8/proof.pdf). For each $j$ choose a smooth zero-integral $b_{j,0}$ of sup norm at most one and an order $m_j$ with
$$
                 |P_{m_j}(b_{j,0};0)|> H_j^{m_j}.
$$
One may omit the center and this input for label laws without a central atom.

Take independent uniform random variables $U,V$ on $[-1,1]$, one per indicated index. Form
$$
 G=\sum_{j\ge1}2^{-j}\left(
   \sum_{l=0}^2 U_{j,l} b_{j,l}
   +\sum_{l=1}^2\sum_{n=1}^{N_{j,l}}2^{-n}V_{j,l,n}h_{j,l,n}
                   \right).
$$
This converges uniformly for every choice. Its values form a compact subset of the continuous zero-integral functions by continuity on the product cube. The law is independent of the observer and of any background.
