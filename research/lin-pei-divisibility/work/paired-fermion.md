# Paired fermion criterion

This note continues the mixed framed problem after the [local-support reduction](local-support-reduction.md). The full [entry](../ENTRY.md), [problem](../input/problem.md), current status, and Markdown skill were read on 2026-09-29. It gives a sufficient condition for twelve-divisibility that allows zero intersection with every local module space. The general odd-charge mixed problem remains open.

## Result

Write

\[
U_8=V_{\sqrt2E_8}^{+},\qquad U_{16}=V_{\sqrt2D_{16}^{+}}^{+},
\qquad M+2N=3n>0.
\]

Let $V=\mathfrak V(L)$ be an actual holomorphic simple-current extension of $U_8^{\otimes M}\otimes U_{16}^{\otimes N}$, with maximal totally singular module space $L\subset\bigoplus_i A_i$. Denote by $\mathcal B_i\subset A_i$ the labels whose modules have lowest weight $1/2$. Each such module has a one-dimensional lowest space. There are 496 such labels for $U_8$ and 480 for $U_{16}$.

**Theorem.** Suppose there are three distinct blocks $i,j,k$ and labels $a_i\in\mathcal B_i$, $a_j\in\mathcal B_j$, $a_k\in\mathcal B_k$ such that

\[
e_i(a_i)+e_j(a_j)\in L,
\qquad e_j(a_j)+e_k(a_k)\in L.
\tag{1}
\]

Then $V$ contains an embedded affine $\mathfrak{sl}_2$ at level two. Consequently,

\[
\boxed{12\mid\dim V_n.}
\tag{2}
\]

Here $e_i$ means inclusion in the $i$th local summand. The third pair $e_i(a_i)+e_k(a_k)$ automatically belongs to $L$. We call these three sectors a matching-label triangle; equality of the two labels in the shared coordinate is part of the hypothesis. The theorem holds for all positive $n$, with arbitrary remaining blocks and arbitrary further gluing.

If (1) fails and $L\cap A_i=0$ for every $i$, the weight-one Lie algebra instead decomposes into mutually commuting ideals supported on block pairs. Moreover,

\[
\boxed{\dim V_1\le248M+240N=744n-256N.}
\tag{3}
\]

Thus every remaining odd-$n$ counterexample in this mixed family has both this ideal decomposition and this weight-one bound in every mixed presentation. These are necessary conditions, not a classification of the possible pair ideals or a proof when $V_1=0$.

## Local superextension

The actual module and extension framework is the one audited in [mixed-block-filtration.md](mixed-block-filtration.md). In particular, each label in $L$ occurs once, all nonvacuum local modules have lowest weight at least $1/2$, and each local vacuum algebra has weight-one space zero.

For either type of block, every $\mathcal B_i$ label is conjugate under an actual automorphism of $U_i$ to a module $V_{K_0+\lambda}^{+}$ with

\[
\lambda\in K_0^*,\qquad 2\lambda\in K_0,\qquad (\lambda,\lambda)=1.
\tag{4}
\]

For $U_8$, use $K_0=\sqrt2E_8$ and $\lambda=r/\sqrt2$ for a root $r$ of $E_8$. The full orthogonal group acts on its module space, transitively on the nonsingular labels. For $U_{16}$, use $K_0=\sqrt2D_{16}^{+}$ and $\lambda=(\alpha_1+\alpha_2)/2$, where $(\alpha_s,\alpha_t)=2\delta_{st}$. The 480 half-weight labels form a single automorphism orbit. These assertions, including the one-dimensional ground spaces, are [Lam–Shimakura, Lemmas 3.3 and 3.6 and Table 3](https://arxiv.org/html/1010.5303).

The lattice $K=K_0+\mathbb Z\lambda$ is integral and odd, and its even sublattice is exactly $K_0$. Its lattice-plus vertex operator superalgebra has decomposition

\[
\mathcal S=V_K^+=V_{K_0}^+\oplus V_{K_0+\lambda}^+.
\tag{5}
\]

The summands are its even and odd parts. This is the explicit odd-lattice-plus construction in [Shimakura, Section 6](https://eprints.lib.hokudai.ac.jp/repo/huscap/all/5783/MZ252-4.pdf); it does not require assuming a superextension for a formal module label. Conjugating the $U_i$ action transports (5) to the prescribed label $a_i$.

Let $\psi$ span the odd lowest space. Its vacuum contraction is nonzero: in the lattice realization it is a nonzero linear combination of $e^\lambda$ and $e^{-\lambda}$, and their two cross-contractions agree and are nonzero. After rescaling over $\mathbb C$,

\[
\psi(z)\psi(w)\sim\frac1{z-w}.
\tag{6}
\]

No other singular coefficient is possible by weight. Its modes therefore satisfy the free-fermion Clifford relation. The simple Clifford Fock representation embeds, so $\psi$ generates an actual rank-one free-fermion subalgebra. The mode convention and Fock construction are recorded in [Tuite–Zuevsky, Section 3.3, equations (36)–(37)](https://arxiv.org/html/1007.5203). This small free-fermion algebra need not have the same conformal vector as the entire local block.

## Triangle current

Use (5) separately for the three labels in (1). The even part of the super tensor product $\mathcal S_i\otimes\mathcal S_j\otimes\mathcal S_k$ has precisely the four sectors indexed by

\[
T=\{0,\ e_i(a_i)+e_j(a_j),\ e_j(a_j)+e_k(a_k),\ e_i(a_i)+e_k(a_k)\}.
\tag{7}
\]

Tensor it with the other vacuum blocks. It is an actual ordinary VOA structure on the same base-module sum as the subextension $\mathfrak V(T)\subset V$. The structures agree up to a grading-preserving isomorphism by the one-dimensional intertwiner uniqueness theorem [Carnahan, Theorem 2.2.13(4)](https://arxiv.org/html/1408.5215). In this finite simple-current setting, products between sectors are nonzero and the theorem applies to both structures. Thus the following currents and their OPE coefficients occur inside the actual $V$, rather than only in a formal quadratic-space model.

Order the fermions as $\psi_1,\psi_2,\psi_3$ and put

\[
A=:\!\psi_1\psi_2\!:\,,\qquad
B=:\!\psi_2\psi_3\!:\,,\qquad
C=:\!\psi_1\psi_3\!:\,.
\]

They are weight-one states in three different sectors. Wick contraction using (6) gives

\[
[A,B]=C,\qquad [A,C]=-B,\qquad [B,C]=A,
\qquad \mathcal B(A,A)=\mathcal B(B,B)=\mathcal B(C,C)=-1,
\tag{8}
\]

with all cross-pairings zero, where $[u,v]=u_0v$ and $\mathcal B(u,v)\mathbf1=u_1v$. Consequently

\[
H=2\mathrm i A,\qquad E=B+\mathrm i C,\qquad F=-B+\mathrm i C
\]

satisfy

\[
[H,E]=2E,\quad[H,F]=-2F,\quad[E,F]=H,
\qquad\mathcal B(H,H)=4,\quad\mathcal B(E,F)=2.
\tag{9}
\]

The coroot pairing is therefore $2k=4$, so the embedded affine algebra has level $k=2$. No assertion that this $\mathfrak{sl}_2$ is an ideal of the full $V_1$ is used.

For completeness, let $d=\dim V_n$ and $S_n\in\mathbb Z$ be the earlier-coefficient sum in the [current trace identity](voa-route.md). The invariant symmetric form makes $V_n$ an orthogonal finite-dimensional representation of this embedded $\mathfrak{sl}_2$, so $\operatorname{Tr}_{V_n}H_0^2\in4\mathbb Z$. The trace identity and (9) give

\[
\operatorname{Tr}_{V_n}H_0^2
=4\left(\frac d{12}-2S_n\right).
\tag{10}
\]

Dividing by four proves $d/12\in\mathbb Z$, establishing (2).

## Pair ideal

Now assume $L\cap A_i=0$ for all $i$. Every weight-one sector has exactly two nonvacuum coordinates, both in their respective $\mathcal B_i$, and has one-dimensional ground space. Indeed, a single nonvacuum coordinate is excluded by the assumption, three nonvacuum coordinates have lowest weight at least $3/2$, and the local vacuum algebras have no weight-one states.

For $i<j$, let $W_{ij}$ be the span of these ground lines supported on $\{i,j\}$. Then

\[
V_1=\bigoplus_{i<j}W_{ij}.
\tag{11}
\]

Fusion addition of labels grades the Lie bracket. If two pairs are disjoint, the resulting sector has at least four nonvacuum coordinates and cannot contribute to weight one. If they share one coordinate with unequal labels, their sum has three nonzero coordinates and again cannot contribute. If they share an equal label, their two sectors give (1). Hence, in the absence of a matching-label triangle, distinct $W_{ij}$ commute.

Within a fixed $W_{ij}$, the bracket remains supported on those two blocks. Cancellation in exactly one coordinate would give a forbidden nonzero local label in $L$. Cancellation in both gives the vacuum sector, whose weight-one space is zero. Thus each $W_{ij}$ is closed under the bracket and is an ideal in (11).

Consider the graph with labeled vertices $(i,a)$ for $a\in\mathcal B_i$, and an edge for each weight-one pair sector in $L$. A vertex cannot have two different partners in the same block, because the sum of their sectors would be a nonzero local vector. Two partners in different blocks would produce (1). Therefore this graph is a matching. Every edge contributes exactly one dimension to $V_1$, and it uses two different vertices. Counting the $496M+480N$ available vertices proves (3).

## Compatibility with full projection

The triangle condition is compatible with the previously necessary full-projection condition. Here is an exact construction that also gives an example at the first remaining odd charge, $n=3$, with $(M,N)=(1,4)$.

In three hyperbolic planes, choose singular basis vectors $e_t,f_t$ with $b(e_t,f_t)=1$, and set $y_t=e_t+f_t$. The subspace

\[
T_H=\langle(y_1,y_2,0),\ (y_1,0,y_3),\ (e_1,e_2,e_3)\rangle
\subset H_1\oplus H_2\oplus H_3
\tag{12}
\]

is three-dimensional and totally singular, has zero intersection with every local plane, and projects onto each plane. In each of three selected blocks one may prescribe any nonsingular half-weight label as $y_1$, $y_2$, or $y_3$: a nonsingular vector in a plus-type quadratic space of dimension at least four belongs to a hyperbolic plane, whose orthogonal complement is again plus type.

For $A_8\oplus A_{16}^{\oplus4}$, decompose the first three blocks into five, nine, and nine hyperbolic planes. Use (12) on five triples of planes, choosing the first $y_t$ to be half-weight labels. Pair the four remaining planes of the first two $A_{16}$ blocks by the diagonal graph of an isometry. Pair the last two entire $A_{16}$ spaces in the same way. The resulting subspace is maximal totally singular of dimension

\[
15+8+18=41=5+4\cdot9.
\]

It has zero local intersection and full projection onto each of the five local spaces, while containing the required triangle. The actual extension theorem therefore realizes it as a strongly rational holomorphic charge-72 VOA satisfying (2). This construction establishes compatibility of the hypotheses; it is not offered as a new classification or as an example outside every previously proved family.

## Verification and boundary

The companion [paired_fermion_check.py](paired_fermion_check.py) independently checks (8)–(9) using exact Clifford creation and annihilation matrices on the eight-dimensional three-mode exterior space. The pairing is computed by contracting the actual two-creation current states against two-annihilation modes; it is not inferred from an assumed affine level. The program also checks maximal singularity, zero local intersections, full local projections, and the triangle in the explicit charge-72 construction.

The independent reviewer `/root/literature/normal_form_check` passed the complete note and companion program after reopening the primary sources. The review checked the actual odd-lattice-plus superextension, extension uniqueness, OPE signs and level normalization, the embedded-$\mathfrak{sl}_2$ trace argument without an ideal assumption, the pair-ideal and matching conclusions, and the charge-72 construction with prescribed actual half-weight labels. The research lead separately read the complete proof and ran the check. The author, reviewer, and research lead each ran

```sh
uv run research/lin-pei-divisibility/work/paired_fermion_check.py
```

Both checks passed. The structural theorem does not identify the levels of the possible simple ideals inside an individual $W_{ij}$. It therefore leaves open the triangle-free, full-projection case, including current-free extensions. No sampling result or finite-dimensional current calculation is being substituted for that missing global divisibility argument.
