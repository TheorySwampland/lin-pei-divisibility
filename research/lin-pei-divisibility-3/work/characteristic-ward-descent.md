# Characteristic descent on actual Ward rows

Research date: 2026-10-28. The characteristic defect can be computed on literal Tate current rows as a finite sum of paired mode returns, same-grade commutators and four-mode cross returns. This gives an actual source calculation rather than a test on arbitrary trace-zero matrices.

There is a new positive cancellation: every balanced ordinary Virasoro word containing a nonzero mode has even coefficientwise trace at central charge \(24n\). Consequently the characteristic defect vanishes modulo two on the entire current-row span coming from the ordinary integral mode/Hasse Virasoro source, including its cross terms. The same cancellation applies to all added differential polynomial rows based on that source and to the specified higher stress-coherence contact. A separate physical-adjoint calculation also kills the complete mode-return row for fully primary inputs of even weight. These results do not cover arbitrary extra divided vectors in \(S\cap\operatorname{Vir}_K\), or the full nonconformal strong-generator source.

The residual mixed-generator terms are displayed explicitly. The physical factor \(12n\), the original dual legs, and every current/primary return remain. The universal divisibility assertion is not proved. These are author derivations awaiting independent review.

## Fixed characteristic source

Use the accepted arithmetic conformal seed over a dyadic DVR \(R\), with
\[
c=24n,\qquad P_m=S_m,\qquad d_m=\operatorname{rank}_R P_m,\qquad
\mathscr U_n=\bigoplus_{m=0}^nP_m.
\]

The preceding [characteristic construction](graded-characteristic-correction.md#an-actual-ward-column-lifts-the-selected-characteristic-source) supplies
\[
C=\mathfrak o_n(\Xi_H)=F+4E,\qquad
F=f\,\operatorname{pr}_{P_n},\qquad f=n(2n+1),
\quad E\in\operatorname{End}_R(\mathscr U_n).
\tag{1}
\]
Here
\[
\Xi_H=(2\nabla_{\rm raw}^2+\nabla_{\rm raw}-24nS_1)\mathbf1,
\qquad \operatorname{Tr}C=12n\nu.
\]
The physical selected Gram complex remains
\[
[R\omega\xrightarrow{\,12n\,}R\omega^*].
\tag{2}
\]
No coefficient pairing replaces this map.

For a genuine trace-zero packed relation \(R_0\), the exact defect is
\[
\mathfrak d_C(R_0)
=e_2(C+R_0)-e_2(C)
=e_2(R_0)-\operatorname{Tr}(CR_0).
\tag{3}
\]
Equation (1) gives its useful reduction
\[
\mathfrak d_C(R_0)
\equiv e_2(R_0)-f\operatorname{Tr}_{P_n}(R_{0,nn})
\pmod{2R}.
\tag{4}
\]
This reduction retains the complete operator \(E\): its omitted contribution in (4) is the explicitly integral multiple \(-4\operatorname{Tr}(ER_0)\).

## A literal Tate current row has paired mode returns

Let \(a\in S_h\), \(b\in S_k\), and set
\[
A_s=a_{h-1-s},\qquad B_s=b_{k-1-s}.
\]
These modes raise physical grade by \(s\). Let \(f_{\rm T}(x,q)\) be an actual integral Tate function, regular away from the marked identity and in the retained nodal model. Write its expansion in the annulus \(|q|<|x|<1\) as
\[
f_{\rm T}(x,q)=\sum_{s\in\mathbb Z}f_s(q)x^s.
\]
The nodal regularity gives
\[
f_s\in R[[q]]\quad(s\ge0),\qquad
f_{-s}\in q^sR[[q]]\quad(s>0).
\tag{5}
\]
These conditions hold for the accepted integral Weierstrass pole basis and its finite products. They are part of the actual node source, not a property assigned to arbitrary Laurent series.

The [original current action](integral-chiral-evaluation.md#residue-and-hasse-compatibility) is
\[
\mathcal R_{f_{\rm T}}(a,b)
=\operatorname{Res}_{z=0}
f_{\rm T}(1+z,q)(1+z)^{h-1}Y(a,z)b\,dz.
\]
Its exact operator form is
\[
\boxed{
o(\mathcal R_{f_{\rm T}}(a,b))
=\sum_{s\in\mathbb Z}
f_s(q)\left(A_sB_{-s}-q^sB_{-s}A_s\right).
}
\tag{6}
\]

To derive (6), use formal associativity to expand the collision residue in the two ordered regions. The inner expansion contributes \(f_sA_sB_{-s}\). The outer expansion is the same global function evaluated at \(qx\), hence has coefficients \(q^sf_s\), and contributes the opposite ordered product with the residue sign. This is the actual two-region Borcherds residue identity; its conventions are [Cardoso–van Ekeren–Guzman–Heluani, Definition 2.1](https://arxiv.org/html/2408.06444v1#S2). The negative Laurent powers retain (5), so no negative \(q\)-power is introduced.

The expression is coefficientwise finite on a fixed physical grade after retaining the paired terms. For \(s>0\), write
\[
f_s=\sum_{r\ge0}\alpha_{s,r}q^r,\qquad
q^{-s}f_{-s}=\sum_{r\ge0}\beta_{s,r}q^r.
\]
Define the actual paired return, for
\(U:P_m\to P_{m+s}\), \(V:P_{m+s}\to P_m\), by
\[
\mathsf R_{m,s}(U,V)
=(UV)|_{P_{m+s}}\oplus(-VU)|_{P_m},
\tag{7}
\]
zero on the other grades. Packing the coefficient \(q^n\) in (6) gives the finite source identity
\[
\boxed{
\begin{aligned}
\mathfrak o_n(\mathcal R_{f_{\rm T}}(a,b))
={}&
\sum_{\substack{s>0,\ r\ge0\\r+s\le n}}
\left[
\alpha_{s,r}\mathsf R_{n-r-s,s}(A_s,B_{-s})
-\beta_{s,r}\mathsf R_{n-r-s,s}(B_s,A_{-s})
\right]\\
&+\sum_{r=0}^n[q^r]f_0\,
[A_0,B_0]|_{P_{n-r}}.
\end{aligned}}
\tag{8}
\]
All intermediate grades in the displayed paired paths lie between zero and \(n\). The modes themselves remain the original modes of \(a,b\), including any required descendant or current component.

For the integral Tate coordinate \(X\), formula (8) specializes to the particularly explicit state-operator identity
\[
\boxed{
o(\mathcal R_X(a,b))
=\sum_{s>0}\frac{s}{1-q^s}(H_s-q^sL_s)
-2S_1(q)[A_0,B_0],
}
\tag{9}
\]
where
\[
H_s=A_sB_{-s}-B_sA_{-s},\qquad
L_s=B_{-s}A_s-A_{-s}B_s.
\]
Its nodal term is the complete balanced-circle identity. The last commutator is the constant term of the actual Tate coordinate and has not been dropped.

Equations (6)–(9) apply to the literal current rows in these source frames. A finite presentation uses actual finite-state/pole lists and all their Hasse and node relations. This calculation does not declare that arbitrary matrices, arbitrary Laurent functions, or a vacuum truncation generate that presentation.

## The paired return has a finite current primitive

For (7), let \(U=a_{h-1-s}\), choose a basis \(e_j\) of the upper grade and its literal dual \(\psi_j\), and put
\[
\mathfrak h(U,V)
=\sum_j[a;h-1-s;\psi_j;Ve_j].
\]
The full sphere differential is
\[
\boxed{
d\mathfrak h(U,V)
=\mathsf c_{UV}^{(m+s)}-\mathsf c_{VU}^{(m)}.
}
\tag{10}
\]
Indeed its first endpoint is the upper coevaluation decorated by \(UV\). Its opposite endpoint is the lower coevaluation decorated by \(VU\), since the left functional is \(\psi_j\circ U\). The same formula with \(s=0\) gives the primitive for the constant commutator.

Thus (8) has an explicit finite degree-one primitive retaining all original functional duals. In a physical invariant-form notation these are the original inverse-Gram legs. The weighted mode-bar realization places \(q^s\) on the lower endpoint; that is exactly the factor in (6), rather than an adjustable phase.

## The exact defect is a four-mode return

For one paired return put \(X=UV\), \(Y=VU\), and \(t=\operatorname{Tr}X=\operatorname{Tr}Y\). Then
\[
\operatorname{Tr}\mathsf R=0,\qquad
e_2(\mathsf R)=-\operatorname{Tr}(X^2),
\]
and
\[
\boxed{
\mathfrak d_C(\mathsf R)
=-\operatorname{Tr}(X^2)
-f\,\mathbf1_{m+s=n}\,t
-4\operatorname{Tr}(E\mathsf R).
}
\tag{11}
\]
The return need not meet the critical grade. If it does not, the critical linear term is absent.

Over \(R/2R\),
\[
\operatorname{Tr}(X^2)\equiv t^2.
\]
When \(m+s=n\), \(n\) is odd and \(t\) is an integer, the first two terms of (11) are even. Over a general dyadic number-field ring the residual \(t^2+t\) need not vanish. It is not valid to replace Frobenius by the identity on \(R/2R\), including at ramified primes.

For two paired returns with upper/lower grades \(h_i,\ell_i\), the cross term is literally
\[
\begin{aligned}
\operatorname{Tr}(\mathsf R_i\mathsf R_j)
={}&
\mathbf1_{h_i=h_j}\operatorname{Tr}(X_iX_j)
+\mathbf1_{\ell_i=\ell_j}\operatorname{Tr}(Y_iY_j)\\
&-\mathbf1_{h_i=\ell_j}\operatorname{Tr}(X_iY_j)
-\mathbf1_{\ell_i=h_j}\operatorname{Tr}(Y_iX_j).
\end{aligned}
\tag{12}
\]
Each term is an actual four-mode path on the displayed common grade. If
\(R_0=\sum_i\lambda_i\mathsf R_i\), its characteristic coefficient is
\[
e_2(R_0)
=\sum_i\lambda_i^2e_2(\mathsf R_i)
-\sum_{i<j}\lambda_i\lambda_j\operatorname{Tr}(\mathsf R_i\mathsf R_j).
\tag{13}
\]
Thus the \(q\)-coefficients and the cross returns in (8) genuinely matter.

For a constant current row \(R_0=[A_0,B_0]\) on a single grade,
\[
\boxed{
e_2(R_0)=\operatorname{Tr}(A_0^2B_0^2-A_0B_0A_0B_0).
}
\tag{14}
\]
Its critical linear trace vanishes identically. Formula (14) is an integral identity obtained by expanding the commutator square and using cyclicity; it does not require division by two in \(R\). Cross terms with (7) remain among the same literal four-mode returns.

## Even trace of an ordinary Virasoro word

**Even-trace theorem.** Let \(w=L_{i_1}\cdots L_{i_r}\) be an ordinary Virasoro word with
\(\sum i_j=0\), and suppose at least one \(i_j\ne0\). On the full physically graded seed,
\[
\boxed{
\operatorname{Tr}_S(wq^{L_0})\in2R[[q]].
}
\tag{15}
\]
No unitarity, semisimplicity of a Virasoro restriction, perfect pairing, or reduction hypothesis is used.

Here is a finite mode proof. Commute a positive mode \(L_s\), \(s>0\), to the right by the actual Virasoro relations. Every commutator error has fewer factors; a zero-index commutator has the explicit factor two in (17), and a nonzero-index error is covered by induction. Write the remaining word \(W L_s\). Rectangular cyclicity gives
\[
\operatorname{Tr}(WL_sq^{L_0})
=\frac{q^s}{1-q^s}
\operatorname{Tr}([L_s,W]q^{L_0}).
\tag{16}
\]
Expand the commutator on the right of (16) by the Leibniz rule. Each term has fewer Virasoro factors. If the new commutator index is nonzero, it is again a balanced word containing a nonzero mode, so induction applies. If it is zero, its exact value is
\[
\boxed{
[L_s,L_{-s}]
=2sL_0+2n(s^3-s)I.
}
\tag{17}
\]
It has an explicit factor two. Terms where \(L_s\) commutes past an \(L_0\) still contain a nonzero mode and have smaller length. The process terminates in (17). The factor \(q^s/(1-q^s)\) is integral as a power series. This proves (15) without an unrecorded cyclic shift of a nonzero-degree word.

Every step in this reduction is an actual mode commutator or paired graded cyclicity relation. It produces finite coefficientwise return witnesses, rather than a statement about spectra of arbitrary integral matrices.

For example, with
\[
a_m=\operatorname{Tr}_{P_m}(L_1T),\qquad a_{-1}=0,
\]
the same argument gives the exact recurrence
\[
a_m-a_{m-1}=2m\,d_m,\qquad
\boxed{a_m=2\sum_{r=0}^m r\,d_r.}
\tag{18}
\]
The central term is absent for this pair, and \(T\mathbf1=0\) gives \(a_0=0\).

## Characteristic descent on the ordinary stress source

Let \(\operatorname{Vir}^{\rm ord}_R(\omega)\) denote the actual subalgebra generated from \(\mathbf1,\omega\) by integral modes and the established Hasse translations. Its state modes have integral ordinary Virasoro-word expansions. The derivative coefficients are binomial integers.

This specified source must be distinguished from the possibly larger lattice
\[
S\cap\operatorname{Vir}(\omega)_K.
\]
A divided vector in that intersection need not have an integral ordinary-word expansion. The theorem below does not remove its denominator by changing the source.

**Stress-source descent.** For any finite sum \(R_0\) of packed actual current rows (8) whose two state inputs lie in \(\operatorname{Vir}^{\rm ord}_R(\omega)\),
\[
\boxed{\mathfrak d_C(R_0)\in2R.}
\tag{19}
\]

For a nonzero-frequency paired row, every word in \(UV\), \((UV)^2\), and every cross product in (12) is balanced and contains a nonzero Virasoro mode. Equation (15) makes its trace even. The same applies to its critical block. This proves (19) for those terms, with arbitrary coefficients in \(R\).

For a zero-frequency commutator, expand \(A_0\) and \(B_0\) into polynomials in \(L_0\) plus balanced words containing a nonzero mode. In (14), the contribution using only the two polynomials cancels, since they commute. Every remaining word has even trace by (15). The same reasoning treats cross products of such commutators with each other or with nonzero-frequency rows. Equation (13) then proves (19) for the full finite sum, without assuming that individual coefficients lie in \(\mathbb F_2\).

State linear relations and complete Hasse-residue relations have zero packed operator, so introduce no further characteristic defect. Current/primary corrections involving nonconformal strong generators are not included by this argument.

The eighth-batch quartic residual changes under \(C\mapsto C+R_0\) by
\[
-2\left[(e_2(C)+\mathfrak d_C(R_0))^2-e_2(C)^2\right].
\]
The first cross term is already an incoming four-norm. When (19) holds, the remaining square is also such a norm; explicitly the coefficient
\[
-e_2(C)\mathfrak d_C(R_0)
-\frac{\mathfrak d_C(R_0)^2}{2}
\tag{20}
\]
is integral and gives the required incoming vacuum four-norm correction. Thus (19) controls the actual higher norm contact, not just its unnormalized trace.

The surviving conformal characteristic term itself is \(f^2\binom D2\). It is a polynomial in the critical grading operator with no nonzero mode. The even-trace theorem does not apply to it and does not silently prove its parity.

## The actual Ward involution retains a mode primitive

For a homogeneous state \(u\), set \(U_s=u_{\operatorname{wt}u-1-s}\). The complete logarithmic Ward operator has the exact zero-mode formula
\[
\boxed{
o(\mathcal A(q)u)
=L_0U_0+
\sum_{s>0}
\frac{
L_{-s}U_{-s}+U_sL_s
-q^s(U_{-s}L_{-s}+L_sU_s)
}{1-q^s}.
}
\tag{21}
\]
Normal ordering gives the first two upper-return terms. The full \(\kappa_j\) correction is exactly
\[
\sum_{s>0}\frac{q^s}{1-q^s}
\bigl([L_s,U_s]-[L_{-s},U_{-s}]\bigr),
\]
with its original sign in \(\mathcal A\). This proves (21), retaining all Virasoro descendants of \(u\).

For a state series \(u(q)\), coefficient packing consequently gives
\[
\boxed{
\mathfrak o_n(\nabla_{\rm raw}u)
=n\,\mathfrak o_n(u)+\mathsf W_n(u).
}
\tag{22}
\]
The remainder \(\mathsf W_n(u)\) is the finite sum of two families (7):
\((L_{-s},U_{-s})\) and \((U_s,L_s)\), with all geometric-series translates retained. For an input coefficient \(q^\ell u_\ell\), their upper/lower grades are
\[
h=n-\ell-ts,\qquad \ell_{\rm grade}=h-s\ge0,
\quad t\ge0.
\]
Their degree-one primitives are (10). This gives the actual source homotopy comparing \(\nabla_{\rm raw}\) with the weighted physical energy, rather than merely comparing their scalar traces.

For the [actual half-rotation construction](physical-half-rotation-duality.md), the operator
\(\mathcal A_{\rm inv}=2\nabla_{\rm raw}-n\) therefore satisfies
\[
\mathfrak o_n(\mathcal A_{\rm inv}u)
=n\,\mathfrak o_n(u)+2\mathsf W_n(u).
\tag{23}
\]
For odd \(n\), its action preserves (3) modulo two. Averaging a row with its image makes an even packed row, but only doubles its original characteristic class. This does not depend on replacing \(t^2\) by \(t\) in the residue ring.

## Even-primary mode-return descent

There is a further cancellation involving genuine nonconformal inputs. Let \(u\in S_h\) be fully Virasoro primary, and assume \(h\) is even. Keep the convention
\[
U_s=u_{h-1-s},\qquad U_s:P_m\longrightarrow P_{m+s}.
\tag{23a}
\]
Thus \(U_{-r}\) lowers physical grade by \(r\), while \(L_{-r}\) raises it. All formulas below use this convention.

The physical adjoint is
\[
U_{-r}^{\dagger}=(-1)^hU_r.
\]
For one summand of the first family in (22), put
\[
Z_{m,r}
=\operatorname{diag}\left(
L_{-r}U_{-r}|_{P_{m+r}},
-U_{-r}L_{-r}|_{P_m}
\right).
\]
The second family is \(\varepsilon Z_{m,r}^{\dagger}\), where
\(\varepsilon=(-1)^h\). Both are integral actual mode operators, even though the physical Gram matrix need not be perfect. The displayed mode-adjoint identity proves their integrality directly.

Including every translate from \(1/(1-q^r)\), the complete return is
\[
\mathsf W_n(u)=Z+\varepsilon Z^\dagger,\qquad
\operatorname{Tr}Z=0.
\tag{23b}
\]
Consequently
\[
e_2(\mathsf W_n(u))
=2e_2(Z)-\varepsilon\operatorname{Tr}(ZZ^\dagger),
\]
while its critical linear trace is
\[
\operatorname{Tr}(F\mathsf W_n(u))
=f(1+\varepsilon)\operatorname{Tr}_{P_n}Z_{nn}\in2R.
\tag{23c}
\]
Cross terms between different paths in \(\operatorname{Tr}(ZZ^\dagger)\) occur in equal pairs:
\(\operatorname{Tr}(Z_iZ_j^\dagger)=\operatorname{Tr}(Z_jZ_i^\dagger)\).
They therefore contribute multiples of two over the original DVR.

For a single path, rectangular cyclicity gives the exact identity
\[
\boxed{
\begin{aligned}
\operatorname{Tr}(Z_{m,r}Z_{m,r}^{\dagger})
=\varepsilon\Bigl[
&2\operatorname{Tr}_{P_m}
(U_{-r}L_{-r}L_rU_r)\\
&+\operatorname{Tr}_{P_m}
\bigl(U_{-r}U_r(2rL_0+2n(r^3-r)I)\bigr)\\
&-rh\,\operatorname{Tr}_{P_m}(U_{-r}L_{-r}U_0)\\
&-r(2-h)\,\operatorname{Tr}_{P_m}(U_{-r}U_{2r}L_r)
\Bigr].
\end{aligned}}
\tag{23d}
\]
Every displayed product returns to \(P_m\). For example the last two products have grade shifts \((-r,+r,0)\) and \((-r,+2r,-r)\), respectively. The intermediate grades are retained and do not exceed \(m+r\).

To derive (23d), cycle the upper block to the lower grade, use
\([L_r,L_{-r}]=2rL_0+2n(r^3-r)I\), and move \(U_r\) past \(L_{-r}L_r\). The remaining primary commutator is exactly
\[
[L_{-r}L_r,U_r]
=rh\,L_{-r}U_0+r(2-h)\,U_{2r}L_r.
\]
The first term of (23d), although even, remains part of the equality.

For even \(h\), every coefficient on the right of (23d) is even. Equations (23b)–(23d) prove
\[
\boxed{
\mathfrak d_C(\mathsf W_n(u))\in2R
\qquad
(u\text{ fully primary of even weight}).
}
\tag{23e}
\]
The same proof applies to a finite series of such primary inputs, with arbitrary coefficients in \(R\), and includes cross terms between their first-family paths. This is a cancellation on the actual selected mode-return source from (22), not an assertion that \((\nabla_{\rm raw}-n)u\) is a global Ward boundary before taking the selected coefficient.

For odd primary weight, the surviving single-path parity is the explicit sum
\[
r\,\operatorname{Tr}_{P_m}
\left(U_{-r}L_{-r}U_0+U_{-r}U_{2r}L_r\right)\pmod{2R}.
\tag{23f}
\]
Only odd \(r\) matter, but no cancellation of this sum is proved here.

For a merely quasiprimary input, the same calculation retains the additional terms in
\[
[L_r,U_r]
=rh\,U_0+
\sum_{j\ge2}\binom{r+1}{j+1}o(L_ju),
\]
\[
[L_{-r},U_r]
=r(2-h)U_{2r}
+\sum_{j\ge2}\binom{1-r}{j+1}
(L_ju)_{h-j-1-2r}.
\tag{23g}
\]
Both sums are finite for the fixed state. They enter (23d) through
\(L_{-r}[L_r,U_r]+[L_{-r},U_r]L_r\), with the original signs and physical adjoints. They are not dropped to enlarge (23e). In particular, a general state \(H_n(\nabla_{\rm raw})u\) arising in a polynomial evaluation row need not be primary; (23e) alone does not settle that entire row.

## Added differential rows

The child [differential-row calculation](differential-characteristic-row.md) treats the full two-sided Ore closure of
\[
12,\qquad G(\nabla_{\rm raw}),\qquad
G(t)=t(t-1)(t-2)(t-3).
\]
It gives an actual finite decomposition
\[
\mathfrak o_n(G(\nabla_{\rm raw})u)
=G(n)\mathfrak o_n(u)
+\mathsf W_n\!\left(
\frac{G(\nabla_{\rm raw})-G(n)}
{\nabla_{\rm raw}-n}u
\right),
\tag{24}
\]
where the quotient denotes the integral polynomial obtained by polynomial division. Since \(G(n)\in24\mathbb Z\), the first term has zero characteristic defect modulo two. The second is the concrete return sum (22), including all shifted left/right Ore coefficient terms.

Twelve-rows have zero characteristic defect modulo two without any extra hypothesis. If the input lies in \(\operatorname{Vir}^{\rm ord}_R(\omega)\), every term of the remainder and every cross term is covered by (15); all two-sided polynomial rows based on that source satisfy (19). For nonconformal strong generators, the child's explicit four-mode terms remain. The polynomial rows are still evaluation relations, not declared Ward boundaries.

## A higher physical coherence contact also cancels

The actual holomorphic bar-three calculation of [physical-coherence-evaluation.md](physical-coherence-evaluation.md) retains a clearing scalar \(\alpha\) and evaluates its full higher boundary as
\[
\alpha\operatorname{Tr}_{P_m}([C,L_1]T).
\tag{25}
\]
Its two endpoint terms and internal compositions are part of that equality. Extend \(C\) by zero above the selected window. Equations (1) and (18) give
\[
\operatorname{Tr}_{P_m}([F,L_1]T)
=f\left(\mathbf1_{m=n}-\mathbf1_{m+1=n}\right)a_m\in2R.
\]
The difference between \(C\) and \(F\) contributes a multiple of four. Hence
\[
\boxed{
\alpha\operatorname{Tr}_{P_m}([C,L_1]T)\in2R.
}
\tag{26}
\]
This kills that specified higher-coherence observation modulo two with \(\alpha\) retained. It does not divide \(\alpha\) or identify this observation with every characteristic row defect.

## The exterior correction retains the mixed defect

The companion [paired-return construction](exterior-paired-return.md#an-actual-exterior-operator-supplies-the-single-row-correction) realizes the single-row residual by an actual exterior operator. Extend \(U,V\) in (7) by zero outside their two physical grades, and let
\[
T_{U,V}(x\wedge y)=Ux\wedge Vy+Vx\wedge Uy.
\]
On the mixed exterior grade block,
\[
\operatorname{Tr}T_{U,V}=-t,\qquad
\operatorname{Tr}T_{U,V}^2=t^2.
\]
Thus it supplies the quadratic correction to (11) over the full dyadic ring, without identifying Frobenius with the identity.

For a fixed actual edge presentation \(R_0=\sum_e\lambda_e\mathsf R_e\), set \(T=\sum_e\lambda_eT_e\) and
\[
\mathcal G=
T^2-d\Gamma(F)T
-\sum_{e<d}\lambda_e\lambda_d\,\mathfrak X(\mathsf R_e,\mathsf R_d),
\]
where \(\mathfrak X\) is the actual exterior cross operation. The companion proves the complete finite identity
\[
\boxed{
\mathfrak d_C(R_0)+\operatorname{Tr}\mathcal G
=
2\sum_e\lambda_e^2e_2(X_e)
+2\sum_{e<d}\lambda_e\lambda_d\operatorname{Tr}(T_eT_d)
-4\operatorname{Tr}(ER_0)\in2R.
}
\tag{27}
\]
It keeps all common-grade polarizations (12) and the original exterior physical pairing. The correction is attached to the specified mode presentation. It is not yet proved to be an actual chiral boundary or to be compatible with changing the presentation; constant commutator rows also retain their separate contact (14).

For the literal circle contact \(\kappa(\omega,u)\), there is an additional linear cancellation for every integral quasiprimary \(u\). Original physical adjunction gives
\[
\operatorname{Tr}_{P_{n-j}}(U_{-2j}L_{-2j})
=(-1)^h\operatorname{Tr}_{P_{n-j}}(L_{2j}U_{2j}).
\]
The half of its full exterior trace is therefore
\[
Q_\kappa(\omega,u)
=\bigl((-1)^h-1\bigr)
\sum_jj\,\operatorname{Tr}_{P_{n-j}}(L_{2j}U_{2j})
\in2R.
\tag{28}
\]
This is the [linear exterior-return cancellation](exterior-return-parity.md) with the original duals retained. It is zero for even \(h\), and even for odd \(h\). It does not remove the quadratic odd-primary residue (23f) or the additional quasiprimary descendant products (23g).

## Residual nonconformal source

The complete strong-generator presentation still contains mixed current and primary rows. Their remaining terms are the actual same-grade commutator (14), cross paths (12), and the mixed Virasoro/state returns in (21)–(24). The full holomorphic circle witness adds actual relations among them, but its clearing scalar and its exterior state contact must be retained.

The current computation removes the ordinary stress portion and identifies the remaining finite-mode expressions on which holomorphic information must act. It does not assert descent on the entire finite differential carrier, even in the branch \(V_1=\mathcal P_2=0\): higher nonconformal strong generators can still occur there. The original selected value remains normalized by the physical Gram factor \(12n\), and no marked quadratic nullhomotopy for all eligible VOAs is obtained.
