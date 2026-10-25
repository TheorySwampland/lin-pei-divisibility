# Open-chain commutant and permutation gap

Research date: 2026-10-25. The [entry](../ENTRY.md) was reread in full and the [status](status.md) consulted for the continuation from `564cb86`. This note identifies the actual module category and mutual commutants of the open-chain extensions. It also proves a limitation of a universal endpoint operation: a nontrivial transitive permutation fixed base cannot acquire a local level-one \(E_8\) factor through the canonical pairing construction, and its bulk current charge is strictly below the total charge. These are statements about actual extensions and products, without a unitarity premise or a VOA-family divisibility scan.

## Open-chain module and concatenation

Use the supplied paired base \(U\), labels \(a,b\in\operatorname{Irr}(\mathcal C)\), and open-chain extension \(B_\ell\) from [cyclic endpoint transport](cyclic-endpoint-current-transport.md). Thus

\[
\operatorname{Rep}(U)\simeq\mathcal C\boxtimes\mathcal C^{\mathrm{rev}},
\qquad c(U)=24n,
\]

and \(B_\ell\) pairs the \(\ell-1\) internal categorical edges, leaving its two outer factors unpaired.

The local-module category of each internal canonical diagonal algebra is \(\mathrm{Vec}\). The remaining outer factors therefore give an actual ribbon equivalence

\[
\boxed{\operatorname{Rep}(B_\ell)
\simeq\mathcal C\boxtimes\mathcal C^{\mathrm{rev}}.}
\tag{1}
\]

The simple module indexed by \((a,b)\) restricts to \(U^{\otimes\ell}\) as

\[
M_{ab}^{(\ell)}
=\bigoplus_{i_1,\ldots,i_{\ell-1}}
U_{a i_1}\otimes U_{i_1i_2}\otimes\cdots\otimes U_{i_{\ell-1}b}.
\tag{2}
\]

In particular \(M_{00}^{(\ell)}=B_\ell\). To verify simplicity rather than infer it from its character, view (2) as the exterior simple object on the two unpaired categorical factors tensored with the canonical algebra on every internal pair. Under local-module condensation, it is precisely that exterior simple object. The module/extension correspondence is the one used in the preceding construction; see [Huang–Kirillov–Lepowsky, Theorems 3.2 and 3.4](https://arxiv.org/html/1406.3420).

The actual paired character matrix of \(B_\ell\) is consequently

\[
\boxed{X^{(\ell)}(\tau)=X(\tau)^\ell.}
\tag{3}
\]

This upgrades the power matrix from a formal character expression to characters of specified simple modules of a specified actual VOA.

Joining two intervals adds the one missing canonical pairing. For all \(r,t\ge1\), restriction to the actual conformal subalgebra \(B_r\otimes B_t\) gives

\[
\boxed{
M_{ab}^{(r+t)}\big|_{B_r\otimes B_t}
\cong\bigoplus_i M_{ai}^{(r)}\otimes M_{ib}^{(t)}.
}
\tag{4}
\]

The equality concerns the specified branching objects and their compatible algebra/module actions. It follows by regrouping the canonical pairings, whose factors lie on disjoint categorical edges. The unit inclusions and associativity are carried to the VOA extension under reconstruction. Thus iterating the open-chain operation is coherent:

\[
\boxed{
B_r(B_t(U))\cong B_{rt}(U),
\qquad W_r(B_t(U))\cong W_{rt}(U).
}
\tag{5}
\]

Both isomorphisms preserve the original tensor base and the conformal vector. In the second formula the final external pairing closes the same long cycle. No VOA factorization of the original paired base \(U\) is assumed.

## Exact mutual commutant

Taking \(a=b=0\) in (4) yields

\[
B_{r+t}\big|_{B_r\otimes B_t}
\cong\bigoplus_i M_{0i}^{(r)}\otimes M_{i0}^{(t)}.
\tag{6}
\]

Among the first tensor factors, only \(M_{00}^{(r)}\) is the vacuum module of \(B_r\), and it occurs with multiplicity space \(B_t\). Since \(B_r\) is regular, its vacuum multiplicity space is the common kernel of its nonnegative modes, namely its commutant. Therefore

\[
\boxed{
\operatorname{Com}(B_r,B_{r+t})=B_t,
\qquad
\operatorname{Com}(B_t,B_{r+t})=B_r.
}
\tag{7}
\]

For the holomorphic closure, the two outer labels are also joined, and one obtains

\[
W_{r+t}\big|_{B_r\otimes B_t}
\cong\bigoplus_{i,j}M_{ij}^{(r)}\otimes M_{ji}^{(t)}.
\tag{8}
\]

The same argument proves

\[
\boxed{
\operatorname{Com}(B_r,W_{r+t})=B_t,
\qquad
\operatorname{Com}(B_t,W_{r+t})=B_r.
}
\tag{9}
\]

The label swap in (8) implements the reverse ribbon equivalence. These particular cosets are therefore strongly rational, with completely specified modules; no general coset-rationality conjecture is invoked. Equations (7) and (9) do not identify the two ambient extensions, and do not replace either ambient VOA by a tensor product.

## Boundary ground data

There is an exact stabilization of the lowest-weight data in (2). Give a directed edge \(a\to b\) the nonnegative weight \(h_{ab}\), the lowest weight of \(U_{ab}\). Every nontrivial closed walk has positive integral weight by the actual CFT-type cyclic endpoint theorem. The sole zero-weight closed walk consists of repetitions of the vacuum edge \(0\to0\).

Let \(r_a\) be the shortest path weight from \(a\) to \(0\), and let \(l_b\) be the shortest path weight from \(0\) to \(b\). The empty paths give \(r_0=l_0=0\). A shortest path first reaching, or last leaving, the vacuum has no repeated nonzero vertex: deleting such a cycle would lower its weight. Hence it has at most \(s-1\) edges, where \(s=|\operatorname{Irr}\mathcal C|\).

For \(s>1\), put \(C=\max_{a,b}(r_a+l_b)\). A length-\(\ell\) path avoiding the vacuum contains at least

\[
\left\lceil\frac{\ell-s+2}{s-1}\right\rceil
\tag{10}
\]

nontrivial simple cycles after erasing its final simple path. Each contributes weight at least one. Thus for every integer \(\ell\) strictly greater than both \(2s-2\) and \((s-1)C+s-2\), a shortest length-\(\ell\) path must pass through the vacuum. It is a shortest incoming path, vacuum padding, and a shortest outgoing path. Consequently

\[
\boxed{h\bigl(M_{ab}^{(\ell)}\bigr)=r_a+l_b}
\tag{11}
\]

for all sufficiently large \(\ell\), uniformly in \(a,b\). When \(s=1\), the statement is immediate.

Let \(R_a\) and \(L_b\) be the sums of products of the top dimensions \(t_{ij}\) over these shortest incoming and outgoing paths, respectively. No positive-weight closed excursion can occur between them at the minimum. For the same range of \(\ell\), the top dimension is therefore

\[
\boxed{\dim\bigl(M_{ab}^{(\ell)}\bigr)_{r_a+l_b}=R_aL_b.}
\tag{12}
\]

The empty boundary path has multiplicity one, so \(R_0=L_0=1\). This is factorization of the lowest-weight data of actual simple modules. It does not assert tensor factorization of these modules or of \(B_\ell\).

## A gap that excludes new interval currents

Suppose the actual paired base satisfies

\[
\boxed{h_{ab}\ge1\qquad((a,b)\ne(0,0)).}
\tag{13}
\]

Every nonvacuum summand of \(B_\ell\) has at least two nonvacuum tensor factors: a path with vacuum endpoints must leave the vacuum and return. Its lowest weight is therefore at least two. In a cyclic endpoint \(W_k\) with \(k\ge2\), a nontrivial label word likewise has at least two nonvacuum factors. This includes a constant nonzero label word, where all \(k\) factors are nonvacuum. It follows that

\[
\boxed{
(B_\ell)_1=U_1^{\oplus\ell}\quad(\ell\ge1),
\qquad
(W_k)_1=U_1^{\oplus k}\quad(k\ge2),
}
\tag{14}
\]

with the actual brackets and levels inherited from the tensor base. In particular the bulk current pattern is exactly \(U_1\), and no new level-one \(E_8\) factor can be created inside any interval. The one-copy cyclic endpoint is deliberately excluded from the second formula: its diagonal modules may already have weight one.

## Universal permutation base

Condition (13) holds for a broad universal operation on every target. Let \(V\) be any eligible holomorphic VOA of charge \(24n\), let \(m>1\), and let \(G\le S_m\) be a nontrivial transitive solvable permutation group. Put

\[
T=V^{\otimes m},
\qquad U=T^G.
\tag{15}
\]

The fixed base is strongly rational by [Carnahan–Miyamoto](https://arxiv.org/html/1603.05645). Every simple \(U\)-module occurs in a twisted \(T\)-module, by [Dong–Ren–Xu, the orbifold module theorem](https://arxiv.org/abs/1507.03306).

In the untwisted sector, the only weight-zero vector is the invariant vacuum. Hence every nonvacuum simple \(U\)-constituent has lowest weight at least one. If \(g\ne1\) has cycle lengths \(\lambda_1,\ldots,\lambda_t\), its unique twisted \(T\)-module has lowest weight

\[
\rho_g=n\sum_{j=1}^t\left(\lambda_j-\frac1{\lambda_j}\right)
\ge\frac{3n}{2}>1.
\tag{16}
\]

This is the twisted Virasoro formula of [Barron–Dong–Mason, Theorem 3.9 and §6](https://arxiv.org/html/math/9803118), also used in the existing [permutation anomaly calculation](universal-orbifold.md#cyclic-permutation-anomaly). Every resolved constituent has weight at least its twisted module's minimum. Thus every nonvacuum \(U\)-module satisfies (13).

Whenever this fixed base has a specified paired ribbon realization, (14) applies to all its canonical open-chain and cyclic endpoints. Transitivity identifies

\[
U_1=(V_1^{\oplus m})^G\cong V_1
\tag{17}
\]

as a diagonal Lie algebra. Its current form is multiplied by \(m\). Thus an original simple factor \(\mathfrak g\) at level \(k\) occurs in \(U_1\) at level \(mk\). All simple levels are at least two. Consequently

\[
\boxed{
e(B_\ell)=0\quad(\ell\ge1),
\qquad e(W_k)=0\quad(k\ge2),
}
\tag{18}
\]

where \(e\) counts level-one \(E_8\) factors. This remains true even when the original target has such factors. If \(V_1=0\), all the displayed current algebras vanish.

There are universal paired bases of precisely this form. Take \(G=C_m\) generated by an \(m\)-cycle, with odd \(m\ge3\). Its anomaly type is zero, since

\[
m^2\rho_g=n(m^3-m)\equiv0\pmod m.
\tag{19}
\]

The cyclic orbifold category is the pointed hyperbolic metric group
\((\mathbb Z/m)^2\), \(q(a,b)=ab/m\), by [van Ekeren–Möller–Scheithauer, §5](https://arxiv.org/abs/1507.08142). Because \(2\) is invertible modulo \(m\), the change \(a=x+y\), \(b=x-y\) identifies it with

\[
q(x,y)=\frac{x^2}{m}-\frac{y^2}{m}.
\tag{20}
\]

This is \(\mathcal C\boxtimes\mathcal C^{\mathrm{rev}}\) for the nondegenerate pointed category on \(\mathbb Z/m\) with quadratic form \(x^2/m\). Choose the sign of one factor so that its canonical diagonal algebra is the electric extension \(T=V^{\otimes m}\). Then the one-copy pairing endpoint is exactly \(W_1=T\), while (18) holds for every longer cyclic endpoint and every open chain.

The conclusion uses actual twisted modules, fixed VOAs, extension products and current levels. It is not a test of formal candidate characters or of divisibility for individual VOA families.

## Current charge cannot saturate in this operation

Write

\[
V_1=\mathbb C^z\oplus\bigoplus_a\mathfrak g_a,
\qquad
c_{\mathrm{cur}}(V)
=z+\sum_a\frac{k_a\dim\mathfrak g_a}{k_a+h_a^\vee}.
\tag{21}
\]

The current-charge bound, proved without unitarity in [the open-chain boundary note](open-chain-current-boundary.md), gives \(c_{\mathrm{cur}}(V)\le24n\). For the transitive permutation base, its exact bulk current charge is

\[
c_*=z+\sum_a\frac{mk_a\dim\mathfrak g_a}{mk_a+h_a^\vee}.
\tag{22}
\]

If \(V_1\ne0\), comparison term by term gives \(c_*<m c_{\mathrm{cur}}(V)\le24nm\). If \(V_1=0\), then \(c_*=0<24nm\). Thus in every case

\[
\boxed{c_*<c(U)=24nm.}
\tag{23}
\]

For this operation there is no boundary current defect at all: (14) gives \(c_{\mathrm{cur}}(B_\ell)=\ell c_*\). The remaining conformal charge is therefore extensive, rather than a finite end correction. Both the local-\(E_8\) premise and the saturated-current branch are unavailable in this universal paired construction.

The exact commutants (7)–(9) still supply useful actual endpoint comparisons. To reach arbitrary targets through them, however, an additional operation must change the relevant module-weight gap or use the noncurrent coset sector. Merely increasing the length of these permutation-based chains cannot provide the missing factor or charge saturation. No general impossibility for other paired bases, and no proof or counterexample to universal Lin–Pei, is asserted.
