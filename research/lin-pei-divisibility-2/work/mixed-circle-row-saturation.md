# Mixed circle row saturation

Author derivation, 2026-10-25, continuing from clean `2e9d65c`. The [entry](../ENTRY.md), the status next step, and the [vacuum compression formula](vacuum-verma-compression.md) were read in full. The first stress-generator image has source cancellation after arbitrary rational saturation in the actual projected lattice, including inputs with mixed conformal weights. The same actual row functional treats every integral pencil \(\mathsf A+\lambda\mathsf B\) on a common mixed rational input, and detects the entire first-generator source inside an actual sum whose separate summands need not be actual. Exact finite identities prove these statements without choosing a compensator or assuming that the rational input is actual.

The inputs are the [actual vacuum row](nodal-bottom-trace.md), the accepted [homogeneous source formula](nodal-homogeneous-saturation.md), and the [full secondary-kernel presentation](full-nodal-character-lift.md). The second generator has a different row-moment coefficient, divisible by three; its mixed saturation is not asserted here. No family scan or independent review is used.

## The finite vacuum row

Keep the standing DVR \(S\) above three, its fraction field \(F\), \(3\nmid n\), and

\[
\kappa=12n,\qquad \nu=n/12,\qquad
\mathcal K=(\pi(A+C))_{>0}\subseteq\mathcal W_{>0}.
\tag{1}
\]

The rational vacuum Virasoro summand \(\mathcal W\) is the algebraic direct sum of its conformal grades. Every state below therefore has finite weight support. Extend the actual vacuum-return row linearly by

\[
r(a)=(-1)^b\operatorname{pr}_0L_ba
\quad(a\in\mathcal W_b, b>0),
\qquad r(\mathbf1)=0.
\tag{2}
\]

The established actual row and bottom-trace bounds are

\[
r(\mathcal K)\subseteq3S,\qquad
\mathcal E(\mathcal K)\subseteq S,
\qquad \mathcal K[2]=S\omega,
\qquad \mathcal K[3]=ST\omega.
\tag{3}
\]

Write \(a_{[j]}\) for the conformal-grade-\(j\) component of a finite state \(a\). Grading and ordinary Virasoro stability imply

\[
r(L_0a)\in3S\qquad(a\in\mathcal K).
\tag{4}
\]

For every homogeneous positive rational state \(u_b\), invariance gives the exact formula

\[
r(L_{-m}u_b)=(-1)^m(b+2m)r(u_b),
\qquad m\ge1.
\tag{5}
\]

Indeed, move \(L_m\) across the pairing with \(L_{-(b+m)}\mathbf1\); the commutator is \((b+2m)L_{-b}\mathbf1\), and the signs in (2) give (5). No lattice property of \(u_b\) is needed.

## The mixed first-generator theorem

Let

\[
\mathsf A=L_{-3}+2L_{-2}+T.
\tag{6}
\]

**Mixed saturation theorem.** For every finite rational state \(u\in\mathcal W\),

\[
\boxed{
v=\mathsf A u\in\mathcal K
\quad\Longrightarrow\quad
\mathcal E(v)\in3S.
}
\tag{7}
\]

This includes arbitrary mixed weights, rational coefficients, and division depths. The exact identity behind it is

\[
\boxed{
\mathcal E(v)
=-\frac12r(L_0v)
+\frac{\kappa}{2}
\bigl(\mathcal E(v_{[3]})-\mathcal E(v_{[2]})\bigr),
\qquad v\in\operatorname{im}_F\mathsf A.
}
\tag{8}
\]

To derive it, first take \(u=u_b\) homogeneous with \(b>2\). Formula (5) yields

\[
\begin{aligned}
r(L_0\mathsf A u_b)
&=\bigl(-(b+3)(b+6)
+2(b+2)(b+4)-(b+1)(b+2)\bigr)r(u_b)\\
&=-4r(u_b).
\end{aligned}
\tag{9}
\]

The exact source formula is \(\mathcal E(\mathsf A u_b)=2r(u_b)\). All output grades exceed three, so (8) follows.

There are only two low-weight corrections. For \(u=t\omega\), the source is zero, \(r(L_0\mathsf A u)=-4\kappa t\), and the grade-three component is \(tT\omega\), of trace \(-4t\). These cancel in (8). For \(u=t\mathbf1\), one has

\[
\mathsf A u=t(T\omega+2\omega),\qquad
r(L_0\mathsf A u)=-8\kappa t,
\]

and the grade-three and grade-two traces are respectively \(-4t\) and \(4t\), again giving (8). The weight-one space is zero. Linearity proves (8) for every finite mixed input.

If \(v\) is actual, the first term in (8) belongs to \(3S\) by (4). Its graded components are actual, so the second term also belongs to \(3S\), since \(\kappa\in3S\) and two is a unit. This proves (7).

Consequently,

\[
\boxed{
\nu\mathcal E\bigl(\mathcal K\cap
\operatorname{im}_F\mathsf A\bigr)\subseteq S.
}
\tag{10}
\]

Every actual full secondary-kernel triple whose first component belongs to this rational image has zero source, regardless of which actual compensators are used. In fact, membership in the secondary kernel is not needed for (10). Replacing \(u\) by any rationally divided finite state is already covered. Unlike the earlier homogeneous theorem, the proof never separates \(\mathsf A u\) into individual actual images of its homogeneous inputs.

## The row polynomial and the second generator

There is a finite generating identity that explains the distinction between the two generators. For a positive finite input \(u=\sum_bu_b\), set

\[
R_u(z)=\sum_b r(u_b)z^b.
\]

For a finite negative-mode operator

\[
X=\sum_{m\ge1}c_mL_{-m},\qquad
f_X(z)=\sum_{m\ge1}(-1)^mc_mz^m,
\]

formula (5) gives the exact polynomial identity

\[
\boxed{
\sum_d r((Xu)_{[d]})z^d
=f_X(z)\,zR_u'(z)+2z f_X'(z)R_u(z).
}
\tag{11}
\]

When \(Xu\in\mathcal K\), every coefficient on the left belongs to \(3S\). Coefficientwise differentiation and evaluation at an integral point preserve this bound. For \(\mathsf A\), the polynomial is

\[
f_{\mathsf A}(z)=-z(1-z)^2.
\]

Taking one derivative at \(z=1\) in (11) gives \(-4R_u(1)\). Its coefficient is a unit at three; the low-weight corrections give exactly (8).

For the second generator,

\[
\mathsf B=L_{-5}+3L_{-4}+3L_{-3}+L_{-2},
\qquad f_{\mathsf B}(z)=z^2(1-z)^3.
\tag{12}
\]

The first potentially nonzero row moment is now the second derivative divided by two. Equation (11) gives

\[
\boxed{
\sum_d\binom d2r((\mathsf B u)_{[d]})
=-6R_u(1).
}
\tag{13}
\]

The left side belongs to \(3S\) when \(\mathsf B u\) is actual. The coefficient \(-6\) only forces \(R_u(1)\in S\); it does not force \(R_u(1)\in3S\). Thus the same moment argument cannot cancel the second-generator source. For homogeneous weights greater than two, that source is exactly \(r(u_b)\), so the loss of one factor of three occurs at the required place.

This calculation is an exact obstruction to this particular row argument, not a nonzero-source actual secondary triple. The additional positive \(\mathsf P_2\)-compensator, or a different actual relation, must still control the mixed second-generator case.

## The simultaneous generator pencil

Define a rational functional on finite positive states by

\[
\mathcal J(v)=-r(L_0v)
+\kappa\bigl(\mathcal E(v_{[3]})-\mathcal E(v_{[2]})\bigr).
\tag{14}
\]

It has two complementary exact properties:

\[
\boxed{
\mathcal J(\mathcal K)\subseteq3S,\qquad
\mathcal J\mathsf A=2\mathcal E\mathsf A,
\qquad \mathcal J\mathsf B=0.
}
\tag{15}
\]

The first two are (3), (4), and (8). To verify the third, for a positive homogeneous input use the first derivative of (11) at one. Both \(f_{\mathsf B}'(1)\) and \(f_{\mathsf B}''(1)\) vanish, so \(r(L_0\mathsf B u)=0\); the output has no components in grades two or three. For a vacuum input,

\[
r(L_0\mathsf B\mathbf1)=-14\kappa,\qquad
\mathcal E((\mathsf B\mathbf1)_{[3]})=-12,
\qquad
\mathcal E((\mathsf B\mathbf1)_{[2]})=2.
\]

These values give \(\mathcal J\mathsf B\mathbf1=0\). Linearity proves (15) on every finite rational input.

The rational source identity

\[
\mathcal E\mathsf A=2\mathcal E\mathsf B
\tag{16}
\]

holds on all finite inputs: both sides are \(2r(u_b)\) in homogeneous weights greater than two and both vanish on the vacuum and on \(F\omega\).

**Pencil saturation theorem.** For every \(\lambda\in S\) and every finite rational mixed state \(u\),

\[
\boxed{
v=(\mathsf A+\lambda\mathsf B)u\in\mathcal K
\quad\Longrightarrow\quad
\mathcal E(v)
=\frac{2+\lambda}{4}\mathcal J(v)\in3S.
}
\tag{17}
\]

Indeed, (15) gives \(\mathcal J(v)=2\mathcal E(\mathsf A u)\), and (16) gives \(\mathcal E(v)=(2+\lambda)\mathcal E(\mathsf A u)/2\). All displayed denominators are units at three. Neither \(\mathsf A u\) nor \(\mathsf B u\) is assumed actual. This is simultaneous saturation of two generator outputs with a shared rational input, valid at every division depth.

There is also a useful conclusion for independent inputs. If

\[
v=\mathsf A u+\mathsf B z\in\mathcal K
\qquad(u,z\text{ arbitrary finite rational states}),
\]

then (15) gives

\[
\boxed{
\mathcal E(\mathsf A u)=\frac12\mathcal J(v)\in3S,
\qquad
\nu\mathcal E(v)=\nu\mathcal E(\mathsf B z)\pmod S.
}
\tag{18}
\]

Thus actuality of the total already cancels the first-generator source, even when the two rational summands cannot be treated separately as actual states. This does not force the residual second-generator source to vanish. In the canonical full triple, the actual positive \(\mathsf P_2\)-output must still control that residual source.

## A shared translation input

A companion row functional treats a shared-input pencil with a unit translation coefficient. Put \(H=T+L_0\) and

\[
\mathcal J_0(v)=r(v)+\frac\kappa2\mathcal E(v_{[2]}).
\tag{19}
\]

Then

\[
\boxed{
\mathcal J_0(\mathcal K)\subseteq3S,\qquad
\mathcal J_0\mathsf A=\mathcal J_0\mathsf B=0,
\qquad \mathcal J_0H=-\mathcal E\mathsf A.
}
\tag{20}
\]

For positive homogeneous inputs, evaluation of (11) at one gives \(r(\mathsf A u)=r(\mathsf B u)=0\). For a vacuum input, the two values are respectively \(-2\kappa\) and \(-\kappa\); the grade-two corrections in (19) cancel them. For \(u_b\) of weight greater than two,

\[
r(Hu_b)=-(b+2)r(u_b)+br(u_b)=-2r(u_b)
=-\mathcal E(\mathsf A u_b).
\]

For \(u=t\omega\), the raw row is \(-2\kappa t\) and the grade-two correction is \(2\kappa t\). A vacuum input gives zero on both sides. This proves every identity in (20).

Consequently, for \(a,b,h\in S\) with \(h\in S^\times\), and an arbitrary finite rational mixed input \(u\),

\[
\boxed{
v=(a\mathsf A+b\mathsf B+hH)u\in\mathcal K
\quad\Longrightarrow\quad
\mathcal E(v)
=-\frac{2a+b}{2h}\mathcal J_0(v)\in3S.
}
\tag{21}
\]

Here \(\mathcal EH=0\) and (16) identify the source, while (20) identifies the row value. This includes mixed cancellation with a translation image that is not separately actual. The common input and unit coefficient \(h\) are hypotheses; the statement is not asserted for three independent rational inputs.

## Scope of the reduction

Equation (10) treats the entire rationally saturated first-generator image in the actual lattice. It also treats finite sums of such images because \(\mathsf A\) is linear. Actual translation boundaries have identically zero source and may be added when their membership is separately established.

Equation (18) reduces the source of an actual two-generator sum without subtracting either rational summand in the lattice. An additional independent rational \(Ht\)-term is not covered by that reduction: \(\mathcal J\) need not annihilate it, although \(\mathcal EH=0\). Equation (21) treats the stated shared-input translation family. Neither result shows that every secondary-kernel class can be represented by these actual pencil images or by a sum with individually actual translation boundaries. The remaining full mixed-weight problem concerns the residual second-generator source, different rational preimages, and their simultaneous cancellations, with the actual final compensator retained.
