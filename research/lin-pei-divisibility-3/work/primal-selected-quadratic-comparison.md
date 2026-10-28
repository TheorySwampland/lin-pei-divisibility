# A marked primal-to-selected quadratic chain comparison

Research date: 2026-10-28. There is an actual finite marked Gram subcomplex whose complete OPE map carries the primal second characteristic coefficient to the original selected quadratic function. It retains the original critical coevaluation and its literal physical dual. Its marked two-torsion resolution maps to the full selected current cone and the secondary \(H_1\) target.

The extension obstruction is explicit: the OPE adjoint of each individual critical rank-one projector lies outside the selected coefficient module, although their sum is the trace state. The missing conductor has a physical linking functional whose value is the residual half-class. Thus the aggregate chain comparison does not extend to all literal-dual creator endpoints by linearity.

The unit [ENTRY.md](../ENTRY.md) was reread in full, including after the recovery instruction. The companion [creator comparison](creator-selected-quadratic-chain.md) gives the doubled creator map, its actual product extension, the exchange-Casimir term, and the coherent vacuum boundary. This bounded record adds no new exploration or audit. These are author derivations awaiting independent review; no vanishing theorem is claimed.

## One simultaneous primal order

Work over the accepted dyadic DVR \(R\), with fraction field \(K\), on the residual branch
\[
n\ \text{odd},\qquad D=\dim V_n=2d>0.
\]
The original invariant form obeys \(B(\omega,\omega)=12n\).

Increase the finite scaling integer in the same simultaneous primal refinement so that every nonconformal strong generator lies in \(12S_{\mathrm{old}}\). Keep \(\omega\) unscaled. Then
\[
S_h\subset\operatorname{Vir}^{\mathrm{ord}}_{R,h}(\omega)
+12S_{\mathrm{old},h}\qquad(h>0).
\]
The ordinary positive-grade Virasoro Gram form has a factor \(c/2=12n\): commuting modes to the vacuum requires a central contraction, whose coefficient is
\[
\frac c{12}(m^3-m)=\frac c2\binom{m+1}{3}.
\]
All other coefficients are integral, and the Hasse derivative formula preserves the ordinary mode span. The old seed has integral form. Consequently
\[
\boxed{B(S_h,S_h)\subset12R\quad(h>0),\qquad
B(\omega,S_2)\subset12R.}
\tag{1}
\]
In particular \(S_2\subset R\omega+12S_{\mathrm{old},2}\) is even.

This is a finite choice in the same order construction, compatible with the [refined primal law](mixed-characteristic-ward-relation.md#a-quadratic-law-on-the-finite-primal-carrier) and the cofinite model finite over \(R[\omega]\). It is not an intersection overorder. The original functional dual remains distinct from the primal lattice.

## The complete physical OPE map

Put \(P=S_n\), \(E=\operatorname{End}_R(P)\), and \(M=S_2\). The original Gram map is
\[
\mu:P\otimes P\longrightarrow E,\qquad
\mu(u\otimes v)(w)=uB(v,w).
\tag{2}
\]
It is an isomorphism over \(K\), and (1) gives
\[
\mu(P\otimes P)\subset12E\subset2E.
\]

Retain the complete node OPE map
\[
f_0(X)(a)=\operatorname{Tr}_P(Xa_1),
\]
\[
f_1(u\otimes v)=
(-1)^n\sum_{j,k\ge0}(-1)^j
(L_1^{[k]}u)_{2n-j-k-3}L_1^{[j]}v.
\tag{3}
\]
With \(\beta(a)=B(a,-)\), it satisfies
\[
\beta f_1=f_0\mu,\qquad
\Phi=\beta_K^{-1}f_0=f_1\mu_K^{-1},\qquad
\boxed{\Phi(I_P)=\tau=\frac D{12}\omega.}
\tag{4}
\]
These are the actual maps of [the complete node comparison](marked-vacuum-determinant-descent.md#the-complete-source-and-its-normalization), including every divided positive Möbius correction.

Use the actual bounded modules
\[
e=\omega/12,\qquad L_e=S+U_{\mathrm{modes}}(S)e,\qquad
M_D=S+DL_e.
\]
Their full supplied mode/Hasse closure is understood. Since \(D=2d\),
\[
M_D\subset\tfrac12S,\qquad 2M_D\subset S,\qquad
b=2\tau=\frac d3\omega\in S.
\tag{5}
\]

## The actual marked Gram subcomplex

Let
\[
c_P=\sum_i u_i\otimes u^i,\qquad B(u^i,u_j)=\delta_{ij},
\]
be the original physical coevaluation. Thus \(u^i\) realizes the literal functional dual, and \(\mu_K(c_P)=I_P\). Neither \(c_P\) nor \(2c_P\) is declared primal.

Define finite lattices
\[
\boxed{
F_1^{\mathrm{mark}}=P\otimes P+R(2c_P),\qquad
F_0^{\mathrm{mark}}=\mu(P\otimes P)+RI_P,
}
\tag{6}
\]
with differential \(\mu_K\). Since \(f_1(2c_P)=2\tau=b\), the complete OPE gives an integral chain map
\[
\boxed{
F^{\mathrm{mark}}\xrightarrow{(f_1,\Phi)}
[S_2\longrightarrow M_{D,2}].
}
\tag{7}
\]
For \(X=\mu z+aI_P\), its image is \(f_1z+a\tau\). Independence of the decomposition follows from the already defined \(K\)-linear map \(\Phi\), rather than a choice of splitting.

The marked resolution \(K_2=[R\xrightarrow2R]\) maps to (6) by
\[
1\longmapsto2c_P\quad\text{in degree one},\qquad
1\longmapsto I_P\quad\text{in degree zero}.
\tag{8}
\]
Its composite with (7) is exactly \((b,\tau)\).

Moreover,
\[
\boxed{H_1(F^{\mathrm{mark}})=0,\qquad
H_0(F^{\mathrm{mark}})\simeq R/2R.}
\tag{9}
\]
The first assertion uses injectivity of the generic Gram map. For the second, its quotient is
\[
\frac{\mu(P\otimes P)+RI_P}
{\mu(P\otimes P)+2RI_P}.
\]
A relation \(aI_P\in\mu(P\otimes P)\subset2E\) forces \(a\in2R\). The class of \(I_P\) therefore gives (9), and (8) is a quasi-isomorphism.

This is a genuine marked physical subcomplex. It is not claimed closed under every current transition or to contain the individual creator projector columns.

## The original quadratic laws on this source

For an actual finite matrix \(X\), let \(e_2(X)\) be its second characteristic coefficient. Since every differential image in (6) is even, the integral exterior polarization identity shows that
\[
Q_F([X])=e_2(X)\pmod{2R}
\]
is well defined on (9). Explicitly,
\[
\boxed{Q_F([\mu z+aI_P])=a^2\binom D2\pmod{2R}.}
\tag{10}
\]
This law is the restriction of the actual matrix characteristic coefficient; it is not defined by assigning the desired selected number.

The selected module is integral for \(B\), and \(S_2\) is even. Hence
\[
Q_{\mathrm{phys}}([x])=nB(x,x)\pmod{2R}
\tag{11}
\]
is well defined on \(M_{D,2}/S_2\). Under (7), it is
\[
Q_{\mathrm{phys}}([\Phi(\mu z+aI_P)])
=a^2nB(\tau,\tau)=a^2\frac{n^2d^2}{3}\pmod{2R}.
\]
The coefficients agree because
\[
\binom{2d}{2}-\frac{n^2d^2}{3}
=d(d-1)+\frac{3-n^2}{3}d^2\in2R.
\tag{12}
\]
Only the integers \(n,d\) are used in this parity argument. It remains valid after multiplication by arbitrary \(a^2\in R\); Frobenius is not replaced by the identity on \(R/2R\).

Thus the actual chain map (7) induces a marked quadratic comparison on zeroth homology. The map was constructed from the OPE before (12) calibrated its quadratic values.

Its relation to the refined primal law is restricted but concrete. The actual state \(\omega\) has critical packed operator \(nI_P\). The corrected \(\Xi_H\) has operator \(fI_P+4E\), \(f=n(2n+1)\), hence the same selected characteristic value modulo two. These selected columns are covered by (6)–(12). No map from the entire primal current quotient into \(F^{\mathrm{mark}}\) is inferred.

On the residual odd-\(d\) branch the common quadratic value can be nonzero. This comparison identifies the obstruction; it does not null-homotope it.

## The physical Gram cell and the secondary target

The target of (7) has an integral map to the original conformal Gram cell
\[
K_{12n}=[R\omega\xrightarrow{12n}R\omega^*],
\]
with scalar components
\[
\boxed{
j_1(x)=\frac{B(\omega,x)}{12n},\qquad
j_0(y)=B(\omega,y).
}
\tag{13}
\]
The first is integral by (1) and \(n\in R^\times\); the second is integral because \(M_D\subset S^\#\). Their chain identity is \(12n\,j_1=j_0i\).

The composite with the OPE has
\[
j_0\Phi(X)=n\operatorname{Tr}X,\qquad
j_1f_1(z)=\frac{\operatorname{Tr}\mu_K(z)}{12}.
\tag{14}
\]
The second expression is integral on primal tensors by (1), and on \(2c_P\) it is \(D/6=d/3\). Thus the actual \(K_2\)-map to the physical Gram cell has
\[
\boxed{f_0=nD,\qquad f_1=d/3,\qquad
(12n)(d/3)=2nD.}
\tag{15}
\]
The physical factor \(12n\) has not been removed.

The grade-two complex in (7) also includes directly into the full current cone
\[
\mathsf E_D=\operatorname{Cone}
(\mathsf C(S)\to\mathsf C(M_D)).
\]
It uses zero-current degree in \(M_D\) and the shifted primal term in degree one. The actual all-degree homotopy is
\[
H(y,x)=(0,\nabla\mu_2y),\qquad dH+Hd=2\nabla.
\tag{16}
\]
The marked map (8) therefore gives exactly \(h=\nabla b\).

The evaluated target remains
\[
\mathsf T_4=[A/4A\longrightarrow(\tfrac12A)/2A],
\qquad H_1(\mathsf T_4)=2A/4A.
\]
The complete trace-state adjunction and raw Ward identity give
\[
\boxed{[q^n]\mathsf Z(h)=2nB(\tau,\tau)\in2R/4R.}
\tag{17}
\]
Dividing this retained degree-one class by four gives
\[
\frac n2B(\tau,\tau)=\frac{n^2D^2}{24}\pmod R.
\]
This passes through actual chain maps and the original homotopy, rather than comparing separately assigned scalars.

Equation (17) concerns the specified marked column. The ordinary homotopy scales linearly in \(a\), whereas (10)–(11) scale by \(a^2\). It is not automatically a natural quadratic transgression for arbitrary arithmetic coefficients. A derived quadratic comparison must retain this distinction and any Artin–Schreier term.

The compatible [precision-eight quotient](selected-half-rotation-extension.md#a-compatible-quotient-carrying-the-original-selected-quadratic-function) can be used with the same source maps: \(I=4S+J_8\), \(J=I\cdot M_D\), and \(B(J_8,S)\subset8R\) give \(B(J,M_D)\subset2R\). The original selected quadratic function, \(\mu_2\), (16), and \(\mathsf T_4\) then descend together. The central cutoff can retain every specified grade. No binary module finiteness, perfectness, or higher-current finiteness is asserted.

## Individual original-dual creator columns do not fit

Choose critical basis states \(u_i\) and their literal functionals \(\varphi_i\). Set
\[
E_{ij}(v)=\varphi_j(v)u_i,\qquad a_i=\Phi(E_{ii})\in S_2^\#.
\tag{18}
\]
These are the complete OPE adjoints, with every correction in (3).

Since \(\omega_1=nI_P\),
\[
\boxed{B(\omega,a_i)=n.}
\tag{19}
\]
But
\[
M_{D,2}\subset\tfrac12S_2,\qquad
B(\omega,M_{D,2})\subset6R\subset2R.
\tag{20}
\]
Therefore
\[
\boxed{a_i\notin M_D\quad\text{for every }i.}
\tag{21}
\]
This is a degree-zero obstruction. A higher homotopy cannot make a proposed degree-zero value belong to its stated target.

The aggregate nevertheless lands:
\[
\sum_i a_i=\Phi(I_P)=\tau.
\]
The comparison thus distinguishes the trace sum from its individual original-dual constituents. It cannot be extended to all creator endpoints by simply applying \(\Phi\).

This does not erase the known scalar boundary. The genuine chains
\[
h_i=[u_i;-1;\varphi_i;\mathbf1]
\]
have critical projector \(E_{ii}\) and reverse vacuum return. Two such rows have \(e_2=-3\) and even characteristic linear trace, as in [the literal-dual boundary witness](mixed-characteristic-ward-relation.md#the-physical-gram-factor-and-the-literal-dual-boundary). Their shared vacuum cross return remains part of the exterior counterterm.

## The missing conductor has an actual linking value

Let \(N\) be the actual \(S\)-module generated by \(M_D\) and the finite set \(\Phi(E_{ij})\), with the supplied Hasse/coordinate closure. These finitely many states have a common denominator; integral original operations retain that bound. Thus \(N\) is a bounded submodule of \(S^\#\), not a chosen perfect replacement.

Because \(B(M_D,M_D)\subset R\), the physical selected pairing defines
\[
\boxed{
\lambda_\tau:N/M_D\longrightarrow K/R,\qquad
[x]\longmapsto nB(\tau,x)\pmod R.
}
\tag{22}
\]
It is a linking functional on this actual coefficient extension. No perfection or current invariance is asserted.

For each diagonal creator adjoint,
\[
\boxed{
\lambda_\tau([a_i])=\frac{n^2D}{12}
=\frac{n^2d}{6}\pmod R.
}
\tag{23}
\]
This follows directly from \(\tau=(D/12)\omega\) and (19), equivalently from the original trace adjunction applied to \(o(\tau)|_{V_n}\).

The selected physical value satisfies
\[
\frac{n^2D^2}{24}-\lambda_\tau([a_i])
=\frac{n^2d(d-1)}6\in R.
\tag{24}
\]
Hence every missing diagonal creator column detects the same half-class. It is nonzero for odd \(d\). This uses only integer parity and retains the full arithmetic coefficient ring.

Adding the literal endpoints therefore creates a nonintegral physical cross pairing on the residual branch. Any enlarged-source comparison must carry \(N/M_D\) and (22); it cannot retain the old integral quadratic carrier while pretending that these endpoints were already inside it.

## The creator square and vacuum term

The companion gives the actual doubled creator map. For \(h=\sum_i h_i\), \(r=dh=c_n-Dc_0\), its subcomplex generated by \(2h,r\) maps by
\[
r\longmapsto\tau,\qquad 2h\longmapsto2\tau.
\]
Its product extends to the undoubled aggregate creator square through the bounded two-insertion resolution, with nullhomotopy \(Y(\tau,z)\tau\). This still does not include the individual values excluded by (21).

Before any scalar trace, the original physical exterior coevaluation contains the exchange term
\[
\frac12\left(
\tau\otimes\tau-
\sum_{i,j}\Phi(E_{ij})\otimes\Phi(E_{ji})
\right).
\tag{25}
\]
The aggregate product supplies only the first term. The second retains the exchange-Casimir field and the original dual conductors; it is not replaced by a rank.

The [derived creator lift](undoubled-creator-comparison.md) additionally retains the vacuum Tate residue and its natural-current obstruction. Under the ordinary vacuum section into \(\mathsf E_D\), the vacuum is an actual boundary, with the half-rotation correction \(2\omega\) included. Its physical quadratic contribution is nevertheless \(n/2\bmod R\). The companion records the coherent periodic chain formula. A relative quadratic boundary datum is required; assigning \(n/2\) to an ordinary zero class would bypass that homotopy.

## Exact remaining scope

The positive result is (7): an actual marked Gram chain map with the literal \(K_2\) realization, agreement of the actual quadratic laws on its marked zeroth homology, and comparison to the original physical Gram cell and secondary \(H_1\) column. The original OPE, dual coevaluation and conductors, physical \(12n\), both vacuum factors \(P(q)P(-q)\), transpose endpoints, and true two-critical-leg center \(2n\) remain.

Its missing extension is concrete. It must include the original-dual columns outside \(M_D\), the linking value (23), the exchange term (25), the odd creator boundary, and the primal vacuum's quadratic contribution. The higher current and equivariance corrections of the exterior source must map coherently with them. The finite marked comparison does not prove full mixed scalar invariance, which is already false, or a selected quadratic nullhomotopy.
