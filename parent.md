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
