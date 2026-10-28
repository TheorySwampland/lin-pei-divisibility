# The compensated divided center at a separating deformation

Twelfth-batch exploration, 2026-10-28. This note carries the actual divided-center coordinate extension into the finite separating deformation and the original two-input source. The entry and input boundary were read in full. The established local \(d_2,d_3\) coactions, finite-prime-power source, original physical cap, and separating overlap are inputs; they are not independently rechecked.

The finite characteristic-three base is

\[
A_{\mathrm{geom}}=k[\alpha,z]/(\alpha^3,z^3),
\qquad g(\alpha)=\alpha+z^2,\qquad g(z)=z.
\]

In the fixed invariant Hodge frame the original boundary is
\[
F_0=a_n^2(1+n\alpha^2),
\]
so the actual scalar extension obstruction is \(2na_n^2\alpha z^2\). A compatible vector or current action is not by itself the missing scalar Hodge evaluator.

The retained selected coordinate states are
\[
e=\omega/12,\qquad
d_2=(L_{-2}^2-L_{-4})\mathbf1/4,\qquad
d_3=L_{-2}^3\mathbf1/3.
\]
Their full coordinate laws retain \(n\beta^2\mathbf1\) at two and \(2n\beta^3\mathbf1\) at three. Passing to the selected module kills some lower primal states only because those states lie in \(12L_e\); it does not authorize dividing their original scalar evaluator.

The complementary finite geometric calculation is [separating-coordinate-center-contact.md](separating-coordinate-center-contact.md). The comparison below retains its full lower-state compensation, the original \(12\)-normalization, and the two derived target copies. No good integral order, scalar genus-two evaluator, or arithmetic vanishing is assumed. New derivations in this note await independent review.

## Actual source and fixed boundary

Write

\[
A=L_{-2}^2\mathbf1,\qquad a=a_n=P_V(0),\qquad
e=\omega/12,\qquad L=L_e=S+\frac1{12}I_\omega.
\tag{1}
\]

The residue-field comparison is in characteristic three. The nontrivial branch has \(3\nmid n\); if \(a=0\), the selected ternary coefficient already vanishes. Division by \(a\) below is confined to \(a\ne0\).

The [actual separating family](global-genus-two-arithmetic.md#an-explicit-ternary-separating-family) and its invariant Hodge frame give

\[
A_{\rm geom}=k[\alpha,z]/(\alpha^3,z^3),\qquad
g\alpha=\alpha+z^2,\qquad gz=z,
\tag{2}
\]

\[
F_0=a^2(1+n\alpha^2),\qquad
(g-1)F_0=2na^2\alpha z^2.
\tag{3}
\]

The stricter mixed-characteristic chart has a further retained coordinate and ramified Hodge factor; no equality between its full coefficient ring and (2) is asserted. The calculations here concern its residue-field finite jet, in the fixed invariant frame. The full ramified criterion remains in the geometric companion.

All state expressions lie in the external product of the two actual elliptic current sources, or in the original selected coefficient complexes attached to them. A tensor-VOA genus-one block is not identified with a genus-two scalar block.

## The complete node coordinate action

Put

\[
\varepsilon=t s^2=\alpha z^2.
\tag{4}
\]

On (2), \(\varepsilon^2=0\). The child's actual first node-coordinate calculation gives

\[
a_1=1-\varepsilon,\qquad a_2=a_4=0,\qquad
a_3=1+\varepsilon,\qquad a_5=\varepsilon.
\tag{5}
\]

Consequently

\[
\beta(f_L)=1-\varepsilon,\qquad
\beta(f_L)^3=1.
\tag{6}
\]

Apply the **complete** first divided coordinate formula from [the ternary center calculation](ternary-divided-center-action.md#the-full-first-divided-coordinate-defect), before quotienting out lower primal states. It gives

\[
\boxed{
U(f_L)d_3-d_3
=-(1+\varepsilon)(A+\omega)-n\mathbf1
\quad\text{in }L/3L,
}
\tag{7}
\]

The right side is represented by its original primal column in \(S/3S\); the map from \(S/3S\) to \(L/3L\) can have a kernel. In particular, the \(A,\omega\) terms become zero only after applying that map, since \(I_\omega\subseteq12L\).

The companion retains their actual transformations as well:

\[
g\omega=(1+\varepsilon)\omega,\qquad
gA=(1-\varepsilon)A-\omega,\qquad g\mathbf1=\mathbf1.
\tag{7a}
\]

These are coupled primal and selected columns of the original coefficient complex, not a claim that they form a free subspace of \(L/3L\). Since \(g\varepsilon=\varepsilon\), their complete action obeys the literal order-three relation. In particular, for the primal lift difference \(R_g\) in (7),

\[
(1+g+g^2)R_g=0.
\tag{7b}
\]

Thus the compensation is a genuine cyclic source action. The norm identity does not declare \(R_g\) a current boundary or make its selected homotopy zero.

Equation (6) shows why the Frobenius vacuum term itself has no mixed \(\alpha z^2\) coefficient on this base. The genuine mixed contact is

\[
\boxed{\mathcal P_L=-[(A+\omega)\otimes\mathbf1].}
\tag{8}
\]

It is a primal insertion, not a new scalar term produced by deleting the lower states.

The second plumbing coordinate has a different behavior. Its actual overlap, through the required normal order, is

\[
v_{\rm old}=v'-s^2\frac{R_R(v')}{v'},
\tag{9}
\]

with \(R_R\) the function in the node equation of the geometric companion. It is precisely the meromorphic horizontal compensation

\[
-(t'-t)H_v,\qquad
t'-t=(1+t^2)s^2,\qquad
H_v=\frac{R_R}{(1+t^2)v'}.
\tag{10}
\]

Thus the second leg is an actual Ward transport with a pole. It is not an independent positive formal-coordinate substitution. Its vacuum transport gives

\[
-s^2[\mathbf1\otimes\omega(t)].
\tag{11}
\]

Using the actual family derivative \(\delta_t\omega|_0=-A\), its \(\alpha z^2\) coefficient is

\[
\boxed{\mathcal O_{\rm vac}=[\mathbf1\otimes A].}
\tag{12}
\]

The invariant Hodge frame is the one used in (2)–(3). Its additional factor \(\Delta^{-9n}\) has zero ordinary derivative in characteristic three. No freely chosen scalar gauge or independently renormalized vacuum is inserted in (7)–(12).

## Both node columns and their original evaluator

At the original supersingular elliptic fiber, the accepted evaluator has

\[
\sigma(\mathbf1)=a,\qquad
\sigma(\omega)=0,\qquad
\sigma(A)=-na.
\tag{13}
\]

Therefore

\[
\boxed{
(\sigma\otimes\sigma)(\mathcal P_L)=na^2,\qquad
(\sigma\otimes\sigma)(\mathcal O_{\rm vac})=2na^2.
}
\tag{14}
\]

This equality of selected values has an actual source correction. Retain the original global evaluator-kernel section

\[
K=f(\omega-nb_2\mathbf1)-D_{12n}f\,\mathbf1.
\tag{15}
\]

Its specialization and actual Ward derivative are

\[
K_0=K|_0=a\omega,\qquad
K_1=\delta_tK|_0=-a(A+n\mathbf1).
\tag{16}
\]

Both come from the specified global kernel, not from differentiating an arbitrary pointwise zero. The child calculation gives the exact external-product identity

\[
\boxed{
\mathcal O_{\rm vac}-2\mathcal P_L
=-\frac1a
\left(
\mathbf1\otimes K_1-K_1\otimes\mathbf1+K_0\otimes\mathbf1
\right).
}
\tag{17}
\]

For direct verification, substitute (16); the two vacuum terms cancel and the remaining states are
\(\mathbf1\otimes A-A\otimes\mathbf1-\omega\otimes\mathbf1\).
This is exactly the left side in characteristic three.

The right side is an actual evaluator-kernel column involving both components. It is **not** asserted to be an outgoing-current boundary. Thus (17) identifies the complete finite separating obstruction with twice the genuine \(d_3\) lower-state compensation, while retaining its nonzero selected value on the hypothetical \(a\ne0\) branch.

## A full finite-boundary kernel comparison

The relation can be kept through the entire boundary base \(k[\alpha]/(\alpha^3)\), rather than only at its closed point. In the invariant frame, \(t=\alpha\) and \(dt/d\alpha=1\) to this order. The original vacuum form and the actual Ward action give

\[
f=a(1+n\alpha^2),\qquad
\nabla_\alpha\mathbf1=-(1-\alpha^2)\omega,\qquad
\nabla_\alpha\omega=-(1-\alpha^2)A.
\tag{18}
\]

The scalar Hodge factor has derivative zero, and all positive Virasoro returns in (18) have been reduced only after using the actual family lift. The term \(D_{12n}f\) in (15) is zero to this order, as in the accepted supersingular calculation. Consequently

\[
\frac Ka=(1+n\alpha^2)\omega-n\alpha\mathbf1.
\tag{19}
\]

Apply the actual connection to (19), with its coefficient derivative and its action on the vacuum both retained. The \(\alpha\omega\) and \(\alpha^2\mathbf1\) terms cancel, leaving

\[
\frac{\nabla_\alpha K}{a}
=-\bigl(1+(n-1)\alpha^2\bigr)A-n\mathbf1.
\tag{20}
\]

Equations (19)–(20) prove the literal truncated-state identity

\[
\boxed{
(1-\alpha^2)\omega+\alpha A
=\frac1a
\left(
\bigl(1-(n+1)\alpha^2\bigr)K-\alpha\nabla_\alpha K
\right).
}
\tag{21}
\]

For \(v=\mathbf1\otimes\mathbf1\), with the first elliptic factor fixed, this gives

\[
\boxed{
z^2\nabla_\alpha v-\alpha z^2\mathcal O_{\rm vac}
=-\frac{z^2}{a}
\left[
\mathbf1\otimes
\left(
\bigl(1-(n+1)\alpha^2\bigr)K-\alpha\nabla_\alpha K
\right)
\right].
}
\tag{22}
\]

The right side is a complete family evaluator-kernel expression. It remains meaningful on the stricter mixed finite jet after its extra relation is imposed. It is not promoted to a source differential, and it does not make \(\mathcal O_{\rm vac}\) zero.

Combining (17) and (22) supplies an actual chain-column comparison between the separating geometric mixed coefficient, the second-branch Ward transport, and the first-branch divided-center contact. The unresolved step is still a relation annihilating this column under the original scalar evaluation.

## The original two-input chain contact

Retain the actual coefficient complexes

\[
C=[S\longrightarrow L],\qquad
C^{(2)}=[L\xrightarrow{12}L]
\tag{23}
\]

in homological degrees one and zero, and the original product chain map

\[
\widetilde\mu_0(x\otimes y)=12Y(x,X)y,\qquad
\widetilde\mu_1(s\otimes y,x\otimes t)
=Y(s,X)y+Y(x,X)t.
\tag{24}
\]

Here \(X\) is the product-field variable, separate from the separating parameter \(z\). Every mixed term uses the actual skew/Hasse intertwiner. Reduction modulo three retains both target copies, since the differential \(12\) becomes zero.

Let

\[
R_g=-(1+\varepsilon)(A+\omega)-n\mathbf1
\tag{25}
\]

be the primal lift difference in (7). The first-leg input-change component has the literal degree-one product homotopy

\[
\boxed{H_g(X)=Y(R_g,X)e.}
\tag{26}
\]

Its target differential is
\(12H_g=\widetilde\mu_0(R_g\otimes e)\).
The field-coordinate substitution and the second-leg Ward transport are additional components of the complete geometric comparison; (26) is not substituted for their sum.

The original normalization fixes its full vacuum singular part:

\[
A_5e=6n\mathbf1,\qquad
\omega_3e=n\mathbf1,
\]

and therefore

\[
\boxed{
H_g(X)|_{\mathbf1,\mathrm{sing}}
=-(1+\varepsilon)
\left(6nX^{-6}+nX^{-4}\right)\mathbf1.
}
\tag{27}
\]

The identity-state term in (25) contributes the regular field \(-ne\) and is retained in (26). The sixth-pole coefficient in (27) is displayed before reducing modulo three; it is not discarded before the target's factor twelve is fixed.

For the actual selected pair \(D d_3\otimes D e\), the mixed fourth-pole homotopy is

\[
\boxed{-nD^2\alpha z^2=2nD^2\alpha z^2\pmod3.}
\tag{28}
\]

Since \(D\equiv a\pmod3\), this is the geometric selected coefficient in (3). It is an actual surviving degree-one contact even when the degree-zero product action agrees after reduction. Equation (17) compares its primal geometric source through the original evaluator kernel; it does not erase the homotopy or replace the original relative cap by a quotient-dual pairing.

No assertion is made that (26) alone is the full two-node sewing homotopy. The opposite meromorphic Ward component (10), the fixed scalar frame, and all current-resolution terms remain. A cancellation after these are combined would have to be demonstrated in that complete source.

## Why the compensated action does not by itself give a scalar extension

The base ideal

\[
I_{\rm geom}=(z)\subset A_{\rm geom}
\tag{29}
\]

has trivial \(C_3\)-action, and the action on the boundary algebra \(A_{\rm geom}/I_{\rm geom}\) is also trivial. Indeed, multiplying the change \(\alpha\mapsto\alpha+z^2\) by \(z\) puts it in \((z^3)\).

Thus two scalar lifts of the same boundary differ by an invariant element of \(I_{\rm geom}\), and cannot change

\[
\partial_{C_3}(F_0)=2na^2\alpha z^2.
\tag{30}
\]

The same statement is visible on the actual current source with its invariant vacuum: changing an evaluator lift by a normal coefficient cochain changes its overlap by a group coboundary, whose value on that vacuum is zero in (29). An actual current-chain homotopy also has zero evaluated boundary. This is why the kernel identities (17) and (22), and the nonzero two-input homotopy (27), cannot simply be declared to supply the missing scalar equivariance.

They instead identify where the compensation lives. The full vector/current action is compatible with the original operations, while its selected scalar extension class remains the original cap coefficient. Ordinary restricted flatness cannot remove the Frobenius extension, and retaining the Frobenius extension cannot remove its lower primal/current compensation.

## Dyadic precision and remaining scope

The dyadic input remains the actual law

\[
U(f)d_2\equiv a_1^4d_2+n\beta(f)^2\mathbf1\pmod{2L}.
\tag{31}
\]

Its second coordinate distribution is
\((L_2^2-3L_4)/2\), not a formal division of \(L_2^2=0\).
No characteristic-two separating family with the action (2) is being invented, and the ternary mixed-jet calculation is not copied to two.

When a divided physical insertion is used, the accepted finite-prime-power source must keep its actual precision. For an unpowered \(e=\omega/12\), one original evaluated insertion modulo four is safely retained at primal precision sixteen, and two at precision sixty-four; a relative quadratic half-cap has its separately retained precision-thirty-two input. The smaller selected module on the \(D=2d\) branch can have the sharper bounds already proved in the half-rotation construction. None of these constructions permits deletion of \(d_2\)'s vacuum contact or of the residual stress term in that bridge.

The achieved new relation is a complete finite comparison of the actual node-coordinate \(d_3\) contact with the opposite Ward transport, through specified global evaluator-kernel columns, together with its original two-input homotopy coefficient. A scalar genus-two Hodge evaluator with the prescribed boundary has not been constructed. The selected arithmetic value remains unresolved.
