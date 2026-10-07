# Spin normalizer phase transgression

Status: proof complete and frozen after complete author readback and the research lead's sole independent whole-proof review both passed. This is a conditional theorem about one finite phase family, not a construction of a physical phase comparison.

## Result

Fix \(N\geq24\). Decompose \(\mathbb R^{2N}\) into oriented coordinate planes and let \(D_m=C_m\rtimes C_2\leq O(2)\), where the nontrivial element of \(C_2\) inverts rotations. For \(a\geq1\), put
\[
\Gamma_a=(D_{2^a}\wr S_N)\cap SO(2N)
=T_{SO}[2^a]\rtimes W(D_N),
\qquad
G_a=p^{-1}(\Gamma_a)\leq\operatorname{Spin}(2N).
\tag{1}
\]
Here \(p\) is the actual Spin cover, and \(G_a\subset G_{a+1}\) uses the actual inclusions of rotation groups.

Write \(A=a+1\). Suppose one family \(\xi_g(h)\in U(1)\) is defined on all commuting pairs of two-elements of \(G_A\), including the identity, and has the following properties:

* Simultaneous conjugation by every element of \(G_A\) preserves the family.
* For every two-element \(g\) and every two-subgroup \(P\leq C_{G_A}(g)\), the restriction \(\xi_g|_P\) is a character.
* On commuting two-elements, \(\xi_g(h)\xi_h(g)=1\) and \(\xi_g(g)=1\).

Then there are \(p_0,f_0\in\{0,1\}\) such that the restriction to \(G_a\) is
\[
\boxed{
\xi_g(h)=
\frac{\beta(h,g)}{\beta(g,h)},
\qquad
[\beta]=[\beta_P]^{p_0}[\beta_F]^{f_0}
\in H^2(G_a;U(1)).
}
\tag{2}
\]
The two explicit classes below give four distinct families. Thus exactly four restrictions occur. In particular every restricted phase is a sign.

Only conjugations inside the stated finite group are assumed. The theorem concerns a family already given on \(G_{a+1}\); it does not assert that an arbitrary family on \(G_a\) extends. It requires neither a compatible family at infinitely many levels nor the entire Schur multiplier of \(G_a\).

## Global normalizing class

Four classes will normalize the family at level \(A\). Initially construct them on \(\Gamma_A\), then pull them back to \(G_A\). Put \(m=2^A\).

For the rotation class \(T\), take the central extension of \(C_m^N\) with generators
\[
\epsilon^2=1,\quad \epsilon\text{ central},\quad
X_i^m=1,\quad [X_i,X_j]=\epsilon\quad(i\ne j).
\tag{3}
\]
Its multiplication in ordered normal form has central exponent \(\sum_{i>j}r_i s_j\pmod2\). Signed permutations act honestly by \(X_i\mapsto X_{\sigma(i)}^{\pm1}\). Taking the semidirect product with \(W(D_N)\), then pushing \(\epsilon\) into \(U(1)\), gives \([\beta_T]\). This extends the base class of the [frozen unitary wreath theorem](wreath-two-primary-transgression.md).

For \(g=(r,e,\sigma)\), let \(q(g)=\sum_i r_i\pmod2\) and let \(p(g)\) be the parity of \(\sigma\). Both are homomorphisms: inversion of a rotation exponent does not change its parity. The mixed cocycle is
\[
\beta_M(g,h)=(-1)^{p(g)q(h)}.
\tag{4}
\]
The class \(P\) is the pullback of the permutation Pin cover along \(\Gamma_A\to S_N\). Its lifts of disjoint transpositions anticommute.

For \(F\), use generators \(F_i\) with \(F_i^2=1\) and \([F_i,F_j]=\epsilon\) for \(i\ne j\). The even-word subgroup is a central extension of \(E=\{e\in\mathbb F_2^N:\sum e_i=0\}\). Permuting the generators gives an honest \(S_N\)-action, so its semidirect product is a central extension of \(W(D_N)=E\rtimes S_N\). Inflate it along \(\Gamma_A\to W(D_N)\). On pure even flip vectors its transgression is
\[
\xi^F_e(f)=(-1)^{e\cdot f}.
\tag{5}
\]
The permutation subgroup splits in this extension. The full class retains the flip-permutation interaction; (5) is only its restriction.

Each central extension gives an admissible sign-valued family, by taking commutators of lifts. The classes \(T,M,P\) restrict to the three normalizing classes of the unitary wreath theorem. The class \(F\) restricts trivially to the unitary monomial subgroup.

## Row extension and Spin commutation

The stable-row argument in [the frozen theorem, equations (6)–(7)](wreath-two-primary-transgression.md#stable-row-extension) applies to every finite group with the present hypotheses. It uniquely extends each two-element row to a character
\[
\widehat\xi_g:C_{G_A}(g)\longrightarrow\mu_{2^\infty}.
\tag{6}
\]
Indeed, if \(R\) is a Sylow two-subgroup of the centralizer, the given row is fusion-stable and extends as \([C:R]^{-1}\operatorname{cor}_R^C(\xi_g|_R)\). The Mackey formula gives its restriction back as the original row. We use (6) for products in a centralizer; alternation is used only on two-elements.

Let \(x_i,y_i\) be real Clifford generators, each of square \(-1\), for plane \(i\), and put
\[
z=-1,\quad q_i=x_i y_i,\quad
R_i=\exp(\pi q_i/m),\quad
\kappa_{ij}=y_i y_j.
\tag{7}
\]
Thus \(R_i\) covers rotation by \(2\pi/m\), \(q_i\) covers a half-turn, and \(\kappa_{ij}\) covers reflection of the \(y\)-axis in planes \(i,j\). Choose \(\tau_{ij}\) to cover the literal complex coordinate swap of planes \(i,j\), fixing all other planes. In the determinant-square-root model of the unitary Spin subgroup it has square \(z\). The elements \(R_i,\kappa_{ij},\tau_{ij}\) generate \(G_A\), and
\[
R_i^m=z,\qquad \kappa_{ij}^2=z,\qquad \tau_{ij}^2=z.
\tag{8}
\]
The extended central row \(\widehat\xi_z\) kills every generator by (8), diagonal triviality and alternation. Therefore it is trivial, and every two-element row kills \(z\). Both choices of Spin lift give the same phase whenever the pair has commuting lifts.

For commuting \(g,h\in SO(2N)\), the commutator of their Spin lifts is
\[
[\widetilde g,\widetilde h]
=\varepsilon_g(h)
:=\det\bigl(h|_{E_{-1}(g)}\bigr)\in\{1,z\}.
\tag{9}
\]
To see this, decompose the real space into the \(+1\), \(-1\), and nonreal rotation eigenspaces of \(g\). On each nonreal part its canonical complex structure commutes with \(h\), so a Spin lift obtained by exponentiating the corresponding rotation generator commutes with a lift of \(h\). On the \(-1\)-space a lift of \(g\) is its Clifford volume element, whose conjugation multiplier is precisely the determinant of \(h\) on that space. The \(+1\)-space contributes nothing. Thus the image of \(C_{G_A}(\widetilde g)\) is the common kernel of orientation and \(\varepsilon_g\) in the full \(O(2)\)-wreath centralizer. Below we compute in this common kernel and ignore the already trivial central \(z\).

## Toral normalization

Apply the actual unitary Spin-cover corollary of the frozen wreath theorem to the unitary monomial subgroup of \(G_A\). Divide by suitable powers of \(T,M,P\). The resulting family satisfies
\[
\xi_g(h)=1
\quad\text{whenever }g,h\text{ are commuting two-elements in that subgroup}.
\tag{10}
\]

Every toral two-element now has a trivial full row. Here is the centralizer argument, including the extra signed Weyl elements. Write its logarithm as \(v\in\mathbb R^N/D_N\). Its Weyl stabilizer is generated by reflections in roots \(e_i-e_j\) with \(v_i-v_j\in\mathbb Z\), and roots \(e_i+e_j\) with \(v_i+v_j\in\mathbb Z\). One can check generation directly by grouping coordinates with the same angle up to sign. Generic angle blocks give symmetric groups. The angle-zero and angle-one-half blocks give separate even-sign permutation groups: the condition \(wv-v\in D_N\) forces the number of flips on the half block to be even, and the global even-sign condition then does the same on the zero block. These are precisely the stated root generators.

For the first root use \(\tau_{ij}\). For the second use \(\kappa_{ik}\tau_{ij}\kappa_{ik}^{-1}\), where \(k\notin\{i,j\}\). These lifts centralize the toral element under the corresponding root condition. Each commuting pair is internally conjugate to a toral/unitary pair, so (10) kills it. Every element of the finite centralizer is a product of these lifts and a toral element, which (10) also kills. Equation (6) proves the claim. This also agrees with the connected-centralizer statement for simply connected compact groups in [Borel–Friedman–Morgan, proof of Lemma 2.2.2](https://arxiv.org/pdf/math/9907007#page=19); the coordinate argument supplies the finite generators needed here.

## Diagonal Clifford normalization

The full diagonal real-sign subgroup, lifted to Spin, has quotient
\[
V=\mathbb F_2^{2N,\mathrm{even}},\qquad
b(v,w)=v\cdot w,
\qquad
L=\langle x_i+y_i:1\leq i\leq N\rangle.
\tag{11}
\]
Its lifts commute exactly when \(b(v,w)=0\). Every lift has square in \(\langle z\rangle\), so its phase values are signs. Write their exponents as \(f(v,w)\in\mathbb F_2\). The function is symmetric, alternating, and linear in each row on \(v^\perp\).

We use the following elementary extension lemma: such an \(f\), on the orthogonal pairs of an alternating space \((V,b)\), extends to an alternating bilinear form \(B\), unique modulo \(b\). Here is a proof. First match all radical rows by an alternating bilinear extension and subtract it; row linearity then descends the remainder to the symplectic quotient. Inductively split that quotient as a hyperbolic plane \(H\) and its orthogonal complement \(U\). Match the already extended form on \(U\) and all cross values \(H\times U\), and subtract them. The residual value at \((h+u,k+v)\) is zero if \(b(h,k)=b(u,v)=0\). If both pairings are one, varying \(v\) while keeping \(b(u,v)=1\) changes the value by its value at \((h+u,v+v')\), which is zero. Symmetry and a common vector paired to one with two prescribed nonzero vectors show independence of \(u\) as well. Finally the row operation \((h+u,k+v)\mapsto(h+u,h+k+u+v)\), together with symmetry, connects all ordered bases of \(H\). There is therefore one residual constant \(c\); adding \(c\,b|_H\) gives the extension. The zero-dimensional and one-hyperbolic-plane cases start the induction. For uniqueness, a difference vanishing on orthogonal pairs has each nonradical row equal to \(c_v b(v,-)\); linearity makes all \(c_v\) equal, and radical rows vanish.

Toral full-row vanishing says \(B(u,-)|_{u^\perp}=0\) for \(u\in L\). Thus these rows are \(c_u b(u,-)\), and linearity makes the coefficient common as \(L/\operatorname{rad}(b)\) has dimension at least two. Subtract that common multiple of \(b\). The resulting extension vanishes on \(L\times V\), is uniquely characterized by this property, and descends to
\[
V/L\cong E=\mathbb F_2^{N,\mathrm{even}},
\qquad e_i(v)=v_{x_i}+v_{y_i}.
\tag{12}
\]
Uniqueness makes this descended alternating form \(S_N\)-invariant. Such a form on \(E\) is a multiple of the dot product. Indeed, the pair-vectors \(e_i+e_j\) span \(E\). Values on two such vectors depend only on intersection size; the disjoint value is zero by applying \((e_1+e_2)+(e_1+e_3)=e_2+e_3\) against \(e_4+e_5\). The overlap-one value is the only remaining parameter.

This parameter is exactly \(F\). Its actual commuting detector is
\[
g=x_1x_2,\qquad h=y_2y_3:
\qquad [g,h]=1,\qquad \xi^F_g(h)=-1.
\tag{13}
\]
Their real Clifford supports are disjoint, whereas their plane-flip supports intersect once. Divide by \(F\) if needed. This preserves (10) and every toral full row, and now every commuting pair in the diagonal Clifford subgroup has phase one.

## Elementary full row

Every \(\kappa_{ij}\) has a trivial full row. It suffices to prove this for \(\kappa=\kappa_{12}\). The common orientation/Spin-commutator kernel in its centralizer is generated by
\[
\kappa,\quad q_1q_2,\quad R_j\ (j\geq3),\quad
s=q_1\tau_{12},\quad
h_j=q_1\kappa_{1j}\ (j\geq3),\quad
\tau_{jk}\ (j,k\geq3).
\tag{14}
\]
This follows by first centralizing the two identical reflected planes: their available half-turns and swap have odd determinant on the two-dimensional \(-1\)-space separately, so the displayed corrections impose the Spin condition; an outside reflection must also be paired to maintain orientation. Products of the \(h_j\)'s provide every outside even flip. All toral generators and all \(h_j\)'s are killed by the previous two sections, and \(\kappa\) is killed diagonally.

For the remaining corrected swap, use a quarter-turn, available because \(A\geq2\). Define
\[
\begin{gathered}
G=\kappa_{12},\quad H=q_1\kappa_{13},\quad
X=GH=zq_1\kappa_{23},\quad
r_1=(1+q_1)/\sqrt2,\\
T=r_1q_2\tau_{23},\quad Y=TG.
\end{gathered}
\tag{15}
\]
Direct Clifford conjugation gives
\[
TGT^{-1}=H,\quad THT^{-1}=G,\quad
T^2=zq_1q_2q_3,\quad
Y^2=XT^2,
\qquad [T,X]=[Y,X]=[Y,T^2]=1.
\tag{16}
\]
For example, \(H=-x_1y_3\) and the action of \(T\) sends \(y_1\mapsto-x_1\), \(x_1\mapsto y_1\), \(y_2\mapsto y_3\), and \(y_3\mapsto-y_2\). These identities specify all signs in (16). Since \(T^2\) is toral, diagonal triviality applied to \(Y^2\) gives \(\xi_X(Y)=1\). Removing commuting toral factors gives
\[
1=\xi_X(TG)
=\xi_{\kappa_{23}}(q_2\tau_{23})\,
\xi_G(H)^{-1}.
\tag{17}
\]
The last factor is one by diagonal Clifford normalization. Relabeling coordinates kills \(\xi_\kappa(s)\).

For an outside transposition \(\tau_{jk}\), choose \(\ell\) outside \(\{1,2,j,k\}\). Modulo \(z\), \(\kappa_{12}\) is the commutator of \(\kappa_{1\ell}\) and \(\tau_{12}\). Both commute with \(\tau_{jk}\). Its full row, being a character, kills this commutator; alternation kills \(\xi_\kappa(\tau_{jk})\). Thus (14) proves the full-row claim.

Every pure \(\tau_{ij}\) also has a trivial full row. On its two-plane block its centralizer is generated by the cycle, constant rotations, and constant reflection. The last generator has determinant \(-1\) on its \(-1\)-space; all outside generators have determinant \(+1\) there, so this reflection is excluded from the Spin centralizer. The remaining outside part is the proper signed normalizer, generated by toral elements, \(\kappa\)'s, and pure transpositions. Their values are killed respectively by toral full-row vanishing, the preceding paragraph, and (10). The cycle itself is killed diagonally.

## Finite normal form

We now prove that, after the four normalizations, every old two-element \(g\in G_a\) has a trivial full row on \(C_{G_A}(g)\). The adjective old always refers to the smaller level \(a\).

In \(D_m\wr S_N\), an element is a product of decorated cycles. Base conjugation puts the holonomy \(c\in D_m\) at one specified edge of each cycle. For an old element this first conjugation can be chosen at the old level. Choose one rotation representative from each pair \(\{c,c^{-1}\}\), using a constant reflection on the block if needed. Every old reflection holonomy is \(R_{\mathrm{old}}^t f\), where \(f\) reflects the \(y\)-axis. Constant conjugation by \(R_{\mathrm{new}}^{-t}\), whose square is \(R_{\mathrm{old}}^{-t}\), turns it into \(f\). The identity edges stay identities. Consequently the resulting standard element is still old, although its conjugator may use level \(A\). Equal conjugacy classes of cycle holonomies now have literally identical representatives.

If there is a reflection-holonomy cycle, an odd orthogonal conjugator can be corrected to orientation one by multiplying it by such a cycle in the target centralizer. This gives an internal \(\Gamma_A\)-conjugation. If all cycle holonomies are rotations, the possible odd conjugator is handled separately below by transporting the family; no outer conjugation invariance is assumed.

For a standard cycle \(r\) of length \(\ell\) and holonomy \(c\), its block centralizer is generated by \(r\) and constant elements \(\operatorname{diag}(b)\), \(b\in C_{D_m}(c)\), with
\[
r^\ell=\operatorname{diag}(c),\qquad
[r,\operatorname{diag}(b)]=1.
\tag{18}
\]
The whole centralizer is generated by these block groups and the pure positionwise swaps of identical standard cycles. This can be checked directly: a commuting wreath permutation must take a cycle to an equal-length cycle with conjugate holonomy; the chosen normal forms make the remaining intertwiner constant and in \(C_{D_m}(c)\). For a two-element, every cycle length is a power of two.

Record orientation and the determinant in (9) as bits \((o,e)\in\mathbb F_2^2\). Put \(d=\dim\ker(c-(-1)^\ell I_2)\). On each block the grades are
\[
\begin{array}{c|c}
\text{generator}&((-1)^o,(-1)^e)\\ \hline
r&(\det c,(-1)^d)\\
\operatorname{diag}(b)&((\det b)^\ell,
\det(b|_{\ker(c-(-1)^\ell I_2)}))\\
\text{swap of identical cycles}&(1,(-1)^d).
\end{array}
\tag{19}
\]
The \(-1\)-eigenvector equation along the cycle identifies that eigenspace with the displayed kernel; a cycle acts there by \(-1\), and a block swap exchanges two copies of it. This proves (19).

For a negative cycle, meaning reflection holonomy \(f\), the block group is generated by \(r\) of grade \((1,1)\) and the constant half-turn \(z_r\) of grade \((0,1)\). Here \(r^\ell=\operatorname{diag}(f)\), so no additional reflection generator is needed. For a positive cycle, meaning rotation holonomy, its cycle generator, constant rotations, and equal-cycle swaps all have grade \((0,0)\). The only other generators are constant reflections on scalar-holonomy cycles, with grades
\[
\begin{array}{c|c|c}
\ell&c& (o,e)\text{ of the constant reflection}\\ \hline
\ell\text{ even}&+I&(0,1)\\
\ell\text{ even}&-I&(0,0)\\
1&+I&(1,0)\\
1&-I&(1,1).
\end{array}
\tag{20}
\]
At level \(A\), a constant reflection on such a scalar block is a constant rotation times the canonical \(f\). The rotation has grade zero and is toral. Thus every new-level contribution to the generator list can be removed by toral full-row vanishing; all remaining generators use old cycles, \(f\), and \(-I\). This observation will keep the argument within one enlargement.

## Signed base row

Every old element whose plane permutation is the identity has a trivial full row. If all its plane actions are rotations, this was proved torally. Otherwise use the finite normal form to make its reflection set \(R\) a set of canonical \(f\)'s; \(|R|\) is positive and even. Fix an anchor \(i_0\in R\).

The common kernel of the two grades is generated by toral elements and pure swaps on equal scalar-rotation coordinates, together with
\[
\begin{gathered}
\kappa_{ii_0},\quad q_iq_{i_0}\quad(i\in R\setminus\{i_0\}),\qquad
q_{i_0}\tau_{ij}\quad(i,j\in R),\\
q_{i_0}\kappa_{i_0j}\quad(g_j=+I),\qquad
\kappa_{i_0j}\quad(g_j=-I).
\end{gathered}
\tag{21}
\]
Indeed the two anchor elements \(f_{i_0}\) and \(q_{i_0}\) have grades \((1,1)\) and \((0,1)\). Correcting every ordinary centralizer generator by these anchors gives exactly (21). The only effect of conjugating the corrections by the anchors is to add an already listed flip pair or half-turn pair, so the corrections generate the full kernel. Non-scalar rotation blocks supply only toral elements and pure equal-angle swaps.

All generators in (21) are killed by the preceding full-row results except possibly the corrected swaps. The element \(q_{i_0}\kappa_{i_0j}\) is a quarter-turn conjugate of \(\kappa_{i_0j}\). In a corrected swap replace \(q_{i_0}\) by \(q_i\), using the killed toral factor \(q_iq_{i_0}\). The old element factors, modulo \(z\), as \(\kappa_{ij}\) times an outside even reflection product and an outside toral element. Each factor commutes in Spin with \(q_i\tau_{ij}\). The outside reflection product is a product of outside \(\kappa\)'s. Alternation and their full-row vanishing kill the value on every factor. This kills the corrected swap and proves the assertion.

## Positive cycle row

Every old element with only positive cycles has a trivial full row. First suppose its standard form is unitary. In the full centralizer generator list, the individual cycles, constant rotations, and equal-cycle block swaps are unitary and have grade zero. Thus the row kills them by (10). All grade constraints fall on the permutation-identity signed-base factor. More explicitly, the centralizer is the product of its block constant groups, commuting cycle generators, and block permutation group; the latter two are unitary of grade zero. A kernel element can therefore be written as a kernel element in the constant groups followed by those unitary factors. After removing constant rotations, its constant-group factor is old, has identity plane permutation, and is killed by the signed-base result.

It remains to justify standardization by an odd orthogonal element. Conjugation by a fixed single-plane reflection \(f_0\) normalizes \(G_A\) and \(G_a\); transport the normalized family by this automorphism. It preserves toral full-row vanishing and sends each \(\kappa_{ij}\) to itself modulo \(z\). It sends a pure \(\tau_{ij}\) either to itself or to its signed-root version, which is internally conjugate to \(\tau_{ij}\) by \(\kappa_{ik}\), with \(k\notin\{i,j\}\). Thus pure transposition full rows stay trivial. The three detectors for the frozen unitary theorem still vanish, so that theorem gives (10) for the transported family. The signed-base proof applies to it unchanged. We may apply the preceding standard-unitary argument to this transported family, then pull back. An arbitrary odd normalizing conjugator differs from \(f_0\) by an internal even one. This proves the claim without imposing any outer invariance.

## Negative cycle induction

For an old two-element \(g\), define
\[
\nu(g)=\sum_{\text{negative cycles }r}\operatorname{length}(r).
\tag{22}
\]
There are an even number of negative cycles, since \(g\) is orientation preserving. The case \(\nu=0\) is the previous section. Standardize a positive value of \(\nu\) internally as above, and choose a shortest negative cycle \(c_0\), of length \(\ell_0\). Let \(z_0\) be its constant half-turn. Their grades are respectively \((1,1)\) and \((0,1)\).

For every generator \(x\) of the full orthogonal wreath centralizer, define its balanced correction
\[
k_x=x c_0^{-o(x)}z_0^{o(x)+e(x)}.
\tag{23}
\]
The common grade kernel is generated by \(c_0^2\) and all \(k_x\). For completeness, let \(K\) be the subgroup they generate. The anchors commute in the orthogonal group, \(z_0^2=1\), and their images generate the grade quotient. They commute with every ordinary generator except swaps involving the anchor cycle. Conjugation by the anchors of such a corrected swap adds only \(c_jc_0^{-1}\) or \(z_jz_0\), already among the corrections. Thus the anchors normalize \(K\), the whole centralizer is generated by \(K,c_0,z_0\), and its quotient by \(K\) is exactly the grade group. This proves the generator assertion. Its Spin preimage adds only \(z\), whose row is zero.

We kill this list by induction on \(\nu\), always using full rows of old elements.

* The element \(c_0^2\) is trivial modulo the Spin center when \(\ell_0=1\). Otherwise it has two negative cycles of length \(\ell_0/2\), so \(\nu(c_0^2)=\ell_0<\nu(g)\). Induction kills its value.
* A positive cycle or constant rotation has zero grade and is killed by the positive-cycle or toral full-row result.
* For another negative cycle \(c_j\), first put \(u=c_0c_j\). This is an old orientation-preserving two-element. Write \(g=u g_{\mathrm{out}}\). Its full row kills the outside orientation-preserving signed normalizer: that group is generated by outside toral elements, \(\kappa\)'s, and pure transpositions, all with trivial full rows. Its value on \(u\) is one diagonally. Hence \(\xi_g(u)=1\). Multiplying by the already killed \(c_0^{-2}\) kills \(k_{c_j}=c_jc_0^{-1}\).
* A constant half-turn \(z_j\) on a negative cycle gives \(z_jz_0\), which is toral.
* A swap \(s_{ij}\) of identical negative cycles gives \(s_{ij}z_0\). Multiply by the killed toral element \(z_0z_i\) to replace this by \(s_{ij}z_i\). This is an old unitary element with positive cycles, so its full row vanishes. A positive-cycle swap already has grade zero and is covered by the positive-cycle result.
* A constant reflection on an even-length positive scalar cycle has correction either itself or its product with \(z_0\), by (20). This is an old permutation-identity signed-base element, so its full row vanishes.
* The only remaining constant reflection \(b\) lies on a positive scalar cycle of odd length. That length is one. Its correction is \(b c_0^{-1}z_0^e\), with \(e\in\{0,1\}\). This is an old element with \(\nu=\ell_0+1\). Since there are at least two negative cycles and \(c_0\) is shortest, \(\nu(g)\geq2\ell_0\). Thus \(\ell_0+1<\nu(g)\), except when \(\ell_0=1\) and \(\nu(g)=2\). In that exceptional case the corrected element has identity plane permutation and is covered directly by the signed-base result.

Every use of alternation is between two-elements; the products and full-centralizer character laws use (6). All corrected elements in this list centralize \(g\) in Spin by their zero grades. The cycle and square elements retain old colors, and the only new rotations were removed before (23). If an inductive old element needs its reflection axes standardized again, the same level \(A\) supplies their half-angle rotations. No second enlargement is used.

This exhausts the kernel generators and proves
\[
\widehat\xi_g|_{C_{G_A}(g)}=1
\qquad\text{for every two-element }g\in G_a
\tag{24}
\]
for the four-times-normalized family.

## Restriction and detector

Undoing the normalizations shows that the original restriction is a product of the restrictions of \(T,M,P,F\). The first two disappear on \(G_a\). In (4), every old rotation exponent is even when expressed at level \(A\), so \(q=0\). For (3), the old rotation lifts \(X_i^2\) commute, have order dividing \(m/2\), and admit the same honest signed-permutation action; they give a splitting of the restricted extension. Thus only \(P\) and \(F\) remain, proving (2).

The two detecting pairs have commuting lifts in \(G_a\), and their values are
\[
\begin{array}{c|cc}
(g,h)&\xi^P&\xi^F\\ \hline
(\tau_{12},\tau_{34})&-1&1\\
(x_1x_2,y_2y_3)&1&-1.
\end{array}
\tag{25}
\]
The first pair is unitary, where the actual Spin lift preserves commutation. The second was checked in (13). Both global classes exist at level \(A\), so all four possibilities are realized by admissible families there. Their restrictions are distinct by (25).

This finite theorem supplies one ordinary \(H^2\) normalization when its phase hypotheses have been established. It does not identify anomaly gerbes, construct a String lift, prove a VOA insertion comparison, or establish the global compatibility required by the [Semispin four-lift comparison](semispin-four-lift-comparison.md). Those are separate inputs.

## Review

Complete author readback and the research lead's sole independent whole-proof review both passed the entire saved proof, including all twenty-five numbered displays, the four actual central extensions, Spin commutation criterion, toral and diagonal Clifford normalizations, full elementary rows, both centralizer grades, all kernel generators, the negative-cycle induction, the finite one-level cutoff, and the two surviving detectors. The author directly checked the cited connected-centralizer statement. The reviewer also audited the frozen wreath theorem and its actual unitary Spin-cover corollary, the honest signed action in (3), the root stabilizer generators, the partial alternating extension and its canonical quotient, the exact quarter-turn relation, the kernel anchors, and every induction generator. No correction was required. Supporting checks supplied the diagonal Clifford extension argument, the exact quarter-turn identity (15)–(17), and the signed-cycle centralizer reduction. They were bounded supporting calculations, not additional whole-proof reviews. The author read back the final status and review changes. This note is frozen. No index or canonical result is changed here.
