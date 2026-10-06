# Candidate cyclic-four sigma comparison

Status: independently proved and reviewed derivation, assembled in [the work-level comparison](../work/quartic-fermion-sigma-comparison.md). The original proposal wording below is retained as provenance; the complete [spectral audit](modular-c4-spectral-audit-2026-10-06.md) and [physical audit](fusion-review-general-quartic-comparison-2026-10-06.md) both passed. This follows the two-group scope in [the current assignment](root-fermion-orbifold-next-2026-10-06.md). The representation, both normalized Spin choices, and the actual bosonic extension are explicit. The computation uses the universal cubical spectral recipe already proved in the complex comparison, but does not assume a physical/spectral identification for this new group.

## Representation and actual target

Put $N=8m$, $m\ge1$, and let $G=C_4=\langle h\rangle$ act on $\mathbb C^N$ by $h=iI_N$. Its underlying real representation has dimension $2N$, and $t=h^2=-I$ is central parity. This is a real signed-coordinate-permutation action. In the original problem $N=24n$ and $m=3n$.

There are two parity-normalized Spin lifts, denoted $s_0,s_1$, differing by the nontrivial homomorphism $C_4\to C_2$. Both send $t$ to positive volume. The first comes from $W_0=N\chi$, where $\chi(h)=i$, through $SU(N)$. The second comes from

\[
W_1=(N-2)\chi+2\chi^{-1},
\tag{1}
\]

using the opposite complex structure on two real coordinate planes. This preserves the real orientation. The special-unitary path correction at $h$ changes by minus one, so it changes the Spin lift; at $t$ it changes by plus one. Both representations have $c_1=c_2=0$ over $BC_4$. Each fixed Spin lift has one equivalence class of String trivializations because $H^3(BC_4;\mathbb Z)=0$.

Let

\[
a=\tfrac14(1^N),\qquad
K=\{z\in\mathbb Z^N:\sum_i z_i\equiv0\pmod4\},
\qquad
L_m=K+\mathbb Z(a+me_1).
\tag{2}
\]

The lattice $K$ has determinant sixteen. The new vector belongs to $K^*$, has order four modulo $K$, and has squared norm $m(m+1)\in2\mathbb Z$. Thus $L_m$ is positive definite even unimodular.

The parity bosonization is $V_{D_N^+}$ with $D_N^+=D_N\cup((1/2)^N+D_N)$. The quotient action induced by $s_\delta$ is

\[
g_\delta=\exp(2\pi i(a+\delta e_1)(0)),\qquad\delta\in\{0,1\}.
\tag{3}
\]

Its twisted minimum is $(m+\delta)/4$, so its order-two type is $m+\delta\pmod2$. Exactly

\[
\delta\equiv m\pmod2
\tag{4}
\]

gives a type-zero actual cyclic orbifold. For that choice, the fixed lattice is $K\cup((1/2)^N+2\delta e_1+K)$, and the integral twisted sectors are the two odd-flux cosets of (2). Hence the actual quotient orbifold is $V_{L_m}$. The branch assigned to the actual-action gate is independently checking these assertions; no trace comparison is assumed from them.

For $N=24$, $m=3$, equation (2) is $K+\mathbb Z(a-e_1)$. It has 552 integer $A_{23}$ roots and 24 roots in each odd-flux coset, hence $\dim(V_{L_3})_1=624$. It is the $A_{24}$ Niemeier lattice VOA. All these $L_m$ remain framed: the block-diagonal order-four Hadamard rows have norm four and coordinate sums divisible by four, so supply a full norm-four frame already inside $K$. The purpose here is a first nonbinary spectral/physical comparison, not a new unframed divisibility example.

## Specified cubical lift

In $R(C_4)$ put $u=1-\chi$, and use the cubic generators

\[
A=(1-\chi)^3,\qquad
B=(1-\chi)^2(1-\chi^2),\qquad
C=(1-\chi)(1-\chi^2)(1-\chi^3).
\]

The exact identities are

\[
8(1-\chi)=2A+B+3C,
\qquad B=2\chi^3-2\chi.
\]

Consequently

\[
W_0-N=-2mA-mB-3mC,
\qquad
W_1-N=-2mA+(1-m)B-3mC.
\tag{5}
\]

The canonical cubical sections specify complex lifts and the sigma Thom classes. There is no further $H^3$ choice for either representation. As in [the proved complex spectral recipe](../work/complex-sigma-clifford-comparison.md#spectral-euler-evaluation), negative coefficients invert only unit sections of invertible lines. The actual Euler inclusion is applied only after assembling the Thom section, so cube factors at zero torsion points are not divided as numerical theta values.

## Quarter-period calculation

Let the character pair be $(h^a,h^b)$ with $0\le a,b<4$, and put $z=(a+b\tau)/4$. Use the derivative-normalized factor $i\theta_1(z)/\eta^3$. Since $8\mid N$, its total $i^N$ is one.

Here is an explicit finite carry rule for independently checking (5). In a cube with character exponents $(r_1,r_2,r_3)$, set $a_j=r_ja\bmod4$ and $b_j=r_jb\bmod4$, with residues in $\{0,1,2,3\}$. For a subset $S$ of size two or three write

\[
\sum_{j\in S}a_j=4M_S+\bar a_S,
\qquad
\sum_{j\in S}b_j=4L_S+\bar b_S.
\]

Its theta-frame transition has constant exponent $M_S+L_S-L_S\bar a_S/2$ and $\tau$ exponent $-L_S^2-L_S\bar b_S/2$, in the convention $\exp(\pi i\,\cdot)$. Add the three pair contributions and subtract the triple contribution. This is exactly the theta transition law applied to the canonical cubical section.

Applying the coefficients $(-2m,-m,-3m)$ in (5), this finite rule gives the complete Euler character

\[
\boxed{
E_0(a,b)=\eta^{-3N}\,i^{mab}\,q^{mb^2/4}
\theta_1((a+b\tau)/4)^N.}
\tag{6}
\]

The $(0,0)$ value is zero, as required by the actual trivial representation at that pair. For the second complex description, the extra cube is $B$, and two actual Euler factors change from $\chi$ to $\chi^{-1}$. Combining that cube's carry with

\[
\frac{\theta_1(z_{-1})^2}{\theta_1(z)^2}
=\exp\bigl(\pi i[aL+(b-2)L\tau]\bigr),
\qquad L=\mathbf1_{b\ne0},
\]

where $z_{-1}=(-a\bmod4+(-b\bmod4)\tau)/4$, gives

\[
\boxed{E_1(a,b)=(-1)^{a+b+ab}E_0(a,b).}
\tag{7}
\]

The ratio formula is used only off $(0,0)$; both actual Euler values vanish there. The common real orientation is unchanged because two complex planes were reversed. The finite carry calculation has been checked by exact rational arithmetic for all sixteen pairs; independent reconstruction is requested before promotion.

## Trace and lattice projection

Write

\[
\theta_1(z)=-i\sum_{k\in\mathbb Z}(-1)^k
q^{(k+1/2)^2/2}e^{2\pi i(k+1/2)z}.
\]

Using (6)–(7), the Gaussian factor completes the square, and the sum over $a$ projects onto a residue class of the integer coordinate sum. Explicitly,

\[
\eta^{2N}\tau_GE_\delta
=\frac1{\eta^N}\sum_{b=0}^3(-1)^{(m+\delta)b}
\sum_{\substack{z\in\mathbb Z^N\\
\sum_i z_i\equiv-mb-2\delta(1+b)\ ({\rm mod}\ 4)}}
q^{\lVert z+(b+2)a\rVert^2/2}.
\tag{8}
\]

The factor $1/4$ is absorbed by the four-term Fourier projection. Every commuting pair is present because $G$ is a two-group.

For the type-zero choice (4), all signs in (8) are positive. Replace $b+2$ by its residue $c$ modulo four, absorbing the resulting integral all-one vector into $z$. The condition becomes

\[
\sum_i z_i\equiv mc\pmod4.
\]

The four cosets are exactly $c(a+me_1)+K$, so

\[
\boxed{\tau_GE_{m\bmod2}=\eta^{-2N}Z_{V_{L_m}}.}
\tag{9}
\]

This derives the normalized physical character from the spectral cubical formula and the independently specified actual lattice extension.

The multiplier in (7) is $+1$ precisely when both $a,b$ are even, and $-1$ otherwise. Therefore the sum of the two normalized traces is the parity-subgroup trace:

\[
\tau_GE_0+\tau_GE_1=\tau_{\langle t\rangle}E.
\]

It follows that the other Spin choice gives

\[
\boxed{\tau_GE_{1-(m\bmod2)}
=\eta^{-2N}\left(Z_{V_{D_N^+}}-Z_{V_{L_m}}\right).}
\tag{10}
\]

For $N=24$, this predicts the two edges

\[
\phi_2(x_{s_1})=\Delta^{-2}(j-120),
\qquad
\phi_2(x_{s_0})=504\Delta^{-2}.
\tag{11}
\]

Thus parity normalization of the Spin lift alone does not select the actual bosonic vacuum. The global lift matching the actual type-zero quotient does select it in this cyclic-four example. No assertion for a general finite two-group follows until its analogous physical normalization is proved.
