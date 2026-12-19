# The observer equation

Let $G$ consist of the four diagonal sign matrices, $D_+$ the first quadrant of $D$. For $y\in D_+$ with $Ry\ne x$ for all $R\in G$ put
$$
 \mathcal L(t,x,y)=\sum_{R\in G}(\det R)
                  K(X(t,x),R X(t,y)).
$$
Here $X(t,Ry)=R X(t,y)$. Define the vector response by its analytic germ
$$
 \partial_t B=(\nabla u_*)(X(t,x))B+\mathcal L(t,x,y),
 \qquad B(0,x,y)=0.
$$
For $B_n=[t^n]B$ one has exactly
$$
          DP_n(w;x)[h]=\int_{D_+}B_n(x,y)h(y)\,dy . \tag{1}
$$
Indeed take any finite number of time coefficients of the previous equation for $X^\epsilon$ and only then extract the coefficient linear in $\epsilon$. In the kernel term the prefactor already supplies that power, so both paths there are the unperturbed ones. Differentiation of the static term gives the displayed matrix. Separation and uniform fixed-order bounds justify integration and the resulting recursion proves (1). No point vortex dynamics are invoked.

Fix for now any compact observer set $K_0\subset\bar D$ avoiding the two axes. Its static paths and their coefficient matrices have a common bounded holomorphic time disk by the analytic ODE on neighborhoods of this compact set. We will prove
$$
 \forall H>0\quad \exists\,b,h_1,\ldots,h_N
 \quad \forall x\in K_0\quad \exists n\le N:
 \quad |DP_n(b;x)[h_n]|>H^n , \tag{2}
$$
where $b,h_j$ are smooth curls of integral zero and sup norm at most one. Both the finite list and $N$ may depend on $K_0,H$.
