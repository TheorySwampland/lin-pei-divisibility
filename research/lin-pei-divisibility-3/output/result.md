# Lin–Pei divisibility research result

Updated 2026-10-28. **The specified universal proposition remains unresolved.** No counterexample satisfying all its VOA hypotheses has been constructed. The first research batch establishes an exact genus-two arithmetic criterion and disproves a proposed universal self-dual-order shortcut using actual eligible VOAs. It also identifies why several general constructions fail to supply the missing arithmetic. The new mathematical arguments are author derivations awaiting independent review.

## Target and source boundary

For every strongly rational holomorphic complex VOA \(V\) of central charge \(24n\), \(n\ge1\), the [specified problem](../input/01-lin-pei-divisibility.md) asks for

\[
\boxed{12\mid nD,\qquad D=\dim_{\mathbb C}V_n.}
\]

No unitarity or VOA-to-TMF construction is assumed. The [source hierarchy](../input/README.md) is retained: the pinned problem fixes the target; the supplied September 25, 2026 VOA–net paper is adopted under its unitary hypotheses; the earlier unit and research-cache attempt are research records with their stated limitations. Their additional working restrictions do not govern this unit.

The inherited character reduction is

\[
Z_V=P_V(j),\qquad P_V\in\mathbb Z[j],\qquad
D\equiv P_V(0)\pmod{24}.
\]

The exploration concentrates on general realizability constraints. The symbolic orbifold construction below is necessary to disprove a proposed intermediate theorem; it is not another divisibility survey.

## A universal perfect critical order is impossible

The [critical-order theorem](../work/critical-order.md) keeps the precise seed premise used in the supplied continuation: a mode-closed graded lattice over a DVR \(R\), an integral normalized invariant form, and stability under the divided operators \(L_{-1}^a/a!\) and \(L_1^a/a!\). Let \(\delta_n\) be its inverse-Gram conductor in grade \(n\). If a simple current ideal has affine level \(k_i\) and dual Coxeter number \(h_i^\vee\), then

\[
\boxed{
\delta_n\ge
\max\left(0,\max_i\{-v_\pi(2h_i^\vee/k_i)\}-v_\pi(n)\right).
}
\]

The proof combines two actual operators. The current Lie bracket makes its Killing matrix integral, while the ratio of the Killing form to the current form has eigenvalue \(2h_i^\vee/k_i\). The divided Möbius retraction transfers the resulting denominator bound from the current lattice to grade \(n\). No integral splitting into simple ideals is required.

This bound is unbounded on actual VOAs that already satisfy the target. Put \(W=V_{E_8}^{\otimes3}\), so \(Z_W=j\). Let \(B_m\) be the type-zero cyclic permutation orbifold of \(W^{\otimes m}\), and set

\[
V^{(m)}=B_m\otimes W,\qquad n=m+1.
\]

Every nontrivial twisted sector has lowest weight greater than one. Consequently \(V^{(m)}_1\) contains three \(E_8\) factors at level \(m\), and the intrinsic current operator has eigenvalue \(60/m\). For \(m=p^a\), \(p=2,3\), and \(e=v_\pi(p)\), every seed with the stated stability satisfies

\[
\delta_n\ge e\max(0,a-v_p(60)).
\]

Nevertheless \(Z_{V^{(m)}}=jP_m(j)\), so \(24\mid\dim V^{(m)}_{m+1}\). Thus perfectness of the critical seed pairing is strictly stronger than the desired divisibility and cannot be imposed universally. This conclusion retains the divided-Möbius-stability premise; it does not exclude every weaker integral structure.

## Exact integral genus-two criterion

Write the normalized elliptic form as

\[
f_V=\Delta^nZ_V
=\sum_{i=0}^{n}a_iE_4^{3(n-i)}\Delta^i,
\qquad a_n=P_V(0).
\]

The [genus-two derivation](../work/genus-geometry.md) applies Igusa's integral Witt-image theorem to prove the exact criterion

\[
\boxed{
\exists F\in M_{12n}(\operatorname{Sp}_4(\mathbb Z))_{\mathbb Z},\quad
W(F)=f_V\otimes f_V
\quad\Longleftrightarrow\quad
\frac{12}{\gcd(12,i)}\mid a_na_i\quad(0\le i\le n).
}
\]

Here \(W\) is restriction to a block-diagonal period matrix, and the \(i=0\) divisor is one. In particular, an integral normalized genus-two VOA partition function would imply \(12\mid nD^2\). This supplies the required factor of three and the dyadic condition when \(n\equiv2\pmod4\), but only parity when \(n\) is odd.

The loss is sharp even with both boundary factorizations: for every odd \(n\), the formal character \(j^n+6\) admits an integral genus-two Siegel lift with the correct separating and nonseparating boundaries, yet violates the full target. The [positive-spectrum construction](../work/nonunitary-route.md) also gives it nonnegative integral Virasoro-primary multiplicities in every degree. These are formal countermodels to the stated modular inference, not VOA counterexamples.

The missing arithmetic hypothesis is substantial. Carpi–Codogni's all-genus theorem provides complex Hodge sections and analytic sewing. It does not establish integral Fourier coefficients at two or three. Sewing uses inverse invariant Gram matrices; mode integrality alone does not make their contractions integral. The same paper rules out replacing every partition function by a stable Siegel modular form, so a universal appeal to the stable theta-series theorem is unavailable.

## One scalar retains the full arithmetic

The inherited complete trace state \(\tau_n\in V_2\), characterized by

\[
B(\tau_n,a)=\operatorname{Tr}_{V_n}o(a),
\]

satisfies \(\tau_n=(D/12)\omega\). Hence the actual operator \(A_n=o(\tau_n)|_{V_n}\) obeys

\[
A_n=\frac{nD}{12}I,\qquad
\mathcal T_2=\operatorname{Tr}A_n=\frac{nD^2}{12},\qquad
\mathcal T_3=\operatorname{Tr}(A_n^2)=\frac{n^2D^3}{144}.
\]

The [finite contraction formula](../work/critical-order.md#the-finite-contraction-to-control) retains three original grade-\(n\) coevaluations, both complete trace states, and their descendant corrections. An elementary valuation argument gives

\[
\boxed{\mathcal T_3\in\mathbb Z\quad\Longleftrightarrow\quad12\mid nD.}
\]

This is an exact reformulation, not a proof that the scalar is integral. It avoids requiring each coevaluation separately to preserve an integral lattice, which the preceding actual construction shows is too strong.

There is a useful precise interface with genus two. If \(\mathcal T_2\in\mathbb Z\), then \(\mathcal T_3\in\tfrac12\mathbb Z\). It is nonintegral exactly when \(n\) is odd and \(v_2(D)=1\). Indeed \(v_2(n)+2v_2(D)\ge2\) leaves only that case with \(2v_2(n)+3v_2(D)<4\); the three-primary denominator is already removed. Thus the remaining obstruction is the parity of \(2\mathcal T_3\). In the formal genus-two countermodel \(D\equiv6\pmod{24}\), this scalar is a half-integer.

Identifying the contraction with a selected genus-three sewing coefficient could expose the relevant identity, but would still require control of its arithmetic normalization. Neither its graph shape nor a complex sewing theorem supplies that control.

## Boundary of other general mechanisms

| Mechanism | Established result | Remaining requirement |
| --- | --- | --- |
| [Permutation OPE](../work/permutation-operation.md) | A positive Virasoro character supplies a positive bare-swap four-point block expansion. For even \(n\), \(j^n+1\) also passes exact bosonic crossing. | Genus-two or excited-twist amplitudes use actual three-point OPE tensors and their Gram contractions. The bare four-point test cannot detect the target. |
| [Borcherds and BRST](../work/brst-denominator.md) | The \(2n\)-th power of the scalar Borcherds lift has eta multiplier \(\chi_\eta^{nD}\), trivial exactly when the target holds. A background-charge critical BRST construction has the required coefficients as relative Euler indices. | Recentering its momentum shifts the bracket: the index at \(Q\) is \(D\), while the opposite momentum has zero cohomology. This construction does not give the required unshifted denominator or trivial multiplier. |
| [Tensor operation and indicator](../work/net-topology.md) | The defect satisfies \(\epsilon(V\otimes W)=a(W)\epsilon(V)+a(V)\epsilon(W)\). All higher tensor powers can lose precisely the odd-\(n\), \(D\equiv2\pmod4\) defect. | Lattice stabilization can erase the entire defect. Inserting both Casimir operators in a cyclic trace destroys the finite-order identity behind indicator integrality. |
| [Nonunitary structure](../work/nonunitary-route.md) | Strong-CFT conformal-vector changes, scalar conjugation, and connected graded locally free deformations preserve the character. Every residue occurs among positive integral formal Virasoro spectra. | A full VOA product or arithmetic constraint is needed; Virasoro positivity does not provide VOA unitarity or divisibility. |

## Research direction

The useful unresolved question is arithmetic control of a complete scalar sewing contraction, retaining the actual OPE tensor and all descendant terms. A universal perfect critical seed, ordinary tensor stabilization, the bare swap correlator, and the standard shifted BRST denominator are no longer viable substitutes for that question under the stated premises.

The next concrete geometric task is to determine whether integral genus-three factorization retains the missing odd-\(n\) dyadic bit, or whether the formal genus-two countermodel extends through that test as well. A positive modular result would still leave the separate task of deriving the required integrality from the VOA axioms. The [working status](../work/status.md) records the live work and source boundary. The goal remains active.
