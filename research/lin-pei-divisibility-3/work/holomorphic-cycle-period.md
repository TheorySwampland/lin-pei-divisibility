# Actual holomorphic cycle periods and a finite sphere source

The actual sphere image of any circle-cycle variation reduces integrally to finitely many vacuum-right cycles attached to a chosen strong generating set. The reduction uses full two-current collision residues, including their endpoint terms. It gives a finite torsion carrier for the sphere periods under the stated characteristic-zero comparison; it does not assert that those periods vanish.

A complementary calculation constructs a nonzero circle cycle with unequal non-Virasoro current inputs. Its first-energy sphere image has an explicit integral two-chain primitive, so its cubic period is zero at the original normalization. Higher-energy endpoint terms remain. No Lin–Pei annihilation theorem is proved here.

## The precise integral sphere complex

Use the conformal arithmetic seed \(S\) with finite free grades over the DVR \(R\), and its literal restricted dual
\[
S^\vee=\bigoplus_{r\ge0}\operatorname{Hom}_R(S_r,R).
\]
The invariant form identifies this dual with \(S^\#\); it is not replaced by \(S\). Fix the standard sphere coordinates at zero and infinity.

In degree zero take \(C_0=S^\vee\otimes S\). In degree one take Laurent-polynomial currents with the full Hasse translation relations:
\[
C_1=
\frac{R[z,z^{-1}]\otimes S\otimes S^\vee\otimes S}
{\text{full current Hasse relations}}.
\]
Write
\[
[u;m;\varphi;v]=z^m u\otimes\varphi\otimes v.
\]
The differential is the literal contragredient residue
\[
d_1[u;m;\varphi;v]
=\varphi\otimes u_mv-(\varphi\circ u_m)\otimes v.
\tag{1}
\]

For degree two, retain the raw rational-function source
\[
\widetilde C_2=
R[z_1^{\pm1},z_2^{\pm1},(z_1-z_2)^{-1}]
\otimes S^{\otimes2}\otimes S^\vee\otimes S.
\tag{2}
\]
Use the collision and four endpoint residues of [Cardoso–van Ekeren–Guzman–Heluani, equation (4.2)](https://arxiv.org/html/2408.06444v1#S4), followed by the quotient defining \(C_1\). In particular the collision term has a minus sign; the infinity action is minus precomposition by the corresponding mode. We leave \(C_2\) raw because no additional degree-two quotient is needed to define its image in \(C_1\).

All residues used below are finite on the retained state and dual-state inputs and have integer coefficients. The integral Hasse current construction is supplied by [integral-hasse-residue.md](integral-hasse-residue.md). The actual Borcherds identity gives \(d_1d_2=0\). Thus degrees two, one and zero already define the homology being used. No ordinary CE-current homology is substituted for this source: the diagonal-pole terms in (2) are essential.

Restrict throughout to total conformal degree zero. Thus in (1),
\[
\deg\varphi=\operatorname{wt}u-m-1+\deg v.
\tag{3}
\]
The following homotopies preserve that degree.

## Moving the endpoint state to the vacuum

For equal-degree tensors put
\[
H(\varphi\otimes v)=[v;-1;\varphi;\mathbf1].
\]
The actual vacuum creation identity gives
\[
d_1H(\varphi\otimes v)
=\varphi\otimes v-\varphi(v)c_0,
\qquad c_0=\varphi_0\otimes\mathbf1.
\tag{4}
\]
For a nonnegative current index, define
\[
Q(u,m;\varphi)=[u;m;\varphi;\mathbf1],
\qquad m\ge0.
\tag{5}
\]
If its total degree is zero, it is a cycle. Both boundary terms in (1) vanish: \(u_m\mathbf1=0\), and the possible degree-zero functional \(\varphi\circ u_m\) also vanishes on the vacuum.

The first actual endpoint homotopy uses the kernel \(z_1^m/z_2\), for \(m\ge0\). For \(q=[u;m;\varphi;v]\), the full residue formula gives
\[
\begin{aligned}
d_2\!\left(\frac{z_1^m}{z_2}\,u\otimes v\otimes\varphi\otimes\mathbf1\right)
={}&q-Hd_1q\\
&-\sum_{j=0}^{m-1}\binom mj
Q(u_jv,m-j-1;\varphi)\\
&-Q(u,m;\varphi\circ v_{-1}).
\end{aligned}
\tag{6}
\]
The sum is empty at \(m=0\). The \(j=m\) collision term is the creator \(H(\varphi\otimes u_mv)\), which has already been included in \(Hd_1q\).

For a negative index, the integral Hasse relation gives
\[
[u;m;\varphi;v]=[w;-1;\varphi;v],
\qquad
w=T^{[-m-1]}u.
\tag{7}
\]
For \(q=[w;-1;\varphi;v]\), the kernel \(z_2^{-1}(z_1-z_2)^{-1}\) gives
\[
\begin{aligned}
d_2\!\left(\frac{w\otimes v\otimes\varphi\otimes\mathbf1}
{z_2(z_1-z_2)}\right)
={}&q-Hd_1q\\
&+\sum_{j\ge1}Q(v,j-1;\varphi\circ w_{-j-1})\\
&+\sum_{j\ge0}Q(w,j;\varphi\circ v_{-j-2}).
\end{aligned}
\tag{8}
\]
Each displayed sum is finite by the support of \(\varphi\). All compositions use actual seed modes on a literal dual, with no Gram inverse inserted.

Equations (6) and (8) express any degree-one chain as \(Hd_1q\), an actual degree-two boundary, and vacuum-right cycles (5). Consequently every degree-zero sphere one-cycle is homologous to a sum of those cycles.

The vacuum and central current normalization is explicit. Taking \(w=\mathbf1\) in (8) gives
\[
\boxed{
d_2\!\left(
\frac{\mathbf1\otimes v\otimes\varphi\otimes\mathbf1}
{z_2(z_1-z_2)}
\right)
=[\mathbf1;-1;\varphi;v].
}
\tag{9}
\]
The central unit-current cycle is therefore an integral boundary in this full residue complex. It would not be removed merely by replacing the source with an ordinary CE complex of the current Lie algebra.

## Reducing the inserted state to strong generators

For homogeneous positive-weight \(a,b\), the kernel \(z_2^m/(z_1-z_2)\), \(m\ge0\), gives a second complete collision identity:
\[
\begin{aligned}
d_2\!\left(
\frac{z_2^m}{z_1-z_2}
a\otimes b\otimes\varphi\otimes\mathbf1
\right)
={}&-Q(a_{-1}b,m;\varphi)\\
&+\sum_{j\ge0}Q(b,m+j;\varphi\circ a_{-j-1})\\
&+\sum_{j\ge0}Q(a,j;\varphi\circ b_{m-j-1}).
\end{aligned}
\tag{10}
\]
Both endpoint sums are part of the identity. A dual on a negative grade is zero, so they are finite.

Let \(g_1,\ldots,g_\ell\) be a fixed finite homogeneous strong generating set for the actual seed, with positive weights \(h_i\). Such a set is supplied by the conformal seed construction. Every strong word can be reduced using (10), because
\[
a_{-r}b=(T^{[r-1]}a)_{-1}b
\quad(r\ge1),
\tag{11}
\]
and, for \(m\ge0\),
\[
Q(T^{[r]}a,m;\varphi)
=(-1)^r\binom mr Q(a,m-r;\varphi).
\tag{12}
\]
If \(r>m\), the right side is zero. Otherwise its current index remains nonnegative. In (10), the inserted states on the right have smaller conformal weights than \(a_{-1}b\). Thus induction on strong-word weight terminates without division by an integer.

**Finite image theorem.** The actual cycles
\[
Q(g_i,j;\varphi),
\qquad
0\le j<h_i,\quad
\varphi\in S_{h_i-j-1}^{\vee},
\tag{13}
\]
generate \(H_1(C_\bullet^{(0)})\). Equivalently, there is a surjection
\[
\boxed{
\mathcal E_S=
\bigoplus_{i=1}^{\ell}\ \bigoplus_{j=0}^{h_i-1}
S_{h_i-j-1}^{\vee}
\twoheadrightarrow H_1(C_\bullet^{(0)}).
}
\tag{14}
\]
Its rank is \(\sum_i\sum_{r=0}^{h_i-1}\operatorname{rank}S_r\). The map uses actual generator states and the original low-grade duals. It is not a presentation by freely chosen scalar dimensions.

All state-level circle-cycle images \(\mathcal Z_n(\zeta)\) from [the literal transport](ternary-conformal-transgression.md#a-focused-actual-circle-cycle-calculation) lie in this degree-zero sphere source. Hence their fixed-normalization cubic periods are contained in the period image of the finite carrier (14). Computing the finite kernel of (14), and its selected period, is still necessary.

## What generic rationality establishes for this exact complex

After extension to \(K\), full Hasse translation relations generate the same subspace as ordinary translation, because the factorials are invertible. After further extension to \(\mathbb C\), \(C_0\), \(C_1\), and the image of the raw \(C_2\) differential agree with the sphere complex in the cited paper, equations (4.1)–(4.2). Leaving \(C_2\) raw does not change this image, because the published differential descends through its translation quotient.

[Cardoso–van Ekeren–Guzman–Heluani, Theorem 5.1](https://arxiv.org/html/2408.06444v1#S5) identifies the dual of this first chiral homology with \(\operatorname{Ext}^1(V,V)\) in the stated admissible-module category. Rationality splits such characteristic-zero extensions. Therefore
\[
H_1(C_\bullet^{(0)})\otimes_R K=0.
\tag{15}
\]
This argument concerns the full rational-function residue complex, including (9), and not ordinary CE-current homology.

Combining (14) with (15) proves that \(H_1(C_\bullet^{(0)})\) is a **finite torsion \(R\)-module**. No integral Ext comparison or integral homology vanishing is inferred. The kernel of (14) is finitely generated over the Noetherian ring \(R\), so a finite presentation by actual degree-two residue witnesses exists. The argument does not bound the state weights or pole orders needed for those witnesses.

The nonlinear operation from [marked-trace-saturation.md](marked-trace-saturation.md#a-secondary-period-map-for-actual-primitive-variation) therefore reduces to
\[
\gamma:
H_1(C_\bullet^{(0)})/3H_1(C_\bullet^{(0)})
\longrightarrow
H_1\!\left(\widehat{\operatorname{Tot}}_{C_3}
((C_\bullet^{(0)})^{\otimes3})\right).
\tag{16}
\]
It is additive and Frobenius-semilinear. Its image is contained in the \(R/3R\)-span of the finitely many generator periods from (13); at a ramified prime its scalar image need not equal that entire span. Torsion in (15) can survive in (16).

## An actual unequal-current cycle has zero first-energy period

The companion [Griess-cycle calculation](griess-cycle-period.md) constructs an actual nonzero cycle, rather than a formal class chosen in a model complex. Let \(a,b\in S_1\), put \(c=[a,b]=a_0b\), and let \(\kappa(x,y)\mathbf1=x_1y\). Invariance gives
\[
\kappa(a,c)=\kappa(b,c)=0.
\]
Using \(\langle u,v\rangle\) for a labelled ordinary circle input, its cycle is
\[
\begin{aligned}
\zeta={}&2\langle a_{-1}b,c\rangle
-2\langle a,b_{-1}c\rangle
-2\langle b,a_{-1}c\rangle
-\langle T[a,b],c\rangle\\
&-\langle Ta,[b,c]\rangle
-\langle Tb,[a,c]\rangle
-2\langle a,[b,c]\rangle
-2\langle b,[a,c]\rangle .
\end{aligned}
\tag{17}
\]
The complete normal-order calculation proves \(d_\circ\zeta=0\). If \(\kappa(a,b)c\ne0\), pairing the first factor of its label bidegree \((2,1)\) with \(\omega\) gives \(2\kappa(a,b)c\ne0\), so this is a nonzero labelled cycle.

Write \(\varphi_c=\kappa(c,-)\) and
\[
N_{ab;c}=Q(a_{-1}b,0;\varphi_c),\qquad
C_c=Q(c,0;\varphi_0).
\]
Its literal sphere transport at energy one is
\[
\mathcal Z_1(\zeta)=2(N_{ab;c}+N_{bc;a}+N_{ac;b}).
\tag{18}
\]
The degree-two chain
\[
B(a,b;c)=\frac{1}{z_1-z_2}\,
a\otimes b\otimes\varphi_c\otimes\mathbf1
\]
has the full boundary
\[
d_2B(a,b;c)
=-N_{ab;c}+\kappa(c,a)C_b+\kappa(c,b)C_a.
\tag{19}
\]
Also, with \(A(a,b)=a\otimes b\otimes\varphi_0\otimes\mathbf1\) and constant scalar kernel,
\[
d_2A(a,b)=-C_{[a,b]}.
\tag{20}
\]
The infinity contacts in (19) are both retained. Equations (18)–(20) give the explicit integral primitive
\[
\boxed{
\mathcal Z_1(\zeta)
=d_2\left(
-2\bigl(B(a,b;c)+B(b,c;a)+B(a,c;b)\bigr)
-4\kappa(a,b)A(a,b)
\right).
}
\tag{21}
\]

For any degree-one boundary \(z=db\), the integral cyclic-cube homotopy is
\[
D\left(
(bzz)_{(2,4)}+(bbz)_{(3,5)}+(bbb)_{(4,6)}
\right)=z^{\otimes3}_{(2,3)}.
\]
Therefore (21) proves
\[
\boxed{\gamma(\mathcal Z_1(\zeta))=0}
\tag{22}
\]
at the original clearing and normalization. This cycle cannot adjust the marked comparison through its first-energy sphere period. The companion note retains all higher-energy collision endpoints and \(h_{m-s}(K_s)\) terms; it does not prove (22) at arbitrary \(m\).

## The Ward contact is not discarded by these reductions

For a weight-two test state \(x\), the actual state observation is
\[
\Theta(\varphi\otimes v)(x)=\varphi(x_1v),
\qquad
\Theta d_1[u;m;\varphi;v](x)
=\varphi([x_1,u_m]v).
\tag{23}
\]
It does not annihilate arbitrary sphere boundaries. In the reduction formulas (6), (8), and (10), however, every replaced expression differs by an actual \(d_2\)-boundary. Consequently their complete Ward defects agree, because \(d_1d_2=0\). No vacuum return or intermediate endpoint was deleted to obtain (14) or (21).

For example, the full Ward defect on an actual two-current Jacobi boundary cancels as
\[
[[x_1,A],B]+[A,[x_1,B]]-[x_1,[A,B]]=0.
\tag{24}
\]
This retains all singular OPE terms in both commutators, rather than only the conformal projection. Such actual degree-two rewrites have zero cubic period by the displayed boundary homotopy. A nonzero adjustment must survive in the finite first-homology quotient (14).

The remaining task is to determine the selected image of those surviving generator periods with the original \(\alpha\), canonical Bockstein and geometric normalization. The finite torsion theorem does not force that image to vanish, and the first-energy calculation does not replace the general critical grade \(n\). The source reduction makes this an explicit finite low-grade generator problem while preserving the full state relation and dual pairing; it does not decide the universal divisibility proposition.
