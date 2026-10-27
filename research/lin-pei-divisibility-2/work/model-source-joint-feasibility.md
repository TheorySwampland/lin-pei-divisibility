# Model and original source joint feasibility

Research continuation from local commit ccba9f2, batch 46. The [entry](../ENTRY.md) and current next step were read in full. Fixed original tensors, old dual legs and finite source-preserving relation witnesses can be imposed on the **final full coordinate hull** in the same finite exact system that constructs an ordinary cofinite model. Their conditions remain a finite union of rational polyhedra, so the existing integer-minor bound controls the total extension degree for one simultaneous solution.

The new point is that every specified grade of the final hull has a complete finite list of monomial-scaled actual columns. Mixed primal/dual tensor membership is then an exact lattice-map condition, not a termwise test on a chosen coevaluation expansion. This finite statement does not imply full \(C_2\)-cofiniteness of the hull. It does supply the initial tensor condition for the [uniform original-source bound](model-finite-source-cut.md), and it can incorporate an additional finite uniform relation certificate when that certificate is actually supplied.

## Complete finite columns of the final hull

Use the actual homogeneous strong generators, scaling parameters \(\lambda\), complete finite word lists \(\mathcal W_h\), and ordinary lattice \(M_\lambda\) from [determinant state rescaling](determinant-state-rescaling.md). The conformal parameter remains zero. A word \(w\) has multiplicity vector \(m(w)\), so its scaled state is

\[
\pi^{m(w)\cdot\lambda}w.
\tag{1}
\]

For integral \(\lambda\) satisfying the finite model tests, \(M_\lambda\) is a normalized ordinary strongly generated vertex order, stable under the supplied positive coordinates and Hasse translations, with finite integral full \(C_2\). Let \(H_\lambda=H(M_\lambda)\) be its full coordinate hull. The accepted [orbit theorem](negative-coordinate-c2-character.md#orbit-closure) gives

\[
H_\lambda
=\operatorname{span}_R
\{D a:a\in M_\lambda,\ D\in\operatorname{Dist}(G_-)\}.
\tag{2}
\]

For every integer \(d\ge0\), choose the standard finite distribution basis \(\mathcal D_d\) in negative-coordinate degree \(d\). There are finitely many coordinate parameter monomials of this degree because every negative coordinate parameter has strictly positive weight. Consequently the complete list

\[
\mathcal H_h
=\{D w:0\le k\le h,\ w\in\mathcal W_k,\ D\in\mathcal D_{h-k}\}
\tag{3}
\]

is finite, and

\[
\boxed{
(H_\lambda)_h
=\sum_{Dw\in\mathcal H_h}
R\,\pi^{m(w)\cdot\lambda}Dw.
}
\tag{4}
\]

Every \(Dw\) is a fixed actual state of the original rational VOA. Its scaling exponent is still the multiplicity vector of \(w\); the distribution adds no parameter-dependent scaling. All coincidences, zero states and cancellations among these columns are retained in their actual coordinates.

Thus a fixed-grade condition on \(H_\lambda\) requires a finite calculation even when \(H_\lambda/C_2(H_\lambda)\) is infinite. Formula (4) does not assert a finite ordinary generating set for the full hull.

## Exact membership of the whole original tensor

Fix a finite original tensor, including its prescribed original clearing factor,

\[
T\in
\left(\bigotimes_{i=1}^{a}(V_F)_{h_i}\right)
\otimes_F
\left(\bigotimes_{j=1}^{b}(V_F)_{k_j}\right).
\tag{5}
\]

Its coefficients are fixed before \(\lambda\) is chosen. In particular, if the original source is \(\pi^\delta\Omega\), that entire tensor is \(T\); neither \(\Omega\) nor \(\delta\) is redefined during feasibility.

Let

\[
L_\lambda=\bigotimes_{i=1}^{a}(H_\lambda)_{h_i},
\qquad
K_\lambda=\bigotimes_{j=1}^{b}(H_\lambda)_{k_j}.
\tag{6}
\]

The invariant form on the last \(b\) factors gives the actual contraction map

\[
T^\flat:
\bigotimes_{j=1}^{b}(V_F)_{k_j}
\longrightarrow
\bigotimes_{i=1}^{a}(V_F)_{h_i}.
\tag{7}
\]

Since the graded lattices are finite free and their form duals identify with their ordinary \(R\)-linear duals,

\[
\boxed{
T\in L_\lambda\otimes_R K_\lambda^\#
\quad\Longleftrightarrow\quad
T^\flat(K_\lambda)\subseteq L_\lambda.
}
\tag{8}
\]

Here \(K_\lambda^\#\) is the tensor product of the indicated graded dual lattices. For \(a=0\) or \(b=0\), use the empty tensor product \(R\).

Tensor products of the complete columns (3) give finite complete column lists for both lattices in (6). Each input column of \(K_\lambda\) is one fixed actual tensor \(v\), multiplied by \(\pi^{\beta\cdot\lambda}\); its image in (8) is the fixed actual vector \(T^\flat(v)\) multiplied by that same scalar. The output columns of \(L_\lambda\) likewise have fixed exponent vectors. Applying the exact minor criterion to every such image proves that (8) is a finite union of closed rational polyhedra.

The contraction \(T^\flat(v)\) is computed from the **whole** original tensor before any valuation is taken. Thus cancellations among inverse-Gram coefficients, old coevaluation summands and complementary state components are retained. No projection or termwise integrality assumption replaces (8).

In particular:

* For a source with only primal legs, (8) is exact membership of its complete tensor in the indicated tensor lattice.
* For a source with only dual legs, it is integrality of its full contraction against every tensor of the complete primal columns.
* For the canonical primal-dual coevaluation, \(T^\flat\) is the identity, so mixed membership is automatic. This fact alone imposes no condition on the individual old dual labels, and does not establish a two-primal or two-dual return bound.

If the original source requires particular unscaled old dual states \(u_\nu\in(V_F)_{k_\nu}\) to remain in the final dual, impose them separately. Formula (4) gives the exact finite inequalities

\[
\boxed{
u_\nu\in(H_\lambda)_{k_\nu}^\#
\quad\Longleftrightarrow\quad
v_\pi B(u_\nu,Dw)+m(w)\cdot\lambda\ge0
\quad(Dw\in\mathcal H_{k_\nu}).
}
\tag{9}
\]

Zero pairings give no constraint. Already prescribed clearings belong to the fixed states \(u_\nu\); no new factor is inserted. Fixed old primal states are tested against (4) by the same exact minor criterion.

These requirements can restrict reoptimization substantially. For a whole old dual block \(A_h^\#\), inclusion \(A_h^\#\subseteq(H_\lambda)_h^\#\) is equivalent to \((H_\lambda)_h\subseteq A_h\). If one also retains the entire old primal block \(A_h\subseteq(H_\lambda)_h\), then \((H_\lambda)_h=A_h\). An infeasible joint system cannot be repaired by silently replacing the old dual basis.

## Actual relation columns with the original source record

Choose finitely many actual relation columns with inputs from (3), and retain a finite free carrier \(J\) for their original source tensors and any required marked or secondary records. The map from a relation label to \(J\) is supplied by the actual source construction. Its values are not assigned after seeing the desired answer.

For a bilinear mode or circle column, both its full state output \(d_j\) and its source record \(s_j\) acquire the same multiplicity exponent \(\alpha_j\). Thus the complete column is

\[
\pi^{\alpha_j\cdot\lambda}
\begin{pmatrix}d_j\\s_j\end{pmatrix}.
\tag{10}
\]

This remains true for a fixed multilinear word: its exponent is the sum of the multiplicities of its scaled inputs, while the old dual labels and their original coefficients remain fixed.

If some records are defined modulo their original clearings, put

\[
\Pi=\operatorname{diag}(\pi^{d_1},\ldots,\pi^{d_c})
\tag{11}
\]

and append the fixed columns \((0,\Pi e_\mu)\), with scaling exponent zero. For exact free source records, append no such columns. The desired simultaneous state and source witness is precisely

\[
\boxed{
\begin{pmatrix}h\\\sigma\end{pmatrix}
\in
\operatorname{span}_R
\left\{
\pi^{\alpha_j\cdot\lambda}
\begin{pmatrix}d_j\\s_j\end{pmatrix},
\begin{pmatrix}0\\\Pi e_\mu\end{pmatrix}
\right\}.
}
\tag{12}
\]

The fixed target includes its original clearing and all retained source components. Choosing \(J\) to retain the full original finite tensor, rather than only its final scalar return, makes (12) a tensor-source constraint.

All columns in (12) are fixed actual vectors multiplied by single monomial factors. Therefore the rational-span test and exact minors give a finite union of rational polyhedra, retaining the source cancellations and torsion rows at the same time as the state output.

For a fixed homogeneous full \(C_2\) calculation, the complete columns \(u_{-j}v\), with \(j\ge2\) and input weights summing to the required output weight minus \(j-1\), form a finite list by (3). For a selected circle family, (12) is exact for that supplied family; it is not a finite presentation of every possible circle witness.

If the final witness must belong to the **old** order's relation presentation, also require each used input label to belong to its specified old primal or dual lattice. These are finite fixed-lattice membership tests on the same monomial-scaled labels. Without that requirement, (12) gives a relation in the new model with its retained original source record; it does not by itself give an old-order relation.

## One bounded-degree simultaneous solution

Intersect the finite ordinary-model tests with all tensor tests (8), old-label tests (9), augmented relation tests (12), and any further supplied finite affine conditions. The result is one finite union

\[
\mathcal F_{\mathrm{joint}}
=\bigcup_{\sigma\in\Sigma_{\mathrm{joint}}}
\{\lambda:A_\sigma\lambda\le b_\sigma\},
\qquad A_\sigma,b_\sigma\text{ integral}.
\tag{13}
\]

Rational-span failures are rejected before forming the branches. Let \(A_{\mathrm{all}}\) contain every possible row of these simultaneous branches. The [bounded-denominator lemma](model-ramification-degree-certificate.md#a-bounded-denominator-feasible-point) proves

\[
\boxed{
\mathcal F_{\mathrm{joint}}\ne\varnothing
\ \Longrightarrow\
\exists\,\lambda\in\mathcal F_{\mathrm{joint}}\cap\mathbb Q^t,\quad
e\lambda\in\mathbb Z^t,\quad
1\le e\le\Delta(A_{\mathrm{all}}).
}
\tag{14}
\]

Here \(\Delta\) is the maximum absolute nonzero square minor, including smaller square minors and the value one. Finite strict signs can be retained by the same slack-variable construction as in that lemma.

Take the Eisenstein extension \(S=R[\varpi]\), \(\varpi^e=\pi\), and realize the one parameter vector from (14). Then

\[
\boxed{
[\operatorname{Frac}(S):F]\le\Delta(A_{\mathrm{all}}),
\qquad
M_\lambda/C_2(M_\lambda)\text{ is finite},
}
\tag{15}
\]

and every specified original-source condition holds on its **same** full coordinate hull \(H_\lambda\). All modes, coordinate operators, tensor coefficients, old dual states and source records are the original ones after scalar extension.

In particular the original modulus in (11) becomes \(\varpi^{e d_\mu}\), and a fixed original clearing \(\pi^\delta\) becomes \(\varpi^{e\delta}\). It is not replaced by \(\varpi^\delta\), and the theorem makes no valuation improvement solely from ramification.

The bound in (14) is attached to the complete joint matrix. Separate feasible models for separate sources, or separate feasible weight cutoffs, do not imply that this intersection is nonempty.

## What gives a uniform conclusion

For the original-source problem, a finite condition can already control arbitrary intermediate heights. Suppose (8), with only primal output legs, certifies the fixed complete tensor

\[
\pi^\delta T_0\in H_\lambda^{\otimes r}.
\tag{16}
\]

The [finite source cut](model-finite-source-cut.md) then applies to every supplied coefficient-finite family of actual multilinear mode and coordinate contractions using exactly one occurrence of \(T_0\), with all other labels and typed operations integral in this same \(H_\lambda\). Every output has the same clearing \(\pi^\delta\), irrespective of intermediate weight. A mixed tensor version requires every coupon to be integral for its stated primal/dual types; arbitrary products of two dual states are not supplied by (9).

Thus (16), together with the actual integral contraction rule, is a finite uniform original-source certificate. It preserves the original scalar \(\pi^\delta\). It neither improves that scalar nor implies that \(H_\lambda/C_2(H_\lambda)\) is finite.

For all-height relation or cofiniteness control, the additional certificate must address the whole retained family. A concrete sufficient format is the [retained-channel unit certificate](model-retained-channel-unit-certificate.md):

* Supply a finite free coefficient carrier of actual whole-series state and source families over \(S[t,D(t)^{-1}]\), with \(D(0)\) a unit, and an exact reconstruction covering every required height.
* Retain the literal integral PBW relation columns and the complete original source rows. Reduce their full matrix, including every torsion direction that a rational PBW projection would lose.
* Supply actual nonconformal relation columns whose induced complete residual matrix has a spanning minor with unit constant term. Its adjugate then gives an integral formal inverse and one uniform actual witness.

The coefficient ring and carrier are finite data; the reconstruction and column identities are whole-series identities, not checks through a finite Taylor cutoff. A certificate for one source family controls that family. Full hull cofiniteness additionally requires the reconstruction to cover the entire retained full-\(C_2\) quotient and to give a finite graded cutoff there. If one works only with rational primitive channels instead, every omitted PBW or Schur denominator must be a unit or have the exact source-augmented Bockstein lifts described in the [source certificate](ramified-source-bockstein-certificate.md#retaining-the-original-source-record).

Such a uniform certificate can be included in (13) when its admissibility has a proved finite monomial description: each whole column is a fixed actual polynomial or localized-polynomial family times one monomial in the scaling parameters, and the finite identity, integrality and unit-minor conditions are imposed. A constant term of a specified minor then has an affine valuation; the unit condition is an equality, and its remaining coefficient-integrality conditions are finite inequalities. Localizing at a polynomial with unit constant term gives an integral formal expansion.

Without that finite description, a certificate known only at another feasible scaling point is not preserved by selecting the bounded-denominator point in (14). Alternatively, one can establish the uniform certificate directly for the particular point selected by (14); the extension-degree bound then remains valid, but existence of that certificate is a separate theorem.

The actual [finite-seed obstruction](ramified-finite-seed-coordinate-obstruction.md) and [residual counterexample](model-residual-bottom-counterexample.md) exclude deriving this all-height input from ordinary finite \(C_2\) alone. The simultaneous finite theorem (14) therefore has two precise uses: it constructs a model satisfying explicit original-source constraints, and it preserves any additional uniform certificate whose conditions are genuinely included. It does not manufacture that certificate.

## Author check

The new derivation was checked at the level of the complete finite columns (4), the finite-free tensor/Hom equivalence (8), the original-dual pairing inequalities (9), and the monomial source augmentation (12). The existing denominator proof was applied to the resulting single matrix without changing its hypotheses. No unchanged computation was rerun, no independent family verification was added, and no source or all-height cutoff was silently replaced.
