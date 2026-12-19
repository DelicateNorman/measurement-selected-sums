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
