# The lifted ternary genus-two overlap

Twelfth-batch construction, 2026-10-28. This record constructs a mixed-characteristic lift of the actual separating family, computes its Hodge normalization, and determines the exact integral obstruction in the selected finite jet. The actual physical cap and net generic sewing correction are also identified. New derivations await independent review. No integral genus-two vacuum form or scalar evaluator is presumed.

The governing [entry](../ENTRY.md) and [input convention](../input/README.md) are retained. The settled characteristic-three theorem in [global-genus-two-arithmetic.md](global-genus-two-arithmetic.md) is an input, not an audit target. The selected target is \(\mathcal T_2=nD^2/12\), with \(c=24n\) and \(D=\dim V_n\), at three.

## The selected result

Let \(R\) be a complete characteristic-zero DVR above three containing a primitive cube root \(\zeta\), and put
\[
\beta=2\zeta+1,\qquad \beta^2=-3,\qquad K=\operatorname{Frac}(R).
\tag{1}
\]
Further ramification is allowed; \(\beta\) need not be a uniformizer. Write
\[
f=\Delta^nZ_V=\sum_{i=0}^n a_i c_4^{3(n-i)}\Delta^i,
\qquad a=a_n=P_V(0)\equiv D\pmod{24}.
\tag{2}
\]
The coefficients \(a_i\) are ordinary integers.

The actual family below has normalized coordinates \(\xi,z\), centered at a CM separating fiber, and exact order-three action
\[
\boxed{g\xi=\xi+2\zeta z^2,\qquad gz=\zeta z.}
\tag{3}
\]
A stable finite base is
\[
\boxed{A_R=R[\xi,z]/(\xi^3,z^3,\xi^2z^2),\quad
B_R=A_R/(z),\quad I_R=(z).}
\tag{4}
\]
Its rank is eight. The uncorrected ideal \((\xi^3,z^3)\) is not stable in mixed characteristic.

In the fixed Hodge frame below, the original separating boundary is exactly
\[
\boxed{F_0=a^2\bigl(1-4n\beta\xi+n(1-24n)\xi^2\bigr)\in B_R.}
\tag{5}
\]
Its unique generic equivariant lift is
\[
\boxed{
F=F_0+\left(8na^2-\frac{4n(1-24n)a^2}{\beta}\xi\right)z^2.
}
\tag{6}
\]
Therefore the actual generic genus-two vacuum section has selected coefficient
\[
\boxed{j_V=[\xi z^2]F=-\frac{4n(1-24n)a^2}{\beta}.}
\tag{7}
\]
This computes an actual coefficient; it does not assert its integrality.

An integral equivariant scalar extension exists precisely when \(\beta\mid na^2\). For the integer character data this is equivalent to the ternary part of \(\mathcal T_2\in R\). The exact physical comparison is
\[
\boxed{
[j_V]=16\beta(1-24n)
\left[\frac{nD^2}{12}\right]\quad\text{in }K/R.
}
\tag{8}
\]
The factor \(\beta\) is retained. For arbitrary \(R\)-valued marks it can erase a nonzero linking layer; the equivalence of vanishing here uses the integer coefficient.

## The actual stable family

Set
\[
P_\beta(x)=x^3+\beta x^2-x=x(x+\zeta)(x-\zeta^2)
\]
and consider
\[
\boxed{C_{s,t}:\quad y^2=P_\beta(x)(1+t s^2x-s^4x^2)}
\tag{9}
\]
over \(R[[s,t]]\). The three roots of \(P_\beta\) are separated by units. The second factor has discriminant \(s^4(t^2+4)\), and its values at the first three roots are units. After inverting \(s\), this is a smooth hyperelliptic genus-two family.

Its stable separating fiber consists of
\[
E_\beta:\ y^2=x^3+\beta x^2-x,\qquad
E_t:\ V^2=U^3+tU^2-U.
\tag{10}
\]
The first component is attached at infinity and the second at \((U,V)=(0,0)\). The actual translation
\[
(U,V)\longmapsto(-1/U,V/U^2)
\tag{11}
\]
sends that two-torsion point to the origin and preserves the invariant differential.

For an integral node chart put
\[
u=x/y,\qquad v=s y/x,\qquad uv=s,\qquad 1/x=u^2Q.
\]
The curve equation is
\[
\boxed{
Q^3=(1+\beta u^2Q-u^4Q^2)(Q^2+t v^2Q-v^4).
}
\tag{12}
\]
At \(u=v=0,Q=1\), the derivative in \(Q\) is \(3-2=1\). Thus there is a unique formal \(Q\equiv1\), giving the ordinary semistable node \(uv=s\). No extra ramified smoothing parameter is suppressed.

On the second component put \(X=s^2x=v^2/Q\). At \(u=0\), one gets \(v^2=X(1+tX-X^2)\); \(U=-X,V=v\) gives (10). The first component is recovered at \(v=0\). Together with the smooth charts away from the node, these charts construct the stable family.

## The Hodge normalization

The differentials
\[
\omega_1=dx/y,\qquad\omega_2=sx\,dx/y
\tag{13}
\]
extend to the relative dualizing sheaf. Near the node their coefficients against \(du/u\) are respectively \(u\) and \(v\) times units. They specialize to \(dx/y\) on the first component and \(dX/v=-dU/V\) on the second, and hence form an integral Hodge basis. Put \(\lambda=\omega_1\wedge\omega_2\).

In the standard elliptic frame \(\eta=dx/(2y)\),
\[
c_4(E_t,\eta)=16(t^2+3),\qquad
\Delta(E_t,\eta)=16(t^2+4).
\tag{14}
\]
At \(t=\beta\), these are \(c_4=0,\Delta=16\), so the first component is an actual equianharmonic CM curve with good reduction.

The component frames in (13) are \(2\eta_1\) and \(-2\eta_2\). Thus the original separating coefficient relative to \(\lambda^{12n}\) is
\[
\boxed{
a_{\rm sep}(t)=
\bigl(a\,2^{-8n}\bigr)
\left(\sum_{i=0}^n a_i\,2^{-8i}
(t^2+3)^{3(n-i)}(t^2+4)^i\right).
}
\tag{15}
\]
All powers of two are units, but their normalization is retained.

## The original plumbing coordinate

The family is exact plumbing of the fixed pointed curves \(E_\beta,E_t\), not only a family with the same nodal fiber. On the first punctured component set \(r_1=-1/\sqrt{x}\), and on the second set \(r_2=-\sqrt{X}\), where \(X=-U\). The branch signs are fixed by the original node coordinates. Then
\[
\boxed{r_1r_2=s.}
\tag{15a}
\]
Indeed, \(x=r_1^{-2}\) and \(X=r_2^2=s^2x\). On the first elliptic chart put \(Y_1^2=P_\beta(x)\), and define
\[
y=Y_1\sqrt{1+tX-X^2}.
\]
On the second elliptic chart \(V_2^2=X(1+tX-X^2)\), and the equivalent expression is
\[
s y/x=V_2\sqrt{1+\beta/x-1/x^2}.
\]
These expressions agree on \(r_1r_2=s\), with their fixed branches, and reproduce (9). Thus the component moduli stay \(\beta,t\); there is no hidden order-\(s^2\) change of their moduli.

Let \(q_i=-x_i/y_i\) be the original marked elliptic coordinates, with the second curve first translated by (11). The exact coordinate changes are
\[
\boxed{
q_i=\frac{r_i}{\sqrt{1+a_i r_i^2-r_i^4}},
\qquad a_1=\beta,\quad a_2=t.
}
\tag{15b}
\]
Here \(a_i\) labels these two curve parameters only, not a character coefficient from (2). Equivalently,
\[
r_i=q_i+\frac{a_i}{2}q_i^3+O(q_i^5).
\tag{15c}
\]
All these formal coordinate coefficients are integral over \(R\). The original physical sewing therefore uses the actual coordinate action (15b); its stress/vacuum contact must remain when passing from the \(q_i\) frames to the \(r_i\) frames.

The plumbing parameter is \(\epsilon=s\) in these \(r_i\) coordinates. In the normalized base (20),
\[
\epsilon^2=s^2=d(t)z^2,\qquad
d(\beta)=1,\qquad
\left.\frac{\partial d}{\partial\xi}\right|_{\xi=0}=\frac{\beta}{4}.
\tag{15d}
\]
Thus the parameter scale through the selected mixed jet is also fixed. The Hodge normalization in (19), rather than an uncorrected period coefficient, is retained in the scalar comparison.

## The actual cyclic overlap

The affine map \(x_{\rm old}=\zeta^2x_{\rm new}-\zeta\) cycles the three roots of \(P_\beta\), so it preserves the monic polynomial. Put
\[
C=1-\zeta t s^2-\zeta^2s^4,\qquad
s'=\zeta sC^{-1/4},\qquad
t'=(t+2\zeta s^2)C^{-1/2},
\tag{16}
\]
with roots of \(C\) congruent to one. Then
\[
\gamma_{s,t}:C_{s',t'}\longrightarrow C_{s,t},\qquad
x_{\rm old}=\zeta^2x_{\rm new}-\zeta,\quad
y_{\rm old}=C^{1/2}y_{\rm new}
\tag{17}
\]
is an actual isomorphism. The transformed quadratic has constant \(C\), linear coefficient \(\zeta^2ts^2+2s^4\), and quadratic coefficient \(-\zeta s^4\). Dividing by \(C\) gives (16). Three transformations give the identity, with the fixed root choices. The stable model extends the overlap across the node.

The direction of Hodge pullback is
\[
\boxed{\gamma_{s,t}^*\lambda_{s,t}
=\zeta^2 C^{-3/4}\lambda_{s',t'}.}
\tag{18}
\]
The \(\zeta^2\) factor disappears in weight \(12n\). If \(\delta(t)=t^2+4\), direct substitution gives
\[
\delta(t')=\delta(t)/C.
\]
Therefore the fixed Hodge frame
\[
\boxed{\rho_0=2^{-16n}\delta(t)^{9n}\lambda^{12n}}
\tag{19}
\]
is equivariant.

Choose \(d(t)^2=\delta(t)\) with \(d(\beta)=1\), and \(h(t)^2=d(t)\) with \(h(\beta)=1\). Equivalently \(d(0)=-2\), and \(h(0)\) is the square root of \(-2\) congruent to one. Hensel's lemma supplies both choices because two is a unit. Define
\[
\alpha=t/d(t),\qquad z=s/h(t),\qquad\xi=\alpha-\beta.
\tag{20}
\]
Then \(\alpha(\beta)=\beta\), and (16) gives exactly (3). Modulo \(\beta\), this is the inverse of the order-three overlap chosen in the preceding characteristic-three note; the orientation/unit change is explicit.

## The exact critical boundary jet

In the frame (19), equation (15) becomes
\[
\boxed{
F_0(t)=a\sum_{i=0}^n a_i\,2^{8(n-i)}
(t^2+3)^{3(n-i)}\delta(t)^{i-9n}.
}
\tag{21}
\]
Every term with \(i<n\) vanishes to order at least three at \(t=\beta\), since \(t^2+3=(t-\beta)(t+\beta)\). These terms do not affect the two-jet.

The identity \(\delta=4/(1-\alpha^2)\), together with \(\alpha=\beta+\xi\), gives
\[
\delta^{-8n}
=\left(1-\frac{\beta}{2}\xi-\frac14\xi^2\right)^{8n}.
\]
Its first two nonconstant coefficients are
\[
-4n\beta,\qquad
-2n+\binom{8n}{2}\frac{\beta^2}{4}
=n(1-24n).
\]
This proves (5) with its original character normalization.

## The finite equivariant obstruction

The ideal in (4) is stable. The missing correction in the naive nine-dimensional base is visible in
\[
g(\xi^3)-\xi^3=6\zeta\xi^2z^2\pmod{z^3}.
\tag{22}
\]
The extra relation \(\xi^2z^2=0\) removes a term above the selected total degree.

The kernel \(I_R\) has basis \(z,\xi z,\xi^2z,z^2,\xi z^2\). The first three vectors have eigenvalue \(\zeta\), and the last two have eigenvalue \(\zeta^2\). Since
\[
\zeta^2-1=\zeta\beta,\qquad
\zeta-1=\beta(1+\beta)/2,
\]
both differences generate \((\beta)\), and the cyclic norm vanishes on both eigenspaces. Hence
\[
\boxed{I_R^{C_3}=0,\qquad
H^1(C_3,I_R)\simeq(R/\beta R)^5.}
\tag{23}
\]
For a boundary \(b_0+b_1\xi+b_2\xi^2\), the connecting class is represented by
\[
2\zeta b_1z^2+4\zeta b_2\xi z^2.
\tag{24}
\]
It vanishes exactly when \(b_1,b_2\in\beta R\). For the actual boundary (5), the first component vanishes automatically, while the selected component is
\[
\boxed{4\zeta n(1-24n)a^2\,\xi z^2
\pmod{\beta I_R}.}
\tag{25}
\]
The unit \(1-24n\) is retained in the actual coefficient.

Over \(K\), write a lift as \(F_0+zF_1+z^2F_2\). Equivariance gives
\[
(\zeta-1)F_1=0,\qquad
2\zeta F_0'+(\zeta^2-1)F_2=0.
\]
Consequently \(F_1=0\) and \(F_2=-2F_0'/\beta\), proving (6). Equation (23) makes the integral lift unique whenever it exists.

There is also an exact relative interpretation. Over \(K\), the two nontrivial characters have no invariant vector and no higher cyclic cohomology. Thus the coefficient triangle gives
\[
\boxed{
\bigl((I_R\otimes_RK)/I_R\bigr)^{C_3}
\xrightarrow{\ \sim\ }H^1(C_3,I_R).
}
\tag{25a}
\]
The fractional normal row in (6), reduced modulo \(I_R\), is invariant: its failure of scalar invariance is the integral row canceling (24). Under (25a) its class maps to the negative of the boundary obstruction (25). Therefore descent of the original relative cap as an invariant torsion value is compatible with a nonzero obstruction. Invariance of that relative value does not imply its vanishing or give an integral scalar lift.


## The actual vacuum coefficient and saturation

The actual characteristic-zero normalized vacuum section exists with its original separating boundary by the accepted primary input [Carpi–Codogni, arXiv:2605.26972v1, Theorem 1.1 and §§7–8](https://arxiv.org/html/2605.26972v1). Pulling it to (9) gives an equivariant generic section. Its boundary is (21). Uniqueness of the generic lift therefore identifies its actual finite jet with (6). This does not produce an integral extension.

The fractional lattice generated by the integral scalar frame together with the coefficients of this selected jet is
\[
\boxed{J_{\rm geom}=R+\frac{n(1-24n)a^2}{\beta}R
=R+\frac{na^2}{\beta}R.}
\tag{26}
\]
All other coefficients in (6) are integral. Thus this relative coefficient extension of \(R\) is trivial exactly when \(\beta\mid na^2\). The added copy of \(R\) is the geometric scalar frame. It is not an identification with the actual sphere vacuum or with the full coefficient ideal of \(F\), whose boundary value is \(a^2\).

Since \(12=-4\beta^2\), equation (7) is
\[
j_V=16\beta(1-24n)\frac{na^2}{12}.
\]
Moreover \(n(D^2-a^2)/12\in R\), because \(D-a\in24\mathbb Z\). This proves (8). The physical linking class has denominator \(\beta^2\), whereas this geometric coefficient observes its \(\beta\)-multiple. Their fractional lattices are not identified.

For the ordinary integer \(na^2\), divisibility by \(\beta\) is equivalent to divisibility by three, including after further ramification: \(v_R(3)=2v_R(\beta)\), and the valuation of a nonzero ordinary integer is a multiple of \(v_R(3)\). Therefore
\[
\boxed{j_V\in R\quad\Longleftrightarrow\quad
\frac{nD^2}{12}\in R\quad\text{at three}.}
\tag{27}
\]
This arithmetic equivalence does not license division by \(\beta\) in a physical source map.

## The original physical cap through this jet

The parallel [physical cap construction](separating-critical-cap-jet.md) now evaluates the original grade-two coevaluation in the exact plumbing coordinates (15b). Its actual current one-point rows vanish, and its actual weight-two primary rows vanish on the fixed CM factor and to the needed order on the varying factor. These are identities of the original covectors. No integral primary projection or replacement of the Gram dual is used.

The full stress coordinate contact from (15b) is \(-6na_i\mathbf1\). Including both such contacts changes the original good-coordinate stress row to the actual \(r_i\)-coordinate row. Applying the fixed boundary gauge and \(\epsilon^2=d(t)z^2\) then gives
\[
\boxed{
H_{\rm cap}(\xi)
=\frac n3\beta t\,a^2\delta^{1/2-8n}
=-na^2+\frac{n(1-24n)a^2}{2\beta}\xi.
}
\tag{27a}
\]
The original stress norm \(12n\) remains in this contraction. This is the complete physical grade-two contribution at the specified precision, including its genuine inverse-Gram contraction.

The geometric normal row in (6) is \(-8H_{\rm cap}\). Their difference is the integral row
\[
\boxed{
H_{\rm geom}-H_{\rm cap}
=9na^2+\frac{3\beta}{2}n(1-24n)a^2\xi.
}
\tag{27b}
\]
Thus the actual original-dual cap and the actual generic geometric jet have the same fractional class. The full scalar row includes the net vacuum/Hodge sewing correction (27b); raw physical caps and scalar Hodge sections are not being equated.

The replacement of \(D\) by \(a\) can also be made on the actual relative source. If \(e=\omega/12\), then
\[
De-ae=\frac{D-a}{12}\omega\in S.
\tag{27c}
\]
The original primal/dual pairing therefore identifies their relative cap classes. This retains a physical mark comparison, in addition to the integer congruence used in (8).

Equations (27a)–(27c) construct a precise physical realization of the same one-\(\beta\) obstruction. They do not show that the fractional row is integral or produce the missing integral scalar evaluator on the full current source.

The canonical generic comparison has also been fixed at this precision in [separating-mixed-functional.md](separating-mixed-functional.md). Its net sewing-to-Hodge factor is
\[
\boxed{
U=1+\left(9n+\frac{3n\beta}{2}\xi\right)z^2
=1-3n\beta t\,\epsilon^2,
\qquad
F=U\bigl(F_0+H_{\rm cap}z^2\bigr).
}
\tag{27d}
\]
The factor \(U\) is integral. Its value follows from the canonical generic VOA sewing/Hodge comparison and the uniqueness of the equivariant jet, with all previously fixed coordinate factors retained. Thus the remaining fractional class comes from the original physical cap, rather than an unspecified normalization denominator. This does not turn the generic comparison into an integral evaluator on every insertion.

For \(n\in R^\times\), the [actual CM/derivative cap line](scalar-separating-evaluator.md#the-actual-cm-and-derivative-cap-line) realizes the same fractional ideal using distinct physical coefficient modules:
\[
M_L=S+\beta aL_e,\qquad M_R=S+aL_e,\qquad
B(M_L,M_R)=R+\frac{\beta n a^2}{12}R
=R+\frac{a^2}{\beta}R.
\tag{27e}
\]
The first actual CM trace mark and the first right elliptic derivative generate these modules up to the retained unit factors. Thus the one-\(\beta\) saturation is visible in an original physical sphere cap, not only in the geometric coefficient lattice.

The full sphere/current source still has the literal relation
\[
12t=\beta na^2v,\qquad
\beta(-4\beta t-na^2v)=0.
\tag{27f}
\]
The possible \(\beta\)-torsion class in the second relation is retained. Canceling \(\beta\) is valid only in the torsion-free scalar cap image. Equality of the scalar ideals in (26) and (27e) is not an identification of the physical vacuum with the external geometric frame, nor a construction of their selected evaluator.




## A determinant limitation on the same finite family

On the branch \(a,n\in R^\times\), the boundary \(F_0\) is an integral unit of \(A_R\). Equation (6) gives the exact ratio
\[
\frac{F}{F_0}=1+\left(8n-\frac{4n}{\beta}\xi\right)z^2.
\tag{28}
\]
After removing the integral unit \(1+8nz^2\), the relative lattice transition is
\[
1-\frac{4n}{\beta}N,\qquad N=\xi z^2.
\]
Multiplication by \(N\) sends the scalar basis vector to \(N\) and kills every positive-degree basis monomial of \(A_R\). Thus its rank is one and its square is zero. The displayed transition has determinant one as an endomorphism of \(A_R\otimes K\), but its relative Smith factors are
\[
\boxed{\beta^{-1},\ \beta,\ 1,\ldots,1}
\tag{29}
\]
with six unit factors.

In particular, the fractional submodule \(M=A_R F\subset A_R\otimes K\) is an abstract free rank-one \(A_R\)-module. It is stable under the actual cyclic action because \(F\) is invariant, its displayed vacuum generator is primitive, and its boundary equals \(B_RF_0=B_R\). Nevertheless its fixed generic comparison with the Hodge frame has the pole (7). Determinant normalization, generic rank one, and an abstract primitive vacuum therefore do not establish the required selected Hodge evaluator.

This is a concrete finite lattice comparison on the actual curve family, on the hypothetical branch where \(a\) is a unit. It is not an eligible VOA counterexample and is not a replacement for the original physical cap. The original generic Hodge comparison and boundary functional are precisely the extra data which the attempted evaluator must retain.

## The remaining evaluator comparison

The construction supplies an actual stable family, cyclic overlap, original Hodge normalization, and exact selected coefficient of the actual generic vacuum section. It locates the integral scalar-extension obstruction in (25) and gives the precise saturation map (8).

It has not constructed an integral scalar Hodge evaluator from the cofinite VOA/current source over (4). The generic section may have the denominator (7). The whole-source strong-identity smoothing obstruction and original interlayer/Rees distinctions from [global-selected-cap-comparison.md](global-selected-cap-comparison.md) remain; the weaker selected evaluator is still required.

The actual current and node-coordinate comparisons retain their physical dual, endpoint, finite-precision, and higher-current corrections. The complementary [characteristic-two construction](binary-genus-two-overlap.md) now supplies an actual quaternion overlap on a 64-dimensional base. Its first derivative and second Hasse derivative conditions detect both active dyadic branches \(n\) odd and \(n\equiv2\pmod4\); that construction also leaves the integral scalar VOA evaluator open.
