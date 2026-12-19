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
