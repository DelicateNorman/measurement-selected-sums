# Selected sums of projectors and higher unbiasedness

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST) / Equal contributions / 19 December 2026 UTC

## 1. Question and results

Let $k,n\ge2$. Take $k$ projection-valued measures (PVMs) on a nonzero finite-dimensional complex space, each with $n$ labelled outcomes. At each setting the projections are orthogonal and sum to the identity. No common rank is assumed. For one outcome per setting write $S$ for the sum of the selected projections, and $M$ for the largest eigenvalue maximized over strings. Define
$$
 \mu_j(x)=\left(1-\frac1n\frac{d}{dx}\right)^j x^n,
 \qquad \lambda_j=\text{largest zero of }\mu_j .
$$
The question posed after Theorem 9 of Designolle and Farkas [1] is whether $M\ge\lambda_k$ always holds, beyond their rank-one and special arbitrary-rank cases.

**Theorem A.** The inequality holds, and equality is equivalent to algebraic $k$-fold unbiasedness, in each of these ranges:

* $k\le4$ with any $n$;
* $n\le3$ with any $k$;
* $k=5$ with $4\le n\le21$;
* $k=6$ with $n=4$.

The general inequality remains open here. Our proof uses a trace resolvent of one fewer setting, and comparison polynomials of degree at most seven.

**Theorem B.** At all $k,n$, algebraic and spectral $k$-fold unbiasedness are equivalent. Whenever they hold, the top spectral projections of the selected sums supply the joint measurement of [1, Theorem 8], and the generalized compatibility visibility of this tuple is $\lambda_k/k$.

We do not claim universal optimality of that visibility. For $k=4$, Theorems A and B give equivalent tests for the objects sought in [2], not a proof of their existence or nonexistence.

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

## 3. Anchored equations and resolvents

Use Definitions 1 and 2 of [1]. Let $P$ be a chosen projection at an anchor setting and let $A_i$ for $i\in J$ be chosen at the other $j$ settings. The algebraic requirement, for $j=k-1$ and all such choices and anchors, is
$$
 P\left(\sum_{\sigma} A_{\sigma(1)}\cdots A_{\sigma(j)}\right)P
       =j!u^j P , \tag{1}
$$
where the sum is over bijections from $[j]$ to $J$. Summing out any nonanchor setting deletes that letter, with $j$ possible positions. Thus (1) is hereditary. In particular $PQP=uP$ in distinct settings. Taking traces and reversing the roles gives equal ranks even if this was not assumed.

The spectral requirement is common rank $r$ and
$$
 \det(xI-S)=\mu_k(x)^r \tag{2}
$$
for every full selected sum. We will show that each property implies the following stronger description. For every subset $J$ of size $j$ and every selection from it the determinant is $\mu_j^r$, and for any fresh anchor $P=VV^*$, with $V$ an isometry from $\mathbb C^r$,
$$
 V^*(xI-S_J)^{-1}V=g_j(x)I_r . \tag{3}
$$
All resolvent identities may first be read at $x>k$ and then as rational identities. The determinant rule is
$$
 \det(xI-S_J-P)=\det(xI-S_J)
              \det(I_r-V^*(xI-S_J)^{-1}V).
$$
It follows by taking the two Schur complements of a block matrix with diagonal $xI-S_J,I_r$ and off-diagonal $V,V^*$.

If (3) holds for all these subsets, take its coefficients at infinity to obtain scalar compressions of powers, depending just on $j$ and the power. Inclusion-exclusion in the support of words then gives (1): in $S_J^j$ keep the words using every setting. The scalar is the same for every string, so averaging those words fixes it to $j!u^j$.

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

## 6. All conditional moments and the parent measurement

Suppose either condition of Theorem B holds. For $R=(xI-S_J)^{-1}$ and a fresh projection $P$ the inverse update using (3) is
$$
 (xI-S_J-P)^{-1}=R+\frac{R P R}{1-g_j(x)} .
$$
Average **only** over that last outcome to get $R-u R'/(1-g_j)$, since $R'=-R^2$. Keeping the first setting and its outcome $A$ fixed, append all other settings successively. Conditional mean resolvents stay in the span of $A$ and $I-A$, starting at $(x-1)^{-1}A+x^{-1}(I-A)$. The coefficients depend only on the parameters. This gives every conditional power by expansion at infinity and every spectral projection by residues.

Write $\Pi$ for the projection at the largest root $\lambda_k$ of a full sum. Each has rank $r$ by simplicity of that root. Starting the update instead with the chosen projection $A$ **last** shows that compression of the full resolvent to it is $g_{k-1}/(1-g_{k-1})$ times the identity. Thus $A\Pi A=c A$ with the same $c$ at every anchor. Summing traces over the $k$ selected projections gives $kcr=\operatorname{Tr}(S\Pi)=\lambda_k r$. Taking the trace of the conditional mean gives
$$
 \mathbb E[\Pi\mid A]
   =\frac{\lambda_k}{k}A+
     \frac{1-\lambda_k/k}{n-1}(I-A) .
$$
This is the criterion (17) of [1] in all orders. The effects $\Pi/n^{k-1}$ indexed by the strings sum to $I$ and give these marginals. Hence generalized visibility is at least $\lambda_k/k$. Conversely for any joint effects $G$ with marginals dominating $\eta A$, multiply each marginal inequality by $A$ and sum traces. Then $\eta k d\le\sum\operatorname{Tr}(S G)\le M d$ and $M=\lambda_k$ here. This proves Theorem B.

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

## 8. Pair excesses

By (5) we therefore have
$$
 0\ge q_m(z)^2 D_J[(z-y)^{-1}]
  =D_J[H_m]+\frac{1}{nr}\mathbb E\operatorname{Tr}\frac{q_m(Y)^2}{zI-Y}.
 \tag{6}
$$
Here the denominator denotes the commuting inverse. If $D_J[H_m]\ge0$, equality is forced throughout: $M=\lambda_k$, every $q_m(Y)$ is zero and every last compression in §7 is the identity. We will prove that sign and identify the equality cases.

For a pair $J$ use the shifted Gram representation also if $n=2$. Its eigenvalues are $\pm\sigma_i$, where $\sigma_i$ are the $r$ singular values of the overlap of the two isometries. The two target locations are $\pm\sqrt u$. The mean of $\sigma_i^2$ over strings and indices is $u$ by completeness. All odd discrepancies vanish and
$$
 D_J[y^4]=\frac{2}{n}\mathbb E(\sigma^2-u)^2,\qquad
 D_J[y^6]=\frac{2}{n}\mathbb E(\sigma^2-u)^2(\sigma^2+2u).
 \tag{7}
$$
These follow by subtracting the value and tangent line at $u$ from the square and cube of $\sigma^2$. A zero fourth discrepancy forces $PQP=uP$ for all choices, since all singular values must equal $\sqrt u$.

In a $k$-tuple with $M\le\lambda_k$ there is a useful improvement over $\sigma\le1$. Average over all settings outside the pair. The largest pair eigenvalue is $1+\max_i\sigma_i$, so
$$
 \sigma\le z-(k-2)u . \tag{8}
$$
We need this constraint for the five-setting comparison. It uses no commutativity within the chosen pair and no hypothesis of unbiasedness.

## 9. Deleting settings from low moments

For a polynomial $f$ put $\mathcal L f=f+u f'$. If $|J|=m\ge h\ge1$ and $\deg f\le2h+1$, then
$$
 D_J[f]=\sum_{i=0}^h(-1)^{h-i}\binom{m-i-1}{h-i}
  \sum_{\substack{B\subseteq J\\ |B|=i}}
        D_B[\mathcal L^{m-i}f] \tag{9}
$$
when $m>h$; for $m=h$ just use $D_J[f]$. Empty and singleton discrepancies are zero.

To see this, mark each selected projection with a variable $v_i$ and replace $S_J$ by $\sum v_i P_i$. Compare with the formal target polynomial
$$
 Q(x,v)=\prod_{i\in J}(1-u v_i\partial_x)x^n .
$$
Target moments in the shifted variable are the coefficients of $w^{-\ell-1}$ in $\partial_w\log Q(1+w,v)/n$, expanded at infinity. They have total degree at most $\ell$ in the markers. At all markers one they give exactly the target in §7.

Let $E_i$ retain only powers zero and one of $v_i$ (the other markers are untouched). With marker $i$ removed, its two retained terms on the actual side amount to changing $f$ to $f+u v_i f'$: one occurrence averages to $uI$ at any position. The same holds for the target. Indeed if $Q_0$ omits this marker, then
$$
 \partial_x\log(Q_0-u v_i Q_0')
  =\partial_x\log Q_0-u v_i\partial_x^2\log Q_0+O(v_i^2).
$$
The negative derivative of the series precisely differentiates the moment test polynomial.

Expand $\prod_i[E_i+(1-E_i)]$. At most $h$ markers can survive with degree at least two. Expanding those complementary factors again leaves the coefficient $\sum_{j=0}^{h-i}(-1)^j\binom{m-i}j$ for retaining $i$ unrestricted markers. This gives (9) at all markers one.

## 10. Cubic supports: four settings or three outcomes

For any number of settings the discrepancies through degree three vanish by §9 with $h=1$. If $\min(m,n)\le2$, this proves $D_J[H_m]=0$. For $m\ge3$, applying (9) with $h=2$ and then (7) yields
$$
 D_J[y^4]=\sum_{|B|=2}D_B[y^4],\qquad
 D_J[y^5]=5(m-2)u\, D_J[y^4],
$$
where subsets are of $J$. In the second identity use $\mathcal L^{m-2} y^5=y^5+5(m-2)u y^4+\cdots$.

Suppose now $\min(m,n)=3$. The target $q_m$ in §2 has degree three and sum of roots in the shifted variable $m-3$: the nonzero unshifted roots sum to $m$. Thus $H_m$ begins with
$$
 y^5+(z-2(m-3))y^4 .
$$
Consequently
$$
 D_J[H_m]=(z-2(m-3)+5(m-2)u)D_J[y^4].
$$
The coefficient is positive. For $m=3$ it is $z+5u$. For $n=3$ it is $z+(8-m)/3$, positive since $\lambda_{m+1}\ge(m+1)/3$ by the mean of the three roots.

This proves the bound for $k\le4$ or $n\le3$ without using the earlier arbitrary-rank triple theorem. We will handle the equality statement in §13. In the cubic case, vanishing forces every pair within $J$ to be mutually unbiased, since its fourth discrepancy vanishes. The same argument determines all configurations of four or more settings with three outcomes at equality: in fact none exist by [1, Theorem 5] and the hereditary conclusion of §13.

## 11. Quartic supports: five settings, and $(k,n)=(6,4)$

Here $m=4,n\ge4$ or $m=5,n=4$. Write $H=H_m$, of degree seven. From (9) with $h=3$,
$$
 D_J[H]=\sum_{|T|=3}D_T[\mathcal L^{m-3}H]
       -(m-3)\sum_{|B|=2}D_B[\mathcal L^{m-2}H].
$$
For any such triple use $q_3=y^3-3uy-2u^2$, and divide
$$
 \mathcal L^{m-3}H=q_3^2 R+F,\qquad \deg F\le5.
$$
By (9), $D_T[F]=\sum_{B\subset T,\ |B|=2}D_B[\mathcal L F]$. Every pair belongs to $m-2$ triples. Thus
$$
 D_J[H]=\sum_{|T|=3}D_T[q_3^2 R]+\sum_{|B|=2}D_B[G],
$$
$$
 G=\mathcal L^{m-2}H-(m-2)\mathcal L(q_3^2R).
$$
It suffices that $R\ge0$ on $[-1,\infty)$ for the first sum by the Gram trace formula. Write $g_i=[y^i]G$. Each pair term is
$$
 \frac{2}{n}\mathbb E(\sigma^2-u)^2
           [g_4+g_6(\sigma^2+2u)] ,
$$
by symmetry, (7) and the lower moment identities. The expectation includes the square bracket.

For $m=4$ we have $q_4=y^4-6uy^2-8u^2y+3u^2-6u^3$. Polynomial division gives
$$
\begin{aligned}
 R&=y+z+7u,\qquad g_6=-z-14u,\\
 g_4&=z^3+10uz^2+30u^2 z+16u^2 .
\end{aligned}
$$
Note the **negative** sixth coefficient. Replacing the pair overlap by an unrestricted value in this term can lose the bound.

## 12. Strict signs

At $m=4$ use (8), not just $\sigma\le1$. The two quantities to check are
$$
 z+7u-1,\qquad
 z^3+10uz^2+30u^2 z-12u^2-2uz-(14u+z)(z-3u)^2 .
$$
They bound $R$ and the square bracket of §11 from below. For every integer $4\le n\le21$ these lower bounds exceed $.019$ and $.10$, respectively. At $n=22$ the first expression is negative. This is only a failure of the sufficient sign test.

For $m=5,n=4$, $q_5=y^4-y^3-3y^2/2+y/4+7/32$. We have
$$
\begin{aligned}
 R&=y+z+3/2,\qquad g_6=-2z-13/2,\\
 g_4&=z^3+7z^2/4+5z/8+37/32 .
\end{aligned}
$$
The first lower bound is $z+1/2$. Using $\sigma\le1$ the second is
$$
 z^3+7z^2/4-19z/8-275/32 .
$$
Both exceed the same two margins.

For exact reproduction use signs.py. The shifted polynomial $q_k$ has the expansion
$$
 q_k(y)=\sum_{j=0}^{\min(k,n)}
  (-u)^j\binom kj n^{\underline j}(1+y)^{\min(k,n)-j}
$$
where the factorial is falling. Each displayed bracket $a,b$ for its largest root $z$ has width $10^{-7}$, $q_k(a)<0$ and every Taylor coefficient at $b$ positive, certifying both sides. In the tests substitute $a$ in all positive powers with positive coefficients and $b$ in the subtracted terms ($a>3u$ in the five-setting range). The second program division.py verifies both divisions symbolically and brackets independently using the differential recurrence and Sturm counts.

Hence (6) forces equality for any tuple with $M\le\lambda_k$ in these ranges. Strict signs also force every pair to be unbiased and $q_3(Y_T)=0$ on every triple Gram space.

## 13. Rigidity at the bound

Work in any range of Theorem A with $M\le\lambda_k$. Take every possible omitted setting in turn. By (6) the remaining $m$ settings have shifted spectrum supported on the prescribed roots after the zero adjustment. Their multiplicities are prescribed as well:

* With at most two distinct remaining roots use the dimension and trace, which are fixed for each selection.
* With three roots, every pair is unbiased by §10. Thus the second moment is also fixed for each selection.
* With four roots, every pair is unbiased by §§11–12. On each triple the cubic annihilation in §12 and the first three moments (orders $0,1,2$) give the exact triple spectrum by Vandermonde. Hence the triple is algebraic by Theorem B, and the third moment of the $m$-sum is fixed too.

In each case the needed moments are constant: repeated letters in words of length at most three reduce under the trace by idempotence and the pair identities when needed. Distinct-letter triples enter summed over permutations, so use the traced symmetrized triple identity. Their averages equal the target by §10, also after the zero adjustment. A Vandermonde system on distinct roots determines multiplicities. Thus each $m$-tuple has (2) with $k$ replaced by $m$.

For any last projection with isometry $V$ and any $m$-sum $B$, all proper subsets with this anchor are now known by Theorem B. Inclusion-exclusion as in §4 gives scalar universal compressions of $B^\ell$ for $\ell<m$. There are at most $m+1$ distinct eigenvalues of $B$. One additional scalar compression is available: $V^*(\lambda_k I-B)^{-1}V=I_r$ by equality in (5). If $m+1$ distinct eigenvalues occur, this function is independent of the powers of degree below $m$ on those nodes: multiplication by $\lambda_k-x$ would otherwise give a polynomial of degree at most $m$ with $m+1$ zeros and value 1 at $\lambda_k$ (using $1-(\lambda_k-x)p(x)$).

Thus all spectral projections compress to universal scalars, which are their normalized traces by completeness. The determinant rule yields (2), hence (1). Conversely (1) implies (2) and equality. The direct sum in §2 passes necessity back to arbitrary ranks.

## 14. Direct matrix and moment tests

We used the four-setting example from [1, Appendix C, Eq. (C3)] as a negative control. In the notation of its Eqs. (11)–(14) the first setting is the coordinate PVM, the other three are built from the same order-four real Hadamard with the tuples
$$
 (I,I,I,I),\quad (I,iX,-iY,iZ),\quad (I,-iY,iZ,iX),
$$
where $X,Y,Z$ are Pauli matrices. On the 96 pair strings and 256 triple strings, direct substitution checks every anchored identity, residual compressions of powers through four, the characteristic moments and that the conditional power sums lie in the required two-dimensional span. On the 256 full strings the fourth moment $\operatorname{Tr}S^4$ is 64 in 192 cases and 65 in 64 cases. Each fails order four, although the mean is exactly the target $257/4$. The two values are from [1] and the counts also appear in [2]; this is our own recomputation.

Five binary settings give a control with more settings than outcomes. We use the spectral PVMs of
$$
 X\otimes I,\quad Y\otimes I,\quad Z\otimes X,\quad
 Z\otimes Y,\quad Z\otimes Z.
$$
All 32 full strings pass the same tests. The calculations in frames.py use Hermitian matrix realification and integer products. Compression by a projection $A$ is tested as $A B^\ell A=\operatorname{tr}(B^\ell)A$ for the remaining sum $B$.

To test (9) away from equality, moments.py uses three-dimensional rational reflections with PVMs of unequal ranks (including zeros). It enumerates all outcomes for $(m,n)=(5,3),(4,5),(5,4),(4,7)$ and all subsets needed in the reductions, comparing to Newton sums from the shifted target. All four examples have strictly positive fourth excess. These checks are not used as assumptions in the proofs.

## 15. How to check a proposed counterexample

A negative answer requires **every** selected sum to lie strictly below $\lambda_k I$, on a single nonzero space. For a finite witness there is a rational number $a/b$ strictly between $M$ and $\lambda_k$ with $\mu_k(a/b)<0$: the largest root is simple and the polynomial is monic. Conversely the negative polynomial value suffices to put the separator strictly below the largest root.

The accompanying counterexample.py accepts a restricted exact representation. Specify a common positive integer denominator $D$, and every projection by a matrix of Gaussian integers divided by $D$. It tests Hermiticity and idempotence after clearing denominators, and checks completeness. Orthogonality then follows by sandwiching the sum of the other projections between a fixed projection. A sum of positive semidefinite matrices can vanish only when every summand is zero.

For each string form the realification of the integer Hermitian matrix
$$
 aD I - b\sum_i (D P_i).
$$
Realification of $U+iV$ has block rows $(U,-V),(V,U)$ and preserves the quadratic form on the real and imaginary parts of a vector. The program uses Sylvester's criterion. Fraction-free elimination with no pivot swaps computes the consecutive leading principal determinants as pivots (by the bordered-minor identity). A nonpositive pivot rejects, including a zero pivot. Thus an affirmative output would be a strict counterexample. The cost grows exponentially in $k$; this is not a search algorithm.

No positive witness is included. The supplied boundary.json is expected to be rejected. The separate controls.py tests eight incorrect cases, strictness at a singular boundary, 343 integer $2$-by-$2$ tests, and the direct-sum relabelling for a PVM with ranks $2,1,0$. A proof or an exact representation outside the supported class is equally relevant. There is no claim that failure of this checker proves the conjecture.

## 16. Sources and scope

[1] Sébastien Designolle and Máté Farkas, [*k-fold unbiased measurements and maximal incompatibility*](https://arxiv.org/pdf/2609.20728v1), arXiv:2609.20728v1, 17 September 2026. See Definitions 1–2, Theorems 3–5, 7–9, §V.A immediately after Theorem 9 (the open arbitrary-rank question), §VI (equivalence and the parent problem) and Appendices A–E. The polynomial, its elementary root recursion, the low-order results, maximal-eigenspace criterion and examples belong to that work.

[2] Huai-Ming Yu, [Physics Commons #3537](https://github.com/OpenRSI-Foundation/physics-commons/issues/3537), [restricted extension obstruction](https://github.com/hmyuuu/OP/blob/ab3c43e0d453f5f3c39448506868776a531a3608/research/OP-0002-fourfold-unbiased-measurements/pilot.md). This was the route to [1]. It asks whether an algebraic fourfold example with more than two outcomes exists. Theorem A here tests every PVM, with no unbiasedness hypothesis. For $k=4$, equality for some nonbinary tuple would answer [2] affirmatively, but our bound does not assert attainment. The proposal's obstruction for one four-outcome construction is not a premise.

[3] M. Farkas, J. Kaniewski and A. Nayak, [*Mutually Unbiased Measurements, Hadamard Matrices, and Superdense Coding*](https://arxiv.org/pdf/2204.11886v2), Definition 2.2 and Theorem 2.16. The pairwise compression relations alone allow arbitrarily many settings. No such conclusion at higher order is used.

[4] D. Ganz, [*Sharp universal incompatibility of three four-outcome quantum measurements*](https://hexagonmath.org/pdf/2612.00398v1), Hexagon 2612.00398v1, December 2026, §1. Scope check only. That manuscript addresses the universal visibility for three four-outcome measurements, different from a selected-sum inequality in arbitrary parameters. We do not rely on its claimed result.

The new claims for review are the extensions in Theorems A and B and their proofs. We do not settle the general bound or Conjecture 10 in [1].
