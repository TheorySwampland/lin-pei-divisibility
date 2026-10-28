# The overlap of the logarithmic Ward operator

The integral logarithmic Ward operator has an explicit coordinate overlap law. Its unscaled central contact is a multiple of \(12\), while the divided stress contact is the class \(nr\). The finite row \(G(\delta)=\delta(\delta-1)(\delta-2)(\delta-3)\) must be transported as a differential operator, including its changing symbol. Keeping that transport and the scalar evaluator correction gives an actual selected-module kernel element whose overlap is homogeneous. It does not cancel the residual evaluated class \(na_n\Delta^n\nu\).

These are eighth-batch author derivations from the accepted coordinate action and the full logarithmic Ward construction. They are not an independent review of those inputs. The [entry](../ENTRY.md) and [input convention](../input/README.md) were reread.

## The exact coordinate contact

Work first on one overlap, with base derivation \(d\), centered marked coordinates \(t\) and \(w=f(t)\), and state transition \(U=U(f)\). Let

\[
L(v)=\operatorname{Res}_t v(t)Y(\omega,t)\,dt,
\qquad \delta^0=d+L(v),
\]

where \(v=t^{-1}+O(1)\) is the local expression of the accepted lift of the logarithmic base vector field. Define the integral Hasse Schwarzian coefficient

\[
B_f(t)=\frac{f^{[3]}(t)}{f^{[1]}(t)}
-\left(\frac{f^{[2]}(t)}{f^{[1]}(t)}\right)^2.
\tag{1}
\]

The accepted full-coordinate covariance gives

\[
U L(v)U^{-1}
=L\bigl((vf')\circ f^{-1}\bigr)
+12n\operatorname{Res}_t(vB_f\,dt)\,I.
\tag{2}
\]

There is no central term in differentiating \(U\), because the formal coordinate group has only nonnegative Virasoro modes. More precisely,

\[
(dU)U^{-1}=L\bigl((df)\circ f^{-1}\bigr).
\tag{3}
\]

Consequently, with

\[
v'=(vf'-df)\circ f^{-1},
\]

one has the exact operator identity

\[
\boxed{
U\delta^0U^{-1}
=d+L(v')+12n\beta(f)I,
\qquad \beta(f)=B_f(0).
}
\tag{4}
\]

Only the simple pole of \(v\) contributes to the residue in (2). The expression for \(v'\) is also the ordinary transformation of the family vector field \(d-v\partial_t\). Thus (4) compares the actual geometric Ward lifts. The same formulas act on the full current source: the current derivation is transformed by conjugation, and the scalar term commutes with every current action. The compatible Ore resolution therefore retains (4) on the derived source. If local lifts are additionally changed by an outgoing relative Virasoro current, its actual current action must be added to (4); that action is retained as a Ward row.

The coordinate covariance used in (2) is recorded with its convention and primary source in [integral-coordinate-action.md](integral-coordinate-action.md#group-functor-and-convention). The current and Ore actions used here are the actual maps (27)–(32) of [cofinite-selected-evaluation.md](cofinite-selected-evaluation.md#the-actual-current-derivation).

## Weierstrass scaling and its sign

Fix the following direction of a Weierstrass change:

\[
x_i=u^2x_j+r,\qquad
y_i=u^3y_j+u^2s x_j+t_0,
\qquad t_i=-x_i/y_i,\quad t_j=f(t_i).
\tag{5}
\]

Then

\[
f'(0)=u,\qquad
\eta_j=u\eta_i,\qquad
b_{2,j}=u^{-2}(b_{2,i}+12r).
\]

The formal logarithm calculation from [modular-stress-extension.md](modular-stress-extension.md#the-rank-two-state-bundle) gives

\[
\beta(f)=-r.
\tag{6}
\]

Indeed, \(\ell_j(f(t_i))=u\ell_i(t_i)\) and \(\beta(\ell_i)=b_{2,i}/12\). The composition law for \(\beta\) gives \(u^2b_{2,j}/12+\beta(f)=b_{2,i}/12\).

Put \(\mu=u^{-2}\). The base symbols normalized by the Hodge-square frame satisfy \(d_j=\mu d_i\). Transport the family vector field by the same factor. Formula (4) then becomes

\[
\boxed{
\mu U\delta_i^0U^{-1}
=\delta_j^0-12n\mu r\,I.
}
\tag{7}
\]

On the vacuum, \(\delta_i^0\mathbf1=\omega\). Dividing (7) on that vector by twelve recovers

\[
\mu Ue_i=e_j-n\mu r\mathbf1,
\qquad e_i=\omega/12.
\tag{8}
\]

This is the stress extension cocycle with a fixed sign convention. Reversing the overlap changes the convention, not the obstruction.

## The scalar gauge

Let \(Z\) be the raw Tate evaluator, \(P=Z(\mathbf1)\), and \(\Theta=q\partial_q\). For an integral unit \(g\), the evaluator \(gZ\) intertwines with

\[
\delta_g=\delta_{\rm raw}+\frac{\Theta g}{g}
=g^{-1}\delta_{\rm raw}g.
\tag{9}
\]

This is an identity of source operators. The accepted cases are

\[
\begin{array}{c|c|c}
\text{evaluator}&g&\delta_g-\delta_{\rm raw}\\\hline
\text{normalized primal}&P^{-1}&-\Theta P/P\\
\text{Hodge}&\Phi^{24n}&-24nS_1\\
\text{character}&q^{-n}&-n
\end{array}
\tag{10}
\]

The last gauge is invertible on the punctured Tate disk, but not on the integral compactified disk. It still gives the displayed integral operator; it must not be treated as an inner automorphism by a unit of \(R[[q]]\).

Here is the sign of the general evaluator overlap, fixed directly from the intertwiner equation. Suppose

\[
\sigma_jU=\gamma\sigma_i,\qquad
d_j=\mu d_i,\qquad
\sigma_i\delta_i=d_i\sigma_i.
\tag{11}
\]

Then

\[
\begin{aligned}
\sigma_j\bigl(\mu U\delta_iU^{-1}\bigr)
&=\gamma d_j\bigl(\gamma^{-1}\sigma_j\bigr)\\
&=d_j\sigma_j-\frac{d_j\gamma}{\gamma}\sigma_j.
\end{aligned}
\]

Thus the correctly normalized source overlap is

\[
\boxed{
\delta_j=\mu U\delta_iU^{-1}+h_{ij},
\qquad h_{ij}=\frac{d_j\gamma}{\gamma}.
}
\tag{12}
\]

The same formula can include actual Ward rows when different geometric lifts are used. If \(\delta_i=\delta_i^0+\alpha_i\), equations (7) and (12) require

\[
\alpha_j=\mu\alpha_i-12n\mu r+h_{ij}.
\tag{13}
\]

For Hodge coefficients in the frame \(\eta_i^{12n}\), one has \(\gamma=u^{-12n}\), so \(h_{ij}=-12n\,d_j u/u\). Both the Hodge-frame scalar and the stress central contact are zero modulo twelve. A symbol rescaling is still present. When a fixed gauge is evaluated using \(d_j=\mu d_i\), its logarithmic derivative must also be multiplied by \(\mu\); retaining the same numerical shift after changing the vector field is incorrect.

## Transport of the finite polynomial row

Set

\[
G(t)=t(t-1)(t-2)(t-3).
\]

Given (12), the transported row is exactly

\[
\boxed{
F_j=G\bigl(\mu^{-1}(\delta_j-h_{ij})\bigr)
=UG(\delta_i)U^{-1}.
}
\tag{14}
\]

All products in (14) are Ore products. It remains a degree-four differential operator with unit leading coefficient, so its local quotient still has the four-generator order bound. The lower terms cannot be omitted.

For example, modulo twelve the Hodge scalar \(h_{ij}\) disappears. Put \(a=\mu^{-1}\), and write \(a'=d_j a\), \(a''=d_j^2a\), \(a'''=d_j^3a\). Then the actual transported polynomial is

\[
\begin{aligned}
G(a\delta_j)={}&a^4\delta_j^4
+6a^3(a'-1)\delta_j^3\\
&+a^2(7(a')^2+4aa''-18a'+11)\delta_j^2\\
&+a\bigl((a')^3+4aa'a''+a^2a'''
-6(a')^2-6aa''+11a'-6\bigr)\delta_j.
\end{aligned}
\tag{15}
\]

An integral scalar unit gauge preserves the two-sided ideal generated by \(G\): equation (9) conjugates the generator by an element already invertible in the Ore algebra. This applies to \(P^{-1}\) and \(\Phi^{24n}\). For the Hodge gauge the shift is also visibly zero modulo twelve.

The character shift has a different boundary effect. In the polynomial ring modulo twelve,

\[
G(t-n)-G(t)\equiv-4n(t^3-t)\pmod{12}.
\tag{16}
\]

Thus the raw and character rows can differ by the ternary relation \(\delta^3-\delta\) when three does not divide \(n\). This extra row already annihilates the actual scalar Tate target at three. At two, the two displayed polynomials agree modulo four. Neither statement gives a vanishing of \(\Theta P\).

### A scalar countercheck for an unchanged row

Changing the Hodge frame by \(u=1+q\) is an allowed integral unit change. It replaces the normalized base vector field by

\[
D=(1+q)^{-2}\Theta.
\]

Direct differentiation gives

\[
\begin{aligned}
Dq&=\frac q{(1+q)^2},\\
D^2q&=\frac{q(1-q)}{(1+q)^5},\\
D^3q&=\frac{q(1-6q+3q^2)}{(1+q)^8},\\
D^4q&=\frac{q(1-19q+45q^2-15q^3)}{(1+q)^{11}}.
\end{aligned}
\]

Consequently

\[
\boxed{
G(D)q=-416q^4+3747q^5-19210q^6+O(q^7).
}
\tag{17}
\]

It is nonzero modulo three at degree four and modulo four at degree five. Imposing the unchanged row \(G(D)\) would therefore annihilate a scalar that the actual evaluator does not annihilate. Formula (14), or an intrinsic replacement with its full restricted-derivation correction, is necessary.

## An actual kernel correction and its overlap

The parent's finite correction has a direct transformation law. On the Tate chart, for an integral unit \(g\), put \(P_g=gP\) and

\[
b_g=\frac{G(\Theta)P_g}{12P_g}\in A,
\qquad
k_G^g=\frac1{12}G(\delta_g)\mathbf1-b_g\mathbf1.
\tag{18}
\]

The scalar \(b_g\) is integral because \(G(m)\in24\mathbb Z\) for every integer \(m\). The first term is a literal element of \(L_e\otimes A\): modulo \(I_\omega\), its numerator is \(g^{-1}G(\Theta)g\) times the vacuum, which is divisible by twelve. Equation (9) and the full evaluator intertwiner then give

\[
\boxed{\sigma_g(k_G^g)=0.}
\tag{19}
\]

This is an evaluated correction in the actual bounded module, not an asserted extra Ward boundary.

For the overlap, write \(P_i=\sigma_i(\mathbf1)\), so \(P_j=\gamma P_i\), and transport the row by (14). The following formula is integral on the Tate neighborhood, where these vacuum values are units. On a general moduli chart it is an equality in the localization at the vacuum section; regularity at the zero divisor of \(f_V\) is not supplied by the formula. The scalar counterpart is

\[
F_j^{\rm scal}
=G\bigl(\mu^{-1}(d_j-h_{ij})\bigr)
=\gamma G(d_i)\gamma^{-1}.
\tag{20}
\]

It follows that

\[
\frac{F_j^{\rm scal}P_j}{12P_j}
=\frac{G(d_i)P_i}{12P_i}.
\]

Since \(U\mathbf1=\mathbf1\), the corrected state transforms exactly as

\[
\boxed{
\frac1{12}F_j\mathbf1
-\frac{F_j^{\rm scal}P_j}{12P_j}\mathbf1
=U\left(
\frac1{12}G(\delta_i)\mathbf1
-\frac{G(d_i)P_i}{12P_i}\mathbf1
\right).
}
\tag{21}
\]

Thus the evaluated kernel correction has a homogeneous overlap. A local definition using the unchanged \(G(\delta_j)\) instead of \(F_j\) need not have an integral scalar compensator at all, as (17) shows.

Multiplication by the vacuum value clears this particular possible pole:

\[
\widetilde k_i
=\frac1{12}\left(P_iG(\delta_i)\mathbf1
-G(d_i)P_i\,\mathbf1\right),
\qquad
\widetilde k_j=\gamma U\widetilde k_i.
\tag{21a}
\]

Whenever the local row annihilates the actual scalar target modulo twelve, the scalar term in (21a) is integral. This weighted kernel relation still has zero evaluated image. Dividing back by \(P_i\) globally would require control at the vacuum divisor.

## The divided central defect

Even the apparent lower-order contact can be calculated before evaluation. For a scalar \(c\), the first variation gives

\[
\frac{G(\delta+12c)-G(\delta)}{12}
\equiv\mathfrak dG_\delta(c)\pmod{12},
\tag{22}
\]

where

\[
\begin{aligned}
\mathfrak dG_\delta(c)={}&
c(4\delta^3-18\delta^2+22\delta-6)\\
&+(dc)(6\delta^2-18\delta+11)
+(d^2c)(4\delta-6)+d^3c.
\end{aligned}
\tag{23}
\]

The terms involving \(dc,d^2c,d^3c\) are the nonconstant-overlap contacts. They are not optional scalar corrections. On the vacuum modulo \(I_\omega\), equation (23) is

\[
H(d)c,\qquad H(t)=(t-1)(t-2)(t-3).
\tag{24}
\]

In particular a constant strict contact \(c=nr\) gives the vacuum coefficient \(-6nr\), rather than a unit multiple supplied independently of the scalar evaluator. Under the actual evaluator, the entire expression (23) maps to the identical scalar first variation applied to \(P\). The scalar compensator in (18) changes by that value divided by \(P\). It cancels exactly, including every derivative of \(r\). A nonconstant symbol similarly contributes the terms of (15) to both sides of (21).

The remaining divided stress overlap is therefore still (8). Its evaluated class is \(nf_V\nu=na_n\Delta^n\nu\), with exact annihilator \(12R\), as established in [stress-atiah-cohomology.md](stress-atiah-cohomology.md). The actual kernel correction (18) cannot change that evaluated cocycle: its image is zero on each chart, and the transformed compensator in (21) accounts for every new contact. Additional holomorphic current information would have to enter through an operation beyond this polynomial functional calculus.

## An explicit ternary symbol contact

The restricted-cube replacement also exhibits the contact before it disappears modulo three. Suppose \(a\) is an integral lift of the coefficient for which \(d^3=ad\) on the scalar ring modulo three. Put

\[
\Psi_a(\delta)=\delta^3-a\delta.
\]

For \(d'=\mu d\), choose

\[
a'=\mu^2a+(d\mu)^2+\mu d^2\mu.
\tag{25}
\]

The elementary Ore expansion gives the exact integral identity

\[
\boxed{
\Psi_{a'}(\mu\delta)
=\mu^3\Psi_a(\delta)
+3\mu^2(d\mu)\delta^2.
}
\tag{26}
\]

Thus the restricted-cube relation scales cubically modulo three, but its division by three retains the last term. For the quartic row \(Q_a(\delta)=\delta\Psi_a(\delta)\), the corresponding exact formula is

\[
\begin{aligned}
Q_{a'}(\mu\delta)
={}&\mu^4Q_a(\delta)\\
&+3\bigl[2\mu^3(d\mu)\delta^3
+\bigl(2\mu^2(d\mu)^2+\mu^3d^2\mu\bigr)\delta^2
-a\mu^3(d\mu)\delta\bigr].
\end{aligned}
\tag{27}
\]

On the Tate chart \(a=1\), and \(Q_1(\delta)=\delta^4-\delta^2\equiv G(\delta)\pmod3\). Equations (26)–(27) show explicitly which new lower rows appear in an integral lift when the symbol changes. They act on the actual insertion module through the same Ward operator. Their scalar images are obtained by replacing \(\delta\) by \(d\) and applying to the original vacuum value. The compensator in (18), with \(G\) replaced by the corresponding integral row and the appropriate divisor, therefore removes the entire contact. Homogeneity of the restricted-curvature row modulo three does not permit omission of these divided terms.

For a strict central shift, the same calculation gives

\[
\frac{\Psi_a(\delta+12c)-\Psi_a(\delta)}{12}
\equiv d^2c-ac\pmod3.
\tag{28}
\]

For constant \(c\) on the Tate chart this is \(-c\), a unit coefficient. Its evaluated scalar compensation is also exactly \(-cP/P=-c\). Thus even this unit contact cancels inside the actual kernel correction; it does not supply an independent holomorphic relation annihilating \(na_n\Delta^n\nu\).
