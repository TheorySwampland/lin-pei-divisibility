# A trace obstruction to a fixed Ising frame in the real sixteen-dimensional family

**The actual Pauli quotient action has no pointwise fixed Ising frame in the seed, for any $n\ge1$.** This holds for every Spin-character choice inducing the prescribed orthogonal action. The obstruction uses the actual weight-two space and the irreducible sixteen-dimensional fermion ground representation; it does not assume a classification of frames or an unavailable $E_8$ block embedding.

There is also a precise extension criterion: if an actual orbifold extension adds no weight-two states to the fixed-point VOA, that extension is unframed. The independently established twisted-sector minimum applies this criterion to any actual magnetic extension for even $n\ge4$. The low parameter $n=2$ cannot be settled by this criterion alone because twisted sectors can contribute in weight two. Extension existence belongs to the separate physical gate.

## Seed and actual restriction

Let

\[
G=2_+^{1+8},\qquad |G|=512,
\qquad t=-I_{16},\qquad A=G/\langle t\rangle\cong C_2^8,
\]

and let $R=(\mathbb R^2)^{\otimes4}$ be the real Pauli representation. Use $k=3n$ copies, with total fermion dimension $N=16k=48n$. The seed is

\[
V=V_{D_{24n}^+}
=F^{\mathrm{even}}\oplus S^+,
\qquad F=\operatorname{Fer}(N).
\tag{1}
\]

The [Spin and parity gate](modular-extraspecial-sixteen-spin-parity-gate-2026-10-06.md) constructs the actual positive-volume lift of $kR$. Under the standard current action on (1), this gives the quotient action on the positive GSO seed. On $F^{\mathrm{even}}$ it is exactly the action induced by the real matrices $R(g)^{\oplus k}$. A central Spin-character change is trivial on this even fermion algebra, so it does not change the restriction used below.

The spinor coset in $D_{24n}^+$ has minimum squared norm $(24n)/4=6n$ and hence minimum conformal weight $3n$. For every positive $n$ this is greater than two. Consequently

\[
\boxed{V_2=(F^{\mathrm{even}})_2.}
\tag{2}
\]

All possible seed frame vectors therefore lie in the even fermion algebra. This statement uses the full seed glue, not just a chosen collection of affine blocks.

The odd fermion module has ground space

\[
H=F_{1/2}\cong R_{\mathbb C}^{\oplus k},
\qquad \dim_{\mathbb C}H=N.
\tag{3}
\]

The ground space $H$ is a genuine $G$-module; it is not asserted to be an $A$-module or a module for the full spinor extension $V$. The odd fermion space $F^{\mathrm{odd}}$ is the module over $F^{\mathrm{even}}$, with ground space $H$. The proof uses the induced zero-mode, or Zhu-algebra, action on this ground space, rather than treating $H$ as a full VOA module.

## A fermion trace identity

Normalize fermion modes by

\[
\{\psi_i(r),\psi_j(s)\}=\delta_{ij}\delta_{r,-s}.
\]

Put

\[
b_{ij}=\psi_i(-\tfrac32)\psi_j(-\tfrac12)\mathbf1,
\qquad
\omega=\frac12\sum_{i=1}^N b_{ii}.
\]

The complete even weight-two space has the vector-space decomposition

\[
(F^{\mathrm{even}})_2
=\operatorname{span}\{b_{ij}:1\le i,j\le N\}
\oplus
\operatorname{span}\{\psi_i(-\tfrac12)\psi_j(-\tfrac12)
\psi_l(-\tfrac12)\psi_m(-\tfrac12)\mathbf1:i<j<l<m\}.
\tag{4}
\]

For every $u$ in (4), the following exact identity holds, identifying the weight-zero space with $\mathbb C\mathbf1$:

\[
\boxed{\operatorname{Tr}_{H}(u_1)\,\mathbf1=2\,\omega_3u.}
\tag{5}
\]

It can be checked on the displayed basis. On the vector $\psi_a(-1/2)\mathbf1\in H$, the zero mode $(b_{ij})_1$ sends it to $\delta_{ia}\psi_j(-1/2)\mathbf1$. Thus its trace is $\delta_{ij}$. The Virasoro action gives $\omega_3b_{ij}=(\delta_{ij}/2)\mathbf1$. On a quartic monomial with four distinct fermion indices, both quantities vanish: its field has at most a simple contraction pole with a single fermion, so its mode of index one vanishes on $H$; applying $L(2)=\omega_3$ likewise leaves no scalar contraction because the four indices are distinct. This proves (5) on all of (4), including the derivative part. No quasiprimary assumption is needed for the identity itself.

For consistency, a coordinate Ising vector is $e_i=b_{ii}/2$. It has trace $1/2$ on the one-fermion space and central charge $1/2$. The normalization agrees with the one-fermion construction in [Feingold--Ries--Weiner, §2, Theorem 1 and the following page](https://arxiv.org/pdf/hep-th/9501114#page=5), after changing their norm-two fermion to a unit fermion.

## The Ising spectrum on the ground space

Let $e\in(F^{\mathrm{even}})_2$ be any member of a full Ising frame whose sum is the ambient conformal vector $\omega$. Orthogonality of the other members gives

\[
\omega_3e=e_3e=\frac14\mathbf1.
\]

The same conformal-sum and commuting-factor property gives the ambient quasiprimary identity $L(1)e=\omega_2e=e_2e=0$. These conclusions are being used only for members of a full frame with conformal sum $\omega$.

Equation (5) consequently implies

\[
\boxed{\operatorname{Tr}_{H}(e_1)=\frac12.}
\tag{6}
\]

The operator $e_1$ is semisimple on $H$, and its only possible eigenvalues are

\[
0,\qquad\frac12,\qquad\frac1{16}.
\tag{7}
\]

Here is the module justification. The subVOA generated by $e$ is the actual simple Ising VOA $L(1/2,0)$ inside $F^{\mathrm{even}}$. Restrict its action on $F^{\mathrm{odd}}$, graded as

\[
F^{\mathrm{odd}}=\bigoplus_{m\ge0}F_{m+1/2}.
\]

This is an admissible Ising module: the ambient degrees of the states generated by $e$ agree with their Virasoro degrees, and their modes have the required degree shifts. Its degree-zero space is $H$. In particular, all positive $e$-Virasoro modes annihilate $H$ because they would produce negative ambient weight.

The Ising VOA is rational and has exactly the three irreducible modules of highest weights in (7), with one-dimensional highest-weight spaces; these facts are recalled in [Lam--Yamauchi, §3.1](https://arxiv.org/pdf/math/0605176#page=12). Its semisimple Zhu algebra is therefore

\[
A(L(1/2,0))\cong
\mathbb C[x]\big/\bigl(x(x-\tfrac12)(x-\tfrac1{16})\bigr),
\]

where $x$ acts on $H$ as $e_1$. This proves (7) and semisimplicity. Thus the argument does not presume that the odd fermion module extends over the full GSO seed, or that the Ising conformal grading equals the ambient grading on all its states.

## Irreducibility forces the contradiction

The complexified Pauli representation $R_{\mathbb C}$ is absolutely irreducible of dimension sixteen. For example, the $256$ matrices

\[
P(x,z)=\prod_{i=1}^4X_i^{x_i}Z_i^{z_i},
\qquad (x,z)\in\mathbb F_2^4\oplus\mathbb F_2^4,
\]

are linearly independent and form a basis of $\operatorname{End}_{\mathbb C}(R_{\mathbb C})$. Indeed $P(x,z)$ has zero trace for $(x,z)\ne0$, and the trace pairing makes distinct matrices in this displayed set orthogonal up to a nonzero sign. Hence their commutant is the scalars.

Suppose now that $e$ is fixed by the actual quotient action on the seed. By (2), it belongs to $F^{\mathrm{even}}$, where the quotient action is the natural $G$ action. Equivariance of fermion vertex operators gives

\[
g e_1 g^{-1}=(ge)_1=e_1
\quad\text{on }H.
\tag{8}
\]

Each eigenspace in (7) is therefore a $G$-submodule of (3). Since (3) is isotypic with irreducible constituent of dimension sixteen, the three eigenspace dimensions are multiples of sixteen. Write the multiplicities of eigenvalues $1/2$ and $1/16$ as $16a$ and $16b$. Then

\[
\operatorname{Tr}_{H}(e_1)
=\frac12(16a)+\frac1{16}(16b)
=8a+b\in\mathbb Z,
\tag{9}
\]

contradicting (6).

Thus **no member of a full seed Ising frame can be fixed by $A$**. In particular, the actual action has no pointwise fixed full frame, and $V^A$ contains no full Ising frame with conformal vector $\omega_V$. The conclusion applies to all Spin-character choices because their even fermion restrictions coincide.

The argument has the expected dimension-eight boundary: an eight-dimensional irreducible eigenspace of eigenvalue $1/16$ contributes $8/16=1/2$, so it permits the frozen triality frame in the real-eight family. There is no contradiction with that construction.

## Why a block $E_8$ replacement does not enter

In the given sixteen-fermion decomposition the affine block algebra is $V_{D_8}^{\otimes k}$, with $k=3n\ge3$. Write the four discriminant labels of $D_8$ as $0,v,s,c=s+v$. Relative to these blocks, the seed glue consists of

\[
\left\{(\beta_1v,\ldots,\beta_kv):\sum_i\beta_i=0\right\}
\quad\cup\quad
\left\{(s+\beta_1v,\ldots,s+\beta_kv):\sum_i\beta_i=0\right\}.
\tag{10}
\]

Here $\beta_i\in\mathbb F_2$. The first family is the integer $D_{8k}$ sector, and the second is its positive spinor coset. There is no glue word $(s,0,\ldots,0)$ or $(c,0,\ldots,0)$. Thus the individual extension $V_{D_8^+}=V_{E_8}$ in one block is not a subVOA supplied by the actual seed lattice glue. The spinor words in (10) occupy every block and begin at weight $k=3n$.

More generally, a partial GSO extension supported only on a proper subset of the stated blocks is not supplied by this glue. The trace obstruction is stronger than this observation: it rules out every pointwise fixed frame in the actual seed, including one obtained through a different grouping or an unknown construction. It does not require a classification of all conformal subalgebras.

## Consequence for an actual extension

Put $U=V^A$. Let $W$ be an actual conformal extension of $U$ satisfying

\[
W_2=U_2.
\tag{11}
\]

If $W$ had a full Ising frame, every frame vector would belong to $U_2\subset V_2$ by (11). Its vertex-operator products are those in $U$ and then in $V$, and its conformal sum is $\omega_U=\omega_V$. It would therefore be a pointwise fixed seed frame, which was just ruled out. Hence

\[
\boxed{W_2=U_2\ \Longrightarrow\ W\text{ is unframed}.}
\tag{12}
\]

For a magnetic orbifold extension consisting of $U$ and nontrivial twisted-sector constituents, (11) follows if every added nontrivial twisted summand has conformal minimum greater than two. The separate [actual Spin and current gate, equations (10)–(11)](clifford-extraspecial-sixteen-spin-current-gate-2026-10-06.md) proves exact canonical minima $3n/4$ on anisotropic labels and $3n/2$ on nonzero singular labels. Thus every added summand has minimum at least $3n/4$, and **every such actual magnetic extension is unframed for even $n\ge4$**. This conclusion holds for every choice of its multiplication phases because those phases cannot lower the twisted-sector minima. This note does not establish extension existence. At $n=2$, the same lower bound is only $3/2$, so twisted weight-two states can occur and (11) cannot be inferred. The framing of an actual $n=2$ extension remains outside this obstruction.

The structural conclusion is therefore a negative gate for inherited frames, with the precise extension criterion (12) and its even-$n\ge4$ application to actual magnetic extensions. It gives no sigma comparison and no new divisibility result.

## Review

The author, supervising reader, and independent topological reader have each read the complete saved proof and returned **PASS**, including the actual even-fermion restriction, trace identity, admissible-module argument, Ising spectrum, sixteen-divisibility contradiction, glue, and extension criterion. The [independent review](modular-extraspecial-sixteen-fixed-frame-review-2026-10-06.md) also checks the final full-frame-only $L(1)e=0$ clarification and the magnetic extension scope with no added nonvacuum electric constituents.
