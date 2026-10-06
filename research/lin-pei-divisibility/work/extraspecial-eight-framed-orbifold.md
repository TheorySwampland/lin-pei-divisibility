# Eight-dimensional extraspecial framed orbifold

The canonical action of $A=C_2^6$ on $V_{D_{24n}^+}$ from the eight-dimensional real Pauli representation has actual strongly rational holomorphic magnetic extensions for every positive even $n$. Every such extension is framed. Its weight-one algebra is $D_{3n}$ at level eight. Thus this family, including the proposed test parameters $n\equiv2\pmod4$, is covered by the established framed Lin–Pei theorem.

More generally, the fixed-point algebra for every one of the $64$ normalized Spin actions contains a full Ising frame, for every positive $n$. The frame statement does not assert extension existence for an anomalous action. The [completed first gate](extraspecial-eight-first-gate.md) shows that exactly the canonical action at even $n$ has zero full quotient anomaly.

This theorem uses actual VOA extensions and a pointwise fixed frame. It makes no comparison between those extensions and the sigma transfer of the original nonabelian Pauli group.

## Setup and actual extension

Let $R=(\mathbb R^2)^{\otimes3}$, with $X_i,Z_i$ the tensor Pauli generators, and set

\[
G=2_+^{1+6},\qquad t=-I_R,\qquad
A=G/\langle t\rangle\cong C_2^6.
\]

The canonical Spin lift of $6nR$ is induced by the special-unitary representation $(R\otimes\mathbb C)^{\oplus3n}$. It sends $t$ to positive Clifford volume and gives an actual action on

\[
V=\operatorname{Fer}(48n)^{\mathrm{even}}\oplus S^+
\cong V_{D_{24n}^+}.
\tag{1}
\]

All other normalized Spin lifts multiply the resulting action by a character-valued quantum involution; this involution is trivial on the even fermion algebra. The full first-gate calculation gives zero anomaly precisely for the canonical action at even $n$. For that action, the minima of the actual nonidentity twisted modules are

\[
\rho_v=
\begin{cases}
3n/4,&q(v)=1,\\
3n/2,&q(v)=0,\ v\ne0,
\end{cases}
\qquad q(x,z)=x\cdot z.
\tag{2}
\]

Fix a positive even $n$ and put $U=V^A$. The actual extension argument, with all source hypotheses checked, is [the physical gate](../msg/fusion-extraspecial-eight-physical-gate-2026-10-06.md). Its essential steps are as follows. The lattice seed is strongly rational and the group is finite solvable, so [Carnahan–Miyamoto, Corollary 5.25 and Lemma 3.5](https://arxiv.org/html/1603.05645v4#S5.SS5) give strong rationality of $U$. After choosing a coherent trivialization of the zero anomaly, [Gannon–Riesen, Theorem 3.1](https://arxiv.org/html/2410.00809v1#S3.SS1) identifies its braided module category with $\mathcal Z(\operatorname{Vec}_A)$. Its $4096$ invertible simple modules are labelled $M_{(v,\chi)}$, with $v\in A$ and $\chi\in\widehat A$, and each occurs in the actual $v$-twisted module.

Every nonvacuum simple $U$-module has positive conformal weight. The nontrivial electric modules omit the unique vacuum of $V$, and the other modules inherit (2), which is at least $3/2$. The positive simple-current argument in the proof of [van Ekeren–Möller–Scheithauer, Theorem 4.1](https://arxiv.org/html/1507.08142#S4) identifies self-exchange with actual conformal twist. Thus

\[
e^{2\pi i\rho(M_{(v,\chi)})}=\chi(v).
\tag{3}
\]

The magnetic subgroup $\{(v,1):v\in A\}$ is maximal isotropic. Theorem 4.2 of that source therefore supplies an actual strongly rational holomorphic extension of $U$, with the same conformal vector and central charge $24n$.

All coherent anomaly trivializations are accounted for by $H^2(A,U(1))\cong(C_2)^{15}$. Relative to one reference labelling, a class represented by a cocycle $c$ has alternating bicharacter $b_c(v,w)=c(v,w)/c(w,v)$ and replaces the magnetic subgroup by

\[
H_c=\{(v,b_c(v,-)):v\in A\}.
\tag{4}
\]

It is again maximal isotropic: its twist is $b_c(v,v)=1$ and it has order $64$. The same theorem constructs an actual extension $\mathcal W_c$ for each of the $2^{15}$ choices. All contain $U$; no pairwise nonisomorphism or equality of their characters is asserted.

## Conformal block and actual action

The following frame construction works for every positive $n$ and every normalized Spin action, independently of (2)–(4). Decompose the real fermion representation into its $6n$ given eight-dimensional blocks. The even algebra of each block is

\[
B_j=\operatorname{Fer}(R_j)^{\mathrm{even}}
\cong L_{\mathfrak{so}_8}(1,0)\cong V_{D_4}.
\]

There is an injective conformal embedding

\[
\bigotimes_{j=1}^{6n}B_j
\subset\operatorname{Fer}(48n)^{\mathrm{even}}\subset V.
\tag{5}
\]

Equivalently, $D_4^{\perp6n}\subset D_{24n}\subset D_{24n}^+$ are full-rank lattice inclusions. Their conformal vectors are the same Heisenberg quadratic vector, so the $6n$ block conformal vectors sum to $\omega_V$.

The [reviewed eight-dimensional Clifford construction](../msg/modular-extraspecial-eight-spinor-integral-gate-2026-10-06.md) gives an actual lift

\[
\widehat\rho:G\longrightarrow\operatorname{Spin}(8),
\qquad p\widehat\rho=R,\qquad
\widehat\rho(t)=\omega_8.
\tag{6}
\]

Let $\alpha:\operatorname{Spin}(8)\to\operatorname{Aut}(B)$ denote its vector-induced action on $B=\operatorname{Fer}(8)^{\mathrm{even}}$. The actual global action restricted to each $B_j$ is exactly $\alpha\widehat\rho$. Indeed, its action on quadratic weight-one currents is induced by $R(g)$, and those currents generate the affine VOA. Both central elements $-1$ and $\omega_8$ act trivially on $B$. Consequently neither the choice of representative modulo $t$ nor any global Spin-character twist changes this block action. This identifies the restriction of the original action, without making a new choice of seed automorphism.

## Triality and pointwise frame

Choose a compact triality automorphism $\tau$ of $\operatorname{Spin}(8)$ such that $p\tau$ is the real positive half-spin representation. It has kernel $\langle\omega_8\rangle$; in particular $\tau(\omega_8)=-1$. These real covers and their outer-automorphism lifts are given in [Ganter–Laures, §4.3](https://d-nb.info/1269681176/34#page=11).

The Lie algebra automorphism $d\tau$ acts on the universal affine vacuum VOA by $x(m)\mapsto(d\tau x)(m)$. It preserves the level, vacuum, invariant form, and Sugawara vector, and preserves the unique maximal proper submodule. It therefore induces a conformal automorphism $T$ of $B$. On weight-one currents it conjugates the integrated group action by $\tau$; affine generation gives the identity on the entire block:

\[
T\alpha(h)T^{-1}=\alpha(\tau(h))
\qquad(h\in\operatorname{Spin}(8)).
\tag{7}
\]

By (6), the orthogonal representation $p\tau\widehat\rho$ kills $t$ and factors through $A$. It is therefore a commuting family of real orthogonal involutions. One real orthonormal basis diagonalizes all of them as signs. The diagonalizer can be chosen in $SO(8)$: changing one basis vector's sign reverses its determinant without changing the diagonal matrices. For a Spin lift $\widehat Q$ of such a diagonalizer, put $F=\alpha(\widehat Q)T$. Equations (6)–(7) show that conjugation by $F$ makes the actual block action a diagonal fermion-sign action.

For unit real fermions $\psi_1,\ldots,\psi_8$, the standard conformal vectors

\[
e_k=\frac12\psi_k(-3/2)\psi_k(-1/2)\mathbf1
\qquad(1\le k\le8)
\tag{8}
\]

generate eight mutually commuting copies of $L(1/2,0)$ inside $B$, with sum $\omega_B$. Every diagonal fermion sign fixes each $e_k$. Therefore the eight vectors $F^{-1}e_k$ form a full pointwise fixed Ising frame for the original block action.

Apply this construction inside each block of (5). Different blocks commute, and the pulled-back block frames retain their conformal sums. All $48n$ vectors are fixed by the actual $A$ action, giving

\[
\boxed{L(1/2,0)^{\otimes48n}\subset V^A.}
\tag{9}
\]

Every automorphism used above acts only inside an already embedded $B_j$. Its transformed Ising vectors are consequently states of the original seed regardless of whether that automorphism extends over the seed's lattice glue. A triality automorphism of the whole seed is unnecessary. The [complete structural gate](../msg/modular-extraspecial-eight-triality-frame-gate-2026-10-06.md) records the affine and one-fermion source conventions as well as the actual-action equivariance.

Every conformal extension of $V^A$ inherits the same vectors and their conformal sum. In particular, every $\mathcal W_c$ constructed in (4) is framed.

## Current algebra and trace side result

For even $n\ge2$, the spinor sector of the seed starts at weight $3n>1$, so $V_1=\mathfrak{so}(48n)$ at level one. The Pauli representation has real scalar commutant: commuting with all $Z_i$ forces a matrix to be diagonal in the computational basis, and commuting with the transitive $X_i$ forces it to be scalar. On $R\otimes\mathbb R^{6n}$, the skew-adjoint commutant is therefore $I_R\otimes\mathfrak{so}(6n)$. Its invariant form is eight times the defining half-trace form on $\mathfrak{so}(6n)$, so its affine level is eight. Equation (2) excludes new twisted states of weight one, independently of the magnetic choice. Hence

\[
\boxed{(\mathcal W_c)_1\cong D_{3n}\text{ at level }8,
\qquad\dim(\mathcal W_c)_1=3n(6n-1).}
\tag{10}
\]

At $n=2$ this is $D_6$ at level eight, with $66$ currents. This current algebra alone was the reason to test the family; its affine level does not prevent the frame in (9).

There is also a normalized-phase-independent trace fact. Write $B$ for the polarization of $q$. For any $v,w$ with $B(v,w)=1$, the two actual Pauli lifts anticommute. A special-unitary basis makes the flux matrix diagonal on pairs and the insertion exchange each pair. The actual flux shift is $(1/4,-1/4)^{12n}$ if $q(v)=1$, and $(0,1/2)^{12n}$ if $q(v)=0$, with the canonical Spin signs established in the first gate. In either Li module, every physical momentum has half-integral difference between the two coordinates of each pair, since old-label differences in $D_{24n}^+$ are integral. Thus no charge is fixed by the insertion permutation.

An actual centralizer intertwiner exists by twisted-module uniqueness; Cartan zero-mode covariance forces it to send each charge block to the exchanged block. Every finite conformal-weight space therefore has trace zero. Multiplying the intertwiner by any scalar does not change this conclusion. The physical gate additionally constructs the exact lattice-cocycle intertwiner and retains its scalar square. Consequently all $63\cdot32=2016$ ordered pairs with anticommuting lifts have zero twisted trace for every coherent normalization and every discrete-torsion choice. No assertion about the remaining independent commuting-lift traces is needed here.

## Divisibility and boundary

By (9), the frozen [framed sigma comparison](framed-sigma-comparison.md) applies to every actual $\mathcal W_c$. With $A_n=2^{\max(0,2-v_2(n))}$ it gives

\[
\boxed{3A_n\mid\dim(\mathcal W_c)_n,}
\tag{11}
\]

which implies the divisor $24/\gcd(24,2n)$ in the fixed problem. At the decisive parameters $n\equiv2\pmod4$, the stronger statement is $6\mid\dim(\mathcal W_c)_n$.

This proves that the proposed family is contained in the already established framed class. It does not identify the original $G$-transfer Euler character with an orbifold character, choose a globally compatible String normalization on its mixed abelian subgroups, or establish equality among discrete-torsion characters. The family is closed at this structural boundary; those spectral questions are not needed for its Lin–Pei divisibility.

## Review

The author read the entire assembled proof and passed it. Both independent entire-file reviews passed without correction: [the modular assembly review](../msg/modular-extraspecial-eight-framed-orbifold-review-2026-10-06.md) and [the physical assembly review](../msg/fusion-review-extraspecial-eight-framed-orbifold-2026-10-06.md). The research lead's [complete saved-file review](../msg/root-extraspecial-eight-framed-review-2026-10-06.md) also passed. These records include the actual extension hypotheses, the pointwise triality frame and primary sources, the bounded trace and current results, and the application of the frozen framed theorem. The constituent notes retain their own complete-file reviews. This family theorem and its physical and structural branches are complete and frozen.

The separately reviewed [global String-choice restriction](../msg/extraspecial-eight-string-restriction-audit-2026-10-06.md) and [mixed-subgroup reference](../msg/modular-extraspecial-eight-mixed-restriction-2026-10-06.md) are archived as bounded side results. They describe relative phase freedom and explicitly retain the unresolved absolute compatibility problem; neither is used to claim the original-group sigma comparison.
