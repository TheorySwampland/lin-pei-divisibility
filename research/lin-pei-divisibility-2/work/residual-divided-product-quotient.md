# Residual divided product quotient

Research date: 2026-10-27, continuing from clean commit `6566892`. The [entry](../ENTRY.md) and current next step were read in full. This note gives an exact residual description of the new full \(C_2\)-classes in a uniformly bounded actual overorder. It retains the divided negative products of two new inputs, including their mixed right-product and Hasse-translation corrections. Thus it is more precise than requiring the entire intervening residual module to have a finite relative quotient.

The coordinate hull is already known to lie in the original dual lattice. A uniform bound on that dual gap therefore supplies the bounded inclusion used here, and bounds the original unprojected pairing channel of the hull. Neither this uniform bound nor cofiniteness of an arbitrary bounded overorder is assumed to follow from ordinary \(C_2\)-cofiniteness alone.

## Accepted coordinate hull bound

Let \(R\) be a characteristic-zero DVR with uniformizer \(\pi\), fraction field \(F\), and residue field \(k\). Let \(M\subset V_F\) be an actual normalized graded conformal vertex order with finite free full grades, the original conformal vector, integral normalized invariant form \(B\), Hasse translations, and the supplied positive-coordinate coaction. It need not yet be stable under negative coordinate distributions.

At the prescribed central charge \(c=24n\), the accepted [negative-distribution construction](../../lin-pei-divisibility/msg/construction-negative-coordinate-distribution-gate-2026-10-07.md#saturation) and [orbit-closure theorem](negative-coordinate-c2-character.md#orbit-closure) give

\[
\boxed{
H=H(M)=\operatorname{span}_R\{Dm:
D\in\operatorname{Dist}(G_-),\ m\in M\},
\qquad M\subseteq H\subseteq M^\#.}
\tag{1}
\]

Here \(H\) is already an actual normalized fully coordinate-stable vertex order, and \(B(H,H)\subseteq R\). The first construction uses integral positive-negative factorization with its integral Bott central scalar at exponent \(c/24\); the second proves all-mode closure of the orbit lattice by covariance and integral skew symmetry. These accepted results are used unchanged. In particular, (1) does not treat \(M^\#\) as a vertex order.

If a uniform dual bound is supplied,

\[
\pi^D M^\#\subseteq M,
\tag{2}
\]

then \(\pi^D H\subseteq M\). The result below applies more generally to any actual inclusion \(M\subseteq H\) of Hasse-stable vertex orders with

\[
\pi^dH\subseteq M
\quad\text{for some fixed }d>0.
\tag{3}
\]

The exponent \(d\) can be smaller than \(D\). If \(d=0\), then \(H=M\), and there is no extension quotient to analyze.

## Actual torsion ideal

Set

\[
R_d=R/\pi^dR,
\qquad \overline M=M/\pi^dM,
\qquad J=\pi^dH\subseteq M,
\qquad I=J/\pi^dM\subseteq\overline M.
\tag{4}
\]

The space \(J\) is an \(M\)-ideal for all integer modes and is Hasse-stable. Since \(H\) is an actual vertex order,

\[
J_mJ\subseteq\pi^{2d}H=\pi^dJ\subseteq\pi^dM
\quad(m\in\mathbb Z).
\tag{5}
\]

Consequently \(I\) is a square-zero graded ideal in \(\overline M\), with zero vacuum grade. This is a statement about every actual mode, not just the commutative \((-1)\)-product. Multiplication by \(\pi^d\) gives an exact isomorphism of \(\overline M\)-modules with Hasse translations,

\[
\phi:H/M\xrightarrow{\sim} I,
\qquad h+M\longmapsto\pi^dh+\pi^dM.
\tag{6}
\]

Define the full relative translation span

\[
\begin{aligned}
\mathscr D(I)
&=\operatorname{span}_{R_d}
\{\overline a_{-r}\overline j:
\overline a\in\overline M,\ \overline j\in I,\ r\ge2\}
+\sum_{s\ge1}T^{(s)}I,\\
Q(I)&=I/\mathscr D(I).
\end{aligned}
\tag{7}
\]

All negative indices at most \(-2\) occur. The Hasse terms are essential: a right product of a new input with an old input need not be an old-label negative product before those terms are included. The integral [relative translation identities](relative-translation-c2.md#the-module-quotient) apply over \(R_d\) as well; no reducedness of that coefficient ring is required.

## Divided negative product

For homogeneous \(\overline j,\overline j'\in I\), choose any lifts \(j,j'\in J\). Equation (5) allows the actual divided state

\[
\pi^{-d}j_{-r}j'\in J
\qquad(r\ge2).
\tag{8}
\]

Define

\[
\boxed{
\delta_r:I\otimes_{R_d}I\longrightarrow Q(I),
\qquad
\delta_r(\overline j,\overline j')
=\left[\pi^{-d}j_{-r}j'\right].}
\tag{9}
\]

The brackets mean reduction modulo \(\pi^dM\), followed by the quotient (7). The division in (8) takes place in the original fraction-field state space and lands in the indicated integral lattice. It does not invert \(\pi\) in \(I\) or in \(Q(I)\).

**Lemma.** Each map in (9) is well-defined and \(R_d\)-bilinear.

**Proof.** Replacing the first lift by \(j+\pi^da\), \(a\in M\), changes (8) by \(a_{-r}j'\), whose reduction belongs to the first span in (7). Replacing the second lift by \(j'+\pi^db\) changes it by \(j_{-r}b\). The actual skew-symmetry formula gives

\[
j_{-r}b
=\sum_{s\ge0}(-1)^{r+s+1}
T^{(s)}\bigl(b_{-r+s}j\bigr).
\tag{10}
\]

The sum is finite by truncation. The term with \(s=0\) reduces to an old-label negative product in (7). Every term with \(s>0\) lies in its Hasse span, since \(b_{-r+s}j\in J\). This includes the terms for which \(-r+s\) is \(-1\) or nonnegative; those terms cannot simply be discarded as negative products. Changing both lifts adds also \(\pi^d a_{-r}b\), which vanishes modulo \(\pi^dM\). Linearity then proves the claimed bilinearity. \(\square\)

No assertion is made that \(\delta_r\) factors through \(Q(I)\) in its input slots. Its domain is the original ideal \(I\). Put

\[
\Delta(I)=
\operatorname{span}_{R_d}
\{\delta_r(\overline j,\overline j'):
\overline j,\overline j'\in I,\ r\ge2\}
\subseteq Q(I),
\qquad
E(I)=Q(I)/\Delta(I).
\tag{11}
\]

These are the actual products of two new states, with the original denominator \(\pi^d\) retained. Replacing them by zero because \(I\) is square zero would lose precisely the terms in (9).

## Exact new \(C_2\) quotient

**Theorem.** Under (3), there is a canonical graded isomorphism

\[
\boxed{
H\big/(M+C_2(H))\cong E(I).}
\tag{12}
\]

Here \(M+C_2(H)\) is a sum of \(R\)-submodules; it is not asserted to be an ideal of \(H\).

**Proof.** Use (6) to identify \(H/M\) with \(I\). The image of \(C_2(H)\) in \(I\) contains \(\mathscr D(I)\). Indeed, the image of \(a_{-r}h\), for \(a\in M\), \(h\in H\), and \(r\ge2\), is the corresponding old-label negative product in (7). Also

\[
T^{(s)}h=h_{-s-1}\mathbf1\in C_2(H)
\qquad(s\ge1),
\tag{13}
\]

which accounts for every Hasse term in (7).

For general \(h,h'\in H\), write \(j=\pi^dh\) and \(j'=\pi^dh'\). The image of the actual negative product is

\[
\phi(h_{-r}h'+M)
=\pi^d h_{-r}h'+\pi^dM
=\pi^{-d}j_{-r}j'+\pi^dM.
\tag{14}
\]

After quotienting by \(\mathscr D(I)\), these images are exactly the generators of \(\Delta(I)\), and every generator is obtained in this way. Quotienting (6) by the full image of \(C_2(H)\) proves (12). \(\square\)

There is therefore an exact sequence of graded \(R\)-modules

\[
0\longrightarrow
M/(M\cap C_2(H))
\longrightarrow H/C_2(H)
\longrightarrow E(I)
\longrightarrow0.
\tag{15}
\]

The first term is a quotient of \(M/C_2(M)\). If that original quotient is finite, (15) proves the exact criterion

\[
\boxed{
H/C_2(H)\text{ is finite over }R
\iff E(I)\text{ is finite over }R_d.}
\tag{16}
\]

Equivalently, \(E(I)/\pi E(I)\) must be finite-dimensional over \(k\). The converse in this last equivalence does not require a finite-generation premise: lift finitely many generators modulo \(\pi\), and iterate the equality of the remaining quotient with its \(\pi\)-multiple \(d\) times, using \(\pi^dE(I)=0\).

The condition is weaker than finiteness of \(Q(I)\): the actual maps (9) can kill additional directions. No claim is made here that this occurs for every coordinate hull, or that the criterion is decidable from an arbitrary finite truncation. It supplies the precise residual object on which a further finite multiplication certificate must act, including its new–new products.

There is a useful bound that falls short of (16). If \((M/C_2(M))_h=0\) for \(h>b\), then

\[
\pi^dH_h\subseteq M_h=C_2(M)_h\subseteq C_2(H)_h
\qquad(h>b).
\tag{17}
\]

Thus \(\pi^d\) kills the high-weight tail of \(H/C_2(H)\). This gives a uniform nonunit relation bound, not vanishing of the tail. Equation (16), with the divided products retained, is the additional requirement.

## Pairing and original source

In the coordinate-hull application (1), the original rational form \(B\), original states, and rational canonical coevaluation are unchanged. The inclusion reverses under actual graded duality:

\[
H^\#\subseteq M^\#,
\qquad
\mathfrak i(H)
:=\operatorname{span}_R B(H^\#,H^\#)
\subseteq
\mathfrak i(M).
\tag{18}
\]

If (2) is supplied, then

\[
\pi^D H^\#\subseteq\pi^DM^\#\subseteq M\subseteq H,
\qquad
\boxed{\mathfrak i(H)\subseteq\pi^{-D}R.}
\tag{19}
\]

This controls the original full-state channel from the [dual-product collapse](dual-product-return-collapse.md). It allows \(D>0\); it does not require potential self-duality. It also does not retain every old dual input automatically: the dual domain in (18) has become smaller.

The source cost can be recorded exactly in any fixed nonzero grade \(h\). Let \(C_h\in(V_F)_h\otimes_F(V_F)_h\) be the original canonical coevaluation for \(B\). For an integral full lattice \(A_h\), define

\[
c_{A_h}(C_h)
=\min\{s\ge0:\pi^s C_h\in A_h\otimes_R A_h\}.
\tag{20}
\]

In an \(A_h\)-basis, the coefficient matrix of \(C_h\) is the inverse Gram matrix. Smith form therefore gives

\[
\boxed{
c_{A_h}(C_h)=\delta_h(A),
\qquad
\delta_h(A)=\min\{s\ge0:\pi^s(A_h)^\#\subseteq A_h\}.}
\tag{21}
\]

In particular,

\[
c_{H_h}(C_h)=\delta_h(H)
\le\delta_h(M)=c_{M_h}(C_h)
\le D
\tag{22}
\]

under (2). This changes the integral carrier of the same rational coevaluation, rather than rescaling \(B\) or replacing \(C_h\).

For an exact comparison of any other fixed tensor, take a Smith basis \(h_1,\ldots,h_r\) of the lattice inclusion in that grade, so

\[
M_h=\bigoplus_i R\pi^{t_i}h_i,
\qquad H_h=\bigoplus_i Rh_i,
\qquad 0\le t_i\le d.
\tag{23}
\]

If \(\xi=\sum_I\xi_Ih_{i_1}\otimes\cdots\otimes h_{i_q}\ne0\), its exact scalar clearing costs are

\[
\begin{aligned}
c_{H_h^{\otimes q}}(\xi)
&=\max\bigl(0,\max_{\xi_I\ne0}-v(\xi_I)\bigr),\\
c_{M_h^{\otimes q}}(\xi)
&=\max\bigl(0,\max_{\xi_I\ne0}
\{t_{i_1}+\cdots+t_{i_q}-v(\xi_I)\}\bigr).
\end{aligned}
\tag{24}
\]

Consequently the extra cost of transporting a tensor written in the new primal lattice back to the old primal lattice is at most \(qd\), with its exact value determined by (24). The bound \(qd\) is not asserted to be attained. For the canonical coevaluation the sharper exact values are already (21)–(22).

No old torsion source is declared annihilated by these comparisons. The rational pairing and source tensor stay fixed, and any passage between actual presentation quotients must retain its own map and normalization, as in the [ramified source comparison](ramified-model-source-bound.md).

## Remaining construction

The accepted coordinate result gives (1) without assuming a perfect pairing. A supplied uniform dual bound gives (3) and the full unprojected source bound (19). Ordinary cofiniteness of \(M\) then reduces full-hull cofiniteness exactly to (16).

What remains is a finite actual mechanism establishing the uniform bound and the finiteness of \(E(I)\), or directly supplying a primitive finite set of relations in this residual quotient. Finiteness of a residual composition series with suitable relative quotients is one sufficient approach; (9)–(16) retain the additional cancellation available from products of two new states even when a module-only condition is unavailable. No automatic bounded-extension cofiniteness theorem or universal positive model construction is claimed.
