# Normalization of the response

Denote the complex observer coordinate by $z=X_1(t,x)+iX_2(t,x)$, its initial value by $z_0$. The observer path and its matrix in the response equation extend to a common small complex time disk uniformly on $K$. Near a circular wall arc subtract a radial particular solution of the local Poisson equation with zero boundary value, and reflect the harmonic remainder by inversion.

Put $Z=(1+i)s q,\ W=(1-i)s p$. These are the two source coordinates $X_1\pm iX_2$, continued separately. For the minus component $u_1-i u_2$ the disk kernel is $-i/(2\pi)$ times
$$
                    (z-Z)^{-1}+W/(1-zW)
$$
by the Dirichlet Green formula. Under the four reflections the arguments are $(Z,W),(-Z,-W)$ with plus signs, $(W,Z),(-W,-Z)$ with minus signs. Consequently
$$
 \mathcal L_-=\frac{-i}{2\pi}
 \left[\frac{2z}{z^2-Z^2}-\frac{2z}{z^2-W^2}
       +\frac{2zW^2}{1-z^2W^2}-\frac{2zZ^2}{1-z^2Z^2}\right].
$$
The quotient by $s^2$ is holomorphic, with value at $s=0$
$$
          c(z^{-3}-z)(q^2+p^2).
$$
The plus component behaves analogously by continuation from real coordinates. The coefficient $z_0^{-3}-z_0$ is separated from zero on $K$, including on the allowed wall arcs.

Define $Y=B(i\epsilon v,x,s\xi)/(\epsilon s^2)$ on the physical curve. The normalized equation
$$
           Y'=i\epsilon (\nabla u_*)(X(i\epsilon v,x))Y
                              +i\mathcal L/s^2,\qquad Y(0)=0
$$
gives a bounded holomorphic extension with independent parameters on a fixed small polydisk.
