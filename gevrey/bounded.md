# Positive type from bounded data

Choose disjoint infinite sets $I_k$ of odd orders, all large enough for their respective tests. This is possible by assigning the odd orders in an infinite schedule visiting every $k$ infinitely often, discarding finite prefixes per set. Write $h_{k,l,n,j}$ for the node tests. With all indicated coordinates independent, set
$$
 G=\sum_{l=1}^2 U_l w_l+
 \sum_{k,l}\sum_{n\in I_k}\sum_{j=0}^n 2^{-n} V_{k,l,n,j}h_{k,l,n,j}.
$$
The sum converges uniformly since $\sum_n (n+1)2^{-n}<\infty$. Its integral is zero.

Fix $x\ne0$, and a set $K_{k,l}$ containing it. Suppose $T(G;x)=0$ with probability $\eta>0$. For every $\delta_0>0$ some closed event
$$
              |P_n(G;x)|\le(\delta_0 n)^n
                              \quad\text{for all } n\ge n_0
$$
has probability at least $\eta/2$. At each sufficiently large $n\in I_k$ choose a successful node. The corresponding mixed coefficient has norm at least $(\alpha_k n/2)^n$. The extraction bound gives at most $(256e^2\delta_0 n/\eta^2)^n$, impossible for $\delta_0$ small enough. Thus positive type holds almost surely at each fixed noncentral observer.

The event is Borel jointly in cube and label by finite-order continuity. Fubini gives one realization $g$ with positive type for $\nu$-almost all labels. For any bounded $f$, at each such label the polynomial $P_n(f+t g;x)$ has highest coefficient $P_n(g;x)$. The same argument in one variable precludes zero type on any set of positive parameter length, first restricting to a bounded interval and rescaling. Fubini gives the claimed line assertion.
