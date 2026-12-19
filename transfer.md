# Extracting the plane coefficient

Assume (1). Consider one component of
$$
                  A(\lambda)=\lambda Y_n(0\text{ in space}).
$$
On the real interval $[-b/2,b/2]$ its absolute value is at most $M^n$ by (1), including zero by continuity. On $|\lambda|\le b$ use (4). Truncate its Taylor series in $\lambda$ at degree $D=\lceil C_1 n^2\rceil$ with $C_1$ large. By the geometric tail the resulting polynomial differs from $A$ by at most one on the real interval. Its derivative at zero agrees **exactly** with $A'(0)$.

For a polynomial bounded by $B$ on $[-1,1]$, all Chebyshev coefficients are bounded by $2B$ by cosine orthogonality. Since $|T_j'(0)|\le j$, the derivative at zero costs at most $D(D+1)B$. Rescaling the interval gives
$$
           |A'(0)|\le (2/b)D(D+1)(M^n+1).
$$
This is at most $C_2^n$. But $A'(0)$ is precisely the corresponding component of the order $n$ plane jet at the origin.

Consequently every smooth zero-integral plane vorticity of sup norm at most one supported compactly in a ball $B_R(z)$ has
$$
                      |P_n^{\rm plane}(f;z)|\le R C_3^n . \tag{6}
$$
Indeed spatial dilation by $R$ multiplies velocities and path displacements by $R$, preserves curl amplitude and leaves time unchanged. Translations are available now, on the plane. Uniformity over all profiles in (1) is essential for using (6) at later times with their changed vorticities.
