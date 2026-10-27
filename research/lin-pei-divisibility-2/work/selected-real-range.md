# Selected real range

Research date: 2026-10-27, batch 43. The [entry](../ENTRY.md) and current next step were read in full. This note examines actual source-slot reweighting of the finite OPE evaluation maps used in [positive coupon selection](positive-coupon-selection.md). It proves a limitation stronger than the earlier block cap–cup calculation, assuming the original reflection-positivity premise: a covariant reweighting of a fixed source cannot improve the output range seen by the positive real reconstruction.

It also removes an unnecessarily strong requirement from the character construction. The original complex tensor equation \(P_*F=F\) can be replaced by the vanishing of one explicit closed scalar contraction for each required lift. That scalar is the squared distance to the allowed word image in every real invariant fiber. It may vanish even when no valid lifting coupon on the original complex point has augmented reflection positivity.

The new conclusions are author deductions. No universal vanishing of the selected scalar, original OPE reflection positivity, or Lin–Pei divisibility is asserted.

## Evaluation and projector

Use a finite package \(x\) of actual VOA mode tensors, vacuum and conformal vector, with the orthogonal tensor convention of [the reconstruction](reflection-positive-character-realization.md#actual-tensor). Let \(K\) be the product of compact real orthogonal groups and \(G\) its complexification. Assume the unaugmented condition

\[
 \mathcal R(f^2)(x)\in\mathbb R_{\geq0}
 \qquad(f\in\mathbb R[T]).
 \tag{1}
\]

The reference real form on every tensor space is positive definite. Transposes throughout are the complex bilinear extensions of these reference real adjoints.

Let

\[
 A(x):P_{\mathbb C}\longrightarrow Q_{\mathbb C},
 \qquad
 F(x):D_{\mathbb C}\longrightarrow Q_{\mathbb C}
 \tag{2}
\]

be actual polynomial covariants. Here \(A\) evaluates an allowed negative-word, \(C_2\)-word-pair, or Zhu-circle source, and \(F\) is the particular map that must lie in its image. The source and target are finite sums of grade-labelled tensor products. Put

\[
 M=AA^t.
 \tag{3}
\]

Let \(P_*=P_*(M)\) and \(D_M\) be the nonzero-spectral projector and spectral inverse constructed in [the selected inverse](positive-coupon-selection.md#selected-spectral-inverse):

\[
 P_*^2=P_*,
 \qquad P_*^t=P_*,
 \qquad MD_M=D_MM=P_*.
 \tag{4}
\]

They are real rational covariants. Their denominators are powers of the nonzero constant coefficient of the nonzero factor of \(\chi_M(z)\). The generalized zero-eigenspace is allowed. If every eigenvalue is zero, take \(P_*=D_M=0\), with denominator one.

Any rational covariant below has real coefficients and a nonzero real invariant common denominator. Such a covariant may be added to the package without a further positivity hypothesis, by [rational propagation](positive-coupon-selection.md#rational-propagation).

## Null word component

The source evaluation has an exact closed scalar identity that does not require (1). Define

\[
 Z=(1-P_*)A.
 \tag{5}
\]

Then

\[
 \begin{aligned}
 \operatorname{Tr}_P(Z^tZ)
 &=\operatorname{Tr}_Q((1-P_*)AA^t)\\
 &=\operatorname{Tr}_Q((1-P_*)M)=0.
 \end{aligned}
 \tag{6}
\]

The last equality holds because \((1-P_*)M\) is the nilpotent zero-spectral part of \(M\). The tensor \(Z\) itself need not be zero at the original complex point.

**Proposition 1.** Under (1), every closed contraction containing a copy of \(Z\) and otherwise formed from real rational covariants has value zero.

**Proof.** For any two covariants \(U,W\) in the same real orthogonal tensor representation, their full contraction defines a real symmetric matrix

\[
 \begin{pmatrix}
 \langle U,U\rangle & \langle U,W\rangle\\
 \langle W,U\rangle & \langle W,W\rangle
 \end{pmatrix}.
 \tag{7}
\]

It is positive semidefinite under (1): after invariant denominators are cleared, the squared norm of \(aU+bW\) is a sum of Reynolds-averaged squares for every real \(a,b\). A zero diagonal entry therefore forces the corresponding off-diagonal entry to vanish.

Apply this with \(U=Z\), using (6). In an arbitrary closed contraction, isolate one occurrence of \(Z\). Everything connected to its open slots is another covariant \(W\) of the same tensor type, after dual slots are identified by the reference form. The contraction is \(\langle Z,W\rangle\), which vanishes. Disconnected scalar factors do not change the conclusion. \(\square\)

This addresses source operations using additional actual OPE tensors, not only the block diagram class of the previous note. It is a statement about their closed contractions under (1); it does not assert that the corresponding complex tensor is zero.

Equivalently, Lemma 1 of [the real-fiber construction](reflection-positive-character-realization.md#positive-real-fiber) supplies a real point \(r\) with all the same invariant values. At that point,

\[
 M(r)=A(r)A(r)^t\geq0,\qquad
 P_*(r)=\text{the orthogonal projector onto }\operatorname{im}A(r).
 \tag{8}
\]

Thus \(Z(r)=0\). The nilpotent part in (5) is invisible to the positive real reconstruction even when it survives in the original multiplication tensors.

## Selected scalar

Define the finite closed invariant

\[
 \boxed{\quad
 \varepsilon_A(F)
 =\operatorname{Tr}_D\!\left(F^t(1-P_*)F\right).
 \quad}
 \tag{9}
\]

Because \(P_*\) is a symmetric idempotent, this is exactly

\[
 \varepsilon_A(F)
 =\operatorname{Tr}_D
 \left(((1-P_*)F)^t((1-P_*)F)\right).
 \tag{10}
\]

It is a rational function of finitely many actual closed OPE contractions, with the specified invariant denominator. Under (1), it is real and nonnegative.

**Proposition 2.** For every real invariant-fiber representative \(r\),

\[
 \varepsilon_A(F)(x)
 =\left\|(1-P_*(r))F(r)\right\|_{\mathrm{HS}}^2.
 \tag{11}
\]

Consequently,

\[
 \varepsilon_A(F)(x)=0
 \quad\Longleftrightarrow\quad
 \operatorname{im}F(r)\subseteq\operatorname{im}A(r).
 \tag{12}
\]

If this holds for one real representative, it holds for every real representative. In that case

\[
 R_{\mathrm{can}}(r)=A(r)^tD_M(r)F(r)
 \tag{13}
\]

is an actual real lift on the reconstructed tensors.

**Proof.** Invariant rational functions have the same value at \(x\) and \(r\), since their invariant denominators remain nonzero. Equation (8) identifies (10) at \(r\) with an ordinary positive squared norm. Its vanishing is equivalent to (12). Finally,

\[
 A(r)R_{\mathrm{can}}(r)=P_*(r)F(r)=F(r).
 \tag{14}
\]

\(\square\)

The condition in (12) is weaker than the earlier original-point identity \(P_*(x)F(x)=F(x)\). The latter controls an actual tensor before passing to the positive real representative; (9) only controls its closed squared contraction. For character realization, the latter is enough.

## Source-slot limitation

Let \(C(x)\) be a real rational covariant endomorphism of \(P\), with \(C^t=C\), and form the actual reweighted operator

\[
 S=A C A^t.
 \tag{15}
\]

This includes symmetric operators obtained from OPE maps on individual source slots. Let \(P_S\) be the nonzero-spectral projector of \(S\), and define

\[
 \varepsilon_S(F)=\operatorname{Tr}_D(F^t(1-P_S)F).
 \tag{16}
\]

The characteristic-polynomial construction again defines \(P_S\) rationally at the actual point, with its nonzero invariant denominator retained.

**Theorem 3.** Under (1),

\[
 \boxed{\qquad
 \varepsilon_S(F)\geq\varepsilon_A(F).
 \qquad}
 \tag{17}
\]

If \(C(r)\) is positive definite on a real invariant-fiber representative, equality holds. In particular, equality always holds for

\[
 C=I_P+\sum_{\nu=1}^s T_\nu T_\nu^t,
 \tag{18}
\]

where each \(T_\nu:R_\nu\to P\) is any actual real polynomial or admissible rational source-slot map.

**Proof.** At a real representative, \(S(r)\) is a real symmetric matrix and

\[
 \operatorname{im}S(r)\subseteq\operatorname{im}A(r).
 \tag{19}
\]

Both spectral projectors are therefore orthogonal projectors, with

\[
 P_S(r)\leq P_*(r).
 \tag{20}
\]

Their difference is the orthogonal projector onto the part of \(\operatorname{im}A(r)\) perpendicular to \(\operatorname{im}S(r)\). Hence

\[
 \varepsilon_S(F)-\varepsilon_A(F)
 =
 \left\|(P_*(r)-P_S(r))F(r)\right\|_{\mathrm{HS}}^2
 \geq0.
 \tag{21}
\]

The left side consists of invariant rational values, so (21) proves the assertion at the original point.

If \(C(r)>0\), then

\[
 S(r)=\bigl(A(r)C(r)^{1/2}\bigr)
       \bigl(A(r)C(r)^{1/2}\bigr)^t
 \tag{22}
\]

has image exactly \(\operatorname{im}A(r)\). The projectors agree, giving equality. Equation (18) is positive definite at every real representative. \(\square\)

This theorem does not assume that \(C\) is a polynomial in \(A^tA\). It therefore covers the source-slot operations left outside the earlier block cap–cup obstruction.

For example, enlarge the source using finitely many genuine OPE precompositions:

\[
 \widetilde A=
 \begin{pmatrix}A&A T_1&\cdots&A T_s\end{pmatrix}
 :P\oplus R_1\oplus\cdots\oplus R_s\longrightarrow Q.
 \tag{23}
\]

Its Gram is (15) with (18), so its selected scalar is exactly unchanged. Arbitrary source-mode density does not alter this conclusion. The new maps in (23) still factor through the same allowed evaluation \(A\).

A genuine improvement must add an admissible evaluation map whose real image is not already contained in \(\operatorname{im}A(r)\), or prove that the original scalar (9) is zero. Choosing a non-equivariant matrix using an inverse Gram does not supply either step. A source reweighting can change invisible complex components of the original spectral projector, but those components were not an obstruction to the positive character reconstruction.

The [actual slot construction](source-slot-ope-channel.md) supplies full matrix density from literal vacuum-return mode families; its unmarked contraction gives only a dimension multiple of \(AA^t\). The same note constructs complete finite \(C_2\) sources from all negative generator words with at least one mode \(\leq-2\), and finite Zhu sources from all circle word pairs below a chosen height. These may replace incomplete lists of original expressions without selecting an inverse Gram. Their original complex image statements do not establish the real-range condition (12).

Even a matrix with real numerical entries in one chosen source basis need not be an admissible covariant. Holding that matrix fixed while changing the original tensor basis does not transport the augmented invariant point. Original reflection positivity therefore gives no automatic positivity statement for such a separately marked matrix.

## Character reconstruction with scalar witnesses

**Theorem 4.** Let \(V\) be strongly rational and holomorphic with real central charge. Choose the finite actual negative-word, \(C_2\), and Zhu evaluation maps \(A_\nu\) and required maps \(F_\nu\) from [the finite witness construction](reflection-positive-character-realization.md#finite-witness). Assume the original OPE tensor system satisfies reflection positivity (1) on every finite package, and that

\[
 \varepsilon_{A_\nu}(F_\nu)=0
 \tag{24}
\]

holds for every required witness map. Then there is a strongly rational holomorphic unitary VOA with the same character and central charge as \(V\).

**Proof.** Unaugmented reflection positivity constructs a compatible real VOA \(W\) with the original graded dimensions and positive invariant form, by Proposition 2 of [the reconstruction note](reflection-positive-character-realization.md#compatible-reconstruction).

For each finite required map, define the rational coupon

\[
 R_\nu=A_\nu^tD_{M_\nu}F_\nu,
 \qquad M_\nu=A_\nu A_\nu^t.
 \tag{25}
\]

These coupons inherit reflection positivity and have compatible real values on the reconstructed system. They need not be valid lifts at the original complex point. Instead, (24) and Proposition 2 establish their lifting equations directly at the real point.

The real subVOA \(U\subseteq W\) generated by the selected low-weight space therefore satisfies all three finite witness collections. The singular OPE witnesses make it strongly generated, the \(C_2\) witnesses make it \(C_2\)-cofinite, and the Zhu witnesses give \(A(U)=\mathbb C\). Positivity gives simplicity and self-contragredience. The rationality theorem used in Theorem 3 of the reconstruction note then makes \(U\) strongly rational and holomorphic.

As there, \(W\) is an ordinary \(U\)-module and is a sum of copies of \(U\). Its one-dimensional grade zero forces \(W=U\). All graded dimensions and the central charge were retained. \(\square\)

This avoids proving the stronger actual tensor identities \(P_*F=F\) on the original VOA. It also avoids requiring the chosen original complex lifts to lie in an augmented positive invariant fiber. The new scalar conditions (24) are not consequences of ordinary complex solvability of \(AR=F\); their vanishing remains to be obtained from actual multiplication or trace identities.

## Strict boundary

A finite linear example demonstrates the strict distinction between the two lifting requirements. It is not a VOA counterexample.

Let \(G=O(2,\mathbb C)\), choose a nonzero isotropic vector \(a\in\mathbb C^2\), and take the base tensor to be \(a\). Its invariant quotient agrees with that of the real vector \(0\), so it satisfies the base reflection-positivity condition. Define

\[
 A=a a^t,\qquad F=a:\mathbb C\longrightarrow\mathbb C^2.
 \tag{26}
\]

Then

\[
 M=AA^t=0,\qquad P_*=0,\qquad
 \varepsilon_A(F)=a^ta=0,
 \qquad P_*F\ne F.
 \tag{27}
\]

The lift equation \(Ar=F\) has complex solutions, but every such solution satisfies \(a^tr=1\). No valid original lift can have augmented reflection positivity: at a real invariant-fiber point, \(a^ta=0\) would force \(a=0\), contradicting the preserved invariant \(a^tr=1\).

The real base representative instead has \(A=F=0\), where the canonical zero lift is valid. Thus the scalar-witness theorem permits a real replacement in circumstances where preserving an actual original lift with augmented positivity is impossible.

## Polynomial scalar witness

The vanishing target admits a denominator-free polynomial numerator. Write \(e_j(X)\) for the coefficient of \(u^j\) in \(\det(I+uX)\), with \(e_0=1\) and \(e_j=0\) above the target dimension. Let \(s\) be the degree of the nonzero factor of \(\chi_M\). Under (1), it is the rank of \(A(r)\) at every real invariant-fiber representative, and \(e_s(M)>0\).

Define

\[
 \Delta_A(F)
 =\left.\frac{d}{dt}\,
 e_{s+1}(AA^t+tFF^t)\right|_{t=0}.
 \tag{28}
\]

**Proposition 5.** Under (1),

\[
 \boxed{\quad
 \Delta_A(F)=e_s(M)\varepsilon_A(F).
 \quad}
 \tag{29}
\]

Thus the required scalar vanishes exactly when the polynomial closed contraction \(\Delta_A(F)\) vanishes. Its mixed-moment expression is

\[
 \Delta_A(F)
 =\sum_{j=0}^{s}(-1)^j e_{s-j}(M)
       \operatorname{Tr}_D(F^tM^jF).
 \tag{30}
\]

It is also the squared contraction of the actual exterior evaluation

\[
 \begin{aligned}
 \Xi_{A,F}:\bigwedge^sP\otimes D
 &\longrightarrow\bigwedge^{s+1}Q,\\
 (p_1\wedge\cdots\wedge p_s)\otimes d
 &\longmapsto Ap_1\wedge\cdots\wedge Ap_s\wedge Fd,\\
 \Delta_A(F)&=\operatorname{Tr}(\Xi_{A,F}^t\Xi_{A,F}).
 \end{aligned}
 \tag{31}
\]

The exterior spaces carry the forms for which the wedges of an orthonormal basis are orthonormal. Equations (30) and (31) hold as complex polynomial identities without (1).

**Proof.** At a real representative, diagonalize \(M\) as
\(\operatorname{diag}(\lambda_1,\ldots,\lambda_s,0,\ldots,0)\), with all \(\lambda_i>0\). The first variation of \(e_{s+1}\) is the product \(\lambda_1\cdots\lambda_s=e_s(M)\) times the trace of \(FF^t\) on the zero eigenspace. This is (29), including \(s=0\) and the full-rank case. Invariant values agree at the original point. Differentiating the elementary-symmetric polynomial gives (30). Cauchy–Binet applied to the block evaluation \([A,\sqrt t F]\) gives (31): its term linear in \(t\) selects exactly one \(F\) slot and \(s\) distinct \(A\) slots. \(\square\)

This formulation replaces a rational zero test by a finite polynomial OPE-contraction identity. It does not supply that identity. Nor does it remove the scale from any integral comparison: \(e_s(M)\) need not be a unit in an integral coefficient ring, and the canonical lifting coupon still uses its specified spectral denominator.

## Analytic interface

The scalar (9) is a finite closed trace of actual word maps and their rational spectral projector. This is a narrower comparison target than a global inverse cap. The [annular word construction](annular-wightman-trace.md) provides actual nuclear paired-word returns, but it does not identify their returned operator with \(P_*\), or evaluate (9).

The source and target restrictions remain essential in any such comparison. Reweighting a fixed finite source gives (17), whereas a target-side operation that introduces arbitrary target states can enlarge the image but may cease to be an allowed negative-word, \(C_2\), or Zhu source. Over an integral lattice, the pairing denominator and the inverse spectral denominator must additionally be retained. The real-fiber argument proves no unit normalization for those denominators.

In particular, the [selected annular source normalization](selected-annular-source-normalization.md) identifies the coefficient content of unrestricted crossed source markings with the original Gram minor ideals. That integral calculation retains the scale which appears here as \(e_s(M)\). The polynomial exterior zero test (28)–(31) supplies neither a unit Gram normalization nor the required trace vanishing.
