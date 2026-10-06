# Eight-dimensional extraspecial physical gate

For every positive even $n$, the canonical action of $A=C_2^6$ on $V=V_{D_{24n}^+}$ has an actual strongly rational holomorphic magnetic extension for every coherent trivialization of its zero anomaly. All these extensions have weight-one algebra $D_{3n}$ at level $8$. Every ordered pair in $A$ with anticommuting extraspecial lifts has zero actual twisted trace, for every scalar normalization of its centralizer intertwiner.

This note continues the frozen [first gate](../work/extraspecial-eight-first-gate.md). It uses that theorem's canonical action, its full anomaly vanishing, and its exact twisted minima. It makes no spectral comparison and computes no trace for independent pairs with commuting lifts.

## Setup

Let $R=(\mathbb R^2)^{\otimes3}$ be the real Pauli representation of $G=2_+^{1+6}$, with central element $t=-I_R$. Its quotient $A=G/\langle t\rangle$ has quadratic form and polarization

\[
q(x,z)=x\cdot z,
\qquad B((x,z),(x',z'))=x\cdot z'+z\cdot x'.
\]

For chosen matrix lifts $T_v$, one has $T_v^2=t^{q(v)}$ and $[T_v,T_w]=t^{B(v,w)}$. Put

\[
N=24n,\qquad r=12n,\qquad L=D_N^+,
\qquad V=V_L,
\qquad U=V^A.
\]

The canonical Spin lift is the special-unitary lift of $(R\otimes\mathbb C)^{\oplus3n}$; its underlying real representation is $6nR$. The positive volume image of $t$ acts trivially on the positive GSO extension $V$. Consequently the canonical action is an actual faithful action of $A$ on the whole VOA. Throughout this note $n\ge2$ is even, so its full anomaly in $H^3(A,\mathbb C^\times)$ is zero by the first gate.

The actual nonidentity twisted minima established there are

\[
\rho_v=
\begin{cases}
3n/4,&q(v)=1,\\
3n/2,&q(v)=0,\ v\ne0.
\end{cases}
\tag{1}
\]

In particular every nonidentity twisted module starts at conformal weight at least $3/2$.

## Actual holomorphic extension

Choose one coherent trivialization of the zero anomaly. The primary-source framework is the frozen [actual quaternion extension proof](modular-quaternion-actual-extension-source-gate-2026-10-06.md); none of the theorems used there restricts the elementary abelian group to rank two. The hypotheses for the present rank-six action are as follows.

The seed is a positive-definite even unimodular lattice VOA, and $A$ is finite solvable. [Carnahan–Miyamoto, Corollary 5.25](https://arxiv.org/html/1603.05645v4#S5.SS5) implies that $U$ is simple, regular, self-contragredient, and nonnegatively graded. Its weight-zero space is the inherited vacuum line. Their regularity result and Lemma 3.5 supply rationality and $C_2$-cofiniteness, so $U$ is strongly rational.

[Gannon–Riesen, Theorem 3.1 and the following restriction formula](https://arxiv.org/html/2410.00809v1#S3.SS1) identify its braided module category with $\mathcal Z(\operatorname{Vec}_A)$ after the chosen anomaly trivialization. Thus the $4096$ simple modules are invertible and labelled

\[
M_{(v,\chi)},\qquad v\in A,\quad\chi\in\widehat A.
\]

Each occurs once in the restriction of the unique actual $v$-twisted $V$-module. Every nonvacuum simple $U$-module has strictly positive conformal weight: the nontrivial untwisted constituents omit the unique vacuum and therefore start at weight at least one; all other constituents inherit (1).

This positivity is needed to identify the braided self-exchange scalar with the actual conformal twist. The proof of [van Ekeren–Möller–Scheithauer, Theorem 4.1](https://arxiv.org/html/1507.08142#S4) gives precisely that identification for this positive simple-current VOA. In the untwisted double the self-exchange of $(v,\chi)$ is $\chi(v)$. Therefore

\[
e^{2\pi i\rho(M_{(v,\chi)})}=\chi(v).
\tag{2}
\]

The magnetic subgroup

\[
H_{\mathrm{mag}}=\{(v,1):v\in A\}
\]

is consequently isotropic for the actual conformal-weight quadratic form. Its orthogonal complement is itself: monodromy of $(v,\chi)$ with $(w,1)$ is $\chi(w)$, which is trivial for every $w$ exactly when $\chi=1$.

Theorem 4.2 of the same source now constructs an actual strongly rational holomorphic VOA $\mathcal W$, with inherited conformal vector and central charge $24n$, satisfying

\[
\mathcal W\big|_U=\bigoplus_{v\in A}M_{(v,1)}.
\tag{3}
\]

This is a vertex-algebra existence statement, before any character average is considered.

## Discrete torsion

Coherent trivializations of a fixed zero associator form a torsor under

\[
H^2(A,U(1))\cong\operatorname{Hom}(\Lambda^2A,U(1))
\cong(C_2)^{15}.
\tag{4}
\]

For this elementary abelian group the isomorphism sends a cocycle $c$ to its alternating commutator bicharacter

\[
b_c(v,w)=\frac{c(v,w)}{c(w,v)}.
\]

For example, a triangular cocycle realizes every alternating $6\times6$ binary matrix. The kernel consists of symmetric cocycles, which are coboundaries because $U(1)$ is divisible. Thus (4) accounts for all choices.

Relative to one fixed reference labelling of $\mathcal Z(\operatorname{Vec}_A)$, changing the trivialization replaces the magnetic subgroup by

\[
H_c=\{(v,b_c(v,-)):v\in A\}.
\tag{5}
\]

It remains isotropic because $b_c(v,v)=1$, and it is its own orthogonal complement because it is an isotropic subgroup of order $64$ in the nondegenerate group of order $4096$. Applying the same extension theorem gives an actual strongly rational holomorphic extension $\mathcal W_c$ for every one of the $2^{15}$ cohomology choices. All contain the same fixed-point VOA $U$. This statement does not claim that their resulting VOAs are pairwise nonisomorphic, or that their characters agree.

## Exact chart for an anticommuting pair

Fix $v,w\in A$ with $B(v,w)=1$. In the complex representation $(R\otimes\mathbb C)^{\oplus3n}$ put $P=T_v$ and $Q=T_w$. Their actual matrices anticommute. Each of the two eigenspaces of $P$ has dimension $r$; $Q$ exchanges them. Set

\[
\lambda=\begin{cases}i,&q(v)=1,\\1,&q(v)=0,\end{cases}
\qquad \epsilon=(-1)^{q(w)}.
\]

Choose an orthonormal basis $f_j$ in the $+\lambda$ eigenspace and put $g_j=Qf_j$. On each pair $(f_j,g_j)$ the exact matrices are

\[
P=\begin{pmatrix}\lambda&0\\0&-\lambda\end{pmatrix},
\qquad Q=\begin{pmatrix}0&\epsilon\\1&0\end{pmatrix}.
\tag{6}
\]

A scalar change makes this unitary basis change special unitary without changing (6), so it conjugates the canonical Spin action exactly. For $\lambda=i$ the determinant-one torus path has opposite angles in each pair. For $\lambda=1$ the positive half-turn chart has determinant correction of winding $r/2=6n$, which is even and introduces no Spin sign. Consequently the actual bosonic action of $v$ in this chart is the inner shift by

\[
u=\begin{cases}
a=\tfrac14(1,-1)^r,&q(v)=1,\\
b=(0,\tfrac12)^r,&q(v)=0.
\end{cases}
\tag{7}
\]

These are the canonical branches on the full positive GSO lattice. The value of $q(w)$ only changes the signed off-diagonal matrix entries in (6), which must be retained in the charged-state coefficients below.

Let $\sigma$ swap the two coordinates of every pair. The actual insertion $H=q_0(w)$ acts on the Cartan currents by $\sigma$, and $H^2=1$ on $V$ because $Q^2$ is either $1$ or $t$. With a normalized bimultiplicative lattice cocycle $\varepsilon_L$, write its actual charged-state coefficients as

\[
H e^\mu=\eta_H(\mu)e^{\sigma\mu}.
\tag{8}
\]

No coefficient $\eta_H$ is replaced by $1$. It includes the signed matrix action, the lattice cocycle lift, and the actual Spin branch.

## Actual centralizer intertwiner

The Li realization of the unique irreducible $v$-twisted module is

\[
M_u=\bigoplus_{\mu\in L}\mathcal F_{\mu+u},
\qquad L_0=\frac{\|\mu+u\|^2}{2}
+\text{nonnegative integer oscillator degree}.
\tag{9}
\]

This is the same actual construction as in the frozen first gate and [Lam–Shimakura, Proposition 3.1 and equation (3.2)](https://arxiv.org/html/1501.05094#S3.SS1). The positive-shift convention initially labels the inverse twist; here the bosonic action is an involution and $2u\in L$, so it is the required twisted module.

Put $d=\sigma u-u$. The two cases in (7) give

\[
d=-2a\quad\text{or}\quad d=2a.
\tag{10}
\]

Both are in the spinor coset of $L$, because $r=12n$ is even, and $\sigma d=-d$. Naturality of Li twisting gives $H:M_u\to M_{\sigma u}$, covering the actual insertion. The identity-covering isomorphism back to $M_u$ is

\[
T_d:M_{\sigma u}\longrightarrow M_u,
\qquad T_de^\mu=\varepsilon_L(\mu,d)e^{\mu+d},
\]

with unchanged creation operators. It preserves physical charge because $\mu+\sigma u=\mu+d+u$. Covariance on the lattice fields follows from the exact bimultiplicative identity

\[
\varepsilon_L(\nu,\mu)\varepsilon_L(\mu+\nu,d)
=\varepsilon_L(\mu,d)\varepsilon_L(\nu,\mu+d).
\]

Thus an actual centralizer intertwiner is

\[
\mathcal H=T_dH,
\qquad
\mathcal H e^\mu
=\eta_H(\mu)\varepsilon_L(\sigma\mu,d)
e^{\sigma\mu+d}.
\tag{11}
\]

It implements covariance with $H$ on all vertex operators and sends physical charge $p=\mu+u$ to $\sigma p$. The scalar square is retained:

\[
\mathcal H^2=\kappa I,
\qquad
\kappa=\eta_H(d)\varepsilon_L(-d,d).
\tag{12}
\]

Indeed $H^2=1$ gives $\eta_H(\mu)\eta_H(\sigma\mu)=1$, and compatibility of (8) with the lattice product gives

\[
\eta_H(x+y)
=\eta_H(x)\eta_H(y)
\frac{\varepsilon_L(\sigma x,\sigma y)}{\varepsilon_L(x,y)}.
\]

Substitution in the square of (11) cancels every $\mu$-dependent factor and gives (12). Irreducibility makes every other intertwiner for this actual insertion a nonzero scalar multiple of (11). A coherent global trivialization chooses one such scalar; it is not necessary to guess it for the following vanishing.

## Vanishing twisted trace

Every $\mu\in L$ has integral coordinate differences $\mu_{2j-1}-\mu_{2j}$. In (9), the physical differences are

\[
p_{2j-1}-p_{2j}
=\mu_{2j-1}-\mu_{2j}
+\begin{cases}\tfrac12,&q(v)=1,\\-\tfrac12,&q(v)=0.\end{cases}
\tag{13}
\]

They are half-integral, so no physical charge is fixed by $\sigma$. At a fixed conformal weight there are finitely many charge blocks, by positivity of the lattice, and each oscillator piece is finite-dimensional. Equation (11) maps every block to a distinct block. Its oscillator action and all cocycle phases therefore have zero trace on each conformal-weight space. Consequently

\[
\boxed{
\operatorname{Tr}_{M_v}\!\left(
\zeta\mathcal H_w\,z^{L_0-n}\right)=0
\quad\text{whenever }B(v,w)=1,
\quad\zeta\in\mathbb C^\times.}
\tag{14}
\]

The same vanishing holds after restriction to integral conformal weights. This covers both possible source values $q(v)$ and both insertion values $q(w)$, hence all ordered pairs with anticommuting lifts. Since every nonzero $v$ has $32$ partners with $B(v,w)=1$, there are $63\cdot32=2016$ such ordered pairs. Every globally normalized centralizer operator, including every discrete-torsion modification, is covered by the arbitrary scalar in (14).

## Weight-one algebra and level

The real Pauli representation is absolutely irreducible in the explicit sense

\[
\operatorname{End}_G(R)=\mathbb R I_R.
\tag{15}
\]

For a direct proof, a real matrix commuting with all $Z_i$ is diagonal in their joint computational basis. Commuting also with all $X_i$, which act transitively on that basis, forces every diagonal entry to be equal. The same argument after complexification gives complex scalar commutant.

Write the real fermion space as $R\otimes E$, where $E=\mathbb R^{6n}$ is the multiplicity space. The GSO spinor sector starts at weight $N/8=3n>1$, so

\[
V_1=\mathfrak{so}(R\otimes E)_{\mathbb C},
\]

with the usual free-fermion affine level $1$. The fixed-current algebra is the skew-adjoint part of its commutant. Equation (15) gives

\[
U_1=(V_1)^A=(V_1)^G
=I_R\otimes\mathfrak{so}(E)_{\mathbb C}
\cong\mathfrak{so}(6n,\mathbb C).
\tag{16}
\]

The equality of $A$ and $G$ invariants holds because their actions on the current algebra agree and $t$ acts there trivially. No additional central current remains.

Use the invariant forms normalized so that long roots have squared length two. For the orthogonal algebra this is the half-trace in its defining representation. Hence the embedding $X\mapsto I_R\otimes X$ has index

\[
\frac{\tfrac12\operatorname{tr}_{R\otimes E}
((I_R\otimes X)(I_R\otimes Y))}
{\tfrac12\operatorname{tr}_E(XY)}=8.
\tag{17}
\]

The invariant current algebra therefore occurs at level $8$ inside the level-one seed. Every nonidentity twisted summand in every magnetic extension starts above weight one by (1). All extensions in (3) or (5) consequently have

\[
\boxed{
(\mathcal W_c)_1=U_1\cong D_{3n},
\qquad\text{affine level }8,
\qquad\dim(\mathcal W_c)_1=3n(6n-1).}
\tag{18}
\]

At the smallest allowed parameter $n=2$ this is $D_6$ at level $8$, of dimension $66$. The extension inherits the current operator products from $U$, so the level is unchanged by the extension choice.

## Review and boundary

This note is limited to actual extension existence, the traces in (14), and the current algebra in (18). It establishes no equality with a spectral Euler section. Every extension contains $U=V^A$, so any separately verified conformal frame in that fixed-point VOA is inherited by the extension.

The author and supervising reader each read this entire saved proof and returned **PASS**. Both independent whole-file reviews also passed without correction:

* [Clifford complete-file review](clifford-extraspecial-eight-physical-review-2026-10-06.md).
* [Physical complete-file review](fusion-review-extraspecial-eight-physical-whole-2026-10-06.md).

The constituent proofs are [the current and trace gate](clifford-extraspecial-eight-current-trace-gate-2026-10-06.md), with its [independent entire-file review](fermion-extraspecial-eight-current-level-gate-2026-10-06.md#whole-file-review), and [the extension and anticommuting-trace gate](fusion-extraspecial-eight-extension-and-anticommuting-trace-2026-10-06.md), with its [independent entire-file review](walsh-review-extraspecial-eight-extension-2026-10-06.md#whole-file-physical-constituent-review). The author read every complete constituent and review report, including both appended final constituent reviews, and passed them. The supervising reader likewise completed these readbacks. The cited primary extension statements were reopened and their rank-independent hypotheses checked.

This bounded physical gate and its descendant work are complete and frozen. Its subsequent structural use is recorded in [the framed-family theorem](../work/extraspecial-eight-framed-orbifold.md).
