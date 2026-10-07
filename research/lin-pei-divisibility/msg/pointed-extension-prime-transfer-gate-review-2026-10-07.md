# Pointed extension prime transfer gate review

**Verdict: PASS.** The complete saved [candidate](../work/pointed-extension-prime-transfer.md) was read three times, including every numbered equation (1)–(24), the source qualifications, and the coverage boundary. The final complete read includes the corrected equation (2), the paragraph explaining overlap with the existing lattice-subalgebra theorem, the source qualification after (13), and the explicit twisted-sector quotient before (19). Its SHA-256 at that read was `241024836e21ee53b77c71098dce9f4184e9108a5ffc8caa7781bd8361e36bae`.

The unit entry and fixed problem remain the previously read versions. This is a review of the stated transfer theorem and its hyperbolic consequence; it does not certify universal coverage or a solution of the full Lin–Pei problem. Only this owned review file was written.

## Status

| Part | Status | Finding |
| --- | --- | --- |
| Hypothesis and conclusion, (1)–(5) | PASS | The standard metric ribbon qualification and actual multiplicity-one holomorphic extensions are explicit. The factor in the coefficient congruence is the support-overlap index. |
| Nonnegative module weight, (6)–(7) | PASS | The dual grading group is finite abelian, acts faithfully, and fixes exactly the base. Möller's solvable-group and holomorphic-twisted-module hypotheses apply. |
| Isotropic reconstruction and CFT type, (8)–(13) | PASS | Reconstruction precedes the separate weight-zero argument; no positivity or CFT convention is silently substituted. |
| Finite-group path, (14)–(16) | PASS | Each step has prime intersection index and decreases the remaining overlap index by exactly that prime. |
| Canonical cyclic identification, (17)–(19) | PASS | Both axes have positive nonvacuum weight, the other labels have nonintegral weight, and the actual second extension is the canonical type-zero orbifold. This includes the prime two. |
| Rational approximation and common lattice, (20)–(24) | PASS | The reflection proof gives one-place density in every rank; local equality forces the common-lattice index to avoid the selected prime. |
| Ribbon structure, embedding, and multiplicity | PASS | Holomorphic mirror decomposition supplies the required ribbon structure. Rational transport gives actual lattice-VOA embeddings and distinct restricted summands. |
| Existing coverage and final boundary | PASS | The positive-rank determinant range was already covered by the frozen current theorem. The arbitrary current-free case remains outside any nontrivial hyperbolic transfer. |

## Extension check

The direct primary-source check of [HKL, Theorem 3.2 and Remark 3.3](https://arxiv.org/pdf/1406.3420#page=15) confirms the reconstruction order used in the candidate. The reverse construction establishes the VOA axioms before the separate one-dimensional weight-zero argument; Remark 3.3 permits dropping the extra assumptions used for that last conclusion. The needed natural vertex tensor category, identity twist, finite underlying object, and injective unit are available here. A separate source reviewer reached the same conclusion.

The simplicity argument uses the nonzero homogeneous products and multiplicity one correctly. An ideal is a sum of simple base-module summands, and multiplication with the inverse degree forces it to contain the vacuum summand. The uniqueness assertion is also valid: after trivializing the isotropic braided category, two commutative regular multiplications differ by a symmetric group two-cocycle. Its class is zero over the divisible coefficient group $\mathbb C^\times$. The construction and uniqueness are also explicit in [Davydov–Simmons, Appendix A, pp. 22–23](https://arxiv.org/pdf/1704.02401v2#page=22).

The functional in (9) vanishes on $L_1(A_S)_1$ because averaging commutes with $L_1$ and the base is self-contragredient of CFT type. The invariant form is nonzero, hence nondegenerate by simplicity; weight orthogonality gives a nondegenerate restriction to degree zero. Averaging annihilates the stable radical, so (10)–(11) force that radical to vanish. The differential-subalgebra argument in (12) then makes every degree-zero idempotent central. This proves the required one-dimensional degree zero before using the other strong-rationality conclusions of [CMSY, Theorem 4.10](https://arxiv.org/pdf/2409.14618v2#page=47).

The source qualification after (13) resolves the initially noted citation issue: HKL Theorem 3.4's literal statement inherits the earlier theorem's extra assumptions, but the proof of CMSY Theorem 4.10 explicitly uses its local-module equivalence in the broader extension setting. A further direct primary confirmation is [Creutzig–Kanade–McRae, Theorem 3.65, p. 85](https://arxiv.org/pdf/1705.05017v2#page=85): for a suitable category of grading-restricted generalized base modules with its natural vertex tensor structure, local algebra-object modules and extension-VOA modules agree, including their braided tensor structures. It has no module-positivity assumption. The common conformal vector identifies their twists, giving the required ribbon statement. An independent primary-source reviewer and direct source read both confirm this; no further candidate change is required.

For adjacent Lagrangians, the two axes in $H_p$ are actual extension supports. Their nonvacuum modules cannot have weight zero because either endpoint already has its unique vacuum. Off-axis modules have conformal weight nonzero modulo one. Thus the full positivity hypothesis of [EMS, Theorem 5.16](https://arxiv.org/pdf/1507.08142v3#page=20) is proved, and the type-zero sector normalization from Theorem 5.13 applies. The added sentence before (19) correctly identifies the electric axis as the kernel of the twisted-sector quotient, making the second axis's one-module-per-sector property explicit. No positive-commutant assumption enters this argument.

## Rational approximation check

Write $E=L\otimes\mathbb Q$ and $E_\ell=E\otimes\mathbb Q_\ell$. For a nonisotropic vector $v\in E_\ell$ and $a_\ell\in O(E_\ell)$, put $u_-=a_\ell v-v$ and $u_+=a_\ell v+v$. Their squared lengths sum to $4(v,v)\ne0$. If $u_-$ is nonisotropic, its reflection sends $a_\ell v$ to $v$. Otherwise reflection in $u_+$ sends $a_\ell v$ to $-v$, and reflection in $v$ then sends it to $v$. The resulting map fixes $v$ and restricts to the nondegenerate orthogonal complement, proving the stated reflection factorization by induction.

The reflection formula

\[
r_u(x)=x-\frac{2(x,u)}{(u,u)}u
\]

is continuous on nonisotropic vectors over $\mathbb Q_\ell$. Rational vectors are dense, so each factor can be approximated and their product lies in $O(E)(\mathbb Q)$. For $\ell=2$, the denominator needs to be nonzero in $\mathbb Q_2$; it need not be a unit in $\mathbb Z_2$. The argument therefore has no dyadic exception. Rank one has $O(E)=\{\pm1\}$ and approximation is exact; rank two uses the same reflection argument; rank zero is trivial.

The local maps carrying $L_\ell$ onto $M_\ell$ form the open coset $a_\ell\operatorname{Stab}(L_\ell)$. A sufficiently close rational map belongs to this coset. After transport, localization of the intersection gives $K_\ell=L_\ell=M_\ell$, so both indices avoid $\ell$. The determinant identities

\[
\det K=[L:K]^2\det L=[M:K]^2\det M
\]

and equal endpoint determinants give the same positive index $k$. No fixed-prime connectivity, spinor-genus theorem, or rank restriction is used. A separate geometric reviewer and that reviewer's independent check both passed this argument.

## Common subalgebra check

Relabeling the lattice by a rational orthogonal image is legitimate transport, not an assertion that an arbitrary rational lattice sits inside the original VOA. Explicitly, if the original lattice is $L_{\mathrm{old}}$ and the new one is $aL_{\mathrm{old}}$, then $a^{-1}K\subset L_{\mathrm{old}}$. The isometry $K\cong a^{-1}K$ lifts to a lattice-VOA isomorphism, giving the required embedding into the original endpoint. Since these lattices have full equal rank, the inclusion preserves the lattice conformal vector. Identifying the two isomorphic commutants gives a common abstract conformal VOA $C\otimes V_K$ with embeddings into both endpoints.

The mirror decomposition for a holomorphic endpoint has one summand for each element of $L^*/L$, and its commutant labels are distinct. Restricting a lattice summand gives

\[
V_{\lambda+L}\big|_{V_K}
=\bigoplus_{x+K\in(\lambda+L)/K}V_{x+K}.
\]

There are exactly $k$ distinct summands here. Distinct commutant labels prevent collisions between the different original summands. Thus there are precisely $\delta k$ distinct simple currents, each with multiplicity one. Their support is isotropic by integral conformal grading and closed under fusion; its size is the square root of the ambient metric-group order, so it is Lagrangian. [Möller–Rayhaun I, Proposition 2.14 and §5.2](https://arxiv.org/html/2408.07117v1#S5.SS2) also supply the actual standard metric ribbon structure without assuming positivity of $C$.

The overlap index consequently divides $\delta k$, and both are prime to the selected $\ell$. This proves the input needed for the appropriate congruence in (4). Composing along the finite-group path multiplies the prime coefficients to exactly $m$, rather than an unspecified multiple of $m$.

## Scope check

The complete frozen [cyclic elliptic congruence](../work/cyclic-elliptic-congruence.md), [lattice-subalgebra theorem](../work/lattice-subalgebra-odd-group-eight.md), and [common-subalgebra audit](common-subalgebra-coverage-2026-10-07.md) were read for the cited dependencies and boundary statements.

In positive rank, divisibility of every Gram entry by $\ell$ would force divisibility of the lattice determinant by $\ell$. Thus the added existing-coverage paragraph follows from the frozen formula $24\mid t\dim V_n$ with trivial group. The common-base theorem has broader hypotheses, but the hyperbolic corollary does not add a new satisfying positive-current family in the stated determinant range. At rank zero the hyperbolic genus is a singleton, so the transfer is tautological.

The initially observed missing backslashes before two `quad` commands in equation (2) were corrected by the author before the second complete read. There is no remaining mathematical or scope correction requested by this review. The primary statement, the universal coverage boundary, and all existing frozen files were left unchanged by the reviewer.
