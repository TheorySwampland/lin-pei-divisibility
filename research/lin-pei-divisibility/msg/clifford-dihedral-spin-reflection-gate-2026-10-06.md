# Dihedral Spin choice and the reflection orbifold lattice

This note checks the actual Spin/GSO action and both reflection orbifolds in `root-dihedral-fermion-next-2026-10-06.md`. All four Spin lifts are parity-normalized. Choosing the rotation character to be $n\bmod2$ gives two lifts whose three cyclic quotient restrictions have type zero, and those two global actions are conjugate. The reflection orbifold lattices are the proposed discriminant extensions; changing the quantum sign gives an isometric lattice, and in fact a conjugate actual involution. Global String and spectral comparison are not asserted here.

## Actual special-unitary lift

Let

$$
G=D_8=\langle r,s:r^4=s^2=1,\ srs=r^{-1}\rangle,
\qquad t=r^2.
$$

Write $P$ for its defining real plane, with $r$ a quarter-turn and $s$ a reflection. Put $m=12n$. The representation under consideration is $P^{\oplus2m}$, of real dimension $4m=48n$. Equivalently, it is the underlying real representation of

$$
U^{\oplus m},\qquad U=P\otimes_{\mathbb R}\mathbb C.
$$

The determinant of $U$ is the reflection character. Since $m$ is even, the repeated complex representation has determinant one and gives a homomorphism $G\to SU(2m)$. The simply connected special-unitary group has its canonical lift to $\operatorname{Spin}(4m)$, giving an actual homomorphism $s_0:G\to\operatorname{Spin}(4m)$, with all the dihedral relations satisfied exactly.

The complexification identification respects the chosen total real orientation: on one real plane the interleaving of its real and imaginary copies has sign $-1$, but there are $m$ such pairs and $m$ is even. The central element $t$ acts on $\mathbb C^{2m}$ as $-I_{2m}$. Its special-unitary Spin lift acts as $+1$ on even exterior spinors and $-1$ on odd exterior spinors. With $2m=24n$, it is precisely the positive volume element $\omega$ used in positive GSO. Thus $s_0(t)=\omega$.

The four lifts of this fixed orthogonal action are

$$
s_{\varepsilon_r,\varepsilon_s}(g)
=(-1)^{\ell(g)}s_0(g),
\qquad
\ell(r)=\varepsilon_r,\quad\ell(s)=\varepsilon_s,
\quad(\varepsilon_r,\varepsilon_s)\in\mathbb F_2^2.
\tag{1}
$$

Indeed, two lifts differ by a character of $G$, and $G_{\mathrm{ab}}\cong C_2^2$. Every character kills $t=r^2$, so all four have the same positive parity normalization.

Let

$$
L=D_{2m}^+,
\qquad V=V_L=\operatorname{Fer}(4m)^{\mathrm{even}}\oplus S^+.
$$

The actual current zero-mode Spin action on $V$ kills $\omega$ and sends the scalar Spin kernel element $-1$ to the quantum involution $\tau$. Hence each lift in (1) induces a faithful actual action of

$$
A=G/\langle t\rangle\cong C_2^2
$$

on the full VOA. The actions differ by $q_\ell(\bar g)=\tau^{\ell(g)}q_0(\bar g)$. Faithfulness already follows on the current algebra, because the only scalar matrices in the defining orthogonal $D_8$ action are $1$ and $t$.

## Rotation branch

In a complex chart diagonalizing $r$, its matrix on each copy of $U$ has eigenvalues $i,-i$. Thus its actual GSO action has inner parameter

$$
a_r=(1/4,-1/4)^m.
$$

The negative coordinates can be reversed by an even signed Weyl permutation because $m$ is even, conjugating this to $(1/4)^{2m}$ without a quantum sign. It is therefore the canonical quartic $s_0$ branch, whose twisted minimum is $3n/4$ and cyclic type is $n\bmod2$. Multiplying by $\tau$ gives the other branch, with minimum $(3n+1)/4$ and the opposite type. Consequently the good rotation choice is exactly

$$
\varepsilon_r=n\pmod2.
\tag{2}
$$

This selects two of the four Spin lifts, with $\varepsilon_s$ still free.

## Actual reflection parameter

The canonical reflections $s$ and $rs$ are conjugate under the connected real rotation group of the defining plane, repeated in all copies. That conjugating group lies in $SU(2m)$, so its Spin lift conjugates their full GSO actions with no extra character.

A special-unitary change of basis diagonalizes either canonical reflection with $m$ positive and $m$ negative complex eigenvalues. Reorder those coordinates into two blocks of size $m$ and put

$$
b=(0^m,(1/2)^m),\qquad b_\delta=b+\delta e_1,
\qquad\delta\in\{0,1\},
\tag{3}
$$

where $e_1$ is in the zero-shift block. The canonical special-unitary lift is exactly the exponential with parameter $b$. To check its central sign, make the torus path traceless by replacing $b$ with $b-(m/2)e_1$. This changes its Spin endpoint by $(-1)^{m/2}=(-1)^{6n}=+1$. Therefore the two reflection branches on the actual VOA are

$$
g_\delta=\exp(2\pi i b_\delta(0)),
\qquad g_1=\tau g_0.
\tag{4}
$$

Both have exact order two: $2b\in D_{2m}$ and $2b_1\in D_{2m}$, while their action on a root exponential using one coordinate from each block is nontrivial. For a global character (1), the branches of $s$ and $rs$ have respectively $\delta=\varepsilon_s$ and $\delta=\varepsilon_r+\varepsilon_s$ in conjugate charts.

## Twisted minimum and projection

Li's inner-automorphism construction, recalled in [Chigira–Lam–Miyamoto, Proposition 3.1](https://arxiv.org/html/2104.03098v2#S3.SS1), gives physical momenta $L-b_\delta$, equivalently $L+b_\delta$ because $2b_\delta\in L$. Every vector in this shifted lattice has exactly $m$ half-integral coordinates and $m$ integral coordinates. Hence its squared norm is at least $m/4$.

The bound is attained for either $\delta$. Choosing the signs of the half-integral coordinates gives the required parity in the integer or spinor lattice coset; changing one sign changes that parity without changing the norm. This also compensates the extra $e_1$ when $\delta=1$. Therefore

$$
\rho(g_\delta)=\frac{m}{8}=\frac{3n}{2},
\qquad
4\rho(g_\delta)=6n\equiv0\pmod2.
\tag{5}
$$

Both reflection branches have type zero for every positive $n$. Together with (2), this proves that both selected global Spin lifts have all three cyclic quotient restrictions of type zero, without independently changing any local Spin lift.

The actual integral-weight projection includes a definite scalar. In the $\Delta(-b_\delta,z)$ realization on old momentum $x\in L$, write

$$
g_{\mathrm{bare},\delta}|_x=\exp(2\pi i(b_\delta,x)).
$$

Here $b_\delta^2/2=3n/2+\delta/2$ and the old lattice weights are integral. Thus the normalized twisting action is

$$
\Phi_\delta(g_\delta)
=e^{2\pi iL_0^{\mathrm{tw}}}
=(-1)^{n+\delta}g_{\mathrm{bare},\delta}.
\tag{6}
$$

The inverse pairing phase equals the displayed bare phase because its eigenvalues are $\pm1$. Its invariant space is exactly the integral-weight twisted summand used below. Equation (6) is a physical cyclic-sector normalization, not a comparison with a String transgression.

## Discriminant description

Let $D=D_m$ and $K=D\perp D$. Use the discriminant labels

$$
0=D,\qquad v=e_1+D,\qquad
s=(1/2)^m+D,\qquad c=s+v.
$$

Their discriminant conformal weights are

$$
q(0)=0,\quad q(v)=\frac12,\quad
q(s)=q(c)=\frac{m}{8}=\frac{3n}{2}\pmod1.
\tag{7}
$$

The original lattice has diagonal glue

$$
L/K=\{00,vv,ss,cc\}.
\tag{8}
$$

For the canonical reflection $g_0$, the fixed lattice has labels $\{00,ss\}$. Indeed, on an integer momentum its sign is determined by the parity of the second block's coordinate sum, and on a half-integer momentum the additional contribution $m/4=3n$ is integral. Thus $00$ and $ss$ are fixed, while $vv$ and $cc$ are negated. Its entire twisted momentum set has labels

$$
(L+b)/K=\{0s,s0,vc,cv\}.
\tag{9}
$$

For the quantum-sign alternative $g_1$, the fixed labels are $\{00,cc\}$, and its twisted momentum labels are

$$
(L+b_1)/K=\{0c,c0,vs,sv\}.
\tag{10}
$$

These identities follow by adding the labels $0s$ and $vs$, respectively, to the four original labels in (8).

## Actual reflection orbifold

When $n$ is odd, (7) assigns weight $1/2$ modulo one to all three nonzero discriminant labels. The integral twisted labels in (9) are $vc$ and $cv$. Adding them to the fixed labels gives

$$
\Lambda_{\mathrm{odd}}/K
=\{00,ss,vc,cv\}.
\tag{11}
$$

This is an isotropic subgroup of order four in the discriminant group of $K$. Its extension is an even unimodular positive-definite lattice of rank $2m=24n$. The other reflection branch gives

$$
\Lambda_{\mathrm{odd}}'/K
=\{00,cc,vs,sv\}.
\tag{12}
$$

When $n$ is even, $s$ and $c$ have integral discriminant weight. The integral twisted labels in (9) are $0s$ and $s0$. Consequently

$$
\Lambda_{\mathrm{even}}/K
=\{00,ss,0s,s0\},
\qquad
\Lambda_{\mathrm{even}}=D_m^+\perp D_m^+.
\tag{13}
$$

The other branch uses $c$ instead of $s$ in both factors:

$$
\Lambda_{\mathrm{even}}'/K
=\{00,cc,0c,c0\}.
\tag{14}
$$

The fixed VOA is the lattice VOA of the indicated two-coset fixed lattice because the inner reflection fixes all Heisenberg oscillators. The selected integral-weight twisted space is exactly the other two-coset module in (11)–(14). Each full lattice VOA supplies coherent extension products. As an extension of that fixed lattice VOA, it is the actual type-zero cyclic orbifold: the nontrivial simple-current intertwining space is one dimensional, and coherent scalar multiplication choices are equivalent by rescaling the nontrivial summand. Thus (11) and (13) describe actual bosonic orbifolds, rather than only formal theta sums.

## Quantum sign and global conjugacy

Changing the sign of one coordinate in each $D_m$ factor exchanges $s$ and $c$ in both discriminant groups, fixes $0,v$, and maps (11) to (12) and (13) to (14). Hence the two candidate orbifold lattices are isometric for each $n$.

There is a stronger statement already on the original VOA. The same simultaneous sign change is an even signed Weyl isometry of $D_{2m}^+$, so it preserves $L$. It sends $b$ to $b-e_j$ for a coordinate in its half-shift block, and the extra integer coordinate changes the actual exponential by $\tau$. It therefore conjugates $g_0$ to $g_1$ on the whole VOA. The equality of the two reflection orbifold characters does not depend on an unverified lift of a discriminant-label permutation.

The two global Spin lifts with the good rotation choice (2) are also conjugate. Return to the original $2m$ defining real planes. Let $T$ be minus the identity on one such plane and the identity elsewhere. It lies in $SO(4m)$ and commutes with the entire orthogonal $D_8$ action. Choose its Spin lift $u=e_1e_2$, the oriented Clifford bivector of that plane, and write $R=s_0(r)$, $S=s_0(s)$. Rotation preserves that plane's orientation and reflection reverses it, so

$$
RuR^{-1}=u,\qquad SuS^{-1}=-u.
$$

Equivalently,

$$
uRu^{-1}=R,\qquad uSu^{-1}=-S.
\tag{15}
$$

Thus conjugation by $u$ changes $\varepsilon_s$ and leaves $\varepsilon_r$ fixed. It conjugates the two good normalized global lifts and therefore their actual $A$ actions. Its square is the scalar Spin element $-1$, so its VOA image has square $\tau$; this causes no obstruction to using it as a conjugating automorphism.

The actual group, normalized Spin choices, reflection minima and projections, and both reflection orbifold lattices are settled. No full quotient anomaly, global String-trivialization restriction, or spectral comparison is asserted in this constituent note.
