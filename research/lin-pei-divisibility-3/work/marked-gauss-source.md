# The actual determinant insertion in a marked Gauss sum

Research date: 2026-10-28. This note identifies the character inserted in the marked discriminant Gauss sum with a determinant of actual critical zero modes. It proves compatibility with a common refinement of conformal integral seeds and distinguishes the resulting characteristic shift from the ordinary modular anomaly. It supplies no vanishing theorem. The new deductions are author derivations awaiting independent review.

The [global quadratic branch](global-quadratic-reciprocity.md) develops the arithmetic transfer and the unmarked anomaly comparison further. The source below is the arithmetic representative of the original character, rather than an asserted arithmetic descent of the original complex isomorphism class.

## Source and ordinary finite quadratic module

Adopt the global source in the [discriminant quadratic construction](discriminant-quadratic.md). Thus \(K\) is a number field, \(\mathcal O=\mathcal O_K\), \(V_K\) is the eligible arithmetic representative, \(M\subset(V_K)_2\) is the even grade-two part of a conformal integral seed, and \(P=(V_K)_n\). The normalized invariant form is \(B\), and the complete critical trace gives

\[
\tau=\frac D{12}\omega\in M^\#,
\qquad
B(\tau,x)=\operatorname{Tr}_{P}o(x),
\qquad
B(\omega,\omega)=12n,
\qquad D=\dim_K P.
\tag{1}
\]

The \(\mathcal O\)-valued discriminant is \(A=M^\#/M\), with its actual mark \(t=[\tau]\). To apply the ordinary finite Gauss-sum theorem faithfully, one should not simply take the field trace of its quadratic value: that multiplies the selected rational value by \([K:\mathbb Q]\), and may erase its two- or three-primary part. Moreover, the field trace of the linking form on \(A\) need not be nonsingular at a ramified prime.

Write \(\mathfrak d^{-1}\) for the codifferent. Choose

\[
\alpha\in\mathfrak d^{-1},\qquad
\operatorname{Tr}_{K/\mathbb Q}\alpha=1.
\tag{2}
\]

Such an \(\alpha\) exists: \(1\in\mathcal O\) is primitive in its underlying free abelian group, so an integral linear functional \(\ell:\mathcal O\to\mathbb Z\) with \(\ell(1)=1\) exists; trace duality represents \(\ell\) by an element of the codifferent. In particular, \(\alpha\ne0\).

Let \(L\) be the underlying \(\mathbb Z\)-lattice of \(M\), and put

\[
f_\alpha(x,y)=\operatorname{Tr}_{K/\mathbb Q}(\alpha B(x,y)),
\qquad
G_\alpha=L^\vee/L,
\qquad
Q_\alpha(\bar x)=\frac12 f_\alpha(x,x)\pmod{\mathbb Z}.
\tag{3}
\]

This is an even nondegenerate integral lattice. Its full trace dual is

\[
L^\vee=\alpha^{-1}\mathfrak d^{-1}M^\#,
\qquad M^\#\subseteq L^\vee.
\tag{4}
\]

Indeed, integrality and evenness follow from \(\alpha\in\mathfrak d^{-1}\), and nondegeneracy follows from the nondegeneracy of both \(B\) and the field-trace pairing. To verify (4), impose trace integrality after multiplying an element of \(M\) by every element of \(\mathcal O\). Thus \(A\) injects into \(G_\alpha\) as an abelian group, and its mark has the same exact additive order. Writing \(t_\alpha=\tau+L\), the rational selected value is retained without a degree factor:

\[
Q_\alpha(t_\alpha)=\frac{nD^2}{24}\pmod{\mathbb Z}.
\tag{5}
\]

The ordinary finite quadratic module in (3), rather than the possibly degenerate restriction to \(A\), is used in every Gauss sum below. The construction and formulas use no positivity or unitarity assumption. For the standard finite quadratic-module convention and its discriminant realization, see [Strömberg, arXiv:1108.0202v1, §1.2](https://arxiv.org/pdf/1108.0202v1).

## The insertion is an actual critical determinant

For \(x\in L^\vee\subset(V_K)_2\), define the endomorphism

\[
Z_x=o(\alpha x)\big|_{\operatorname{Res}_{K/\mathbb Q}P}.
\tag{6}
\]

Here restriction of scalars concerns only the finite-dimensional critical vector space; it does not assert that restriction of scalars is a holomorphic CFT-type VOA. Complexify this rational vector space solely to take its matrix exponential and determinant. Define

\[
\chi_\tau(\bar x)
=\det_{\mathbb C}\exp(2\pi i Z_x).
\tag{7}
\]

The standard finite-dimensional identity \(\det(\exp Z)=\exp(\operatorname{Tr}Z)\), together with the actual complete trace in (1), gives

\[
\begin{aligned}
\chi_\tau(\bar x)
&=\exp\!\left(2\pi i\operatorname{Tr}_{K/\mathbb Q}
  (\alpha\operatorname{Tr}_{P}o(x))\right)\\
&=\exp\!\left(2\pi i f_\alpha(\tau,x)\right)
=e\bigl(b_\alpha(t_\alpha,\bar x)\bigr),
\end{aligned}
\tag{8}
\]

where \(e(r)=\exp(2\pi i r)\). Because \(f_\alpha(\tau,L)\subseteq\mathbb Z\), this is well-defined on \(G_\alpha\). It is an additive character even though the individual zero-mode operators in (6) need not commute.

Thus the shifted quadratic function

\[
Q_{\alpha,\tau}(x)=Q_\alpha(x)+b_\alpha(t_\alpha,x)
\tag{9}
\]

has a concrete source interpretation: its exponential is the ordinary lattice quadratic phase multiplied by the determinant of the actual critical zero-mode exponential. This is the full trace state, including the original coevaluation and descendant corrections that produced (1).

For a nondegenerate finite quadratic function \(Q\) on a group \(G\), write

\[
\gamma(Q)=|G|^{-1/2}\sum_{x\in G}e(Q(x)).
\tag{10}
\]

Completing the square gives

\[
\boxed{
\frac{\gamma(Q_{\alpha,\tau})}{\gamma(Q_\alpha)}
=e\!\left(-\frac{nD^2}{24}\right).
}
\tag{11}
\]

Indeed, \(Q(x)+b(t,x)=Q(x+t)-Q(t)\). Translation permutes the summation set, and the nondegenerate Gauss sum has absolute value one. This is precisely the shift formula [Deloup–Massuyeau, arXiv:math/0301040v3, equation (4.1)](https://arxiv.org/pdf/math/0301040v3).

To retain the required weighting, take the orthogonal sum of \(n\) copies of (3), with diagonal mark \(\delta=(t_\alpha,\ldots,t_\alpha)\). The inserted determinant is then the determinant of the block diagonal operator \(\bigoplus_{j=1}^{n}Z_{x_j}\), and

\[
\boxed{
\frac{\gamma(Q_\alpha^{\oplus n}+b_\alpha^{\oplus n}(\delta,-))}
{\gamma(Q_\alpha^{\oplus n})}
=e\!\left(-\frac{n^2D^2}{24}\right).
}
\tag{12}
\]

This uses \(Q_\alpha^{\oplus n}(\delta)=nQ_\alpha(t_\alpha)\), not \(Q_\alpha(nt_\alpha)=n^2Q_\alpha(t_\alpha)\).

The source identification in (8) is stronger than assigning an arbitrary mark to an unrelated finite quadratic module. Equation (12) alone remains an exact expression for the obstruction, rather than a cancellation theorem.

## Characteristic shift and the dyadic secondary phase

The vector \(w=-2\tau\in L^\vee\) defines an even integral covector

\[
c_w(m)=f_\alpha(w,m)
=-2\operatorname{Tr}_{K/\mathbb Q}
  (\alpha\operatorname{Tr}_{P}o(m)),\qquad m\in L.
\tag{13}
\]

Because \(L\) is even, \(c_w(m)\equiv f_\alpha(m,m)\pmod2\). Thus it is a characteristic covector, and

\[
Q_{\alpha,\tau}(\bar x)
=\frac{f_\alpha(x,x)-c_w(x)}2\pmod{\mathbb Z}.
\tag{14}
\]

This is the characteristic discriminant construction of [Deloup–Massuyeau, §2.2](https://arxiv.org/pdf/math/0301040v3). It shows that the determinant insertion changes the characteristic refinement; the ordinary unmarked quadratic module has not thereby acquired a second vacuum label.

In general (9) is inhomogeneous. It is homogeneous exactly when \(2t_\alpha=0\), since its homogeneity defect is the character \(x\mapsto2b_\alpha(t_\alpha,x)\). Consequently the standard homogeneous Weil-representation formula cannot be applied to the shifted function without checking this point.

Under the weaker premise \(\mathcal T_2=nD^2/12\in\mathbb Z\), the unresolved case is \(n\) odd and \(v_2(D)=1\), as established in the [quadratic source note](discriminant-quadratic.md#the-quadratic-value-has-the-exact-target-strength). The two-primary component of \(t_\alpha\) then has exact order two and quadratic value \(1/2\). On that component the shifted quadratic function is homogeneous, has the same polar pairing, and its Gauss phase differs by \(-1\). Equivalently, its Brown invariant changes by four modulo eight. This is the precise secondary phase a proposed dyadic anomaly comparison would have to identify.

## Common seed refinement preserves both Gauss sums

Fix \(K\) and \(\alpha\). Let \(M_0\subseteq M_1\) be even grade-two lattices from conformal integral seeds, using the same rational VOA and the same actual critical trace state \(\tau\). Let \(L_i\) be their underlying trace lattices, \(G_i=L_i^\vee/L_i\), and

\[
H=L_1/L_0\subseteq G_0.
\tag{15}
\]

Then \(H\) is isotropic for \(Q_0\), and the actual trace integrality on \(M_1\) gives

\[
t_0\in H^\perp,
\qquad
(H^\perp/H,Q_0)\simeq(G_1,Q_1),
\qquad t_0\longmapsto t_1.
\tag{16}
\]

In particular, \(H\) is also isotropic for \(Q_0+b_0(t_0,-)\). Both the unshifted and the shifted quadratic functions descend, and

\[
\boxed{
\gamma(Q_0)=\gamma(Q_1),\qquad
\gamma(Q_0+b_0(t_0,-))
=\gamma(Q_1+b_1(t_1,-)).
}
\tag{17}
\]

Here is the direct argument, which also retains the insertion. Sum over \(H\)-orbits. For a representative \(x\), the sum of \(e(Q_0(x+h))\) over \(h\in H\) vanishes unless \(x\in H^\perp\), in which case it equals \(|H|e(Q_0(x))\). For the shifted function the same assertion holds because \(b_0(t_0,H)=0\). Finally \(|G_0|=|H|^2|G_1|\), so the normalization in (10) removes the factor \(|H|\).

Two conformal integral seeds have a common intersection seed: mode closure, the conformal vector, divided Möbius stability and form integrality all survive intersection, and every grade remains a full lattice. If both grade-two lattices are even, their intersection is even. Applying (17) twice proves independence of the inserted Gauss sum from the choice of source seed, for fixed \(K\) and \(\alpha\). The phase ratio (11) is additionally independent of \(\alpha\), because (5) fixes it.

This also explains exactly why an unmarked condensation cannot silently remove the insertion. To descend the determinant character one needs \(t_0\in H^\perp\), the trace-integrality condition retained in (16). If \(H\) is Lagrangian and that condition holds, then \(t_0\in H\), forcing \(Q_0(t_0)=0\) already. An arbitrary Lagrangian without this compatibility does not identify the marked phase with one.

For the homogeneous Weil representation, the same compatibility is visible on state spaces. The standard normalized lift is

\[
\iota_H(e_{\bar x})=|H|^{-1/2}\sum_{h\in H}e_{x+h},
\qquad x\in H^\perp.
\tag{18}
\]

It intertwines the \(S\)- and \(T\)-operators by the same orbit calculation. The adjoint projection carries \(e_{t_0}\) to \(|H|^{-1/2}e_{t_1}\); the mark is transported with a specified normalization, not discarded. The \(S,T\) conventions used here are those of [Strömberg, Definition 5.1](https://arxiv.org/pdf/1108.0202v1).

## Boundary of the holomorphic anomaly comparison

The ordinary Gauss anomaly can be made trivial without using the desired divisibility. After extending the arithmetic representative to a field containing \(i\), make a new choice (2) and use the full maximal-order source lattice. Multiplication by \(i\) is a rational linear anti-isometry:

\[
f_\alpha(ix,iy)=-f_\alpha(x,y).
\tag{19}
\]

The real signature is therefore zero. Milgram's formula gives \(\gamma(Q_\alpha)=1\); see [Strömberg, equation (2.4)](https://arxiv.org/pdf/1108.0202v1). Equation (12) is then the inserted Gauss sum itself. This explains how an unmarked comparison with the trivial holomorphic anomaly can hold while leaving the desired marked assertion untouched. The [global branch](global-quadratic-reciprocity.md) states this construction as a separate theorem.

The actual source (7) does not by itself construct a VOA automorphism, a module label or a topological defect. A weight-two zero mode generally satisfies

\[
[a_1,Y(v,z)]=Y(a_1v,z)+zY(a_0v,z),
\tag{20}
\]

so it is not generally a derivation of the vertex operation at fixed coordinate. The determinant in (7) is a well-defined scalar character because traces are additive. This does not make the exponential operators a representation of the additive finite discriminant group, nor identify their determinant insertion with vacuum sewing.

The concrete remaining comparison is consequently narrower than an equality of unmarked anomalies: transport the actual determinant insertion (7), including its characteristic refinement (14), into the holomorphic modular functor and show that its weighted insertion is trivial. Existing finite quadratic reciprocity proves the transformation formula and refinement compatibility, but it supplies no such transport. No identification of \(G_\alpha\) or \(A\) with \(\operatorname{Rep}(V)\) has been made.
