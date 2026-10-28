# Chiral correction of the incoming dyadic norm

Research date: 2026-10-28. The incoming norm term has a literal lift to an actual unit-current sphere cycle, with an explicit integral two-current primitive. This lift preserves the original mixed coevaluation and the conformal zero-mode insertion. Its normalized raw endpoint evaluation still equals the marked half-class. Consequently the unit-current primitive kills the source, but it does not by itself extend the fixed evaluator.

There is also an integral correction retaining the vacuum multiplicity labels. Its cyclic closure has vacuum endpoint \(Dc_0^{\otimes4}\), whereas collapsing each label first gives \(D^4c_0^{\otimes4}\). Their difference is a specified class in a split vacuum \(R/4R\) summand of the actual chiral Tate homology. Finite strong-generator periods describe primitive ambiguity but cannot change this degree-zero class. No holomorphic vanishing theorem is asserted.

The unit [ENTRY.md](../ENTRY.md) was reread in full. The starting data are [the derived norm comparison](dyadic-collision-evaluator.md), [the finite sphere-period theorem](holomorphic-cycle-period.md), and the [actual quartic collision source](wild-quartic-chiral-collision.md). All formulas retain the literal dual of the seed and its original invariant-form identification. These are author derivations awaiting independent review.

## The norm contact to be corrected

Work at a dyadic DVR \(R\), with fraction field \(K\), conformal seed \(S\), and \(P=S_n\) of rank \(D\). On the remaining branch \(n\) is odd and \(D\) is even. Let
\[
a_n=nq(t)=\frac{n^2D^2}{24}=\frac{nD}{4}\pmod R.
\tag{1}
\]
The actual creator tensor and its conformal trace are those retained in the preceding note. Its coefficient comparison uses
\[
\Lambda=R[x]/(x^4-1),\qquad
b=x^3-x^2+x-1,\qquad N=1+x+x^2+x^3.
\]
In the homotopy-fixed different complex the marked class has the corrected representative
\[
\frac{nD}{2}\left((2b)_{(0,3)}+b_{(1,2)}\right).
\tag{2}
\]
Its integral complete Tate primitive adds the component \(nD\) in group degree \(-1\). The fixed collective residue evaluates its incoming norm to
\[
-\frac{\lambda(nDN)}4=-\frac{nD}{4}=a_n\pmod R,
\qquad\lambda=[x^3].
\tag{3}
\]
This is the specific term to be transported into the actual chiral source. No new computation of the sign resolution is needed below.

## A literal unit-current lift with the original coevaluation

Use the full sphere residue complex of [the finite period note](holomorphic-cycle-period.md#the-precise-integral-sphere-complex), with
\[
[u;m;\varphi;v]=z^m u\otimes\varphi\otimes v,
\qquad
d_1[u;m;\varphi;v]
=\varphi\otimes u_mv-(\varphi\circ u_m)\otimes v.
\tag{4}
\]
For \(X\in\operatorname{End}_R(P)\), define
\[
J_n(X)=\sum_i[\mathbf1;-1;\varphi_i;Xu_i].
\tag{5}
\]
Here \(u_i,\varphi_i\) are literal dual bases. The expression is canonical in the actual mixed coevaluation, and \(d_1J_n(X)=0\), since \(\mathbf1_{-1}=I\).

There is a specified integral two-current lift:
\[
B_n(X)=
\sum_i\frac{\mathbf1\otimes Xu_i\otimes\varphi_i\otimes\mathbf1}
{z_2(z_1-z_2)}.
\tag{6}
\]
The complete collision and endpoint residue formula gives
\[
\boxed{d_2B_n(X)=J_n(X).}
\tag{7}
\]
This is the unit-current identity proved in [the finite sphere note, equation (9)](holomorphic-cycle-period.md#moving-the-endpoint-state-to-the-vacuum). The diagonal pole and both endpoint actions are retained; an ordinary current-Lie-algebra CE complex is not substituted for this source.

The actual conformal insertion is \(X=o(\omega)|_P=nI_P\). Thus the marked lift
\[
J_n^\omega=J_n(o(\omega)),\qquad
B_n^\omega=B_n(o(\omega))
\tag{8}
\]
contains the original critical coevaluation and the specified \(L_0\) insertion. It is not a freely chosen scalar multiple of an unrelated vacuum cycle.

On an actual one-current source define the raw endpoint observation
\[
e_1[u;m;\varphi;v]=\varphi(u_mv).
\tag{9}
\]
Then
\[
\boxed{\frac14e_1(J_n^\omega)
=\frac14\operatorname{Tr}_P o(\omega)
=\frac{nD}{4}=a_n\pmod R.}
\tag{10}
\]
The sign can be reversed to match (3), without changing this half-class. Formula (10) is a comparison of specified raw observations. It does not declare \(e_1/4\) to be a chiral cocycle: by (7), its value on \(d_2B_n^\omega\) is exactly the unresolved class.

Consequently the available unit-current relation supplies an actual source cancellation for the incoming norm, but transfers its evaluator failure to the explicit two-current boundary (6). Unitality alone does not make that boundary observation vanish.

## The finite generator source for a further correction

Let \(g_i\) be the actual homogeneous strong generators of the conformal seed, with weights \(h_i\). The finite sphere-period theorem supplies a surjection
\[
\mathcal E_S=
\bigoplus_i\bigoplus_{j=0}^{h_i-1}S^\vee_{h_i-j-1}
\twoheadrightarrow H_1(C_\bullet^{(0)}),
\qquad
\varphi\longmapsto
Q(g_i,j;\varphi)=[g_i;j;\varphi;\mathbf1].
\tag{11}
\]
This homology is finite torsion over \(R\). Its relations are actual degree-two diagonal-pole residues; characteristic-zero rationality proves torsion, not integral zero.

The unit-current lift (8) is already zero in this homology by (7). Therefore a nonzero period correction cannot come from retaining only that lift. If a proposed chiral comparison differs from it by a genuine one-cycle \(z\), the actual reduction formulas express
\[
z=d_2B+\sum_\alpha r_\alpha Q_\alpha,
\tag{12}
\]
with finite actual low-grade generator cycles \(Q_\alpha\). Both endpoint sums in those reduction formulas must be retained. The coefficient \(B\) is an actual two-current rational residue source, rather than an abstract filling assumed to exist integrally.

The [companion note](dyadic-generator-period.md) constructs the signed fourth-power operation on these actual cycles and its boundary primitive. It controls coherent primitive ambiguity. The selected evaluator on those periods must still be produced by the full OPE chain map; no arbitrary functional on the finite torsion module is adopted.


## A canonical correction retaining the vacuum label

Let \(L=P\), treated as an external finite free multiplicity module. With matrix units \(E_{ij}\) in the same basis \(u_i\), define actual labelled sphere chains
\[
\widetilde c=\sum_{i,j}(\varphi_i\otimes u_j)\otimes E_{ij},
\qquad
\widetilde h=\sum_{i,j}[u_j;-1;\varphi_i;\mathbf1]\otimes E_{ij}.
\tag{13}
\]
These expressions are basis independent: the physical rank-one matrix \(u_j\otimes\varphi_i\) is paired with \(E_{ij}\) by the trace-dual coevaluation of \(\operatorname{End}_R(P)\). This concerns the literal mixed source, not a perfect VOA pairing.

Creation gives
\[
\boxed{d\widetilde h=\widetilde c-c_0\otimes I_L.}
\tag{14}
\]
Ordinary label trace recovers \(h_n,c_n,Dc_0\). Thus (13) is a canonical marked lift along an actual chain map; it is not a claimed integral section of the scalar vacuum trace on every source.

Apply the fourfold \(K_1,\ldots,K_4\) construction to (14), then close the four label factors by \(\operatorname{Tr}_L(A_1A_2A_3A_4)\). This is an integral chain map: labels have degree zero, and cyclic trace commutes with the sphere differential and simultaneous cyclic Koszul rotation. The resulting primitive \(\mathscr K_{\mathrm{cyc}}\) has
\[
\boxed{
\mathscr D\mathscr K_{\mathrm{cyc}}
=\mathscr R_4(c_n^{\otimes4})-D c_0^{\otimes4},}
\tag{15}
\]
where
\[
\mathscr R_4(c_n^{\otimes4})
=\sum_{i_1,\ldots,i_4}
(\varphi_{i_1}\otimes u_{i_2})
(\varphi_{i_2}\otimes u_{i_3})
(\varphi_{i_3}\otimes u_{i_4})
(\varphi_{i_4}\otimes u_{i_1}).
\tag{16}
\]
Concatenation denotes tensor product. This is the integral cyclic reshuffle of the original four primal legs, leaving the literal dual legs in place. Ordinary evaluation of its four sphere factors is the original cyclic contraction, equal to \(D\).

The vacuum value in (15) is \(D\), because the four label identities are composed before tracing. Taking the scalar trace separately in each factor instead gives \(D^4\). Both procedures are integral, but they are different operations.

The original \(L_0\) insertion on a creator state contributes \(n\). Its transport through (14) retains \([L_0,(u_j)_{-1}]=n(u_j)_{-1}\). Consequently the transported marked vacuum return is \(nD\), not zero. Replacing it by unmarked physical \(L_0\) acting on the vacuum drops that Ward term. Its quarter remains (1).

## The unfilled norm slot is a split chiral vacuum class

Sphere evaluation and vacuum inclusion are actual integral chain maps
\[
\epsilon:C_\bullet\longrightarrow R[0],\quad
\epsilon(\varphi\otimes v)=\varphi(v),\qquad
\iota:R[0]\longrightarrow C_\bullet,\quad1\longmapsto c_0,
\qquad\epsilon\iota=1.
\tag{17}
\]
Evaluation is zero in positive chain degree. The two terms of (4) show \(\epsilon d_1=0\). No higher homology-vanishing theorem is required.

Their fourth tensor powers are equivariant for cyclic Koszul rotation. They therefore split a vacuum summand
\[
\boxed{
R/4R\,[c_0^{\otimes4}]
\ \subset\
H_0\!\left(\widehat{\operatorname{Tot}}_{C_4}
(C_\bullet^{\otimes4})\right).}
\tag{18}
\]
The assertion holds in any natural totalization retaining these finite chains and maps. The injection is split by the actual return.

The original and labelled ladders give two exact identities:
\[
\boxed{
[c_n^{\otimes4}]=D^4[c_0^{\otimes4}],
\qquad
[\mathscr R_4(c_n^{\otimes4})]=D[c_0^{\otimes4}].}
\tag{19}
\]
Hence a vacuum-preserving equivariant chain map extending the prescribed degree-zero reshuffle would have to annihilate
\[
\mathfrak o_{n,P}
=n(D-D^4)[c_0^{\otimes4}]
\in R/4R\,[c_0^{\otimes4}].
\tag{20}
\]
Its quarter-return is \(a_n\) on the remaining branch. This is a specified class in a split degree-zero vacuum summand, not an unspecified cokernel or a finite \(H_1(C_\bullet)\) period.

There is an exact marked filling criterion. A primitive with boundary \(\mathscr R_4(c_n^{\otimes4})-D^4c_0^{\otimes4}\) exists if and only if \(D-D^4\in4R\). Necessity follows by (18); for sufficiency an actual primitive is
\[
\boxed{
\mathscr K_{\mathrm{cyc}}
+\frac{D-D^4}{4}
(c_0^{\otimes4})_{(p,q)=(-1,0)}.}
\tag{21}
\]
The incoming differential of the last term is the norm, equal to \(4c_0^{\otimes4}\). For even \(D\), the condition is exactly \(4\mid D\).

Thus the remaining norm coefficient is fixed by the actual labelled correction. Adding the closed unit current (8) cannot repair a degree-zero defect. Its two-current filling proves instead that it has zero genuine cycle period, despite the possible nonzero raw observation (10).

## The genuine finite period ambiguity

For an actual cycle \(z\in C_1^{(0)}\), the companion constructs
\[
\gamma_4([z])=
[(z^{\otimes4})_{(p,q)=(3,4)}]
\in H_1\!\left(\widehat{\operatorname{Tot}}_{C_4}
(C_\bullet^{\otimes4})\right).
\tag{22}
\]
It is additive, fourth-power semilinear, and killed by two. Its explicit primitive for \(z=d_2B\) retains the actual diagonal-pole source \(B\). Thus it factors through \(H_1(C_\bullet)/2H_1(C_\bullet)\).

The full variation under \(h\mapsto h+z\) has two terms: \(\gamma_4(z)\) and the alternating vacuum period \([(v z v z)_{(1,2)}]\). Write \(v=Dc_0\) and \(a=c_0 z c_0 z\). The lower period has the actual primitive
\[
\mathscr D\left(-\frac{D^2}{2}(a+ga)_{(0,2)}\right)
=(v z v z)_{(1,2)}
\qquad(D\text{ even}).
\tag{23}
\]
Consequently, after using the stated parity, the coherent primitive ambiguity is exactly the image of (22).

Choose a basis \(Q_\alpha\) of (11), and a finite relation matrix \(A\) with actual two-current witnesses \(\sum_\alpha A_{\alpha\beta}Q_\alpha=d_2B_\beta\). Such a presentation exists by the finite sphere-period theorem. Polarization and the boundary primitive imply
\[
2\gamma_4(Q_\alpha)=0,\qquad
\sum_\alpha A_{\alpha\beta}^4\gamma_4(Q_\alpha)=0.
\]
Their linearized carrier is therefore a quotient of
\[
\boxed{
\operatorname{coker}(\bar A^{[4]})
\cong
F_{\!R/2R}^{\,2*}
\bigl(H_1(C_\bullet)/2H_1(C_\bullet)\bigr).}
\tag{24}
\]
Here \(\bar A^{[4]}\) is the entrywise fourth power modulo two. The semilinearity remains essential over a ramified DVR.

These are degree-one ambiguity classes. Every varied primitive has the same endpoint boundary and the same fixed endpoint evaluation. They cannot change the split degree-zero obstruction (20). A scalar pairing on (24) must be induced by an actual chiral evaluator annihilating the explicit quartic boundary homotopies; choosing its values to cancel (1) would assume the missing comparison.

## Remaining holomorphic relation

The unit-current primitive (6) fills the neutral one-cycle while retaining its quarter-trace contact. The labelled primitive (15) gives the full cyclic sphere return with multiplicities intact. Its discrepancy with the original collapsed vacuum endpoint is the explicit split class (20).

The finite sphere-period theorem makes genuine primitive ambiguity finite and identifies its actual low-grade sources. It does not remove (20). Generic rationality kills neither the vacuum \(R/4R\) retract nor the retained stress mark. A successful holomorphic construction must supply an additional state/channel relation forcing the marked vacuum coefficient to vanish, or a further geometric contact with a proved comparison to the original evaluator. The present integral corrections and generator periods do not furnish that relation.
