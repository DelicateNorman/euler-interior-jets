# Proof of the local estimates

Use the bi-Lipschitz map from $[-1,1]^2$ onto the closed disk given by $u\mapsto u\|u\|_\infty/|u|$ and zero at zero. It and its inverse have bounded Lipschitz angular factors in polar coordinates. On the square use the pulled area measure, comparable to Lebesgue measure.

Inside any square $Q$ subdivide dyadically and put $F^\#=\sup_{R\ni x}o_1(F;R)$ for the corresponding local averages. Then for $a\ge2$,
$$
               m_a(F-\langle F\rangle_Q;Q)
                  \le Ca\,m_a(F^\#;Q). \tag{3}
$$
Here $F$ is the pulled scalar. Starting at $Q$, in each selected $R$ take the maximal dyadic descendants where the average of $|F-\langle F\rangle_R|$ exceeds twice its mean on $R$. They cover at most half the measure. Their mean jumps from $R$ are at most $C o_1(F;R)$ by the parent test and bounded parent-to-child ratio. Telescoping and differentiation bound the absolute difference pointwise almost everywhere by $C\sum_R o_1(F;R)\mathbf1_R$ over the selected squares.

Pair with $|g|$. Replace each integral of $|g|$ on $R$ by at most twice the integral of its dyadic maximal function on the portion left over. Those portions are disjoint, and $F^\#\ge o_1(F;R)$ there. Hölder and the dyadic maximal bound at $a'=a/(a-1)$ give (3): the latter norm is at most $a$, by integrating the maximal-cube inequality
$$
      t\,|\{M_d g>t\}|\le\int_{\{M_d g>t\}} |g|.
$$
All averages here use the same pulled measure.
