# Extraspecial integral Spin gate

Reviewer: pfaffian_bridge. Date: 2026-10-06. **Result: PASS.** For the specified faithful real four-dimensional representation $V$ of

\[
E=(Q_8\times Q_8)/\langle(-1,-1)\rangle,
\qquad
[a,b]\cdot x=axb^{-1},
\]

the full integral class $p_1(V)\in H^4(BE;\mathbb Z)$ has **exact order four**. For $k=12n$ copies, the canonical Spin lift has

\[
\lambda=6n\,p_1(V),
\]

which vanishes exactly when $n$ is even. All sixteen Spin lifts have the same class and send parity to the selected positive volume element.

## Group and representation

The action has kernel precisely the diagonal central pair before taking the quotient: if $axb^{-1}=x$ for every quaternion $x$, then $a=b$ commutes with every $x$, so $a=b=\pm1$. Thus $E$ has order $32$ and its real representation $V$ is faithful and oriented.

Its central parity is

\[
t=[-1,1]=[1,-1],
\]

acting by $-I_4$. Moreover,

\[
[E,E]=\langle t\rangle,
\qquad
E/\langle t\rangle\cong(C_2)^4.
\]

The commutator assertion follows by taking the image of $[Q_8\times Q_8,Q_8\times Q_8]=\{\pm1\}\times\{\pm1\}$ in the quotient.

## Full integral upper bound

The universal identity for an oriented real four-plane bundle is

\[
p_1(\Lambda^2 V)=2p_1(V).
\tag{1}
\]

This identity is integral. On a maximal torus, write $x,y$ for the Euler classes of the two oriented real planes. The nonzero roots of $(\Lambda^2V)_{\mathbb C}$ are $\pm(x+y)$ and $\pm(x-y)$, so its first Pontryagin class is

\[
(x+y)^2+(x-y)^2=2(x^2+y^2).
\]

The torus restriction is injective in degree four on $H^4(BSO(4);\mathbb Z)$: this group is torsion free, and the rational restrictions of $p_1$ and the Euler class are independent. Hence the displayed torus calculation proves (1) universally before restriction to a finite group.

Since $t$ acts trivially on $\Lambda^2V$, this exterior-square representation factors through $(C_2)^4$. Its commuting orthogonal involutions can be simultaneously diagonalized, giving six real sign lines. Their complexifications have first Chern classes $z_1,\ldots,z_6$ with $2z_j=0$. Therefore

\[
p_1(\Lambda^2 V)
=-c_2((\Lambda^2V)_{\mathbb C})
=-\sum_{i<j}z_i z_j
\]

is killed by two. Combining with (1) proves the full-group identity

\[
\boxed{4p_1(V)=0\quad\text{in }H^4(BE;\mathbb Z).}
\]

The proof includes any class invisible on cyclic subgroups. It does not require detection of integral cohomology by such subgroups.

## Sharpness

Restrict to the embedded left subgroup $Q_8^L=\{[a,1]\}$. Then $V$ is the underlying real bundle of the defining complex two-dimensional $SU(2)$ representation $\sigma$, and

\[
p_1(V)|_{BQ_8^L}=-2c_2(\sigma).
\]

The class $c_2(\sigma)$ generates $H^4(BQ_8;\mathbb Z)\cong\mathbb Z/8$. One direct integral proof uses the free action of $Q_8$ on the unit sphere $S^3$ of $\sigma$. The associated sphere bundle has total space homotopy equivalent to $S^3/Q_8$. Its Gysin sequence identifies the kernel of multiplication by the Euler class $c_2(\sigma)$ on $H^0(BQ_8;\mathbb Z)$ with $8\mathbb Z$, since the fiber covering has degree eight. Thus the restriction of $p_1(V)$ has order four. Together with the upper bound,

\[
\boxed{\operatorname{ord}(p_1(V))=4.}
\]

There is indeed an order-eight class in degree four for this extraspecial group: the Euler class of the faithful real four-plane representation, as proved in [Leary, Lemma 9.1 and its proof](https://archive.mpim-bonn.mpg.de/1567/1/preprint_1995_131.pdf). That fact concerns the Euler class and does not increase the order of the Pontryagin class calculated here.

## Canonical continuous lift

Let $\delta_k:SO(4)\to SO(4k)$ repeat a matrix on $k$ ordered oriented blocks. On fundamental groups it multiplies the generator by $k$ modulo two. Since $k=12n$ is even, it has a unique continuous homomorphic lift

\[
\widetilde\delta_k:SO(4)\longrightarrow\operatorname{Spin}(4k).
\]

Equivalently, the block-product map $\operatorname{Spin}(4)\to\operatorname{Spin}(4k)$ sends the central kernel element $-1$ to $(-1)^k=1$, so factors through $SO(4)$. This also verifies multiplicativity directly.

On $BSO(4)$, the defining equation for the fractional class gives

\[
2\widetilde\delta_k^*\lambda
=p_1(V^{\oplus k})
=k\,p_1(V).
\]

Because $H^4(BSO(4);\mathbb Z)$ is torsion free and $k$ is even,

\[
\widetilde\delta_k^*\lambda=\frac{k}{2}p_1(V).
\]

This division by two occurs on $BSO(4)$, before restriction to $BE$. Consequently the canonical finite-group Spin lift satisfies

\[
\boxed{\lambda_E=6n\,p_1(V)=0\iff n\in2\mathbb Z.}
\]

For odd $n$ this class has exact order two.

## Parity and choice of lift

Use Clifford convention $e_i^2=-1$ and the given ordered block orientation. A lift in $\operatorname{Spin}(4)$ of $-I_4$ is $\pm\omega_4$, where $\omega_4=e_1e_2e_3e_4$. Its image under the repeated block product is

\[
(\pm1)^k\prod_{j=1}^{k}\omega_4^{(j)}
=\omega_{4k},
\]

because $k$ is even. Products of these even Clifford elements commute across different blocks, and their ordered product is exactly the global volume element. This proves that the canonical lift sends $t$ to the positive selected volume element without choosing a sign for a single block's lift.

Here $4k=48n$ and the complex fermion rank is $2k=24n$, divisible by eight. In the usual exterior-algebra realization, the raw volume acts by even exterior parity, so it acts by $+1$ on the selected half-spin summand used in $V_{D_{24n}^+}$.

Any other homomorphic Spin lift of the same orthogonal representation is

\[
s_\chi(e)=\chi(e)s_0(e),
\qquad
\chi\in\operatorname{Hom}(E,\{\pm1\})\cong(C_2)^4.
\]

There are exactly sixteen such lifts. Every $\chi$ kills $t\in[E,E]$, hence every lift retains $s_\chi(t)=\omega_{4k}$.

Their $\lambda$ classes are also equal. For $N=4k$, central multiplication $\mu:\operatorname{Spin}(N)\times C_2\to\operatorname{Spin}(N)$ satisfies

\[
\mu^*\lambda=\operatorname{pr}_1^*\lambda.
\]

Indeed, $B\operatorname{Spin}(N)$ is three-connected, so its degree-four product cohomology has only the $\mathbb Z\lambda$ and $H^4(BC_2;\mathbb Z)$ summands. The restriction of $\lambda$ to central $C_2$ is zero: through $\operatorname{Spin}(3)=SU(2)$ it becomes $-2c_2$ for the adjoint real three-plane, whose restriction to $BC_2$ is killed by two. The two factor restrictions therefore prove the claimed identity. Pulling back along $(s_0,\chi)$ proves $\lambda(s_\chi)=\lambda(s_0)$.

Finally, left and right quaternion restrictions of the canonical lift are conjugate: quaternion conjugation exchanges their actions on each block, has determinant $-1$ per block, and hence determinant $+1$ on the even number $k$ of blocks. Its Spin lift conjugates the two canonical continuous $SU(2)$ lifts. Both restrictions consequently recover the canonical quaternion normalization already audited.

This completes the integral String and actual Spin gate. No conclusion about the full quotient orbifold anomaly follows solely from this gate.

## Whole-file review

Independently reviewed the complete saved [clifford-extraspecial-spin-gso-gate-2026-10-06.md](clifford-extraspecial-spin-gso-gate-2026-10-06.md). **Verdict: PASS; no correction required.**

The exact integral identity used there is correct: for complex rank four,

\[
c_2(\Lambda^2W)=2c_2(W)+3c_1(W)^2.
\]

It follows immediately by applying the integral splitting principle to the six roots $x_i+x_j$. Its use gives the full-group order-four bound independently of any restriction theorem. The left quaternion restriction establishes sharpness.

The paired-complexification construction in the main note computes the correct continuous Spin lift. The underlying real bundle of $W=\rho_{\mathbb C}$ is two copies of $\rho$, with matching orientation: interchanging the ordered two real four-block bases with the complex-paired basis has sign $(-1)^{4\cdot3/2}=+1$. Its $k/2$ copies have complex rank $2k$, and the connected-group uniqueness argument identifies this lift with the Clifford block-product lift. Thus its use of $\lambda=-c_2$ computes the specified integral class and introduces no orientation or Euler-class ambiguity.

The positive global volume statement and all sixteen parity normalizations agree with the explicit Clifford calculation above. The actual quotient action has order two on every nontrivial element and is faithful: the only scalar orthogonal representatives in $E$ are $1,t$, and any other representative acts nontrivially on the full adjoint current space. Twisting by a character changes only the spinor action and preserves that faithfulness.

The quaternion conjugacy, absence of an extra quantum sign, and cyclic type changes are correct. A nonzero character restricts nontrivially on at least one quaternion factor and reverses exactly two of its three nontrivial quotient branches. Finally, the note correctly confines its conclusion to the actual Spin/GSO action and integral String obstruction; it makes no unsupported inference about the full quotient anomaly or a coherent holomorphic extension.
