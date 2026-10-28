# The original binary physical cap

The binary physical cap is visible on the mixed-characteristic order containing the complete lifted CM orbit. Its \(a^2b^2\) coefficient is the original trace norm \(nP_V(0)^2/12\), up to an explicit integral correction. The order must be retained: evaluating separately on its CM branches hides the order-four conductor which distinguishes odd \(n\) from \(n\equiv2\pmod4\).

This thirteenth-batch author derivation uses the actual binary family and its original Hodge frame. The [entry](../ENTRY.md) was reread in full. The ternary comparison is an accepted input and is not reviewed. No perfect seed, quotient propagator, full genus-two integrality, or division by \(n\) is assumed. A complete off-boundary coordinate/Hodge comparison is not supplied by a parity calculation.

## Actual mixed-characteristic boundary

Use the integral elliptic family
\[
E_t:\quad y^2+txy+y=x^3,\qquad
\eta_t=\frac{dx}{2y+tx+1},\qquad q=-x/y.
\]
Its original invariants are
\[
c_4=t^4-24t,\qquad
c_6=-t^6+36t^3-216,\qquad
\Delta_t=t^3-27.
\tag{1}
\]
The geometric \(c_6\) sign is retained.

The integral binary genus-two equation has the actual node
\[
uv=s,\qquad
Q^2+(bv-1)Q+auQ^2+u^3Q^3+v^3=0,\qquad Q\equiv1.
\tag{2}
\]
Its derivative in \(Q\) is a unit at the origin. On the boundary the two pointed components are \(E_a,E_b\), with invariant differentials \(\eta_a,\eta_b\). The Hodge basis \(dx/(2y+h),\,sx\,dx/(2y+h)\) specializes to these original frames without a factor of two.

The original left parameter is \(q_1=-u\). After the actual differential-preserving translation of the right attachment to its elliptic origin, its standard parameter is \(q_2=v\). Thus the leading original plumbing parameter is \(\epsilon=-s\). Higher component-modulus and plumbing changes must still be included in a scalar normal-jet comparison.

The actual mixed-characteristic CM order is
\[
\boxed{\mathcal O_{\mathrm{CM}}=R[a]/(a^4-24a).}
\tag{3}
\]
It contains the lifted orbit of the supersingular point. Here \(c_4(E_a)=0\) exactly and \(\Delta_a\) is a unit. This order is not replaced by its normalization or by its \(a=0\) branch.

## A cap computed with the original \(12n\) norm

Write \(a_n=P_V(0)\) and
\[
f_V=\sum_{i=0}^n a_i c_4^{3(n-i)}\Delta^i.
\]
On (3), the actual left vacuum value is
\[
f_a=a_n\Delta_a^n.
\]
Its current one-point functional is zero, and every true weight-two primary one-point form contains \(c_4^2\). Hence the full left grade-two covector is conformal:
\[
\sigma_a(\omega)=na^2f_a,\qquad
B^{-1}\sigma_{a,2}=\frac{a^2f_a}{12}\omega=a^2f_a e,
\quad e=\frac{\omega}{12}.
\tag{4}
\]
This is the partial contraction of the original mixed coevaluation, not an integral decomposition of the primal seed.

On the right component,
\[
\sigma_b(\omega)=\mathcal D f_b+nb^2f_b.
\tag{5}
\]
Consequently the original physical grade-two node coefficient is
\[
\boxed{
C_2(a,b)
=\frac{\sigma_a(\omega)\sigma_b(\omega)}{12n}
=\frac{a^2 f_a}{12}
\left(\mathcal D f_b+nb^2f_b\right).
}
\tag{6}
\]
The \(12n\) in the first expression is the original invariant norm of \(\omega\). The second expression follows over the generic field; it does not invert \(n\) in the arithmetic source.

Divide only by the specified unit discriminant factors \(\Delta_a^n\Delta_b^n\). In the right jet,
\[
[b^2]\frac{\sigma_b(\omega)}{\Delta_b^n}
=na_n+4608a_{n-1},
\]
where \(a_{n-1}=0\) if absent. Indeed the only nonterminal contribution is
\[
[b^2]\frac{c_6c_4^2}{\Delta_b}=4608=2^9\cdot9.
\]
Thus the exact finite physical coefficient is
\[
\boxed{
[a^2b^2]\left(
\frac{C_2(a,b)}{\Delta_a^n\Delta_b^n}
\right)
=\frac{na_n^2}{12}+384a_na_{n-1}.
}
\tag{7}
\]
The extraction \([a^2]\) uses the original free basis \(1,a,a^2,a^3\) of (3). It is not evaluation at one CM branch. The second term in (7) is integral, so the relative value is the original dyadic trace norm.

Let \(D=\dim V_n\). The source comparison is also literal:
\[
De-a_ne=\frac{D-a_n}{12}\omega\in S,
\qquad D-a_n\in24\mathbb Z.
\tag{8}
\]
Both marks are physical-dual, and their difference is primal. The original discriminant linking cap therefore gives
\[
\left[\frac{nD^2}{12}\right]
=\left[\frac{na_n^2}{12}\right]\in K/R.
\tag{9}
\]
No perfect Gram map is used.

## The order-four conductor is part of this source

After adjoining \(c^3=3\) and the cube roots of unity, the four CM values are \(0,2cr\), \(r^3=1\). The evaluation matrix of \(1,a,a^2,a^3\) is a unit Vandermonde matrix times
\(\operatorname{diag}(1,2,4,8)\). Thus the order (3) embeds in its integral branch product with the indicated nontrivial conductor.

In particular \(a^2/4\) is an integral tuple on all four separate branches but is not an element of \(\mathcal O_{\mathrm{CM}}\). Its class has exact order four in that quotient. Since three is a unit, the term
\[
\frac{na_n^2}{12}a^2
\]
from the actual cap detects both dyadic layers of this conductor. Looking only at separated CM values would lose this original physical descent condition.

The rank-sixty-four characteristic-two ideal \((a^2,as,b^8,s^7)\) is not simply imposed unchanged on a modulo-four lift. The actual lifted overlap has a nonzero \(2cu\,s\) term in the image of \(as\). Any finite base change which imposes those relations must retain its derived and conductor terms.

## The fixed \(E_0\) branch and the half-covector cancellation

The companion [elliptic cap calculation](binary-elliptic-cap-jet.md) computes the original point frames directly. If \(w=-1/y\), then
\[
w(1-bq-w)=q^3,\qquad
\eta_b=\frac{dq}{1-bq-2w}.
\]
At \(b=0\), the finite coordinate calculation gives
\[
\Theta_{L,1}=\Theta_{L,2}=\Theta_{L,4}=0,\qquad
\Theta_{L,3}=\frac{f_L}{2}T\omega.
\tag{10}
\]
The last covector is physical-dual; primal membership of \(T\omega/2\) is not asserted.

The actual right stress derivative is
\[
\boxed{\sigma_b(T\omega)=2b\,\sigma_b(\omega)+24n f_b.}
\tag{11}
\]
It also has an original outgoing-current representative on the bounded input \(\omega/2=6e\):
\[
\frac12T\omega-b\omega-12n\mathbf1.
\]
Its evaluator is zero. This retains the scalar vacuum endpoint.

Using \(B(T\omega,T\omega)=48n\), the complete raw coefficients through node degree four on this fixed branch are
\[
C_1=C_2=C_4=0,\qquad
\boxed{C_3=f_L\left(b\,\sigma_b(\omega)+12n f_b\right)\in R[[b]].}
\tag{12}
\]
Thus the apparent half in (10) cancels in the actual mixed contraction. Equation (12) does not replace the whole CM order (3), and it does not identify a node-degree-four coefficient with a second family Hasse coefficient.

## First lifted quaternion cap

The [actual mixed-characteristic overlap](binary-lifted-overlap.md) gives a direct physical comparison at the first normal order. Choose \(c^3=3\), \(\zeta^2+\zeta+1=0\), and \(\theta=1+2\zeta\), so \(\theta^2=-3\). For \(r^3=1\), the boundary map
\[
x_{\rm old}=-cx-r,\qquad
y_{\rm old}=\theta y+c\theta r^2x+\zeta
\]
takes the new component \(E_{a_r}\), \(a_r=2cr^2\), to the original \(E_0\). Substitution gives the original equation multiplied by the unit \(-3\).

Its normal and Hodge factors at the boundary are
\[
s'=u s+O(s^2),\qquad
u=-\theta/c,\quad u^2=-c,\qquad
M^{12n}=9^{-n},\qquad
f_{a_r}=9^{-n}f_0.
\]
The new left grade-two physical covector is
\[
\frac{a_r^2f_{a_r}}{12}\omega
=\frac{c^2r}{3}f_{a_r}\omega.
\]
Transporting its node factor and its Hodge normalization back together gives
\[
\boxed{
u^2M^{-12n}\frac{a_r^2f_{a_r}}{12}
=-r f_0.
}
\tag{12a}
\]
Thus this actual moved-CM cap contributes
\(-r s^2f_0\,\sigma_b(\omega)\) at the first normal order. Modulo two this is exactly the original primal boundary-displacement column
\(r s^2(\mathbf1\otimes\omega)\).
The comparison uses the original \(12n\) pairing, the lifted CM orbit, and both coordinate/Hodge factors; it does not infer the column from matching parity values.

The fixed \(a=0\) cap alone is zero in degree two, as (12) states. Equation (12a) explains why that fixed branch cannot replace the full overlap source. Higher component shifts and normal corrections remain in the degree-four and degree-six comparison.

## An actual integral first normal source

The central overlap supplies a further physical comparison in the original Hodge frame. Its [moving first normal coefficient](binary-lifted-overlap.md#the-central-first-normal-coefficient) is
\[
F_1(a,b)
=-\frac{ab}{9}(a\partial_a+b\partial_b)F_0(a,b)
+\frac{8nab}{3}F_0(a,b),
\qquad F_0=f_af_b.
\tag{12b}
\]
This uses the actual characteristic-zero vacuum section to cancel the factor two in the central equivariance equation. The resulting operator has only dyadic-unit denominators, so its integrality does not require division by a vacuum value.

There is a literal primal source for (12b). The accepted original-frame Ward lift satisfies
\[
\nabla_t\mathbf1=-\frac9{\Delta_t}\omega
+\frac{12nt^2}{\Delta_t}\mathbf1,
\qquad
\sigma_t(\nabla_t\mathbf1)=\partial_t f_t.
\]
Consequently define
\[
\boxed{
\begin{aligned}
\mathcal W_1(a,b)
={}&\frac{a^2b}{\Delta_a}\omega\otimes\mathbf1
+\frac{ab^2}{\Delta_b}\mathbf1\otimes\omega\\
&-36nab\left(\frac1{\Delta_a}+\frac1{\Delta_b}\right)
\mathbf1\otimes\mathbf1.
\end{aligned}}
\tag{12c}
\]
Every coefficient is integral on the retained elliptic chart, and every state is in the original primal seed. The scalar term follows from \(t^3=\Delta_t+27\); it retains both Ward vacuum endpoints. Direct evaluation gives
\[
\boxed{(\sigma_a\otimes\sigma_b)\mathcal W_1=F_1.}
\tag{12d}
\]
Thus the actual scalar first normal coefficient has an explicit primal evaluator. On the fixed \(a=0\) branch it vanishes, consistently with the raw grade-one cap. This is a positive physical source comparison, not only a congruence of scalar observations.

The CM order remains a boundary carrier: the same central overlap has
\[
c_4(E_{a'})=-16a^2b\,s+O(s^2)
\quad\text{when }a^4-24a=0.
\]
Therefore neither the primal row (12c) nor its vanishing at \(a=0\) makes this CM order an unchanged full smoothing slice. Its higher transverse motion must still enter the quadratic and Hasse comparisons.

## Original coefficient precision

The bounded source from [the dyadic current jet](dyadic-separating-current-jet.md#a-bounded-family-column-for-the-next-transverse-coefficient) is
\[
\mathcal H_2=\frac{\nabla_b^2\mathbf1}{2}\in L_e,\qquad
\mathcal C_4=\Delta_b^2\mathcal H_2+b^2\nabla_b\mathbf1.
\tag{13}
\]
Its actual evaluator retains the two distinct operations:
\[
\sigma(\mathcal H_2)=D_b^{[2]}f_b,\qquad
\sigma(\mathcal C_4)=\Delta_b^2D_b^{[2]}f_b+b^2f_b'.
\tag{14}
\]
This is a specified bounded physical-dual column, not an assumed Hasse action on every module. Its scalar endpoints and original coordinate gauge remain.

The physical cap (7) determines a class \(\chi\in(1/4)R/R\), using that three is a unit. The map
\[
\chi\longmapsto12\chi\pmod{2R}
\tag{15}
\]
is well defined and gives \(na_n^2\bmod2R\), the first actual boundary displacement. If \(n\equiv2\pmod4\), then \(\chi\in(1/2)R/R\), and the additional well-defined map is
\[
\boxed{\chi\longmapsto6\chi\pmod{2R}
=\frac n2a_n^2\pmod{2R}.}
\tag{16}
\]
Changing a representative by an element of \(R\) changes \(12\chi\) or \(6\chi\) by an even integral element. The correction in (7) contributes zero to both maps.

The actual evaluated column \(\mathbf1\otimes\mathcal C_4\), with the original first vacuum and its unit discriminant factor retained, has selected \(b^4\) value
\(\binom n2a_n^2=(n/2)a_n^2\) modulo two on this branch. Hence (16) matches the second family-Hasse detector to the second precision of the original physical cap. Ordinary iteration of the first derivative does not give this map.

Equations (7), (13)–(16) give an evaluator-level comparison between actual sources. They do not construct an integral smoothing map identifying the complete bounded Hasse module with the node-grade-four insertion, or discard the Tor associated to reducing the CM order.

The companion calculation also retains the modulo-four values before this precision pushout. In the original discriminant units, which are one modulo four at the CM origin, it gives
\[
C_3^{\rm node}
\equiv na_n^2b^3+n^2a_n^2b^6
\pmod{(4,b^8)},
\]
\[
f_L\,\sigma_b(\mathcal C_4)
\equiv a_n^2\left(
3nb+\left(n+3\binom n2\right)b^4+3nb^7
\right)
\pmod{(4,b^8)}.
\tag{17}
\]
These are different actual source evaluations. On \(n\equiv2\pmod4\), the selected \(b^4\) value of the second row retains \(\binom n2a_n^2\) modulo two even though the first boundary derivative vanishes. No ordinary iterated derivative or node-grade-four identification has replaced that second Hasse coefficient.

## Remaining coordinate and Hodge comparison

The boundary Hodge frame is fixed without a factor of two, and the leading original node comparison is \(\epsilon=-s\). The mixed-characteristic overlap moves \(a=0\) to another point of (3), so the original physical mark (4) must be transported on the full order. Component-modulus shifts, higher plumbing coefficients, and the off-boundary Hodge multiplier are still required through the normal orders used by the quaternion relation.

The achieved physical maps are the actual mixed coevaluation followed by unit discriminant normalization and \([a^2b^2]\), with its original \(12n\) pairing; the moved-CM first cap comparison (12a); and the explicit primal first scalar normal row (12c). The two coefficient-precision maps match the first and second bounded family-Hasse observations. Proving scalar regularity of the complete genus-two evaluator, with the original conductor, nonflat node and Tor retained, remains necessary. No parity theorem or full genus-two integrality is inferred from the boundary comparison alone.
