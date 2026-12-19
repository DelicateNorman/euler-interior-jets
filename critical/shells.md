# Input annuli and strain

Fix $a\in D$. Use ordinary area for integrals with the disk kernel $K$. For vectors $v$ write $v^\pm=v_1\pm i v_2$. With $z=x^+$ and $Z=y^+$ the stream Green function is $(\log|z-Z|-\log|1-z y^-|)/(2\pi)$, so
$$
 K^-(x,y)=\frac{-i}{2\pi}
        \left(\frac1{z-Z}+\frac{y^-}{1-z y^-}\right). \tag{3}
$$
Conjugate for $K^+$ on real points, then continue the two components rationally, treating plus and minus separately.

Choose $0\le\phi\le1$ smooth with compact support in $(1,2)$ and positive integral. In polar coordinates $(r,\theta)$ about $a$, set
$$
 F=\sum_{j=m}^n\Omega(e^{-j})\phi(e^jr)\cos(2\theta),
 \qquad R=e^{-n}.
$$
Take $m$ large enough for all supports to lie in a fixed compact subdisk about $a$. The shells are disjoint, at distance at least $R$ from $a$. Thus $\|F\|_\infty\le1$ and $\|F\|_{C^1}\le C/R$. Let
$$
 \beta=\partial_{\bar z} u^+(0,a),\qquad
       \partial_{\bar z}=(\partial_1+i\partial_2)/2 .
$$
Differentiating the conjugate of (3) gives
$$
 \beta=-\frac i2\left(\int_1^2\phi(s)\frac{ds}s\right)
                 \sum_{j=m}^n\Omega(e^{-j})+O_a(1). \tag{4}
$$
Indeed the direct derivative uses $-r^{-2} e^{2i\theta}$, with angular integral $-\pi$ after removing $r^{-2}$. The wall part has bounded derivative on this compact set. Constants below may depend on $a,\phi$, not on $m,n$.
