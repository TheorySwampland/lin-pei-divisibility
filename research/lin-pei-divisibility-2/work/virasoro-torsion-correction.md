# Simultaneous Virasoro torsion correction

Research date: 2026-10-23. The Virasoro restriction of the original-row correction problem now has an explicit simultaneous system for all pole orders and all sewing coefficients. The isolated stress correction does not satisfy this system without further terms. A natural highest-weight trace fails descent already at sewing degree one. The first apparent restricted-center obstruction in the ordinary PBW vacuum module is absent in the accepted coordinate hull, because its negative coordinate distributions supply the needed division by three. No complete correction or finite incompatibility in the actual module has been established.

The [entry](../ENTRY.md) was reread in full from this research unit. The accepted inputs are the [original-row module](original-row-invariant.md), [isolated stress restriction](torsion-stress-restriction.md), [normalized trace descent](normalized-trace-descent.md), and the full coordinate action of the inherited [genus-zero coordinate hull](../../lin-pei-divisibility/work/genus-zero-coordinate-hull.md). The latter includes every supplied negative coordinate distribution, not merely divided translations or positive Möbius operations.

The subsequent [Frobenius conformal quotient](saturated-virasoro-invariant.md) identifies the actual quotient \(A/I\), after reindexing, as a conformal vertex algebra of central charge \(8n\), with conformal vector \(L_{-2}^3\mathbf1/6\). Its full field identification uses descended coordinate covariance. The [Heisenberg block test](heisenberg-frobenius-obstruction.md) excludes another generic auxiliary trace by an exact order-three defect, while the intrinsic \(H_I\)-valued lifting problem remains open.

## The coefficient module

Work above three with \(3\nmid n\), assume \(V_2=F\omega\), and retain

\[
\kappa=12n,
\qquad \nu=n/12,
\qquad A\subseteq L=L^\#\subseteq U=A^\#,
\qquad I=A\cap\nu^{-1}U.
\tag{1}
\]

The desired invariant has the form

\[
s(Q)=v_\nu-h(Q),
\qquad v_\nu=\nu\mathbf1+A,
\qquad h(Q)\in\widehat H_I[[Q]],
\quad H_I=(\nu I+L)/A.
\tag{2}
\]

The stress label belongs to \(I\), since \(\nu B(\omega,\omega)=n^2\) is integral. Thus all global Virasoro currents are among the allowed original-row operators. Conformal weight zero of \(h\) vanishes, but its constant sewing coefficient \(h_0\) need not vanish.

There is a useful sufficient smaller coefficient module

\[
K=\nu I/A\subseteq H_I,
\qquad 3K=0.
\tag{3}
\]

Indeed, \(3A\subseteq I\) and \(3\nu=n/4\) is a unit of \(S\), so \(A\subseteq\nu I\). Multiplication by \(\nu\) identifies \(A/3A\) with \(\nu A/A\), carrying \(I/3A\) to \(K\). An invariant lift constructed in this characteristic-three module would solve the Virasoro restriction in \(H_I\). Failure in this smaller module would not by itself exclude a correction using \(L/A\).

## The complete nodal system

Put \(u=z-1\) at the retained mark. A stress current with coefficient \(v(u)\) acts by

\[
\rho(v)=\operatorname{Res}_{u=0}v(u)Y(\omega,u)\,du.
\]

Since \(\omega_j=L_{j-1}\) and \(L_j^\dagger=L_{-j}\), a monomial \(u^j\) has adjoint operator \(L_{1-j}\).

At \(Q=0\), a vector field regular at the two branches of the node, with its only allowed pole at the retained mark, has the form

\[
v(u)=a u+b+\sum_{k\ge1}c_ku^{-k},
\tag{4}
\]

with finite principal part. Vanishing at the node \(u=-1\), and matching the two logarithmic coefficients there and at infinity, give respectively

\[
b=a-\sum_{k\ge1}(-1)^kc_k,
\qquad
\sum_{k\ge1}k(-1)^kc_k=0.
\tag{5}
\]

The coefficient of \(c_1\) in the second equation is a unit. Consequently the full adjoint nodal current module has the integral basis

\[
\boxed{
H=L_0+L_1,
\qquad
T_k=L_{k+1}+k(-1)^kL_2+(k-1)(-1)^kL_1,
\quad k\ge2.
}
\tag{6}
\]

Every operator in (6) kills \(v_\nu\). Thus a simultaneous correction must satisfy

\[
\boxed{Hh_0=0,\qquad T_kh_0=0\quad(k\ge2).}
\tag{7}
\]

In particular, if \(h_{r,b}\) denotes conformal weight \(b\) of sewing coefficient \(h_r\), the holomorphic vector field gives the necessary recurrence at every sewing order

\[
\boxed{L_1h_{r,b+1}+b h_{r,b}=0.}
\tag{8}
\]

This componentwise formula is valid in the product completion. Conjugating the whole completion by \(e^{L_1}\) is not automatic: a fixed low output weight could receive infinitely many higher input weights. Such conjugation may be used on finite conformal support, where the sum is finite.

The previous isolated correction \(\nu\omega/2\) fails (8), since \(H(\nu\omega/2)=\nu\omega\ne0\). The finite repair

\[
h_0'=\nu\left(\frac{\omega}{2}+\frac{T\omega}{8}\right)
\tag{9}
\]

satisfies \(Hh_0'=0\) modulo \(A\), because \(L_1T\omega=4\omega\) and \(3\nu\) is integral. But \(T_2=L_3+2L_2+L_1\) sends its weight-three term to \(\nu\omega/2\) in weight two. Thus (9) already fails the next nodal equation. Higher conformal weights can contribute to that same equation, so this failure is not a nonexistence proof.

## The full Tate recursion

Define integral Tate functions

\[
x(z,Q)=\frac{z}{(1-z)^2}
+\sum_{r\ge1}\frac{rQ^r}{1-Q^r}
\left(z^r+z^{-r}-2\right),
\qquad
y=\frac{D_zx-x}{2},
\quad D_z=z\partial_z.
\tag{10}
\]

Above three, division by two is permitted. The affine Tate curve has the usual equation \(y^2+xy=x^3+a_4x+a_6\). Functions regular away from the retained identity have the \(S[[Q]]\)-basis

\[
1,\quad x^a\ (a\ge1),\quad x^ay\ (a\ge0).
\tag{11}
\]

Multiplying these functions by the global vector field \(z\partial_z\) gives all stress currents. Their coefficient in the field convention is \(zf(z,Q)\). The linear transition \(z\mapsto Qz\) has zero Schwarzian, so this is the same stress-current trivialization as the accepted periodized construction.

For a basis function \(f\), write

\[
R_f(Q)=\rho(zf)^\dagger=\sum_{j\ge0}Q^jR_{f,j}.
\tag{12}
\]

Then simultaneous invariance is precisely the all-pole, all-order recursion

\[
\boxed{
R_{f,0}h_r
=R_{f,r}v_\nu-
\sum_{j=1}^rR_{f,j}h_{r-j}
\quad\text{for every }f\text{ in (11) and }r\ge0.
}
\tag{13}
\]

The expansions in (10) determine each operator coefficient integrally. A fixed conformal output and sewing coefficient involves finitely many terms; pole order bounds the positive adjoint modes.

For the first two nonconstant functions,

\[
\begin{aligned}
R_{x,0}&=L_3+2L_2+L_1=T_2,&
R_{x,1}&=L_{-1}=T,\\
R_{y,0}&=-(L_4+3L_3+3L_2+L_1),&
R_{y,1}&=L_0.
\end{aligned}
\tag{14}
\]

Indeed, their first sewing coefficients are \([Q](zx)=(z-1)^2\) and \([Q](zy)=z-1\). Hence the first nonconstant sewing equations are

\[
T_2h_1=-Th_0,
\qquad
-(L_4+3L_3+3L_2+L_1)h_1=-L_0h_0,
\tag{15}
\]

together with (8) and the remaining functions in (11). The first inhomogeneous source is visible at the next order:

\[
[Q^2](zy)=z^3-3z^{-1}+3z-1
\equiv(z-1)^3\pmod3.
\tag{16}
\]

Thus \(R_{y,2}\equiv L_{-2}\pmod3\), and

\[
\boxed{R_{y,2}v_\nu=\nu\omega\pmod A.}
\tag{17}
\]

Reduction of operators modulo three is valid on the smaller module (3). On all of \(H_I\), the coefficients divisible by three must be retained when they act on the \(L/A\) part. Formula (17) itself is valid because \(v_\nu\) is killed by three.

## Why the first PBW obstruction is absent

There is a genuine incompatibility in a stronger, unsuitable replacement of the coefficient module. Let \(M_{\mathrm{PBW}}\) be the ordinary universal Virasoro vacuum module in characteristic three, with central charge zero. Its restricted central operators are

\[
Z_m=L_m^3-\delta_{3\mid m}L_{3m}.
\tag{18}
\]

The formula follows from the restricted power of the vector field \(-u^{m+1}\partial_u\); the Virasoro central terms vanish in this characteristic. The restricted-center map is additive and Frobenius semilinear. For an adjoint current \(R=\sum_m a_m(Q)L_m\), its restricted-center operator is therefore \(\sum_m a_m(Q)^3Z_m\).

For the selected current \(J_2(\omega)\), the constant adjoint coefficient contains only positive modes, while

\[
[Q^2]\rho(J_2(\omega))^\dagger
=\sum_{j\ge0}(-1)^jL_{1-j}.
\tag{19}
\]

In \(M_{\mathrm{PBW}}\), the operators \(Z_m\) for \(m\ge0\), and also \(Z_{-1}\), kill the vacuum and hence the entire cyclic module. The first remaining central creation term has sewing degree six. Its lowest conformal weight is six, with state

\[
-L_{-2}^3\mathbf1.
\tag{20}
\]

It is nonzero by PBW. On any product-completed vector with vacuum coefficient one, the sewing-degree-six, conformal-weight-six coefficient of this central action is still exactly (20). Positive-weight input cannot affect that coefficient. Thus the ordinary PBW module has no simultaneous invariant with that vacuum coefficient: invariance under a global current and its restricted-cube global vector field would annihilate their restricted-center difference.

This is not an obstruction for the supplied VOA model. Its coordinate hull has the negative integral flow

\[
g_t(z)=z\left(1+2tz^{-2}\right)^{1/2},
\tag{21}
\]

whose coefficients lie in \(\mathbb Z[1/2]\). Its coordinate action is \(\exp(\pm tL_{-2})\); the negative one-parameter subgroup has no central commutator term. Coefficient extraction gives

\[
\boxed{\frac{L_{-2}^3}{6}A\subseteq A,
\qquad L_{-2}^3A\subseteq3A.}
\tag{22}
\]

Thus (20) is already zero in \(A/3A\). More generally, the positive coordinate action and negative distributions enforce the restricted Lie relations \(Z_m=0\) on \(A/3A\). For \(m\ne0\), grading excludes a central scalar in this individual restricted power; for \(m=0\), integral conformal weights give \(L_0^3-L_0=0\). Hence all the restricted-center expressions just used vanish in the actual reduction. Replacing the accepted coordinate hull by the smaller PBW lattice would discard precisely the divided operations needed here.

This removes an apparent finite incompatibility; it does not integrate the complete recursion (13), nor does it prove a vanishing theorem for \(H_I\).

## The suggested highest-weight trace

A generic Virasoro Verma module of highest weight \(\lambda=-6n=-\kappa/2\) gives a characteristic-zero stress block with the desired initial weight-two correction. Its unshifted relative character is

\[
f_\lambda(Q)=\prod_{m\ge1}(1-Q^m)^{-1}.
\]

The normalized stress expectation is

\[
\operatorname{pr}_2\psi_\lambda(Q)
=\frac{\lambda+D\log f_\lambda(Q)}{\kappa}\omega
=\left(-\frac12+
\frac1\kappa\sum_{r\ge1}\sigma_1(r)Q^r\right)\omega.
\tag{23}
\]

Consequently \(\nu(\mathbf1-\psi_\lambda)\) has constant weight-two coefficient \(\nu\omega/2\), but its sewing-degree-one coefficient is

\[
-\frac{\nu}{\kappa}\omega.
\tag{24}
\]

The actual conformal-line correction lattice is \(H_{I,2}=\nu S\omega/S\omega\). Since \(\kappa\) has positive three-adic valuation, (24) lies outside it. Thus this auxiliary trace fails descent one sewing degree earlier than the normalized target trace. Scalar renormalization preserving the torsion vacuum does not repair (24): its extra constant scalar is integral, while the leading coefficient \(\nu/\kappa\) has strictly larger denominator; the variation of the constant expectation \(-\omega/2\) contributes only an integral term.

Other torsion corrections or combinations of auxiliary blocks remain possible. Formula (23) excludes this specific proposed construction, not the simultaneous Virasoro correction problem.

## Remaining implication

The full restriction now has the concrete system (13), including its nodal kernel (7), first sewing relations (15), and inhomogeneous source (17). The first natural PBW obstruction is automatically removed by the already available coordinate action. No additional coordinate-stability premise is needed for that removal.

An existence proof must solve the simultaneous system in the actual coefficient module, with its full integral lattice and the possible \(L/A\) contribution retained. A nonexistence proof must detect a class surviving those divided coordinate relations. Even a Virasoro solution would still have to extend to all \(I\)-labelled currents and control the selected critical nonvacuum pairing; neither implication is established here.
