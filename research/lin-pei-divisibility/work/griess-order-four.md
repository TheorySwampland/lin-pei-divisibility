# A type-zero order-four action on a Griess lattice

The full [entry](../ENTRY.md), fixed problem, current status, and [square-parity criterion](lattice-square-parity.md) were read. The Markdown skill is applied. For every odd integer \(k\ge3\), this note gives an explicit type-zero order-four automorphism on each rank-\(24k\) Griess lattice from an actual even Niemeier polarization. Its canonical orbifold has zero weight-one space and satisfies \(12\mid\dim X_k\), using [the reviewed odd-shell theorem](griess-odd-shell.md). The seed-parity theorem also covers every other type-zero order-four automorphism of the same seed.

## Construction

Let \(U,M,N\) be positive-definite even unimodular lattices of rank 24. Put \(\Upsilon=U/\sqrt2\), and suppose \(M,N\subset\Upsilon\) form an even polarization:

\[
M+N=\Upsilon,\qquad I:=M\cap N=2\Upsilon.
\]

Fix an odd integer \(k\ge3\). [Griess, *Rank 72 high minimum norm lattices*, Notation 2.4 and 2.6 and Proposition 2.8](https://arxiv.org/html/0910.2055) construct the positive-definite even unimodular lattice

\[
L=L(M,N,k)=
\left\{(x_1+w,\ldots,x_k+w):
x_i\in M,\ w\in N,\ \sum_i x_i\in I\right\}.
\tag{1}
\]

Equivalently,

\[
L=\left\{(r_1,\ldots,r_k)\in\Upsilon^k:
r_i-r_j\in M,\quad \sum_i r_i\in N\right\}.
\tag{2}
\]

For the forward implication, \(\sum_i r_i=\sum_i x_i+kw\) belongs to \(N\). Conversely, choose \(w\in N\) representing the common class \(r_i+M\); then \(r_i-w\in M\), and their sum belongs to \(M\cap N\). No existence assertion is made for a prescribed triple of Niemeier isometry types.

The signed coordinate permutation group \(B_k\) acts by isometries on \(L\). Independent sign changes preserve (2) because \(2\Upsilon\subset M\cap N\). Rotate the first \(k-1\) coordinate blocks in pairs and negate the final block:

\[
\begin{aligned}
(\nu r)_{2j-1}&=-r_{2j},&
(\nu r)_{2j}&=r_{2j-1}
&&\left(1\le j\le\frac{k-1}{2}\right),\\
(\nu r)_k&=-r_k.
\end{aligned}
\tag{3}
\]

This is an isometry of exact order four.

## Fixed lattice and lift

The eigenvalue multiplicities of (3) on the complexified lattice space, ordered as \(1,-1,i,-i\), are

\[
(r,t,s,s)=(0,24,12(k-1),12(k-1)).
\tag{4}
\]

Thus \(K=L^\nu=0\). Its minus-one eigenlattice is

\[
N_-=L\cap\ker(\nu+1)
=\{(0,\ldots,0,z):z\in I\}
\cong\sqrt2\,U.
\tag{5}
\]

Indeed, putting the first \(k-1\) coordinates equal to zero in (2) forces the last into both \(M\) and \(N\). In particular every pairing on \(N_-\) is even.

For \(\lambda=(r_1,\ldots,r_k)\in L\), write \(q_i=(r_i,r_i)\). Since \(U\) is even and \(r_i\in U/\sqrt2\), each \(q_i\) is an integer. Since \(L\) is even, \(\sum_iq_i\) is even. Therefore

\[
(\lambda,\nu^2\lambda)
=-\sum_{i<k}q_i+q_k
=-(\lambda,\lambda)+2q_k\in2\mathbb Z.
\tag{6}
\]

The standard-lift order criterion in [Höhn–Möller, §2.3 and Proposition 2.15](https://arxiv.org/pdf/2010.00849v3#page=13) now proves that a standard lift \(g=\widehat\nu\) has actual order four. No shift or cancellation of an order-eight lift is required.

The square \(g^2\) is itself a standard lift of \(\nu^2\). Indeed, \(L^{\nu^2}=\{(0,\ldots,0,z):z\in I\}\), and \(\nu\alpha=-\alpha\) there. If \(u\) denotes the lifting phase, [the lift-power formula of Gemünden–Keller, Theorem 3.3](https://arxiv.org/html/1802.10581v1) gives

\[
g^2(e^\alpha)
=u(\alpha+\nu\alpha)(-1)^{(\alpha,\nu\alpha)}e^\alpha
=u(0)(-1)^{-\alpha^2}e^\alpha
=e^\alpha.
\]

## Type and actual orbifold

Because \(K=0\), the twisted conformal weight has no momentum contribution. The lattice vacuum-anomaly formula in [Höhn–Möller, §3.4](https://arxiv.org/pdf/2010.00849v3#page=17) gives

\[
\rho(V_L(g))
=\frac{2t+3s}{32}
=\frac{9k+3}{8}.
\tag{7}
\]

Consequently its order-four type is

\[
16\rho(V_L(g))=18k+6\equiv0\pmod4,
\]

where the last congruence uses odd \(k\). Since the square is standard, the three nonidentity twisted minima are exactly

\[
\rho(V_L(g))=\rho(V_L(g^3))=\frac{9k+3}{8},
\qquad \rho(V_L(g^2))=\frac{3(k-1)}2.
\]

They are positive. The usual type-zero canonical cyclic orbifold therefore supplies an actual strongly rational holomorphic VOA

\[
X=V_L^{\operatorname{orb}(g)},\qquad c_X=24k.
\]

In fact \(X_1=0\). The rootless property proved below makes \((V_L)_1\) the Heisenberg space, whose \(\nu\)-fixed part is zero. Every nontrivial twisted sector starts in weight at least three, so no twisted summand contributes weight one. For \(k\ge5\), the stronger inequalities

\[
\frac{9k+3}{8}>k,\qquad \frac{3(k-1)}2>k
\]

show that every contribution to \(X_k\) comes from the untwisted invariant space \((V_L^g)_k\). At \(k=3\), the square-twisted module starts at the critical weight, so the vacuum-weight calculation alone does not determine whether its canonical orbifold summand contributes there.

Applying the reviewed square-parity criterion to (4)–(7) yields

\[
\boxed{
12\mid\dim X_k
\quad\Longleftrightarrow\quad
48\mid P_L(0),
\qquad
Z_L=P_L(j).
}
\tag{8}
\]

For odd \(k\), the fixed Lin–Pei target is twelve-divisibility when \(3\nmid k\), and four-divisibility when \(3\mid k\). In the latter case the [general order-four theorem](lattice-order-four.md) already supplies six-divisibility. Thus the target is equivalent to twelve-divisibility throughout this family.

The [reviewed odd-shell theorem](griess-odd-shell.md) proves that every positive shell of norm congruent to two modulo four has cardinality divisible by sixteen, for every actual even Niemeier polarization, including rooted \(U,M,N\). Its finite-shell consequence is

\[
48\mid P_L(0)\qquad(k\ge3\text{ odd}).
\]

Therefore every displayed orbifold satisfies

\[
\boxed{X_1=0,\qquad 12\mid\dim X_k.}
\]

The seed-parity theorem, combined with [the general sufficient condition](lattice-even-kernel.md#general-sufficient-condition), proves twelve-divisibility for every actual type-zero order-four automorphism of the same rank-\(24k\) seed, beyond the particular action (3). The zero weight-one assertion here is for the displayed action; it is not asserted for those arbitrary automorphisms.

## Norm-six reduction

For every \(k\ge3\), the lattice \(L\) has no roots, as also follows from Griess's Theorem 2.9(iii). A direct check is short. If one coordinate vanishes, all coordinates are in \(M\), and either two nonzero coordinates contribute squared norm at least four or the sole nonzero coordinate is in \(I=\sqrt2U\), again of squared norm at least four. If none vanishes, the \(k\) positive integer coordinate norms sum to at least three. Since \(L\) is even, a norm-two vector is impossible.

Specialize now to \(k=3\), and write

\[
\theta_L=1+a_2q^2+a_3q^3+\cdots.
\]

Exact comparison with the weight-36 modular-form basis gives

\[
P_L(j)=j^3-2160j^2+(965520+a_2)j
+a_3-672a_2-27302400.
\]

Hence

\[
\boxed{P_L(0)\equiv a_3\pmod{48}.}
\tag{9}
\]

The [reviewed shell-parity theorem](griess-shell-parity.md) proves \(48\mid a_3\) for all the actual polarizations in (1). Its proof counts the nonfree signed-permutation orbits using eight-divisibility of root counts in half-lattice cosets. The earlier [Leech-polarization proof](triple-leech-parity.md) remains a direct argument for that subfamily, while the full proof removes the former rooted-input gap.

## Review

The supervising root agent independently checked the rank-72 signed-permutation action, \(K=0\), formula (5), the lift parity (6), the type calculation, and the vanishing weight-one space. The arithmetic reviewer passed that assembled action and criterion, including positivity, the rootless conclusion and (9); its flagged missing plus sign in the polynomial display was corrected. The fresh `normal_form_check` reviewer independently reopened the standard-lift and twisted-weight sources and passed the complete odd-\(k\) action, exact order, type, rootlessness, zero weight-one space, square-lift standardness, and the twisted-sector bounds above. Both the rank-72 shell theorem and the general odd-shell theorem have their own independent whole-note and orbit reviews recorded in the linked source notes; the general theorem also received an independent readback by this note's author. Final review status: **PASS**.
