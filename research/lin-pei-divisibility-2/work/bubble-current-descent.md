# Bubble current descent

Status: the proper-node jet defect now has an exact two-smoothing extension, a normalized degree-two scalar dual, and an actual two-node nonvacuum current relation. Its highest jet survives precisely to the computed power of the node ideal. The current relation retains both branch endpoints and does not cancel the selected linking. No universal divisibility conclusion is obtained. Written 2026-10-23.

## Scope

The [entry](../ENTRY.md) was read in full. The actual modules and annihilator identity in [origin nonvacuum sewing](origin-nonvacuum-sewing.md) are accepted. Write

\[
A\subseteq L=L^\#\subseteq U=A^\#,
\qquad C_\nu=L\cap\nu^{-1}U,
\qquad Q_\nu=U/C_\nu,
\]
\[
I_\nu=A\cap\nu^{-1}U,
\qquad V_\nu=A/I_\nu,
\qquad \nu=u/d,
\tag{1}
\]

over the coefficient DVR \(R\), with \(u\) a unit and \(d\) a nonunit. The only selected-row premise is \(\nu A_n\subseteq U_n\). Thus \(A_n\subseteq I_\nu\). No perfect vertex lattice, midpoint premise, or generic-to-integral factorization is assumed.

Choose invariant dual bases \(p_i\in A_n\), \(w_i\in U_n\). Put

\[
a_{ik}=L_1^{(k)}p_i,\qquad h=n-k,\qquad D=n+h-1.
\tag{2}
\]

Terms with weight-zero label can be omitted. The accepted identity is

\[
(-1)^n\sum_k(a_{ik})_{n+h-1}w_i
=B(p_i,w_i)\mathbf1.
\tag{3}
\]

Every nonzero label belongs to \(I_\nu\). Summing (3) yields \(d_n\mathbf1\), whose torsion-vacuum pairing is \(\nu d_n\bmod R\).

## The actual local smoothing ring

Take the old node equation \(XY=q\). On the base where the moving origin has coordinates \((a,b)\), one has \(q=ab\). Set

\[
B=R[[a,b]],\qquad
\mathcal O=B[[X,Y]]/(XY-ab).
\tag{4}
\]

The stabilized origin chart has bubble coordinate \(x=1+v\), and the contraction to the old node is

\[
X=ax,\qquad Y=b/x.
\tag{5}
\]

At \(a=b=0\), the old node is contracted and the \(x\)-chart records the new rational bubble, with origin \(x=1\) and branches \(x=0,\infty\). Formula (5) is integral and satisfies the old node equation. It defines the scalar jet map even when neither smoothing parameter is invertible.

An old regular-node coefficient, in any pole line bundle whose old marked divisor avoids the node, is locally a section of (4) after choosing its regular frame. Its jets at the new origin therefore lie in

\[
I_D=\left\langle1,a^jx^j,b^jx^{-j}:j\ge1\right\rangle_B
\subset J_D=B[v]/v^{D+1}.
\tag{6}
\]

This is the exact image of the local ring: mixed monomials reduce using \(XY=ab\), and every generator in (6) comes from a regular monomial. The logarithmic current frame of weight \(h\) multiplies (6) by the unit \(x^{h-1}\). No claim that all local coefficients are attained by one globally fixed pole bound is needed.

Let \(\mathcal Q_D=J_D/I_D\). The [node jet algebra](node-jet-algebra.md) gives

\[
\operatorname{rank}_R\mathcal Q_D=\binom{D+2}{3},
\qquad
\operatorname{Ann}_B\mathcal Q_D
=\operatorname{Ann}_B[v^D]
=(a,b)^D.
\tag{7}
\]

In particular the selected highest jet generates \(B/(a,b)^D\). The current-frame multiplication fixes this jet modulo \(v^{D+1}\), so (7) applies to the actual selected coefficient as well. The special fiber is exactly the earlier free rank-\(D\) quotient by \(R x^{h-1}\). The two-parameter result is stronger: it measures every infinitesimal smoothing direction in which the missing jet persists.

For example, if \(r+s=D\), the integral identity

\[
a^rb^s v^D
=a^rb^s x^{-s}(x-1)^D
=\sum_{j=0}^D(-1)^{D-j}\binom Dj a^rb^s x^{j-s}
\pmod{v^{D+1}}
\tag{8}
\]

puts the multiplied jet in (6). Every coefficient of total smoothing degree below \(D\) fails to do so unless it is zero. Increasing poles at old retained marks changes neither the local ring (4) nor this necessary obstruction. A special one-parameter base change can change the exact annihilator; the statement here is over the two-smoothing chart itself.

## The normalized scalar class has degree two

Put \(\bar R=R/dR\), \(\bar B=\bar R[[a,b]]\), and \(\overline{\mathcal Q}_D=\mathcal Q_D/d\mathcal Q_D\). The node jet calculation proves

\[
\operatorname{Ext}_{\bar B}^j
(\overline{\mathcal Q}_D,\bar B)=0
\quad(j=0,1),
\]
\[
\operatorname{Ext}_{\bar B}^2
(\overline{\mathcal Q}_D,\bar B)
\simeq
\operatorname{Hom}_{\bar R}
(\overline{\mathcal Q}_D,\bar R).
\tag{9}
\]

The isomorphism uses the ordered parameters \((a,b)\). It follows directly from the Koszul resolution for the two commuting nilpotent parameter actions; it does not require \(\bar R\) to be a field.

Define \(\varphi_D\) on the right of (9) by first taking the smoothing coefficient \(a^0b^0\), then the coefficient of \(v^D\). At smoothing degree zero the only relation is the constant jet, so this is well-defined and

\[
\varphi_D([v^D])=1,
\qquad a\varphi_D=b\varphi_D=0.
\tag{10}
\]

For the weight-\(h\) current frame, first divide the representative by \(x^{h-1}\). This preserves the normalization in (10).

There is also an explicit local-cohomology realization. In

\[
H^2_{(a,b)}(\bar B)
=\bar B[(ab)^{-1}]
\big/\bigl(\bar B[a^{-1}]+\bar B[b^{-1}]\bigr),
\tag{11}
\]

the map

\[
z\longmapsto\frac{\varphi_D(z)}{ab}
\tag{12}
\]

is \(\bar B\)-linear, because multiplication by either parameter kills the displayed denominator class and kills \(\varphi_D\). Its ordered double residue is \(\varphi_D(z)\). More generally, the functional \(\varphi\) gives the finite sum

\[
z\longmapsto
\sum_{r,s\ge0}
\frac{\varphi(a^rb^sz)}{a^{r+1}b^{s+1}},
\tag{13}
\]

which describes the full dual in (9). Nilpotence makes the sum finite; shifting an index proves parameter-linearity directly.

The actual vacuum residue of the selected jet is still \((a_{ik})_D w_i\). Consequently the signed annihilator sum followed by canonical coevaluation has normalized double residue

\[
\boxed{d_n\varepsilon\in R/dR,\qquad
d_n\varepsilon\longmapsto\nu d_n\bmod R.}
\tag{14}
\]

This does not identify \(\operatorname{Ext}^2\) with the full VOA sewing complex. It gives a precise coefficient-level location for a comparison retaining the existing normalization. An ordinary \(B\)-linear map from \(\mathcal Q_D\) to the flat scalar module \(B/dB\) is zero: its source is killed by \(a^D\), while multiplication by \(a^D\) is injective on that target. Degree one is also absent by (9). Thus a scalar extension through both smoothing directions must incorporate the degree-two dual, a supported target, or additional VOA terms; a degree-zero extension of the old evaluator cannot suffice.

## An actual two-node current relation

The omitted node contributions can be written using only actual module fields. For \(w\in U\), define the right module field

\[
\mathscr R_w(z)b=e^{zT}Y_U(b,-z)w,
\qquad b\in A.
\tag{15}
\]

It is an integral map \(A\to U((z))\) in the supplied divided-translation lattice. In the generic VOA it is exactly \(Y(w,z)b\) by skew symmetry. Its value at \(z=1\) is interpreted in the product of output grades. Each fixed output grade is a finite expression; no analytic convergence is assumed.

For \(a_0\in A_h\) and \(D=n+h-1\), set

\[
\mathsf A_{a_0,D}
=\sum_{j=0}^D(-1)^{D-j}\binom Dj(a_0)_j.
\tag{16}
\]

These are the node mode coefficients of the polynomial bubble current \((x-1)^D a_0\,dx\). The module Jacobi identity gives

\[
\boxed{
\mathsf A_{a_0,D}^{U}\mathscr R_w(1)
-\mathscr R_w(1)\mathsf A_{a_0,D}^{A}
=\mathscr R_{(a_0)_D w}(1).
}
\tag{17}
\]

Indeed, for \(j\ge0\), the ordinary commutator is

\[
(a_0)_j^U\mathscr R_w(z)
-\mathscr R_w(z)(a_0)_j^A
=\sum_{\ell=0}^j\binom j\ell z^{j-\ell}
\mathscr R_{(a_0)_\ell w}(z).
\]

Summing with the coefficients of \(f(x)=(x-1)^D\) gives the Hasse derivatives of \(f\) at \(z=1\). Only its derivative of order \(D\) survives, with coefficient one. This proves (17) integrally.

Applying (17) to (2)–(3) yields the canonical actual relation

\[
\boxed{
(-1)^n\sum_{i,k}
\left(
\mathsf A_{a_{ik},D}^{U}\mathscr R_{w_i}(1)
-\mathscr R_{w_i}(1)\mathsf A_{a_{ik},D}^{A}
\right)
=d_n\,\iota_{A,U}.
}
\tag{18}
\]

Here each term uses its own \(D=n+(n-k)-1\), and \(\iota_{A,U}\) is the actual inclusion. The current at the moving origin gives the right side; its two node actions give the two terms on the left. This is a relation of maps with typed input \(A\) and output \(U\), not a commutator in an unproved common integral endomorphism ring.

The relation is finite in every required output range. Each mode in (16) shifts weight between \(-n\) and \(h-1\). Therefore output weights at most \(m\) require intermediate output grades of (15) only up to \(m+n\). In particular vacuum extraction needs only grades at most \(n\). There is no uncontrolled infinite-state trace in (18).

Reduction of (18) modulo \(C_\nu\) is legitimate because \(C_\nu\) is an actual coordinate-stable \(A\)-submodule. It retains both node terms as maps \(A\to\widehat Q_\nu\). On the input vacuum, every \(\mathsf A^A\) in the second term vanishes, because all modes in (16) are nonnegative. The first term then has vacuum component \(d_n\varepsilon\), exactly (14). Thus the nonvacuum node term carrying the selected value is explicit; allowing the polynomial bubble current has moved the value to that term rather than killed it.

Passing from the input \(A\) to the quotient vacuum \(V_\nu\) is not automatic. In (15), it would require the right module field to vanish on every element of \(I_\nu\). The universal quotient making all those actions vanish is still \(Q_\nu/(I_\nu\cdot Q_\nu)\), and the unit dual-pair annihilator (3) kills \(\varepsilon\) in that quotient. Therefore that simplification cannot preserve (14).

## Remaining comparison

The previous closed-node obstruction now extends to an explicit finite thickening with annihilator \((a,b)^{n+h-1}\). Its normalized scalar dual first occurs in degree two. The actual polynomial bubble current supplies an integral relation (18) retaining the two node endpoints, and its vacuum extraction gives the same linking value.

A further derived sewing comparison must connect the normalized class (10)–(14) to those actual node terms and control their cancellation using holomorphicity. Neither the coefficient resolution nor the module Jacobi identity supplies that cancellation. The calculations make the required relative degree and the surviving nonvacuum endpoint explicit without proving that the selected class vanishes.
