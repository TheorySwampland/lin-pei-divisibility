# The quartic period of a strong-generator sphere cycle

Research date: 2026-10-28. The quartic operation on an actual degree-one sphere cycle descends to \(H_1(C_\bullet)/2H_1(C_\bullet)\). It is additive and fourth-power semilinear. Its boundary homotopy, polarization and finite strong-generator carrier are explicit below. Only diagonal words survive in the odd cyclic cohomology of a free source of odd cycles; period-two and free four-element orbits do not add generators.

The full variation of a primitive also has a lower alternating vacuum period \((v z v z)_{(1,2)}\). This term is killed by two and vanishes when \(v=Dc_0\) with \(D\) even. It must be retained before applying that parity condition.

These periods describe the source ambiguity of coherent primitive variation. Every varied primitive has the same endpoint boundary, so its fixed endpoint evaluation is unchanged. A scalar pairing on the period carrier still requires an actual chiral evaluator that annihilates the boundary homotopies displayed here.

The [finite sphere-period theorem](holomorphic-cycle-period.md) supplies the raw two-current collision differential and the strong-generator carrier. This note uses that complex, including diagonal poles and endpoint terms. It does not replace it by an ordinary current Chevalley–Eilenberg complex. The unit entry was reread in full for this batch. These are author derivations awaiting independent review; no selected holomorphic vanishing is proved.

## The actual chain and its finite generator

Work over the dyadic DVR \(R\), and retain total conformal degree zero. The actual chain complex has

\[
C_0=S^\vee\otimes S,\qquad
d_1[u;m;\varphi;v]
=\varphi\otimes u_mv-(\varphi\circ u_m)\otimes v.
\tag{1}
\]

Its degree-one source includes the full Hasse translation quotient. The degree-two source is the raw module

\[
R[z_1^{\pm1},z_2^{\pm1},(z_1-z_2)^{-1}]
\otimes S^{\otimes2}\otimes S^\vee\otimes S,
\tag{2}
\]

with the diagonal collision and all four endpoint residues. The source formula is [Cardoso–van Ekeren–Guzman–Heluani, arXiv:2408.06444v1, equation (4.2)](https://arxiv.org/html/2408.06444v1#S4); the integral identities used here are retained in the linked unit note.

Choose the actual finite homogeneous strong generators \(g_i\) of weights \(h_i>0\). The cycles

\[
Q(g_i,j;\varphi)=[g_i;j;\varphi;\mathbf1],
\qquad
0\le j<h_i,\quad
\varphi\in S_{h_i-j-1}^\vee
\tag{3}
\]

give the finite free carrier

\[
\mathcal E_S=
\bigoplus_i\bigoplus_{j=0}^{h_i-1}S_{h_i-j-1}^\vee
\twoheadrightarrow H_1(C_\bullet).
\tag{4}
\]

The source reduction is genuinely a two-current reduction. In particular its normal-product step is

\[
\begin{aligned}
d_2\left(\frac{z_2^m}{z_1-z_2}
a\otimes b\otimes\varphi\otimes\mathbf1\right)
={}&-Q(a_{-1}b,m;\varphi)\\
&+\sum_{j\ge0}Q(b,m+j;\varphi\circ a_{-j-1})\\
&+\sum_{j\ge0}Q(a,j;\varphi\circ b_{m-j-1}).
\end{aligned}
\tag{5}
\]

Both endpoint sums are retained. The preceding note proves that (4) is surjective and that \(H_1(C_\bullet)\) is finite torsion, using the stated characteristic-zero comparison and rationality. No integral homology vanishing or bound on the two-current witnesses is assumed.

## The signed cyclic period

Use the cyclic total differential from [the fourfold sphere ladder](dyadic-sphere-transgression.md), with bidegree \((p,q)\), total degree \(q-p\), and

\[
\mathscr D=d+(-1)^q\delta,\qquad
\delta=g-1\text{ for }p\text{ even},\quad
\delta=N\text{ for }p\text{ odd}.
\tag{6}
\]

Here \(g\) is left cyclic rotation with the Koszul sign, and \(N=1+g+g^2+g^3\). Use the complete Tate total complex, with the bounded tensor expressions below interpreted literally.

For \(z\in C_1\) with \(dz=0\), define

\[
\Gamma_4(z)=(z^{\otimes4})_{(3,4)},\qquad
\gamma_4(z)=[\Gamma_4(z)]\in
H_1\!\left(\widehat{\operatorname{Tot}}_{C_4}(C_\bullet^{\otimes4})\right).
\tag{7}
\]

The odd degree of \(z\) gives \(g(z^{\otimes4})=-z^{\otimes4}\). Thus \(N(z^{\otimes4})=0\) and (7) is a cycle. Its two-torsion is explicit:

\[
\boxed{\mathscr D\!\left(-z^{\otimes4}_{(2,4)}\right)
=2\Gamma_4(z).}
\tag{8}
\]

For a free \(R\)-module \(A\) placed in degree one, the action on \(A^{\otimes4}\) is minus the ordinary cyclic permutation. Its word orbits give the following odd group cohomology.

| Word orbit | Incoming \(g-1\) and outgoing \(N\) | Contribution |
| --- | --- | --- |
| Constant word | \(g-1=-2,\ N=0\) | \(R/2R\) |
| Period-two word pair | \(g=-\text{swap},\ N=2(1-\text{swap})\) | \(0\) |
| Free four-element orbit | Signed regular representation | \(0\) |

For period two, the norm kernel is the line spanned by the sum of the two words, and that entire line is the image of \(g-1\). The signed four-element permutation lattice is isomorphic to the ordinary regular lattice by alternating basis signs. Thus no extra mixed-word generator survives in odd cohomology. The diagonal description is a calculation on the free cycle carrier; it does not assert that the whole sphere homology is free.

## Polarization and actual boundary homotopy

Let \(a,b\) be actual degree-one cycles. Concatenate letters to denote tensor products, and put

\[
\mathcal P(a,b)=
-(aaab+abaa+abbb+bbab+aabb+bbaa+abab).
\tag{9}
\]

Every letter is odd. Expanding the fourteen mixed words gives the integral polarization identity

\[
\boxed{
\mathscr D\bigl(\mathcal P(a,b)_{(2,4)}\bigr)
=\Gamma_4(a+b)-\Gamma_4(a)-\Gamma_4(b).
}
\tag{10}
\]

For an ordinary orbit of length four, its unsigned orbit sum is \((g-1)(-w-r^2w)\), where \(r\) denotes unsigned rotation. The alternating orbit has length two and its sum is \((g-1)(-w)\). These four necklaces give exactly (9). Hence \(\gamma_4\) is additive, while scalar multiplication obeys

\[
\gamma_4(rz)=r^4\gamma_4(z)\qquad(r\in R).
\tag{11}
\]

If \(z=d_2B\), retain the actual raw two-current chain \(B\) from (2). Its degree is two, so it is even, while \(z\) is odd. Define

\[
\begin{aligned}
\mathscr B_4(B,z)={}&
(Bzzz)_{(3,5)}
+(BzzB+BzBz+BBzz)_{(4,6)}\\
&-(BzBB+BBzB)_{(5,7)}
-2(BBBB)_{(6,8)}.
\end{aligned}
\tag{12}
\]

If \(W_1,W_2,W_3,W_4\) denote the four displayed internal chains, their complete equations are

\[
\begin{aligned}
dW_1&=z^{\otimes4},&
dW_2&=NW_1,\\
dW_3&=-(g-1)W_2,&
dW_4&=NW_3,&
(g-1)W_4&=0.
\end{aligned}
\tag{13}
\]

The signs in (6) consequently give

\[
\boxed{\mathscr D\mathscr B_4(B,z)=\Gamma_4(z).}
\tag{14}
\]

These formulas use only \(d_2B=z\), \(d_1z=0\), and the tensor differential. They therefore retain the full actual diagonal-pole and endpoint operations inside \(B\). They hold for a finite sum of such raw chains as well. No replacement of \(d_2\) by a current Lie bracket is made.

The boundary primitive (12), the fourteen-term polarization (10), and the variation calculation below were checked by direct symbolic expansion of the signed tensor differential. They are finite identities over \(\mathbb Z\), hence valid over the ramified DVR.

Combining (8), (10), and (14) proves the desired factorization

\[
\boxed{
\gamma_4:H_1(C_\bullet)/2H_1(C_\bullet)
\longrightarrow
H_1\!\left(\widehat{\operatorname{Tot}}_{C_4}
(C_\bullet^{\otimes4})\right).
}
\tag{15}
\]

It is additive and fourth-power semilinear. In particular, a rewrite by an actual degree-two collision boundary has zero quartic period.

## The lower vacuum period in primitive variation

Write \(dh=c-v\), \(v=Dc_0\), and let \(z\) be an actual one-cycle. Both \(h\) and \(h+z\) are primitives with the same endpoints. Their fourfold ladders differ by a total cycle.

To compute its universal source form, use the finite free interval-plus-cycle model and project \(c\mapsto v\), \(h\mapsto0\), \(z\mapsto z\). The fourfold tensor projection is an equivariant bounded quasi-isomorphism. This comparison has a finite integral homotopy on the total complex: on one factor set \(H(c)=h\), \(H(v)=H(h)=H(z)=0\), use the usual tensor contraction \(S=\sum_{i=0}^3\pi^{\otimes i}\otimes H\otimes1^{\otimes(3-i)}\) with graded tensor signs, and write \(t=(-1)^q\delta\). Then

\[
\mathcal H=\sum_{k=0}^3(-1)^kS(tS)^k,\qquad
\mathscr D\mathcal H+\mathcal H\mathscr D=1-\pi^{\otimes4}.
\]

The finite expansion terminates because \(S\) raises internal degree and this model has internal degrees at most four. It follows either by expanding and cancelling adjacent terms or from \(dS+Sd=1-\pi^{\otimes4}\), \(S^2=0\), and the fact that the projection commutes with the cyclic differential. Thus the projected cycle represents the original variation class. Applying this projection to the explicit ladder gives

\[
\begin{aligned}
L_1&=zvvv+vzvv+vvzv+vvvz,\\
L_2&=zvvz+vzvz+vvzz,\\
L_3&=zvzz+zzzv+zzvz+vzzz,\\
L_4&=zzzz,
\end{aligned}
\qquad L_j\in(p,q)=(j-1,j).
\tag{16}
\]

All letters in (16) are internally closed. Define the finite incoming chain

\[
U=
-(zvvv)_{(-1,1)}
-(vvzz+vzzv+zzvv)_{(0,2)}
-(vzzz)_{(1,3)}.
\tag{17}
\]

The incoming norm at group degree \(-1\) is essential. Directly,

\[
\boxed{
(L_1+L_2+L_3+L_4)-\mathscr DU
=(vzvz)_{(1,2)}+(z^{\otimes4})_{(3,4)}.
}
\tag{18}
\]

Thus the total source ambiguity has two terms:

\[
\eta_v(z)=[(vzvz)_{(1,2)}],\qquad \gamma_4(z).
\tag{19}
\]

On \(a=vzvz\), one has \(g^2a=-a\), so \(Na=0\). Moreover

\[
(g-1)(a+ga)=-2a.
\tag{20}
\]

The lower period is therefore killed by two. Its mixed polarization in \(z\) is also a \(g-1\) boundary, because
\[
v z_1 v z_2+v z_2 v z_1
=(1-g^2)(v z_1 v z_2).
\]
It is quadratic in \(z\) and in the even cycle \(v\).

This lower operation also vanishes on an actual boundary. If \(z=d_2B\), its complete primitive is
\[
\mathscr D\left(
(vBvz)_{(1,3)}
+(vBvB+BvBv)_{(2,4)}
\right)=(vzvz)_{(1,2)}.
\]
Indeed the internal differential of the second term is \(N(vBvz)\), while its \(g-1\) is zero. Thus the lower source term also descends through the actual collision relations.

For the actual vacuum endpoint \(v=Dc_0\), put \(a_0=c_0zc_0z\). If \(D\) is even,

\[
\boxed{
(vzvz)_{(1,2)}
=\mathscr D\left(
-\frac{D^2}{2}(a_0+ga_0)_{(0,2)}
\right).
}
\tag{21}
\]

The coefficient in (21) is integral under the stated parity condition. Hence on the remaining even-\(D\) branch, the full source ambiguity of primitive variation reduces to the pure quartic carrier (15). Before that condition, the lower vacuum period must be kept.

This reduction does not change the fixed endpoint observation. Every varied ladder still has boundary \(c^{\otimes4}-v^{\otimes4}\); any prescribed degree-zero evaluator has the same value on those endpoints. Nor does the reduction identify a twisted cyclic vacuum return with the result of collapsing each endpoint separately to \(Dc_0\). Such a comparison must retain its vacuum multiplicity labels and contact.

## Reflection fixes the pure quartic carrier

Let \(\rho\) reverse the four tensor factors with the Koszul sign, so \(\rho g\rho=g^{-1}\). On the periodic cyclic complex an explicit lift of group inversion in degree \(p\) is

\[
\rho_p=(-g)^{\lceil p/2\rceil}\rho.
\tag{22}
\]

It squares to one and commutes with the total differential. For even \(p\), the identity \(g^{-1}-1=-g^{-1}(g-1)\) gives the required intertwining; for odd \(p\), use \(gN=N\). This provides a concrete reflection action on the cyclic period model.

On four identical odd cycles, reversal has sign \((-1)^6=+1\), and \(g^2=1\). At group degree three,

\[
\boxed{\rho_3\Gamma_4(z)=\Gamma_4(z).}
\tag{23}
\]

Reflection thus preserves the quartic carrier and imposes no automatic vanishing. The lower alternating class in (19) is sent to its negative by \(\rho_1\); its two-torsion makes the corresponding homology class invariant as well. These facts concern the source period. They do not construct a dihedral sewing evaluator.

## A finite presentation of the generator-period obstruction

Choose bases in the low-grade literal duals occurring in (4), giving actual generator cycles \(q_1,\ldots,q_m\). Let

\[
\mathcal E_S\simeq R^m
\xrightarrow{q}Z_1(C_\bullet)
\longrightarrow H_1(C_\bullet)
\tag{24}
\]

be the specified map. Its relation module is a finite free full sublattice of \(R^m\), since the homology is finite torsion. Choose a basis of that relation module, expressed by a matrix \(A=(A_{ab})\), and retain actual witnesses

\[
\sum_a A_{ab}q_a=d_2B_b.
\tag{25}
\]

A witness in (25) is a finite raw two-current chain with the actual differential (2). The finite-generation theorem gives existence of finitely many such witnesses; it does not supply a uniform weight or pole-order bound or compute their coefficients for an arbitrary VOA.

Equations (10)–(14) now give the exact quartic relations

\[
2\gamma_4(q_a)=0,\qquad
\boxed{\sum_a A_{ab}^{\,4}\gamma_4(q_a)=0.}
\tag{26}
\]

Put \(\bar R=R/2R\), and let \(F^2:\bar R\to\bar R\) be \(r\mapsto r^4\). The \(\bar R\)-linear span of the actual quartic periods is therefore a quotient of the explicit finite module

\[
\boxed{
\mathcal P_4=
\operatorname{coker}_{\bar R}(\bar A^{[4]})
\cong
\bar R\otimes_{F^2,\bar R}
\bigl(H_1(C_\bullet)/2H_1(C_\bullet)\bigr),
}
\tag{27}
\]

where \(\bar A^{[4]}\) means entrywise fourth powers. The map sends the \(a\)-th generator to \(\gamma_4(q_a)\). It need not be injective.

At a ramified prime, (15) is not ordinarily \(\bar R\)-linear and its additive image need not equal the full span in (27). For example, a relation \(\pi^e q=d_2B\) yields the period relation \(\pi^{4e}\gamma_4(q)=0\), in addition to \(2\gamma_4(q)=0\). Replacing \(R/2R\) by the residue field, or suppressing the fourth powers, would lose this distinction.

Suppose a genuine selected chiral comparison induces an \(R\)-linear period functional
\[
\ell:
H_1\!\left(\widehat{\operatorname{Tot}}_{C_4}
(C_\bullet^{\otimes4})\right)\longrightarrow K/R.
\]
Only under that premise do the finitely many values \(\ell(\gamma_4(q_a))\) define scalar generator periods. Each is killed by two and the relations (26) hold. Their actual additive image consists of sums
\[
\sum_a r_a^4\,\ell(\gamma_4(q_a)),
\qquad r_a\in R,
\tag{28}
\]
with the original relations retained. Such a functional must annihilate the explicit homotopies (12) and (17), together with the actual collision witnesses (25); it is not created by the finite torsion theorem.

## Actual zero-period subsource

The formulas already eliminate specific actual sources. For \(a,b\in S_1\), the constant-kernel two-current chain in the sphere note satisfies

\[
d_2(a\otimes b\otimes\varphi_0\otimes\mathbf1)
=-Q([a,b],0;\varphi_0).
\tag{29}
\]

Hence a weight-one generator that is a literal integral sum of such commutators has zero quartic period. No integral perfectness of the whole weight-one Lie algebra is assumed.

The same conclusion applies to the central unit-current cycle, using its actual diagonal-pole primitive from the preceding note. It also applies to the unequal-current first-energy sphere cycle in [equation (21) of that note](holomorphic-cycle-period.md#an-actual-unequal-current-cycle-has-zero-first-energy-period): substituting its displayed two-chain into (12) proves zero quartic period at the original normalization. This statement does not extend that calculation to uncomputed higher energies.

The remaining ambiguity is consequently carried by the finite actual strong-generator quotient (27), with the scalar observation still requiring the fixed chiral evaluator. Generic rationality, reflection invariance, and the existence of the finite carrier do not determine those scalar periods or alter the original endpoint contact.
