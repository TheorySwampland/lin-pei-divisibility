# Original row invariant correction

Research date: 2026-10-23. The original row-integrality premise now gives an actual invariants connecting class for all selected currents. The correction module is larger than the midpoint quotient and has a canonical description as the part of the torsion-vacuum module pairing integrally with the vertex order. A finite exact sequence computes its obstruction without a midpoint hypothesis. This removes a restriction on the earlier comparison, but neither its vanishing nor the selected nonvacuum cancellation is established.

Continuation: the [ordinary dyadic Ward obstruction](ordinary-dyadic-ward-obstruction.md) proves that the full ordinary class \(\beta_{I_4}\) is nonzero for odd \(n\) in the conformal-line branch. An actual weight-four current detects it at sewing cutoffs at least four, even with completed midpoint corrections. This excludes that full invariant lift; it is neither a Lin–Pei counterexample nor a determination of the critical rank phase. The finite criteria and conditional endpoint equations below remain valid.

The [entry](../ENTRY.md) was reread in full. The lattices, current and finite selected boundary are the accepted constructions in [fractional leg descent](fractional-leg-descent.md), [torsion-vacuum Ward comparison](torsion-vacuum-ward.md), and [origin nonvacuum sewing](origin-nonvacuum-sewing.md). The midpoint-only invariants sequence in the second note remains valid in its original scope. The construction below uses a different kernel to reach the weaker premise.

## The intrinsic correction module

Let \(S\) be the coefficient DVR, with fraction field \(F\), and retain the actual coordinate-stable lattices

\[
A\subseteq L=L^\#\subseteq U=A^\#,
\qquad \nu=u/a\notin S,
\tag{1}
\]

where \(u\) is a unit and \(a\) is a nonunit. Define

\[
C=L\cap\nu^{-1}U,
\qquad Q=U/C,
\qquad E=(\nu A+L)/A,
\tag{2}
\]

and the two actual vertex ideals

\[
D=A\cap\nu^{-1}L,
\qquad I=A\cap\nu^{-1}U.
\tag{3}
\]

The inclusions are \(D\subseteq I\subseteq A\). Each ideal is stable under the supplied coordinate distributions. These facts follow from the actual \(A\)-module structures of \(L,U\), not from an integral fusion category.

The correction module appropriate to \(I\) is

\[
\boxed{
H_I=\frac{\nu I+L}{A}
=\frac{(\nu A+L)\cap U}{A}.
}
\tag{4}
\]

For the equality, if \(\nu b+l\in U\), then \(\nu b\in U\) because \(l\in L\subseteq U\); this is exactly \(b\in I\). Thus \(H_I\) is an actual graded \(A\)-module. It is the largest submodule of \(E\) with representatives in \(U\), equivalently with integral pairing against \(A\).

There are exact sequences of actual modules

\[
\boxed{
0\longrightarrow H_I\longrightarrow E
\xrightarrow{\ r\ }A/I\longrightarrow0,
\qquad
r(\nu b+l+A)=b+I,
}
\tag{5}
\]

\[
\boxed{
0\longrightarrow H=L/A\longrightarrow H_I
\longrightarrow I/D\longrightarrow0.
}
\tag{6}
\]

To check (5), a change of decomposition has \(\nu(b-b')\in L\), hence \(b-b'\in D\subseteq I\). The kernel is exactly (4). For (6), the map \(I\to H_I/H\) sends \(b\) to \(\nu b+L\); its kernel is \(D\). Consequently the added correction is the image of the actual fractional-leg map, in every grade, rather than a freely chosen enlargement.

The added quotient has a uniform scalar bound: \(aI\subseteq D\), since \(\nu aI=uI\subseteq A\subseteq L\). Thus \(a(H_I/H)=0\), even if the exponents of the original graded quotients \(H_h\) are unbounded as \(h\) grows.

## Duality with the vacuum generated submodule

The natural map \(A\to Q\) has kernel

\[
A\cap C=A\cap\nu^{-1}U=I.
\]

It therefore identifies the vacuum generated submodule with

\[
V_\nu=A/I\subseteq Q.
\tag{7}
\]

The perfect grade-wise linking pairing \(Q\times E\to F/S\) restricts to the explicit perfect pairing

\[
\boxed{
V_\nu\times(E/H_I)\longrightarrow F/S,
\qquad
(x+I,b+I)\longmapsto\nu B(x,b)\bmod S,
}
\tag{8}
\]

where the second argument uses (5). Its annihilator in either copy of \(A\) is precisely \(I\): integrality of \(\nu B(x,A)\) is the defining condition \(\nu x\in U\). Finite torsion module duality then gives perfectness. In particular the quotient in (5) is canonically the linking dual of (7), not merely an abstractly isomorphic module.

Equations (5) and (8) are dual to

\[
\boxed{
0\longrightarrow V_\nu\longrightarrow Q
\longrightarrow W_\nu:=Q/V_\nu\longrightarrow0,
\qquad W_\nu^\vee=H_I.
}
\tag{9}
\]

Here \(\vee\) denotes the \(F/S\)-valued linking dual, grade by grade. The entire quotient \(V_\nu\) is annihilated by every mode of every label in \(I\), because \(I\) is a vertex ideal. This is stronger than the assertion that those modes annihilate the vacuum vector alone.

The grade-zero terms are

\[
I_0=aS\mathbf1,
\qquad V_{\nu,0}=S/aS,
\qquad H_{I,0}=0,
\qquad v_\nu=\nu\mathbf1+A\in E_0.
\tag{10}
\]

Thus enlarging the correction from \(H\) to \(H_I\) still cannot change the selected vacuum value.

## The invariants connecting class under the original premise

Assume only

\[
P=A_n,\qquad \nu P\subseteq U_n,
\quad\text{equivalently}\quad P\subseteq I_n.
\tag{11}
\]

Let \(\mathfrak g_I\) be the Lie algebra generated by the actual global residue operators with state labels in \(I\). As before, this is an operator Lie algebra; no Lie structure on an unsaturated presentation is assumed. Use its contragredient action \(\sigma(J)=-\rho(J)^\dagger\) on the linking-dual completion. The action on \(E/H_I\) is zero by (8) and the vanishing of the \(I\)-action on \(V_\nu\).

The exact sequence (5) therefore has a genuine invariants connecting class

\[
\boxed{
\beta_I=\delta([\mathbf1])
\in H^1(\mathfrak g_I,\widehat H_I),
\qquad
c_I(J)=-\rho(J)^\dagger v_\nu.
}
\tag{12}
\]

All completions are algebraic duals of direct sums of conformal grades, with the same finite sewing truncation as the selected current. Transposed residue operators act on them. The cocycle identity in (12) is the actual module commutator identity.

Every selected periodized current \(J_n(p)\), \(p\in P\), now belongs to \(\mathfrak g_I\) by (11). The accepted adjoint calculation gives

\[
\boxed{
[Q^n]\rho(J_n(p))^\dagger v_\nu
=\nu(-1)^{n-1}e^{-T}e^{-L_1}p
\quad\text{in }\widehat H_I.
}
\tag{13}
\]

The right side belongs to \(\nu I/A\subseteq H_I\) because \(I\) is coordinate-stable. Pairing with the selected finite carrier uses only weights at most \(4n\), so its exponential notation entails a finite divided-coordinate sum there.

The class (12) vanishes exactly when an actual correction \(h\in\widehat H_I\) satisfies

\[
\rho(J)^\dagger(v_\nu-h)=0
\qquad(J\in\mathfrak g_I).
\tag{14}
\]

This is now an invariants problem under the original premise. It does not assert that such a correction exists. When the midpoint premise holds, the earlier smaller \(\mathfrak g_D\)-problem with coefficients \(H\) maps naturally to the restriction of this one. No converse reduction to \(H\) is asserted.

## The finite selected connecting map

Put \(S_n^Q=S[Q]/Q^{n+1}\). Since \(P\subseteq I_n\), the selected grade of the vacuum submodule vanishes:

\[
V_{\nu,n}=0,
\qquad Q_n\xrightarrow{\sim}W_{\nu,n}.
\tag{15}
\]

Dually, \(H_{I,n}=E_n\): the original premise permits the full selected linking-dual grade as a correction, while preserving the degree-zero vacuum. Its quotient by \(H_n\) is precisely \(A_n/D_n\), the earlier selected fractional-leg image.

The complete selected current has the same degree-one module on both sides of (9). Specifically, let

\[
\mathcal C_1=(P\otimes_S Q_n)\otimes_SS_n^Q,
\qquad
\mathcal C_0=Q_{\leq4n}\otimes_SS_n^Q,
\tag{16}
\]

with the actual differential

\[
d(p\otimes x)=\overline{S_n(p,x)}-Q^n\overline{G_n(p,x)}.
\tag{17}
\]

Project its degree-zero carrier to \(W_\nu\) to obtain \(\overline{\mathcal C}\). Equation (15) leaves its degree-one carrier equal to (16). Thus there is an exact sequence of finite two-term complexes

\[
\boxed{
0\longrightarrow
\mathcal V:=(V_\nu)_{\leq4n}\otimes_SS_n^Q[0]
\longrightarrow\mathcal C
\longrightarrow\overline{\mathcal C}
\longrightarrow0.
}
\tag{18}
\]

Only this selected differential is truncated. No assertion that all current actions preserve a cut in conformal weight is made.

Let \(\varepsilon(x)=B(x,v_\nu)\bmod S\), and on coefficient series use the pairing followed by extraction of \(Q^n\). Its restriction \(f_0\) to \(\mathcal V\) is a degree-zero cocycle. The finite connecting map has representative

\[
\boxed{
\partial_I(f_0)=[d^*\varepsilon]
\in H^1\!\left(\operatorname{Hom}_S
(\overline{\mathcal C},F/S)\right).
}
\tag{19}
\]

On the constant selected generator \(p\otimes x\), this representative is \(-\nu B(x,p)\bmod S\). On the canonical coevaluation it is \(-\nu d_n\). Unless the projected chain is a cycle, this last evaluation is not a homology pairing.

As \(F/S\) is injective over the DVR, there is an exact finite criterion

\[
\boxed{
\partial_I(f_0)=0
\iff
f_0\bigl(\mathcal V\cap\operatorname{im}d\bigr)=0.
}
\tag{20}
\]

Indeed, the right side is precisely the condition for extending \(f_0\) over \(\mathcal V+\operatorname{im}d\) while killing \(\operatorname{im}d\); injectivity extends it to \(\mathcal C_0\). Under (9), the difference between such an extension and \(\varepsilon\) is represented by a finite correction in \(H_I\). Formula (20) is therefore the correct finite solvability test without imposing midpoint row integrality.

## The nonvacuum relation remains

For the canonical selected chain, the accepted full endpoint is

\[
\eta=\overline{\widetilde S_n}
-Q^n\left(d_n[\mathbf1]+\overline{\widetilde G_n^+}\right).
\tag{21}
\]

If (14), or the finite criterion (20), supplies a correction \(h(Q)=\sum_{r=0}^nQ^rh_r\), its zero conformal weight vanishes by (10). Pairing the whole boundary with the corrected functional consequently gives

\[
\boxed{
B(\overline{\widetilde S_n},h_n)
-B(\overline{\widetilde G_n^+},h_0)
=-\nu d_n\pmod S,
\qquad h_r\in\widehat H_I.
}
\tag{22}
\]

This is the earlier selected nonvacuum equation with its correct enlarged coefficient module. Its terms have finite weight bounds \(4n\) and \(2n-1\), respectively. There is no inference that the left side vanishes.

The [normalized characteristic-zero trace](normalized-trace-descent.md) does not settle (12). Its correction lies in the still larger module \(\nu U/A\), and descent even to \(E\) can fail at low weight. Enlarging \(H\) to \(H_I\subseteq E\) does not remove that known obstruction. Conversely, that obstruction does not prohibit a correction intrinsic to \(H_I\).

The original row premise now supplies the selected current chain, its genuine invariants connecting class, and the finite criterion (20) in one compatible module system. The next needed theorem concerns this actual class and the selected value (22), or its comparison with the two-node derived sewing construction. Generic holomorphy alone does not annihilate these torsion modules, and no such cancellation is proved here.
