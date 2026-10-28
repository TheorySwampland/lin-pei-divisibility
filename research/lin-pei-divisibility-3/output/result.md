# Lin–Pei divisibility research result

Updated 2026-10-28, after the fourth research batch. **The specified universal proposition remains unresolved.** No counterexample satisfying all its VOA hypotheses has been constructed. Every target character now has an arithmetic realization with a global integral model stable under the full formal-coordinate group. A genuine holomorphic Zhu primitive gives a finite recursion for the original trace source, while the Jacobi calculations reduce the remaining arithmetic to explicit complete traces and a critical parity. The required marked quadratic vanishing is still unproved. The new mathematical arguments are author derivations awaiting independent review.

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

## Character-preserving arithmetic specialization

The [arithmetic specialization theorem](../work/arithmetic-finite-presentation.md) proves that, for every target \(V\), there is a number field \(K\) and a VOA \(W_K\) such that \(W_K\otimes_K\mathbb C\) is strongly rational, holomorphic, and of CFT type, with

\[
c(W_K)=c(V),\qquad
\dim_K(W_K)_m=\dim_{\mathbb C}V_m\quad(m\ge0).
\]

Thus the full Lin–Pei proposition is equivalent to its restriction to number-field-defined VOAs. This is an equivalence for characters, not a claim that the original isomorphism class descends.

The proof uses finite singular OPE coefficients to construct a full model over a finite-type \(\mathbb Q\)-domain. Finitely many \(C_2\) and Zhu witnesses ensure finite \(C_2\)-quotient and \(A(\mathcal V)=R\), with \([\omega]=0\). Every characteristic-zero fiber is simple: a proper ideal's positive lowest grade would make \([\omega]\) act by a nonzero integer. Its normalized invariant form is then nondegenerate. Perfectness on each fiber makes every grade finite projective over the same ring, so specialization preserves every graded dimension. McRae's semisimple-Zhu rationality theorem supplies the remaining rationality hypothesis.

This does not establish good reduction at two or three. The [arithmetic descent theorem](../work/arithmetic-descent.md) strengthens the earlier obstruction: the actual current-level family below forces a residual pairing radical of rank at least \(744\), critical discriminant valuation at least \(744d\), and

\[
\operatorname{ann}_R[\omega]\subseteq\pi^dR,
\qquad d=e\bigl(v_p(m)-v_p(60)\bigr)>0.
\]

These bounds persist after ramification and are unbounded. Thus flat integral Zhu reduction and potentially simple reduction, under the stated divided-coordinate premise, cannot replace the selected scalar problem.

## A global conformal integral model

The [weight-scaling theorem](../work/conformal-dvr-seed.md) supplies a model over the full ring of integers \(\mathcal O_K\) of the arithmetic representative. It contains the original vacuum and conformal vector, is closed under every mode and all \(L_{\pm1}^{[a]}\), has finite projective grades, and has integral normalized invariant form.

The construction chooses finitely many quasiprimary strong generators, keeps \(\omega\) unchanged, and scales each other generator of weight \(h\) by \(A^h\). A single integer \(A\) clears the finite singular OPE coefficients because every such product has a strictly positive scaling gain. Integral Hasse translation, mode commutator/iterate identities, and the quasiprimary Möbius conjugation formula extend closure to every grade. The necessary conformal scalar is \(c/2=12n\), already integral.

No prime is inverted. Localizing at any prime above two or three gives precisely the conformal DVR seed used in the trace-discriminant construction. The pairing may be nonperfect, the reduction may be nonsimple, and the integral Zhu algebra may have the unavoidable torsion described above. The construction supplies the arithmetic source, not its desired cancellation.

The [full coordinate theorem](../work/integral-coordinate-action.md) strengthens this to an honest action of
\[
G(A)=\{a_1t+a_2t^2+\cdots:\ a_1\in A^\times\}
\]
for every coefficient algebra \(A\), including rings of characteristic two or three. Finite positive-coordinate data on the generators can be cleared by the same weight-scaling method. Exact coordinate covariance then propagates the action to every state. The unscaled stress transformation has the integral central term
\[
\frac c2\left(\frac{a_3}{a_1}-\frac{a_2^2}{a_1^2}\right)\mathbf1.
\]
This constructs a state sheaf on smooth relative curves, integral formal OPE and Hasse-translation stratification. The even grade-two replacement remains coordinate-compatible. Integral vacuum Hodge sections and sewing contractions do not follow; in positive characteristic the full Hasse structure cannot be replaced silently by an ordinary connection quotient.

## An exact Jacobi refinement

The [Jacobi specialization theorem](../work/jacobi-extraction.md) gives

\[
\boxed{
\operatorname{ev}_{z=0}J^{!,\mathbb Z}_{0,m}
=\left(j,\frac{12}{\gcd(12,m)}\right)\subseteq\mathbb Z[j].
}
\]

Here the domain consists of weight-zero, index-\(m\), weakly holomorphic Jacobi forms with integral Fourier coefficients. Taking \(m=n\), the target is therefore equivalent to existence of an integral index-\(n\) Jacobi refinement of \(Z_V\). The refinement can retain its uncharged leading term \(q^{-n}\).

Only a finite charged slice is needed for necessity. If \(\phi=\sum c(a,r)q^a\zeta^r\) specializes to \(Z_V\), then

\[
n\,\operatorname{CT}(E_2Z_V)=12\sum_{r>0}r^2c(0,r).
\]

Thus integrality of the nonzero-charge \(q^0\) coefficients suffices. An explicit rational refinement always exists with every negative power of \(q\) integral, but its two coefficients \(c(0,\pm1)\) retain the fraction \(nP_V(0)/12\). Negative-\(q\) integrality must not be confused with negative-discriminant integrality.

The actual genus-three form also supplies a bounded Fourier–Jacobi principal-part sum for the selected moment. Requiring each coefficient in that sum to be integral is still too strong: the existing \(c=72\) example disproves it. The remaining opportunity is an actual VOA construction of the rank-one refinement, or a cancellation theorem for the original scaled sum.

The [four-cycle construction](../work/twist-cubic-operation.md) preserves a useful dyadic test even though its scalar collision is nonlinear. For odd \(n\), its half-period scalar line has index \(15n\) and collision character \(Z_W\), where \(W\) is a specified two-cycle orbifold of \(V^{\otimes4}\). If \(a=P_V(0)\) and \(C=P_W(0)\), then

\[
C\equiv\frac{a^4+3a^2}{2}\pmod8,
\qquad 4\mid C\Longleftrightarrow4\mid a.
\]

The [exact charged-coefficient formula](../work/jacobi-extraction.md#one-exact-charged-coefficient) identifies the remaining arithmetic source. The first relevant odd-charge return passes through the original \(V_2\) pairing; even when \(V_1=0\), its weight-four term contains the genuine Griess tensor \(B(c,a_1b)\), with the explicit factor \(1/128\) in the stated branch convention. These are actual return maps, not idempotents. The twist gap bounds the finite sum but does not make its terms integral.

For the ternary part, the [symmetric three-twist construction](../work/jacobi-extraction.md#a-complementary-order-three-construction) gives a scalar complex Jacobi function of index \(8n\). The [cover normalization](../work/ternary-cover-normalization.md) now computes \(C_n=3^{-6n}\) in its specified geometric determinant, opposite-cap and ordered-branch convention. Thus \(3^{6n}\Phi_{\mathrm e}\) has electric collision \(aZ_V^3\), using an explicit integer multiplier. This comparison does not identify an independently normalized magnetic multiplication with the geometric intertwiner.

The [complete ternary source](../work/ternary-jacobi-source.md) retains all three intertwiners, both intermediate channels and the original pairings. Ward collection reduces its normalized moment to
\[
\widehat{\mathcal M}_{\mathrm e}
=\operatorname{Tr}_{(V^{\otimes3})_{3n}}o(\widehat v_2)-16naS_3
=\frac{2n}{3}a\,\operatorname{CT}(E_2Z_V^3),
\]
where \(S_3=\sum_{r=1}^{3n}\sigma_1(r)\dim(V^{\otimes3})_{3n-r}\). Its three-integrality is exactly the ternary target. The stress contact \(B(\omega_i,\widehat v_2)=8na/3\) remains on each sheet. Good-reduction cover charts and the new integral seed do not establish the required complete trace integrality.

For odd \(n\), the [complete dyadic collection](../work/dyadic-jacobi-source.md) identifies an actual involution-negative critical space in the endpoint \(B\), of dimension \(L_n=\frac12\dim B_{4n}\). Its weighted moment is \(5nL_n/2-30nS_H\), with \(S_H\) an explicit integer. Thus the residual assertion is evenness of \(L_n\). The literal collision state is
\[
\eta=\frac{5\omega_B-2\Omega_{\mathrm{adj}}-\Omega_{\mathrm{opp}}}{64},
\]
with the original current coevaluations retained. Under the stated genus-two integrality premise, the moment's half-class equals \(nq(t)\). Neither universal integrality of \(\eta\) nor a global order-four isometric square root is available; the latter is excluded using an actual VOA from the supplied research record.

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

## A selected cover source

The [cover theorem](../work/cover-descent.md) recovers the triangle from fourth jets on two hyperelliptic branches, with the quadratic contact retained. Let \(A_3,A_4\) be those fixed-diagonal period jets and

\[
U(q)=\sum_{r\ge0}\sigma_1(2r+1)q^r\in\mathbb Z[[q]]^\times.
\]

The actual finite cover functional is

\[
\mathcal K_n(V)=\frac n8\operatorname{CT}
\frac{q_3^{-1/2}U(q_3)^{-1}(A_3-A_4)}
{(\Delta_1\Delta_2\Delta_3)^n}
=-\frac{n^2\beta^2E}{144},
\]

where \(\beta=\mathcal B_V\), \(S=\sum_{r=1}^n\sigma_1(r)\dim V_{n-r}\), and

\[
S_{\mathrm{even}}=\sum_{r=1}^{\lfloor n/2\rfloor}\sigma_1(r)\dim V_{n-2r},
\qquad E=D+24S-48S_{\mathrm{even}}\equiv D\pmod{24}.
\]

Its integrality is also equivalent to the full target. Eight transposition twists therefore supply enough geometric information, although double covers do not dominate genus-three moduli. The [operator comparison](../work/twist-cubic-operation.md) realizes \(E\) as a finite integer-spectrum odd-oscillator trace on the same auxiliary complex used for \(\beta\).

The unresolved statement is the required factor of eight in this normalized branch difference. The Heisenberg determinant, fixed-period coordinate transport, descendant terms and original coevaluations remain. A complex cover correspondence or a factor in a period-map Jacobian does not establish the required divisibility.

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

## A bounded marked discriminant class

The global integral model just constructed supplies conformal DVR seeds for an arithmetic representative of every original character. The [complete discriminant trace map](../work/discriminant-trace.md) sends the original grade-\(n\) coevaluation class to \(t=[\tau_n]\) in the grade-two discriminant. Its exact annihilator is

\[
\operatorname{Ann}_R(t)=\{a\in R:aD/12\in R\}.
\]

Thus the image has bounded \(12\)-torsion even when the original Gram conductor is unbounded. The local target is \(nt=0\), not the stronger condition \(t=0\).

The [quadratic construction](../work/discriminant-quadratic.md) makes grade two even by replacing an existing seed \(S\) with \((S\cap\operatorname{Vir}(\omega))+2S\). The resulting finite quadratic module has

\[
nq(t)=\frac{n^2D^2}{24}\pmod R,
\qquad
nq(t)=0\Longleftrightarrow nD/12\in R
\]

at each relevant prime. Under the weaker premise \(\mathcal T_2\in R\), this quadratic value is the fractional part of the full cubic \(\mathcal T_3\). The model-existence hypothesis has now been discharged after character-preserving arithmetic specialization. Neither nonsingularity nor ordinary isotropic gluing proves vanishing of the marked value. A holomorphic OPE relation or marked nullhomotopy is the missing input.

## A finite holomorphic trace relation

The [holomorphic source theorem](../work/holomorphic-trace-source.md) uses more than the critical trace-state identity. An actual Zhu witness can be cleared in the global seed:
\[
\alpha\omega=\sum_i u_i\circ v_i,\qquad 0\ne\alpha\in\mathcal O_K.
\]
For each physical grade \(m\), it gives the exact integral recursion
\[
\boxed{\alpha m\,\mathsf c_m
=\sum_{i,s=1}^{m}s\,\mathsf T_{i,s}^{(m)}(\mathsf c_{m-s}),}
\]
where \(\mathsf c_m\) is the original invariant-form coevaluation and each transfer is an explicit pair of actual modes and full adjoints. The transfers are also chain maps on the finite mode-path complexes. The resulting bound \(\alpha^m m!\mathsf c_m\in S_m\otimes S_m\) is derived from this literal source.

The weight-two observation gives a relation for \(\alpha n t_n\). Transport to a lower grade retains an explicit Ward commutator restoring the energy difference; it is not legitimate to drop that term or substitute a conformal-line formula at lower grades. The nonunit \(\alpha\) may have arbitrarily deep valuation, so this relation does not yet prove \(nt_n=0\).

The [finite nodal carrier](../work/integral-nodal-source.md) supplies the actual complex
\[
[S_n\otimes S_n\longrightarrow\operatorname{End}(S_n)]
\longrightarrow[S_2\longrightarrow S_2^*],
\]
with its complete OPE chain map, an explicit relative cycle realizing conductor cancellation, and the retained quadratic evaluation. The full derived bar construction keeps Zhu torsion and all module channels; holomorphicity makes it generically acyclic. An integral geometric comparison with nodal or elliptic coinvariants remains missing.

The [sphere construction](../work/holomorphic-vacuum-nullhomotopy.md) also gives a literal integral primitive \(dh_n=c_n-Dc_0\), with a coherent symmetric square and the correction \(h_n\otimes h_n\). Its marked evaluation has primary condition \(6\mid nD\) and secondary condition \(12\mid nD\); the construction does not force either condition. Integral vacuum projectivity holds in its torsion-free exact category, but the attempted marked self-extension is integral only when the target already holds.

For \(V_1=0\), a further [integral primary operation](../work/marked-quadratic-relation.md) exists at two:
\[
b_4(s)=2\pi_4(s_{-1}s)\in S_4\cap\mathcal P_4,\qquad
F_{b_4(s)}\equiv-(\theta+n)F_{s_1s}\pmod2.
\]
Its explicit descendant formula uses only odd denominators. The odd-\(n\) modular parity restriction still permits an \(E_4\) constant, so this operation does not annihilate the marked class.

## Boundary of other general mechanisms

| Mechanism | Established result | Remaining requirement |
| --- | --- | --- |
| [Permutation OPE](../work/permutation-operation.md) | A positive Virasoro character supplies a positive bare-swap four-point block expansion. For even \(n\), \(j^n+1\) also passes exact bosonic crossing. | Genus-two or excited-twist amplitudes use actual three-point OPE tensors and their Gram contractions. The bare four-point test cannot detect the target. |
| [Borcherds and BRST](../work/brst-denominator.md) | The \(2n\)-th power of the scalar Borcherds lift has eta multiplier \(\chi_\eta^{nD}\), trivial exactly when the target holds. A background-charge critical BRST construction has the required coefficients as relative Euler indices. | Recentering its momentum shifts the bracket: the index at \(Q\) is \(D\), while the opposite momentum has zero cohomology. This construction does not give the required unshifted denominator or trivial multiplier. |
| [Tensor operation and indicator](../work/net-topology.md) | The defect satisfies \(\epsilon(V\otimes W)=a(W)\epsilon(V)+a(V)\epsilon(W)\). All higher tensor powers can lose precisely the odd-\(n\), \(D\equiv2\pmod4\) defect. | Lattice stabilization can erase the entire defect. Inserting both Casimir operators in a cyclic trace destroys the finite-order identity behind indicator integrality. |
| [Nonunitary structure](../work/nonunitary-route.md) | Strong-CFT conformal-vector changes, scalar conjugation, and connected graded locally free deformations preserve the character. Every residue occurs among positive integral formal Virasoro spectra. | A full VOA product or arithmetic constraint is needed; Virasoro positivity does not provide VOA unitarity or divisibility. |

## Holomorphicity and the remaining construction

The [critical OPE countermodel](../work/cubic-ope-identity.md) shows why the full trace-state identity cannot be the only use of holomorphicity. The actual strongly rational affine VOA \(L_{63}(E_8)\) has \(c=168=24\cdot7\), satisfies \(\tau_7=(D_7/12)\omega\), and has

\[
D_7=14591329587200\equiv8\pmod{12}.
\]

Its selected cubic has denominator nine. It is nonholomorphic, so it does not refute the target; it rules out deducing the result from generic rationality, Jacobi identities and that trace-state identity alone.

The [effective-central-charge theorem](../work/extension-effective-charge.md) restricts a broad counterexample mechanism. Every full conformal inclusion \(U\subset W\) of strongly rational complex VOAs satisfies

\[
h_{\min}(U)=h_{\min}(W).
\]

Thus \(-24h_{\min}\ge0\) is additive under tensor products and unchanged along such inclusions. A negative-minimum seed cannot reach a holomorphic CFT-type VOA through strongly rational tensor stabilization, rational coset pairing or a finite chain of these inclusions. The argument uses full one-point branching and the positive modular \(S\)-column, allowing dependent ordinary characters and degenerate minima. It does not prove unitarity or eliminate minimum-zero nonunitary seeds.

Several other branches now locate narrower gaps. [Integral third jets](../work/selected-jet-descent.md) can still yield a half-integral selected moment. [Mode Morita identities](../work/mode-morita-trace.md) and [modular mode transitions](../work/modular-mode-transition.md) retain actual normalization or Gram costs. [Rank-one holomorphic sewing](../work/holomorphic-constraint.md) requires a common integral structure for both section and functional; separate lattice choices do not cancel denominators. [Boundary indices](../work/boundary-index.md) and the ordinary [all-genus coinvariant theory](../work/stable-sewing.md) forget the relevant graded dimensions.

The [annulus construction](../work/annulus-index.md) gives a genuine determinant line and Fredholm determinant carrying the defect, but their required twelfth-root descent remains unproved. The [screening construction](../work/brst-screening-repair.md) and [finite BRST homotopy](../work/brst-shift-repair.md) repair the centered charge using actual operators; the new differential changes the physical index, so this is not yet a denominator construction for the original character.

The fourth batch adds actual Tate sources at [three](../work/ternary-tate-source.md) and [four](../work/dyadic-tate-source.md), with selected evaluations matching the marked residue. Ordinary norm-nullity and scalar cyclic descent are stronger than the needed assertions. The [global quadratic transfer](../work/global-quadratic-reciprocity.md) can make the unmarked discriminant metabolic while preserving the actual mark, so ordinary Witt or Gauss cancellation gives no vanishing.

The [ghost supersymmetry construction](../work/ghost-supersymmetric-index.md) now has a relative BRST deformation retract preserving each momentum and the required index \(D\). Its quartet preserves the original eta phase; the hidden \(N=2\) completion does not supply the needed weak Jacobi genus. The [physical bracket calculation](../work/screened-physical-bracket.md) proves that the original screened binary bracket fails Jacobi for even \(n\ge4\) with nonabelian \(V_1\). The [odd descendant map](../work/odd-screening-descendant.md) is now explicit on the full critical space, with its nonconstant eigenvalues and arithmetic normalization retained.

The [third-batch record](../work/batch-3.md) identifies all fourteen branches and their delegated work. These results refine possible proof and counterexample constructions; none is promoted to a resolution of the universal assertion.

The [fourth-batch record](../work/batch-4.md) links the new constructions and the precise remaining premises. Provider-capacity failures were handled by preserving saved work and checking live child status; they are not mathematical obstructions or evidence of completion.

## Research direction

The useful unresolved question is arithmetic control of a complete scalar sewing contraction, retaining the actual OPE tensor and all descendant terms. A universal perfect critical seed, ordinary tensor stabilization, the bare swap correlator, and the standard shifted BRST denominator are no longer viable substitutes for that question under the stated premises.

The next concrete task is a compatible marked quadratic evaluation of the finite holomorphic trace relation, including its nonunit clearing factor and Ward correction, or an integrality argument for the normalized complete Jacobi traces. Character-preserving specialization and full coordinate-compatible integral models now supply the local arithmetic source for every target character. The missing step is global holomorphic cancellation, not existence of a local model. Perfectness, simple reduction and full Fourier integrality remain unavailable shortcuts. The [working status](../work/status.md) records the live work and source boundary. The goal remains active.
