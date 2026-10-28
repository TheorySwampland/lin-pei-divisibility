# Mixed chiral collision evaluation on the good CM curve

The full weight-four/current-dual block can now be evaluated with the original physical dual retained. Its Gram matrix cancels through the actual current pairing, leaving two explicit positive-Virasoro current images. True primary inputs give zero; two of the three current-descendant directions have integral mixed values. The remaining direction has a specified \(1/\beta\) contact.

The actual resonant OPE residue reaches only the \(\beta\)-layer of the constant wild target. It cannot by itself cancel a unit class \(nD/4\bmod3\). The complete three-block orbit derivative has a further cancellation, recorded below with its original geometric normalization. These are author derivations awaiting independent review. The [entry](../ENTRY.md) was reread in full for this ninth batch; no unitarity or perfect physical pairing is assumed.

## Original mixed source and frame

Use the accepted good curve and invariant differential

\[
E:\quad Y^2=X^3+\beta X^2-X,\qquad
\beta^2=-3,\qquad
\eta=\frac{dX}{2Y},
\qquad
z=-X/Y.
\tag{1}
\]

Let \(a=P_V(0)\) be the original covering vacuum value after the specified unit Hodge normalization. Write \(\epsilon_z\) for that same actual good-CM evaluator.

Let \(J=S_1\) be the original current lattice, \(G_1\) its original Gram matrix, and \(\varphi\in J^\vee\) a literal functional. Its physical current-dual state is

\[
a_\varphi=G_1^{-1}\varphi\in J^\#.
\tag{2}
\]

It is not replaced by a scaled primal state. The only cancellation of \(G_1^{-1}\) below is the exact original pairing
\(B(a_\varphi,u)=\varphi(u)\).
The current central form is \(\kappa=-B|_{J}\).

For an actual \(g\in S_4\), define the integral current images

\[
\boxed{A_g=L_1^{[3]}g,\qquad C_g=L_1L_2g\in S_1.}
\tag{3}
\]

The moving current at \(P\) and the weight-four insertion at the origin use the translated good coordinates. The fixed insertion at \(O\) has the original parameter \(z=-X/Y\). These frame choices are retained in every formula.

## Exact global mixed block

The complete actual two-point block is

\[
\boxed{
F_\varphi(g;P)
=\mathcal F_{\mathrm{CM}}(a_\varphi(P),g(O))
=aY\left(
X\,\varphi(A_g)
-\frac{\varphi(A_g+C_g)}{\beta}
\right).
}
\tag{4}
\]

This is an equality of the actual generic-fiber meromorphic block, with its original dual cap. In particular, it gives all its global OPE and residue coefficients, rather than only an ambient ideal containing them.

Here is a derivation retaining the coordinate correction. In a flat Abel coordinate \(u\), every weight-two one-point value vanishes at CM: the stress value is the weight-two derivative of the vacuum block; the primary weight-two value vanishes under the elliptic stabilizer; and translated currents have zero one-point value. Odd-weight one-point values vanish under the elliptic involution. The current zero-mode coefficient has zero trace because it is an actual zero-mode commutator.

Consequently the flat two-point block with a current and a weight-four state has only a possible fifth-order pole. Its coefficient is
\(-a\,B(a_\varphi,L_1^{[3]}g)=-a\,\varphi(A_g)\).
Its odd elliptic constant is zero. Hence

\[
\mathcal F_{\mathrm{flat}}(a_\varphi,g)
=\frac{a\,\varphi(A_g)}{24}\,\wp'''(u).
\tag{5}
\]

Likewise, for the actual weight-two state \(L_2g\), the flat current block is

\[
\mathcal F_{\mathrm{flat}}(a_\varphi,L_2g)
=\frac{a\,\varphi(C_g)}2\,\wp'(u).
\tag{6}
\]

In the retained good coordinate,

\[
\eta=e(z)\,dz,\qquad
e(z)=1+\beta z^2-5z^4+\cdots,\qquad
u=z+\frac{\beta}{3}z^3-z^5+\cdots.
\]

The characteristic-zero coordinate action on \(g\) is
\(U(u)g=g+(\beta/3)L_2g+\) vacuum terms. The vacuum terms have zero current block, so (5)–(6) give the complete coordinate correction. Finally,

\[
\wp=X+\frac{\beta}{3},\qquad
\wp'=2Y,\qquad
\wp'''=24Y\left(X+\frac{\beta}{3}\right),
\]

and \(\beta/3=-1/\beta\), proving (4). The Abel coordinate is used only to compute the actual good-coordinate block; it is not declared integral.

The [mixed-cap calculation](mixed-cm-dual-contraction.md) gives the same evaluation as a contraction of the actual integral primal CM matrix with \(G_1^{-1}\). Formula (4) shows why that contraction simplifies here: every needed row factors through the original current pairing with the actual vectors (3).

## The original resonant residue

The surviving sphere slot for a weight-four generator is \(Q(g,2;\varphi)\). Its actual fused weight-two output is \(g_2a_\varphi\), with the original physical-dual input. In the same good coordinate,

\[
\epsilon_z(v)=\frac{\beta a}{3}B(\omega,v)
\qquad(v\in V_2).
\tag{7}
\]

Indeed, \(\epsilon_z(\omega)=4n\beta a\), \(B(\omega,\omega)=12n\), and both primary weight-two states and translated currents have zero CM value. This decomposition is used only over the fraction field to evaluate the actual state.

The full Virasoro commutator gives

\[
L_2(g_2a_\varphi)
=\bigl(7g_4+3(L_1g)_3+(L_2g)_2\bigr)a_\varphi.
\]

Its three vacuum coefficients are respectively
\(\varphi(A_g)\), \(-3\varphi(A_g)\), and \(\varphi(C_g)\).
Therefore

\[
\boxed{
B(\omega,g_2a_\varphi)=\varphi(C_g-2A_g),
\qquad
\epsilon_z(g_2a_\varphi)
=-\frac a\beta\,\varphi(C_g-2A_g).
}
\tag{8}
\]

This is the complete selected OPE coefficient. It includes the actual positive-Virasoro and Hasse correction; it is not obtained by taking a coefficient of the unframed scalar block and ignoring the moving state frame.

For comparison, the coefficient of \(z^{-3}\) in the raw current-first OPE is
\(a\,\varphi(C_g-2A_g)/\beta\), with the opposite order sign. In recovering it from (4), the moving current frame contributes \(e(z)\). This explicitly accounts for the difference between a geometric function coefficient and an original VOA mode.

## Actual primary and descendant cancellation

The [CM mixed-period calculation](cm-mixed-period-saturation.md) proves that a true weight-four primary has zero full current two-point block before applying \(G_1^{-1}\). Equations (3)–(4) give this directly: \(A_g=C_g=0\). Hence all its mixed OPE, Hasse, and global polar residues with the original current-dual cap vanish.

There is also an integral projection onto the current-descendant contribution of an arbitrary \(g\in S_4\). Use

\[
D_1u=L_{-3}u,\qquad
D_2u=L_{-2}L_{-1}u,\qquad
D_3u=T^{[3]}u.
\]

The positive rows \((L_3,L_1L_2,L_1^{[3]})\) on these columns form the actual matrix

\[
\mathsf M=
\begin{pmatrix}
48n+6&10&4\\
10&24n+16&8\\
4&8&4
\end{pmatrix},
\qquad
\det\mathsf M=16(12n+1)(24n-1)\in R^\times.
\tag{9}
\]

Thus the three current vectors of this projection are integral. This is a calculation with actual modes and divided translations, not a rational primary projector or a replacement of the physical dual.

Their full mixed values follow from (4):

| Original state | \(A_g\) | \(C_g\) | Full block \(F_\varphi(g;P)\) |
| --- | --- | --- | --- |
| \(D_1u\) | \(4u\) | \(10u\) | \(a\,\varphi(u)Y(4X-14/\beta)\) |
| \(D_2u\) | \(8u\) | \((24n+16)u\) | \(a\,\varphi(u)Y(8X+8\beta(n+1))\) |
| \(D_3u\) | \(4u\) | \(8u\) | \(a\,\varphi(u)Y(4X+4\beta)\) |

The last two are integral meromorphic sections on the good curve with their original physical-dual caps. The first retains exactly the displayed \(1/\beta\) coefficient. Their resonant OPE values are even sharper:

\[
\boxed{
\begin{aligned}
\epsilon_z((D_1u)_2a_\varphi)
&=-\frac{2a}{\beta}\varphi(u),\\
\epsilon_z((D_2u)_2a_\varphi)
&=8n\beta a\,\varphi(u)\in R,\\
\epsilon_z((D_3u)_2a_\varphi)
&=0.
\end{aligned}}
\tag{10}
\]

Thus the primary channel vanishes, \(D_2\) is evaluated integrally, and the resonant \(D_3\) channel vanishes exactly. Only the \(D_1\) current-descendant direction can contribute a fractional value in this complete weight-four/current-dual block.

## Its actual wild target

The resonant map (8) lands in

\[
\frac1\beta R/R\subset\frac13R/R.
\]

Under the actual constant Bockstein identification
\([r/3]\mapsto[r]\in R/3R\), its image is

\[
\boxed{
[\epsilon_z(g_2a_\varphi)]
\longmapsto
[a\beta\,\varphi(C_g-2A_g)]
\in\beta R/3R.
}
\tag{11}
\]

This is the actual evaluated image of the resonant mixed mode, with the original dual cap. It is annihilated by \(\beta\). On the hypothetical forbidden branch \(3\nmid n,a\), the rational-integer mark \(nD/4\bmod3R\) has nonzero reduction modulo \(\beta\). Therefore no sum of the values (11), with integral retained coefficients, can cancel that mark.

There is also a coefficient-level polar map for the full block (4). At good infinity, \(X=-z/s\) and \(Y=1/s\), so

\[
sF_\varphi(g)
=a\left(-\frac{z}{s}\varphi(A_g)
-\frac{\varphi(A_g+C_g)}{\beta}\right).
\tag{12}
\]

The deck norm, with the full transported current frame, is

\[
N(sF_\varphi(g))=\beta a\,\varphi(C_g).
\tag{13}
\]

The finite state action behind (13) is explicit. If \(f\) is the good deck coordinate at \(O\), then \(U_f g=\zeta g+L_2g+\) vacuum terms, and the moving current contributes the factor \(\zeta^{-1}\). Thus the norm of \(\zeta^{-1}U_f^{-1}\) on this block is \(\beta L_2\), modulo vacuum states whose current block is zero. Equivalently, (13) follows by summing \(X\) over the actual cubic quotient, where \(NX=-\beta\).

Hence (12) defines a genuine polar class in the generic principal-part coefficient module with connecting image \([\beta a\,\varphi(C_g)]\). Multiplication by another \(s\) makes its image a multiple of \(\beta s\), which is zero in \(R[[s]]/(\beta,s)^2\). The difference between (13) and the original resonant value (11) is the retained Hasse/frame term \(-2\beta a\,\varphi(A_g)\); the two observations are not silently identified.

This constructs state-valued resonant and polar maps from the full weight-four/current-dual block. These specified projections have no nonzero \(sR/\beta R\) component in this normalization. A point-dependent polar coefficient must be inserted before the trace and is not covered by this component claim. Higher dual-grade blocks are likewise not assigned the same restriction.


## The actual sphere primitives and their global polar correction

The [mixed-period source](cm-mixed-period-saturation.md) supplies actual integral primitives for the remaining current-descendant sphere slots. Put \(r=\varphi(u)\) and

\[
J=Q(\omega,0;\varphi\circ u_0).
\]

With the original state and literal-dual labels, define

\[
\begin{aligned}
\mathcal A&=1\cdot u\otimes\omega\otimes\varphi\otimes\mathbf1,\\
\mathcal B_0&=z_2^2\omega\otimes\omega\otimes\varphi_0\otimes\mathbf1,\\
\mathcal C_1&=\frac{z_2^2}{z_1-z_2}\,
T\omega\otimes u\otimes\varphi\otimes\mathbf1,\\
\mathcal C_2&=\frac{z_2^2}{z_1-z_2}\,
\omega\otimes Tu\otimes\varphi\otimes\mathbf1.
\end{aligned}
\]

Their complete residue differentials are

\[
\begin{aligned}
d\mathcal A&=J,\qquad
d\mathcal B_0=2Q(\omega,1;\varphi_0),\\
d\mathcal C_1&=-Q(L_{-3}u,2;\varphi)-J
-2rQ(\omega,1;\varphi_0),\\
d\mathcal C_2&=-Q(L_{-2}Tu,2;\varphi)-J.
\end{aligned}
\]

Therefore

\[
\boxed{
\begin{aligned}
Q(L_{-3}u,2;\varphi)
&=d(-\mathcal C_1-\mathcal A-r\mathcal B_0),\\
Q(L_{-2}Tu,2;\varphi)
&=d(-\mathcal C_2-\mathcal A),\\
Q(T^{[3]}u,2;\varphi)&=0.
\end{aligned}}
\tag{14}
\]

No inverse of three occurs. Their accepted sphere cyclic-cube periods consequently vanish. Equation (14) does not set the isolated value \(-2a\varphi(u)/\beta\) in (10) equal to zero: the other endpoint and marked stress rows are part of the primitive.

For globalization, every scalar kernel is multiplied into the original two-current coefficient before taking any residue. If a retained polar coefficient is \(K\), the evaluation of a primitive face is exactly

\[
\boxed{
\operatorname{Res}_t K(t)\,\mathcal F_{\mathrm{face}}(t)\,\eta(t),
}
\tag{15}
\]

where \(\mathcal F_{\mathrm{face}}\) is the actual coordinate-corrected CM block with the same primal, physical-dual, and vacuum labels. Diagonal faces use the complete OPE coefficients; endpoint faces use the original adjoint actions. Every new pole of \(K\) supplies an additional term in (15). Thus multiplication of (14) by \(K\) is not treated as a chain map.

The original mixed degree-four faces in (15) are fully given by (4) and (8). The other rows of (14) retain their actual current/stress blocks and the factor \(r=\varphi(u)\). In particular, all the regular translation-current rows already cancel by
\([T+L_0,J_1(v)]=0\), while a polar row retains
\([T+L_0,J_K(v)]=-J_{D_xK}(v)\).
This is the complete derivative contact attached to (14); it is not deleted by the vanishing sphere period.

## Complete zero and first CM orbit row

The [complete mixed CM orbit calculation](ternary-resonant-return.md#complete-mixed-cm-orbit) can now be applied with actual state values. Put

\[
u_i=\varphi_i(A_{g_i}),\qquad
w_i=\varphi_i(C_{g_i}),\qquad
F_i=aY\left(Xu_i-\frac{u_i+w_i}{\beta}\right).
\]

Trace over the three roots of
\(X^3+\beta X^2-X-Y^2=0\), keeping the common \(Y\) and the invariant differential \(\eta=dX/(2Y)\). The full zero-jet row is

\[
\boxed{
\operatorname{Tr}_{\mathrm{orb}}(F_1F_2F_3)
=a^3Y^3\left(
3Y^2\prod_i u_i
+\frac{\prod_i u_i+\prod_i w_i}{\beta}
\right).
}
\tag{16}
\]

The full first-jet row is

\[
\boxed{
\operatorname{Tr}_{\mathrm{orb}}
\partial_\eta(F_1F_2F_3)
=-a^3Y^2(11Y^2-\beta)
\sum_i u_i\prod_{j\ne i}w_j.
}
\tag{17}
\]

These are evaluated identities for the original mixed blocks, not coefficient-only replacements. They follow by expanding the cubic polynomial in \(X\) and using the actual Newton sums of the good quotient.

Equation (17) cancels every \(\beta\)-denominator. For equal retained inputs it becomes
\[
-3a^3Y^2(11Y^2-\beta)u\,w^2,
\]
so this complete first-jet orbit is divisible by three. Equation (16), however, retains the displayed \(1/\beta\) term. The first-jet cancellation does not integralize an arbitrary full polar residue.

For an orbit-constant local polar kernel
\[
K(t)=k_{-2}t^{-2}+k_{-1}t^{-1}+\cdots,\qquad
\eta=(e_0+e_1t+\cdots)\,dt,
\]
and a regular mixed block \(F=F_0+tF_1+\cdots\), the complete residue is

\[
\boxed{
e_0k_{-2}F_1+
(e_0k_{-1}+e_1k_{-2})F_0.
}
\tag{18}
\]

The corresponding orbit trace uses both (16) and (17), with the actual coordinate conversion between \(F_1\) and \(\partial_\eta F\). Point-dependent kernel coefficients remain inside the trace. For a singular OPE the full finite rule is
\[
\operatorname{Res}(KF\eta)
=\sum_{\ell+m+j=-1}k_\ell F_m e_j.
\tag{19}
\]
This retains every higher pole and descendant row required by the primitive (14).

## The original cover normalization is still present

The ternary branch also supplies the actual integral collective kernel
\[
\delta X(x,q)=\frac{X(x^3,q^3)-X(x,q)^3}{3}.
\]
Its nodal expression is
\[
\delta X(x,0)
=-\frac{x^4(2x^2-x+2)}
{(x-1)^6(x^2+x+1)^2}.
\tag{20}
\]

At a nonidentity generic \(\mu_3\)-point \(x=\xi(1+t)\), its double and simple principal coefficients are both \(1/27\). Combining with \(d\log x=dt/(1+t)\) gives the first-jet contribution \(F_1/27\) for a regular fully framed scalar block. The state-frame derivative is part of \(F_1\); it cannot be replaced by the derivative of an unframed state coefficient.

Accordingly, the complete cap of three retained factors includes the exact term
\[
\boxed{
\frac1{27}\sum_i (D F_i)(\xi)
\prod_{j\ne i}F_j(\xi),
}
\tag{21}
\]
with all frame terms and any additional zeroth contacts retained. For equal factors it is \(F^2DF/9\). The collective kernel is integral on its full pole divisor, but its separate generic-disc coefficients in (21) are not individually integral.

The good-CM orbit in (16)–(17) is not identified with these Tate \(\mu_3\)-caps. Such a comparison must retain the original attachment coordinate
\[
q_{\mathrm{node}}=a_{\mathrm{node}}Y,\qquad
a_{\mathrm{node}}^2=-3\beta.
\]
Each actual state insertion of conformal weight \(w\) at that attachment contributes its original factor \(a_{\mathrm{node}}^{-w}\). A first derivative in the original node parameter contributes the corresponding additional inverse scale. The literal dual and residue-dual legs retain their complete opposite transport. Pairing a jet with its residue dual cancels its coefficient-coordinate scale; it does not automatically cancel an unpaired physical-state factor.

Thus neither the factor three in the equal-input version of (17), nor the integrality of its good-coordinate polynomial, cancels the \(1/27\) in (21) or the original node frame powers without an actual source comparison. Equations (15), (18), and (19) are the prescribed global polar-residue operations on the primitives (14); they keep exactly those normalization costs.

## Remaining selected collision

The exact results now eliminate the true primary-four/current block and the two integrally evaluated current-descendant directions. The remaining isolated \(L_{-3}\)-current cap is explicit, and its sphere period has the integral primitive (14). Its globalization still has the kernel-derivative and new-pole terms (15)–(21).

The complete first CM orbit jet has an additional evaluated cancellation, while the zero CM jet retains a \(1/\beta\) contact. For the unscaled good-coordinate resonant block, its fractional class lies in \(\beta R/3R\). This restriction is not promoted through the original nonunit frame or the \(1/27\) pole coefficient without the required comparison.

Higher dual-grade rows remain actual contractions
\(\operatorname{Tr}(G^{-1}F_{\mathrm{sel}})\bmod R\)
of the combined CM matrices, as constructed in [the mixed-cap note](mixed-cm-dual-contraction.md). Complete adjoint differences and original cyclic mode paths cancel there, but no theorem makes the remaining combined matrix divisible by its original Gram matrix.

The source-compatible global cancellation of \(nD/4\bmod3R\) has not been established. The surviving contacts are now specified mixed OPE rows with their full zero/first jets, polar coefficients, and original frame powers, rather than an unspecified extension of the primal evaluator.
