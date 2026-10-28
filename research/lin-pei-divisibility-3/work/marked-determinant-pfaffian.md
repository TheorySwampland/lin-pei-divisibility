# Physical adjointness and the marked Pfaffian obstruction

Research date: 2026-10-28. The actual determinant insertion has a normalized finite Pfaffian presentation, but the VOA pairing does not make its trace-bearing zero modes infinitesimal isometries. The obstruction is an explicit failure to commute with the original Gram differential. Moreover, a descended square root of the determinant character can already be arranged by a conformal integral refinement whenever \(nD\) is even, including the entire unresolved genus-two parity branch. Thus ordinary Pfaffian existence does not supply the missing quadratic sewing relation. No vanishing theorem or counterexample to Lin–Pei is obtained. The deductions below are author derivations awaiting independent review.

The unit [ENTRY.md](../ENTRY.md) was reread in full. The [global reciprocity note](global-quadratic-reciprocity.md) and [marked determinant source](marked-gauss-source.md) supply the arithmetic representative and its actual zero-mode determinant. The [vacuum homotopy note](holomorphic-vacuum-nullhomotopy.md) supplies the integral sphere primitive and the secondary relation that a global construction must respect.

## Source

Let \(S\subset V_K\) be the even conformal integral seed over \(\mathcal O_K\), let \(M=S_2\), and write

\[
P=(V_K)_n,\qquad D=\dim_K P,\qquad
\tau=\frac D{12}\omega,\qquad
B(\tau,x)=\operatorname{Tr}_{P}o(x).
\tag{1}
\]

The invariant form on \(P\) is symmetric and nondegenerate. Its restriction to \(S_n\) need not be perfect. Choose a trace-one codifferent coefficient \(\alpha\), and use the ordinary trace lattice

\[
L=M\text{ as a }\mathbb Z\text{-lattice},\qquad
f_\alpha(x,y)=\operatorname{Tr}_{K/\mathbb Q}(\alpha B(x,y)),
\qquad F=L^\vee/L.
\tag{2}
\]

The quadratic form and mark are

\[
Q([x])=\frac12f_\alpha(x,x)\pmod{\mathbb Z},\qquad
t=\tau+L,\qquad Q(t)=\frac{nD^2}{24}\pmod{\mathbb Z}.
\tag{3}
\]

On \(P_{\mathbb Q}=\operatorname{Res}_{K/\mathbb Q}P\), put \(A_x=o(\alpha x)\). The actual insertion is

\[
\chi_t([x])=\det\exp(2\pi i A_x)
=e\bigl(f_\alpha(\tau,x)\bigr),\qquad x\in L^\vee.
\tag{4}
\]

All exponentials below concern finite-dimensional complexifications. Multiplication by \(\alpha\) need not preserve the critical integral lattice; no integral-matrix theorem is applied to \(A_x\) on that basis alone. The character (4) descends because its trace is integral on \(L\).

## The physical adjoint fixes the trace-bearing state

The contragredient coordinate-inversion identity is

\[
B(Y(a,z)u,v)
=B\bigl(u,Y(e^{zL_1}(-z^{-2})^{L_0}a,z^{-1})v\bigr).
\tag{5}
\]

Its integral source is retained by divided Möbius stability; see [McRae, arXiv:1401.2505v2, equation (6.2) and Proposition 6.1](https://arxiv.org/html/1401.2505v2#S6).

For \(v\in V_1\), invariance gives \(B(L_1v,\mathbf1)=B(v,L_{-1}\mathbf1)=0\), so \(L_1V_1=0\). Therefore \(L_1^2V_2=0\), and the weight-two zero-mode case of (5) is

\[
o(a)^\dagger=a_1+(L_1a)_0
=o\bigl(a-L_{-1}L_1a\bigr).
\tag{6}
\]

Define the integral operator

\[
\mathfrak r=1-L_{-1}L_1\quad\text{on }V_2.
\tag{7}
\]

It preserves the source lattice. The relation \(L_1L_{-1}v=2v\) for \(v\in V_1\) shows that \(\mathfrak r^2=1\). Since \(L_{-1}\) and \(L_1\) are adjoint, \(\mathfrak r\) is also self-adjoint and consequently a \(B\)-isometry. It induces an isometry on the discriminant, and

\[
\mathfrak r\omega=\omega,\qquad
\mathfrak r\tau=\tau,\qquad
\chi_t(\mathfrak r x)=\chi_t(x).
\tag{8}
\]

The involution requires no division by two, even over a dyadic seed. Over the generic field, it separates a weight-two state into a quasiprimary part and a translation of a weight-one state. The quasiprimary zero mode is self-adjoint; the translated-current zero mode is skew-adjoint and has trace zero. Thus all of (4) lies in the self-adjoint part of the physical adjoint decomposition.

This sign has a direct consequence. If a one-parameter action \(g(s)=\exp(sA)\) preserves any fixed nondegenerate bilinear form \(b\), then

\[
A^{\mathsf T}b+bA=0.
\tag{9}
\]

For a quasiprimary weight-two operator, the actual form instead satisfies \(A^{\mathsf T}b=bA\). Their simultaneous validity would give \(2bA=0\), hence \(A=0\) in characteristic zero. In the conformal direction \(A=o(\omega)|_P=nI\), the defect is \(2nb\ne0\) whenever \(P\ne0\). This obstruction holds before any integral or discriminant issue. The invariant VOA pairing does not supply a family of orthogonal or symplectic symmetries for the determinant-bearing zero modes.

## A genuine finite Pfaffian realizes the determinant

There is nevertheless a completely explicit finite Pfaffian presentation of (4). Work over the generic field and then complexify. Let \(b:P_{\mathbb Q}\to P_{\mathbb Q}^*\) be any nondegenerate trace transfer of the critical invariant form, and let \(g=\exp(2\pi i A_x)\). On \(E=P_{\mathbb Q}\oplus P_{\mathbb Q}\), define the skew form

\[
\kappa_g=
\begin{pmatrix}
0&bg\\
-g^{\mathsf T}b&0
\end{pmatrix}.
\tag{10}
\]

It is the congruence transform of \(\kappa_I\) by \(\operatorname{diag}(I,g)\). The Pfaffian transformation rule therefore gives the normalized scalar

\[
\boxed{\frac{\operatorname{pf}(\kappa_g)}{\operatorname{pf}(\kappa_I)}
=\det(g)=\chi_t([x]).}
\tag{11}
\]

The ratio is independent of a basis and of the sign convention for the two Pfaffians. Formula (11) retains the original critical form and the actual operator; its denominator is nonzero over the generic field. It is not asserted to be a unit on an integral model.

This construction is a Pfaffian of a doubled system. Its square is the determinant of the doubled skew form, so it supplies \(\chi_t\), not a further square root of \(\chi_t\). The form itself varies with \(g\). A trivialization of this family as a family of vector spaces does not make its normalized Pfaffian constant. The standard transformation rule and square identity are [Laszlo–Sorger, *The line bundles on the moduli of parabolic G-bundles over curves and their sections*, equations (7.2.1)–(7.2.2)](https://www.math.sciences.univ-nantes.fr/~sorger/assets/pdf/g-bundles_published.pdf).

## The exact obstruction at the Gram differential

The same distinction appears at the complex level. Locally over the arithmetic base, let \(P_R=S_n\), let \(b:P_R\to P_R^*\) be the actual Gram map, and consider

\[
C_b=[P_R\xrightarrow{\ b\ }P_R^*]
\tag{12}
\]

in degrees zero and one. The following identities can be read over the generic field for the weighted operators (4), or over \(R\) when the actual operator is integral. For a self-adjoint critical zero mode \(A\), define

\[
F_+=(A,A^{\mathsf T}),\qquad
F_-=(A,-A^{\mathsf T}).
\tag{13}
\]

Then

\[
\boxed{
[d,F_+]=0,\qquad \operatorname{str}(F_+)=0,
\qquad [d,F_-]=2bA.
}
\tag{14}
\]

Here \([d,F]=dF-Fd\), so its only component is \(bF^0-F^1b\). The first map uses the physical transpose required by the Gram relation. The second uses the negative transpose required for an infinitesimal action preserving the evaluation duality. On the zero-differential complex \([P\to0\to P^*]\), it is a valid infinitesimal self-dual action and has supertrace \(2\operatorname{Tr}A\); the Pfaffian line, with convention \(\operatorname{Pf}=\det P\), carries \(\operatorname{Tr}A\). Installing the original Gram differential gives precisely the nonzero defect in (14).

For \(A=nI\), that defect is \(2nb\). Refining the source lattice cannot remove a nonzero generic map. Nor can adding an ordinary chain-homotopy term fix it: for every degree-minus-one map \(H\),

\[
[d,F_-+[d,H]]=[d,F_-]
\tag{15}
\]

because \(d^2=0\). An actual correction must change the specified action, the complex, or its duality, rather than simply announce that this map is compatible up to chain homotopy.

The symmetric differential \(b\) in (12) is not itself the skew differential required by the standard Pfaffian functor. Skew doubling by \(\left(\begin{smallmatrix}0&b\\-b&0\end{smallmatrix}\right)\) is available, as in (10), but its Pfaffian is the original determinant. It does not divide the original determinant again. These are separate facts: the physical chain action is trace-cancelling, and the action that would retain its half-supertrace fails at the actual Gram differential.

## A descended half-determinant already exists on the unresolved branch

There is also a positive source construction, independent of a geometric Pfaffian functor.

**Half-determinant refinement theorem.** There is a conformal seed refinement retaining the original \(\omega\) and satisfying \(\tau/2\in M'^\#\) if and only if \(nD\) is even.

Necessity follows from

\[
B(\tau/2,\omega)=\frac{nD}{2}.
\tag{16}
\]

For sufficiency, let \(U=S\cap\operatorname{Vir}(\omega)\) and take

\[
S'=U+2S,\qquad M'=S'_2=\mathcal O\omega+2M.
\tag{17}
\]

This is a full mode-closed conformal seed with the same divided Möbius stability. If \(nD\) is even, then

\[
B(\tau,M')\subseteq2\mathcal O,
\tag{18}
\]

using \(B(\tau,\omega)=nD\) and actual trace integrality on \(M\). Hence \(\tau/2\in M'^\#\), proving the theorem. Since \(nD/2\) is rational, its membership in \(\mathcal O\) is equivalent to ordinary integer evenness.

Transfer this refined source by the same trace-one \(\alpha\). On \(F'=L'^\vee/L'\) the formula

\[
\boxed{
\eta([x])
=\exp\!\left(\pi i\operatorname{Tr}_{K/\mathbb Q}
  (\alpha\operatorname{Tr}_{P}o(x))\right)
=e\bigl(f_\alpha(\tau/2,x)\bigr)
}
\tag{19}
\]

is a well-defined character and \(\eta^2=\chi_t\). Its definition uses the actual trace, with no logarithm choice. The character is also invariant under the physical adjoint involution \(\mathfrak r\). On \(n\) orthogonal copies, the product of these characters gives the corresponding square root of the diagonal determinant insertion.

The selected quadratic norm is unchanged by refinement:

\[
Q'(t)=\frac{nD^2}{24}\pmod{\mathbb Z}.
\tag{20}
\]

Thus the entire residual branch \(\mathcal T_2\in\mathbb Z\), \(n\) odd and \(v_2(D)=1\), already has the descended square root (19), although its marked Gauss phase is the unresolved sign. This is a source-preserving construction, not an abstract finite-quadratic countermodel. It proves that square-root existence alone is insufficient; a geometric Pfaffian would need an additional compatibility with the quadratic sewing evaluation.

## What a derived chiral Pfaffian would require

The geometric Pfaffian theorem has more input than a symmetric invariant form on one grade. Laszlo–Sorger's Proposition 7.9 starts with a family of vector bundles on a smooth curve carrying a nondegenerate quadratic pairing valued in its canonical bundle. Derived duality produces a skew two-term presentation of its cohomology. Proposition 7.4 then gives a Pfaffian functor on duality-preserving quasi-isomorphisms, and a morphism homotopic to the identity acts trivially. Their §7 works over an algebraically closed field of characteristic different from two. See [Laszlo–Sorger, §7](https://www.math.sciences.univ-nantes.fr/~sorger/assets/pdf/g-bundles_published.pdf). These hypotheses do not furnish an integral dyadic theorem for the present chiral source.

In particular, a putative chiral construction must first supply a finite perfect replacement, a shifted duality of the required sign, and an action extending the actual insertion through the differential. Equations (6) and (14) show why these requirements are not automatic from VOA self-contragredience. The finite grade \(P\) is not itself a module under all vertex operations, and the zero-mode exponentials in (4) do not form an additive discriminant-group action on \(P\).

The natural elliptic stabilization also has a precise boundary. If an endomorphism acts on a perfect complex \(C\) and acts identically on the two cohomological copies of that complex in

\[
C\otimes R\Gamma(E,\mathcal O_E),
\tag{21}
\]

then its determinant character is one, since \(\chi(E,\mathcal O_E)=0\). Over a field the two factors are \(H^0(E,\mathcal O_E)\) and \(H^1(E,\mathcal O_E)\), both one-dimensional and in opposite parity, so the cancellation is literal. Any functorial Pfaffian action on a connected exponential family, normalized to the identity at parameter zero, also equals one: its square is one and it cannot change continuously between the two signs.

This statement does not rule out an arithmetic sign in a later descent cocycle. It shows that such a sign is additional data, absent from the diagonal connected action. Selecting one elliptic cohomology summand to retain (4) changes the equivariant duality and requires its own sewing comparison.

The original sphere source makes the needed compatibility explicit. Its finite primitive \(h_n\) satisfies \(dh_n=c_n-Dc_0\), and its integral symmetry correction is \(J=h_n\otimes h_n\). The [vacuum homotopy calculation](holomorphic-vacuum-nullhomotopy.md#primary-and-secondary-obstruction) proves that extending the selected quadratic evaluator through the second symmetry relation at \(J\) forces \(nq(t)=0\). Neither the finite Pfaffian presentation (11) nor the already available square root (19) constructs that extension. A successful Pfaffian route must transport the actual determinant and its quadratic normalization through this duality-compatible sewing relation; ordinary self-duality and hyperbolic doubling cancel or reproduce the determinant without doing so.
