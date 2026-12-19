# An endpoint question: one initial curl at one particle

In the unit disk $D$ consider real continuous initial vorticity $f$ with
$$
  \|f\|_\infty+\sup_{x\ne y\in\bar D}
   (1+\log(2/|x-y|))|f(x)-f(y)|\le1.
$$
Use the unique unforced bounded-curl solution of two-dimensional incompressible Euler with no normal velocity at the wall. Its velocity is $J\nabla\Delta_D^{-1}\omega$ with zero Dirichlet stream function and $J(x,y)=(-y,x)$. Write $X(t,x_*)$ for the path from $x_*=(1/2,1/4)$, $P_n=\partial_t^n X(0,x_*)/n!$ and $L_n=1+\lceil\log_2 n\rceil$. All unspecified logarithms are natural.

**Does there exist one such $f$ for which**
$$
                  \limsup_{n\to\infty}|P_n|^{1/n}/L_n>0\ ?
$$

A positive answer needs one field with a proof on infinitely many orders. A negative answer must give convergence to zero for every fixed admissible field. It need not be uniform in the field. A positive answer precludes time analyticity; a negative answer alone need not imply it.

### Why this scale

[Pages 23–28 of the paper](proof.pdf) give a finite universal upper bound on the limsup, and zero for the little class (the weighted differences converge uniformly to zero at small distances). With weight $(1+\log(2/r))^a$ we get analyticity if $a>1$, and both upper and attainable lower growth $n^{1-a}$ in the coefficient root for $0<a<1$. One can normalize any witness by a positive constant by homogeneity. The point mass at the specified label is permitted in the lower theorem. At $a=1$ the smoothing cost in that construction uses up the entire power gain. A single-scale lower test at neighboring exponents therefore does not pass to this limit.

[Finite-order test and limits](finite.md) · [Source discussion](context.md) · [Evidence](checks.md)
