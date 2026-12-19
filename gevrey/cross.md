# Two independent parameters

Use a near-diagonal source with initial coordinates $y=s\xi$, near $\xi=(1,1)$. Put
$$
 L=\log(1/s),\quad \epsilon=1/L,\quad t=i\epsilon v,
 \quad X(t,y)=s(aq+bp,bq+ap),
$$
where $a=(1+i)/2,\ b=(1-i)/2$. Initially $q=p=1$ for the diagonal. The determinant of the unscaled linear map is $i$. For the Dirichlet cross stream $\psi$ the transformed stream in unscaled variables $Q=sq,P=sp$ has mixed derivative $1/2$ from $\Delta\psi=1$ in this quadrant. After subtracting $QP/2$ the separated derivatives on the diagonal both equal
$$
 F(z)=\psi_1(z,z)-z/2=c z\log z+z H(z),
                        \qquad c=2/\pi ,
$$
with $H$ analytic at zero. Indeed $\Delta\psi_{12}=4\delta_0$ near zero, so $\psi_{12}-\pi^{-1}\log|x|^2$ is harmonic. On the positive diagonal $\psi_{11}=1/2$. Integrate $F'$ using the vanishing gradient at zero. These germ identities hold for nearby initial points as well.

The scaled ODE, with prime in $v$, is
$$
\begin{aligned}
 q'&=c p-\epsilon(c p\log p+p H(sp)+q/2),\\
 p'&=-c q+\epsilon(c q\log q+q H(sq)+p/2).
\end{aligned} \tag{8}
$$
Its right side now extends with $\epsilon,s$ **independent** near $(0,0)$. There is no $\log s$ left. Use the logarithms near one. A fixed small complex $v$ disk gives bounded, jointly holomorphic solutions for both parameters and for $\xi$ near $(1,1)$ by Picard iteration on a fixed smaller neighborhood.
