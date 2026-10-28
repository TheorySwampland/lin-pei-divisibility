# Conformal Cartier transgression at three

Research date: 2026-10-28. There are now explicit integral source operations relating the ordinary tensor conformal structure to the compressed Tate conformal structure. The ordinary Zhu circle of cubic diagonal states vanishes in Tate cohomology, while a higher-pole circle survives and becomes the original circle under Cartier reindexing. Its integral primitive carries a factor of three. The complete holomorphic coevaluation recursion has a literal cubic norm homotopy, including a generally nonzero secondary Ward contact.

There is also an actual coordinate norm homotopy on the vacuum–stress sector. Its first divided correction has critical trace \(-nD\beta^3\bmod3R\). The scalar in this correction is the Fermat quotient of the **central coefficient**, and its residue matches the normalized three-twist stress contact. This is different from applying a Fermat quotient to the clearing scalar of a holomorphic primitive.

No integral global chiral relation making that correction vanish has been constructed. The [coherent cube calculation](ternary-cyclic-cube-homotopy.md) shows explicitly why cubing a single holomorphic primitive and taking its Bockstein do not cancel its nonunit clearing scalar. The ternary target remains unresolved. These are author derivations without an independent-review claim.

## Model and retained source

The unit entry was reread in full. Use the character-preserving arithmetic representative and the [full-coordinate conformal seed](integral-coordinate-action.md). Localize at a prime over three. Write \(R\) for the DVR, \(K\) for its fraction field, and \(A=R/3R\). All statements retain the possibly nonreduced ring \(A\), rather than replacing it by the residue field.

Let \(S\) be the seed, \(T=L_{-1}\), and

\[
U=S^{\otimes3},\qquad g(a\otimes b\otimes c)=c\otimes a\otimes b,
\qquad N=1+g+g^2.
\tag{1}
\]

The integral Tate diagonal is

\[
\Gamma(a)=[a^{\otimes3}]\in
\widehat H^0(C_3,U),
\]

with the [full OPE formula](ternary-tate-moonshine.md#exact-vertex-product)

\[
\Gamma(a)_{3m+2}\Gamma(b)=\Gamma(a_mb).
\tag{2}
\]

Its original grading is three times the compressed grading. The inherited vector

\[
\Omega=N(\omega\otimes\mathbf1\otimes\mathbf1)
\]

is a norm. The compressed conformal vector is instead \(\Gamma(\omega)\), of original weight six.

Holomorphicity supplies the literal finite state identity

\[
\alpha\omega=\sum_i u_i\circ v_i,\qquad
0\ne\alpha\in R,
\tag{3}
\]

with homogeneous seed inputs, from [the finite holomorphic source](holomorphic-trace-source.md). The scalar \(\alpha\) need not be a unit. A positive rational integer can be chosen as a clearing scalar when needed: the finite global number-field witness has an integer common denominator. This choice does not improve its valuation.

## The circle kernel under Cartier

For homogeneous \(u\) of weight \(h\), define the actual higher-pole residues

\[
F_\ell(u,v)=
\operatorname{Res}_z
\frac{(1+z)^h}{z^{\ell+2}}Y(u,z)v,
\qquad \ell\ge0.
\tag{4}
\]

Thus \(F_0(u,v)=u\circ v\). Integration by parts in the formal residue gives

\[
(\ell+2)F_{\ell+1}(u,v)
=F_\ell(Tu,v)+(h-\ell-1)F_\ell(u,v).
\tag{5}
\]

All coefficients are integers. Applying (5) twice and using the actual divided translation \(T^{[2]}=T^2/2\) yields

\[
\boxed{
3F_2(u,v)=
F_0(T^{[2]}u,v)
+(h-1)F_0(Tu,v)
+\binom{h-1}{2}F_0(u,v).
}
\tag{6}
\]

No inverse to three is used. The coefficient \(\binom{h-1}{2}\) is integral, including \(h=0\).

This is a chain-level residue relation. In the two-term **labelled circle presentation**

\[
\mathcal Z_1(S)\xrightarrow{d_\circ}\mathcal Z_0(S)=S,
\qquad d_\circ[u,v]=F_0(u,v),
\tag{7}
\]

retain the actual finite chain

\[
B_2(u,v)=
[T^{[2]}u,v]+(h-1)[Tu,v]
+\binom{h-1}{2}[u,v].
\]

Then

\[
\boxed{d_\circ B_2(u,v)=3F_2(u,v).}
\tag{8}
\]

The presentation (7) records the literal residue and its state labels. It is not asserted to be the entire geometric derived Zhu complex.

For a cubic Tate diagonal, the ordinary circle uses the original weight \(3h\). Combining (2) with the binomial congruence gives

\[
\boxed{
F_0(\Gamma(u),\Gamma(v))=0,
\qquad
F_2(\Gamma(u),\Gamma(v))=\Gamma(u\circ v).
}
\tag{9}
\]

For the first assertion, a nonzero mode would require its binomial index \(i\equiv1\pmod3\), while \(\binom{3h}{i}\) then vanishes in \(A\). For the second, the surviving indices are \(i=3j\), and

\[
3j-4=3(j-2)+2,\qquad
\binom{3h}{3j}\equiv\binom hj\pmod3.
\]

Thus the compressed circle is the old pole-four residue. It is not the old ordinary circle.

The divided corrections also have literal norm lifts before taking Tate cohomology:

\[
\begin{aligned}
T_U(a^{\otimes3})
&=N(Ta\otimes a\otimes a),\\
T_U^{[2]}(a^{\otimes3})
&=N\bigl(T^{[2]}a\otimes a\otimes a
+Ta\otimes Ta\otimes a\bigr).
\end{aligned}
\tag{10}
\]

Consequently, the first two terms of \(B_2(u^{\otimes3},v^{\otimes3})\) are norms in the actual labelled source. Its remaining coefficient is \(\binom{3h-1}{2}\equiv1\pmod3\). Equation (8), applied in \(U\), therefore supplies an integral divided-circle lift of the surviving residue in (9). The connecting/Bockstein operation remembers it; it does not make it zero.

Applying (9) to the finite holomorphic witness gives

\[
\boxed{
\alpha^3\Gamma(\omega)
=\sum_iF_2(\Gamma(u_i),\Gamma(v_i)).
}
\tag{11}
\]

Every term has the integral lift (8), with its divided translations retained. The coefficient is \(\alpha^3\), and there is no cancellation of \(\alpha\). Passing directly to the ordinary circle quotient would lose the right side of (11).

## Cubic homotopy of the complete mode recursion

The [complete source recursion](holomorphic-trace-source.md#the-complete-coevaluation-recursion) is an equality of actual endomorphisms, or equivalently mixed coevaluations:

\[
\alpha m I_{P_m}
=\sum_{i,s}s\,g_{i,s}^0(I_{P_{m-s}}),
\qquad P_r=S_r.
\tag{12}
\]

The \(g_{i,s}\) are integral chain maps on the original two-term mode-path complexes

\[
F_r=[P_r\otimes P_r\longrightarrow\operatorname{End}_R(P_r)].
\]

The full state extraction is the integral chain map \(f_r:F_r\to[M\to M^*]\), \(M=S_2\), with the descendant formula retained. None of these maps uses a perfect seed pairing.

There is an explicit source homotopy for cubing (12). For any finite list \(x_1,\ldots,x_t\) in an \(R\)-module, choose one representative from each nonconstant cyclic orbit of triples of indices and put

\[
\Pi(x_1,\ldots,x_t)
=\sum_{\text{nonconstant orbit representative }(i,j,k)}
x_i\otimes x_j\otimes x_k.
\]

Then

\[
\boxed{
N\Pi(x_1,\ldots,x_t)
=\left(\sum_jx_j\right)^{\otimes3}
-\sum_jx_j^{\otimes3}.
}
\tag{13}
\]

The choice of representative changes the primitive by a \(g-1\) term. In particular, for two inputs one can use

\[
\Pi(A,B)=A\otimes A\otimes B+A\otimes B\otimes B.
\tag{14}
\]

Set \(x_{i,s}=s\,g_{i,s}^0(I_{P_{m-s}})\) in (13). The resulting norm boundary is exactly

\[
(\alpha m)^3 I_{P_m}^{\otimes3}
-\sum_{i,s}s^3
(g_{i,s}^0)^{\otimes3}
(I_{P_{m-s}}^{\otimes3}).
\tag{15}
\]

Thus (15) is a literal horizontal homotopy in the periodic Tate total complex of the actual mode-path source. Its image under \(f_m^{\otimes3}\) retains the three original mixed coevaluations. This construction precedes any scalar evaluation or reduction of the Ward term.

For \(r=m-s\), retain the actual chain-map splitting from the holomorphic note,

\[
f_mg_{i,s}=f_rh_{i,s}+\Delta_{i,s}.
\tag{16}
\]

Let

\[
A=f_r^0h_{i,s}^0(I_{P_r}),\qquad
B=\Delta_{i,s}^0(I_{P_r})\in M^*,
\qquad
\rho=\operatorname{Tr}_{P_r}K_{i,s}.
\]

Its conformal evaluations are

\[
A(\omega)=r\rho,\qquad
B(\omega)=s\rho,\qquad
(A+B)(\omega)=m\rho.
\tag{17}
\]

The norm primitive (14) has the exact integral value

\[
\boxed{
\Pi(A,B)(\omega^{\otimes3})
=rs(r+s)\rho^3
=rsm\rho^3.
}
\tag{18}
\]

Its norm has three times this value. Thus, even when the mixed polarization disappears in degree-zero Tate cohomology, a secondary evaluation that divides its norm by three retains (18). Dropping the Ward map, or discarding its mixed norm primitive before a Bockstein comparison, removes this actual contact. Equation (18) is not an assertion that this contact always survives the complete sum.

## An actual coordinate norm homotopy

The full-coordinate theorem gives an honest integral action on the vacuum–stress span. Set

\[
\kappa=\frac c2=12n,\qquad
f(t)=a_1t+a_2t^2+a_3t^3+\cdots,\qquad
s=a_1,
\]

\[
A_f=\frac{a_3}{a_1},\qquad
B_f=\frac{a_2^2}{a_1^2},\qquad
\beta_f=A_f-B_f.
\tag{19}
\]

Then

\[
U(f)\omega=s^2\omega+\kappa\beta_f\mathbf1.
\tag{20}
\]

These are universal integral Laurent polynomials in the coordinate coefficients. Write

\[
e_0=\mathbf1^{\otimes3},\qquad
e_1=N(\omega\otimes\mathbf1\otimes\mathbf1)=\Omega,
\]

\[
e_2=N(\omega\otimes\omega\otimes\mathbf1),
\qquad e_3=\omega^{\otimes3}.
\]

The actual tensor coordinate action is

\[
\begin{aligned}
U(f)^{\otimes3}e_1
&=s^2e_1+3\kappa\beta_fe_0,\\
U(f)^{\otimes3}e_2
&=s^4e_2+2s^2\kappa\beta_fe_1
+3\kappa^2\beta_f^2e_0,\\
U(f)^{\otimes3}e_3
&=s^6e_3+s^4\kappa\beta_fe_2
+s^2\kappa^2\beta_f^2e_1
+\kappa^3\beta_f^3e_0.
\end{aligned}
\tag{21}
\]

Thus both the inherited conformal norm \(e_1\) and the compressed conformal state \(e_3\) occur in one finite actual coordinate carrier.

For comparison, cube the coordinate coefficients and retain the original central scalar:

\[
\beta_f^{F}=A_f^3-B_f^3,\qquad
M_f(e_0)=e_0,\qquad
M_f(e_3)=s^6e_3+\kappa\beta_f^{F}e_0.
\tag{22}
\]

This is a specified comparison matrix, not an assumed integral Frobenius endomorphism of the full coordinate group. Define the integer

\[
\delta_3(\kappa)=\frac{\kappa-\kappa^3}{3}
=4n-576n^3.
\tag{23}
\]

The elementary identity

\[
\beta_f^3=\beta_f^{F}-3A_fB_f\beta_f
\]

now gives the following exact state-valued homotopy:

\[
\boxed{
U(f)^{\otimes3}e_3-M_f(e_3)=N H_f,
}
\tag{24}
\]

where

\[
\boxed{
\begin{aligned}
H_f={}&s^4\kappa\beta_f
(\omega\otimes\omega\otimes\mathbf1)
+s^2\kappa^2\beta_f^2
(\omega\otimes\mathbf1\otimes\mathbf1)\\
&-\left(\delta_3(\kappa)\beta_f^{F}
+\kappa^3A_fB_f\beta_f\right)e_0.
\end{aligned}}
\tag{25}
\]

Indeed, the first two terms give the two mixed terms in the last line of (21), while the norm of the vacuum term multiplies it by three. Equation (24) is an integral homotopy in the actual periodic Tate complex. It retains the mixed stress states rather than equating the two conformal vectors.

Since \(\kappa\in3R\), the primitive itself reduces to the invariant vacuum direction:

\[
\boxed{
H_f\equiv-4n\beta_f^3e_0\pmod{3U}.
}
\tag{26}
\]

On the compressed critical Tate grade, \(e_0\) acts as the identity and that grade has rank \(D=\dim V_n\) over \(A\). Therefore the actual critical trace of the reduced primitive is

\[
\boxed{
\operatorname{Tr}_{\mathrm{comp},n}(H_f\bmod3)
=-4nD\beta_f^3
=-nD\beta_f^3\quad\text{in }A.
}
\tag{27}
\]

This is a source-level appearance of the desired mark in a conformal transgression. It does not prove that the trace of the norm primitive is zero.

## Coordinate coherence and its limit

The scalar \(\beta\) obeys the exact cocycle law

\[
\beta_{f\circ g}=g_1^2\beta_f+\beta_g.
\tag{28}
\]

Put \(C_f=A_fB_f\beta_f\), so \(\beta_f^F=\beta_f^3+3C_f\). Cubing (28) gives

\[
\begin{aligned}
\beta_{f\circ g}^{F}-g_1^6\beta_f^{F}-\beta_g^{F}
=3\bigl(&g_1^4\beta_f^2\beta_g
+g_1^2\beta_f\beta_g^2\\
&+C_{f\circ g}-g_1^6C_f-C_g\bigr).
\end{aligned}
\tag{29}
\]

Consequently the composition defect of the comparison matrices \(M_f\) is divisible by \(3\kappa\), hence by nine. The matrices (22) give an honest rank-two coordinate action modulo \(9R\). Their first homotopy (25), reduced modulo three, is the Frobenius pullback of the stress cocycle with coefficient \(-4n\).

This cocycle need not vanish. Restrict to the unipotent three-jet coordinate \(f_b(t)=t+bt^3\), modulo terms of degree four. Then \(\beta_f=b\), and (26) becomes

\[
-4n b^3e_0.
\tag{30}
\]

Over \(A\), \(b\mapsto b^3\) is additive and nonzero as a universal polynomial. Both the vacuum line and the quotient stress line have trivial action of this unipotent jet subgroup modulo three. A scalar change of splitting therefore has zero coboundary on it. When \(3\nmid n\), (30) is a nonzero local extension cocycle. Local coordinate equivariance alone consequently does not remove (27).

Equations (24)–(30) give the first actual coordinate comparison and its first coherence calculation. They are not a construction of a full integral chiral Cartier functor, a Frobenius lift of all VOA products, or a global holomorphic trace homotopy. In particular, a coordinate-action comparison cannot silently replace the higher-pole circle (9) by the ordinary one.

## The clearing-scalar comparison does not saturate

The [coherent cube note](ternary-cyclic-cube-homotopy.md#the-holomorphic-circle-primitive-retains-its-scalar) retains the finite labelled primitive \(H_\alpha\) with \(dH_\alpha=\alpha\omega\). In the actual signed cyclic cube its full primitive is

\[
\mathcal K_\alpha
=\alpha^2H_\alpha\omega\omega
+\alpha H_\alpha H_\alpha\omega
-H_\alpha H_\alpha H_\alpha,
\qquad
D\mathcal K_\alpha=\alpha^3\omega^{\otimes3}.
\tag{31}
\]

The three summands lie in successive resolution degrees. In the smallest free witness carrier \([Rh\to Rx]\), \(dh=\alpha x\), the marked cubic class has exact annihilator

\[
(3,\alpha^3).
\tag{32}
\]

Additional actual VOA relations can kill its image; the single primitive and its cyclic coherence do not.

For an integer clearing scalar \(a\in3\mathbb Z\), write \(Db=3x^{\otimes3}\) for the ordinary norm primitive and \(DP_a=a^3x^{\otimes3}\) for (31). The natural attempted Fermat-quotient comparison is the closed chain

\[
\begin{aligned}
Z_a
&=\frac a3b-P_a-\frac{a-a^3}{3}b\\
&=\frac{a^3}{3}b-P_a,
\qquad DZ_a=0.
\end{aligned}
\tag{33}
\]

The lower-valuation Fermat-quotient label cancels exactly. The companion note proves that \(Z_a\) has exact annihilator \(3R\) in that carrier and supplies an explicit primitive for \(3Z_a\). Thus a Bockstein detects a retained secondary class, rather than establishing a rule replacing \(a\) by \((a-a^3)/3\) in a marked annihilator.

This agrees with the [complete primitive observation](marked-trace-saturation.md): its image factors through the actual clearing ideal, and varying a primitive by a zero-state relation changes neither the lower-grade return nor its Ward completion. A denominator-lowering operation would need additional chiral comparison data before that projection.

The scalar in (23) is different. It is fixed by the actual central coefficient and appears in the explicitly derived norm primitive (25); no arbitrary clearing scalar was divided there.

## Relation to the geometric stress contact

The normalized three-twist collision uses \(a=P_V(0)\), and its [complete source](ternary-jacobi-source.md) retains the stress coefficient \(8na/3\). The central divided scalar in (23) obeys the exact identity

\[
\boxed{
\frac{2a}{3}\delta_3(12n)
=\frac{8na}{3}-384an^3.
}
\tag{34}
\]

Therefore its residue modulo \(R\) is precisely that stress contact. This identifies the arithmetic coefficient of the contact with the central correction in the actual coordinate norm homotopy. It is not yet an identification of the complete three-twist chain with the coordinate carrier (21).

Such a comparison must keep the specified geometric marking and node coordinate \(q=2u^3Y\), the factor \(C_n=3^{-6n}\), the intermediate-sector transport, and the original dual sewing slots. The Fourier comparison at a wild three-cycle has a nontrivial integral cone; exactness of \(\mu_3\)-invariants cannot replace the constant cyclic permutation action on the original tensor seed.

The remaining constructive task is now a chain comparison with three prescribed restrictions: its local residue must be (8)–(11), its mode-path restriction must retain the norm homotopy (13) and Ward contact (18), and its stress-coordinate restriction must be (24)–(27). A holomorphic global relation killing the last critical trace would prove \(3\mid nD\). No such compatible global correction is supplied by the present constructions.

General associative Cartier theorems do not fill this comparison automatically. For example, [Kaledin, *Cartier isomorphism for unital associative algebras*, arXiv:1509.08049v1](https://arxiv.org/abs/1509.08049v1), works with associative algebras over perfect fields of odd characteristic. Applying it to a Zhu algebra would still require a map preserving the actual residue, conformal normalization, original dual source, and ramified coefficient layers above. Nor is general VOA deformation rigidity available to replace these data: [Linshaw–Qi, arXiv:2601.12017v1, Introduction](https://arxiv.org/html/2601.12017v1#S1), explicitly treats the general strongly rational rigidity statement as a conjecture.

## Primitive variation retains a nonlinear period

Fix the original clearing scalar and primitive normalization. Let \(dh=\alpha x\), and let \(z\) be an actual degree-one cycle, \(dz=0\), in the retained source complex. Put

\[
P_h=\alpha^2hxx+\alpha hhx-hhh
\]

in the three bidegrees of (31). Replacing \(h\) by \(h+z\) leaves its literal state boundary unchanged, but it need not leave the secondary class unchanged.

Use the signed cyclic action and total differential of the [coherent cube note](ternary-cyclic-cube-homotopy.md#full-cyclic-primitive). The explicit total-degree-two chain

\[
\begin{aligned}
Q(h,z)={}&-\alpha^2zxx
&&\text{in bidegree }(-1,1)\\
&-\alpha(hzx+hxz+zzx)
&&\text{in bidegree }(0,2)\\
&+(hhz+hzz)
&&\text{in bidegree }(1,3)
\end{aligned}
\tag{35}
\]

satisfies

\[
\boxed{
DQ(h,z)=P_{h+z}-P_h+z^{\otimes3}.
}
\tag{36}
\]

For a direct check, the last summand contributes

\[
\alpha(xhz-hxz+xzz)-N(hhz+hzz).
\]

The group differential of the middle summand supplies

\[
\alpha(zhx+hzx+zzx-xhz+hxz-xzz),
\]

and its internal differential is \(-\alpha^2(xzx+xxz)\). The first summand supplies \(\alpha^2N(zxx)\). These terms leave exactly the expansion of the right side of (36).

Thus the closed comparison \(Z_h\) in (33) changes by the cubic period

\[
\boxed{[Z_{h+z}]-[Z_h]=[z^{\otimes3}].}
\tag{37}
\]

This operation is additive and Frobenius-semilinear. Its mixed terms are norm boundaries. Moreover it vanishes on actual degree-one boundaries: if \(z=db\), with \(|b|=2\), the total-degree-two chain

\[
(bzz)_{(2,4)}+(bbz)_{(3,5)}+(bbb)_{(4,6)}
\]

has differential \(z^{\otimes3}\) in bidegree \((2,3)\). Consequently the period operation factors through

\[
\gamma:H_1(C)/3H_1(C)
\longrightarrow H_1\!\left(\operatorname{Tot}\widehat C^\bullet(C_3,C^{\otimes3})\right),
\qquad [z]\longmapsto[z^{\otimes3}],
\tag{38}
\]

with Frobenius on the scalar ring. This is the actual cycle-period freedom left after the linear complete observation has annihilated zero-state relations. The [saturation note](marked-trace-saturation.md) records the complementary linear statement.

There is an essential normalization limit. Rescaling \(h\mapsto bh\), \(\alpha\mapsto b\alpha\) gives \(P_{bh}=b^3P_h\) and \(Z_{b\alpha}(bh)=b^3Z_\alpha(h)\). Deeper clearing can therefore kill a secondary three-torsion comparison while the primary marked class remains nonzero. Equations (37)–(38) concern variation at the fixed original normalization; vanishing of a freely rescaled \(Z_\alpha\) is not sufficient for divisibility.

## A focused actual circle-cycle calculation

There is a nontrivial universal state syzygy built from the actual conformal vector and its divided descendants. Put

\[
w=\omega_{-1}\omega=L_{-2}^2\mathbf1,
\qquad C(a)=a\circ\mathbf1=(T+\operatorname{wt}a)a.
\]

The Virasoro relation \([L_{-2},L_{-3}]=L_{-5}\) gives

\[
Tw=2L_{-3}\omega+T^{[3]}\omega.
\]

Since \(\omega\circ\omega=L_{-3}\omega+2w+T\omega\), this implies

\[
2(\omega\circ\omega)=C(w)+2T\omega-T^{[3]}\omega.
\]

Also

\[
C(T^{[2]}\omega)-2C(T\omega)
=3T^{[3]}\omega-6T\omega.
\]

Therefore the actual labelled circle source

\[
\boxed{
z_\omega=
6[\omega,\omega]-3[w,\mathbf1]
+[T^{[2]}\omega,\mathbf1]-2[T\omega,\mathbf1]
}
\tag{39}
\]

has \(d_\circ z_\omega=0\). All its inputs lie in the supplied seed, and no fractional state or arbitrary abstract cycle has been introduced.

To test its selected period, retain a literal map from circle cycles to sphere mode-path cycles. For a homogeneous pair \(u,v\), use the energy modes \(U_s,V_s\) of the holomorphic recursion. Fix \(m\), \(r=m-s\), and a basis \(e_a\) of \(P_m\) with its literal dual \(\varphi_a\). Define the actual sphere one-chain

\[
\begin{aligned}
\mathcal G_{m,s}(u,v)=\sum_a\bigl(
&z^{\operatorname{wt}u-1-s}u\otimes\varphi_a\otimes V_{-s}e_a\\
&-z^{\operatorname{wt}v-1-s}v\otimes\varphi_a\otimes U_{-s}e_a
\bigr).
\end{aligned}
\tag{40}
\]

For \(X\in\operatorname{End}_R(P_r)\), write

\[
c_r(X)=\sum_b\psi_b\otimes Xf_b,\qquad
h_r(X)=\sum_bz^{-1}Xf_b\otimes\psi_b\otimes\mathbf1,
\]

where \(f_b,\psi_b\) are dual frames of \(P_r\). The actual contragredient sphere differential gives

\[
\begin{aligned}
d\mathcal G_{m,s}(u,v)
&=c_m(U_sV_{-s}-V_sU_{-s})-c_r(K_s),\\
dh_r(X)&=c_r(X)-\operatorname{Tr}(X)c_0,
\end{aligned}
\tag{41}
\]

with \(K_s=V_{-s}U_s-U_{-s}V_s\). These are equalities of the original state–dual-state chains.

For any actual circle cycle \(\zeta=\sum_i[u_i,v_i]\), the chain

\[
\mathcal Z_m(\zeta)=
\sum_{i,s=1}^{m}s\left(
\mathcal G_{m,s}(u_i,v_i)+h_{m-s}(K_{i,s})
\right)
\tag{42}
\]

is closed. Indeed, its boundary is

\[
c_m(o(d_\circ\zeta))
-\operatorname{Tr}_{P_m}(o(d_\circ\zeta))c_0=0.
\]

This constructs an actual sphere cycle, with every intermediate grade and original dual slot retained. It is not claimed here to extend to a map on every higher geometric chiral relation.

For the explicit cycle (39), its selected sphere image is stronger than homologous to zero:

\[
\boxed{\mathcal Z_m(z_\omega)=0\quad\text{as a chain, for every }m.}
\tag{43}
\]

For each vacuum-input row, both positive and negative energy-shift modes of the vacuum vanish for \(s\ge1\), so \(\mathcal G_{m,s}\) and \(K_s\) are zero. In the remaining row \(u=v=\omega\), the two terms of (40) coincide and cancel, and \(K_s=0\). Thus its cubic period in this literal selected sphere source is zero as well.

This focused experiment does not claim that every circle-cycle period vanishes. It shows that the displayed stress/translation syzygy cannot adjust the marked comparison through (42). A useful nonzero period must retain additional actual OPE information or a different higher chiral transport; the nonlinear freedom (37) remains open for such sources.
