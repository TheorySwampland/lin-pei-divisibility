# Global plumbing comparison

Status: both smoothing cocycles are realized on blowups of explicit cyclic deformation planes in the actual \(K_4\) stable-curve plumbing. The primitive fourfold character is excluded from the original four-point collision node. Proper four-point and Tate families supply global Ward connections intertwining forward sewing. The simultaneous \(K_4\) comparison and the critical norm cancellation remain open. Written 2026-10-23.

## Scope

The [entry](../ENTRY.md) was read in full, starting from the clean batch \(e1f7020\). The original nonunitary VOA scope is retained. The preceding local plumbing construction, self-dual cut module, and corrected insertion are accepted without a new audit.

The [relative sewing insertion](relative-sewing-insertion.md) used the smoothing cocycles

\[
g_3\lambda=\frac1{1-\lambda},\qquad
g_3q=(\lambda-1)q,
\]
\[
g_4\lambda=-\frac1\lambda,\qquad
g_4q=\lambda q.
\tag{1}
\]

At four, \(g_4^2q=-q\), while \(g_4^2\lambda=\lambda\). The question here is whether these are actual normal-coordinate actions in the global geometries already under consideration. The answer depends on the family.

## The original four-point collision has a different normal character

Normalize the parallelogram marks to

\[
0,\quad1,\quad1+\lambda,\quad\lambda
\quad\text{on }\mathbb P^1_w.
\tag{2}
\]

One cyclic rotation acts by

\[
g\lambda=-\lambda^{-1},\qquad
gw=\frac{w-1}{\lambda}.
\tag{3}
\]

Consequently

\[
g^2\lambda=\lambda,\qquad
g^2w=1+\lambda-w.
\tag{4}
\]

The cross ratio used in the collision construction is

\[
t=\frac1{1-\lambda^2},\qquad gt=1-t.
\tag{5}
\]

The collision divisor \(D_4=(\lambda^2-1)\) maps to the boundary \(t=\infty\) of the stable four-point moduli line. A normal parameter at that boundary is \(s=t^{-1}\). Its pullback and exact cyclic action are

\[
s=1-\lambda^2,\qquad
gs=-\lambda^{-2}s,\qquad
g^2s=s.
\tag{6}
\]

These identities hold over the DVR, including where the two generic branches of \(D_4\) merge above two.

There is also an intrinsic stable-curve explanation. At this boundary, the two pairs of opposite marks lie on the two components. The double rotation preserves each component and swaps its two marked points. Its derivative at the attaching node is \(-1\) on each branch. The smoothing normal is the tensor product of those two tangent lines, so its character is \(+1\).

**Normal-character obstruction.** No invertible change of the ordinary smoothing coordinate in this four-point family can turn (6) into \(gq=\lambda q\).

Indeed, \(g^2\) fixes the base coordinate \(\lambda\) and the actual smoothing coordinate \(s\). It therefore fixes every coordinate \(s'=s\,v(\lambda,s)\) obtained by an invertible formal change. The primitive lift in (1) instead has \(g^2q=-q\). The distinction remains after any faithfully flat coefficient extension with the same group action on scalars. A new cover or additional normal line would be additional geometry.

The mismatch is already visible in logarithmic differentials:

\[
g\,d\log s-d\log s=-2\frac{d\lambda}{\lambda},
\qquad
g\beta_4-\beta_4=\frac{d\lambda}{\lambda}.
\tag{7}
\]

Thus \(\beta_4+\tfrac12d\log s\) is invariant over the fraction field, whereas the integral combination furnished by this normal parameter is \(2\beta_4+d\log s\). The primitive correction \(\beta_4-d\log q\) from the preceding batch cannot be obtained by relabeling the ordinary four-point smoothing parameter.

This excludes that particular identification. It does not exclude a construction on a different stable-curve family.

## A cyclic plumbing chart of the \(K_4\) curve

Use the actual genus-three stable curve from [the cyclic sewing construction](sewing-symmetry-prime.md#genus-three-curve). Its four components are projective lines, each with three node branches at \(0,1,\infty\).

For \(C_4\), orient the square \(1\to2\to3\to4\to1\). On each component put the outgoing, incoming, and diagonal node branches at \(1,\infty,0\). The generator takes one component to the next by the identity in these coordinates. Choose the same translated coordinate at every outgoing branch and the same inverse coordinate at every incoming branch. Then the four active plumbing parameters satisfy exactly

\[
g(t_1,t_2,t_3,t_4)=(t_2,t_3,t_4,t_1).
\tag{8}
\]

For \(C_3\), orient the triangle \(1\to2\to3\to1\), use the same active branch coordinates, and retain the three spoke nodes. The generator is again the identity between active components, so

\[
g(t_1,t_2,t_3)=(t_2,t_3,t_1).
\tag{9}
\]

The fourth component only permutes its three unsmoothed spoke branches.

These are ordinary partial plumbing families: at active edge \(e\) the chart is \(x_e y_e=t_e\), and the remaining nodes are left unsmoothed. The rational normalization components and their branch coordinates are defined over \(R\). The same component and node maps give an equivariant formal plumbing diagram over \(R[[t_1,\ldots,t_r]]\); no averaging over the cyclic group is used. This is the formal neighborhood of the proper stable curve, rather than a collection of unrelated nodal germs. The standard nodal local model is \(xy=t\), as in [Stacks Project, §53.20](https://stacks.math.columbia.edu/tag/0C58).

Only the cyclic actions (8)–(9) are used. In particular, no simultaneous integral linearization of every automorphism of the \(K_4\) curve is assumed.

## The actual threefold deformation plane

Inside the three-parameter chart take the invariant plane

\[
t_1+t_2+t_3=0.
\tag{10}
\]

It is a flat two-dimensional formal plane over \(R\), including at three. Blow up its origin. In the chart

\[
t_1=q,\qquad
t_2=(\lambda-1)q,\qquad
t_3=-\lambda q,
\tag{11}
\]

the cyclic permutation (9) gives

\[
\boxed{gq=(\lambda-1)q,\qquad
g\lambda=\frac1{1-\lambda}.}
\tag{12}
\]

The chart is stable on the open locus where \(\lambda\) and \(\lambda-1\) are units, which contains the fixed divisor \(\lambda^2-\lambda+1=0\). Formula (12) is precisely the threefold cocycle in (1).

Thus the smoothing logarithm used previously is the radial coordinate of an actual cyclic multi-node deformation. The exceptional projective line records the direction of the three smoothing parameters. Its two generic fixed directions are the eigenlines of the cyclic action, and satisfy \(\lambda^2-\lambda+1=0\).

No new graph automorphism or independent scalar character was added. This realizes the geometric cocycle on a stable-curve plumbing base. It does not identify this genus-three family with the original genus-zero triangle configuration.

## The actual fourfold deformation plane

Inside the square chart take the invariant plane

\[
t_3=-t_1,\qquad t_4=-t_2.
\tag{13}
\]

This is also flat over \(R\), including at two. On its coordinates \((t_1,t_2)\), the generator is the integral order-four transformation

\[
g(t_1,t_2)=(t_2,-t_1).
\tag{14}
\]

Blow up the origin. The chart

\[
t_1=q,\qquad t_2=\lambda q,\qquad
t_3=-q,\qquad t_4=-\lambda q
\tag{15}
\]

has the exact action

\[
\boxed{gq=\lambda q,\qquad
g\lambda=-\lambda^{-1}.}
\tag{16}
\]

In particular, \(g^2q=-q\) is now forced by the actual graph action on its deformation plane. The primitive character is the action on the tautological radial line of this blowup.

This supplies a positive realization of the extra character from the preceding nodal germ. It also explains why it was unavailable in (6): the ordinary four-point boundary had a single smoothing direction on which the double rotation was trivial; the \(K_4\) construction retains a two-dimensional plane on which the double rotation is \(-I\).

The divisor \(\lambda^2-1=0\) is present on the exceptional parameter line with exactly the established \(C_4\)-action. It does not describe an additional node of the generic \(K_4\) fiber: when \(q\ne0\) and \(\lambda\) is a unit, all four active edge parameters in (15) are nonzero. The interpretation of its principal-part kernel therefore remains a fixed-direction or correspondence construction on the deformation base. A direct identification with an OPE collision in this new family is not inferred.

There can be no nonzero equivariant section of this radial line over the original shape curve with its given action: \(g^2\) fixes that curve but acts by \(-1\) on the line. Thus a comparison with the original four-point family must retain the additional deformation direction or use a correspondence; it cannot be a nonzero equivariant substitution \(q=b(\lambda)\).

## The sewing degree changes under this realization

The active cycle has the exact vacuum-propagation sector

\[
Z(Q)=\sum_{h\geq0}d_hQ^h,\qquad
Q=t_1\cdots t_r,
\tag{17}
\]

as established in [the actual cyclic sector](sewing-symmetry-prime.md#exact-vacuum-sector). A self-dual cut module permits the integral one-loop contraction in this sector. This does not imply integrality of the full genus-three vacuum section or of sectors with arbitrary nonvacuum states on the other edges.

Under (11) and (15), respectively,

\[
Q=u_r(\lambda)q^r,\qquad
u_3=-\lambda(\lambda-1),\qquad
u_4=\lambda^2.
\tag{18}
\]

Both \(Q\) are invariant. The radial derivative therefore acts on this actual sector by

\[
D_q Z(Q)=r\sum_h h d_hQ^h.
\tag{19}
\]

The factor \(r\) is geometric: the radial parameter smooths all active nodes simultaneously. One cannot apply the single-node formula from the preceding batch with \(q^h\) in place of \(Q^h\).

There is an integral higher derivative retaining the desired moment modulo \(r\). The multiplicative divided derivative

\[
\mathscr D_r=\binom{D_q}{r}
\tag{20}
\]

is integral on formal monomials, since it acts on \(q^k\) by \(\binom{k}{r}\). Equivalently, it is the coefficient of \(s^r\) in the actual base change \(q\mapsto(1+s)q\). Thus on (17),

\[
\mathscr D_r Z(Q)=
\sum_h\binom{rh}{r}d_hQ^h.
\tag{21}
\]

For \(r=3,4\), the established integral congruence is
\(\binom{rh}{r}\equiv h\pmod r\). Critical extraction gives the exact scalar comparison

\[
\operatorname{CT}_q
\left(Q^{-n}\mathscr D_r Z(Q)\right)
=\binom{rn}{r}d_n
\equiv n d_n\pmod r.
\tag{22}
\]

Since \(u_r\) is a unit along the selected divisors, the factor \(Q^{-n}=u_r^{-n}q^{-rn}\) is legitimate in this Laurent extraction. It is invariant, and (20) commutes with the cyclic action \(q\mapsto a(\lambda)q\). Consequently the coefficient calculation is equivariant on the actual scalar sewing sector.

Equation (22) does not yet construct the corresponding divided operator on the full integral global Ward quotient. Preservation by an ordinary logarithmic connection does not by itself imply preservation by its divided polynomials. Such an upgrade needs an integral formal transport action on that quotient. The supplied coordinate distributions give the local input; compatibility across the simultaneous \(K_4\) plumbing remains to be proved.

## The active-cycle Tate parameter

There is an explicit normalization coordinate relating this cycle to the Tate family. On component \(i\), use the coordinate \(z_i\) with outgoing and incoming branches at \(1,\infty\). The active gluing equation is

\[
(z_i-1)z_{i+1}^{-1}=t_i,
\qquad
z_{i+1}=\frac{z_i-1}{t_i}.
\]

Put \(P_0=1\), \(P_j=t_1\cdots t_j\), \(S_0=0\), and \(S_j=\sum_{k=0}^{j-1}P_k\). Composing around the cycle gives the exact affine monodromy

\[
z_1\longmapsto \frac{z_1-S_r}{Q}.
\]

Its fixed point is \(z_*=S_r/(1-Q)\). Both \(S_r\) and \(1-Q\) are units in the formal parameter ring. Translation to \(X=z_1-z_*\) turns the monodromy into \(X\mapsto Q^{-1}X\). Thus the annular uniformization of the active-cycle normalization has Tate parameter exactly \(Q\), with no unspecified scalar or nonlinear parameter correction.

The retained branches at \(z_i=0\) also have explicit positions. Normalize the multiplicative Tate coordinate so that the first is at one. Their positions are

\[
p_i
=1-\frac{(1-Q)S_{i-1}}{S_r}
=P_{i-1}\times(\text{a unit in }R[[t_1,\ldots,t_r]]).
\]

After (11) or (15), \(p_i=q^{i-1}\) times a shape-dependent unit. Hence their logarithmic radial derivatives have integral expansions,
\[
D_q\log p_i=(i-1)+qR[\lambda,\text{allowed shape units}^{-1}][[q]].
\]

This determines the additional marked-point data needed to compare the cycle with a pointed Tate curve. It does not justify omitting those marks: in the \(K_4\) curve they are the unsmoothed spoke or diagonal branches.

## An actual proper global Euler comparison

A separate calculation now resolves the global Euler-lift problem for a concrete proper four-point family. Start with the four sections \(0,q,1,\infty\) of \(\mathbb P^1_z\), and blow up \((z,q)\). The stable coordinates on the bubble are \(x=z/q\) and \(x-1\), while the outer coordinates remain \(z-1,z^{-1}\).

The [global Ward calculation](global-ward-euler-lift.md) constructs

\[
\nabla_{\mathrm{st}}
=D_q+H_0+H_q+T_q,
\qquad H_i=L_0^{(i)},\quad T_q=L_{-1}^{(q)}.
\tag{23}
\]

The term \(T_q\) corrects the moving mark, and the two grading terms correct the stable coordinate rescaling. This operator preserves every actual global regular-current relation, including the integral current lattice at the node. Its proof checks the current derivative on the main, bubble, and plumbing charts; it does not assume flatness of the quotient.

For the constant normalization into two three-pointed spheres, the forward sewing map \(\mathsf S\) satisfies

\[
\boxed{D_q\mathsf S=\mathsf S\nabla_{\mathrm{st}}.}
\tag{24}
\]

The comparison uses the actual bubble Ward relation
\(H_0+H_q+T_q-L_0^{\mathrm{node}}=0\).
Thus the external-coordinate correction is identified with the node energy globally, without a factor two and without a sewing isomorphism.

This supplies a proper-family realization of the local insertion from the preceding batch. It does not automatically supply a compatible connection for the simultaneous cyclic \(K_4\) family: the base map, all node coordinates, and external corrections must be tracked together there. Nor does (24) establish the cyclic norm cancellation.

The four-point construction also has an integral divided extension. For \(u=1+\epsilon\), its explicit formal transport is

\[
\mathcal P_u
=e^{\epsilon T_q}u^{H_0+H_q}
\circ(q\mapsto uq).
\tag{25}
\]

Its coefficients preserve the global current lattice on the main, bubble, and node charts. Thus \([\epsilon^r]\mathcal P_{1+\epsilon}=\binom{\nabla_{\mathrm{st}}}{r}\) preserves the Ward relation submodule integrally. For an external homogeneous tensor \(v\) of combined bubble weight \(h_0+h_q\),

\[
\binom{\nabla_{\mathrm{st}}}{r}(q^kv)
=q^k\sum_{j=0}^r
\binom{k+h_0+h_q}{r-j}T_q^{(j)}v.
\tag{26}
\]

This supplies a concrete formal transport model for the additional requirement following (22). It is established on this proper four-point family, rather than inferred by dividing a first-order Ward identity. Divided compatibility with sewing in a possibly torsion target still requires care: cancellation of \(r!\) is justified after a compatible evaluation to a torsion-free scalar module, and is not asserted for every integral coinvariant quotient.

## An actual global Tate insertion

The [Tate Euler construction](tate-global-euler-lift.md) gives a second proper global comparison, now on the one-pointed formal Tate curve itself. Put

\[
\mathcal Z(z,Q)=\frac{z}{z-1}
-\sum_{s\geq1}\frac{Q^s}{1-Q^s}(z^s-z^{-s}).
\]

Its quasiperiodicity \(\mathcal Z(Qz,Q)=\mathcal Z(z,Q)-1\) makes
\[
D_Q-\mathcal Z(z,Q)\,z\partial_z
\]
a global meromorphic lift of the base Euler derivation, with its pole at the identity. On the node \(zw=Q\), \(\mathcal Z\) is an integral regular series. The full state and current corrections, including the positive Virasoro terms and the conformal-vector central term, preserve the regular node lattice and descend under the deck transformation.

With identity coordinate \(u=z-1\), the resulting global Ward connection is

\[
\nabla_{\mathrm{Tate}}
=D_Q+\operatorname{Res}_{u=0}
(1+u)\mathcal Z(1+u,Q)Y(\omega,u)\,du.
\tag{27}
\]

The theorem is proved on the actual global regular-current relation submodule. In particular, it is not deduced merely from the scalar vector field. Its integral Laurent expansion begins
\[
(1+u)\mathcal Z(1+u,Q)=u^{-1}+2+u+O(Q),
\]
and gives the exact identity \(\nabla_{\mathrm{Tate}}\mathbf1=\omega\).

For normalization to a three-pointed projective line, the forward sewing map \(\mathsf S_{\mathrm{Tate}}\) satisfies

\[
D_Q\mathsf S_{\mathrm{Tate}}
=\mathsf S_{\mathrm{Tate}}\nabla_{\mathrm{Tate}}.
\tag{28}
\]

Here the global Virasoro current on the normalization has two node residues whose actions on \(C(Q)\) cancel to \(-L_0C(Q)\). The remaining external residue is exactly the term in (27). This proves (28) without a sewing isomorphism or flatness assumption.

The canonical integral three-point scalar pairing therefore sends
\[
\mathsf S_{\mathrm{Tate}}\mathbf1\longmapsto Z(Q),
\qquad
\mathsf S_{\mathrm{Tate}}\omega\longmapsto D_QZ(Q).
\]
Thus the critical moment \(n d_n\) is the output of an actual proper global Ward insertion. This supplies the one-node global map needed before comparison with the cyclic \(K_4\) geometry.

There are still two specific comparison requirements. The retained marked points \(p_i\) in the active-cycle normalization need their external-coordinate corrections. Also, the base map \(Q=u_r(\lambda)q^r\) sends the radial logarithmic derivation to \(rD_Q\). A first-order Tate connection does not remove that ramification factor, or establish an integral divided Tate connection. Neither requirement is supplied by the four-point divided construction alone.

## Remaining comparison

The primitive smoothing cocycles now have actual stable-curve origins in (12) and (16). The original four-point normal character has also been determined and excludes one previously possible identification. The \(K_4\) realization retains the critical coefficient only after accounting for its multi-node degree, as in (22).

Proper four-point and Tate global Ward connections and their sewing intertwinings are established above. The next step is to construct compatible integral formal transport on the cyclic \(K_4\) deformation, including its retained marks, relate its selected derivative to the fixed-direction kernel, and supply a new holomorphic or relative relation making the resulting class a norm. None of the geometric realizations, scalar coefficient formulas, or global Euler identities alone proves that cancellation.
