# Collision expansion map

Status: formal collision gives an integral chain map from the actual two-mark current presentation to the Laurent-series completion of the one-mark presentation. Its composition with vacuum insertion is the coefficient-expansion map. Together with an explicit Cauchy-current homotopy in degree zero, this proves integral vacuum propagation on ordinary coinvariants, including the selected ideal-labelled module. It does not identify all higher current homology or the complete derived chiral sewing object. Written 2026-10-23.

## Scope and coefficient ring

The [entry](../ENTRY.md) was read in full. Use the actual integral vertex algebra \(A\), a graded \(A\)-module \(M\), and a coordinate-stable vertex ideal \(I\subseteq A\). The application has \(M=U\) or \(M=Q_\nu=U/C\), with \(I=A\cap\nu^{-1}U\). The auxiliary module may be all of \(A\), or, for the original-row invariants problem, the actual \(I\)-current module

\[
A_I^\circ=R\mathbf1+I
=R\mathbf1\oplus I_{>0}.
\tag{1}
\]

Its stability follows from the ideal property and the creation formula. The direct sum in (1) uses the conformal grading; any degree-zero part of \(I\) is already contained in \(R\mathbf1\).

Fix a finite sewing order \(N\), write

\[
B=R[Q]/Q^N,
\qquad S_B=B[t,t^{-1},(t-1)^{-1}],
\qquad \delta=t-1.
\tag{2}
\]

The coefficient expansion is

\[
S_B\hookrightarrow B((\delta)),
\qquad t\mapsto1+\delta.
\tag{3}
\]

No residue-characteristic integer is inverted. The chosen expansion corresponds to colliding the auxiliary mark \(t\) with the original mark \(1\). The current presentations retain their labels and actual commutator relations, or equivalently use simultaneous operator Lie algebras acting on the compared modules. Separate operator-image quotients are not substituted for these compatible presentations.

## Expansion of the global current

Let \(\mathfrak g_2\) denote the actual global currents with poles at \(1,t\), and \(\mathfrak g_1\) those with poles only at \(1\), regular on the original node charts. Work with all labels in \(A\), or with labels in \(I\) on both sides. A two-mark current admits an integral expansion

\[
\boxed{
\operatorname{Exp}_\delta J
=\sum_{r\ge r_0}\delta^rJ_r,
\qquad J_r\in\mathfrak g_1.
}
\tag{4}
\]

The lower bound \(r_0\) depends on the given current and is finite. For the constructed Tate currents this follows directly from their rational dependence on \(t\), the integral zeta kernel, and its Hasse derivatives. For example,

\[
\frac1{(z-t)^j}
=\sum_{r\ge0}\binom{j+r-1}{r}
\frac{\delta^r}{(z-1)^{j+r}}.
\tag{5}
\]

The growing pole order at the merged mark causes no integer denominator. Expanding \(t^{-r}=(1+\delta)^{-r}\) also uses integral binomials. At any fixed sewing order, every coefficient in (4) is an actual one-mark global current. Ellipticity and regularity at the old node hold coefficientwise; at the node, \(z-t\) and the corresponding opposite-branch factors remain units after this expansion.

The expansion commutes with products, coordinate differentiation, and actual state products. Consequently it preserves the current commutator. It is a homomorphism into the Laurent completion of the one-mark current presentation, with the supplied positive-coordinate descendant terms retained.

## Fusion on the coefficient module

At the original mark use the coordinate \(x=z-1\), and at the auxiliary mark use \(v=z/t-1\). Define

\[
\boxed{
F_\delta(u\otimes a)
=Y_M((1+\delta)^{L_0}a,\delta)u.
}
\tag{6}
\]

This is an integral map from finite state tensors to \(M((\delta))\). For homogeneous \(a\), the scaling factor is an ordinary nonnegative integral power of \(1+\delta\). Lower truncation of the module field gives a finite lower Laurent bound, and each coefficient is a finite state. The same statement holds for torsion modules such as \(Q_\nu\); it uses only the actual module identities.

The scaling in (6) is forced by the auxiliary coordinate. If \(\zeta=z-t=t v\), the additive-coordinate state is \(t^{L_0}a\). For a homogeneous current label \(\alpha\in A_h\), the multiplicative and additive current actions satisfy

\[
t^{L_0}\rho_t^{\rm mult}(J)a
=\rho_t^{\rm add}(J)t^{L_0}a.
\tag{7}
\]

This follows termwise from \(t^{L_0}\alpha_jt^{-L_0}=t^{h-j-1}\alpha_j\) and the differential factor in the transformed current coefficient.

## Exact equivariance by the module Jacobi identity

The two-mark action is the sum of the actual actions at the two marks. The map (6) is equivariant with respect to (4):

\[
\boxed{
F_\delta\bigl(\rho_2(J)(u\otimes a)\bigr)
=\rho_1(\operatorname{Exp}_\delta J)
F_\delta(u\otimes a).
}
\tag{8}
\]

Here the main-point expansion of the original two-mark current and the merged expansion are different, and both are required. For a homogeneous label \(\alpha\), write \(g(x,\delta)\) for its additive-coordinate current coefficient and \(a_\delta=(1+\delta)^{L_0}a\). The formal residue form of the module Jacobi identity is

\[
\begin{aligned}
&\operatorname{Res}_x\iota_{x,\delta}g(x,\delta)
Y_M(\alpha,x)Y_M(a_\delta,\delta)u\\
&\quad-
\operatorname{Res}_x\iota_{\delta,x}g(x,\delta)
Y_M(a_\delta,\delta)Y_M(\alpha,x)u\\
&=\operatorname{Res}_\zeta\iota_{\delta,\zeta}g(\delta+\zeta,\delta)
Y_M(Y_A(\alpha,\zeta)a_\delta,\delta)u.
\end{aligned}
\tag{9}
\]

The first term is the merged current action, the second is fusion after the main-mark action, and the third is fusion after the auxiliary action, using (7). The symbols \(\iota\) specify the integral binomial expansions in the indicated order. Formula (9) follows from the ordinary formal Jacobi identity by multiplying its formal delta functions by the rational current coefficient. It uses no analytic contour limit or division by a factorial.

There is no uncontrolled application of an infinite positive-mode current to an arbitrary completed state. In the right side of (8), the current has a lower-bounded Laurent expansion (4), and the fused state has a lower-bounded Laurent expansion (6). A fixed coefficient of \(\delta\) has only finitely many pairs of coefficients. Each current coefficient then acts on an actual finite state by the accepted lower truncation. On the source side, both local current actions on a fixed finite tensor are finite before fusion.

## The chain map and its left inverse property

Let \(\mathscr C_1\) be the one-mark current Chevalley presentation and \(\mathscr C_2\) the compatible two-mark presentation. Equations (4) and (8) give an actual chain map

\[
\boxed{
\mathscr F:\mathscr C_2
\longrightarrow\mathscr C_1((\delta)),
}
\tag{10}
\]

specified on a finite generator by

\[
[J_1,\ldots,J_k;u\otimes a]
\longmapsto
[\operatorname{Exp}_\delta J_1,\ldots,
\operatorname{Exp}_\delta J_k;
F_\delta(u\otimes a)].
\tag{11}
\]

The bracket terms commute with (11) because current expansion preserves brackets, and the module-action terms commute by (8). Finite products of lower-bounded series again have finite coefficients, so (11) is defined in every displayed Chevalley degree. The target is the coefficientwise Laurent completion of the old complex. No assertion about arbitrary series of source tensors with unbounded fusion pole order is made.

Let \(\iota:\mathscr C_1\otimes_BS_B\to\mathscr C_2\) be genuine vacuum insertion. Since \(Y_M(\mathbf1,\delta)=\operatorname{id}\),

\[
\boxed{\mathscr F\iota=\operatorname{Exp}_\delta}
\tag{12}
\]

strictly on chains. An old current is unchanged, apart from expansion of any scalar \(t\)-coefficient. This is a left inverse after the stated coefficient expansion, not a claim that the right composite is chain homotopic to the identity over the separated-mark ring.

It also gives a precise injectivity statement on this current homology. Coefficientwise Laurent completion satisfies

\[
H_j(\mathscr C_1((\delta)))
=H_j(\mathscr C_1)((\delta)),
\tag{13}
\]

because the differential acts coefficientwise, products of module sequences are exact, and localization at \(\delta\) is exact. For any \(B\)-module \(T\), the expansion

\[
T\otimes_B S_B\longrightarrow T((\delta))
\tag{14}
\]

is injective: write a finite element over a common denominator \(\delta^r(1+\delta)^s\), then multiply its zero expansion by that unit; all coefficients of its finite numerator must vanish. Since \(S_B\) is flat over \(B\), equations (12)–(14) imply that vacuum insertion is injective on every homology group of these compatible current presentations.

This conclusion concerns the explicitly used current complex and its formal collision target. It does not identify that complex with the full integral derived chiral sewing object.

## An explicit inverse on ordinary coinvariants

There is an integral degree-zero homotopy which supplies the other half on \(H_0\). For homogeneous \(a\in A_h\), take the actual global Cauchy current

\[
\mathcal D_a(z,t,Q)
=\bigl(Z(z/t,Q)-Z(z,Q)\bigr)z^{h-1}a\,dz.
\tag{15}
\]

Its auxiliary residue on the genuine vacuum is exactly \(a\), in the multiplicative coordinate at \(t\). All other auxiliary Taylor modes annihilate the vacuum. Let \(X_{a,t}\) be its main-mark action, and define

\[
\boxed{P_t(u\otimes a)=-X_{a,t}u.}
\tag{16}
\]

The main pole has order one, so the operator uses mode \(-1\) and nonnegative modes only. Hence (16) is finite and filtered by total conformal weight:

\[
P_t(M_m\otimes A_h)\subseteq M_{\le m+h}\otimes_BS_B.
\tag{17}
\]

For \(a=\mathbf1\), the main residue is \(-\operatorname{id}\), and (16) gives \(P_t(u\otimes\mathbf1)=u\).

The exact two-mark boundary is

\[
\boxed{
d[\mathcal D_a;u\otimes\mathbf1]
=u\otimes a-\iota P_t(u\otimes a).
}
\tag{18}
\]

If only \(I\)-labelled currents are used, restrict the auxiliary module to (1). For positive-weight \(a\in I\), the current (15) is allowed. On the scalar-vacuum summand set \(P_t(u\otimes\mathbf1)=u\) and take the degree-one homotopy to be zero. This is well-defined using the graded decomposition in (1), and (18) holds on every positive-weight summand. No forbidden current with label \(\mathbf1\notin I\) is needed for that homotopy.

Equation (18) proves surjectivity of vacuum insertion on ordinary coinvariants. Together with the injectivity already proved from (12), it gives

\[
\boxed{
H_0(\mathscr C_1)\otimes_BS_B
\xrightarrow[\;P_t\;]{\;\iota\;}
H_0(\mathscr C_2)
\quad\text{as inverse isomorphisms}.
}
\tag{19}
\]

The map \(P_t\) descends to the quotient: if a two-mark state is a current boundary, (18) shows that its \(\iota P_t\)-image is zero in two-mark homology, and injectivity of \(\iota\) implies its \(P_t\)-image is zero in one-mark homology. This argument does not assert a higher-degree chain inverse for \(P_t\).

In particular, every old Ward-invariant functional has a unique two-mark extension given by composition with \(P_t\). This includes torsion-valued functionals. The uncorrected vacuum linking functional is not assumed to be Ward-invariant; its original-row obstruction remains relevant.

## The selected global chain after collision

For the actual \(\Gamma_n\) of [channel sewing](channel-sewing-map.md), the auxiliary input in every degree-one term is \(\mathbf1\). Consequently its collision image has the especially simple form

\[
\boxed{
\mathscr F_1(\Gamma_n)
=(-1)^n\sum_{i,k}
[\operatorname{Exp}_\delta\mathcal J_{n,n-k}^{(L)}(\alpha_{ik});v_i].
}
\tag{20}
\]

Every Laurent coefficient is an actual old global chain. The exact boundary is

\[
d\mathscr F_1(\Gamma_n)
=Q^n\bigl(\widetilde G_n+\mathcal N_n
+F_\delta(\mathfrak K_n)\bigr)
\pmod{Q^{n+1}}.
\tag{21}
\]

The accepted compensator calculation gives vacuum component \(-d_n\) in its last term, cancelling the \(+d_n\) in \(\widetilde G_n\). This is now the boundary of an actual Laurent series of old global currents. It does not make either selected contribution zero individually.

Equations (10), (18), and (19) resolve integral forgetting on the stated ordinary coinvariants and give an explicit formal chain-level left inverse. The scalar arithmetic question remains whether the corrected original-row functional exists and what its actual value on the retained compensator is. Holomorphicity has not supplied that value or a higher derived propagation theorem in this construction.
