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
