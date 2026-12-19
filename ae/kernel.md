# Does the observer see the exit?

Let $z=X_1(t,x)+iX_2(t,x)$ denote the observer coordinate, and $Z,W$ the two source coordinates $X_1(t,y)\pm iX_2(t,y)$. Here subscripts denote components. At complex times all are separately continued, so $W$ need not be the conjugate of $Z$.

For the complex velocity component $u_1-i u_2$, the kernel is
$$
 \frac{-i}{2\pi}\left(\frac1{z-Z}+\frac{W}{1-zW}\right),
$$
by differentiating the Dirichlet Green function $(2\pi)^{-1}\log|(z-Z)/(1-z\bar Z)|$ on real coordinates. The four reflected pairs are $(Z,W),(-Z,-W)$ with plus signs, and $(W,Z),(-W,-Z)$ with minus signs. Omitting $-i/(2\pi)$, the signed sum becomes
$$
 \Lambda=
 \frac{2z}{z^2-Z^2}-\frac{2z}{z^2-W^2}
 +\frac{2z W^2}{1-z^2 W^2}-\frac{2z Z^2}{1-z^2 Z^2}.
$$
For the diagonal source on the imaginary segment, $Z=(1+i)Q,\ W=(1-i)P$. In particular at exit $W=0$ and $Z\ne0$. The key derivative is
$$
 \partial_Z\Lambda
  =4zZ\frac{(1-z^4)(1-Z^4)}
                 {(z^2-Z^2)^2(1-z^2 Z^2)^2}.
$$
At time zero the observer coordinate on $K_0$ stays uniformly away from zero and the fourth roots of unity. This persists at small complex times. The source is $O(s)$ up to exit, so all denominators stay separated from zero and this derivative is nonzero at exit. This is where the wall image term matters.
