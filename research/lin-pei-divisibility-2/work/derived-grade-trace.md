# Derived grade quotient and its trace period

Research date: 2026-10-25. The [entry](../ENTRY.md) was reread in full. Contracting an omitted grade in the actual mode category makes its returning channels into explicit derived boundaries. The normalized trace does not automatically descend through those boundaries. On the established conformal-line channel, the obstruction has the full order-three, order-four or order-two phase. It is an explicit degree-one source-relative class, rather than a cancellation of that phase. A second finite chain detects a specified multiple of the selected critical scalar without replacing rank \(d_n\) by \(d_n^2\).

## Actual category and adjoined contraction

Let \(R\) be the supplied coefficient DVR, \(K\) its fraction field, and \(J=K/R\). Fix a finite grade horizon containing the critical grade \(n\) and the intermediate grades under consideration. Use the actual mode-generated \(R\)-linear category \(\mathscr C\): its objects are the corresponding integral grade modules, its arrows are the specified actual mode operators and their compositions, and its morphism modules are their actual operator images. No full matrix algebra is substituted for those images.

Write \(P=A_n\) and \(C=\operatorname{End}_{\mathscr C}(P)\), with any required enlargement of the critical physical order made explicit by the chosen arrows. The constructions below apply in particular when \(C=C_n\) is the established physical state order.

For a set \(S\) of omitted grades, freely adjoin endomorphisms

\[
h_s:s\longrightarrow s,\qquad |h_s|=1,\qquad
\partial h_s=1_s\quad(s\in S)
\tag{1}
\]

in homological grading. The original arrows have degree zero and differential zero. Extend \(\partial\) by the signed Leibniz rule, and call the resulting differential graded category \(\mathscr D\). This is the specified formal derived quotient construction. It does not assert that the original VOA mode category already contained contractions (1).

If \(a:s\to P\) and \(b:P\to s\) are actual arrows, the new path

\[
K(a,b)=a h_s b
\tag{2}
\]

has degree one and satisfies the literal equation

\[
\boxed{\partial K(a,b)=ab.}
\tag{3}
\]

All state products in (3) are the actual mode compositions; only the contraction \(h_s\) is adjoined.

## The exact degree-zero trace criterion

Let

\[
\mathcal I_S=
\sum_{s\in S}
\operatorname{Hom}_{\mathscr C}(s,P)
\operatorname{Hom}_{\mathscr C}(P,s)
\subseteq C
\tag{4}
\]

be the actual factorization ideal through the omitted objects. It is an ideal because the morphism modules are stable under composition with \(C\). In the critical differential graded corner \(D=\operatorname{End}_{\mathscr D}(P)\),

\[
D_0=C,\qquad
\partial D_1=\mathcal I_S.
\]

Indeed, every degree-one word contains exactly one \(h_s\), so has the form (2) after composing its adjacent original arrows. Hence

\[
\boxed{H_0(D)=C/\mathcal I_S.}
\tag{5}
\]

No higher-degree word contributes a new boundary directly to degree zero.

Suppose \(\tau:C\to J\) is an \(R\)-linear trace, so \(\tau([C,C])=0\). Regard it as a degree-zero Hochschild cocycle on \(C\). There is a scalar cyclic trace on \(D\), with target \(J[0]\) and the prescribed values \(\tau\), exactly when

\[
\boxed{\tau(\mathcal I_S)=0.}
\tag{6}
\]

Necessity follows from (3). For sufficiency, set the functional equal to \(\tau\) on \(D_0=C\) and zero on every positive internal or Hochschild degree. Total degree-one boundaries consist precisely of internal boundaries from \(D_1\) and degree-zero commutators. Conditions (6) and \(\tau([C,C])=0\) kill both.

The same functional is a closed \(R[[u]]\)-linear map

\[
CC^-_\bullet(D)\longrightarrow J[0],\qquad uJ=0.
\tag{7}
\]

Positive powers of \(u\) map to zero, so (6) is again the exact condition for this prescribed scalar normalization. A different target with higher components or a different source-relative period is not excluded by this statement.

## The conformal return detects the full phase

Now impose exactly the established channel hypotheses

\[
V_2=K\omega,\qquad n\ge3.
\tag{8}
\]

The [actual localized channel](projector-holomorphic-relation.md#isolating-the-actual-conformal-channel-as-a-field) supplies integral operators

\[
B_u:A_2\longrightarrow P,\qquad
B_v^\dagger:P\longrightarrow A_2,\qquad u,v\in P,
\]
\[
\boxed{B_uB_v^\dagger=\nu\,uB(v,-),\qquad \nu=n/12.}
\tag{9}
\]

These are realized by actual finite mode words and full-field localization through a common cutoff. Let

\[
Q=j(P)\subset P^*,\qquad j(v)=B(v,-),\qquad
T=PQ,\qquad B(P,P)=gR.
\tag{10}
\]

If grade two is included in \(S\), (9) gives

\[
\boxed{\mathcal I_S\supseteq \nu T.}
\tag{11}
\]

Only containment is asserted for the full physical category. Other actual arrows can enlarge its factorization ideal.

The critical normalized trace

\[
\tau_g(c)=\frac{\operatorname{Tr}_P(c)}g\pmod R
\tag{12}
\]

has the exact channel values

\[
\boxed{
\tau_g(B_uB_v^\dagger)
=\frac{\nu B(v,u)}g\pmod R,
\qquad
\tau_g(\nu T)=\nu R/R.
}
\tag{13}
\]

The second equality holds because the pairings \(B(v,u)\) generate \(gR\). Choose \(u,v\) with \(B(v,u)=g\), rescaling a minimal pair by a unit if necessary. At a relevant prime put \(\eta=12/n\in R\). The actual adjoined path

\[
K_{u,v}=B_u h_2 B_v^\dagger
\tag{14}
\]

therefore has

\[
\boxed{
\partial K_{u,v}=B_uB_v^\dagger,\qquad
\tau_g(\partial K_{u,v})=\eta^{-1}\pmod R.
}
\tag{15}
\]

When \(\eta\) is a nonunit, this value is nonzero with exact annihilator \(\eta R\). Thus (6) fails for the pointwise prescribed trace \(\tau_g\). The defect retains the full quarter phase for odd \(n\) at two, the half phase for \(n\equiv2\pmod4\), and the third phase for \(3\nmid n\). It is not reduced to a squared rank or to the trace of the universal stress commutator.

The same returning operator is the critical action of the literal enlarged circle generator in [the projector calculation](projector-holomorphic-relation.md#a-literal-circle-generator-realizes-the-whole-rescaled-ideal). Its elliptic correction has the opposite grade-two trace, also computed there. The derived contraction (14) does not make either term integral: it expresses the exact return as a boundary whose normalized value obstructs trace descent.

## A genuine secondary source-relative class

This obstruction has an explicit homological representative. Let \(X=C_\bullet(C)\) be the normalized Hochschild complex of the actual critical order and let \(Y=C_\bullet(D)\) be the total normalized Hochschild complex of the differential graded critical corner. The unital inclusion induces \(i:X\to Y\). Use the cone convention

\[
\operatorname{Cone}(i)_q=Y_q\oplus X_{q-1},
\qquad
d(y,x)=(d_Yy+ix,-d_Xx).
\tag{16}
\]

Since \(K_{u,v}\) has internal degree one and Hochschild degree zero, (15) gives the actual cone cycle

\[
\boxed{
\gamma_{u,v}
=\bigl(-K_{u,v},B_uB_v^\dagger\bigr)
\in Z_1\operatorname{Cone}(i).
}
\tag{17}
\]

The source trace defines a closed degree-one cochain

\[
\boxed{
\Theta_{\tau_g}(y,x)=\tau_g(x).
}
\tag{18}
\]

Its closure uses only that \(\tau_g\) kills source Hochschild boundaries. Equations (13) and (17) give

\[
\boxed{
\Theta_{\tau_g}(\gamma_{u,v})
=\frac{\nu B(v,u)}g\pmod R.
}
\tag{19}
\]

For the minimal pair, this is \(1/\eta\). Hence \([\Theta_{\tau_g}]\) is nonzero in the source-relative cohomology whenever \(\eta\) is a nonunit. This is a secondary degree-one period of the specified inclusion. It is not the original native degree-two source period, and no degree identification is being inferred.

The class cannot be erased merely by adding more target homotopies while fixing the source and its trace: (18) remains a closed cone cochain and (17) remains its detected cycle. To remove the period one must change the source normalization, supply a different relative comparison, or prove the required selected cancellation rather than demand pointwise extension.

## A finite path for a multiple of the selected scalar

The selected scalar can also be retained explicitly. Put

\[
\delta R=\operatorname{Ann}_R(P^*/Q),\qquad
r=\nu g\in R,\qquad
s=r1_P,\qquad
\mu=\tau_g(s)=\nu\,\operatorname{rank}_R(P)\pmod R.
\tag{20}
\]

The integrality premise on \(r\) is the established selected-state premise. It is not added universally outside that scope.

Choose a basis \(p_i\) of \(P\), with ordinary dual \(p^i\). Since \(\delta p^i\in Q\), choose \(v_i\in P\) such that

\[
B(v_i,-)=\delta p^i.
\]

Then

\[
\sum_i p_iB(v_i,-)=\delta1_P.
\]

The following finite path sum uses the actual channel on those states:

\[
\boxed{
K_s=\sum_i B_{p_i}h_2B_{v_i}^\dagger,\qquad
\partial K_s=\nu\delta1_P
=\frac{\delta}{g}s.
}
\tag{21}
\]

The quotient \(\delta/g\) lies in \(R\): the pairing-value ideal is the smallest Gram elementary-divisor ideal, while \(\delta\) is the largest denominator exponent of the dual row. Equivalently, this divisibility follows directly from a Gram matrix and its Smith form over the DVR.

The associated cone cycle has the explicit selected value

\[
\boxed{
\Theta_{\tau_g}\left(-K_s,\frac{\delta}{g}s\right)
=\frac{\delta}{g}\,\mu.
}
\tag{22}
\]

Only \(\operatorname{rank}_R(P)=d_n\) occurs. No trace on the regular matrix order is substituted. The factors \(\delta\), \(g\), and the scalar-current denominator are distinct; (21) does not identify them.

Thus any normalization-preserving scalar trace descent through this contraction must at least satisfy
\((\delta/g)\mu=0\).
If \(\delta/g\) is a unit, that necessary condition is exactly \(\mu=0\). The construction supplies the obstruction chain; it does not prove that a trace with this normalization descends.

## Preserving only the selected value is a different problem

The failure of pointwise extension does not rule out a correction that changes individual critical trace values while preserving the selected scalar. This distinction is essential: the minimal-pair value in (15) can be nonzero even for a VOA whose full selected rank satisfies Lin–Pei.

For the purely \(R\)-linear scalar problem, there is an exact criterion. Set

\[
H=C/[C,C],\qquad
\overline{\mathcal I}_S=\operatorname{im}(\mathcal I_S\to H),
\qquad L=R[s]\subseteq H.
\tag{23}
\]

The trace \(\tau_g\) descends to \(H\). A corrected cyclic trace \(\tau'\) on \(C\) that agrees with \(\tau_g\) on \(L\) and descends through the derived contraction exists exactly when

\[
\boxed{
\tau_g(\overline{\mathcal I}_S\cap L)=0.
}
\tag{24}
\]

Necessity follows because \(\tau'\) vanishes on \(\overline{\mathcal I}_S\). For sufficiency, the prescribed trace on \(L\) defines a functional on its image in \(H/\overline{\mathcal I}_S\) precisely under (24). Since \(J=K/R\) is injective over the DVR, extend that functional to \(H/\overline{\mathcal I}_S\), then pull it back. This proof concerns \(R\)-linear scalar traces; it supplies neither separated-mark linearity nor an actual \(H_I\)-valued current correction.

Equation (21) gives one explicit element of the intersection in (24), and hence the necessary scalar condition from (22). Additional actual return channels or critical commutators can impose further conditions. No sufficiency for the native normalized cyclic comparison is inferred from this scalar extension criterion.

## Source boundary

The contracted grade-two object is an actual intermediate module. It is not the original old-current source, which retains labelled cycles such as
\(-[E_d;\epsilon(T+n)\bar v]\).
A native attachment must specify how that source and its lift-period relations map to the derived mode quotient. Declaring \(h_2\) in (1) does not supply such a map.

The finite derived quotient therefore provides a useful boundary calculation: the omitted channel is a real boundary with the exact nonzero normalization (15), and its source-relative period is (19). It does not cancel the scalar Bockstein. Any comparison claiming that cancellation must retain this period or explain an allowed selected correction satisfying the stronger native requirements.
