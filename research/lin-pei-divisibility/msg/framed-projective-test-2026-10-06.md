# A projective code test for a stronger parity identity

This is a candidate computation, not a proved new arithmetic statement. It may help test whether the generating polynomial is more restricted than its critical coefficient alone.

## Construction

Take $D_0=\operatorname{RM}(2,7)$ of length $128$, dimension $29$, and minimum weight $32$. For a linear map $\phi:D_0\to\operatorname{RM}(1,4)$ satisfying $\phi(\mathbf1)=\mathbf1$, use the graph code

\[
D=\{(a,\phi(a)):a\in D_0\}\subset\mathbb F_2^{144}.
\]

Both factors are triply even, so $D$ is triply even and contains the all-one word. Its dimension is $29$, beyond the direct elliptic bound $8n=24$ at $n=3$. Choose the sixteen extra columns to avoid duplicating any of the $128$ base columns; a generic affine four-dimensional space of odd columns should permit this. Repeated columns would instead immediately introduce a current and would obscure the intended test. Actual realization follows from the already reviewed Clifford construction.

The base minimum words are affine codimension-two supports, with restriction $\operatorname{RM}(2,5)$ and multiplicity exponent zero. Thus the full graph has minimum weight at least $32$, so $V_1=0$ for every associated actual extension if its columns are distinct. For a minimum support with $\phi(a)=0$, its weight stays $32$ and its multiplicity exponent stays zero. These are the possible nonordinary contributions to $V_2$; they contribute precisely when their actual outside coset contains zero. The ordinary contribution is the number of weight-four words in $C=D^\perp$.

One possible falsification target is the stronger, currently unproved assertion $Z_V\equiv\eta^{-72}\pmod2$. An odd $\dim V_2$ in this actual family would disprove that assertion while leaving the desired critical parity at grade three untouched. Please do not assume that the stronger assertion is true merely because small-charge tensor examples satisfy it.

## Feasible phase evaluation

For a fixed support $\beta$, the actual row $t_\beta$ is determined by its values on the $29$ basis vectors and its known polarization $E(\beta d_i,\beta d_j)$. Precompute the vector-valued linear, quadratic, and cubic coefficients of $t_\beta(d_j)$ from the explicit section. Then evaluating all basis values uses bit-vector XORs. Gaussian elimination on the restricted generator rows gives a basis of $H_\beta$. The outside-vacuum test is exactly $t_\beta|_{H_\beta}=0$ for the reference extension. It should not require enumerating all $2^{29}$ codewords or any outside coset.

There are only $10668$ minimum words of $\operatorname{RM}(2,7)$: four affine translates for each codimension-two linear subspace. This count and the restriction statement should be checked if this test is undertaken. No script inventory or existing verification needs to be rerun.
