# A coefficient that cannot cancel

Set $\xi=(1,1)$, $s=0$. At $\epsilon=0$, $q_0=\cos(cv)+\sin(cv)$ and $p_0=\cos(cv)-\sin(cv)$. Write $R=q^2+p^2$ and $R_1=\partial_\epsilon R|_0$. Then $R_0=2$, and (8) gives, with $u=2cv$,
$$
 R_1'=2c\cos u\,\operatorname{atanh}(\sin u)-2\sin u . \tag{9}
$$
The two $H(0)$ terms cancel and $\log(q_0/p_0)=\operatorname{atanh}(\sin u)$.

Put $A(u)=\cos u\,\operatorname{atanh}(\sin u)$. Differentiation gives $A''+A=-\tan u$. For $a_0=\pi/2$ the function $A$ is continuous on the closed disk of radius $a_0$: its only singular candidates there are $\pm a_0$ and the zero of the cosine multiplies a logarithm. Hence $[u^k]A=o(a_0^{-k})$ by Fourier coefficient decay. Subtracting the two nearest simple poles of the tangent gives, for odd $k$,
$$
 [u^k]\tan u=2a_0^{-k-1}+O(\pi^{-k}).
$$
It follows that $[u^{k+2}]A\sim-2a_0^{-k-1}/((k+1)(k+2))$ along odd $k$.

For $a_n(\epsilon,s;x)=[v^n]Y_-$, $n>2$, we have
$$
 \partial_\epsilon a_n(0,0;x)=
 ic(z_0^{-3}-z_0)\frac{[v^{n-2}]R_1'}{n(n-1)} .
$$
Indeed the unperturbed $Y$ is linear in $v$ and differentiating the observer coordinate supplies only a linear term in $Y'$. Thus for all sufficiently large odd $n$, uniformly on $K$, the absolute derivative is at least $d^n$ for some $d>0$.
