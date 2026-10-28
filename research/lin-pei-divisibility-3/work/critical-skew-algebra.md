# Symmetry boundary for the critical skew algebra

The complete magnetic OPE construction has a representation-theoretic restriction beyond the dimension obstruction for a single zero mode. Its canonical operations commute with every diagonal seed automorphism. Consequently a nondegenerate canonical skew operation requires even multiplicity on every orthogonal irreducible symmetry block. The actual moonshine seed gives an odd, seven-dimensional fixed block at \(n=1\), so no such canonical skew operation can be nondegenerate uniformly for all odd \(n\). This example does not settle the remaining range \(n\ge3\). The general symmetry criterion applies in that range, but its needed evenness has not been established.

The companion [Clifford calculation](magnetic-clifford-boundary.md) gives a different general obstruction: the actual magnetic grading has nonzero graded dimension, so an odd magnetic Clifford family cannot have a nonzero scalar norm without a surviving OPE defect. Neither result discards the complete nonzero-mode returns or their original Gram contractions. These are author derivations awaiting independent review; the universal divisibility remains unresolved.

## The actual source algebra

Retain the holomorphic orbifold and its marked sectors from [the dyadic source](dyadic-jacobi-source.md):

\[
B=U_{00}\oplus U_{02}\oplus U_{20}\oplus U_{22},
\qquad
E=(B^-)_{4n}=E_{02}\oplus E_{20}.
\tag{1}
\]

All forms below are the original normalized invariant symmetric form of \(B\). The original magnetic primary \(b\in U_{22}\), of odd weight \(h=3n\), retains the normalization \(b_{2h-1}b=\mathbf1\). In particular

\[
a_r=b_{h-1+r},\qquad a_r^\dagger=-a_{-r},
\qquad U_r=a_ra_{-r},\quad D_r=a_{-r}a_r.
\tag{2}
\]

The exact relation is

\[
U_r-D_r=
\sum_{j=0}^{2h-1}\binom{h-1+r}{j}o(b_jb).
\tag{3}
\]

Thus every intermediate space and every state in the magnetic self-OPE remains. The independent primary \(p\), the complete return \(\mathcal R_4\), and the actual mode projector \(\Pi\) are those constructed in [the preceding kernel calculation](dyadic-primary-kernel-operation.md). Its two skew operations are

\[
[o(b),o(p)],\qquad [\Pi,\mathcal R_4].
\tag{4}
\]

For \(V_1=0\), the \(\mathcal P_2\)-component of the weight-four magnetic collision remains exactly

\[
2^{-8}\mathcal C_{\mathcal P_2},\qquad
\mathcal C_{\mathcal P_2}
=\sum_a p_a^{(1)}(p^a)^{(3)}
+\sum_a p_a^{(2)}(p^a)^{(4)},
\tag{5}
\]

with the duals taken for the original seed form. No perfect lattice or arbitrary replacement pairing is introduced. If \(\mathcal P_2=0\), (5) is zero; the complete operation (3) is still defined.

The earlier order-four collision state also remains literal:

\[
\eta_{\mathrm{coll}}
=\frac{5\omega_B-2\Omega_{\mathrm{adj}}-\Omega_{\mathrm{opp}}}{64}.
\tag{5a}
\]

Here each \(\Omega_{jk}=\sum e_a^{(j)}(e^a)^{(k)}\) uses the original current form \(\kappa(x,y)\mathbf1=x_1y\), and the two sums run over adjacent and opposite sheet pairs. This is exactly the state called \(\eta\) in [the literal collision calculation](dyadic-jacobi-source.md#the-collision-state-is-explicit); the subscript here distinguishes it from the companion's magnetic grading involution. Every current coevaluation in (5a) is retained and automorphism-invariant.

Let \(\mathscr A_{\mathrm{can}}\) be the unital algebra of critical endomorphisms obtained from these operations and other diagonal-automorphism-invariant VOA tensors by finite actual mode words, full returned paths, invariant contractions, canonical grade or sector projections, and adjoints. Only words returning to \(E\) are included. This definition does not include an arbitrarily selected seed state that transforms nontrivially under an automorphism. It does include any further invariant magnetic primary and any invariant contraction of a covariant family of primaries.

The purpose of this restriction is precise: a canonical assignment of a single endomorphism to the unmarked seed VOA must commute with its automorphisms. An operation depending on an additional marked seed state is a different possibility and is not excluded below.

## The diagonal automorphism preserves the full magnetic OPE

Let \(G\le\operatorname{Aut}(V)\) be finite. Its diagonal action on \(V^{\otimes4}\) commutes with \(g=(1234)\). On the \(g^2=(13)(24)\)-twisted module, the permutation construction identifies the underlying vector space with \(V\otimes V\), and the action of \(s\in G\) is literally \(s\otimes s\). The permutation coordinate operator is a series in the seed Virasoro modes, so it commutes with \(s\). Consequently this is a genuine module action, fixes the bare twisted vacuum \(b\), and commutes with the marked lift of \(g\). These assertions use the literal operators and tensor construction in [Barron–Dong–Mason, Sections 2, 3 and 5](https://arxiv.org/html/math/9803118v1); their automorphism equivariance follows directly from those formulas.

This module action preserves the extension multiplication as well. View \(B\) as the order-two simple-current extension of \(A^{\langle g^2\rangle}\), where \(A=V^{\otimes4}\), by the integral part of its unique twisted module. The action already preserves the neutral products and the module products. The remaining magnetic–magnetic intertwiner lies in a one-dimensional fusion space. Conjugating it by \(s\) therefore multiplies it by one scalar. Since \(s\) fixes \(b\) and \(\mathbf1\), comparison of \(b_{2h-1}b=\mathbf1\) forces that scalar to be one. Composition is literal on both the neutral space and \(V\otimes V\), so no projective action is substituted here.

The resulting action on \(B\) preserves its normalized invariant form, the quantum involution, and \(E\). It fixes \(b\), \(p\), the sector and Virasoro projectors, and every original complete coevaluation such as (5). Hence

\[
\boxed{\mathscr A_{\mathrm{can}}\subseteq\operatorname{End}_G(E).}
\tag{6}
\]

This containment survives the complete Borcherds sum (3), all nonlinear returned products, and adjunction. It is not a statement about the size of a higher Zhu algebra or a replacement of the source by a freely chosen matrix algebra.

## The fixed-space obstruction

The averaging projector

\[
P_G=\frac1{|G|}\sum_{s\in G}s
\tag{7}
\]

is selfadjoint for the original form. Thus \(E^G\) is nondegenerate and \(E=E^G\oplus(E^G)^\perp\). Every element of \(\operatorname{End}_G(E)\) preserves both summands. If \(K^\dagger=-K\), its restriction to \(E^G\) is skew for a nondegenerate symmetric form, and therefore

\[
\boxed{
\dim E^G\text{ odd}
\quad\Longrightarrow\quad
\det K=0
\quad\text{for every }K\in\mathscr A_{\mathrm{can}},\ K^\dagger=-K.
}
\tag{8}
\]

This is an obstruction for each skew element, not a claim that the entire algebra has a common kernel. An algebra can move every individual vector while each of its skew elements remains singular on an odd orthogonal block. Consequently partial kernel repair and increasing generated rank do not prove nondegeneracy of one canonical alternating form.

More generally, let \(W\) be an orthogonal irreducible complex \(G\)-representation. Its isotypic component has the form \(W\otimes M_W\), and the original symmetric form is the tensor product of a symmetric form on \(W\) and a symmetric form on the multiplicity space \(M_W\). An equivariant skew map is \(I_W\otimes k_W\), with \(k_W\) skew on \(M_W\). Hence even multiplicity of every such \(W\) is necessary for a nondegenerate equivariant skew map. The trivial representation gives (8). Symplectic and non-self-dual representation types have different multiplicity forms and do not justify imposing this same condition on every irreducible indiscriminately.

## An actual critical odd block at central charge twenty-four

This section has the exact scope \(V=V^\natural\), \(n=1\), and \(G=\mathbb M\). It tests the proposed uniform canonical operation, not the Lin–Pei divisibility for a new family. That divisibility is already trivial here because \(V_1=0\).

Set \(H=V_2\). The required supplied representation data are

\[
H=\mathbf1\oplus X,\qquad
\dim X=196883,
\qquad X\text{ irreducible and orthogonal},
\tag{9}
\]

and

\[
\dim V_4^{\mathbb M}=2.
\tag{10}
\]

The identification of \(V_2\) with the Conway–Griess representation and the class-\(\mathcal S^{11}\) property are stated by [Matsuo, introduction and Definition 1.1](https://arxiv.org/html/math/0007169v1). The latter means that fixed vectors through degree eleven are exactly the vacuum Virasoro vectors; degree four has basis \(L_{-4}\mathbf1,L_{-2}^2\mathbf1\). The decomposition \(\mathbf1\oplus196883\) of the Conway representation is recorded in [Seysen, Section 2.1 and equation (2.0.1)](https://arxiv.org/html/2203.04223v3); the irreducibility is stated again in Section 5. Its original invariant symmetric form restricts nondegenerately to \(X\). Only these low-degree representation facts are used.

The actual cyclic eigenspaces give the following \(\mathbb M\)-module decomposition:

\[
\boxed{
E_{02}\cong V_4\oplus(H\otimes H)\oplus\operatorname{Sym}^2H,
\qquad
E_{20}\cong H.
}
\tag{11}
\]

Here is the coefficient-space derivation. Since \(V_1=0\), a weight-four state of \(V^{\otimes4}\) either has one weight-four entry or two weight-two entries. The one-entry orbit contributes one \(V_4\) to the \(g=-1\) eigenspace. The four adjacent two-entry positions form a free cyclic orbit and contribute \(H\otimes H\). The opposite positions form a two-position orbit; \(g^2\) exchanges the two entries, so the \(g=-1\) condition selects the symmetric square. In the twisted module, weight four is seed total weight two above its weight-three vacuum. The two possibilities are \(H\otimes\mathbf1\) and \(\mathbf1\otimes H\); the marked \(g=+1\) sector selects one diagonal or antidiagonal combination, in either case the literal \(\mathbb M\)-module \(H\).

Schur's lemma and the original symmetric form on \(X\) now give

\[
\dim H^{\mathbb M}=1,
\quad
\dim(H\otimes H)^{\mathbb M}=2,
\quad
\dim(\operatorname{Sym}^2H)^{\mathbb M}=2.
\]

Together with (10)–(11),

\[
\boxed{\dim E^{\mathbb M}=2+2+2+1=7.}
\tag{12}
\]

Therefore every skew operator in the complete invariant source algebra is singular on this actual critical space. The statement includes (4), arbitrary linear combinations and commutators of complete returns, and any further fully invariant OPE contraction. It does not assert that an arbitrary marked-primary operation is Monster-equivariant.

This disproves nondegeneracy of a canonical construction intended to work unchanged for every odd \(n\). It does not disprove a construction designed only for odd \(n\ge3\), which is the unresolved range of interest. No new example in that range is claimed here.

## An exact symmetry test at every odd charge

The necessary fixed-space parity can be expressed entirely through actual seed traces, without a new rank calculation. For \(s\in G\), put

\[
f_s(\tau)=\operatorname{Tr}_V(sq^{L_0-n}),
\quad D_s=\operatorname{Tr}_{V_n}s,
\quad A_k(s)=\operatorname{CT}f_s^k.
\tag{13}
\]

The electric \(g=-1\) projector is \((1-g+g^2-g^3)/4\). Its four traces are obtained by the actual permutation cycle decomposition, yielding

\[
\boxed{
\operatorname{Tr}_{E_{02}}s
=\frac{A_4(s)+A_2(s^2)-2D_{s^4}}4.
}
\tag{14}
\]

For example the \(g^2\) trace is \(f_{s^2}(2\tau)^2\), whose constant coefficient is \(A_2(s^2)\); the \(g\) and \(g^3\) traces have constant coefficient \(D_{s^4}\).

On the twisted seed bidegree \((r,t)\), the marked lift is

\[
g(a\otimes b)=(-1)^{n+r}b\otimes a.
\]

At the critical degree \(r+t=2n\), its square is one. In the trace of \((s\otimes s)g\), only \(r=t=n\) contributes, and its sign is \((-1)^{2n}=1\). Thus the actual positive projector gives

\[
\boxed{
\operatorname{Tr}_{E_{20}}s
=\frac{A_2(s)+D_{s^2}}2.
}
\tag{15}
\]

Combining the two projectors and averaging,

\[
\boxed{
\dim E^G=
\frac1{4|G|}\sum_{s\in G}
\left(A_4(s)+2A_2(s)+A_2(s^2)
+2D_{s^2}-2D_{s^4}\right).
}
\tag{16}
\]

Every term is an actual character coefficient; the displayed average is an ordinary nonnegative integer. Nondegeneracy of a canonical skew operator would require (16) to lie in \(2\mathbb Z\). Replacing the average by its inner product with an orthogonal irreducible character gives the stronger multiplicity condition above. Neither ordinary integrality of the character nor the OPE identities already obtained prove this evenness for odd \(n\ge3\). Formula (16) is a structural condition in that remaining range, not a proposed further family survey.

## Why the even return still carries the original bit

The companion [Clifford calculation](magnetic-clifford-boundary.md#the-even-commutator-boundary) identifies the actual magnetic space, with its original embedding and retained form, as

\[
E_{20}\cong
\bigoplus_{r=0}^{n-1}V_r\otimes V_{2n-r}
\ \oplus\ \operatorname{Sym}^2V_n.
\tag{17}
\]

Its off-critical part has dimension \(12\gamma\), where \(A_2(1)=D^2+24\gamma\). Thus

\[
\dim E_{20}\equiv\frac{D(D+1)}2\pmod2.
\tag{18}
\]

Under the already specified weaker genus-two premise, \(D=2d\), the electric block has even dimension and the magnetic block has parity \(d\). An invertible diagonal skew return would therefore prove exactly the missing condition \(4\mid D\). The complete returns can mix the summands of (17); it is not an invariant decomposition authorizing a cancellation of the off-critical part. A Pfaffian presentation alone gives no nonzero value on the remaining actual block.

This explains why the full OPE source is relevant but its formal skewness is insufficient. The new return in (4) genuinely reaches channels outside the earlier primary kernel, yet neither its full top contraction nor the top contraction of the algebra it generates has been shown nonzero. No source coefficient has been normalized after the fact to force such a value.

## Remaining structural premise

For arbitrary odd \(n\), a canonical skew construction must explain why its relevant symmetry blocks admit alternating nondegenerate forms, or introduce an actual additional source that pairs the obstructing blocks. The criterion (8) and its orthogonal-isotypic version apply with no assumption on \(V_1\) or \(\mathcal P_2\). In particular, setting \(\mathcal P_2=0\) does not remove this representation constraint, although the particular weight-four source (5) then vanishes.

An explicitly marked seed-primary family could produce non-equivariant individual operations while remaining equivariant as a family. Such a family is outside (8); its determinant or Pfaffian polynomial would need an actual OPE proof of nonvanishing. A finite complex with auxiliary representation spaces could also evade the direct fixed-block argument, but it would need a specified differential, duality, and cancellation of the residual representation class. Neither construction has been obtained here.

The present result is a precise boundary for canonical invariant source operations, combined with the companion's nonzero graded-trace obstruction to a scalar magnetic Clifford relation. It leaves the full retained OPE problem open for odd \(n\ge3\), including the current-free case \(\mathcal P_2=0\).
