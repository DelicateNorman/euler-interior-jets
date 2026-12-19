# Imaginary time in a quadrant

By the reflection identities, $h$ is odd in each spatial coordinate and $h(t,y,x)=h(-t,x,y)$. Its spatial gradient vanishes at zero for all small complex times.

Start at $(s,s)$ for small $s>0$. Use the imaginary-time change of [Latocca–Zodji §7](https://arxiv.org/abs/2612.23978v1):
$$
 t=i\tau,\qquad
 x=\alpha Q+\beta P,\quad y=\beta Q+\alpha P,\qquad
 \alpha=(1+i)/2,\quad\beta=(1-i)/2 .
$$
Write $H=\psi_*(x,y)+h(i\tau,x,y)$ as a germ. The substitution has determinant $i$, so $Q'=-H_P,\ P'=H_Q$, with prime in $\tau$, initially $Q=P=s$. Its mixed spatial derivative is $H_{QP}=1/2$: the two pure derivatives of the stream enter with weight $1/2$ each, and the mixed one cancels.

For the static part, subtract $QP/2$ and evaluate the separated derivatives on the diagonal. Both are given by
$$
                 F(z)=(\psi_*)_x(z,z)-z/2 .
$$
In distributions near zero $(\psi_*)_{xy}=\pi^{-1}\log(x^2+y^2)+\text{harmonic}$, since applying $\Delta$ gives $4\delta_0$ on both sides for the singular parts. On the positive diagonal $(\psi_*)_{xx}=1/2$ by symmetry. With $c=2/\pi$ we have
$$
       F'(z)=c\log z+O(1),\qquad F(z)=cz\log z+O(z)
$$
as $z\downarrow0$, using the vanishing gradient at zero. This real analytic $F$ on the positive interval continues the separated germ.
