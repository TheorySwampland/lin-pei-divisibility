# Midpoint choice and stress return

Author derivation, 2026-10-25. The [entry](../ENTRY.md) was reread in full. This note describes a genuine class of changes of the selfdual midpoint lattice and proves that these changes preserve every two-input return into the vacuum Virasoro summand. In particular, reciprocal rescaling of complementary Virasoro modules cannot attenuate those returns or remove existing projection glue in the midpoint itself. An exact discriminant criterion describes what a split midpoint would require. These statements do not exclude all possible changes of midpoint, and do not resolve the full stress correction.

The accepted inputs are [selfdual interpolation](self-dual-module-interpolation.md), the [canonical actual-field order](module-multiplication-descent.md), and the [stress projection criterion](stress-projection-glue.md). No new VOA example, family divisibility test, or independent proof audit is used.

## An actual admissible change

Work over the coefficient DVR \(S\), with uniformizer \(t\), fraction field \(F\), and actual state space \(\mathcal V\). Retain

\[
A=\mathcal A(L)\subseteq L=L^\#\subseteq U=A^\#,
\qquad
U=\operatorname{span}_S\{u_mv:u,v\in L,\ m\in\mathbb Z\}.
\tag{1}
\]

The grades of \(L,U,A\) are finite free, \(L_0=S\mathbf1\), and \(L\) is stable under the full supplied coordinate distributions. Let

\[
\mathcal W=U(\mathrm{Vir})\mathbf1,\qquad
\mathcal R=\mathcal W^\perp,\qquad
\pi:\mathcal V\longrightarrow\mathcal W
\tag{2}
\]

be the characteristic-zero vacuum Virasoro summand and orthogonal projection.

Consider a graded \(F\)-linear isometry \(g\) satisfying

\[
g\mathbf1=\mathbf1,\qquad
gL_j=L_jg\quad(j\in\mathbb Z).
\tag{3}
\]

Assume the following uniform commensurability condition for some finite \(a\ge0\):

\[
t^aL\subseteq gL\subseteq t^{-a}L.
\tag{4}
\]

This is a condition on all grades together. Grade-wise commensurability alone is not substituted for it.

Put \(L'=gL\). It is again selfdual, has normalized vacuum, and is stable under every supplied coordinate distribution. Indeed, over \(F\) the finite coefficients of those actions are expressions in Virasoro operators and the fixed central scalar, so (3) commutes with them. The product lattice satisfies the actual bounds

\[
\boxed{
t^{2a}U\subseteq U'
:=\operatorname{span}_S Y(L')L'
\subseteq t^{-2a}U.
}
\tag{5}
\]

These follow by applying bilinearity of every original vertex product to (4). Thus \(U'_h\) is finite free in every grade, despite allowing products with arbitrarily high input weights. The canonical-order proof now applies to this actual lattice:

\[
\boxed{
A'=\mathcal A(L')=(U')^\#,\qquad
t^{2a}A\subseteq A'\subseteq t^{-2a}A.
}
\tag{6}
\]

The field algebra \(A'\) contains the original conformal vector because (3) makes its modes preserve \(L'\). It contains the vacuum, is closed under all actual state modes, and has integral pairing. Its full coordinate stability follows from the same covariance argument for \(U'\) and duality. If a common initial vertex order is desired, \(A\cap A'\) is a full graded coordinate-stable vertex order acting on both \(L\) and \(L'\).

Consequently (3)–(4) give changes of an actual allowed midpoint, not only changes of a finite bilinear lattice. Such an \(L'\) need not be the canonical interpolation of the original fixed seed \(M\); it remains a selfdual coordinate-stable module for a common actual vertex order.

## Every vacuum return is fixed

Equation (3) implies that \(g\) fixes \(\mathcal W\) pointwise and preserves \(\mathcal R\), hence

\[
\pi g=\pi,\qquad
gY(w,z)=Y(w,z)g\quad(w\in\mathcal W).
\tag{7}
\]

The second equality follows because every field of a vacuum Virasoro descendant is an expression in Virasoro fields and their derivatives.

For \(u\in\mathcal V\) and \(w\in\mathcal W\), skew symmetry gives the exact identity

\[
Y(gu,z)w
=e^{zT}Y(w,-z)gu
=gY(u,z)w.
\tag{8}
\]

For homogeneous \(u\) of weight \(d\), the mode adjoint formula is

\[
(u_m)^\dagger
=(-1)^d\sum_{j\ge0}
\bigl(L_1^{(j)}u\bigr)_{2d-m-j-2}.
\tag{9}
\]

It is finite on fixed inputs. Combining (3), (8), and (9) gives

\[
((gu)_m)^\dagger w=g(u_m)^\dagger w.
\tag{10}
\]

Therefore, for every homogeneous \(w\in\mathcal W\) in the output grade,

\[
\begin{aligned}
B\bigl(w,(gu)_m(gv)\bigr)
&=B\bigl(((gu)_m)^\dagger w,gv\bigr)\\
&=B\bigl((u_m)^\dagger w,v\bigr)\\
&=B(w,u_mv).
\end{aligned}
\]

Nondegeneracy on \(\mathcal W\) proves

\[
\boxed{\pi\bigl((gu)_m(gv)\bigr)=\pi(u_mv)
\quad\text{for every actual mode }m.}
\tag{11}
\]

This is a two-input vacuum-channel identity. It does not assert that \(g\) is a VOA automorphism or preserves a general product with output in \(\mathcal R\).

Taking the product spans in (1) and (5) yields

\[
\boxed{
\pi U'=\pi U,\qquad
A'\cap\mathcal W=A\cap\mathcal W.
}
\tag{12}
\]

For the second identity, use
\((\pi U)^\#=U^\#\cap\mathcal W\).
In addition, (7) immediately gives

\[
\boxed{
\pi L'=\pi L,\qquad
L'\cap\mathcal W=L\cap\mathcal W.
}
\tag{13}
\]

Thus this class of midpoint changes fixes both the full projected product lattice and the actual field order on the pure vacuum Virasoro summand. It also fixes the midpoint's own projection defect.

The larger projected correction carrier from the previous note is

\[
P_\pi(L)=\pi\bigl(A(L)+L\cap\nu^{-1}U(L)\bigr).
\tag{14}
\]

Equations (12)–(13) do not assert that (14) is fixed. They do not identify \(\pi A'\), \(U'\cap\mathcal W\), or the projection of the intersection defining \(C'\). Nonvacuum product components can change those objects. The invariance result specifically rules out repairing the problem by claiming that reciprocal scaling has reduced the vacuum return lattice \(\pi U\).

## Exact midpoint projection defect

For any selfdual midpoint \(L\), without assuming (3)–(4), put

\[
L_{\mathcal W}=L\cap\mathcal W,\qquad
L_{\mathcal R}=L\cap\mathcal R.
\tag{15}
\]

The finite lattice projection-duality identity gives

\[
\boxed{
\pi L=L_{\mathcal W}^\#,\qquad
(1-\pi)L=L_{\mathcal R}^\#.
}
\tag{16}
\]

For completeness, \(L_{\mathcal W}\subseteq L\) is saturated in each grade. An integral functional on it extends to an integral functional on \(L\), and selfduality represents that extension by a vector of \(L\). Its projection represents the original functional. This proves the first equality; the other is identical.

It follows that the two projection defects and the integral splitting defect are canonically identified:

\[
\boxed{
L/(L_{\mathcal W}\oplus L_{\mathcal R})
\cong L_{\mathcal W}^\#/L_{\mathcal W}
\cong L_{\mathcal R}^\#/L_{\mathcal R}.
}
\tag{17}
\]

The isomorphism between the last two discriminant modules reverses their linking forms. If \(l=x+y\) and \(l'=x'+y'\) lie in \(L\), their integral pairing gives

\[
B(x,x')+B(y,y')=0\pmod S.
\tag{18}
\]

The image of \(L\) in the direct sum of these two discriminant modules is precisely the graph of this anti-isometry.

In particular,

\[
\boxed{
\pi L\subseteq L
\iff L=L_{\mathcal W}\oplus L_{\mathcal R}
\iff L_{\mathcal W}=L_{\mathcal W}^\#.
}
\tag{19}
\]

This is a selfduality condition on the vacuum-summand lattice, not merely a choice of orthogonal basis over \(F\). By (13), a change satisfying (3) cannot change any of the equivalent conditions in (19).

## A fixed seed and the split-midpoint condition

Suppose a fixed actual coordinate vertex order \(M\) must remain inside the new midpoint. Any split selfdual midpoint containing it necessarily satisfies

\[
\boxed{B(\pi M,\pi M)\subseteq S.}
\tag{20}
\]

Indeed, \(\pi M\subseteq L_{\mathcal W}\), and that lattice must be selfdual and integral. Since \(B(M,M)\subseteq S\), condition (20) is equivalent to integrality of the complementary projected pairing. Integrality of the original unprojected pairing allows cancellation between the two channels and does not imply (20).

There is a concrete sufficient construction when the missing hypotheses are supplied. Put

\[
M_{\mathrm{sp}}=\pi M\oplus(1-\pi)M.
\tag{21}
\]

Assume (20) and assume that \(M_{\mathrm{sp}}\) is preserved by all actual \(M\)-modes. It is already stable under every supplied coordinate distribution because \(\pi\) commutes with those distributions. Its dual is also an \(M\)-module by the actual adjoint formula.

Apply the canonical midpoint interpolation to the pair
\(M_{\mathrm{sp}}\subseteq M_{\mathrm{sp}}^\#\)
after one uniform quadratic ramified extension. The resulting lattice is selfdual, coordinate stable, an actual \(M\)-module, and contains \(M\). Both \(\pi\) and \(1-\pi\) preserve the lattice pair, so functoriality of interpolation makes the new midpoint split. This is a valid sufficient construction of an allowed \(L\), with the same grade-wise finiteness and actual product bound as in the original midpoint theorem.

The added \(M\)-module condition is essential to this construction: merely choosing independent selfdual lattices in the two characteristic-zero summands does not bound all actual two-input products in a fixed output grade. Without that condition or another product bound, a coordinate-stable direct sum need not be an allowed midpoint for the canonical finite product lattice.

At a fixed DVR without further ramification, the lattice condition can also be stated in discriminant language. For an integral lattice \(N\), its selfdual overorders correspond exactly to submodules \(H\subseteq N^\#/N\) satisfying \(H=H^\perp\). Stability under each supplied operator is equivalent to stability of \(H\) under its induced map. For (21), a split choice requires self-annihilating submodules in the two separate discriminant forms, together with compatibility with the actual \(M\)-mode maps between them. The quadratic interpolation supplies these lattices under the preceding module hypothesis; no automatic compatibility is inferred from a graded orthogonal decomposition alone.

## The complementary return survives a split

Even if a split midpoint has been obtained, its product lattice need not split into an independent vacuum order and a harmless complement. Write

\[
L=L_{\mathcal W}\oplus L_{\mathcal R}.
\]

The mixed terms have zero vacuum Virasoro projection, by skew symmetry and invariance of \(\mathcal R\) under every field of \(\mathcal W\). Thus define the two actual return modules

\[
\begin{aligned}
Q_{\mathcal W}
&=\operatorname{span}_S Y(L_{\mathcal W})L_{\mathcal W},\\
Q_{\mathcal R}
&=\operatorname{span}_S
\{\pi(u_mv):u,v\in L_{\mathcal R},\ m\in\mathbb Z\}.
\end{aligned}
\tag{22}
\]

The exact formula is

\[
\boxed{
\pi U=Q_{\mathcal W}+Q_{\mathcal R},\qquad
A(L)\cap\mathcal W
=Q_{\mathcal W}^\#\cap Q_{\mathcal R}^\#.
}
\tag{23}
\]

The second dual is taken in \(\mathcal W\), whether or not \(Q_{\mathcal R}\) has full rank there; it may impose further conditions on the vacuum-summand field order. Selfduality of \(L_{\mathcal R}\) does not make its return module zero or integral in a prescribed coordinate Virasoro order.

There is a simple exact scalar channel. For primary vectors \(u,v\) of the same positive integer weight \(h\), the invariant-form convention gives

\[
\boxed{
\pi(u_{2h-3}v)
=(-1)^h\frac{h\,B(u,v)}{\kappa}\,\omega,
\qquad \kappa=B(\omega,\omega)=12n.
}
\tag{24}
\]

Indeed, \((u_{2h-3})^\dagger=(-1)^hu_1\) and skew symmetry gives \(u_1\omega=hu\). Pairing the output with \(\omega\) proves (24). The output has weight two, whose vacuum Virasoro component is the line \(F\omega\). Under the standing conformal-line hypothesis it is the entire weight-two output.

The valuation of its coefficient is
\[
v_t(h)+v_t(B(u,v))-v_t(\kappa).
\tag{25}
\]
It is unchanged when \(u\) and \(v\) are rescaled reciprocally. More generally, (11) fixes the whole complementary return lattice under an allowed Virasoro-intertwining isometry, including every descendant channel, not only (24).

Uniformly shrinking the whole complement is not a selfdual change:

\[
(L_{\mathcal W}\oplus t^bL_{\mathcal R})^\#
=L_{\mathcal W}\oplus t^{-b}L_{\mathcal R}.
\tag{26}
\]

It is selfdual only for \(b=0\). On an isotropic pair of primary multiplicity spaces, the permitted isometric rescaling instead has factors \(t^b,t^{-b}\); it commutes with all Virasoro descendants. Whenever it obeys the uniform bound (4), it is an actual allowed midpoint change, and (11) shows that its paired vacuum contractions are exactly unchanged. No attenuation of those products follows from shrinking one of the two legs.

## Consequence for the projected stress carrier

Let \(\Gamma\subseteq A(L)\cap\mathcal W\) be the coordinate Virasoro order controlled by an auxiliary trace construction. The proposed strong inclusion

\[
P_\pi(L)\subseteq\Gamma
\tag{27}
\]

would force
\[
A(L)\cap\mathcal W=\pi A(L)=\Gamma,
\qquad
\pi\bigl(L\cap\nu^{-1}U(L)\bigr)\subseteq\Gamma.
\tag{28}
\]

Thus even the pure vacuum order is a necessary preliminary constraint. Equations (12) and (23) explain why it cannot be freely chosen by reciprocal scaling: it is the annihilator of actual vacuum-return products, and those returns are fixed under (3).

A genuinely different midpoint may still alter the projected carrier (14), and corrections in nonvacuum Virasoro summands remain available. The present result neither proves nor assumes that all allowable midpoint changes arise from (3). What is established is the exact scope of a natural admissible rescaling mechanism, the lattice condition for a split midpoint, and the actual product feedback that survives such a split. The full projected-glue cancellation and the six-input stress criterion remain open.
