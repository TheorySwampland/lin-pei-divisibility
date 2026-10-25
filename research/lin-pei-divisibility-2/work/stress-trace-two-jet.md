# Stress trace and nodal moment

Author derivation, 2026-10-25, continuing from commit 9030c89. The [entry](../ENTRY.md) was reread in full. The first two coefficients of a vacuum-normalized auxiliary Virasoro trace depend only on its dimensions \(r=\dim \mathcal H_1\) and \(D=\dim \mathcal H_2\). This note derives their all-state formula, proves their exact rational stress compatibility, and separates this trace ansatz from the larger space of rational corrections. Every rational nodal first coefficient admits a second-order rational stress lift on the vacuum Virasoro summand; the actual integral \(H_I\)-descent remains additional.

The accepted inputs are the [Virasoro decomposition](unitarity-reduction.md#virasoro-positivity), [two-generator stress recursion](simultaneous-virasoro-relation.md), [nodal normalizer](ternary-nodal-normalizer.md), and [projected-lattice criterion](stress-projection-glue.md). No new family calculation or independent review is undertaken.

## The universal polynomial

Let \(\mathcal W=L(c,0)\), \(c=24n>1\), over the characteristic-zero coefficient field \(F\), and put \(\kappa=c/2=12n\). For a homogeneous state \(a\in\mathcal W_b\), let

\[
P_a(h)
\]

be the eigenvalue of its ordinary zero mode \(o(a)=a_{b-1}\) on the highest line of a Virasoro Verma module of weight \(h\). It is a polynomial in \(h\), with \(P_{\mathbf1}=1\). The ordinary Zhu product and residue identities give, for a homogeneous \(v\) of weight \(d\),

\[
\boxed{
P_{L_{-m}v}(x)
=(-1)^m\bigl((m-1)x+d\bigr)P_v(x)
\qquad(m\ge1).
}
\tag{1}
\]

For \(m=1\), this is \(o(Tv)=-d\,o(v)\). For \(m=2\), use the ordinary product
\(\omega*v=L_{-2}v+2Tv+dv\), whose highest-line action is \(xP_v(x)\). For \(m\ge3\), the higher circle residue gives
\(P_{L_{-m}v}+2P_{L_{-(m-1)}v}+P_{L_{-(m-2)}v}=0\).
These two initial values solve that recurrence and prove (1).

In particular, on a PBW state with all \(\lambda_i\ge2\),

\[
\boxed{
P_{L_{-\lambda_1}\cdots L_{-\lambda_s}\mathbf1}(x)
=(-1)^{\sum_i\lambda_i}
\prod_{i=1}^{s}
\left((\lambda_i-1)x+\sum_{j>i}\lambda_j\right).
}
\tag{2}
\]

This determines \(P_a\) on every state, including a divided coordinate state expressed over \(F\). Every positive-weight \(P_a\) is divisible by \(x\), and \(P_a(0)=\operatorname{pr}_0(a)\). Write

\[
\mathcal P_h(a)=P_a(h),\qquad
\mathcal N_h=\mathcal P_h-\mathcal P_0.
\tag{3}
\]

All these are functionals on the algebraic direct sum of state grades.

## The first descendant trace

Let \(\mathcal F_h(a)\) be the trace of \(o(a)\) on the one-dimensional first descendant line \(F L_{-1}|h\rangle\), initially with \(h\ne0\). The commutators

\[
[a_{b-1},L_{-1}]=(b-1)a_{b-2},
\qquad
[L_1,a_{b-2}]=b\,a_{b-1}+(L_1a)_{b-2}
\]

and \(L_1L_{-1}|h\rangle=2h|h\rangle\) give

\[
\boxed{
\mathcal F_h(a)
=P_a(h)+\frac{b-1}{2h}
\bigl(bP_a(h)+P_{L_1a}(h)\bigr).
}
\tag{4}
\]

For a positive-weight vacuum-Virasoro state, the numerator in parentheses is divisible by \(h\). For the vacuum it is zero. Thus

\[
\mathcal F(a)(x)
=P_a(x)+\frac{b-1}{2x}
\bigl(bP_a(x)+P_{L_1a}(x)\bigr)
\tag{5}
\]

is a genuine polynomial map on states; it is not an inversion of the coefficient parameter on a torsion module. Equation (4) extends polynomially to \(h=0\). In that specialization the first descendant of the Verma module generates a highest-weight-one submodule, so

\[
\mathcal F_0=\mathcal P_1.
\tag{6}
\]

Write \(\mathcal F_1\) for the evaluation needed below. For example,

\[
\begin{array}{c|c|c}
a&P_a(x)&\mathcal F(a)(x)\\ \hline
\omega&x&x+1\\
L_{-2}^{\,2}\mathbf1&x^2+2x&x^2+8x+3 .
\end{array}
\tag{7}
\]

## The vacuum level-two trace

The vacuum module has no grade-one state and has grade-two line \(F\omega\). Let \(\mathcal E(a)\) denote the trace of \(o(a)\) on that line. For every homogeneous \(a\in\mathcal W_b\),

\[
\boxed{o(a)\omega=(-1)^bL_{b-2}a.}
\tag{8}
\]

To see this for positive \(b\), commute \(o(a)\) past \(L_{-2}\mathbf1\). In the commutator
\[
[L_{-2},a_{b-1}]
=\sum_{j\ge-1}(-1)^{j+1}(L_ja)_{b-3-j},
\]
only \(j=b-2\) can contribute a weight-two creation term: the weight-one term is zero and the higher vacuum derivative terms vanish. This gives (8). The vacuum case itself also satisfies the formula.

Consequently

\[
\boxed{
\mathcal E(a)
=(-1)^b\operatorname{coeff}_{\omega}(L_{b-2}a)
=\frac{(-1)^b}{\kappa}B(L_{2-b}\omega,a).
}
\tag{9}
\]

This is an exact all-state formula without solving a Gram linear system. Its completed representing vector is given grade by grade by

\[
\mathcal E_b^\sharp
=\frac{(-1)^b}{\kappa}L_{2-b}\omega.
\tag{10}
\]

In particular \(\mathcal E_0^\sharp=\mathbf1\), \(\mathcal E_1^\sharp=0\), and every finite input uses one finite coefficient. No field or exponential is evaluated on an uncontrolled completed input.

## The normalized trace formula

Consider a positive integral-energy Virasoro representation with one vacuum summand and semisimple decomposition

\[
\mathcal H=L(c,0)\oplus
\bigoplus_{h\ge1}m_hM(c,h),
\tag{11}
\]

with finite-dimensional energy spaces. This includes the Virasoro restriction of the auxiliary self-contragredient CFT-type VOAs under consideration. It can also be read as a formal virtual trace with specified multiplicities. Set

\[
r=\dim\mathcal H_1=m_1,\qquad
D=\dim\mathcal H_2=1+m_1+m_2.
\tag{12}
\]

Thus the grade-two trace has one vacuum-descendant contribution, \(r\) first descendants of weight-one primaries, and \(D-r-1\) weight-two primaries. No higher primary can enter either of the first two coefficients.

Let

\[
Z(a;Q)=\operatorname{Tr}_{\mathcal H}o(a)Q^{L_0},
\qquad f(Q)=Z(\mathbf1;Q)=1+rQ+DQ^2+O(Q^3),
\]
\[
\Psi(a;Q)=\frac{Z(a;Q)}{f(Q)}
=\mathcal P_0(a)+Q\phi_1(a)+Q^2\phi_2(a)+O(Q^3).
\tag{13}
\]

Direct division of the trace gives the all-state identities

\[
\boxed{\phi_1=r(\mathcal P_1-\mathcal P_0)=r\mathcal N_1,}
\tag{14}
\]

\[
\boxed{
\begin{aligned}
\phi_2={}&\mathcal E+r\mathcal F_1
 +(D-r-1)\mathcal P_2-r^2\mathcal P_1
 +(r^2-D)\mathcal P_0\\
={}&(\mathcal E-\mathcal P_0)
 +r(\mathcal F_1-\mathcal P_1)
 +(D-r-1)\mathcal N_2-r(r-1)\mathcal N_1.
\end{aligned}
}
\tag{15}
\]

In particular, on positive-weight states,

\[
\phi_2=(\mathcal E-\mathcal P_2)
+D\mathcal P_2+r(\mathcal F_1-\mathcal P_2)-r^2\mathcal P_1.
\tag{16}
\]

For a current-free auxiliary, \(r=0\), so

\[
\boxed{
\phi_1=0,\qquad
\phi_2=(\mathcal E-\mathcal P_0)+(D-1)\mathcal N_2.
}
\tag{17}
\]

Changing \(D\) only changes a nodal homogeneous functional at this order. Altering any auxiliary multiplicity at weight at least three does not change (14)–(17).

The two ordinary stress examples are

\[
\begin{aligned}
\phi_1(\omega)&=r,&
\phi_2(\omega)&=2D-r^2,\\
\phi_1(L_{-2}^{\,2}\mathbf1)&=3r,&
\phi_2(L_{-2}^{\,2}\mathbf1)&=2\kappa+8D+4r-3r^2.
\end{aligned}
\tag{18}
\]

The first line is also the direct expansion of \(D_Q\log f\).

## Exact rational stress compatibility

Use the primal operators from the simultaneous presentation,

\[
\mathsf A=L_{-3}+2L_{-2}+T,\qquad
\mathsf B=L_{-5}+3L_{-4}+3L_{-3}+L_{-2},
\]
\[
\mathsf P_1=L_1,\qquad
\mathsf P_2=4L_1+\sum_{j\ge4}(-1)^jL_{j-1}.
\tag{19}
\]

The distinct font for \(\mathsf P_2\) separates this residue operator from the highest-line functional \(\mathcal P_2\).

Formula (1) immediately gives
\[
\mathcal P_h\mathsf A=\mathcal P_h\mathsf B=0.
\tag{20}
\]
The descendant formula (4), together with
\[
L_1L_{-m}v=(m+1)L_{-(m-1)}v+L_{-m}L_1v,
\]
gives
\[
\boxed{
\mathcal F_h\mathsf A=-\mathcal P_hL_1,\qquad
\mathcal F_h\mathsf B=0.
}
\tag{21}
\]
For a direct polynomial check, with \(v\) of weight \(d\), write
\(p=P_v(h)\), \(q=P_{L_1v}(h)\), and \(a_m=(m-1)h+d\). Then, for \(m\ge2\),
\[
\mathcal F_h(L_{-m}v)
=(-1)^m\left[
a_mp+\frac{d+m-1}{2h}
\bigl((da_m+2h-d)p+(a_m-1)q\bigr)
\right].
\]
Combining \(m=3,2\) with \(\mathcal F_h(Tv)=-d\mathcal F_h(v)\) gives \(-q\). The combination \(m=5,4,3,2\) in \(\mathsf B\) is the third finite difference of a quadratic polynomial in \(m\), hence zero. Polynomial continuation includes \(h=0\).

The vacuum coefficient satisfies
\[
\boxed{
\mathcal E\mathsf A=-2\mathcal P_0\mathsf P_2,\qquad
\mathcal E\mathsf B=-\mathcal P_0\mathsf P_2.
}
\tag{22}
\]
Here is a finite mode derivation. For homogeneous \(v\) of weight \(d\), put \(j(v)=\operatorname{pr}_0L_dv\). Equation (9) and the Virasoro commutator give
\[
\begin{aligned}
\mathcal E(L_{-m}v)
={}&(-1)^m(d+2m-2)\mathcal E(v)\\
&+\delta_{d,2}(-1)^m
\frac{\kappa}{2}\binom{m+1}{3}\mathcal E(v)
+\delta_{m,2}(-1)^dj(v).
\end{aligned}
\]
In \(\mathsf A\) and \(\mathsf B\), the first terms cancel. For \(d=2\) the displayed central term cancels the \(j(v)\)-term. For \(d\ge3\),
\(\mathcal P_0\mathsf P_2(v)=(-1)^{d+1}j(v)\).
This proves (22); the vacuum input also gives zero.

Equations (20)–(22) prove, on **every** rational vacuum-Virasoro input,

\[
\boxed{
\phi_1\mathsf A=\phi_1\mathsf B=0,\qquad
\phi_2\mathsf A+\phi_1\mathsf P_1=-2\mathcal P_0\mathsf P_2,\qquad
\phi_2\mathsf B=-\mathcal P_0\mathsf P_2.
}
\tag{23}
\]

All the functionals annihilate the translation operator \(H=T+L_0\). Over \(F\), each divided formal translation is a polynomial \(\binom Hk\) with zero constant term for \(k>0\), so all divided translation relations vanish as well. Thus (23) is the complete rational stress system through \(Q^2\), with constant correction zero.

## The full rational nodal freedom

The rational nodal stress coinvariant space of \(\mathcal W\) is exactly

\[
\boxed{
\mathcal W/
\bigl(H\mathcal W+\sum_{k\ge2}T_k\mathcal W\bigr)
\cong F[x],
\quad
T_k=L_{-(k+1)}+k(-1)^kL_{-2}+(k-1)(-1)^kT.
}
\tag{24}
\]

Indeed, the actual normalizer \(X=L_{-2}+2T+L_0\) acts on this quotient. The displayed nodal relations reduce each negative mode on a homogeneous input to
\[
[L_{-m}v]=(-1)^m\bigl((m-1)X+\operatorname{wt}(v)\bigr)[v].
\]
The vacuum therefore generates the quotient under \(X\), giving a surjection \(F[x]\to\) the coinvariants. On the other hand, (1) and (20) give nodal functionals \(\mathcal P_h\) with
\[
\mathcal P_h(X^j\mathbf1)=h^j.
\]
Evaluation at infinitely many positive integer \(h\) proves injectivity. This argument only uses the rational quotient; it makes no integral polynomial-ring assertion for \(U/(A+C)\).

Let \(\mu,\lambda:F[x]\to F\) be arbitrary linear moment functionals, with \(\lambda(1)=0\). Define

\[
\boxed{
\begin{aligned}
\phi_1&=\mu\!\circ P-\mu(1)\mathcal P_0,\\
\phi_2&=(\mathcal E-\mathcal P_0)
 +\mu\!\circ(\mathcal F-P)+\lambda\!\circ P.
\end{aligned}
}
\tag{25}
\]

Every finite state is assigned a finite-degree polynomial, so these expressions define actual linear functionals on the direct sum of state grades, with no convergence requirement. Equations (20)–(22) prove (23) for (25). Both positive sewing coefficients vanish on the vacuum.

Conversely, every vacuum-zero rational first coefficient satisfying the homogeneous nodal stress equations factors through (24), and can be written as the first line of (25). For any such first coefficient, the second line constructs a rational lift. Two lifts with that fixed first coefficient differ by a vacuum-zero nodal functional, hence by \(\lambda\circ P\) with \(\lambda(1)=0\).

Thus the second-order source is always consistent over \(F\) on the vacuum summand. An exclusion of a family of ordinary trace blocks does not exclude these arbitrary moment corrections.

## Mixture of normalized blocks

A single ordinary normalized trace has the quadratic normalization term \(r^2\) in (15), including a weighted raw trace whose insertion commutes with Virasoro. A linear combination of **separately normalized** blocks has more freedom. If
\[
\Psi_{\rm mix}=\sum_i\alpha_i\Psi(r_i,D_i),
\qquad \sum_i\alpha_i=1,
\]
put
\[
R=\sum_i\alpha_ir_i,\qquad
\overline D=\sum_i\alpha_iD_i,\qquad
S_2=\sum_i\alpha_ir_i^2.
\]
Then
\[
\phi_{1,\rm mix}=R\mathcal N_1,
\]
\[
\boxed{
\phi_{2,\rm mix}
=(\mathcal E-\mathcal P_0)
 +R(\mathcal F_1-\mathcal P_1)
 +(\overline D-R-1)\mathcal N_2
 -(S_2-R)\mathcal N_1.
}
\tag{26}
\]
In particular
\(\phi_{2,\rm mix}(\omega)=2\overline D-S_2\).
There is no general equality \(S_2=R^2\). If the coefficients \(\alpha_i(Q)\) vary with \(Q\) while summing to one, their first derivatives contribute a further multiple of \(\mathcal N_1\) at order two. These are rational stress blocks by (23); they need not be ordinary traces of an auxiliary VOA.

## The intrinsic descent

Extend the rational functionals to the actual target by its orthogonal vacuum Virasoro projection \(\pi\). It commutes with every stress operator. For \(\varepsilon=\nu\mathcal P_0\) and correction functionals \(\ell_q=-\nu\phi_q\), equation (23) becomes exactly
\[
\ell_1\mathsf A=\ell_1\mathsf B=0,\qquad
\ell_2\mathsf A+\ell_1\mathsf P_1=2\varepsilon\mathsf P_2,\qquad
\ell_2\mathsf B=\varepsilon\mathsf P_2.
\tag{27}
\]
These are all-input equations with \(h_0=0\). Pairing them with the actual six-input map gives its prescribed source formally over \(F\).

For an actual \(H_I\)-valued correction, the representing vectors of \(-\nu\phi_1,-\nu\phi_2\) must also satisfy the exact lattice condition
\[
\boxed{
B(h_q,\pi(A+C))\subseteq S,\qquad q=1,2,
}
\tag{28}
\]
in every conformal grade. Only then do they define functionals on the actual translated linking quotient, and only then does (27) establish the kernel criterion there. Rational compatibility alone does not annihilate its additional lattice relations.

The ordinary trace family has only the two parameters \(r,D\) through this order; higher auxiliary weights cannot repair a failure of (28). The general rational stress problem has the nodal moment freedom (25), as well as possible corrections outside the vacuum summand. None of those additional corrections is asserted to satisfy (28). The full intrinsic six-input problem and the selected Lin–Pei cancellation remain unresolved.
