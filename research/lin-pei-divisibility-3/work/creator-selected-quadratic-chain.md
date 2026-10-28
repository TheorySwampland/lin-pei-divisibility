# The creator exterior source and the selected physical cone

Research date: 2026-10-28. The doubled literal critical creator interval maps integrally to the selected physical cone. Its product extends further: the full undoubled creator square has an explicit integral chain map and nullhomotopy in the actual bounded two-insertion complex. Separate-factor sphere collisions give the corresponding degree-two comparison with tensor-VOA creators. The extension to the full exterior source has two specific additional requirements: individual trace-adjoint legs lie outside the selected module, and the physical exterior coevaluation retains an exchange-Casimir field.

There is also an explicit derived vacuum comparison with the selected half-rotation cone. It is nullhomotopic, with its stress contact retained. Consequently this map cannot carry the nonzero primal vacuum half-cap without an additional relative quadratic boundary term. These are source-level maps and obstructions, rather than a further scalar comparison of the two selected values. No universal vanishing theorem is proved. The new derivations await independent review.

The unit [ENTRY.md](../ENTRY.md) was reread in full. The accepted source is the [complete exterior correction](quadratic-exterior-descent.md), and the target is the [selected cone and product nullhomotopy](dual-half-rotation-bockstein.md). Work is over the actual dyadic coefficient ring, with odd \(n\) and \(D=2d\).

## Source and target

Let \(P=S_n\), with its original coevaluation \(c_n=\sum_i\varphi_i\otimes u_i\). Its actual sphere primitive is

\[
h_n=\sum_i[u_i;-1;\varphi_i;\mathbf1],\qquad
d h_n=c_n-Dc_0.
\]

The target retains \(e=\omega/12\), \(\tau=De\), \(M_D=S+DL_e\), and the literal cyclic map

\[
K_2=[R\xrightarrow{2}R]\longrightarrow
\operatorname{Cone}\bigl(\mathsf C(S)\to\mathsf C(M_D)\bigr),
\qquad 1_0\mapsto\tau,\quad 1_1\mapsto2\tau.
\]

The two-insertion nullhomotopy is the actual field \(Y(\tau,z)\tau\). Its fourth-pole coefficient is \(B(\tau,\tau)=nd^2/3\), with the original normalization \(B(\omega,\omega)=12n\). All comparisons below must preserve this physical product and the original dual endpoints.


## The doubled literal creator interval

Retain the full two-point sphere residue complex and its original dual endpoints. Its first differential is
\[
d[a;m;\varphi;v]
=\varphi\otimes a_mv-(\varphi a_m)\otimes v.
\tag{1}
\]
This is the residue convention of [Cardoso–van Ekeren–Guzman–Heluani, §4, equation (4.2)](https://arxiv.org/html/2408.06444v1#S4). The integral calculations below use the established seed and the literal coefficient formula, without importing a characteristic-zero homology-vanishing statement.

Assume \(D>0\); the zero-dimensional case has no selected mark. Put
\[
r=c_n-Dc_0,\qquad h=h_n,\qquad dh=r.
\]
The actual subcomplexes
\[
J=[Rh\xrightarrow{\,1\,}Rr],\qquad
J_2=[Rk\xrightarrow{\,2\,}Rr],\qquad k=2h,
\tag{2}
\]
map to the full sphere source by their displayed literal chains. Their degree-zero generator still has its shared vacuum endpoint \(-Dc_0\). The current \(h\) has not been replaced by a formal scalar generator before its differential is taken.

Let
\[
\Theta(\varphi\otimes v)(a)=\varphi(o(a)v),\qquad a\in S_2,
\]
with its value interpreted in \(S_2^\#\) using the original physical form. The complete trace-state identity gives
\[
\Theta(r)=\Theta(c_n)-D\Theta(c_0)=\tau.
\tag{3}
\]
Here \(\Theta(c_0)=0\), because a positive-weight state has zero zero mode on the vacuum. This is different from the physical vacuum norm \(B(\mathbf1,\mathbf1)=1\).

There is an actual integral chain map
\[
\boxed{
f:J_2\longrightarrow [S\hookrightarrow M_D],\qquad
f_0(r)=\tau,\qquad f_1(k)=b=2\tau=\frac d3\omega.
}
\tag{4}
\]
The differential identity is \(\iota b=2\tau\). Both columns are the original selected states, and the source column \(k\) is the original current \(2h_n\). The coefficient complex on the right maps to the full current cone by its zero-current terms, so (4) also gives a map to that cone.

The source saturation is recorded by
\[
0\longrightarrow J_2\longrightarrow J
\longrightarrow (R/2R)[1]\longrightarrow0.
\tag{5}
\]
An extension of (4) to \(J\) with the prescribed degree-zero column exists in the coefficient complex exactly when \(\tau\in S\): its value on \(h\) would have to be a primal lift of \(\tau\). On the branch where \(d\) is a unit, the conformal projection
\[
p_\omega(x)=\frac{B(\omega,x)}{12n}
\]
takes \(S_2\) into \(R\), while
\[
p_\omega(\tau)=\frac D{12}=\frac d6\notin R.
\]
Thus no such coefficient-level extension exists on that branch. This does not exclude a correction using additional genuine current chains in the full current cone. It identifies exactly the extension represented by the doubled creator source.

## An undoubled quadratic extension in the actual product target

Write
\[
\mathcal P=[L_e\xrightarrow{\,12\,}L_e]((z)),\qquad
t(z)=Y(\tau,z)\tau.
\]
The accepted bounded product gives \(t(z)\in L_e((z))\) when \(D=2d\). Its proof uses the actual inclusion \(Y(M_D,z)M_D\subset L_e((z))\), not a declaration that an arbitrary inverse-Gram contraction is integral.

The tensor differential in \(J^{\otimes2}\) is
\[
\begin{aligned}
d(h\otimes r)&=r\otimes r,\\
d(r\otimes h)&=r\otimes r,\\
d(h\otimes h)&=r\otimes h-h\otimes r.
\end{aligned}
\tag{6}
\]
Define the following mixed degree-zero, degree-one and degree-two maps:
\[
\boxed{
\begin{aligned}
\Phi_0(r\otimes r)&=12t(z),\\
\Phi_1(h\otimes r)&=t(z),&
\Phi_1(r\otimes h)&=t(z),\\
\Phi_2(h\otimes h)&=0.
\end{aligned}}
\tag{7}
\]
They form an integral chain map
\[
\Phi:J^{\otimes2}\longrightarrow\mathcal P.
\]
Indeed \(12\Phi_1=\Phi_0d\), and the two terms of \(\Phi_1d(h\otimes h)\) cancel. The degree-one homotopy
\[
\boxed{\mathcal K_0(r\otimes r)=t(z),\qquad \mathcal K_1=0}
\tag{8}
\]
satisfies \(\Phi=d\mathcal K+\mathcal Kd\).

The restriction of (7) to \(J_2^{\otimes2}\) is precisely the earlier selected product map:
\[
\begin{array}{c|c}
\text{literal creator column}&\text{actual product column}\\ \hline
r\otimes r&12t\\
2h\otimes r&2t\\
r\otimes2h&2t\\
4h\otimes h&0 .
\end{array}
\tag{9}
\]
Thus the quadratic product extends to the undoubled aggregate creator square even when its linear map (4) cannot extend. The extra integrality is the established product bound on \(M_D\), and every value in (7) is an actual OPE field.

The Koszul flip exchanges the two mixed degree-one columns and negates \(h\otimes h\). On the output field use the original skew-symmetry operator
\[
\iota_z(f)(z)=e^{zT}f(-z).
\]
The Hasse expansion is coefficientwise finite on Laurent fields of bounded pole order. The VOA identity gives \(\iota_z(t)=t\). Hence (7) and (8) respect this exchange action. In particular the fourth-pole coefficient is
\[
\mathcal K_3(r,r)=B(\tau,\tau)\mathbf1
=\frac{nd^2}{3}\mathbf1.
\tag{10}
\]
Its norm class is still the previously specified class \(nB(\tau,\tau)\bmod2R\). An integral product nullhomotopy is not a vanishing theorem for that secondary evaluation.

For clarity, the differential \(12\) in \(\mathcal P\) is the denominator in the bounded two-insertion resolution. It is not a substitution for the physical conformal Gram differential \(12n\). Equation (10) was computed with \(B(\omega,\omega)=12n\).

The source enlargement itself retains a second torsion layer. The quotient
\[
Q=J^{\otimes2}/J_2^{\otimes2}
\]
has
\[
Q_2=R/4R,\qquad Q_1=(R/2R)^2,\qquad Q_0=0,
\]
and
\[
d_2(\bar a)=(-\bar a,\bar a).
\tag{11}
\]
Consequently \(H_2(Q)=2R/4R\) and \(H_1(Q)=R/2R\). The lift \(2h\otimes h\) of its degree-two class has boundary
\[
r\otimes k-k\otimes r
\tag{12}
\]
in \(J_2^{\otimes2}\). The map (7) sends this actual mixed difference to zero by equality of its two OPE columns; it does not erase the source extension (11).

## A literal degree-two comparison with tensor creators

The tensor-square source above has a concrete comparison to the actual sphere complex of \(S\otimes S\). Let \(u,v\) be homogeneous primal states and let \(\alpha,\beta\) be original functionals supported in their respective grades. Put
\[
A=u\otimes\mathbf1,\quad B=\mathbf1\otimes v,\quad
\varphi=\alpha\otimes\beta,\quad
p=\varphi\otimes(u\otimes v).
\]
In the tensor-VOA sphere complex take the actual diagonal-pole cell
\[
\mathcal B(u,v;\alpha,\beta)=
\frac{A\otimes B\otimes\varphi\otimes
(\mathbf1\otimes\mathbf1)}
{z_2(z_1-z_2)}.
\tag{13}
\]
Write \(c(v,\beta)=\beta\otimes v\), \(h(u,\alpha)=[u;-1;\alpha;\mathbf1]\), and let \(\operatorname{sh}\) insert a first-factor current as \(u\otimes\mathbf1\), or a second-factor current as \(\mathbf1\otimes v\), with the other endpoint retained. The full sphere differential gives
\[
\boxed{
\begin{aligned}
d_2\mathcal B(u,v;\alpha,\beta)
={}&-\mathsf H(p)\\
&+\operatorname{sh}\bigl(h(u,\alpha)\otimes c(v,\beta)\bigr)\\
&+\alpha(u)\operatorname{sh}
 \bigl(c_0\otimes h(v,\beta)\bigr).
\end{aligned}}
\tag{14}
\]
Here \(\mathsf H(p)=[u\otimes v;-1;\alpha\otimes\beta;
\mathbf1\otimes\mathbf1]\) is the original tensor creator.

Equation (14) retains all five residue families before simplifying. The collision is \(A_{-1}B=u\otimes v\). The positive modes of \(A\) on the vacuum vanish. The remaining higher dual returns vanish in this particular cell because \(\alpha A_{-j-1}\) would have first-factor input grade \(-j\) for \(j>0\), and \(\beta B_{-j-2}\) would have second-factor input grade \(-j-1\) for \(j\ge0\). These are actual factor-grade vanishings, not truncations of the full modes. The two surviving endpoint terms are exactly those displayed in (14).

This comparison applies in particular to all critical equal-grade matrix units and their literal duals. For mismatched factor grades one must retain the extra residue families; (14) is not asserted for those cells without their contacts. The [general collision transfer](exterior-collision-relation.md) supplies the corresponding original-dual correction terms.

The external product itself has an explicit degree-two lift: two separate-factor current insertions with kernel \(z_1^m z_2^\ell\) give the tensor differential with its Koszul sign. Their mutual OPE is regular and this kernel has no diagonal pole, so the collision residue is zero. Thus the aggregate interval square, the tensor current source, and its creator primitive are compared by genuine degree-one and degree-two chains. This construction does not yet provide an integral target for every trace-adjoint matrix-unit leg.

## The individual physical leg cannot enter the selected module

The obstruction is already visible in degree zero. On the conformally saturated seed,
\[
S_2=R\omega+12nS_2^{\mathrm{old}},\qquad
B(\omega,S_2)\subset12nR.
\]
Since \(M_D\subset\tfrac12S\),
\[
\boxed{B(\omega,(M_D)_2)\subset6nR\subset2R.}
\tag{15}
\]
Let
\[
t_{ij}=\Theta(\varphi_i\otimes u_j)\in S_2^\#.
\]
These are the original physical trace-adjoint legs. Their conformal matrix coefficient is
\[
B(\omega,t_{ij})
=\varphi_i(L_0u_j)=n\delta_{ij}.
\tag{16}
\]
For every diagonal label, (16) is a unit, whereas every vector in (15) has even coefficient. Therefore
\[
\boxed{t_{ii}\notin M_D\quad\text{for every critical creator label }i.}
\tag{17}
\]
Adding a primal state cannot repair this failure, because \(S\subset M_D\). This is a conductor obstruction for the literal dual endpoint, not a statement about the parity of its trace after summation.

The complete sum nevertheless satisfies
\[
\sum_i t_{ii}=\tau\in M_D.
\]
That is exactly why (4) and (7) exist on the selected aggregate. The [selected current cone](selected-half-rotation-extension.md) and the aggregate creator map do not assert an integral map on every individual \(h_i\). A correction that changes the full current or dual target can still be sought; a map preserving the literal \(\Theta\) column cannot simply assign its individual values to \(M_D\).

## The exterior coevaluation retains an exchange field

There is a second explicit distinction between the aggregate square and the original exterior counterterm. Write the physical exterior coevaluation of \(\Lambda^2P\) in the full two-copy source, with its inherited half-dual. Rearranging its four literal tensor terms gives
\[
\boxed{
(\Theta\otimes\Theta)c_{\Lambda^2P}^{\mathrm{phys}}
=\frac12\left(
\tau\otimes\tau-\sum_{i,j}t_{ij}\otimes t_{ji}
\right).
}
\tag{18}
\]
For example, the \(i<j\) summand before summing is
\[
\frac12\left(
t_{ii}\otimes t_{jj}+t_{jj}\otimes t_{ii}
-t_{ij}\otimes t_{ji}-t_{ji}\otimes t_{ij}
\right).
\]
Every \(t_{ij}\) comes from the original critical functional dual. The factor \(1/2\) is exactly the physical antisymmetric normalization.

At the OPE level the corresponding field is
\[
\boxed{
\frac12\left(
Y(\tau,z)\tau-\sum_{i,j}Y(t_{ij},z)t_{ji}
\right).
}
\tag{19}
\]
The second term is the retained exchange-Casimir field. Formula (7) controls the first term, and supplies no integrality or nullhomotopy for the second. In particular, the bound \(Y(M_D,z)M_D\subset L_e((z))\) cannot be applied termwise to (19), by (17).

The vacuum-critical exterior block has zero image under \(\Theta\otimes\Theta\): its diagonal terms contain \(\Theta(c_0)=0\), and its crossed terms have mismatched factor grades. Its original source does not vanish. The complete actual creator correction is
\[
G_C(h_n)=(f+D)I_{S_0\wedge P}\oplus(-I)_{\Lambda^2P},
\qquad f=n(2n+1),
\tag{20}
\]
with trace \(D(f+D)-\binom D2\). The shared vacuum is responsible for its coefficient \(D\); two original creator labels already have the odd mixed defect recorded in [the literal-dual boundary witness](mixed-characteristic-ward-relation.md#the-physical-gram-factor-and-the-literal-dual-boundary). Mapping the vacuum-critical block to zero under one degree-zero trace-state map does not remove its required current homotopies.

The [undoubled derived exterior lift](undoubled-creator-comparison.md#the-symmetric-dual-current-is-the-derived-correction) retains precisely the symmetric-dual current omitted by a bare ordered tensor lift. Its cycle \(z_L\) satisfies
\[
z_L=t_Lc_{0,\mathcal T}+D_{\mathrm{tot}}\mathsf H(p_L),
\qquad t_L=\operatorname{Tr}L.
\tag{21}
\]
The next section compares this actual vacuum term with the selected cone, including its half-rotation contact.


## The coherent vacuum map is an actual boundary

Use the accepted mod-four current carrier on which
\[
\mathcal R=1+2\nabla_{\mathrm{raw}},\qquad \mathcal R^2=1.
\]
The source coefficient ring is \(A_N/4A_N\), with
\[
\sigma(a)(q)=a(-q).
\]
The vacuum coefficient has this actual coefficient action; on the two-copy source it is obtained from the combined flip of the two original legs and \(q\mapsto-q\).

Let \(C_D\) be the selected current cone on that carrier. There are actual coefficient maps
\[
\nu(a)=(a\mathbf1,0)\in(C_D)_0,\qquad
W(a)=(0,a\mathbf1)\in(C_D)_1,
\]
satisfying
\[
dW=\nu.
\tag{22}
\]
The cone component in \(W\) is a primal state. No chosen half-vacuum or replacement scalar basis is used.

The vacuum is not fixed by the Ward half-rotation: \(\mathcal R\mathbf1=\mathbf1+2\omega\). The complete coefficient defect is
\[
\boxed{
(\mathcal RW-W\sigma)(a)=(0,2a\omega).
}
\tag{23}
\]
Indeed \(\nabla(a\mathbf1)=\Theta(a)\mathbf1+a\omega\), and
\[
a(-q)=a(q)+2\Theta(a)(q)\pmod4.
\]
Thus (23) retains both the coefficient half-rotation and its actual stress contact.

Use the periodic \(C_2\) total differential
\[
D=d+(-1)^q\delta,
\]
with source group operators \(\sigma-1,1+\sigma\) and target operators \(\mathcal R-1,1+\mathcal R\). Extend \(W\) in each group degree. Then
\[
\boxed{\mathcal V= D_{\mathrm{target}}W+W D_{\mathrm{source}}}
\tag{24}
\]
is a degree-zero chain map from the periodic vacuum coefficient complex into the periodic selected cone. Its only columns are
\[
\boxed{
\mathcal V_{0,0}(a)=\nu(a),\qquad
\mathcal V_{1,1}(a)=-(0,2a\omega).
}
\tag{25}
\]
The same formula works in both parities of the group degree, because
\[
(1+\mathcal R)W-W(1+\sigma)
=(\mathcal R-1)W-W(\sigma-1)
=\mathcal RW-W\sigma.
\]
Equation (24) is its explicit nullhomotopy. On the constant vacuum it reads
\[
(\mathbf1,0)_{(0,0)}
-(0,2\omega)_{(1,1)}
=D_{\mathrm{target}}(0,\mathbf1)_{(0,1)}.
\tag{26}
\]
Thus retaining the stress contact does not make this candidate vacuum map nonzero; it makes its coherent nullhomotopy explicit.

Compose the actual integral augmentation of the tensor sphere source with (24). The derived exterior cycle in (21) is then sent to a boundary, including its full coefficient \(t_L\). This is a precise result about the augmentation-plus-vacuum map. It is not an assertion that every possible quadratic sewing comparison factors through that map.

The selected scalar trace confirms this particular boundary calculation. The cyclic vacuum map \(K_2\to[S\to M_D]\) has columns \(\mathbf1,2\mathbf1\), with contraction \(\mathbf1\in S\). Its Ward homotopy column is \(2\omega\), and
\[
[q^n]\mathsf Z(2\omega;q)=2nD=4nd=0\pmod{4R}.
\tag{27}
\]
The original normalized evaluator gives (27) only after restoring its factor \(P\):
\[
[q^n]\bigl(P(q)\pi(2\omega;q)\bigr)=2nD.
\]
This is distinct from the nonzero prescribed physical primal-vacuum half-cap
\[
\boxed{\frac n2B(\mathbf1,\mathbf1)=\frac n2\pmod R.}
\tag{28}
\]
Consequently the half-cap cannot be recovered by the coherent map (24) alone. A comparison with the exterior source must retain a relative quadratic boundary term on the primal vacuum.

The same normalization obstruction is visible in the actual product target. Its vacuum coefficient subcomplex is
\[
[R\xrightarrow{12}R]\subset\mathcal P,
\]
because \((L_e)_0=R\mathbf1\). To recover the prescribed half-cap from the degree-zero column \(12Y(a,z)b\), its vacuum functional has coefficient \(n/24\). On the literal differential of the vacuum generator it has
\[
\boxed{\frac n{24}\,(12\mathbf1)=\frac n2\pmod R.}
\tag{29}
\]
Thus this physical normalization is not an uncorrected scalar chain map on \(\mathcal P\). The maps (7)–(8) supply actual mixed product columns, but do not remove (29).

## Both original vacuum gauges remain present

The half-rotation source has two original propagator legs. Its raw vacuum factor is
\[
\mathcal W(q)=P(q)P(-q),
\tag{30}
\]
and its physical transpose still uses the original pairing, including \(12n\) on the conformal line and both finite stress endpoints. Neither the single-leg \(P\) in (27) nor the two-leg factor (30) can be replaced by the coefficient unit before the specified evaluator is applied.

There is a limited useful compatibility on this exact two-leg vacuum gauge:
\[
\mathcal W(-q)=\mathcal W(q),\qquad
\Theta\mathcal W\in2A_N,\qquad
2\,\frac{\Theta\mathcal W}{\mathcal W}\in4A_N.
\tag{31}
\]
The first equality is exact, and the second follows because every nonzero coefficient of \(\mathcal W\) has even \(q\)-degree. Therefore conjugating the coefficient half-rotation by the full unit \(\mathcal W\) changes its mod-four formula by zero. This verifies compatibility of that particular gauge with (23); it does not discard either vacuum factor or identify the single-leg and two-leg trace maps.

The physical dual of the stress contact in (25) must still be realized by the original opposite-point current. The [finite physical adjoint construction](physical-critical-adjoint.md#a-finite-integral-two-point-realization) retains both stress endpoints and their residue orientations. The present vacuum map is a map on the actual underlying coefficient-current cone. It is not a global identification of the Tate curves at \(q\) and \(-q\), nor a propagation theorem removing the second endpoint.

## Result and remaining comparison

There are now actual source maps on the aggregate creator interval: (4) maps its doubled version into the selected physical cone, (7) extends its full square to the bounded product complex, and (14) compares that square with literal tensor creators by a full two-current cell. Their mixed columns and physical product are explicit.

The original exterior source is larger. Its individual trace-adjoint legs cannot enter \(M_D\), by (15)–(17), and its half-dual has the additional exchange field (18)–(19). Its derived creator lift retains the shared vacuum coefficient (21). The coherent augmentation-plus-vacuum map into the selected half-rotation cone is the boundary (24)–(26), while the prescribed physical vacuum half-cap is (28). These identify concrete target requirements for a further selected or derived quadratic comparison.

No cancellation of the literal dual conductor, the inherited antisymmetric factor two, the physical \(12n\), or a holomorphic clearing coefficient has occurred. Every mod-two or mod-four statement is over the full arithmetic coefficient ring; no reduction to the prime field or replacement of Frobenius-semilinear data by linear data is used. Extending these finite maps through the full current and collision source remains additional work.
