# Eight-dimensional extraspecial physical whole-file review

**Verdict: PASS; no mathematical correction required.** Lacia read the entire saved [combined physical gate](fusion-extraspecial-eight-physical-gate-2026-10-06.md), including the actual extension, every discrete-torsion choice, the uniform anticommuting-pair chart, the exact centralizer operator and scalar, and the current algebra and level. All claims hold for every positive even $n$.

This review retains the frozen first gate as input. It does not investigate a conformal frame, a spectral comparison, or the traces for independent pairs with commuting lifts.

## Actual extension for every choice

The fixed-point argument applies without any rank-two restriction. The seed is a strongly rational holomorphic positive-definite lattice VOA, and $A=C_2^6$ is solvable, so the stated fixed-point theorem supplies a strongly rational $U=V^A$. Its weight-zero space is the single inherited vacuum line.

The chosen full anomaly trivialization identifies the actual category with the untwisted double. There are exactly $64^2=4096$ invertible simple $U$-modules, each occurring once in the restriction of its unique twisted seed module. Their positivity is complete: one vacuum, $63$ nontrivial untwisted summands of weight at least one, $28\cdot64$ summands bounded below by $3n/4$, and $35\cdot64$ bounded below by $3n/2$. Since $n\ge2$, every nonvacuum simple is positive.

The positivity-dependent self-braiding calculation therefore gives the actual conformal twist $\chi(v)$. It proves integral grading of the magnetic subgroup before the extension theorem is applied. The subgroup has order $64$ and equals its orthogonal complement, so the cited positive simple-current theorem gives the actual strongly rational holomorphic extension with central charge $24n$. This is the primary-source construction verified independently in the [rank-six extension report](walsh-review-extraspecial-eight-extension-2026-10-06.md).

The discrete-torsion claim is also complete. Coherent trivializations modulo gauge form a torsor for $H^2(A,U(1))=(C_2)^{15}$. If the associator is first expressed with $\mathbb C^\times$ coefficients, the same statement follows because logarithm identifies the positive-real coefficient factor with $\mathbb R$, whose positive-degree finite-group cohomology vanishes by averaging. The commutator of a two-cocycle is an alternating sign-valued bicharacter, and every such bicharacter is realized by a triangular binary cocycle. A symmetric cocycle splits as an abelian extension by a divisible group, proving the kernel statement.

For each class the magnetic graph $H_c=\{(v,b_c(v,-))\}$ is a subgroup, is isotropic, and has order $64$. Nondegeneracy of the ambient group of order $4096$ makes $H_c^\perp=H_c$. Thus the theorem applies to every one of these graphs. The main note correctly states existence for all $2^{15}$ choices without counting distinct resulting VOA isomorphism classes or identifying their characters.

## Actual pair chart and operator

The uniform chart covers every $B(v,w)=1$ pair directly. If $P$ has eigenspaces for $\lambda,-\lambda$, then $Q$ exchanges them by anticommutation. For an orthonormal basis $f_j$ in the first, the vectors $Qf_j$ are an orthonormal basis in the second. In these pairs the matrix of $Q$ is exactly

\[
\begin{pmatrix}0&(-1)^{q(w)}\\1&0\end{pmatrix}.
\]

The proposed scalar determinant correction of the basis change leaves these matrices unchanged and places the conjugacy in $SU(N)$, so it transports the actual canonical Spin action. The quarter chart has an already traceless path. The half-turn chart has determinant winding $6n$, giving no central Spin correction. Thus the main note's source shifts are exactly the two frozen canonical shifts, not independently chosen cyclic signs.

The insertion has the pair-swap Cartan action for either $q(w)$. Its signed matrix and Spin branch remain in the actual coefficients $\eta_H(\mu)$. Its square is one on the whole positive GSO VOA, because its square upstairs is either identity or the killed positive-parity element.

For $d=\sigma u-u$, both $d=2a$ and $d=-2a$ lie in the spinor lattice coset: their integer correction has even sum because $r=12n$ is even. The identity-covering map $T_d$ preserves physical momentum, and its cocycle identity proves covariance on the lattice fields; the Heisenberg fields have matching zero-mode charge and creation operators. Combining this map with the actual $H$ therefore constructs a genuine centralizer intertwiner. The positive Li shift initially gives the inverse twist, but all actions here are involutions and $2u\in L$, so the convention is consistent.

The scalar formula is exact:

\[
(T_dH)^2=\eta_H(d)\varepsilon_L(-d,d)\,I.
\]

To check it, substitute

\[
\varepsilon_L(\sigma\mu,d)\eta_H(\sigma\mu+d)
=\eta_H(\sigma\mu)\eta_H(d)\varepsilon_L(\mu,\sigma d)
\]

into the square. The identity $H^2=1$ gives $\eta_H(\mu)\eta_H(\sigma\mu)=1$, and $\sigma d=-d$ plus bimultiplicativity removes the remaining $\mu$ dependence. The oscillator map also squares to one. Thus the proof keeps the actual cocycle scalar and does not replace the operator by a formal permutation.

## All anticommuting-lift traces

In either source chart, every physical pair difference is an integer plus $1/2$ or minus $1/2$. No charge is fixed by the actual Cartan swap. Each finite conformal-weight space therefore decomposes into charge blocks that the actual intertwiner sends to distinct blocks. This proves coefficientwise trace zero, independently of every retained phase and of every scalar multiple of the intertwiner.

The argument covers both source quadratic types and both insertion quadratic types. For every nonzero $v$, exactly $32$ labels have $B(v,w)=1$, so it covers all $63\cdot32=2016$ ordered pairs. Restricting to integral conformal weights keeps the same absence of a diagonal charge block. Any coherent centralizer choice, including a discrete-torsion modification, is a scalar multiple of this actual intertwiner by irreducibility, so the same zero applies. No assertion about commuting-lift pairs follows or is made.

## Current algebra and exact level

The real commutant calculation is decisive and correct. Commutation with all $Z_i$ forces a matrix to be diagonal in the eight distinct joint eigenlines; commutation with the transitive coordinate translations $X_i$ makes every diagonal entry equal. This works over both $\mathbb R$ and $\mathbb C$. On $R\otimes E$, with $E=\mathbb R^{6n}$, the same argument with $\operatorname{End}(E)$-valued entries gives the full commutant $I_R\otimes\operatorname{End}(E)$. Its skew-adjoint part is exactly $I_R\otimes\mathfrak{so}(E)$.

The seed spinor coset starts at weight $N/8=3n>1$, so the complete seed weight-one algebra is the root-lattice algebra $\mathfrak{so}(48n)$ at level one. The scalar parity acts trivially on its adjoint action, so its $A$- and $G$-invariants coincide. Therefore $U_1=\mathfrak{so}(6n,\mathbb C)$ with no abelian factor.

The level computation uses the correct normalization. For a Cartan element of $\mathfrak{so}(2s)$ with defining eigenvalues $z_1,\ldots,z_s,-z_1,\ldots,-z_s$, the form $\tfrac12\operatorname{Tr}(XY)$ is $\sum_i z_iw_i$. Its dual roots $\pm e_i\pm e_j$ have squared length two. Restricting this basic form along $X\mapsto I_8\otimes X$ multiplies it by exactly eight. Since the ambient level is one, the induced level is eight. Equivalently, the fixed bilinear fermion current is the sum across eight mutually orthogonal copies, and their central OPE coefficients add to eight.

Every magnetic graph contains only $(0,1)$ in the untwisted sector. Every other selected summand lies in a nonzero twisted module whose lowest weight is at least $3/2$. Thus no extension choice adds a weight-one state, and every $\mathcal W_c$ has the same actual current Lie algebra and inherited OPE:

\[
(\mathcal W_c)_1\cong D_{3n},\qquad
\text{level }8,\qquad
\dim(\mathcal W_c)_1=\frac{(6n)(6n-1)}2=3n(6n-1).
\]

At $n=2$, this is $D_6$ at level eight with dimension $66$. The result agrees with the independently read [current-and-level report](fermion-extraspecial-eight-current-level-gate-2026-10-06.md) and [current-and-trace constituent](clifford-extraspecial-eight-current-trace-gate-2026-10-06.md), while the form computation above supplies the explicit normalization check in this whole-file review.

## Final boundary

All substantive claims of the combined physical note pass. Its final statement about a separately verified frame is only inheritance along the conformal inclusion $U\subset\mathcal W_c$ and is valid. This review supplies no such frame and opens no further structural, String, or spectral investigation.

The single reused child completed an independent [whole-file read of the extension-and-trace constituent](walsh-review-extraspecial-eight-extension-2026-10-06.md#whole-file-physical-constituent-review), returning PASS without correction. Lacia read that saved report in full. This whole-main review and the constituent review are complete, and the bounded lane is frozen.
