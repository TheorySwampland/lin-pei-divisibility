# Lin–Pei divisibility research result

Updated 2026-10-28. **The specified universal proposition remains unresolved.** No counterexample satisfying all its VOA hypotheses has been constructed. Two research batches identify an actual finite genus-three Fourier moment whose integrality is exactly equivalent to the target, establish an exact genus-two criterion, and disprove two stronger proposed shortcuts using actual eligible VOAs. The new mathematical arguments are author derivations awaiting independent review.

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

## An actual genus-three Fourier moment

The [genus-three theorem](../work/genus-three-arithmetic.md) combines Carpi–Codogni's normalized vacuum section with the even-weight genus-three Teichmüller–Siegel correspondence. Every target VOA therefore supplies a canonical complex form

\[
F_{V,3}\in M_{12n}(\operatorname{Sp}_6(\mathbb Z))_{\mathbb C},
\qquad F_{V,3}|_{\mathrm{diag}}=f_V\otimes f_V\otimes f_V.
\]

Put \(w_{ij}=2\pi iz_{ij}\), where \(z_{ij}\) are the off-diagonal period entries, and let

\[
C_V=[w_{12}w_{13}w_{23}]F_{V,3},\qquad
\mathcal B_V=\operatorname{CT}(E_2Z_V)
=D-24\sum_{r=1}^{n}\sigma_1(r)\dim V_{n-r}.
\]

A block-\(\operatorname{SL}_2\) chain rule and the residue theorem for weight-two elliptic forms give

\[
\boxed{
\mathcal I_n(V):=
\operatorname{CT}_{q_1,q_2,q_3}
\frac{nC_V}{2(\Delta_1\Delta_2\Delta_3)^n}
=\frac{n^2\mathcal B_V^3}{144},
\qquad
\mathcal I_n(V)\in\mathbb Z
\Longleftrightarrow12\mid nD.
}
\]

This is a functional of the actual normalized genus-three form. Its [explicit Fourier sum](../work/genus-three-arithmetic.md#finite-fourier-expression) only uses indices \(T\ge0\) with \(0\le T_{ii}\le n\). Sign-change orbits replace its factor \(n/2\) by \(2n\) in the orbit sum. No arbitrary integral lattice, infinite denominator estimate, or assumed VOA unitarity enters its definition.

Full Fourier integrality would imply the stronger condition \(n\mathcal B_V^3/288\in\mathbb Z\), and this is false for an actual VOA. Gemünden–Keller's central-charge-72 example has \(\dim V_1=0\), \(\dim V_2=12\), and \(D=200\). It gives \(\mathcal B_V=-184\) and

\[
\operatorname{CT}\frac{C_V}{(\Delta_1\Delta_2\Delta_3)^3}
=-\frac{778688}{3},
\qquad
\mathcal I_3(V)=-389344.
\]

Thus no integral genus-three form can have even the same total diagonal restriction as this VOA's form. This disproves universal coefficientwise integral descent; it does not contradict Lin–Pei. Conversely, the formal odd-\(n\) countermodels \(j^n+6\) that pass the integral genus-two test have no integral genus-three lift. The selected normalization is essential: requiring every Fourier coefficient to be integral would reject an actual VOA as well.

The remaining assertion is integrality of \(\mathcal I_n(V)\) for every eligible \(V\). Its explicit evaluation and exact equivalence do not prove that assertion.

## Comparison with the critical trace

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

The [complete triangle comparison](../work/triangle-sewing.md) gives an exact scalar identity with actual VOA states. Put

\[
S=\sum_{r=1}^n\sigma_1(r)\dim V_{n-r},\qquad
\widetilde\tau_n=\tau_n-2S\omega=\frac{\mathcal B_V}{12}\omega.
\]

The identities \(\omega_1\omega=2\omega\) and \(B(\omega,\omega)=12n\) give

\[
\mathcal I_n(V)=\frac n2
B\!\left(\widetilde\tau_n,(\widetilde\tau_n)_1\widetilde\tau_n\right),
\qquad
\mathcal T_3=\frac n2B(\tau_n,(\tau_n)_1\tau_n).
\]

These equalities compare complete scalars; they do not identify individual period coefficients with uncorrected sewing terms. Their difference retains the exact contact contribution

\[
\mathcal T_3-\mathcal I_n
=n^2\left(\frac{SD^2}{2}-12DS^2+96S^3\right)
\equiv\frac{n^2DS}{2}\pmod{\mathbb Z}.
\]

The difference need not be integral before further arithmetic is proved. It is integral under the weaker condition \(\mathcal T_2\in\mathbb Z\), so on that branch the geometric and critical-state scalars detect the same remaining parity. The complete cubic only uses OPE data in grades through \(\max(n,2)\) and the original grade-\(n\) coevaluations.

The same note realizes \(S\) by finite Heisenberg mode traces and isolates \(n^2DS/2\) as a graded-swap contact. Removing that contact leaves the integer \(n^2[\binom D2S-12DS^2+96S^3]\). An explicit auxiliary Koszul Ward identity changes the presentation of \(S\), but does not make it vanish. Universal integrality of either complete cubic remains the unresolved assertion.

## Boundary of other general mechanisms

| Mechanism | Established result | Remaining requirement |
| --- | --- | --- |
| [Permutation OPE](../work/permutation-operation.md) | A positive Virasoro character supplies a positive bare-swap four-point block expansion. For even \(n\), \(j^n+1\) also passes exact bosonic crossing. | Genus-two or excited-twist amplitudes use actual three-point OPE tensors and their Gram contractions. The bare four-point test cannot detect the target. |
| [Borcherds and BRST](../work/brst-denominator.md) | The \(2n\)-th power of the scalar Borcherds lift has eta multiplier \(\chi_\eta^{nD}\), trivial exactly when the target holds. A background-charge critical BRST construction has the required coefficients as relative Euler indices. | Recentering its momentum shifts the bracket: the index at \(Q\) is \(D\), while the opposite momentum has zero cohomology. This construction does not give the required unshifted denominator or trivial multiplier. |
| [Tensor operation and indicator](../work/net-topology.md) | The defect satisfies \(\epsilon(V\otimes W)=a(W)\epsilon(V)+a(V)\epsilon(W)\). All higher tensor powers can lose precisely the odd-\(n\), \(D\equiv2\pmod4\) defect. | Lattice stabilization can erase the entire defect. Inserting both Casimir operators in a cyclic trace destroys the finite-order identity behind indicator integrality. |
| [Nonunitary structure](../work/nonunitary-route.md) | Strong-CFT conformal-vector changes, scalar conjugation, and connected graded locally free deformations preserve the character. Every residue occurs among positive integral formal Virasoro spectra. | A full VOA product or arithmetic constraint is needed; Virasoro positivity does not provide VOA unitarity or divisibility. |

## Research direction

The useful unresolved question is arithmetic control of a complete scalar sewing contraction, retaining the actual OPE tensor and all descendant terms. A universal perfect critical seed, ordinary tensor stabilization, the bare swap correlator, and the standard shifted BRST denominator are no longer viable substitutes for that question under the stated premises.

The next concrete task is an arithmetic identity for the selected finite Fourier sum \(\mathcal I_n(V)\), or a complete comparison with an integral scalar obtained from actual VOA products. The stronger full genus-three integrality premise is disproved, just as the universal perfect critical order is disproved. The [working status](../work/status.md) records the live work and source boundary. The goal remains active.
