# The exit still forces a singularity

For real $\tau,Q,P$ the transformed correction is real: conjugation swaps $x,y$ and sends $i\tau$ to $-i\tau$. Its mixed derivative is zero, so its two derivatives are real analytic functions $A(\tau,P),B(\tau,Q)$ bounded by $C|P|,C|Q|$, respectively. The germ thus continues in the small positive square by
$$
\begin{aligned}
 Q'&=-F(P)-Q/2-A(\tau,P),\\
 P'&= F(Q)+P/2+B(\tau,Q).
\end{aligned}
$$
In particular this continuation needs no global complex extension of the static stream across its axes.

Set $(Q,P)=R(\cos\theta,\sin\theta)$. Uniformly up to first exit for small $\tau$,
$$
           (\log R)'=O(1),\qquad \theta'=c\log R+O(1).
$$
Indeed the radial logarithms give $c\cos\theta\sin\theta\log(\cot\theta)$; the angular errors use bounded $v^2\log v$ for $0<v\le1$. Both corrections contribute bounded terms. Thus $R$ stays comparable to $s$ and the angle decreases from $\pi/4$ to zero by time $O(1/|\log s|)$, well within the common time disk for small $s$.

At this exit $Q\to q>0$ and $P'\to F(q)+B(\tau_e,q)<0$ because $q$ is small. Now
$$
        Q''=-F'(P)P'-Q'/2-A_\tau-A_P P'
$$
diverges to $-\infty$. But the limiting paths have a common bounded holomorphic time disk by (6). Their real germs near zero solve this system after the substitution, hence agree up to exit by uniqueness of analytic continuation. The divergent derivative is impossible. This disproves (1) and completes the proof.
