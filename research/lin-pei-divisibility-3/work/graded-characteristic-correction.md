# A quadratic characteristic correction on the physical grading source

Research date: 2026-10-28. The corrected operator source admits an actual characteristic construction on the full sphere residue chains. Decorate the original critical coevaluation by an integral endomorphism \(A\). The labelled square homotopy then has the incoming vacuum coefficient \(e_2(A)\), and its quartic comparison has the exact residual \(-2e_2(A)^2e^{\otimes4}\). Newton's identity supplies an integral chain correction, rather than a division by two in the coefficient ring.

For the complete corrected operator \(\Omega_n(a,b)\), its lower odd contacts change \(e_2(A)\) by an explicit multiple of \(24n\). An integral incoming norm correction therefore replaces the residual by the square of the full second super-characteristic coefficient. This is an operation on the actual labelled current source, with the original critical dual legs and all state terms retained. The physical-grading cell fills its stress-period ambiguity. It does not fill the remaining split vacuum contact.

The resulting selected contact is still the marked dyadic half-class. No new vanishing theorem or monic relation for \(nD/12\) is proved. These are author derivations awaiting independent review.

## Physical normalization and exact source

Use an eligible number-field representative of the original character and its integral conformal seed over a dyadic DVR \(R\), with fraction field \(K\). Put

\[
c=24n,\qquad P=S_n,\qquad D=\operatorname{rank}_R P,
\qquad \rho_n(a)=a_1|_{P_K}.
\]

The [saturated conformal source](selected-conformal-saturation.md) is

\[
L_n=R\omega+6nJ(S_2),\qquad J=2I-TL_1,\qquad
m(a,b)=\frac{a_1b+b_1a}{4}.
\]

It is closed under this actual symmetric half-product and has an integral projection onto \(R\omega\). Write

\[
b_0(a,b)=\frac{B(a,b)}{12n}\in R.
\tag{1}
\]

This is a convenient integral scalar on the specified source. The physical form remains \(B\), and its selected Gram complex is still

\[
[R\omega\xrightarrow{\,12n\,}R\omega^*].
\tag{2}
\]

In particular, the complete trace-form maps remain

\[
B(K_na,b)=\operatorname{Tr}_P\rho_n(a)\rho_n(b),
\qquad K_n\omega=\frac{nD}{12}\omega,
\]

\[
H_n=2K_n+\frac{\beta}{12}I,\qquad
\operatorname{str}\Omega_n(a,b)=B(H_na,b).
\tag{3}
\]

The adjoint defining \(K_n\) is the original full descendant sum

\[
\Phi_n(X)=(-1)^n\sum_{i,j,k\ge0}(-1)^j
(L_1^{[k]}Xu_i)_{2n-j-k-3}L_1^{[j]}u^i,
\qquad K_n=\Phi_n\rho_n.
\tag{4}
\]

Neither the inverse physical Gram legs nor the divided descendants in (4) are replaced.

For

\[
\Sigma=\sum_{r=1}^n\sigma_1(r)\operatorname{rank}S_{n-r},
\qquad M=2\Sigma,
\]

the [corrected finite source](trace-form-characteristic.md#a-finite-integral-operator-valued-realization) has even block

\[
A=A_n(a,b)
=\rho_n(a)\rho_n(b)+\rho_n(b)\rho_n(a)+o(m(a,b))
\in\operatorname{End}_R(P)
\tag{5}
\]

and odd block \(gI\) on a rank-\(M\) module of actual lower grades, where

\[
g=B(a,b)=12n\,b_0(a,b).
\tag{6}
\]

The current correction is contained in \(J\), the symmetric half-product and both ordered zero-mode insertions. The lower-grade copies have their original multiplicities \(2\sigma_1(r)\). This construction applies when currents are present, and specializes without alteration when \(V_1=\mathcal P_2=0\).

## A characteristic coefficient with every lower contact

For an integral endomorphism \(A\), set

\[
p_j=\operatorname{Tr}_P(A^j),\qquad
\det(1+zA)=\sum_{j\ge0}e_j(A)z^j.
\]

In particular,

\[
2e_2(A)=p_1^2-p_2.
\tag{7}
\]

The coefficient \(e_2(A)\) is defined integrally as the trace of \(\Lambda^2A\). Equation (7) is an identity proving that its doubled value has the displayed form; it is not a prescription to invert two. These exterior operations commute with base change by their defining tensor quotient; see [the Stacks Project's construction of exterior powers](https://stacks.math.columbia.edu/tag/01CF).

Define the full second super-characteristic coefficient

\[
\mathcal C_2(a,b)
=[z^2]\frac{\det(1+zA)}{(1+zg)^M}.
\]

Direct expansion gives

\[
\boxed{
\mathcal C_2
=e_2(A)-Mgp_1+\binom{M+1}{2}g^2
=e_2(A)+24n\,U(a,b),
}
\tag{8}
\]

where the exact integral contact is

\[
\boxed{
U(a,b)=
-\Sigma\,b_0(a,b)p_1
+6n\Sigma(2\Sigma+1)b_0(a,b)^2.
}
\tag{9}
\]

Thus the passage from the even critical block to the full corrected source is controlled integrally on all of \(L_n\times L_n\), not only at the conformal input. No current or primary trace is set to zero in (5), (8) or (9).

At \(a=b=\omega\), write

\[
f=n(2n+1),\qquad g=12n.
\]

Then \(A=fI_P\), and

\[
\boxed{
\mathcal C_2(\omega,\omega)
=f^2\binom D2+24n
\left[-\Sigma Df+6n\Sigma(2\Sigma+1)\right].
}
\tag{10}
\]

The second term is the complete lower contact. For odd \(n\), the parity of (10) is \(\binom D2\bmod2R\).

The finite exterior construction itself does not identify the physical inherited antisymmetric pairing with a determinant pairing. Under \(u\wedge v\mapsto u\otimes v-v\otimes u\), the former is twice the latter. Any comparison through the two-copy antisymmetric state space must retain that factor. The chain construction below uses the original literal duals and does not divide that physical pairing.

## Decoration of the actual square homotopy

Let \(C_\bullet\) be the full sphere current complex, with its collision and endpoint residues, and put

\[
e=\varphi_0\otimes\mathbf1.
\]

Choose a basis \(u_i\) of \(P\), its literal dual \(\varphi_i\), and the corresponding matrix units \(E_{ij}\). The invariant form identifies each \(\varphi_i\) with the original inverse-Gram state; perfection of the seed is not assumed.

For any \(A\in\operatorname{End}_R(P)\), form the actual chains

\[
c_A=\sum_i\varphi_i\otimes Au_i,
\qquad
h_A=\sum_i[Au_i;-1;\varphi_i;\mathbf1].
\]

Their full source differential is

\[
dh_A=c_A-p_1e.
\tag{11}
\]

The labelled version is

\[
\widetilde c_A=\sum_{i,j}(\varphi_i\otimes Au_j)\otimes E_{ij},
\]

\[
\widetilde h_A=\sum_{i,j}[Au_j;-1;\varphi_i;\mathbf1]\otimes E_{ij},
\qquad
d\widetilde h_A=\widetilde c_A-e\otimes A.
\tag{12}
\]

These formulas are basis independent: the labels are the trace-dual coevaluation of the same critical endomorphism module. No module homomorphism property is required of \(A\). Its images \(Au_j\) are actual integral grade-\(n\) states, so every displayed current chain exists in the original source.

Use the complete cyclic totalization and signs of [physical-grading-secondary-contact.md](physical-grading-secondary-contact.md). Let \(\mathcal K_{r,A}\) be the existing scalar \(r\)-fold sphere ladder from (11). Let \(\mathcal K_{r,A}^{\rm lab}\) be the same ladder from (12), followed by cyclic label closure \(\operatorname{Tr}(X_1\cdots X_r)\). Their endpoint identities are

\[
\mathscr D\mathcal K_{r,A}
=c_A^{\otimes r}-p_1^r e^{\otimes r},
\]

\[
\mathscr D\mathcal K_{r,A}^{\rm lab}
=\mathscr R_{r,A}-p_r e^{\otimes r}.
\tag{13}
\]

Here \(\mathscr R_{r,A}\) is the actual cyclic reconnection of the primal \(Au_j\) legs, while every original dual leg stays in place.

For \(r=2\), let \(E_2=(e^{\otimes2})_{(-1,0)}\); its incoming norm is \(\mathscr D E_2=2e^{\otimes2}\). Equations (7) and (13) give the exact chain identity

\[
\boxed{
\mathscr D\left(
\mathcal K_{2,A}^{\rm lab}-\mathcal K_{2,A}
-e_2(A)E_2
\right)
=\mathscr R_{2,A}-c_A^{\otimes2}.
}
\tag{14}
\]

This realizes the quadratic characteristic coefficient on the actual current-chain source. Its incoming vacuum coefficient is part of the specified primitive. Omitting it would change its differential.

## The quartic correction is integral by Newton's identity

Put \(E_4=(e^{\otimes4})_{(-1,0)}\), so \(\mathscr D E_4=4e^{\otimes4}\). The fourth Newton identity reads

\[
p_4=p_1^4-4p_1^2e_2+2e_2^2+4p_1e_3-4e_4.
\]

Consequently

\[
k_A=p_1^2e_2-e_2^2-p_1e_3+e_4
=\frac{p_1^4-p_4-2e_2^2}{4}\in R.
\tag{15}
\]

The polynomial expression on the left defines \(k_A\) integrally. Substitution in (13) gives

\[
\boxed{
\mathscr R_{4,A}-c_A^{\otimes4}
=
\mathscr D\left(
\mathcal K_{4,A}^{\rm lab}-\mathcal K_{4,A}-k_AE_4
\right)
-2e_2(A)^2e^{\otimes4}.
}
\tag{16}
\]

Over a general dyadic DVR, the square on \(e_2(A)\) is essential. Frobenius on its residue field is not silently identified with the identity.

The full corrected source has an equally explicit formula. By (8),

\[
\frac{\mathcal C_2^2-e_2^2}{2}
=24n\,Ue_2+288n^2U^2\in R.
\]

Set

\[
k_\Omega
=k_A-24n\,Ue_2-288n^2U^2.
\tag{17}
\]

Then the same original cyclic endpoints satisfy

\[
\boxed{
\mathscr R_{4,A}-c_A^{\otimes4}
=
\mathscr D\left(
\mathcal K_{4,A}^{\rm lab}-\mathcal K_{4,A}
-k_\Omega E_4
\right)
-2\mathcal C_2(a,b)^2e^{\otimes4}.
}
\tag{18}
\]

Thus the lower odd source is retained by an explicit integral incoming norm correction. Formula (18), with (5), (9), (12) and (17), is the desired actual characteristic operation on the complete corrected source. It is stronger than identifying a numerical parity: it specifies its primal states, original duals, labels, finite current homotopies and exact vacuum correction.

## Effect of the physical grading cell

The actual [Euler-insertion refinement](physical-grading-sphere-source.md) attaches the physical stress cell \(b\) with

\[
db=q_\omega,\qquad q_\omega=Q(\omega,1;\varphi_0).
\tag{19}
\]

The [explicit secondary comparison](physical-grading-secondary-contact.md) supplies finite integral primitives for the square, quartic and alternating-vacuum periods involving \(q_\omega\). In particular, the whole sphere ladder variation under \(h_A\mapsto h_A+r q_\omega\) is a boundary in the refined cyclic source. Formula (18) is compatible with those source homotopies.

This compatibility does not make its vacuum contact zero. Sphere evaluation extends across the physical cell with \(b\mapsto0\), and the vacuum inclusion still splits it. Therefore

\[
R/4R\,[e^{\otimes4}]
\]

remains an actual direct summand of the quartic Tate homology. Every stress-cell correction has zero projection to this summand. Projecting (18) gives the unchanged class

\[
-2\mathcal C_2(a,b)^2[e^{\otimes4}].
\tag{20}
\]

Multiplication by \(n\) is retained for the original marked transport. Its selected quarter-return is

\[
-\frac n2\mathcal C_2(\omega,\omega)^2\pmod R.
\tag{21}
\]

On the remaining branch \(n\) odd, \(D\) even, equation (10) and the integer parity \(\binom D2^2\equiv\binom D2\bmod2\) identify (21) with

\[
-\frac n2\binom D2
=\frac{nD}{4}
=\frac{n^2D^2}{24}
=nq(t)
\pmod R.
\tag{22}
\]

These equalities are dyadic and use \(D\) even. The usual comparison with the complete cubic additionally retains the premise \(\mathcal T_2=nD^2/12\in R\). No ternary statement is inferred from this characteristic calculation.

The actual second-order nature is visible directly. Reducing the stress block modulo two and shifting \(L_0\) by a scalar parameter \(s\) gives

\[
2(L_0+s)^2+(L_0+s)=L_0+s.
\]

For \(A_0=nI_P\),

\[
e_2(A_0+sI)-e_2(A_0)
=(D-1)s\operatorname{Tr}A_0+\binom D2s^2
=\binom D2s^2
\quad\bmod2.
\tag{23}
\]

The linear coefficient vanishes. A square-zero stress extension alone cannot observe the term in (23). Formula (14) supplies its actual second-order norm contact, and (18) supplies its quartic placement. No existence of a full VOA module deformation over \(R[s]\) is inferred from this polynomial calculation.

## The decorated physical cell has an explicit Ward defect

The Euler-relative construction supplies a cell \(b_c\) for every degree-zero source \(c\), with \(db_c=J(c)\). It also contains the exact transfer of (11). Define

\[
\mathfrak a_A
=\sum_i\frac{z_1}{z_2}\,
\omega\otimes Au_i\otimes\varphi_i\otimes\mathbf1.
\]

The complete two-current differential and the degree-three relative element \(\beta_{h_A}=(0,h_A)\) satisfy

\[
d_2\mathfrak a_A=J(c_A)-p_1q_\omega,
\qquad
d_{\rm E}\beta_{h_A}
=b_{c_A}-p_1b-\mathfrak a_A.
\tag{23a}
\]

These are the [critical grading-cell transfer](physical-grading-sphere-source.md#the-critical-grading-cell-transfer-retains-its-ward-value) with the actual integral states \(Au_i\). If
\(e_1[u;m;\varphi;v]=\varphi(u_mv)\) is the original raw endpoint observation, its exact value is

\[
\boxed{e_1d_2\mathfrak a_A=np_1.}
\tag{23b}
\]

The normalized physical mode bar sends \(\mathfrak a_A\) to zero: its Euler arrow is the scalar identity \(n\,\mathrm{id}_n\), or the zero arrow at the vacuum. Its raw value (23b) nevertheless remains. This supplies a finite source witness for the evaluator discrepancy, rather than merely a scalar obstruction after quotienting.

For the full corrected source, replacing \(p_1\) by its supertrace changes \(np_1/4\) by
\[
\frac{nMg}{4}=6n^2\Sigma\,b_0(a,b)\in R.
\]
At \(a=b=\omega\), the residual odd-\(n\), even-\(D\) branch therefore retains
\[
\frac14e_1d_2\mathfrak a_A
=\frac{n^2(2n+1)D}{4}
=nq(t)\pmod R.
\tag{23c}
\]

Thus the same actual physical cell that removes the linear stress extension carries a specified nonintegral fractional observation before normalization. A quadratic evaluator must extend across (23a) with that contact retained. Assigning zero to every normalized scalar bar does not construct such an extension.

## The holomorphic circle row requires an exterior state contact

The characteristic operation (14) is a genuine current-chain construction, but its matrix identity alone does not use holomorphicity. The additional full-state input is the integral witness
\[
\alpha\omega=\sum_i u_i\circ v_i,\qquad 0\ne\alpha\in R.
\]
The [actual exterior lift](dyadic-exterior-correction.md#the-diagonal-operation-has-a-circle-contact) makes its required correction explicit. For a homogeneous \(u\) of weight \(h\), set
\[
\Delta u=u\otimes\mathbf1+\mathbf1\otimes u,\qquad
\kappa(u,v)=((T+h)u)\otimes v+v\otimes((T+h)u).
\]
Then the literal two-copy state identity is
\[
(\Delta u)\circ(\Delta v)=\Delta(u\circ v)+\kappa(u,v),
\]
and hence
\[
\alpha\Delta\omega
=\sum_i(\Delta u_i)\circ(\Delta v_i)-\sum_i\kappa(u_i,v_i).
\tag{23d}
\]

For \(U_{i,s}=(u_i)_{\operatorname{wt}u_i-1-s}\) and the analogous \(V_{i,s}\), its exact contact trace on the full negative-flip module \(\mathcal A_{2n}\) is
\[
\operatorname{Tr}_{\mathcal A_{2n}}
o\!\left(\sum_i\kappa(u_i,v_i)\right)
=-2\sum_i\sum_{j=1}^{n}
j\,\operatorname{Tr}_{S_{n-j}}
(V_{i,-2j}U_{i,2j}-U_{i,-2j}V_{i,2j}).
\tag{23e}
\]

All intermediate physical grades and the original current and primary modes remain. The full balanced-circle return adds another finite sum; neither that sum nor the half of (23e) is known to be even. The clearing scalar \(\alpha\) need not be a unit. Thus (23d) is a real holomorphic relation available for the characteristic comparison, but it does not presently annihilate (20).

The middle piece \(\Lambda^2P\subset\mathcal A_{2n}\) is only a graded summand. Modes move it into other grade pairs. Its physical dual still contains the factor two described after (10). Consequently applying an ordinary exterior functor to the zero-mode matrix identity cannot replace the state relation (23d), its complete returns, or its pairing normalization.

## The finite differential carrier keeps the selected value

The [finite differential construction](cofinite-logarithmic-operator.md#a-uniform-carrier-for-the-bounded-dual-value) gives

\[
\mathscr D_A=A[\delta;\Theta],\quad
A=R[[q]],\quad
\mathsf Q_{12}
=
\left(\mathscr D_A/\langle12,G(\delta)\rangle_{\rm two\text{-}sided}\right)
\otimes_{\mathscr D_A}^{\mathbf L}\mathsf C_A(S),
\]

\[
G(t)=t(t-1)(t-2)(t-3).
\tag{24}
\]

The source has finite \(A/12A\)-module zeroth homology. Its actual mark is \(\omega=\nabla_{\rm raw}\mathbf1\), and the raw evaluator gives

\[
[q^n]\overline{\mathsf Z}(\omega)=nD\bmod12R.
\tag{25}
\]

The maps preserve the original module triangle and all Ward terms. The extra polynomial rows in (24) are evaluation relations; they are not newly declared current boundaries.

Equations (14) and (18) construct a characteristic correction on an explicitly labelled actual source. The next construction compares it with a genuine Ward-column representative in (24). Descending its characteristic operation through the actual relations, with the specified coefficient functional and physical Gram factor \(12n\), is still required before it can prove the vanishing of (25). Finiteness of (24) does not create that descent. Nor may its scalar coefficient duality be substituted for physical invariant-form duality.

## An actual Ward column lifts the selected characteristic source

The child [physical adjoint construction](physical-critical-adjoint.md#an-actual-quadratic-ward-state-for-the-corrected-stress-evaluation) supplies the finite integral state
\[
\Xi_H
=(2\nabla_{\rm raw}^2+\nabla_{\rm raw}-24nS_1)\mathbf1
=2U+4T\omega+(5-8S_1)\omega
-8n(S_3+2S_1)\mathbf1,
\tag{26}
\]
where \(U=L_{-2}^2\mathbf1\) and \(S_k=\sum_{r\ge1}\sigma_k(r)q^r\). It is a literal representative of
\((2\delta^2+\delta-24nS_1)[\mathbf1]\) in (24), and
\[
\mathsf Z(\Xi_H)=(2\Theta^2+\Theta-24nS_1)P.
\tag{27}
\]
Its selected coefficient is the full corrected value \(12n\nu\).

There is a useful finite operator realization of this very column, beyond equality of its scalar trace. For any finite-state series \(u(q)=\sum_ru_rq^r\), the selected coefficient can be packed into the block operator
\[
\mathfrak o_n(u)
=\bigoplus_{m=0}^n o(u_{n-m})|_{S_m}
\quad\text{on}\quad
\mathscr U_n=\bigoplus_{m=0}^nS_m.
\]
This is an integral linear construction on actual representatives, and
\(\operatorname{Tr}\mathfrak o_n(u)=[q^n]\mathsf Z(u)\).
It is not asserted to descend as an endomorphism-valued map through Ward relations.

Let \(C=\mathfrak o_n(\Xi_H)\). Its exact blocks, obtained from the actual normal-product zero mode, are
\[
\boxed{
C|_{S_n}
=fI+4\sum_{s=1}^nL_{-s}L_s,
}
\tag{28}
\]
\[
\boxed{
C|_{S_m}
=-8\left[
m\sigma_1(n-m)
+n\bigl(\sigma_3(n-m)+2\sigma_1(n-m)\bigr)
\right]I
\quad(m<n).
}
\tag{29}
\]
Every descendant return in (28) remains. The lower blocks (29) retain the complete vacuum and \(L_0\) contacts. All these operators are self-adjoint for the original grade-wise physical \(B\).

Let \(F\) be \(fI\) on \(S_n\) and zero on the other grades. Then
\[
C=F+4E,\qquad E\in\operatorname{End}_R(\mathscr U_n),
\qquad
\operatorname{Tr}C=12n\nu.
\]
Exterior polarization gives the exact integral comparison
\[
\boxed{
e_2(C)-e_2(F)
=4\left(\operatorname{Tr}F\,\operatorname{Tr}E-\operatorname{Tr}(FE)\right)
+16e_2(E).
}
\tag{30}
\]
The second characteristic coefficient of the actual Ward-column operator consequently differs by a specified multiple of four from that of the corrected critical block. Combining (30) with (8) retains the full lower odd \(\Omega\) correction as well.

This operator comparison has a finite chain realization. Apply (11)–(13) to the direct sum of the actual grades in \(\mathscr U_n\), keeping matrix labels within each grade block. Every individual source chain then has total degree zero; the cyclic closure still gives \(\operatorname{Tr}C^j\). The resulting \(c_C,h_C\) and their labelled versions are linear in \(C\).

For any even degree-zero cycles \(x,y\), put
\[
\mathcal V(x,y)
=4yxxx+16yyxx+8yxyx+64yyyx+64yyyy.
\]
The actual fourfold cyclic norm satisfies
\[
\boxed{N_4\mathcal V(x,y)=(x+4y)^{\otimes4}-x^{\otimes4}.}
\tag{31}
\]
The two-\(y\) words have a length-four orbit and a length-two orbit; the coefficient \(8\) supplies the latter's stabilizer factor. The all-\(y\) term has stabilizer four. Thus every coefficient in (31) is integral at two.

Take \(x=c_F,y=c_E\), or their block-labelled versions followed by cyclic label closure. Equation (31) supplies an explicit incoming norm between the actual Ward-column quartic source and the \(F\) quartic source. Their scalar and labelled endpoints are therefore compared by actual finite current chains and integral norm chains, with all descendant and lower-grade blocks retained. The selected \(\Omega\) characteristic contact is transported to a representative of the finite differential carrier without inserting a perfect pairing.

This does not yet define a characteristic operation on \(H_0\mathsf Q_{12}\): the map \(\mathfrak o_n\) on representatives has trace-zero values on actual Ward rows, while their second characteristic coefficients need not vanish. The full state relations, including the holomorphic circle correction (23d), are precisely the remaining descent test. No characteristic polynomial of \(C\) is claimed to have \(\nu\) as an eigenvalue.

The exact test retains a second trace pairing. If an actual relation representative has packed operator \(R_0\), replacing \(C\) by \(C+R_0\) changes the characteristic value by
\[
e_2(C+R_0)-e_2(C)
=\operatorname{Tr}C\,\operatorname{Tr}R_0
-\operatorname{Tr}(CR_0)+e_2(R_0).
\tag{31a}
\]
For a Ward row the first term is zero, leaving the actual mixed return
\(e_2(R_0)-\operatorname{Tr}(CR_0)\). The scalar evaluator annihilates the row but does not by that fact annihilate this expression. The additional \(12\) and \(G(\nabla_{\rm raw})\) rows must also be tested with their stated evaluation normalization. Their linear values vanish only in the chosen coefficient quotient. Equation (31a) states the remaining compatibility for the constructed characteristic operation without replacing the physical two-insertion pairing by coefficient duality.

## The physical adjoint has a finite opposite-point source

The child's complementary [adjoint calculation](physical-critical-adjoint.md#the-exact-scalar-adjoint-and-its-gauge) distinguishes the coefficient pairing from the physical one. For
\[
\ell_n(f)=[q^n](Pf),\qquad a=\Theta P/P,
\]
it gives
\[
\Theta^\dagger=n-\Theta-a,\qquad
\mathcal B_{n,P}(f\omega,g\omega)=12n\,\ell_n(fg).
\tag{32}
\]
The full state transpose of
\[
\mathcal A(q)=L_{-2}+2L_{-1}+L_0-\sum_j\kappa_j(q)L_{j-1}
\]
is
\[
\mathcal A(q)^\star
=L_2+2L_1+L_0-\sum_j\kappa_j(q)L_{1-j}.
\tag{33}
\]
Already \([q^2]\mathcal A^\star\mathbf1\) has unbounded support in a single conformal state fiber. This transpose cannot simply be identified with a scalar Ore adjoint acting on a finite source.

There is a positive finite replacement on the actual opposite-point geometry. With \(v(z,q)=(1+z)\zeta(1+z,q)\), its inverted vector coefficient satisfies
\[
[q^m]\bigl(w^2v(w^{-1},q)\bigr)
=-\sum_{r\mid m}
\left[
w^{1-r}(w+1)^{r+1}
-w^{r+1}(w+1)^{1-r}
\right].
\tag{34}
\]
It is an integral rational vector coefficient with poles only at \(0,-1,\infty\). The [full opposite residue identity](physical-critical-adjoint.md#a-finite-integral-two-point-realization) realizes (33) by the finite local stress actions at zero and minus one, retaining the opposite orientation at infinity. At \(q^2\) its two vacuum outputs are exactly
\[
-\omega_0-\omega_{-1}.
\tag{35}
\]
The second term is kept in its own marked fiber, rather than evaluated as an infinite translation in the first fiber.

Thus the finite Ore adjoint has an actual physical two-point source to compare with (26)–(31). A propagation or relative-current chain map back to the original one-marked carrier must still transport both endpoint stress jets, the raw/normalized gauge, the Virasoro central term and the physical factor \(12n\). Scalar adjoint closure alone does not provide that map or the missing quadratic descent.

## Scope of the remaining comparison

The finite characteristic operation and its physical-cell compatibility are now explicit. It retains the scalar term that the original square and quartic norms require. At the selected input that scalar is the original half-class, rather than a new cancellation.

A universal proof still needs an actual holomorphic relation comparing this labelled characteristic construction with the selected differential evaluator in a way that kills the split vacuum return. Such a relation must retain the physical Gram factor \(12n\), the lower contacts (9), the original critical dual legs and the full opposite-node Ward terms. The construction does not assume preservation of \(S_2\) by \(K_n\) or \(H_n\), integral perfectness, a finite full \(C_2\) quotient, or smoothing divided powers.
