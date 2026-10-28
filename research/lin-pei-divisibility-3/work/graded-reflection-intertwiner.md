# A graded Ward obstruction for the reflection intertwiner

Research date: 2026-10-28. The negative-spinor reflection does have a categorical defect realization on the actual commutant category. Its induced object is \(C_1\oplus C_5\oplus C_9\); the isomorphism matches identical charged modules after reindexing and does not identify \(C_1\) with \(C_5\). The operator selecting their difference fails an explicit charged-multiplication relation. Independently, a finite sum of local grade-preserving modes from \(C_4\) or \(C_8\), including translation descendants, cannot give a nonzero Möbius-linear reflection map. The original opposite-cap return and the actual orbifold interface retain a possible kernel index.

The full [entry](../ENTRY.md) was reread. The [actual anisotropic gluing construction](anisotropic-current-embedding.md) and [toral positivity result](inner-twist-positivity.md) are used in their established scope. The new arguments are author derivations awaiting independent review. No integral state lattice, Hermitian positivity, formal character perturbation, or lattice zero-mode construction is used.

## Original charged module

Write \(M_x=C_x\) for the irreducible charged modules of the actual Heisenberg commutant \(C\), to distinguish them from the homogeneous grades \(C[m]\). In the rank-one case under consideration,

\[
c_C=24n-1,\qquad C[1]=0,\qquad
M_x\boxtimes M_y\cong M_{x+y},\qquad
h(M_x)\equiv-\frac{x^2}{24}\pmod1.
\tag{1}
\]

The negative-spinor isometry is \(r(x)=5x\) on \(\mathbb Z/12\). In particular,

\[
M_4\boxtimes M_1=M_5,\qquad
M_8\boxtimes M_5=M_1,\qquad M_4'=M_8.
\tag{2}
\]

Retain the actual fusion intertwiners induced by the holomorphic embedding and their original opposite cap. The critical outer weight is

\[
E=\frac{c_C}{24}=n-\frac1{24}.
\tag{3}
\]

Both \(M_1\) and \(M_5\) have weights in \(23/24+\mathbb Z\), so their weight-\(E\) spaces are the spaces occurring in the exact character comparison. Every state in \(M_4\) or \(M_8\) instead has weight in \(1/3+\mathbb Z\), and every lowest weight is positive by the accepted commutant positivity result.

## A categorical reflection with its full induced object

Put \(J=M_4\), \(H=\langle J\rangle=\{M_0,M_4,M_8\}\), and \(\zeta=e^{2\pi i/3}\). The restricted metric group has

\[
\theta_{J^a}=\zeta^{a^2},\qquad
\beta(J^a,J^b)=\zeta^{ab}.
\]

The bicharacter \(\beta\) is nondegenerate and has the required diagonal. Therefore the actual module category admits an invertible Picard module category supported on \(H\), by [Davydov–Nikshych, Proposition 5.5 and Corollary 5.6](https://arxiv.org/html/1202.0061#S5.SS1). Equivalently it is represented by the Azumaya simple-current algebra object

\[
\mathcal B=M_0\oplus M_4\oplus M_8.
\]

Its multiplication morphisms are obtained from the original nonzero fusion lines. This is the kind of algebra used for categorical RCFT defects in [Fuchs–Runkel–Schweigert, §3 and §5](https://arxiv.org/pdf/hep-th/0403157). It is not a bosonic chiral extension of \(C\): the charged summands have twist \(\zeta\), and its multiplication is not braided commutative.

For clarity, the Picard boundary can be computed without identifying any graded state spaces. The subgroup \(H=4\mathbb Z/12\) has orthogonal complement \(H^\perp=3\mathbb Z/12\). The two alpha-inductions use opposite braidings, so their identification negates \(H\) and fixes \(H^\perp\). In the original label this is exactly \(x\mapsto5x\):

\[
\alpha^+(M_x)\cong\alpha^-(M_{5x}).
\]

In particular, both sides for \(x=1\) have underlying \(C\)-module

\[
\boxed{\mathcal N=M_1\oplus M_5\oplus M_9.}
\]

The isomorphism sends the \(M_1\) constituent on one side to the \(M_1\) constituent on the other, and similarly for \(M_5,M_9\). The positions in the induction sum are permuted. There is no component that is a \(C\)-linear isomorphism \(M_1\to M_5\).

### The actual multiplication obstruction to a selected trace

Every \(C\)-linear endomorphism of \(\mathcal N\) has the form

\[
X=a_1I_{M_1}\oplus a_5I_{M_5}\oplus a_9I_{M_9}.
\]

Commuting with the charged \(\mathcal B\)-multiplication requires the full intertwiner identities

\[
(a_{x+4}-a_x)\mathcal Y_{4,x}^{x+4}=0
\qquad(x=1,5,9),
\]

and their opposite-cap versions using \(M_8\). Every displayed fusion intertwiner is nonzero. Hence \(a_1=a_5=a_9\), and

\[
\boxed{\operatorname{End}_{\mathcal B\mid\mathcal B}(\mathcal N)=\mathbb C.}
\]

The desired selector \(Q=I_{M_1}\oplus(-I_{M_5})\oplus0_{M_9}\) therefore fails the defect-linearity condition. Its defects on the three forward charged channels are exactly

\[
\begin{aligned}
[Q,\mathcal Y_J]\big|_{M_1}&=-2\mathcal Y_{4,1}^{5},\\
[Q,\mathcal Y_J]\big|_{M_5}&=\mathcal Y_{4,5}^{9},\\
[Q,\mathcal Y_J]\big|_{M_9}&=\mathcal Y_{4,9}^{1}.
\end{aligned}
\]

On the reverse channels they are \(-\mathcal Y_{8,1}^{9}\), \(-\mathcal Y_{8,9}^{5}\), and \(2\mathcal Y_{8,5}^{1}\), respectively. These are identities of the actual complete intertwining operators, unaffected by a change of basis in their one-dimensional fusion lines.

Although \(M_9[E]=0\), since its weights are \(5/8+\mathbb Z\), it cannot be discarded from the multiplication relation. The \(M_5\to M_9\) and \(M_9\to M_1\) modes change the weight modulo one by \(-1/3\) and \(+1/3\). They are the missing fractional-grade channels when one retains only the two critical spaces. A categorical defect trace that is \(\mathcal B\)-linear cannot insert \(Q\) to isolate their difference.

### Cap and separability normalization

The algebra object is defined over \(\mathbb C\), or a descended coefficient field. A trivialization of its associator is a categorical gauge choice and does not give integral matrices for the actual finite OPE coefficients. The original opposite evaluation morphisms are transported with that gauge; no replacement of their graded pairings is made.

The special Frobenius normalization is a separate issue. If \(m_{a,b}:J^a\boxtimes J^b\to J^{a+b}\) are its multiplication isomorphisms, then its separable coproduct has components

\[
\Delta\big|_{J^c}=\frac13\sum_{a+b=c}m_{a,b}^{-1},
\qquad m\Delta=I_{\mathcal B},\qquad\epsilon\eta=3.
\]

This is the dimension-three normalization of [Fuchs–Runkel–Schweigert, equation (3.22)](https://arxiv.org/pdf/hep-th/0403157). It is not an integral state coevaluation, nor a graded isomorphism between \(M_1\) and \(M_5\).

For comparison, an ordinary Cardy defect preserving \(C\) pointwise acts diagonally by \(S_{Jx}/S_{0x}\), as in [Runkel, equation (2.4)](https://arxiv.org/pdf/0711.0102). Here that action is \(\zeta^x\), and the sum of the three charged lines acts by \(1+\zeta^x+\zeta^{2x}\). It is the norm projector times three, not the label permutation \(x\mapsto5x\). The Picard realization and this diagonal defect action must be kept distinct.

## Local Möbius obstruction

Let \(u\in M_4[d]\) be quasiprimary, meaning \(L_1u=0\), and use the full actual intertwiner

\[
\mathcal Y_{4,1}^{5}(u,z)=\sum_a u_a z^{-a-1}.
\]

Its grade-preserving mode is \(A_u=u_{d-1}:M_1\to M_5\). For maps between the two modules, define

\[
\operatorname{ad}L_m(X)=L_m^{(5)}X-XL_m^{(1)}.
\]

The actual Möbius covariance of the intertwiner, in the convention of [Huang–Lepowsky–Zhang, equation (3.35)](https://arxiv.org/html/1012.4196), gives

\[
\begin{aligned}
\operatorname{ad}L_{-1}(A_u)&=(1-d)u_{d-2},\\
\operatorname{ad}L_1(u_{d-2})&=dA_u,\\
\operatorname{ad}L_1(A_u)&=(d-1)u_d,\\
\operatorname{ad}L_{-1}(u_d)&=-dA_u.
\end{aligned}
\tag{4}
\]

These are coefficient identities of the original intertwiner, not identities for a fusion multiplicity. The adjoint Möbius Casimir

\[
\mathscr C=(\operatorname{ad}L_0)^2
-\frac12\left(
\operatorname{ad}L_1\operatorname{ad}L_{-1}
+\operatorname{ad}L_{-1}\operatorname{ad}L_1
\right)
\]

therefore satisfies

\[
\boxed{\mathscr C A_u=d(d-1)A_u.}
\tag{5}
\]

Here \(d>0\) and \(d\equiv1/3\pmod1\), so \(d(d-1)\ne0\). A Möbius-linear map has Casimir zero. Hence a single such mode is Möbius linear only if it vanishes.

The same conclusion holds for every finite sum of these modes and their translation descendants. Positive lowest weights give the ordinary Möbius decomposition into quasiprimary vectors and their \(T=L_{-1}\) descendants. The coefficient identity

\[
o(T^k u)=(-1)^k(d)_k\,o(u),
\qquad(d)_k=d(d+1)\cdots(d+k-1),
\tag{6}
\]

reduces such a finite sum to finitely many Casimir eigenspaces (5). All eigenvalues are nonzero. If \(\lambda_1,\ldots,\lambda_N\) are the distinct eigenvalues occurring, choose a polynomial \(p\) with \(p(0)=0\) and \(p(\lambda_i)=1\). Then \(p(\mathscr C)\) acts as the identity on the proposed finite sum and as zero on every Möbius-linear map. The sum must vanish.

The argument is identical for the reverse channel \(M_8\boxtimes M_5\to M_1\). At a fixed outer weight, this is a finite Ward certificate: a degree-\(N\) polynomial in \(\mathscr C\) involves at most \(2N\) applications of \(L_{\pm1}\), so only finitely many adjacent grades are needed.

**Scope.** This excludes nonzero Möbius-linear maps made from finite sums of local grade-preserving modes in the specified charged sectors. It does not exclude nonlocal contour operations, iterated intertwiner operations with additional contractions, or categorical interfaces. Those operations must supply additional terms beyond this finite local insertion.

## Original opposite-cap return

Let \(d=h(M_4)=h(M_8)\), let \(U=M_4[d]\), and retain its original nondegenerate opposite pairing with \(M_8[d]\). Choose dual bases \(u_a\in U\), \(v^a\in M_8[d]\). Both sets consist of Virasoro-primary ground states. Define the actual maps

\[
A_a(E)=(u_a)_{d-1}:M_1[E]\to M_5[E],
\qquad
B^a(E)=(v^a)_{d-1}:M_5[E]\to M_1[E].
\tag{7}
\]

The two cap returns are

\[
S_1(E)=\sum_aB^a(E)A_a(E),\qquad
S_5(E)=\sum_aA_a(E)B^a(E).
\tag{8}
\]

They are independent of the dual basis. Rectangular trace cyclicity gives the genuine finite identity

\[
\boxed{\operatorname{Tr}_{M_1[E]}S_1(E)
=\operatorname{Tr}_{M_5[E]}S_5(E).}
\tag{9}
\]

No return is replaced by an identity or by the dimension of the intermediate ground space. The opposite cap pairs \(M_4\) with \(M_8\); it does not pair \(M_1\) with \(M_5\). The latter have contragredients \(M_{11}\) and \(M_7\), respectively.

The omitted Ward correction in a putative topological interpretation is explicit. Before restriction to weight \(E\), the primary commutator gives

\[
\boxed{
\operatorname{ad}L_m(S_1)
=m(d-1)\sum_a\left(
(v^a)_{d+m-1}(u_a)_{d-1}
+(v^a)_{d-1}(u_a)_{d+m-1}
\right).
}
\tag{10}
\]

For \(m=\pm1\), these are the two actual endpoint terms in adjacent grades. Neither endpoint may be discarded. Formula (10) does not assert that every possible completed return has a nonzero Ward defect; it identifies exactly the corrections a completion must cancel.

The original fusion into the vacuum likewise retains a stress contact. Put \(t=\dim U\) and write

\[
\sum_a\mathcal Y_{8,4}^{0}(v^a,z)u_a
=z^{-2d}\left(t\mathbf1+z^2a_2+z^3a_3+\cdots\right).
\tag{11}
\]

The fixed opposite cap supplies the displayed vacuum coefficient. The Virasoro Ward identity gives

\[
L_2a_2=dt\mathbf1,\qquad
a_2=\frac{2dt}{c_C}\omega_C+p_2,
\qquad p_2\in\ker L_1\cap\ker L_2,
\tag{12}
\]

and \(L_1a_3=2a_2\). The primary term \(p_2\) is retained; the commutant is not holomorphic, and there is no reason to discard its one-point component. Since \(d\equiv1/3\), the conformal contact in (12) itself carries the charged fractional grading. Vacuum normalization alone does not turn (8) into a projection.

## The actual common-fixed-point interface

Let \(V_r=V^{\operatorname{orb}(g)}\) be the actual order-three gluing neighbor and \(U_0=V^g\) its common fixed-point VOA. At every ordinary conformal grade \(m\), projection to the common sector followed by its inclusion gives an actual graded map

\[
F_m:V_m\longrightarrow (V_r)_m,
\qquad
F_m=\iota'_m\pi_m.
\]

Its reverse satisfies

\[
\boxed{F_m'F_m=P_{U_0[m]}=\frac{1+g+g^2}{3}.}
\tag{13}
\]

Thus rescaling both directions by \(\sqrt3\) gives the cyclic norm \(1+g+g^2\). The nonunit factor three is part of this normalization. The map preserves the common conformal algebra, but its kernel and cokernel contain the nontrivial electric and magnetic sectors.

In particular,

\[
\operatorname{ind}(F_n)
=\dim\ker F_n-\dim\operatorname{coker}F_n
=D-D_r.
\tag{14}
\]

The exact \(\langle12\rangle\) theta cancellation already established in [the anisotropic note](anisotropic-current-embedding.md#a-rank-one-theta-cancellation) identifies this actual finite index as

\[
\boxed{
\operatorname{ind}(F_n)
=2\left(\dim M_1[E]-\dim M_5[E]\right),
\qquad E=n-\frac1{24}.
}
\tag{15}
\]

The common-sector projection therefore realizes a broader graded interface without making the desired module difference vanish. A proof using this interface must add a mechanism for its kernel index; the cyclic norm relation (13) is not that mechanism.

## Rank-two reflection

The same obstruction applies to every negative-spinor reflection in the rank-two anisotropic three-primary discriminant form. Let \(\delta\) span its reflecting line, so that

\[
q_L(\delta)=\frac23\pmod1,
\qquad J=M_\delta,\qquad J'=M_{-\delta},\qquad
h(J)=h(J')\equiv\frac13\pmod1.
\]

The algebra object \(\mathbf1\oplus J\oplus J^2\) gives the same Picard reflection. For a pair exchanged by the reflection, choose the sign of \(\delta\) so that the pair is \(M_x,M_{x+\delta}\). The full induced object is

\[
M_x\oplus M_{x+\delta}\oplus M_{x+2\delta}.
\]

The first two summands have equal conformal weights modulo one; the third differs from them by \(-1/3\). The multiplication-selector defect and the Möbius Casimir calculation above apply without alteration. In the cap formula (12), only the commutant central charge changes to \(24n-2\).

For the explicit rank-two lattice \(\langle6\rangle\perp\langle6\rangle\), write discriminant labels in \((\mathbb Z/6)^2\). The negative-spinor line \(\delta=(2,2)\) gives the charged modules \(M_{(2,2)}\) and \(M_{(4,4)}\). The two relevant induced orbits are

\[
\begin{aligned}
&M_{(0,1)}\oplus M_{(2,3)}\oplus M_{(4,5)},\\
&M_{(1,0)}\oplus M_{(3,2)}\oplus M_{(5,4)}.
\end{aligned}
\]

The first two entries of each row have conformal-weight class \(11/12\), while the third has class \(7/12\). At \(E=n-1/12\), only the first two entries can contribute, but the third remains in the full charged multiplication identities. This is a statement about the actual commutant modules whenever this lattice embedding occurs; no existence or classification claim for such an embedding is needed.

## Remaining graded lift

The categorical reflection exists, but its bimodule-linear operators cannot select the difference in (15). The local Ward theorem independently excludes finite charged screening-type sums as a nonzero Möbius-linear realization. The two-cap return provides an actual finite source, with its endpoint defect (10) and stress contact (12) explicit, and the common-fixed-point projection retains the same possible index. A successful nonlocal or iterated operation must add a relation that cancels these defects or controls that index. No such relation is proved here.
