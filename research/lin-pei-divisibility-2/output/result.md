# Lin–Pei divisibility: research result

Checkpoint: 2026-10-22, after the third research batch. **The specified universal proposition remains unresolved.** This unit has constructed a geometric relative-index test in every required degree, general transfer mechanisms, a necessary positivity condition on every rational conformal base, and sharper obstructions to several universal proof strategies. No counterexample satisfying the complete VOA hypotheses has been constructed. The new derivations have not received an independent proof review.

## Exact target

For every strongly rational holomorphic complex VOA \(V\) of central charge \(24n\), \(n\geq1\), the [problem](../input/01-lin-pei-divisibility.md) asks for

\[
\boxed{12\mid n\dim V_n.}
\]

The class includes VOAs for which no unitary structure is supplied. The September 25, 2026 [unitary VOA–net paper](../input/openai/unitary-voa-conformal-nets/main.tex), pinned at commit `1581d4c`, is used directly under its stated hypotheses. It does not remove that distinction.

The [previous unit](../../lin-pei-divisibility/output/result.md) already records the full central-charge-24 case, substantial proper subclasses, and the exact character reduction

\[
Z_V=P_V(j),\qquad P_V\in\mathbb Z[j],\qquad
\dim V_n\equiv P_V(0)\pmod{24}.
\]

The present batch uses those results and concentrates on general mechanisms.

## Net transfer

The [net-gauging theorem](../work/net-gauging-transfer.md) starts with a unitary target \(V\), a finite group \(G\) preserving its unitary structure, and a coherent trivialization of its full net orbifold anomaly. Let \(\mathcal B\) be the resulting magnetic holomorphic net extension of \(A_V^G\). Its vacuum energy spaces are finite-dimensional; put

\[
d_V=\dim V_n,\qquad d_{\mathcal B}=\dim\mathcal H_{\mathcal B}[n].
\]

The transfer is

\[
\begin{aligned}
|G|\text{ odd}&\quad\Longrightarrow\quad |G|d_{\mathcal B}\equiv d_V\pmod4,\\
3\nmid|G|&\quad\Longrightarrow\quad |G|d_{\mathcal B}\equiv d_V\pmod3.
\end{aligned}
\]

Thus Lin–Pei transfers in both directions when \(\gcd(|G|,6)=1\); each prime component transfers under its respective condition. If the endpoint is itself the associated net of a unitary target VOA, this is a transfer between the actual VOA coefficients.

The advance is that **strong rationality of the full fixed-point VOA \(V^G\) is unnecessary for this trace theorem**. Every commuting pair generates a finite abelian subgroup \(H\), for which \(V^H\) is strongly rational. The supplied correspondence compares the actual magnetic extension over that base. Restricting the same global solitons and their product intertwiners gives compatible trace normalization for all these subgroups. The old elliptic-point argument then applies to the resulting full commuting-pair sum.

This does not prove strong rationality of \(V^G\), construct a TMF class, or connect every target to an already divisible seed. It also retains the unitary hypothesis and the stated anomaly datum. These are material limits on its use for the universal problem. The [bridge analysis](../work/net-bridge.md) separates these limits from what the supplied theorem actually establishes.

There is also a version for an arbitrary irreducible finite-index holomorphic local extension of \(A_V^G\). Its Q-system determines a subgroup \(K\leq G\) on which the anomaly is trivial, and the extension factors through the corresponding magnetic \(K\)-gauging. The congruences then use \(|K|\). In particular, \(\gcd(|G|,6)=1\) ensures full transfer for every such extension, even when the full \(G\)-anomaly is nonzero.

## Transfer among several extensions

The [structural transfer theorem](../work/structural-transfer.md) supplies a different mechanism, including cases where a scalar comparison of two endpoints is impossible. Suppose an actual unitary strongly rational base \(U\), of central charge \(24n\), has specified category

\[
\operatorname{Rep}(U)\simeq\mathcal C^{\boxtimes m}\boxtimes(\mathcal C^{\mathrm{rev}})^{\boxtimes m}.
\]

The supplied extension correspondence constructs every holomorphic permutation-pairing extension \(V_\pi\), \(\pi\in S_m\). Assume the character representation is integral at a specified prime above three, in the compatible paired lattice. Write its single-factor order-three elliptic operator as

\[
H=J_1^a\oplus J_2^b\oplus J_3^c
\]

over the residue field. For \(d=(a+1)(b+1)\) and \(m\geq d\), the raw Young symmetrizer of the \((a+1)\)-by-\((b+1)\) rectangle gives integer coefficients \(c_\pi\in\{0,1,-1\}\), with \(c_{\mathrm{id}}=1\), such that

\[
\boxed{\sum_{\pi\in S_d}c_\pi\dim(V_\pi)_n\equiv0\pmod3.}
\]

The proof sends a super vector space of dimension \(a|b\) into the stable representation category of \(C_3\). The rectangular operator vanishes there; a norm calculation turns this into an elliptic character relation. A certificate at one prime above three suffices for the resulting rational-integer congruence, including ramified primes.

This constructs all the endpoints over an existing base. It does not construct that base for an arbitrary target or control the other endpoint values. The same note proves that, when the elliptic representation has at least two nonprojective blocks, tensoring a two-endpoint scalar certificate with a cancellable auxiliary factor cannot repair it. The new relation uses several endpoints instead of relying on that failed scalar comparison.

The [construction analysis](../work/common-base-construction.md) resolves two universal candidates for finding the base. Every conformal subalgebra and finite extension retaining a full holomorphic tensor factor keeps that factor in all endpoints. The canonical diagonal fields generate exactly the swap fixed-point VOA, while the canonical Longo–Rehren and multi-interval inclusions of a holomorphic net have index one. A universal common Virasoro subnet does exist, but its inclusions have infinite, non-discrete index. These constructions do not provide the required finite base or controlled endpoint values.

## Constraint on a conformal base

There is also a result covering the full nonunitary scope. If \(A\hookrightarrow V\) is a strongly rational conformal subalgebra of a strongly rational holomorphic VOA, then

\[
\min_i h_i(A)=0,\qquad S_{i0}>0\quad\text{for every irreducible }A\text{-module}.
\]

Thus its canonical categorical dimensions are positive Frobenius–Perron dimensions. The [proof](../work/nonunitary-extension.md) combines the rank-one extension modular invariant with the unique positive minimal column of the modular matrix; it allows a degenerate lowest conformal weight and does not assume unitarity.

Consequently, a full rational tensor base cannot contain a factor with a negative-weight irreducible module or a nonpseudounitary category. Abstract mirror categories and their canonical Lagrangian algebra do not supply an eligible holomorphic CFT-type extension in that situation. This constrains a general counterexample strategy, but does not promote categorical positivity to a positive Hermitian structure on the VOA. Nonvacuum modules of weight zero outside the extension are not excluded.

## Universal obstruction

The following results sharpen the search for a general proof.

* **Permutation data are insufficient even after resolution.** The formal violating characters \(j^n+1\) support positive integral characters for every centralizer sector, the untwisted quantum-double modular data and quantum dimensions, and every subgroup/discrete-torsion permutation sum, including finite towers. These data do not include actual vertex products. The [proof](../work/universal-orbifold.md) therefore obstructs arguments using only those data; it is not a VOA counterexample.
* **Automatic supersymmetrization fails in two general constructions.** The swap fermionic neighbour of \(V\otimes V\) has no odd weight-\(3/2\) state for \(n\geq2\), and its Ramond supertrace has a pole. More generally, a compatible supercurrent in a standard tensor product \(V\otimes B\) with nonnegative-energy \(B\) would require \(\omega_V\) to belong to the vertex subalgebra generated by \(V_1\). See the [swap argument](../work/universal-orbifold.md#universal-swap-fermionization) and [tensor argument](../work/net-bridge.md#supersymmetry-boundary). Neither obstructs Lin–Pei's trivial right-moving supersymmetry.
* **Virasoro positivity does not close the unitary gap.** Every target already has a positive Hermitian form for its Virasoro action, but compatibility of its conjugation with all vertex products is unproved. Every target has infinite length over its Virasoro subalgebra, so that subalgebra cannot serve as the finite unitary rational base required by the extension theorem. Scalar conjugation preserves the character, and allowed conformal-vector changes preserve VOA isomorphism. The [unitarity analysis](../work/unitarity-reduction.md) also shows that canonical conjugate doubling has an indefinite pairing.

The second batch adds a restriction on the actual common state-to-mode map. Let \(\mathcal Z(V)\) be the algebra of finite noncommutative polynomials in ordinary zero modes. Then

\[
\mathcal Z(V)\cap\operatorname{FinRank}(V)=0,
\qquad L(-1)L(1)\notin\mathcal Z(V).
\]

The [intrinsic proof](../work/intrinsic-ope.md) constructs a polynomial translation representation and identifies the vacuum character in its specialization at formal energy zero. It also gives an explicit integral, locally finite completion that does produce every grade projector. Its critical trace is the constant \(\dim V_n\), already modular for any value of that integer. The missing step is compatibility with a local insertion or sewing operation; operator integrality and scalar modularity alone do not force the divisor.

The subsequent [finite-trace theorem](../work/finite-trace-support.md) closes a stronger possibility: if a finite zero-mode polynomial has zero trace on every sufficiently high grade, then its trace is zero on every grade. Thus finite trace cancellation cannot replace the critical projector. The proof also gives a character \(\beta\) of the actual zero-mode algebra with \(\beta(L_0)=n\), determined by bracket-vacuum projection. It corrects omitted integration constants in the cited recursion's coefficient homogeneity formula. Finite projector approximations all have weight-zero trace component \(Z_V\), although their limit has constant trace \(\dim V_n\); this explicitly locates a discontinuity in passing to the completion.

## Secondary obstruction

The [secondary-index calculation](../work/secondary-net-index.md) defines an algebraic class

\[
s(V)=\left[-\frac{\Delta^{-2n}Z_V}{12}\right]
\in\frac{\mathbb C((q))}{\mathrm{MF}^{!}_{2-24n}+2\mathbb Z((q))}
\]

and computes it completely:

\[
\operatorname{ord}s(V)=\frac{24}{\gcd(24,\dim V_n)},
\qquad
2n\,s(V)=0\ \Longleftrightarrow\ 12\mid n\dim V_n.
\]

This algebraic statement needs no unitarity. The proposed interpretation through three right-moving free fermions identifies a specific secondary-genus target, but constructing its field-theoretic realization for every net and proving the required \(2n\)-annihilation remain additional tasks. The known multiplier-24 nullhomotopy supplies only the tautological range. Projecting ordinary net evaluation diagrams onto \(V_n\) is not a valid sector-intertwiner operation. A direct multiplicative character assignment on invertible net Morita classes is also [excluded](../work/morita-character-boundary.md): such an assignment would make all these characters units, whereas an actual lattice character has a zero at a smooth elliptic point.

## Geometric relative test

The [relative-index image theorem](../work/relative-index-class.md) now constructs, for every \(n\geq1\), an actual class

\[
y_n\in\pi_{48n-20}(M\mathrm{Spin}/M\mathrm{String})
\]

with relative Witten genus

\[
\operatorname{Wit}_{\mathrm{rel}}(y_n)
=\frac n6E_2\Delta^{2n-1}+F_n+2H_n,
\quad F_n\in\mathrm{MF}^{!}_{24n-10,\mathbb Q},
\quad H_n\in\mathbb Z((q)).
\]

The image in the quotient by these two ambiguities is exactly cyclic of order \(24/\gcd(24,2n)\). The proof combines the periodic TMF cusp-cofiber duality with a spin-null string lift obtained from the string-orientation source spectrum and the spin-bordism splitting. A triangular constant-term pairing handles the full infinite-rank modular-form lattice. The [Toda construction](../work/relative-toda-generator.md) additionally gives literal representatives modulo modular forms alone in the first two degrees; those examples are not the basis of the all-degree proof.

For the character of an arbitrary target, the numerical expression obeys

\[
\frac12[q^0]\left(
\Delta\,\Delta^{-2n}Z_V\,
\operatorname{Wit}_{\mathrm{rel}}(y_n)\right)
\equiv\frac{n\dim V_n}{12}\pmod{\mathbb Z}.
\]

The geometric test is therefore available in every degree. What is still missing is a theorem identifying this expression with an **integral** VOA or net index. The supplied correspondence constructs local operators and annulus estimates, but does not supply the required cancellation of the boundary eta invariant. Omitting that boundary correction from an APS formula would assume the desired arithmetic conclusion. This is a smaller sufficient construction than a full VOA-to-TMF assignment, with its remaining requirement now explicit.

## Geometric target

There is now an exact finite-rank formulation of the desired congruence. On the smooth complex stack \(\mathcal M_{1,1}\), with Hodge line \(\lambda\),

\[
12\mid n\dim V_n
\quad\Longleftrightarrow\quad
\det(V_n\otimes\lambda^n)\simeq\mathcal O.
\]

This uses \(\operatorname{Pic}(\mathcal M_{1,1})\simeq\mathbb Z/12\), and is explicitly a reformulation. The [geometric analysis](../work/universal-geometry.md) shows that the recent modular-curve state-bundle construction sees the square of this line. Its missing order-two component is the sign line associated with permuting the three nonzero two-torsion points. A symmetric nondegenerate pairing does not supply its orientation. The linear bundle and connection also exist for the formal violating Virasoro modules.

An equivalent arithmetic formulation uses \(F_V=\Delta^nP_V(j)\). Its required divisibility by three or parity is exactly specified supersingular vanishing. For odd \(n\), the factor four needs a thicker arithmetic condition: on

\[
E_0:y^2+y=x^3,\qquad \omega_0=\frac{dx}{2y+1},
\]

one needs

\[
F_V(E_0,\omega_0)=(-27)^nP_V(0)\equiv0\pmod4.
\]

The [arithmetic note](../work/supersingular-obstruction.md) proves these equivalences and gives formal forms with identical characteristic-two data but different residues modulo four. Neither ordinary modularity nor reduction modulo two supplies the missing conclusion.

## Continuation

The full objective remains active. The relative geometric class no longer needs to be constructed: the task is its integral VOA or net pairing, or another actual OPE construction of the equivalent determinant or arithmetic constraint. Finite zero-mode trace isolation and the tested universal base constructions do not provide it. The extension relation remains available for an actual entangled rational base with controlled endpoints. Universal base construction and nonunitary coverage remain unproved. The [research status](../work/status.md) records the current route and source boundaries for continuation.
