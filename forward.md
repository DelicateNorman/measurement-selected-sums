## 4. From algebraic to spectral, at arbitrary order

Proceed by subset size starting at $S_\varnothing=0$. Suppose the determinant assertion holds for size $j$ and (3) holds for every smaller size. Take any fresh anchor for $S_J$, $|J|=j$.

The number of distinct eigenvalues of $S_J$ is at most $j+1$ by its determinant. Hence its resolvent at $x>k$ is a polynomial of degree at most $j$ in $S_J$, with coefficients depending only on $x,j,n$. This uses interpolation on **distinct** roots and Hermiticity, including at a multiple zero.

For $\ell\le j$, the sum of words of length $\ell$ with exact support $D\subseteq J$ is
$$
 \sum_{B\subseteq D}(-1)^{|D|-|B|} S_B^\ell
$$
with the convention $S_B^0=I$. For each proper support, compression by $V^*,V$ makes this a scalar depending only on $|D|,\ell$ by the smaller resolvent identities. When $j>0$, full support requires $\ell=j$ and is exactly the permutation sum of (1). For $j=0$ the assertion follows immediately. Thus all powers needed for interpolation compress to scalars independent of the chosen anchor outcome.

Sum the traces over the anchor outcomes. Completeness shows the resulting scalar for the resolvent is the normalized trace of $(xI-S_J)^{-1}$, hence is $g_j(x)$ by the logarithmic derivative. This proves (3) at size $j$. Appending that anchor, the determinant rule now yields
$$
 \mu_j(x)^r(1-g_j(x))^r=\mu_{j+1}(x)^r .
$$
This induction reaches all full sums, proving (2). It works also for $j\ge n$: in that case fewer powers suffice, so the full-support term need not be used at that step.
