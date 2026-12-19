## 15. How to check a proposed counterexample

A negative answer requires **every** selected sum to lie strictly below $\lambda_k I$, on a single nonzero space. For a finite witness there is a rational number $a/b$ strictly between $M$ and $\lambda_k$ with $\mu_k(a/b)<0$: the largest root is simple and the polynomial is monic. Conversely the negative polynomial value suffices to put the separator strictly below the largest root.

The accompanying counterexample.py accepts a restricted exact representation. Specify a common positive integer denominator $D$, and every projection by a matrix of Gaussian integers divided by $D$. It tests Hermiticity and idempotence after clearing denominators, and checks completeness. Orthogonality then follows by sandwiching the sum of the other projections between a fixed projection. A sum of positive semidefinite matrices can vanish only when every summand is zero.

For each string form the realification of the integer Hermitian matrix
$$
 aD I - b\sum_i (D P_i).
$$
Realification of $U+iV$ has block rows $(U,-V),(V,U)$ and preserves the quadratic form on the real and imaginary parts of a vector. The program uses Sylvester's criterion. Fraction-free elimination with no pivot swaps computes the consecutive leading principal determinants as pivots (by the bordered-minor identity). A nonpositive pivot rejects, including a zero pivot. Thus an affirmative output would be a strict counterexample. The cost grows exponentially in $k$; this is not a search algorithm.

No positive witness is included. The supplied boundary.json is expected to be rejected. The separate controls.py tests eight incorrect cases, strictness at a singular boundary, 343 integer $2$-by-$2$ tests, and the direct-sum relabelling for a PVM with ranks $2,1,0$. A proof or an exact representation outside the supported class is equally relevant. There is no claim that failure of this checker proves the conjecture.
