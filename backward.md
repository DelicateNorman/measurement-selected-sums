## 5. From spectral to algebraic

Assume (2). For $x>k$ attach to every partial selection the positive real function
$$
 F_J(x)=\det(xI-S_J)^{1/r}.
$$
There is no polynomial assumption on these roots. Fix an unused setting with projections $V_aV_a^*$, and write $F_{J,a}$ for the children, $C_a=V_a^*(xI-S_J)^{-1}V_a$. Each $I_r-C_a$ is positive definite by the Schur complement. The geometric-arithmetic mean inequality on its eigenvalues gives
$$
 \frac1n\sum_a F_{J,a}
 \le F_J\left(1-\frac1{nr}\sum_a\operatorname{Tr} C_a\right)
 =F_J-uF_J'. \tag{4}
$$
Equality holds just when every $C_a$ is scalar, not necessarily the same scalar a priori.

For differentiable $f$ such as $F_J$ or $\mu_j$ (polynomial growth here), we have
$$
 f(x)=n\int_x^\infty e^{-n(t-x)}(f(t)-u f'(t))\,dt
$$
by integration by parts. Thus if every child is at least $\mu_{j+1}$ on $(k,\infty)$, (4) implies $F_J\ge\mu_j$ there. By (2) this induction starts with equality at all leaves and gives lower bounds at every node.

At the empty selection $F_\varnothing=x^n=\mu_0$. Whenever $F_J=\mu_j$ identically, the right side of (4) equals $\mu_{j+1}$ and every child is at least that large. Thus every child is identically equal to $\mu_{j+1}$ and (4) is equality. Each $C_a$ is scalar; the individual determinant ratio gives $I-C_a=(1-g_j)I_r$. Propagating forward, in every choice of ordering, yields (3) and all marginal spectra. Section 3 gives (1).

This proof concerns equality to a whole characteristic polynomial. A bound on largest eigenvalues alone cannot be substituted at the leaves of this argument.
