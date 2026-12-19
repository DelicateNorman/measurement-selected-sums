## 7. Trace reduction for the maximum

Assume $M\le\lambda_k$, and fix any $m=k-1$ settings with sum $B$. Put $z=\lambda_k-1$. Averaging the last choice gives $B+uI\le\lambda_k I$. In particular $\lambda_k I-B$ is invertible. Each last outcome $VV^*$ satisfies $B+VV^*\le\lambda_k I$, so
$$
 V^*(\lambda_k I-B)^{-1}V\le I_r .
$$
Summing traces over these outcomes gives
$$
 \operatorname{tr}(\lambda_k I-B)^{-1}\le1=g_m(\lambda_k). \tag{5}
$$
Under the strict hypothesis $M<\lambda_k$ the inequality is strict as well. We will reverse (5) on average. This is a scalar trace test on individual strings, distinct from the harmonic mean in [1, Lemma 11].

For any subset $J$ of size $j$ let $D_J[f]$ mean
$$
 \mathbb E\operatorname{tr} f(S_J-I)
    -\frac1n\sum_{\mu_j(x)=0} f(x-1)
$$
with multiplicities. For $j<n$, remove $n-j$ target zeros and use the shifted block Gram matrix $Y=T^*T-I$ in place of $S_J-I$, where $T$ concatenates the $j$ selected isometries. Its trace must still be divided by $nr$, not $jr$. Indeed $TT^*=S_J$ and their nonzero eigenvalues agree. For $j\ge n$ just use $Y=S_J-I$. Either way the remaining target locations are the roots of $q_j$, with $Y\ge-I$.

With $J$ of size $m$ the spectrum of $Y$ lies strictly below $z$. Define
$$
 H_m(y)=\frac{q_m(z)^2-q_m(y)^2}{z-y}.
$$
It is a monic polynomial of degree $2\min(m,n)-1$. The difference $q_m(z)^2/(z-y)-H_m(y)$ vanishes at the remaining targets and is nonnegative on the actual spectrum.
