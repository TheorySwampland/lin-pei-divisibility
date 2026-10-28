# A global ternary collision source

Research date: 2026-10-28. The original invariant Tate differential supplies an integral global representative for the composite current on the same node, with its exact opposite-mode frame. A balanced elliptic Cauchy kernel then gives a global integral collision source, with compensating poles at the marked identity. An exact Fay identity produces a global coefficient trace-one element for the cyclic permutation of three insertion points. Its diagonal and marked-point residues are explicit; in particular, the marked double poles retain first-Hasse and translation contacts.

The coefficient homotopy is not a nullhomotopy of the full chiral complex: multiplication by its meromorphic coefficient does not commute with collision and endpoint residues. The construction below retains those terms and the original node return. It does not cancel the marked Lin–Pei obstruction. The entry was reread in full. These are author derivations, without an independent-review claim.

## Source and convention

Work over the original arithmetic DVR \(R\) above three and at a finite Tate jet

\[
A_N=R[q]/(q^{N+1}).
\tag{1}
\]

Retain the full-coordinate conformal seed \(S\), its original literal functional dual, and the matched node frames on \(xy=q\). The previous [local collision calculation](ternary-chiral-frobenius.md#local-normal-product-collision) and [full derived comparison](chiral-cyclotomic-comparison.md) are inputs. No perfect VOA pairing or flat extension of the map \(x\mapsto x^3\) through the node is assumed.

Use \(x,y,z\) below for three multiplicative **insertion-point coordinates** on the Tate curve; they are not the two branch coordinates in the equation \(xy=q\). The fixed marked point is the identity \(1\). The cyclic action is

\[
\sigma(x,y,z)=(y,z,x),\qquad N_\sigma=1+\sigma+\sigma^2.
\tag{2}
\]

This is the geometric cyclic action on the ordered point coordinates and attached slots. Write \(g\) for the distinct external automorphism rotating the three VOA sheets, with \(N_g=1+g+g^2\); \(g\) initially fixes the coefficient functions. Transporting \(g\) through point reordering is an additional comparison, retained below. Raw ordered current and diagonal-pole sources are kept. No alternating quotient or division by three is used to define the chains.

## A global composite-current representative

Retain the original invariant relative dualizing differential

\[
\eta=d\log x=-d\log y
\]

on the two branches of the actual Tate node. It is the integral trivialization used by the node evaluator, not a new differential normalization. Let \(c\) be an actual raw global state-valued current one-form for \(S\), with its given state and coefficient row. The tensor state sheaf for \(U=S^{\otimes3}\) is the tensor cube of the original state sheaf: the coordinate group acts separately on the three factors. Define

\[
\boxed{\mathcal J_3(c)=\eta^{-2}c^{\otimes3}.}
\tag{2a}
\]

The right side is interpreted as the literal normal product on three separate sheets. It is an invariant integral global \(U\)-current on the **same** node. The factor \(\eta^{-2}\) contracts the three differential factors to one using the already fixed dualizing trivialization. It introduces no inverse to three.

In a multiplicative frame, if \(c=aF(x)\eta\), then

\[
\mathcal J_3(c)=a^{\otimes3}F(x)^3\eta.
\tag{2b}
\]

Here \(F\) includes the coefficient of the chosen raw state frame. If a homogeneous seed label is instead written in the normalized multiplicative frame \(x^h a\), the source is \(a\,x^hF(x)\eta\) and the target is \(a^{\otimes3}x^{3h}F(x)^3\eta\). The state-frame factors are therefore retained in either convention.

For a general finite state row, the definition is still literal before expansion. Its mixed terms give the exact additive correction

\[
\mathcal J_3(c+d)-\mathcal J_3(c)-\mathcal J_3(d)
=N_g\!\left(
\eta^{-2}(c\otimes c\otimes d+c\otimes d\otimes d)
\right).
\tag{2c}
\]

Thus the operation is Frobenius-semilinear after taking the Tate class, with its integral norm primitive retained before that passage.

The node frame is exact before reduction. If the first branch of a homogeneous current has state factor \(ax^h\), its opposite factor is

\[
(-1)^h\sum_{j\ge0}L_1^{[j]}a\,y^{h-j}.
\]

Cubing it gives

\[
(-1)^{3h}\sum_{k\ge0}
L_{1,U}^{[k]}(a^{\otimes3})\,y^{3h-k},
\tag{2d}
\]

because the divided tensor action is the sum over \(j_1+j_2+j_3=k\). This is precisely the opposite node frame of the composite state. No descendant term, functional-dual slot, or node relation has been omitted.

There is an explicit integral comparison with the earlier centered-coordinate inverse Cartier. At the marked identity put \(z=x-1\), so \(\eta=dz/(1+z)\). For \(c=aF(z)\,dz\), the global representative is \(a^{\otimes3}(1+z)^2F(z)^3\,dz\), while the earlier local representative used \(a^{\otimes3}z^2F(z)^3\,dz\). Their difference satisfies the actual current-source identity

\[
\boxed{
\begin{aligned}
a^{\otimes3}(1+2z)F^3\,dz
={}&D^{[1]}\!\left(a^{\otimes3}(z+z^2)F^3\,dz\right)\\
&-N_g\!\left(
(Ta\otimes a\otimes a)(z+z^2)F^3\,dz
+a^{\otimes3}(z+z^2)F^2F'\,dz
\right).
\end{aligned}}
\tag{2e}
\]

Here \(D^{[1]}\) is the actual total state-plus-coefficient translation relation. The identity follows from \(T_U(a^{\otimes3})=N_g(Ta\otimes a\otimes a)\) and the ordinary product derivative of \(F^3\). It is integral, rather than only an equality after reducing modulo three.

Consequently the chosen raw global current row now has a specified global composite-current representative and a specified Hasse/norm overlap correction. This resolves that representative issue for the retained literal row. It does not identify the entire derived current quotient with its Tate construction or provide all higher chiral coherences. The later change to compressed variables \(X=x^3,Y=y^3,Q=q^3\) still has its nonflat node cone; it was not used to construct (2a).

## Balanced global kernel

The accepted integral Tate kernel is

\[
K(t,q)=
-\sum_{r\ge1}\frac{t^r}{1-q^r}
+\sum_{r\ge1}\frac{q^rt^{-r}}{1-q^r},
\qquad K(qt,q)=K(t,q)-1.
\tag{3}
\]

Its rational nodal term is \(t/(t-1)\). At every positive \(q\)-degree, its coefficient is a finite Laurent polynomial. Its inversion formula is

\[
K(t^{-1},q)=1-K(t,q).
\tag{4}
\]

Define

\[
P(x,y)=K(x/y)-K(x)+K(y),
\qquad H(x,y)=P(x,y)-\frac12.
\tag{5}
\]

Because two is a unit in \(R\), both are integral over the retained coefficient ring. Equation (3) gives

\[
P(qx,y)=P(x,qy)=P(x,y),
\tag{6}
\]

and (4) gives

\[
\boxed{H(y,x)=-H(x,y).}
\tag{7}
\]

Thus \(H\) is elliptic in both variables. It has poles only at \(x=y\), \(x=1\), and \(y=1\). Its residue along the diagonal is one, while its marked-point poles compensate the period of the original Cauchy kernel.

For example, with \(s=x/y-1\),

\[
H(y(1+s),y)=\frac1s+\frac12+X(y)s+O(s^2),
\tag{8}
\]

where the integral Tate function is

\[
X(t,q)=\frac{t}{(t-1)^2}
+\sum_{r\ge1}\frac{rq^r}{1-q^r}(t^r+t^{-r}-2).
\tag{9}
\]

For separate-sheet states, every nonnegative mutual product vanishes. Therefore the regular terms in (8) do not change the diagonal collision state: it is the literal normal product \(a_1{}_{-1}a_2\), with coefficient one.

The kernel remains integral in the matched node expansions. A positive-\(q\) term \(q^m x^{-r}\), \(r\mid m\), becomes \(q^{m-r}(q/x)^r\) on the opposite branch; \(m-r\ge0\). The same observation applies to the ratio terms. The nodal rational term has only the marked and diagonal poles stated above. At a collision on the singular node, the original nonflat diagonal/node comparison is retained; these expansions do not replace it by a flat isogeny.

## Global coefficient trace-one element

The [balanced-kernel calculation](ternary-balanced-kernel.md) derives the exact identities

\[
H(x,y)^2=X(x/y)+X(x)+X(y)+\frac14,
\tag{10}
\]

\[
\boxed{
H(x,y)H(y,z)+H(y,z)H(z,x)+H(z,x)H(x,y)
=-X(x)-X(y)-X(z)-\frac14.
}
\tag{11}
\]

Every denominator displayed is a power of two. In particular, define the actual global coefficient

\[
\boxed{
h(x,y,z)=-4\bigl(H(x,y)H(y,z)+X(x)\bigr).
}
\tag{12}
\]

Then

\[
\boxed{N_\sigma h=1.}
\tag{13}
\]

This holds over \(A_N\), including the nilpotent smoothing parameter. It is a global elliptic trace-one function on the ordered configuration with the stated marked and diagonal poles. No averaging by \(1/3\) occurs.

This normalization is specific to the original Tate chart and differential. On a different integral Weierstrass model the corresponding chord identity can have norm scalar \(b_2\), rather than one. In particular, the good equianharmonic model in the genus branch has \(b_2=4\beta\), a nonunit. No integral transport of (12) to that CM chart by division by \(4\beta\) is asserted.

For a semilinear module \(M\) over this coefficient ring and an invariant element \(m\), it supplies the literal Tate primitive

\[
N_\sigma(hm)=m.
\tag{14}
\]

More generally, the standard homogeneous group-cochain contraction weights its inserted argument by the three translates of \(h\). Its proof uses only (13). This contracts the coefficient Tate complex on the open configuration; the chiral differential is a separate operation.

The norm in (13) is the point-permutation norm. For the external sheet action alone, \(N_g h=3h\); it is not one. Thus (14) cannot be applied to the external Tate source until the point-ordering comparison is supplied.

There is an explicit selected derived carrier for that comparison. Let \(\rho\) be the point three-cycle, commuting with \(g\), and use the transported action \(\sigma=\rho^{-1}g\) on a chosen colored component. Its coefficient norm is the same cyclic norm as in (13), possibly with the inverse rotation. In the actual point-permutation bar, the one-chain

\[
[\rho^{-1}]\mid gT+[\rho^{-2}]\mid g^2T
\tag{14a}
\]

has boundary

\[
N_\sigma T-N_gT.
\tag{14b}
\]

The [cyclotomic branch](chiral-cyclotomic-comparison.md) retains this bar and its order-three two-chain coherence. These are integral maps; they do not identify the raw ordered tensors by averaging.

On the open three-color orbit, the comparison also has the usual induced-module description: the cyclic color assignments form \(R[C_3]\otimes M_0\), with point rotation acting by the opposite regular action and the geometric rotation on \(M_0\). Derived point coinvariants recover the transported geometric action without a factor of three. At a full collision or a full marked endpoint, the color orbit has fixed strata; their group-homology and chiral residue corrections are not removed by this open-stratum description.

## The retained residue

The principal parts of (12) are particularly small. For a regular local test

\[
G(s)=G_0+sG_1+O(s^2),
\]

the residues with the actual logarithmic differential are

\[
\begin{array}{c|c|c}
\text{divisor}&s&\operatorname{Res}(hG\,d\log(\text{transverse variable}))\\ \hline
x=y&x/y-1&-4H(y,z)G_0\\
y=z&y/z-1&-4H(x,z)G_0\\
z=x&z/x-1&0\\
x=1&x-1&-4G_1+4H(y,z)G_0\\
y=1&y-1&4G_1\\
z=1&z-1&-4H(x,y)G_0.
\end{array}
\tag{15}
\]

For example, at \(x=1+s\),

\[
h=-\frac4{s^2}-\frac{4(1-H(y,z))}{s}+O(1),
\qquad
h\,d\log x=
\left(-\frac4{s^2}+\frac{4H(y,z)}s+O(1)\right)ds.
\tag{16}
\]

At \(y=1+s\), the logarithmic principal part is \(4s^{-2}ds\), with zero simple residue. Hence the marked double poles in (15) produce actual first-Hasse coefficients. They must not be replaced by their residues on constant test functions.

For a singular OPE test, the full Laurent expansion of \(h\), rather than only (15), is used. It is an integral Hasse expansion, and only finitely many terms meet the retained state and endpoint grades. The companion note supplies its coefficient formula. Thus (15) states the regular-input part of the correction, not an omission of higher singular OPE contacts.

## Ordered global two-chain

Let \(a,b\) be actual seed states, possibly on distinct original sheets, and let \(F,G\) be retained integral global current coefficients. Form the raw ordered two-insertion source with scalar kernel

\[
H(x,y)F(x)G(y).
\tag{17}
\]

Use the original state frames and logarithmic differentials at both points, together with the original coefficient module at the marked identity and the matched node propagator when the source is sewn. This belongs to the full current-plus-diagonal-pole source; it is not merely an ordinary CE chain of the current Lie algebra.

Its diagonal boundary is the negative of the normal-product current with coefficient \(F(y)G(y)\) when the two fields are on separate sheets. The other boundary rows are the actual marked-point residues and the paired node residues. They are obtained by expanding (17) at \(x=1\) and \(y=1\) before acting on the original module. No endpoint is replaced by a rank.

For precision, if \(\operatorname{wt}a=r\), the first marked action is the finite operator-valued residue

\[
\mathcal E_a(y)=
\operatorname{Res}_{s=0}
H(1+s,y)F(1+s)(1+s)^{r-1}Y(a,s)\,ds.
\tag{18}
\]

The second is defined with \(H(x,1+s)G(1+s)\) and the weight of \(b\). In the convention where the collision term has a minus sign, the two marked rows are the remaining \(a\)-current acting on the second residue, minus the remaining \(b\)-current acting on (18). This is the elliptic version of the four endpoint rows in the [local residue formula](ternary-chiral-frobenius.md#local-normal-product-collision).

Equations (17)–(18) give an actual integral global representative for the pairwise collision relation. They do not say that its marked and node rows vanish. Iteration to three sheets uses three cyclic choices of collision tree; their exact difference is controlled by (11) and the residue rows (15).

## State-valued faces of the coefficient homotopy

The residues of \(h\) can be attached to actual fields before any scalar evaluation. For example, along \(x=y\), put \(s=x/y-1\). For homogeneous \(a,b\), the complete collision state is

\[
\mathcal D_{xy}(a,b)
=\sum_{j\ge-1}
\left[s^j\right]\!
\left(h(y(1+s),y,z)(1+s)^{\operatorname{wt}a-1}\right)a_jb.
\tag{18a}
\]

This is a finite sum for fixed input states. Other retained scalar current coefficients are multiplied inside the coefficient extraction. In particular,

\[
\mathcal D_{xy}(a,b)
=-4H(y,z)\,a_{-1}b
+\text{the displayed finite sum over }j\ge0.
\tag{18b}
\]

For separate sheets, every \(a_jb\) with \(j\ge0\) is zero, so (18b) is exact without a further term. The \(y=z\) face has the analogous leading state \(-4H(x,z)b_{-1}c\). The \(z=x\) face has no coefficient pole, but its regular Taylor coefficients still pair with singular OPE modes when the inputs are not on separate sheets; that face is not discarded in the general state row.

At the marked point, use the literal coefficient module \(M\), which may be the original functional-dual module. For unit scalar current test, define

\[
\begin{aligned}
\mathcal M_x(a;m)
&=\operatorname{Res}_{s=0}
h(1+s,y,z)(1+s)^{\operatorname{wt}a-1}Y_M(a,s)m\,ds,\\
\mathcal M_y(b;m)
&=\operatorname{Res}_{s=0}
h(x,1+s,z)(1+s)^{\operatorname{wt}b-1}Y_M(b,s)m\,ds,\\
\mathcal M_z(c;m)
&=\operatorname{Res}_{s=0}
h(x,y,1+s)(1+s)^{\operatorname{wt}c-1}Y_M(c,s)m\,ds.
\end{aligned}
\tag{18c}
\]

All coefficients belong to the original integral module: these are seed modes acting on \(M\), not products of two physical-dual states. Their full finite mode expansions have principal rows

\[
\begin{aligned}
\mathcal M_x(a;m)
={}&-4a_{-2}m
+4\bigl(H(y,z)-\operatorname{wt}a\bigr)a_{-1}m
+\sum_{j\ge0}c_{x,j}(y,z,q)a_jm,\\
\mathcal M_y(b;m)
={}&4b_{-2}m+4\operatorname{wt}b\,b_{-1}m
+\sum_{j\ge0}c_{y,j}(x,z,q)b_jm,\\
\mathcal M_z(c;m)
={}&-4H(x,y)c_{-1}m
+\sum_{j\ge0}c_{z,j}(x,y,q)c_jm.
\end{aligned}
\tag{18d}
\]

Each \(c_{\bullet,j}\) is defined by the exact coefficient extraction in (18c), using the integral Hasse expansion in the companion note. The sums truncate on the actual module input. For a scalar current coefficient with a pole at the marking, that coefficient is also inserted inside (18c); its additional negative and nonnegative modes are retained.

The two leading translation rows have a useful exact Ward form:

\[
a_{-2}+(\operatorname{wt}a)a_{-1}
=[T+L_0,a_{-1}].
\tag{18e}
\]

Thus these are genuine mode commutators, not merely derivatives of an unlabelled scalar kernel.

For the actual vacuum endpoint and unit scalar test, the regular OPE modes vanish. Equations (18c)–(18e) reduce to

\[
\boxed{
\begin{aligned}
\mathcal M_x(a;\mathbf1)
&=-4(a\circ\mathbf1)+4H(y,z)a,\\
\mathcal M_y(b;\mathbf1)
&=4(b\circ\mathbf1),\\
\mathcal M_z(c;\mathbf1)
&=-4H(x,y)c.
\end{aligned}}
\tag{18f}
\]

The translation terms in this special case are actual global primal Ward boundaries with unit normalization:

\[
\mathcal R_X(a,\mathbf1;q)=a\circ\mathbf1.
\tag{18g}
\]

Indeed, every positive-\(q\) term of the global \(X\)-kernel has only singular products \(a_j\mathbf1\), \(j\ge0\), and these vanish. The \(H\)-weighted endpoint rows, all terms for nonvacuum or physical-dual coefficients, and the node contact remain. Equation (18g) is not applied to the singular scalar coefficients of the holomorphic row without first retaining their complete residue expansion.

These formulas give explicit face labels for the colored residue transfer in the cyclotomic branch. Its group-cochain contraction must be applied before the Hasse quotient: multiplication by \(h\) need not preserve that quotient. The first-Hasse rows (18c)–(18e) are precisely part of the correction when the raw Hasse differential is included.

## Node return and literal holomorphic row

For an actual mode \(A\) of energy degree \(d\), the retained seam differential is

\[
d_q(A\otimes\varphi\otimes v)
=\varphi\otimes Av-q^d(\varphi\circ A)\otimes v.
\tag{19}
\]

The original creator primitive therefore still has

\[
\boxed{d_qh_n=c_n-Dq^nc_0.}
\tag{20}
\]

The cyclic cube retains \(D^3q^{3n}c_0^{\otimes3}\). Its physical factor \(q^{-3n}\) makes this a constant return, so (13) does not authorize discarding it.

The holomorphic state row is kept in its actual elliptic form

\[
W_\alpha(q)=\alpha\omega+\sum_{m\ge1}q^mw_m
=\sum_i\mathcal R_X(u_i,v_i;q),
\tag{21}
\]

with the original nonunit \(\alpha\), witness states, and complete Ward correction. It is not divided by \(\alpha\), replaced by a finite vacuum-matrix identity, or changed to a deeper clearing. Any use of (12) on (21) retains all of its state labels and the corresponding collision/end-point residues.

## Present boundary

Multiplication by \(h\) is a valid coefficient Tate homotopy but not a chiral chain map. The difference between the chiral differential of \(hm\) and the desired primitive contains exactly the diagonal and marked-point residues above, along with the original node return. The next step is to transport this complete finite residue source through the cyclic bar comparison, retaining its fixed collision strata and its physical-dual evaluator.

The finite sphere generator-period carrier from [the holomorphic cycle reduction](holomorphic-cycle-period.md) can bound the sphere part of these corrections after an actual residue reduction. It does not by itself kill the elliptic marked-point or node contact. No global marked nullhomotopy or ternary divisibility proof is asserted.
