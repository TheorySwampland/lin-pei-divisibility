# An unavoidable integral Zhu defect

Status: new algebraic obstruction to an integral collapse of the ordinary Zhu quotient, proved below for the current-free part of the full target class. It does not prove or disprove Lin–Pei. No independent proof review was commissioned.

## Setup

Let \(R\) be a characteristic-zero discrete valuation ring, with fraction field \(F\), maximal ideal \(\mathfrak m\), and residue characteristic two. Suppose a graded vertex algebra \(M\) over \(R\) has the following properties:

* \(M_0=R\mathbf1\), \(M_1=0\), and every \(M_h\) is finite free.
* Its complex generic fiber is a VOA in the [specified class](../input/01-lin-pei-divisibility.md), of central charge \(c=24n\ne0\).
* It contains the conformal vector \(\omega\), and every mode of every state of \(M\) preserves \(M\).

No perfect invariant pairing, finite generation over \(R\), or cofinite reduction is assumed. This includes the hypotheses of the inherited [local coordinate hull](../../lin-pei-divisibility/work/genus-zero-coordinate-hull.md) when its generic fiber has \(V_1=0\).

For homogeneous \(a\in M_A\), define the usual integral circle product

\[
a\circ b
=\operatorname{Res}_z\frac{(1+z)^A}{z^2}Y(a,z)b
=\sum_{j=0}^{A}\binom Aj a_{j-2}b.
\tag{1}
\]

Let \(O_R(M)\) be the \(R\)-span of these products and \(A_R(M)=M/O_R(M)\) the integral Zhu quotient. The proof uses its underlying module; no semisimplicity statement in residue characteristic two is needed.

## The conformal line is saturated

First, for any such graded mode-closed model in characteristic zero, at any residue characteristic,

\[
M_2\cap F\omega=R\omega.
\tag{2}
\]

Indeed, \(V_2\ne0\) because it contains \(\omega\). Also \(L_{-3}\mathbf1\ne0\): applying \(L_3\) gives \(2c\mathbf1\ne0\). Thus \(M_2\) and \(M_3\) both have positive rank. If \(t\omega\in M_2\), its zero mode is \(tL_0\). Mode closure forces scalar multiplication by \(2t\) on \(M_2\) and by \(3t\) on \(M_3\) to preserve these finite free lattices. Hence \(2t,3t\in R\), and their difference gives \(t\in R\). The converse follows from \(\omega\in M\).

In particular, \(\omega\) is primitive in \(M_2\): it does not belong to \(\mathfrak m M_2\). One cannot repair an integral circle relation simply by adjoining \(\omega/2\) while retaining mode closure and finite free grades.

## The weight-two circle component

Write \(\operatorname{pr}_2\) for the grading projection onto \(M_2\). Then

\[
\boxed{\operatorname{pr}_2 O_R(M)\subseteq2M_2.}
\tag{3}
\]

To prove this, take homogeneous \(a\in M_A\) and \(b\in M_B\). A summand in (1) has weight \(A+B+1-j\). If \(B>0\), then \(B\ge2\), so every summand has weight at least \(B+1\ge3\). It contributes nothing to \(\operatorname{pr}_2\).

If \(b=\mathbf1\), the creation identity gives

\[
a\circ\mathbf1=L_{-1}a+A a.
\tag{4}
\]

Its weight-two component is \(2a\) when \(A=2\). The possible translated contribution for \(A=1\) is absent because \(M_1=0\). Vacuum input in the first slot gives zero. This exhausts (1) and proves (3).

Consequently,

\[
\boxed{\operatorname{Ann}_R([\omega])\subseteq2R.}
\tag{5}
\]

If \(r\omega\in O_R(M)\), equation (3) implies \((r/2)\omega\in M_2\); equation (2) implies \(r/2\in R\). This argument also handles ramified valuation rings: (5) uses the ideal \(2R\), not merely \(\mathfrak m\).

Moreover \([\omega]\) remains nonzero after reduction:

\[
\boxed{[\omega]\ne0\quad\text{in}\quad
A_R(M)\otimes_R R/\mathfrak m.}
\tag{6}
\]

Otherwise \(\omega\in O_R(M)+\mathfrak m M\), and its weight-two projection, using \(2R\subseteq\mathfrak m\), would put \(\omega\) in \(\mathfrak m M_2\), contradicting (2). Every circle product has zero vacuum component. Thus the vacuum and conformal classes are linearly independent in this reduction, and its dimension is at least two.

## Holomorphic generic fiber

For the generic fiber of a target VOA, rationality and holomorphicity give

\[
A_F(M_F)\cong F.
\tag{7}
\]

The zero mode of \(\omega\) acts trivially on the unique simple top space \(F\mathbf1\), so its generic Zhu class is zero. Circle products commute with scalar extension, directly from the finite bilinear formula (1). Therefore

\[
A_R(M)\otimes_R F\cong A_F(M_F),
\]

and \([\omega]\) is a torsion element of \(A_R(M)\). Combined with (5)–(6), it is a nonzero torsion element that survives in the special fiber, and every annihilator is divisible by two. Some power of two annihilates it, since \(R\) is a DVR of residue characteristic two. No exact order is asserted.

This does not require \(A_R(M)\) to be finitely generated: vanishing of one element after localization already supplies a nonzero scalar annihilator. Equivalently, a finite generic expression for \(\omega\) as a sum of circle products can have its denominators cleared, but the resulting scalar cannot be a unit and must lie in \(2R\).

Hence a flat rank-one integral Zhu quotient is impossible under the stated hypotheses, even though its characteristic-zero fiber is the one-dimensional semisimple algebra (7). Adding a perfect pairing or more coordinate distributions does not change the argument, provided the model remains graded, mode closed, and finite free in each grade.

## Consequence for the selected trace

The [selected OPE transgression](selected-kdv-cycle.md) starts from an actual generic Zhu relation for \(\omega\). Such a relation exists over the characteristic-zero field. The result here shows that requiring it to be integral at two is not a harmless strengthening for current-free targets; no model with the stated basic properties can supply it.

The conclusion is not a failure of the target divisibility. It is an unavoidable defect of this integral quotient. A possible derived construction must retain the conformal torsion class and its connecting map, rather than force the ordinary Zhu quotient to collapse flatly to the vacuum. In particular, the needed arithmetic comparison must explain the contribution of this torsion or use a different integral cycle. Its vanishing cannot be inferred merely from characteristic-zero rationality or holomorphicity.
