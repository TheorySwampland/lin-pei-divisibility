# Elliptic product kernel

Status: an explicit integral elliptic two-variable kernel globalizes the local ordered-product collision chain. Its full differential includes the auxiliary product face, both main-point faces, and the actual state-product collision face. The second main-point face has a retained double pole. The kernel and every displayed one-current face have controlled Tate-node expansions, including the two-variable node diagonal. This supplies an explicit global residue diagram, not an identification of the complete integral native chiral complex or its cyclic enhancement. Written 2026-10-23.

## Scope and kernel

The [entry](../ENTRY.md) was read in full. Work over \(S=R[t,t^{-1},(t-1)^{-1}][[Q]]\), or its quotient modulo a specified power of \(Q\). The main mark is \(1\), the auxiliary mark is \(t\), and the accepted integral Tate kernel is

\[
Z(z,Q)=\frac z{z-1}
-\sum_{s\ge1}\frac{Q^s}{1-Q^s}(z^s-z^{-s}),
\]
\[
Z(Qz,Q)=Z(z,Q)-1,\qquad
Z(z^{-1},Q)=1-Z(z,Q).
\tag{1}
\]

Use the actual cotangent vertex algebra \(W=A\oplus\epsilon U\) from [the cyclic tensor construction](cotangent-cyclic-tensor.md), keeping exactly one \(\epsilon U\) color. The formulas below take \(b\in A_h\), \(a\in A_k\), a main state \(u\in U_m\), and the genuine auxiliary vacuum. Restrict \(a,b\) to \(I\) when the selected ideal-current problem requires it.

Put

\[
\xi=Z(t,Q),\qquad
H_t(z)=Z(z/t,Q)-Z(z,Q),
\]
\[
\boxed{
K_t(z_1,z_2)
=Z(z_1/z_2,Q)-Z(z_1,Q)+Z(z_2,Q)-\xi,
\qquad
F_t(z_1,z_2)=K_t(z_1,z_2)H_t(z_2).
}
\tag{2}
\]

The quasiperiods cancel separately in \(z_1\) and \(z_2\). Hence (2) is an actual elliptic scalar kernel on the two-point configuration space, with possible poles only on

\[
z_1=z_2,\qquad z_1=1,\qquad z_2=1,\qquad z_2=t.
\tag{3}
\]

The identity

\[
\boxed{K_t(z,t)=H_t(z)}
\tag{4}
\]

fixes its normalization to the original Cauchy current, rather than a Cauchy current shifted by a constant old current. Its interchange identity is

\[
K_t(z_1,z_2)+K_t(z_2,z_1)=1-2\xi.
\tag{5}
\]

The constant in (5) is retained. Making the kernel antisymmetric by subtracting one half would change its integral meaning at two.

For a homogeneous state \(c\), write

\[
J_c(f)=f(z)z^{\mathrm{wt}(c)-1}c\,dz.
\tag{6}
\]

The two-variable chain uses the tensor \(b\otimes a\) and the scalar coefficient (2) in the corresponding two logarithmic state frames. All coordinate changes below are computed in ordinary centered multiplicative coordinates; no additive logarithm is introduced.

## Every finite collision face

Define the diagonal coefficients

\[
C_{h,j}(z)
=[v^j](1+v)^{h-1}K_t(z(1+v),z),
\tag{7}
\]

the main-\(b\) coefficients

\[
L_{h,r}(z)
=[x^r](1+x)^{h-1}K_t(1+x,z),
\tag{8}
\]

and the main-\(a\) coefficients

\[
B_{k,r}(z)
=[x^r](1+x)^{k-1}K_t(z,1+x)H_t(1+x).
\tag{9}
\]

Let \(\mathcal T_{b,a}(u)\) denote the corresponding two-field collision chain, with the main state \(u\) and auxiliary vacuum. With the ordered-current convention \(b\) before \(a\), its complete marked-point and diagonal boundary is

\[
\boxed{
\begin{aligned}
d_{\mathrm{coll}}\mathcal T_{b,a}(u)
={}&[J_b(H_t);u\otimes a]\\
&+\sum_{r=-2}^{k+m-1}[J_b(B_{k,r});a_r u\otimes\mathbf1]\\
&-\sum_{r=-1}^{h+m-1}[J_a(H_tL_{h,r});b_r u\otimes\mathbf1]\\
&-\sum_{j=-1}^{h+k-1}
[J_{b_j a}(H_tC_{h,j});u\otimes\mathbf1].
\end{aligned}
}
\tag{10}
\]

Terms with zero states are omitted. This is a residue formula for a genuine collision kernel; the last line includes \(b_{-1}a\) and is not merely a Lie commutator term.

Here are all its faces.

* At \(z_2=t\), the simple pole of \(H_t\) creates \(a\). Equation (4) gives exactly the first line.
* At \(z_1=t\), the kernel is regular when the other variable is distinct from the marked points. Every resulting nonnegative mode of \(b\) kills the auxiliary vacuum, so this face is zero.
* At \(z_1=z_2(1+v)\), the change \(dz_1=z_2\,dv\), together with the ordinary field scaling, gives the logarithmic-frame coefficient (7) and the last line.
* At \(z_1=1+x\), the main action is the third line, with its full mode family (8).
* At \(z_2=1+x\), the main action is the second line, with the product coefficient (9). Both factors have a pole here, so this face must not be replaced by a single Cauchy action.

All sums in (10) are finite by conformal weight. Its largest main-state output weights are \(k+m+1\) in the second line and \(h+m\) in the third. Its collision states have weights at most \(h+k\). For \(b=\lambda\omega\), \(a\in A_n\), \(u\in U_n\), these bounds are \(2n+1,n+2,n+2\), respectively. The formula remains in the exactly-one-\(U\)-color component: the main products \(a_r u,b_r u\) lie in \(U\), while \(b_j a\) lies in \(A\).

The subsequent global current residue gives \(d_{\mathrm{glob}}d_{\mathrm{coll}}\mathcal T_{b,a}(u)=0\) in the accepted forward sewing presentation. To see the identity, expand the two possible nested residue orders at each retained mark. The formal module Jacobi identity identifies their difference with the diagonal collision term, and actions at distinct marked modules commute. The remaining pair of node-branch residues is treated with the full sewn coevaluation as described below. This proves the displayed degrees form an integral complex: all coefficients are finite at each sewing truncation, the identity holds in the torsion-free \(A,U\) model, and it descends to its compatible torsion coefficient quotients. It does not identify this explicit complex with the complete derived pushforward.

## Explicit integral coefficient formula

The coefficients in (7)–(9) can be calculated without numerical differentiation or factorial denominators. Define, for \(j\ge1\),

\[
Z(1+x,Q)=x^{-1}+1+\sum_{j\ge1}\zeta_j(Q)x^j,
\]
\[
\zeta_j
=-\sum_{s\ge1}\frac{Q^s}{1-Q^s}
\left(\binom sj-\binom{-s}j\right),
\]
\[
A_j(z)=\binom{z\partial_z}{j}Z(z,Q),
\qquad
\widetilde A_j(z)=\binom{-z\partial_z}{j}Z(z,Q),
\qquad
V_j(z)=\zeta_j+\widetilde A_j(z).
\tag{11}
\]

Each \(A_j,\widetilde A_j\) is elliptic because its divided differential kills the constant quasiperiod. They are integral Laurent-coefficient operations. Inversion gives \(A_j(z^{-1})=-\widetilde A_j(z)\). The three expansions needed in (7)–(9) are

\[
\begin{aligned}
K_t(z(1+x),z)
&=x^{-1}+1-\xi
+\sum_{j\ge1}\bigl(\zeta_j-A_j(z)\bigr)x^j,\\
K_t(1+x,z)
&=-x^{-1}-\xi-\sum_{j\ge1}V_j(z)x^j,\\
K_t(z,1+x)
&=x^{-1}+1-\xi+\sum_{j\ge1}V_j(z)x^j,\\
H_t(1+x)
&=-x^{-1}-\xi-\sum_{j\ge1}V_j(t)x^j.
\end{aligned}
\tag{12}
\]

In particular,

\[
C_{h,-1}=1,\qquad C_{h,0}=h-\xi,
\]
\[
L_{h,-1}=-1,\qquad L_{h,0}=-(h-1)-\xi,
\]
\[
\boxed{B_{k,-2}=-1,\qquad B_{k,-1}=-k.}
\tag{13}
\]

Thus the second line of (10) begins with the actual old-current terms

\[
-[J_b(1);a_{-2}u\otimes\mathbf1]
-k[J_b(1);a_{-1}u\otimes\mathbf1].
\tag{14}
\]

They are part of the global relation, even when a proposed selected scalar would ignore their grades. At fixed sewing order \(N\), (11) uses only finitely many \(s\le N\), and (10) uses only finitely many \(j,r\). This produces a finite integral chain calculation at every selected sewing truncation.

## Regularity on a node chart

For \(z_iw_i=Q\), the accepted node expansion is

\[
Z(z_i/c,Q)
=\sum_{s\ge1}
\frac{c^s w_i^s-c^{-s}z_i^s}{1-Q^s}
\tag{15}
\]

when the other marked parameter \(c\) is smooth and invertible. It gives

\[
\begin{aligned}
K_t(z_1,z_2)
={}&Z(z_2)-\xi\\
&+\sum_{s\ge1}
\frac{(z_2^s-1)w_1^s-(z_2^{-s}-1)z_1^s}{1-Q^s},
\end{aligned}
\tag{16}
\]

and, viewing the second variable at the node,

\[
\begin{aligned}
K_t(z_1,z_2)
={}&1-Z(z_1)-\xi\\
&+\sum_{s\ge1}
\frac{(1-z_1^s)w_2^s-(1-z_1^{-s})z_2^s}{1-Q^s},
\end{aligned}
\tag{17}
\]
\[
H_t(z_2)
=\sum_{s\ge1}
\frac{(t^s-1)w_2^s-(t^{-s}-1)z_2^s}{1-Q^s}.
\tag{18}
\]

Hence \(F_t\) is regular at either node when the other variable remains smooth and off the collision divisor. Its constant value at the first node is

\[
(Z(z_2)-\xi)H_t(z_2),
\tag{19}
\]

whereas its constant value at the second node is zero. The nonconstant node jets in (16)–(18) are not zero and are retained.

Applying \(\binom{z\partial_z}{j}\) on a node chart means applying the integral operator \(\binom{z\partial_z-w\partial_w}{j}\). Thus the coefficients \(A_j,\widetilde A_j\), and consequently every one-current coefficient in (10), remain in the accepted regular node lattice. Their opposite-branch state transforms retain the supplied divided \(L_1\)-terms.

## The two-variable node diagonal

There is also an explicit check when both field variables approach the node. The defining Laurent expression gives

\[
\boxed{
Z(z_1/z_2,Q)
=\frac{z_1}{z_1-z_2}
-\sum_{s\ge1}
\frac{(z_1w_2)^s-(z_2w_1)^s}{1-Q^s}.
}
\tag{20}
\]

The apparent vertical pole in the first term is removable on the alternate chart, because

\[
\frac{z_1}{z_1-z_2}
=\frac{w_2}{w_2-w_1}
\quad\text{when }z_1w_1=z_2w_2=Q.
\tag{21}
\]

The two representatives cover the complement of the ordinary node diagonal ideal \((z_1-z_2,w_1-w_2)\). For the larger \(Q\)-adic chart, each geometric sum in (20) may be written as

\[
\sum_{s\ge1}\frac{X^s}{1-Q^s}
=\frac{X}{1-X}
+\sum_{s\ge1}\frac{Q^sX^s}{1-Q^s}.
\tag{22}
\]

The additional denominators \(1-z_1w_2\) and \(1-z_2w_1\) are the alternate deck-diagonal incidences. For example \(z_1w_2=1\) means \(z_1/z_2=Q^{-1}\), so the two points coincide on the Tate quotient. Thus (20) introduces no extra vertical pole away from the actual Tate diagonal. The diagonal itself remains a collision divisor and is not deleted from the differential calculation.

Equations (16)–(22) provide concrete representatives for the global kernel on the node configuration complement. They avoid inferring regularity merely from generic ellipticity.

## Sewing scope and comparison

Formula (10) is the full marked-point and diagonal residue diagram on the proper Tate curve, with a kernel regular at its unmarked node. If it is computed on a normalization with the two node branches retained as punctures, the branch-current contributions are determined by the jets (16)–(20). They cannot be set individually to zero. In the accepted forward sewing presentation their sum is paired using the actual opposite-coordinate action and the full \(Q\)-weighted coevaluation; the ordinary regular-current sewing relation cancels that pair coefficientwise. Critical-grade projection before this pairing is not the same operation.

This gives a specified global residue construction and its nodal representatives. It does not prove that the free integral collision diagram is a model of the complete native derived chiral pushforward, that normalization induces an integral quasi-isomorphism, or that a Connes operator exists on its chosen coefficient bimodule. Those comparisons remain separate from the explicit calculation.

The [global cotangent comparison](global-cotangent-comparison.md) uses this kernel to compare the actual symmetric vacuum relation with its old-current corrections. In particular \(C_{h,j}(t)\) is the auxiliary coefficient of the original Cauchy action, \(L_{h,r}(t)\) is its main coefficient, and the second line of (10) is already an old-current chain. These identities expose every correction needed to compare the first and last lines with the relative cycle \(\kappa\); they do not erase the Shapiro defect or prove the selected arithmetic pairing vanishes.
