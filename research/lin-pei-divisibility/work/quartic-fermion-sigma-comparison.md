# Quartic fermion sigma comparison

For the scalar quarter-turn action of $C_4$ on $N=8m$ complex fermions, the Spin lift whose residual bosonic involution has type zero gives a sigma Euler character equal to the actual fermion trace, pointwise after the standard parity shifts. Its normalized trace is the character of an explicit even unimodular lattice VOA. The other parity-normalized Spin lift also admits a String trivialization, but gives the difference between the parity-bosonized character and that lattice character. Thus parity normalization and the vanishing String obstruction alone do not select the actual bosonic vacuum.

The proof below uses the algebraic cubical spectral recipe and an independently constructed physical centralizer action. It does not infer a physical trace from a categorical object equivalence. This is a theorem for a concrete nonbinary two-group; the resulting lattices remain framed, so it does not enlarge the proved class of VOAs in the universal Lin–Pei problem. The companion [odd-holonomy obstruction](odd-holonomy-sigma-obstruction.md) explains why the same Borel trace cannot be extended directly to arbitrary mixed-order groups.

The candidate calculation and pointwise comparison passed independent spectral and physical derivations and the research lead's complete review. The assembled saved-file gate is recorded in the final review paragraph.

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
v=\tfrac14(1^N),\qquad
K=\{z\in\mathbb Z^N:\sum_i z_i\equiv0\pmod4\},
\qquad
L_m=K+\mathbb Z(v+me_1).
\tag{2}
\]

The lattice $K$ has determinant sixteen. The new vector belongs to $K^*$, has order four modulo $K$, and has squared norm $m(m+1)\in2\mathbb Z$. Thus $L_m$ is positive definite even unimodular.

The parity bosonization is $V_{D_N^+}$ with $D_N^+=D_N\cup((1/2)^N+D_N)$. The quotient action induced by $s_\delta$ is

\[
g_\delta=\exp(2\pi i(v+\delta e_1)(0)),\qquad\delta\in\{0,1\}.
\tag{3}
\]

Its twisted minimum is $(m+\delta)/4$, so its order-two type is $m+\delta\pmod2$. Exactly

\[
\delta\equiv m\pmod2
\tag{4}
\]

gives a type-zero actual cyclic orbifold. For that choice, the fixed lattice is $K\cup((1/2)^N+2\delta e_1+K)$, and the integral twisted sectors are the two odd-flux cosets of (2). Hence the actual quotient orbifold is $V_{L_m}$. The actual-action and lattice assertions at $N=24$ are independently proved in [the complete physical construction](../msg/fusion-quartic-gso-orbifold-2026-10-06.md). The same shifted-set calculation proves the general case: writing $D_\delta=\{z\in\mathbb Z^N:\sum z_i=\delta\pmod2\}$, the twisted momenta are $(v+D_\delta)\cup(-v+D_\delta)$. Integral weight requires $\delta=m\pmod2$; in the positive and negative halves it selects coordinate sums $m$ and $-m$ modulo four, respectively. These are the odd cosets of (2). The explicit lattice extension supplies the actual products. Uniqueness as the cyclic orbifold follows by the scalar two-cocycle argument on $C_2$, since $H^2(C_2;\mathbb C^\times)=0$.

For $N=24$, $m=3$, equation (2) is $K+\mathbb Z(v-e_1)$. It has 552 integer $A_{23}$ roots and 24 roots in each odd-flux coset, hence $\dim(V_{L_3})_1=624$. It is the $A_{24}$ Niemeier lattice VOA. All these $L_m$ remain framed: the block-diagonal order-four Hadamard rows have norm four and coordinate sums divisible by four, so supply a full norm-four frame already inside $K$. The purpose here is a first nonbinary spectral/physical comparison, not a new unframed divisibility example.

## Specified cubical lift

In $R(C_4)$ use the cubic generators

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

The canonical cubical sections specify complex lifts and the sigma Thom classes. There is no further $H^3$ choice for either representation. As in [the proved complex spectral recipe](complex-sigma-clifford-comparison.md#spectral-euler-evaluation), negative coefficients invert only unit sections of invertible lines. The actual Euler inclusion is applied only after assembling the Thom section, so cube factors at zero torsion points are not divided as numerical theta values.

## Quarter-period calculation

Let $E_\delta(a,b)$ denote the spectral HKR evaluation of the actual sigma Euler class for the globally supplied Spin lift $s_\delta$ and its unique String class. The character pair is $(h^a,h^b)$ with $0\le a,b<4$; put $z=(a+b\tau)/4$. Use the derivative-normalized factor $i\theta_1(z)/\eta^3$. Since $8\mid N$, its total $i^N$ is one.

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

The ratio formula is used only off $(0,0)$; both actual Euler values vanish there. The common real orientation is unchanged because two complex planes were reversed. The quarter-period phase has been independently reconstructed from the theta transition for all sixteen pairs. Its dependence on $m$ is linear. At zero torsion, the statement follows from the actual Euler inclusion after assembling the unit cubical section; no numerical division by a zero theta value is used.

## Physical centralizer and pointwise comparison

Put $c_m=v+me_1$. On the sector $\mathcal H_j$ with momenta $p=z+jv$, $z\in\mathbb Z^N$, define

\[
\Phi_j(h)|_p=e^{2\pi i(c_m,p)}
=i^{S+3mj},\qquad S=\sum_i z_i.
\tag{P1}
\]

The Heisenberg oscillator part is fixed. Since $c_m-v=me_1$ pairs integrally with the original fermion lattice, this operator implements its original $h$ action. It has order four on every sector. Its phases multiply under momentum addition, providing the compatible centralizer system in the lattice realization. Invariants have $S=mj\pmod4$ and are precisely the momentum coset $jc_m+K$. Under Li's convention, $\mathcal H_j$ is the $h^{-j}$-twisted module; the inversion only fixes the holonomy label.

On the parity-twisted sector $j=2$, formula (P1) is $(-1)^m i^S$. The canonical $SU$ Spin lift acts by $i^S$, because $(v,(1/2)^N)=m$ is integral. Hence this is exactly the Spin lift $s_{m\bmod2}$, the same one selected by the type-zero bosonic quotient. At $m=3$, it is the independently constructed action $i^{S+j}$ from the physical construction.

The action also agrees with the normalized bosonic twisted projection. Write $\beta=v+\delta e_1$ with $\delta=m\pmod2$, and express a quotient-twisted momentum as $p=x-\beta$, $x\in D_N^+$. Since $c_m-\beta=(m-\delta)e_1$ pairs integrally with $D_N^+$,

\[
 e^{2\pi i(c_m,p)}
 =e^{2\pi i(\beta,x)}e^{-2\pi i(c_m,\beta)}.
\]

Here $(c_m,\beta)=(3m+\delta)/4+m\delta$ and $\beta^2/2=(m+3\delta)/4$, so their sum is the integer $m+\delta+m\delta$. Also $2(\beta,x)$ is integral. Therefore this scalar is exactly $e^{2\pi iL_0^{\rm tw}}$. Its invariant subspace is the integral-weight twisted part. Thus the normalization on the odd sectors is fixed as well as its restriction to the Ramond sector.

Expanding the theta-one factor in (6) and completing the square gives, before averaging,

\[
\eta^{2N}E_\delta(a,b)
=\frac1{\eta^N}\sum_{z\in\mathbb Z^N}
 i^{(a+2)S+mab+2\delta(a+b+ab)}
 q^{\|z+(b+2)v\|^2/2}.
\tag{P2}
\]

Here $(-i)^N=1$, and the temporal Fourier contribution of $N/2=4m$ is trivial. Put $j=b+2$ and $k=a+2$ modulo four. The actual trace defined by (P1) is

\[
F_{j,k}=\operatorname{Tr}_{\mathcal H_j}
 \bigl(\Phi_j(h)^kq^{L_0-N/24}\bigr)
=\frac1{\eta^N}\sum_z
 i^{(a+2)S+3m(a+2)(b+2)}
 q^{\|z+(b+2)v\|^2/2}.
\tag{P3}
\]

Reducing $j$ by four translates $z$ by the all-one vector, whose sum $N=8m$ leaves the phase unchanged. The constant exponent in (P2) minus that in (P3) is, modulo four,

\[
2(\delta-m)(a+b+ab).
\]

It vanishes for $\delta=m\pmod2$. Therefore the comparison is pointwise:

\[
\boxed{\eta^{2N}E_{m\bmod2}(a,b)=F_{b+2,a+2}.}
\tag{P4}
\]

These are the common parity shifts of the spatial and temporal holonomies. Thus the averaged comparison below contains no unspecified phase whose cancellation is assumed only after summation.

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
q^{\lVert z+(b+2)v\rVert^2/2}.
\tag{8}
\]

The factor $1/4$ is absorbed by the four-term Fourier projection. Every commuting pair is present because $G$ is a two-group.

For the type-zero choice (4), all signs in (8) are positive. Replace $b+2$ by its residue $c$ modulo four, absorbing the resulting integral all-one vector into $z$. The condition becomes

\[
\sum_i z_i\equiv mc\pmod4.
\]

The four cosets are exactly $c(v+me_1)+K$, so

\[
\boxed{\tau_GE_{m\bmod2}=\eta^{-2N}Z_{V_{L_m}}.}
\tag{9}
\]

This also follows directly from (P4), since both index shifts permute the sixteen pairs and $\tfrac14\sum_{j,k}F_{j,k}$ projects every physical sector onto its selected lattice coset.

The multiplier in (7) is $+1$ precisely when both $a,b$ are even, and $-1$ otherwise. Therefore the sum of the two normalized traces is the parity-subgroup trace:

\[
\tau_GE_0+\tau_GE_1=\tau_{\langle t\rangle}E.
\]

Direct half-period substitution in (6) identifies that parity trace with $(\theta_2^N+\theta_3^N+\theta_4^N)/(2\eta^{3N})=\eta^{-2N}Z_{V_{D_N^+}}$. It follows that the other Spin choice gives

\[
\boxed{\tau_GE_{1-(m\bmod2)}
=\eta^{-2N}\left(Z_{V_{D_N^+}}-Z_{V_{L_m}}\right).}
\tag{10}
\]

For $N=24$, put $x_{s_\delta}=\tau_Ge_\sigma(\rho,s_\delta)$. This gives the two edges

\[
\phi_2(x_{s_1})=\Delta^{-2}(j-120),
\qquad
\phi_2(x_{s_0})=504\Delta^{-2}.
\tag{11}
\]

Thus parity normalization of the Spin lift alone does not select the actual bosonic vacuum. The global lift matching the actual type-zero quotient does select it in this cyclic-four example. No assertion for a general finite two-group follows until its analogous physical normalization is proved.

## Quotient anomaly and scope

The first lift at $N=24$ induces an involution with twisted weights in $3/4+(1/2)\mathbb Z$, so there is no integral-weight twisted summand for the ordinary bosonic cyclic extension. This is compatible with both supplied global String trivializations: inflation along $C_4\to C_2$ sends the degree-two generator to twice a generator, hence sends its square to zero in $H^4(BC_4;\mathbb Z)$. A nonzero anomaly on the bosonic quotient can disappear on the fermionic parity extension. The Spin action on the selected GSO sector and its normalized twisted projection are therefore material data.

For the original central charge $N=24n$, the factor in (9) is $\eta^{-48n}=\Delta^{-2n}$. The sigma trace lies in the already established height-two integral image and therefore gives the expected two-primary divisibility for these actual orbifolds. Their explicit Hadamard frame already puts them inside the completed framed theorem. Neither the pointwise comparison nor the example supplies a theorem for an arbitrary finite two-group or for an arbitrary holomorphic VOA.


## Review

The [independent spectral audit](../msg/modular-c4-spectral-audit-2026-10-06.md) reconstructed every quarter-period carry, both cubical Euler classes, the Fourier projection, and the pointwise phase. The [independent physical review](../msg/fusion-review-general-quartic-comparison-2026-10-06.md) checked the actual construction for every $m$, its normalized centralizer action, and the pointwise comparison; its separate lattice second read also passed. The [research lead's candidate review](../msg/root-cyclic-four-comparison-review-2026-10-06.md) passed the complete candidate and pointwise derivation. The author read this assembled note in full and found no missing phase, eta factor, or scope condition. Both independent reviewers then read the assembled note in full and passed its saved-file gate.
