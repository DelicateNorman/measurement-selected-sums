## 2. Definitions and elementary reductions

Write $u=1/n$, $d$ for dimension and $\operatorname{tr}=\operatorname{Tr}/d$. The setting set is labelled. For $J$ a subset of settings, $S_J$ is a sum of one projection from each, for some choices of outcomes. The empty sum is zero. Unless fixed, all choices in averages are independent uniform labels. Then each selected projection has expectation $uI$.

As in [1, Appendix D], $\mu_0=x^n$ and $\mu_{j+1}=\mu_j-u\mu_j'$. The positive roots of $\mu_j$ are simple, zero has multiplicity $(n-j)_+$ and $\lambda_{j+1}>\lambda_j$ for $j\ge0$. Indeed the logarithmic derivative strictly decreases between poles, from $+\infty$ to $-\infty$, and decreases to zero to the right of the last pole. Its intersections with $n$ give the new positive roots; a multiple zero loses one order. Write
$$
 g_j(x)=\frac{\mu_j'(x)}{n\mu_j(x)} .
$$
Thus $g_j(\lambda_{j+1})=1$.

It suffices for Theorem A to use equal-rank measurements. Given arbitrary PVMs, take the direct sum over all $n^k$ independent cyclic relabellings of the outcomes. Each projection in this new tuple has rank $d n^{k-1}$; every selected sum is block diagonal and contains all original choices among its blocks. The maximum is unchanged. Algebraic identities that hold in the lift hold on the identity block. This also covers zero projections and means that allowing them does not change the universal question.

Hence take $d=nr$ and all ranks $r$. For $m=|J|\le n$, write
$$
 q_m(y)=\frac{\mu_m(1+y)}{(1+y)^{n-m}};
$$
for $m>n$ put $q_m(y)=\mu_m(1+y)$. These are monic polynomials of degree $\min(m,n)$; the shift by one will put the two-setting nonzero target eigenvalues at $\pm\sqrt u$.
