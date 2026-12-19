# Independent checks and limits

[Paper](proof.pdf) · [Combined source](submission/proof.md) · [Recorded outputs](check_output.txt) · [Research log](log.md)

From this directory in the complete checkout, with Python 3.12.3, SymPy 1.14.0 and python-flint 0.9.0, without optimization flags:

~~~sh
python3 -B submission/angular.py
python3 -B submission/disk.py
python3 -B submission/compare.py
python3 -B submission/nodes.py
~~~

### Extreme-frequency identity, p. 9

[Cartesian test](submission/angular.py). Instead of expanding a complex reciprocal, set $e=(x,y)$ on the unit circle. For a polynomial area-preserving matrix path $M(0)=I$ solve the regularized limiting equation after multiplication by $2\pi$:
$$
 V'=M'M^{-1}V-JMe/|Me|^2,\qquad V(0)=0.
$$
Integrate each polynomial against $T_{2n-1}(x)$ by even monomial moments, with normalized factor $1/\pi$. The minus component must be $i(-\beta)^{n-1}/n$. Four paths through orders 12, 10, 9 and 8 include nonzero complex strain, a rotated basis, zero initial strain with nontrivial later deformation, and identity. Checked absence of the next mode and rejection of sign and factor changes. The matrices test the algebra, not a claim that all such paths arise in a vorticity-free Euler region.

### A second calculation including active feedback

[Transport recurrence](submission/disk.py). In the whole disk at the center, start with $F=x^2-y^2$ and
$$
        h=\operatorname{Re}(x+iy)^{2n-1}(1-x^2-y^2)^q,
$$
where the real part is taken after raising the complex coordinate to the indicated power. This is a **different, polynomial test case**: there is no open hole, and the radial profile is neither a narrow annulus nor the final datum of the theorem. The center is fixed in the unperturbed flow by half-turn symmetry. The strain is $-i/6$.

Use $z=x+iy,w=x-iy$ and formal time $s=it$. For each monomial $z^a w^b$ of curl the stream is
$$
 \frac{z^{a+1}w^{b+1}-z^{a-l}w^{b-l}}{4(a+1)(b+1)},
                 \qquad l=\min(a,b).
$$
Check its Laplacian and wall trace at every step. In this time variable both velocity components $(2\partial_w\psi,-2\partial_z\psi)$ are rational polynomials. The test recursively differentiates the **Eulerian** transport equation and its variation, including advection of the background by the velocity variation. It then solves the observer equation using the time-dependent velocity gradients at the origin. After division by $i^n$ the local reference in (7) integrated against this profile is
$$
 \frac{1}{2n\,6^{n-1}}\int_0^1 r^{2n-1}(1-r^2)^q\,dr
         =\frac{1}{4n^2\,6^{n-1}\binom{q+n}{n}} .
$$
The exact ratios of full to reference responses were tested for $1\le n\le 5$ and $q=0,8,32,128,512$. The last five ratios at $q=512$ exceed $0.96$. The printed decimals are for readability only. At $n=2,q=0$ the full answer is exactly **zero** while the local term is nonzero. One cannot infer a finite-scale lower bound just by keeping the leading singularity.

[Independent comparison](submission/compare.py). Instead use the earlier Cartesian [div-curl reconstruction](../gevrey/submission/finite.py) on $F+\lambda h$ with rational $\lambda$. Centered differences extract the linear coefficient up to degree two; two step sizes eliminate degree three as well. The nine ratios for $1\le n\le3$, $0\le q\le2$ agree exactly, including the zero. No limit in $q$ for these test polynomials is used as a lemma.

### Interpolation, modulus, quantifiers

[Radial tests](submission/nodes.py). At seven orders through 64 verify the degree-$n$ extrapolation weights by moments and an independent residue expression for a rational tail. Changing the middle sign breaks the constant identity, and degree $n+1$ does not vanish. The paper pays for the actual analytic tail on $|r|=e^{-n}/16$, using time radius $c e^{-4n}$, and extrapolates from tests at radii between $e^{-12n}$ and $4e^{-12n}$. The exponent $4-11=-7$ leaves room for fixed exponential losses. With depth $n$ instead of $12n$ this estimate would not suffice.

The same script checks the dyadic shift count in the modulus envelope on 22,192 step/shift cases, including shifts larger than the whole summation interval, and the base-two ceiling near powers of two. In the proof, the dyadic factor $2^{1/4}$ is strictly below the reciprocal kernel decay factor 2. At the restart the modulus is **composed** with a Hölder bound; no invariance of a general modulus under that composition is presumed.

A converging sequence of optimized finite tests alone would not imply the assertion. Disjoint shells give one uniform norm budget. For each order, only the two scalar variables of that block are unfrozen. Homogeneity prevents all other blocks from changing the coefficient of total degree $n$ in those two variables. A positive probability of zero limsup would give a common eventual small bound on a closed event of positive mass, contradicting the coefficient estimate. The proof permits different subsequences and constants for different labels; countable intersection is essential to this particular conclusion.

These are finite checks and a written proof, not a formal verification or an intake decision.
