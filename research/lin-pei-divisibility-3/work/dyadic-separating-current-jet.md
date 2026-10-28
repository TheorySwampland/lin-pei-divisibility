# A dyadic current column for the separating boundary jet

Twelfth-batch author calculation, awaiting independent review. The characteristic-two separating boundary has a concrete third-jet source in the original bounded physical-dual module:
\[
\boxed{
\mathcal H_3
=\frac{L_{-2}^3\mathbf1}{162}
-\frac4{81}T\omega-\frac{2n}{3}\mathbf1.
}
\tag{1}
\]
Its actual Hodge evaluation on the specified elliptic chart is the third Hasse coefficient of the vacuum form. After tensoring with the other elliptic vacuum, its reduction is \(n a_n^2\). This reaches the odd-\(n\) boundary coefficient without adjoining a new integral vertex state.

The actual dyadic family overlap now matches both active branches. For odd \(n\), its first transverse defect is represented by the original primal column \(r s^2(\mathbf1\otimes\omega)\), with evaluated coefficient \(n a_n^2\). For \(n\equiv2\pmod4\), the next defect uses the second Hasse derivative over the whole elliptic parameter family. That particular vacuum coefficient has a bounded original-dual column in \(L_e\), with all scalar endpoints retained; its relevant coefficient is \((n/2)a_n^2\). Constructing this family column avoids an unproved sixth pointwise Hasse-state division. No ordinary Hasse transport on all coefficient modules or equivariant scalar genus-two block is inferred.

The [entry](../ENTRY.md) was read in full. Inputs are the original bounded module \(L_e\), the [actual global Ward construction](global-differential-carrier.md#the-strict-current-algebroid), the [physical half-rotation source](selected-half-rotation-extension.md), and the [actual binary separating family and overlap](binary-genus-two-overlap.md). No unchanged audit, family survey, old central-state test, or new integral closure of the tensor primary is used.

## The original module and the two branches

Let \(R\) be the chosen characteristic-zero DVR above two. Retain the actual seed \(S\), its original normalized form and dual, and
\[
e=\frac{\omega}{12},\qquad
L_e=S+\frac1{12}I_\omega\subset S^\#\cap\frac1{12}S.
\tag{2}
\]
All the conformal modes preserve \(L_e\). In particular,
\[
\frac{\omega}{2}=6e\in L_e,\qquad
\frac{L_{-2}^3\mathbf1}{2}
=L_{-2}^2\left(\frac{\omega}{2}\right)\in L_e.
\tag{3}
\]
This proves the membership in (1) directly. It uses no division by \(n\).

Write
\[
f=\Delta^nZ_V
=\sum_{i=0}^n a_i c_4^{3(n-i)}\Delta^i,\qquad
a_n=P_V(0)\equiv D\pmod{24},\qquad D=\dim V_n.
\tag{4}
\]
The weaker square target is \(nD^2/12\in R\). At two it requires \(D\) even when \(4\nmid n\). The source normalization must distinguish:

* \(n\) odd, where the relevant geometric boundary coefficient is already visible at degree three;
* \(n\equiv2\pmod4\), where that coefficient vanishes modulo two and the first selected coefficient moves to degree six.

Nothing below divides by \(n\), or identifies these branches through the normalization of \(R_p/(12n)\).

## The integral elliptic chart and Ward lift

Use
\[
E_t:\quad y^2+txy+y=x^3,\qquad
\eta=\frac{dx}{2y+tx+1},\qquad z=-x/y.
\tag{5}
\]
Its invariants are
\[
c_4=t^4-24t,\qquad
c_6=-t^6+36t^3-216,\qquad
\Delta=t^3-27.
\tag{6}
\]
Thus modulo two the Hasse parameter is \(t\), \(c_4=t^4\), and \(\Delta=1+t^3\).

There is a concrete integral meromorphic lift of \(\partial_t\) on the affine curve:
\[
\boxed{
H(x)=-\frac{18x^2+3ty+4t^2x+3t}{\Delta},\qquad
H(y)=-\frac{27xy+9tx^2}{\Delta},\qquad H(t)=1.
}
\tag{7}
\]
The discriminant is a unit on the formal chart. Substitution verifies
\[
(2y+tx+1)H(y)+(ty-3x^2)H(x)=-xy,
\]
so the actual Weierstrass equation is preserved. The local vertical component is
\[
H(z)=\frac{9xz+5t^2z+6tz/x-6t}{\Delta}.
\tag{8}
\]
Its principal pole is simple with a unit coefficient above two.

With the established geometric sign convention, put
\[
\nabla_t=\partial_t+N(t)+h(t),\qquad
N(t)=-\sum_m[z^{m+1}]H(z)L_m.
\tag{9}
\]
The source vacuum action is
\[
\boxed{
\nabla_t\mathbf1=K(t)\omega+h(t)\mathbf1,\qquad
K(t)=-\frac9\Delta,\qquad
h(t)=\frac{12nt^2}{\Delta}.
}
\tag{10}
\]
The scalar phase is fixed, rather than discarded. Indeed the actual stress value is
\[
F_\omega=D_{12n}f+nt^2f,
\]
and the termwise identity on the \(c_4,\Delta\) basis in (4) is
\[
f'=K F_\omega+h f.
\tag{11}
\]
It can be checked on \(\Delta^n\) and \(c_4^{3n}\), then extended by the derivation rule. For example,
\(D_{12}c_4^3=c_6c_4^2\), so (6) gives (11) without dividing by two. Thus \(h=0\) modulo two in the original root-frame gauge.

At \(t=0\), the coordinate equation is
\[
z^2x^2-x+z=0,\qquad
x=z^{-2}-z-z^4-2z^7-5z^{10}-\cdots.
\]
The needed mode coefficients are
\[
\begin{aligned}
N(0)&=\tfrac13L_{-2}-\tfrac13L_1-\tfrac13L_4-\tfrac23L_7-\cdots,\\
N'(0)&=-\tfrac59L_{-1}-\tfrac19L_2-\tfrac79L_5-\cdots.
\end{aligned}
\tag{12}
\]
The omitted positive modes annihilate the insertions used below. Both the coefficient derivative and the scalar phase remain in the calculation.

## The complete third vacuum coefficient

Define the actual bounded module column
\[
U=\left.\nabla_t^2\left(\frac{\omega}{2}\right)\right|_{t=0}\in L_e.
\tag{13}
\]
This is an ordinary mode operation on a known original-dual insertion. It does not assume an ordinary second Hasse operation on every current module.

For a direct state expression, let \(C_3=L_{-2}^3\mathbf1\). Using
\[
L_1L_{-2}^2\mathbf1=3T\omega,\qquad
L_4L_{-2}^2\mathbf1=72n\mathbf1,
\]
the coefficients (12) give
\[
\left.\nabla_t^2\omega\right|_0
=\frac19C_3-\frac89T\omega-\frac{28n}{3}\mathbf1,
\]
and hence
\[
\boxed{
U=\frac1{18}C_3-\frac49T\omega-\frac{14n}{3}\mathbf1.
}
\tag{14}
\]

Now differentiate the full vacuum identity (10), before specializing. At zero,
\[
K(0)=\frac13,\quad K'(0)=K''(0)=0,\qquad
h(0)=h'(0)=0,\quad h''(0)=-\frac{8n}{9}.
\]
Therefore
\[
\boxed{
\left.\frac{\nabla_t^3\mathbf1}{6}\right|_0
=\frac19U-\frac{4n}{27}\mathbf1
=\mathcal H_3.
}
\tag{15}
\]
The right side proves that this particular divided coefficient is an actual element of \(L_e\), even though an ordinary third Hasse action on the full source is not supplied. Equation (15) includes the scalar vacuum endpoint. Substitution of (14) gives exactly (1).

The original Ward evaluator yields
\[
\sigma(\mathcal H_3)=[t^3]f(E_t).
\]
Using (6), with \(a_{n-1}=0\) when absent, this is the exact value
\[
\boxed{
\sigma(\mathcal H_3)
=(-27)^{n-1}\bigl(n a_n-13824a_{n-1}\bigr).
}
\tag{16}
\]
The lower coefficient is present before reduction. Since \(13824\) is even, (16) gives
\[
\sigma(\mathcal H_3)\equiv n a_n\pmod{2R}.
\tag{17}
\]

The actual separating product with the other elliptic vacuum has source
\[
\mathbf1\otimes\mathcal H_3
\]
and evaluation
\[
a_n(-27)^{2n-1}\bigl(n a_n-13824a_{n-1}\bigr)
\equiv n a_n^2\pmod{2R}.
\tag{18}
\]
This is an original primal/physical-dual product column. It does not assert integrality of the evaluator on the whole module \(L_e\), nor introduce an integral scalar genus-two block. Any cofinite selected quotient must retain this original bounded module and its actual maps, rather than replace it by the primal \(B_1\) vacuum module.

There is a precise residual comparison for this column. Choose the actual radical central-power ideal \(I_M\) in \(S/2S\) with minimum weight greater than six. The [original-dual annihilator map](residual-cap-primitivity.md#the-original-dual-annihilator) then sends the reduction of \(L_e\), and hence \(\mathcal H_3\), into
\[
\operatorname{Ann}_{S^\#\otimes R/2R}(I_M)
=\bigl((S/2S)/I_M\bigr)^\vee.
\tag{18a}
\]
This is an actual fixed-coordinate coefficient module for the cofinite quotient, with the original functional dual. Its reduction kernel and the distinction from the intrinsic \(L_e\) quotient remain. Formula (18a) does not supply an integral two-marked cap or identify the physical positive-coordinate frame with the ordinary dual frame.

## The actual finite separating overlap

Work for this geometric comparison over an algebraically closed residue field \(k\) of characteristic two. The [companion family construction](binary-genus-two-overlap.md) starts from
\[
y^2+(1+b s x^2+s^3x^3)y=x^3.
\tag{18b}
\]
Its stable separating boundary has components \(E_0\) and \(E_b\) from (5), with the second attachment translated to its identity by an actual differential-preserving elliptic translation. The Hodge basis \(dx/h,sx\,dx/h\), \(h=1+b s x^2+s^3x^3\), specializes to the two original invariant differentials. A third deformation parameter is retained during wild normalization; its displacement on the displayed slice starts at \(s^6\), so it disappears on the finite base below.

The achieved Hensel normalization of the actual quaternionic automorphisms gives, on the smaller finite base
\[
A_{\rm dyad}=k[b,s]/(b^4,s^3),\qquad \Delta=1+b^3,
\]
the overlaps
\[
\boxed{
g_r(b)=b+r\Delta s^2,\qquad
g_r(s)=s+r^2bs^2,
\qquad r\in\mathbb F_4.
}
\tag{18c}
\]
The weight-\(12n\) Hodge multiplier is one on this base: a determinant multiplier congruent to one modulo \(s\), raised to a weight divisible by four, is one modulo \(s^3\) in characteristic two. The larger achieved base used for the next coefficient is recorded below.

The scalar phase in (10) vanishes modulo two, and \(K=\Delta^{-1}\). Thus the specified boundary vacuum column \(v=\mathbf1\otimes\mathbf1\) has the actual source transport
\[
(g_r(b)-b)\delta_b v
=r\Delta s^2\left(\mathbf1\otimes\Delta^{-1}\omega\right)
=\boxed{r s^2(\mathbf1\otimes\omega).}
\tag{18d}
\]
This uses only first-order transport, since \((g_r(b)-b)^2=0\) on \(A_{\rm dyad}\). It is a literal primal tensor-current column; it assumes no higher Hasse action. The first elliptic vacuum is fixed by its actual coordinate action. Any difference between two meromorphic representatives of the first-order Ward lift is an outgoing-current row.

Modulo \(b^4\), the original stress evaluator has
\[
F_\omega(E_b)=n a_n b^2,
\qquad
f(E_0)=a_n.
\tag{18e}
\]
The derivative contribution \(D_{12n}f\) begins in degree at least fourteen, and the scalar term is \(nb^2f\). Consequently (18d) evaluates to the actual geometric defect
\[
\boxed{r n a_n^2 b^2s^2.}
\tag{18f}
\]
The bounded module column \(U\) from (13) extracts its \(b^2\) stress coefficient without dividing a source state by \(b^2\); \(\mathcal H_3\) supplies the equivalent third vacuum coefficient with its retained scalar endpoint.

A scalar first normal correction \(sF_1(b)\) contributes \(r^2 bF_1(b)s^2\). Let \(\zeta\in\mathbb F_4\setminus\mathbb F_2\). The combination \(\zeta^2\) times the \(r=1\) defect plus the \(r=\zeta\) defect cancels this normal-correction term, while the actual boundary columns combine to
\[
\zeta^2s^2(\mathbf1\otimes\omega)
+\zeta s^2(\mathbf1\otimes\omega)
=s^2(\mathbf1\otimes\omega).
\tag{18g}
\]
Its evaluated coefficient is \(n a_n^2\). Thus the original current column matches the geometric odd-\(n\) obstruction, including the possible first normal scalar correction.

This is a source representative of the boundary displacement, not a construction of an equivariant genus-two scalar block on the full current source. A complete marked-source normal extension can carry additional physical-dual and node terms. Those have not been declared zero. The geometric action here is established over \(k\); it is not promoted to a modulo-four action over the possibly ramified ring \(R/4R\).

## A bounded family column for the next transverse coefficient

The geometry branch retains the larger actual base
\[
A_*=k[a,b,s]/(a^2,as,b^8,s^7),
\qquad h=1+ax+bsx^2+s^3x^3.
\tag{18h}
\]
Here the original boundary is independent of \(a\), since \(f(E_a)=a_n\pmod{a^2}\). The full quaternionic normalization has \(a'=a+r^2\Delta s^6\), while its relevant second-component terms are
\[
b'=b+r\Delta s^2+r^2b^2s^4+O(s^5),
\qquad s'=s+r^2bs^2+rb^2s^3+O(s^4).
\tag{18i}
\]
The center has the exact retained action
\[
b\longmapsto b+b^4\Delta s^6,
\qquad s\longmapsto s+\Delta s^4.
\tag{18j}
\]
The specified weight-\(12n\) frame is invariant on \(A_*\). The companion geometric calculation uses the center equations and two independent \(r\)'s to obtain the separate necessary scalar conditions \(F_0'=0\) and \(D_b^{[2]}F_0=0\). Its prescribed boundary is
\[
F_0=a_n^2\left(1+n b^3+\binom n2b^6\right)\pmod{b^8}.
\tag{18k}
\]

There is a particular second Hasse coefficient on the actual bounded source, without a general Hasse-action assumption. In the following integral source formulas, \(\Delta=b^3-27\) as in (6); its reduction is the \(\Delta=1+b^3\) used in the geometric overlap. Differentiate the complete vacuum equation (10) once and divide its known bounded stress input by two:
\[
\boxed{
\mathcal H_2(b):=\frac{\nabla_b^2\mathbf1}{2}
=K\nabla_b\left(\frac\omega2\right)
+(K'+hK)\frac\omega2
+\frac{h'+h^2}{2}\mathbf1\ \in L_e.
}
\tag{18l}
\]
The scalar half is integral because \(h=12nb^2/\Delta\). This is a literal identity over \(R[[b]]\), before any reduction of a fractional evaluator. The original evaluator gives
\[
\sigma(\mathcal H_2(b))=D_b^{[2]}f(E_b).
\tag{18m}
\]
Multiplying (18l) by \(\Delta^2\) gives an explicit source with state weight at most four:
\[
\boxed{
\mathcal C_2(b)
=-9\Delta\nabla_b\left(\frac\omega2\right)
+(27-108n)b^2\frac\omega2
+\left(12nb\Delta+(72n^2-18n)b^4\right)\mathbf1.
}
\tag{18n}
\]
All coefficients and the scalar endpoint remain in their original integral normalization. In particular, they are not simplified by reducing \(L_e\) modulo two before applying its potentially fractional evaluator.

The complete \(r^2s^4\) boundary displacement in (18i) includes its first-derivative term. Its actual source column is
\[
\boxed{
\mathbf1\otimes\mathcal C_4(b),\qquad
\mathcal C_4(b)=\mathcal C_2(b)+b^2\nabla_b\mathbf1.
}
\tag{18o}
\]
After reduction, its original evaluated value is
\[
\Delta^2D_b^{[2]}F_0+b^2F_0'.
\tag{18p}
\]
For \(n\equiv2\pmod4\), the derivative \(F_0'\) vanishes on the prescribed finite boundary (18k), and the coefficient of \(b^4\) in (18p) is
\[
\boxed{\binom n2a_n^2=\frac n2a_n^2\quad\text{in }k.}
\tag{18q}
\]
No division by \(n\) has occurred. The column (18o) retains the first-derivative source term even where its selected evaluation is zero.

For a scalar normal extension \(F_0+sF_1+s^2F_2+s^3F_3+\cdots\), the companion calculation retains the \(s^4\) normal corrections with \(r\)-coefficient \(\Delta F_2'+b^2F_2\) and \(r^2\)-coefficient \(bF_3\). The center forces the needed \(F_1,F_3\) conditions, and the two generators separate these correction coefficients. No actual source insertions realizing \(F_2,F_3\), or annihilating the surviving bounded column, are supplied here. Equations (18l)–(18q) match the complete selected boundary derivative to an original-dual column; they do not manufacture the scalar normal extension whose equivariance would force its value to vanish.

## The stronger pointwise sixth-jet normalization

Modulo two,
\[
f(E_t)=\sum_i a_i t^{12(n-i)}(1+t^3)^i.
\]
Through degree six only the last summand contributes. Thus
\[
[t^3]f=n a_n,\qquad
\boxed{[t^6]f=\binom n2a_n.}
\tag{19}
\]
For \(n\equiv2\pmod4\), the first value is zero and the second is \((n/2)a_n\) modulo two. Tensoring with the first vacuum gives \((n/2)a_n^2\), a unit multiple of the required parity.

There is an explicit complete characteristic-zero column for this coefficient, but its stronger source division is not removed. Differentiate (10) five times, including all coefficients. At zero,
\[
K'''(0)=\frac2{27},\qquad
h^{(5)}(0)=-\frac{160n}{81},
\]
and the other nonzero coefficients through that order are those used in (15). Substituting (15) gives
\[
\boxed{
\left.\frac{\nabla_t^6\mathbf1}{720}\right|_0
=
\frac1{2160}\left.\nabla_t^5\omega\right|_0
+\frac{1-4n}{972}\left.\nabla_t^2\omega\right|_0
+\frac{2n(4n-1)}{729}\mathbf1.
}
\tag{20}
\]
The denominators have two-parts sixteen and four, respectively. In particular, (20) is not assigned to \(L_e\) merely from (2). The top-weight term is
\[
\frac{L_{-2}^6\mathbf1}{16\cdot5\cdot3^8}.
\tag{21}
\]
A compensated original-dual column or an actual source relation permitting this stronger pointwise division remains to be supplied. No failure of every such compensation is claimed. The achieved family column (18o) matches the geometric degree-six test without requiring this stronger pointwise state.

There is an explicit finite original-dual test for the uncorrected column. Its only weight-twelve component is (21), so for every \(s\in S_{12}\),
\[
B(\mathcal H_6,s)
=\frac{(L_2^6s)_{\rm vac}}{16\cdot5\cdot3^8}.
\tag{21a}
\]
Thus original-dual membership requires \((L_2^6S_{12})_{\rm vac}\subset16R\), in addition to the tests in the lower grades. The established inclusion \(L_e\subset S^\#\) does not supply this stronger condition. A genuine evaluated-kernel correction may change the representative, but its own full source and endpoint contribution would have to be retained. Scalar integrality of \([t^6]f\) alone does not establish (21a).

Composing the third ordinary Hasse coefficient with itself would yield
\[
\binom63\,\mathcal H_6=20\,\mathcal H_6.
\tag{22}
\]
The factor four in twenty is exactly why the third column does not recover the sixth one at two. This is a precision issue in the actual operator normalization, not a license to divide a known scalar equality by four.

## The half-rotation comparison

The accepted original chain operation
\[
\mathsf R=1+2\nabla_{\rm raw}\pmod4
\]
exists for every \(n\), with its actual coefficient substitution \(q\mapsto-q\). Only for odd \(n\) is
\(2\nabla_{\rm raw}-n=-n\mathsf R\) an invertible symmetrizer.

The selected cone map \(\mu_2:M_D\to S\) uses \(D\) even through \(2M_D\subset S\). It cannot be imported into the unresolved branch \(n\equiv2\pmod4,\ D\) odd. The exact source relation
\[
[\nabla_{\rm raw}\omega]
=[C_2]+(1-4S_1)[\omega]
-4n(S_3-S_1)[\mathbf1]
\]
remains valid there, with its integral global-current primitive, but does not provide the degree-six division in (20). Its original scalar phase, endpoints, and physical precision are distinct from the characteristic-two geometric boundary coefficients.

The construction therefore supplies actual original-source columns for both active dyadic geometric coefficients: the odd-\(n\) first displacement and the \(n\equiv2\pmod4\) second Hasse family displacement. The stronger pointwise sixth-jet normalization remains separate. What is still missing is a complete evaluated separating extension with the original dual, normal coefficients, and node contacts. No parity theorem for \(D\), and no vanishing of the selected cap or \(nf^2\nu\), is claimed.
