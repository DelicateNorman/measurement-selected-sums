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
