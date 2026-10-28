# A scalar evaluator at the separating node

Twelfth-batch research, 2026-10-28. There is an actual vacuum-character-balanced nodal boundary evaluator, obtained from the universal transition bimodule and the two original elliptic traces. On the transported boundary current complex, the original divided stress gives an explicit invariant cycle extending the image of the nodal vacuum. This is a weaker source construction than a strong identity.

The scalar extension is still obstructed. Its new dual correction retains a specific coefficient kernel and a physical Tor class with a nonzero original trace. The companion [nodal contraction](nodal-trace-contraction.md) also shows that replacing the mixed stress projector by an integral primal transition cannot reproduce its scalar, even when the selected divisibility holds. No integral scalar Hodge evaluator is constructed here. New derivations await independent review.

## The original nodal boundary evaluator

Let \(W\) be an actual cofinite residual quotient of the accepted seed, with all original low grades retained. Work over the characteristic-three field \(k\), and put
\[
B_0=k[\alpha]/(\alpha^3),\qquad
A_{\mathrm{geom}}=B_0[z]/(z^3).
\tag{1}
\]

The curve, original node coordinates and Hodge frame are those of [the actual separating current source](separating-current-jet.md). The full original invariant form is denoted by \(B\), to distinguish it from the boundary coefficient ring \(B_0\). The original vacuum remains \(\mathbf1\), with \(B(\mathbf1,\mathbf1)=1\).

Write \(\chi_0:A_0(W)\to k\) for the actual action on \(W_0=k\mathbf1\), and let \(\theta\) be the original opposite-mode anti-involution. Vacuum adjunction gives
\[
\chi_0(\theta(a))=\chi_0(a).
\tag{2}
\]
This only uses the normalized vacuum form, not a perfect form on \(W\).

The universal nodal transition bimodule has components
\[
\mathfrak A_{d,-e}(W)
=A_{d,0}(W)\otimes_{A_0(W)}A_{0,e}(W).
\]
There is a canonical map
\[
\boxed{
\Psi:\mathfrak A(W)\longrightarrow W\otimes_k W,
\qquad
x\otimes y\longmapsto x\mathbf1\otimes\theta(y)\mathbf1.
}
\tag{3}
\]

It is well defined on the Zhu bimodule quotients because the discarded negative-degree factors kill the vacuum after the corresponding opposite transport. Its balance over \(A_0(W)\) is explicit:
\[
xa\mathbf1\otimes\theta(y)\mathbf1
=\chi_0(a)x\mathbf1\otimes\theta(y)\mathbf1
=x\mathbf1\otimes\theta(y)\theta(a)\mathbf1.
\tag{4}
\]
The two node actions are the original left action and the opposite right action. Thus (3) is a map of the two marked module sources, with their original orientations.

Apply the actual nodal factorization map through \(\mathfrak A(W)\), and then (3). On the disconnected normalization, compose with the two original elliptic Hodge evaluators. They descend through the central ideal because its original torus evaluator vanishes; their vacuum values are the reductions of the original character sections, not characters of \(W\). This constructs a genuine nodal scalar map
\[
\boxed{
\epsilon_0:\mathsf C_{\mathrm{node}}
\longrightarrow
\lambda_L^{12n}\otimes\lambda_R^{12n},
\qquad
[\mathbf1]\longmapsto\bar f_V\boxtimes\bar f_V.
}
\tag{5}
\]

Here the displayed map is induced on the actual nodal zeroth coinvariant source; the corresponding full current complexes retain their coefficient and change-of-rings corrections. No identification of higher derived homology is asserted. The relevant nodal factorization and its distinction from strong-identity smoothing are recorded in [the preceding global comparison](global-selected-cap-comparison.md#nodal-factorization-and-the-strong-identity-obstruction).

The left functional in (5) is the complete unmarked one-point covector on the fixed CM elliptic component. The right functional is the original one-point covector on the deformed component. In the standard good coordinates these are
\[
\lambda_L(u)=\sigma_{E_\beta}(u),
\qquad
\lambda_R(u)=\sigma_{E_t}(u).
\tag{6}
\]
No independent operator is inserted into the left trace. Thus actual current-descendant channels annihilated by that complete covector may be removed before their original Gram contraction. Pure stress/vacuum endpoints are not such channels and remain.

The map (5) is a boundary construction. It does not insert a strong identity, produce a smoothing operator, or replace an original functional-dual propagator by the quotient dual.

## Actual transport of the boundary current complex

Let \(\mathsf C_{\partial}\) be the external product of the two actual elliptic current complexes over \(B_0\). Retain the original elliptic Ward connection \(\nabla_\alpha\) on the right factor, including its coefficient differentiation and every current return. It commutes with the chain differential and obeys the Leibniz rule for \(\partial_\alpha\). Since \(\partial_\alpha(\alpha^3)=0\), it is defined on (1).

The [actual boundary transport](equivariant-separating-current.md#an-actual-boundary-transport-and-its-mismatch) is
\[
T=1+z^2\nabla_\alpha.
\tag{7}
\]
It is a semilinear chain automorphism for
\[
g(\alpha)=\alpha+z^2,\qquad g(z)=z,
\tag{8}
\]
and \(T^3=1\). If \(G_0\) is the actual wild CM action on the fixed left factor, the transported action is
\[
G=G_0T,
\tag{9}
\]
with \(G_0\) commuting with the right Ward connection.

Put \(v=v_L\otimes v_R\), where each \(v_i\) is the original vacuum cycle. The original evaluator is trace-compatible with this transport, and
\[
(G-1)v=z^2v_L\otimes\nabla_\alpha v_R.
\tag{10}
\]
Its scalar value is \(z^2\partial_\alpha F_0\), where
\[
F_0=a^2(1+n\alpha^2),\qquad a=P_V(0).
\]

For pure \(T\), every normal correction \(r\in z\mathsf C_\partial\) satisfies \((T-1)r=0\). With \(G_0\) included, the possible change is instead \((G_0-1)r\). The complete original left evaluator annihilates this latter difference. Thus normal corrections within the original transported primal source do not change the evaluated defect in (10). This is semilinear trace equivariance, not cyclicity in a crossed-product algebra with a falsely central coefficient ring.

## An invariant cycle from the original divided stress

The actual bounded module
\[
L_e=S+\frac1{12}I_\omega\subset S^\#\cap\frac1{12}S,
\qquad e=\frac{\omega}{12},
\tag{11}
\]
has the full integral coordinate action. On the characteristic-three CM curve, use the generator \(x\mapsto x+1\). In the node coordinate \(r=-x^{-1/2}\),
\[
r\longmapsto r-\frac12r^3+\cdots
=r+r^3+\cdots\quad\text{in characteristic three}.
\]
The original stress transformation law therefore gives
\[
\boxed{(G_0-1)e=n\mathbf1.}
\tag{12}
\]
Replacing the geometric generator by its inverse reverses the corresponding coordinate and Ward signs together.

Assume \(n\) is a local unit. Extend the first coefficient module from the primal source to the intrinsic reduction of \(L_e\), with its original current complex. Then
\[
\boxed{
w=v_L\otimes v_R-\frac{z^2}{n}
e_L\otimes\nabla_\alpha v_R
}
\tag{13}
\]
is an actual cycle and is exactly \(G\)-invariant.

Indeed, (10) gives the defect of the first term. Acting on the second term uses \(G_0e=e+n\mathbf1\); any further right Ward term is multiplied by \(z^4=0\). Its additional term is precisely
\[
z^2v_L\otimes\nabla_\alpha v_R,
\]
which cancels (10). The chain assertion follows from the actual Ward connection and the fact that both displayed degree-zero coefficient states are cycles.

This is a concrete partial source lift using an original physical dual state. At \(z=0\), it reduces to the image of the original nodal vacuum in the extended coefficient complex. It does not identify that image with the whole original boundary source: the map from the primal coefficient complex has a retained kernel.

The actual Ward column at the CM point is \(\nabla_\alpha v_R=-\omega\). Consequently the new coefficient is itself an original sewing tensor:
\[
\boxed{
[z^2]w\big|_{\alpha=0}
=\frac1n e\otimes\omega
=\frac{\omega\otimes\omega}{12n}.
}
\tag{13a}
\]
This is the mixed stress summand of the original propagator, with the two orientations retained. Applying both original critical trace rows gives \(nD^2/12\). Its corresponding generic operator on \(S_n\otimes S_n\) is \((n/12)I\), which is not an integral endomorphism when \(n\) is a local unit at three, regardless of whether its trace is integral. Thus (13) is not a scalar correction invented independently of the physical coevaluation, and ordinary integral matrix trace does not settle its evaluation.

Nor is (13) identified with the invariant primal vacuum of the actual four-mark genus-two family. Constructing a smoothing/current comparison which carries the latter to (13), with every normal-jet and coefficient kernel retained, is still necessary.

## The scalar extension problem on the added column

Let
\[
\gamma=z^2 e_L\otimes\nabla_\alpha v_R.
\]
Equation (12) gives the exact source relation
\[
(G-1)\gamma
=nz^2v_L\otimes\nabla_\alpha v_R.
\tag{14}
\]

A scalar \(A_{\mathrm{geom}}\)-linear extension of (5) would send \(\gamma\) into \(z^2A_{\mathrm{geom}}\). The geometric action (8) is the identity on this ideal. Therefore equivariance of such an extension requires its original scalar value on the right side of (14) to vanish:
\[
n z^2\partial_\alpha F_0=0.
\tag{15}
\]
Thus the exact invariant cycle (13) does not automatically give an equivariant scalar evaluator. Its original dual correction carries the extension obstruction.

The missing implication is specifically integrality and trace compatibility on this added physical column. Assigning it an arbitrary scalar chosen to cancel the vacuum defect does not satisfy (14). The original relative evaluator is available, but its scalar target retains a Bockstein rather than an integral Hodge value.

## The coefficient kernel that must remain

There is an independent source-level way to see the obstruction. Set
\[
A_{\mathrm{Vir}}=L_{-2}^2\mathbf1.
\]
Because \(A_{\mathrm{Vir}}=\omega_{-1}\omega\),
\[
\frac{A_{\mathrm{Vir}}}{3}=4\,\omega_{-1}e\in L_e.
\]
Consequently
\[
A_{\mathrm{Vir}}\in
\ker\bigl(S/3S\longrightarrow L_e/3L_e\bigr).
\tag{16}
\]

The complete original CM evaluator has
\[
\epsilon_{\mathrm{CM}}(A_{\mathrm{Vir}})=-na,
\qquad
\epsilon_{\mathrm{CM}}(\mathbf1)=a
\quad\text{in }k.
\tag{17}
\]
Hence its original two-component value on the retained kernel is
\[
\boxed{
(\epsilon_L\otimes\epsilon_R)
(A_{\mathrm{Vir}}\otimes\mathbf1)=-na^2.
}
\tag{18}
\]

Thus the original primal boundary evaluator need not factor through the ordinary image of the extended coefficient source. Deleting the kernel in (16) would delete exactly a physical trace condition relevant to the target. The cofinite central tail begins above this weight and does not remove it.

The [aggregate interlayer construction](aggregate-interlayer-evaluator.md#the-coefficient-tor-class-that-ordinary-reduction-loses) gives its original mixed-dual precursor already inside the full-coordinate bounded module \(E_e=L_e/S\):
\[
\eta_\omega=[\omega/3]\in E_e[3]
=\operatorname{Tor}_1^R(E_e,R/3R)
\]
maps under the actual coefficient boundary to
\[
\eta_\omega\longmapsto\omega\pmod{3S}.
\tag{19}
\]
Here \(\omega/3=4e\) and \(A_{\mathrm{Vir}}/3=4\omega_{-1}e\). This Tor class injects into the corresponding class for \(Q/S\), but no full positive-coordinate action on all of \(Q=S^\#\) is needed. The ordinary reduction of the mixed propagator loses this class. The actual negative-modulus/plumbing comparison and elliptic connection retain its return
\[
+[\,\mathbf1\otimes A_{\mathrm{Vir}}/3\,].
\tag{20}
\]
Applying the original relative trace and multiplying its scalar by three gives \(-na^2=2na^2\) in characteristic three, as proved in [the coordinate return](separating-coordinate-return.md).

Equations (16)–(20) locate an additional physical state relation that would suffice: the actual smoothing comparison must make this selected coefficient-kernel/Tor return trace-null, with its full current and Hodge corrections. Neither a whole-source strong identity nor an underived quotient can supply that relation. A generic holomorphic witness with its nonunit clearing factor does not yet make (20) a boundary.

The Tor degree in (19) is a coefficient-resolution degree. It is not silently identified with the original elliptic \(H_1\) mark; both original elliptic degrees and the reflection center \(2n\) remain.

## Why an integral primal transition is not a scalar substitute

The companion [nodal trace contraction](nodal-trace-contraction.md) tests a weaker replacement than an operator strong identity. On the local-unit-\(n\) branch,
\[
S_2=R\omega\oplus\ker B(e,-),
\qquad
p_\omega=\omega\otimes\frac e n,
\qquad
12n\,p_\omega=\omega\otimes\omega.
\tag{21}
\]
This is the literal stress summand of the original mixed coevaluation.

For two supplied observations supported on the stress line, with values \(b_0,b_1\) on \(\omega\), the original scalar image of integral primal transitions is exactly
\[
b_0b_1R,
\]
while the mixed projector has value
\[
\frac{b_0b_1}{12n}.
\tag{22}
\]
Thus matching only this scalar still does not allow replacement of the physical propagator by a primal transition.

The [actual good-coordinate cap jet](separating-critical-cap-jet.md) supplies
\[
b_0=4n\beta F,\qquad
b_1=n(1-6n)F,\qquad F=16^n a,\qquad \beta^2=-3.
\]
The first covector is the complete unmarked CM trace, and the second is the first deformation derivative. Current covectors vanish, and the weight-two primary one-point forms have a \(c_4^2\) factor, so these two observations really are stress-supported. Equation (22) gives
\[
\boxed{
\text{primal scalar image}=\beta F^2R,\qquad
\text{physical value}=-\frac{n(1-6n)F^2}{\beta}.
}
\tag{23}
\]
For nonzero \(F\), the second value is not in the first ideal, even when it is integral in \(R\). This rules out the specified primal-transition replacement. It does not rule out the complete scalar evaluator, which can retain genuine dual, Hodge and current-contact terms.

## Fixed geometric normalization and the remaining implication

The [finite separating mixed functional](separating-mixed-functional.md) now computes the original cap with its actual plumbing and Hodge corrections. It is a genuine relative evaluator, with the original norm \(12n\), rather than a rational scalar guessed from the overlap. On the corrected rank-eight mixed-characteristic base, its relative class agrees with
\[
j=-\frac{4n(1-24n)a^2}{\beta}
=16\beta(1-24n)\frac{na^2}{12}.
\tag{24}
\]

The factor \(\beta\) is retained. Multiplication by it loses information for arbitrary arithmetic coefficient marks. For the actual integer \(a\), integrality of (24) is equivalent to the required ternary square condition. Also
\[
De-ae=\frac{D-a}{12}\omega\in S
\]
because \(D-a\in24\mathbb Z\), so the two marks have the same original relative cap class by the actual primal/dual pairing.

## The actual CM and derivative cap line

The two trace-derived insertions have different natural coefficient modules. The exact \(r\)-coordinate calculation makes the left CM mark a unit times \(\beta a e\), and the first right elliptic derivative a unit times \(a e\), when \(n\) is a local unit. Thus use the actual modules

\[
M_L=S+\beta aL_e,\qquad
M_R=S+aL_e.
\tag{25}
\]

Their original physical cap has the exact fractional image

\[
\boxed{
J_{\mathrm{CM},\partial}
=B(M_L,M_R)
=R+\frac{\beta n a^2}{12}R
=R+\frac{a^2}{\beta}R.
}
\tag{26}
\]

The upper bound follows from \(B(S,L_e)\subset R\) and \(12B(L_e,L_e)\subset R\). The vacuum pair gives one, and the two displayed stress marks give \(\beta n a^2/12\); \(n\) is a unit, so the bounds coincide. These modules come from the actual CM and derivative observations, not a rescaling of the vacuum or a replacement of the physical dual.

For their actual opposite-coordinate sphere coinvariant \(H_{\mathrm{CM},\partial}\), the original cap identifies the torsion-free quotient with (26), by the same normalized generic cap argument as for the earlier two-marked source. Its vacuum is primitive precisely when the geometric fraction in (24) is integral. This identifies the new one-\(\beta\) lattice with a physical cap line while retaining the two distinct marks.

The integral current relation retains extra information. Write
\[
v=[\mathbf1\otimes\mathbf1],\qquad
t=[\beta a e\otimes a e].
\]
The original stress Ward identity gives
\[
\boxed{12t=\beta n a^2v.}
\tag{27}
\]
Since \(12=-4\beta^2\), it follows only that
\[
\boxed{
\beta\bigl(-4\beta t-na^2v\bigr)=0.
}
\tag{28}
\]
Cancelling \(\beta\) is valid in the torsion-free cap image, but not automatically in the full sphere/current source. The possible \(\beta\)-torsion class in (28) must remain in the smoothing comparison.

## The remaining scalar relation

The exact invariant cycle (13) is the new positive source construction. The original trace must still extend across its specific dual correction and the kernel (16), compatibly with the genuine genus-two current deformation. The actual relative functional (24), the nodal boundary map (5), and trace-compatible boundary transport do not establish that integrality. No scalar Hodge evaluator on \(k[\alpha,z]/(\alpha^3,z^3)\) with the required boundary has yet been constructed.
