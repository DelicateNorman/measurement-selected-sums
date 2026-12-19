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
