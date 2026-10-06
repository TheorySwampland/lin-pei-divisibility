# The extraspecial orthogonal action and its normalized Spin lift

This note checks the actual Spin/GSO and integral String gate for

$$
E=(Q_8\times Q_8)/\langle(-1,-1)\rangle,
\qquad
\rho([a,b])x=axb^{-1}\quad(x\in\mathbb H).
$$

Take $k=12n$ copies, with $n\ge1$, giving real rank $4k=48n$. The conclusions are: there is a canonical normalized Spin lift, exactly sixteen normalized Spin lifts in total, and a faithful actual GSO quotient action of $E/\langle t\rangle\cong C_2^4$ for each. Their common integral String class vanishes exactly when $n$ is even. No quotient anomaly, holomorphic orbifold, or spectral comparison is inferred.

## Finite orthogonal group

The map $Q_8\times Q_8\to SO(4)$ has kernel exactly $\langle(-1,-1)\rangle$. Indeed, if $axb^{-1}=x$ for every quaternion $x$, then evaluation at $1$ gives $a=b$, and that quaternion must commute with every $x$, forcing $a=b=\pm1$. Thus $E$ is faithfully represented and has order $32$.

Its central element

$$
t=[-1,1]=[1,-1]
$$

acts as $-I_4$. The center and commutator subgroup of $E$ are both $\langle t\rangle$: commuting with each left quaternion forces the left component to be central, and similarly on the right. Consequently

$$
E/\langle t\rangle\cong C_2^4,
\qquad
\operatorname{Hom}(E,C_2)\cong C_2^4.
\tag{1}
$$

The two quaternion subgroups $Q_L=\{[a,1]\}$ and $Q_R=\{[1,b]\}$ embed faithfully in $E$ and intersect in $\langle t\rangle$.

## Canonical global Spin lift

Use the standard cover $\operatorname{Spin}(4)\to SO(4)$. The diagonal block homomorphism

$$
\operatorname{Spin}(4)\longrightarrow\operatorname{Spin}(4k)
$$

is obtained by multiplying the $k$ copies in mutually orthogonal real four-planes. Its value on the kernel element $-1\in\operatorname{Spin}(4)$ is $(-1)^k=1$, because $k=12n$ is even. It therefore descends to an actual homomorphism

$$
d_k:SO(4)\longrightarrow\operatorname{Spin}(4k)
\tag{2}
$$

lifting the repeated-vector representation. Its restriction along $\rho$ gives a global Spin lift $s_0:E\to\operatorname{Spin}(4k)$. Uniqueness of the lift on the connected group $SO(4)$ fixes this canonical choice.

The parity normalization is positive. A lift of $-I_4$ in one block is either sign of its Clifford volume element. The repeated-block product is therefore $(\pm1)^k$ times the global Clifford volume, hence the positive global volume because $k$ is even. In real dimension $4k=48n$, this is the volume element $\omega$ acting by $+1$ on the positive half-spin module. Thus

$$
s_0(t)=\omega.
\tag{3}
$$

This block argument does not require identifying the two half-spin conventions in a single four-dimensional block.

There are exactly sixteen lifts of the fixed orthogonal $E$ representation:

$$
s_\chi(g)=(-1)^{\chi(g)}s_0(g),
\qquad\chi\in\operatorname{Hom}(E,C_2).
\tag{4}
$$

Any two lifts differ by such a character of the central Spin kernel. Since every character kills the commutator $t$, all sixteen have the same positive parity normalization (3).

## Actual GSO action

Put $M=2k=24n$ and

$$
L=D_M^+=D_M\cup((1/2)^M+D_M),
\qquad
V=V_L=\operatorname{Fer}(4k)^{\mathrm{even}}\oplus S^+.
$$

The actual integrated current action of $\operatorname{Spin}(4k)$ on this lattice VOA has kernel $\langle\omega\rangle$. The central element $-1$ acts as the quantum involution $\tau$, equal to $+1$ on the even fermion algebra and $-1$ on its spinor extension. Therefore each lift in (4) gives an actual action

$$
A=E/\langle t\rangle\cong C_2^4
\longrightarrow\operatorname{Aut}(V),
\qquad
g_\chi(\bar e)=\tau^{\chi(e)}g_0(\bar e).
\tag{5}
$$

Every nonidentity image in $A$ is an involution, since $e^2\in\{1,t\}$ and both map trivially after GSO. The action is faithful: a nonidentity coset has a nonscalar orthogonal representative, hence acts nontrivially on the adjoint current space. The operators commute as actual VOA automorphisms because their Spin commutators lie in the killed subgroup $\langle\omega\rangle$. These statements apply to the full lattice extension, including its spinor summand.

## Quaternion restriction

The restriction of (2) to the left $SU(2)$ is its unique Spin lift for $k=12n$ defining real quaternionic copies. Consequently $s_0|_{Q_L}$ is exactly the canonical quaternion lift of [the completed actual-action gate](clifford-quaternion-actual-action-gate-2026-10-06.md).

Quaternionic conjugation $x\mapsto\bar x$ intertwines left multiplication by $a$ with right multiplication by $a^{-1}$. It reverses orientation on one real four-plane. On $k$ blocks its determinant is $(-1)^k=+1$, so it gives an orientation-preserving conjugacy and lifts to Spin. Hence the right restriction is conjugate to the same canonical quaternion lift, with the same positive global chirality and no extra quantum sign.

For even $n$, all three cyclic quotient restrictions inside each of $Q_L$ and $Q_R$ are therefore the canonical type-zero quartic branch. More precisely, their twisted lowest weight is $3n/4$ and type is $n\bmod2$.

Every character in (4) restricts to an independently chosen character on $Q_L$ and on $Q_R$, since (1) identifies the character group with the product of their two-dimensional character groups. A nonzero restriction changes exactly two of that quaternion subgroup's three cyclic branches to the other Spin choice, whose twisted minimum is $(3n+1)/4$ and type is $n+1\bmod2$. Thus, for even $n$, the canonical lift is the only one among the sixteen whose left and right quaternion restrictions are all of cyclic type zero. This does not assert that those six cyclic restrictions settle the full $A$ anomaly.

## Integral String class of the canonical lift

Let $W=\rho_{\mathbb C}$ be the complexification of the oriented real four-plane representation. Its determinant is canonically one, so $SO(4)\to SU(4)$ gives a Spin lift of the real representation underlying $W$. That underlying real representation is two copies of $\rho$. Grouping the $k$ copies into pairs therefore constructs a lift through $SU(2k)$, and uniqueness on connected $SO(4)$ identifies it with (2).

The integral special-unitary identity $\lambda=-c_2$ now gives

$$
\lambda(s_0)
=-c_2\!\left(W^{\oplus k/2}\right)
=-\frac{k}{2}c_2(W)
=\frac{k}{2}p_1(\rho)
=6n\,p_1(\rho).
\tag{6}
$$

This computes the actual integral class; no division of a torsion class in $H^4(BE;\mathbb Z)$ is used.

The class $p_1(\rho)$ has exact order four on the full group $E$. The upper bound follows from exterior square. The central parity element acts trivially on $\Lambda^2\rho$, so this representation factors through the elementary abelian quotient $A$. It splits as real sign lines. After complexification, their first Chern classes have order dividing two, and hence the second Chern class of their sum is killed by two. Thus

$$
2p_1(\Lambda^2\rho)=0.
$$

The integral Chern-class identity for a complex rank-four bundle is

$$
c_2(\Lambda^2W)=2c_2(W)+3c_1(W)^2.
$$

Here $c_1(W)=0$. Complexification commutes with exterior square, so this gives the integral identity

$$
p_1(\Lambda^2\rho)=2p_1(\rho).
$$

Consequently $4p_1(\rho)=0$ on $BE$. This is a full-group relation, not merely a restriction calculation.

For exactness, restrict to $Q_L$. There $\rho$ is the realification of the defining complex two-dimensional quaternion representation $U$, and

$$
p_1(\rho)|_{BQ_L}=-2c_2(U).
$$

The class $c_2(U)$ has order eight, as proved by the free $S^3$-action Gysin sequence in the quaternion gate. The restriction therefore has exact order four, establishing

$$
\operatorname{ord}_{H^4(BE;\mathbb Z)}p_1(\rho)=4.
\tag{7}
$$

Equations (6) and (7) imply that the canonical lift is String exactly when $n$ is even. For odd $n$, its class is nonzero of order two. In particular, there is no additional full-group obstruction at $n=2$ hidden from the two quaternion restrictions.

## Other lift and scope

All sixteen Spin choices have the same integral $\lambda$. The central-multiplication lemma proved in the quaternion gate applies: for $\mu:\operatorname{Spin}(4k)\times C_2\to\operatorname{Spin}(4k)$, one has $\mu^*\lambda=\operatorname{pr}_1^*\lambda$. There is no mixed degree-four term because $B\operatorname{Spin}(4k)$ is three-connected, and the central restriction of $\lambda$ is zero, as checked through $\operatorname{Spin}(3)=SU(2)$ with pullback $-2c_2$. Applying the lemma to $(s_0,\chi)$ gives

$$
\lambda(s_\chi)=6n\,p_1(\rho)
\qquad\text{for all sixteen characters }\chi.
$$

Thus every normalized Spin lift is String for even $n$, and none is String for odd $n$. No uniqueness or preferred representative of a String trivialization on $BE$ is asserted.

The actual normalized Spin lift, its classification, the actual GSO quotient action, both quaternion restrictions, and the full integral String class have been settled. Full quotient anomaly, coherent holomorphic extension, and spectral or physical trace comparison remain outside this note.
