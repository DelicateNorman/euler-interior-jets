# Why the same law works at each label

For $x\ne0$ and every large $j$, choose a covering set indexed by $l$ and an order $n$ as in (2). Keep variables $U=U_{j,l}$ and $V=V_{j,l,n}$. The coefficient of $U^{n-1}V$ in $P_n(f+\lambda G;x)$ is
$$
       \lambda^n 2^{-jn-n}DP_n(b_{j,l};x)[h_{j,l,n}].
$$
Indeed it has total degree $n$, so no frozen term or background can contribute. Its norm exceeds
$$
                    (|\lambda|\,2^{j-1})^n .
$$
This contradicts (5) for the good section with probability at least $\eta/2$, by taking $j$ large. No independence between the different success events is required. At $x=0$, extract the top power of $U_{j,0}$ at order $m_j$ instead. The lower bound becomes $(|\lambda|2^j)^{m_j}$ and one-variable interpolation suffices.

Thus at each fixed label the radius vanishes almost surely. The event is Borel jointly in the cube and label by continuity of every finite jet. Integrating against any fixed $\nu$, we obtain
$$
               f+\lambda G\in\mathcal A_\nu\quad\text{almost surely}.
$$
The null set of cube outcomes may depend on the background. Taking $f=0,\lambda=1$ gives a continuous zero-integral realization $g\in\mathcal A_\nu$. For **each** bounded $f$ and each label where $g$ has zero radius, a positive-length set of good parameters for $f+t g$ would give a common exponential bound on a positive-length bounded subset. After rescaling, the one-variable estimate on the highest powers would bound $P_n(g;x)$ exponentially, impossible. Fubini proves the claimed line property.
