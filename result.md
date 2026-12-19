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
