# Quaternion Spin choice and the omitted physical trace

This note checks the actual-group and physical-sector gate proposed in `root-quaternion-comparison-next-2026-10-06.md`. For even $n$, the canonical quaternion action has a parity-normalized String lift, induces a faithful actual $C_2^2$ action on $V_{D_{24n}^+}$, and restricts on all three cyclic subgroups to the type-zero choice of the completed quartic calculation. The physical traces for the six ordered independent nontrivial quotient pairs vanish. No full quotient anomaly or coherent noncyclic orbifold is inferred here.

## Actual quaternion action

Put $r=12n$ and $M=2r=24n$. On each copy of $\mathbb C^2$, use

$$
I=\begin{pmatrix}i&0\\0&-i\end{pmatrix},\qquad
J=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\qquad
K=IJ.
$$

These generate the defining $Q_8\subset SU(2)$ representation. Repeat it $r$ times to obtain $Q_8\subset SU(M)\subset SO(2M)$. The central element $t=-1\in Q_8$ acts as $-I_{2M}$, the original fermion parity.

The simply connected homomorphism $SU(2)\to SO(2M)$ has a unique lift to $\operatorname{Spin}(2M)$. On its half-spin modules the restricted action is the even and odd exterior algebra action of $SU(M)$ on $\mathbb C^M$. Therefore the lift of $t$ acts as $+1$ on positive chirality and $-1$ on negative chirality. With the complex orientation and $M=24n$, it is the positive volume element $\omega$, which projects to $-I_{2M}$.

Let

$$
D=D_M,\qquad s=(1/2)^M,\qquad L=D_M^+=D\cup(D+s),
\qquad V=V_L=V_D\oplus S^+.
$$

The actual Spin zero-mode action on this holomorphic lattice VOA has kernel $\langle\omega\rangle$. Its other central element $-1\in\operatorname{Spin}(2M)$ acts as the quantum involution $\tau$, equal to $+1$ on $V_D$ and $-1$ on $S^+$. Consequently the specified quaternion action descends to an actual action

$$
\overline Q=Q_8/\langle t\rangle\cong C_2^2
\longrightarrow\operatorname{Aut}(V).
\tag{1}
$$

It is faithful. A nontrivial quaternion coset has a noncentral orthogonal representative, so its action on the adjoint current algebra in $V_D$ is nontrivial. Each of its three nonidentity images is an involution, since the corresponding Spin square is $\omega$. The commutator of the lifted $I$ and $J$ is also $\omega$, and hence their actual bosonic images commute. There is no remaining quantum $\tau$ in that commutator.

## Three cyclic restrictions

In the displayed chart for $I$, its actual bosonic image is

$$
g=\exp(2\pi i\,a(0)),\qquad
a=(1/4,-1/4)^r.
\tag{2}
$$

Here $2a=s+d$ with $d=(0,-1)^r\in D$, because $r=12n$ is even. Thus $2a\in L$, as required for the quotient action to have order two.

Reverse the complex orientation on the second coordinate plane in each of the $r$ pairs. There are an even number of these plane reversals. Their real orthogonal product lies in $SO(2M)$, and on the Cartan lattice it is an even signed Weyl permutation of $D_M$. It preserves the selected spinor coset and sends $a$ exactly to

$$
A=(1/4)^M.
$$

Conjugation of the actual Spin exponential therefore takes the canonical lift of $I$ to the uniform quartic lift $s_0$; there is no extra central Spin sign. The quaternion elements $I,J,K$ are conjugate in $SU(2)$, so this applies to all three order-four subgroups simultaneously, using restrictions of the one global Spin homomorphism.

The uniform quartic calculation scales directly to this rank. Set $O=D+e_1$. Since $(1^M)\in D$, one has

$$
A+L=(A+D)\cup(-A+D),\qquad
(A+e_1)+L=(A+O)\cup(-A+O).
$$

The first shift has minimum squared norm $M/16$; the second requires one odd coordinate correction and has minimum squared norm $M/16+1/2$. Thus the two uniform quotient lifts have

$$
\rho(s_0)=\frac{M}{32}=\frac{3n}{4},\qquad
\rho(s_1)=\frac{3n+1}{4},
$$

and their involution types are respectively

$$
4\rho(s_0)\equiv n\pmod2,\qquad
4\rho(s_1)\equiv n+1\pmod2.
\tag{3}
$$

Therefore, for even $n$, all three restrictions of the canonical quaternion action are the type-zero quartic choice $s_0$. This is a restriction statement about actual actions, rather than a selection made separately on the three cyclic subgroups.

## Other Spin lifts

All lifts of the same orthogonal $Q_8$ action are

$$
s_\chi(q)=(-1)^{\chi(q)}s_0(q),
\qquad
\chi\in\operatorname{Hom}(Q_8,C_2)\cong C_2^2.
\tag{4}
$$

Every such character kills the central commutator $t$, so all four lifts retain the normalization $t\mapsto\omega$. On the actual bosonic quotient they give

$$
g_\chi(\bar q)=\tau^{\chi(q)}g_0(\bar q).
\tag{5}
$$

These are still faithful actual $C_2^2$ actions, with involutory generators and the same action on the even fermion algebra. A nonzero character is negative on exactly two of the three nontrivial quotient elements. Accordingly, for even $n$, it replaces exactly two of the three cyclic restrictions by $s_1$, whose type is one by (3). Only the canonical lift has all three cyclic restrictions of type zero. This does not by itself compute the full quotient anomaly.

## Integral String class

Let $E$ denote the defining complex two-dimensional $Q_8$ bundle. Its $c_2$ generates $H^4(BQ_8;\mathbb Z)\cong\mathbb Z/8$. One direct verification uses the unit sphere bundle of $E$: the action on $S^3$ is free, so its homotopy quotient is $S^3/Q_8$. In the oriented sphere-bundle Gysin sequence, the map

$$
H^3(S^3/Q_8;\mathbb Z)\longrightarrow H^0(BQ_8;\mathbb Z)
$$

is multiplication by the covering degree eight. The Euler class is $c_2(E)$, and the next term is $H^4(S^3/Q_8;\mathbb Z)=0$. This gives the stated cyclic group and generator. The preceding part of the same sequence gives $H^3(BQ_8;\mathbb Z)=0$.

The canonical lift factors through $SU(M)$, and $c_1(E)=0$. Therefore

$$
\lambda(s_0)=-c_2(E^{\oplus r})
=-12n\,c_2(E)\in\mathbb Z/8.
\tag{6}
$$

It vanishes exactly when $n$ is even.

For completeness, all four Spin choices in (4) have the same integral class, not merely the same Pontryagin class. Let $\mu:\operatorname{Spin}(2M)\times C_2\to\operatorname{Spin}(2M)$ multiply by the central kernel element $-1$. Since $B\operatorname{Spin}(2M)$ is three-connected,

$$
H^4(B\operatorname{Spin}(2M)\times BC_2;\mathbb Z)
=\mathbb Z\{\lambda\}\oplus\mathbb Z/2\{u^2\},
$$

with no mixed term. The restriction of $\lambda$ to this central $C_2$ is zero. To verify that assertion integrally, use $\operatorname{Spin}(3)=SU(2)\subset\operatorname{Spin}(2M)$. Its projected real three-plane is the adjoint representation, with $p_1=-4c_2$, so its integral pullback of $\lambda$ is $-2c_2$. On the central $C_2$, the defining complex representation is two sign lines and $c_2=u^2$, giving $-2u^2=0$. It follows that

$$
\mu^*\lambda=\operatorname{pr}_1^*\lambda.
$$

Pulling back along $(s_0,\chi)$ proves $\lambda(s_\chi)=\lambda(s_0)$ for every character. Thus for even $n$ all four normalized Spin choices are String, although three of their quotient actions have two cyclic type-one restrictions. Since $H^3(BQ_8;\mathbb Z)=0$, each specified Spin lift has one equivalence class of String trivializations. No preferred cochain representative is asserted.

## Nonliftable quotient pair

Let $g$ and $f$ be the actual quotient images of $I$ and $J$ for the canonical action. They commute on $V$, but their orthogonal lifts have commutator $t$ and do not form a commuting pair in $Q_8$.

Use the chart (2). In the inner-automorphism twisted-module construction, the unique irreducible $g$-twisted $V$-module has physical Heisenberg charges

$$
p=x-a,\qquad x\in L.
\tag{7}
$$

Here the shift follows [Chigira–Lam–Miyamoto, Proposition 3.1](https://arxiv.org/html/2104.03098v2#S3.SS1). The action of $f$ on the Cartan Heisenberg algebra is the permutation $w$ swapping the two coordinates in every pair. The minus sign in the matrix $J$ affects intertwiner phases but not this Cartan action. In particular, $wa=-a$.

Because $f$ centralizes $g$ in the actual VOA automorphism group, twisting the $g$-twisted module by $f$ again gives a $g$-twisted module. Uniqueness supplies an actual centralizer intertwiner $T_f$, determined up to scalar. Its conjugation relation with the twisted Heisenberg zero modes forces

$$
T_f:\mathcal F_p\longrightarrow\mathcal F_{wp},
$$

where $\mathcal F_p$ denotes the full oscillator space of physical charge $p$. Equivalently, the old lattice label changes by

$$
x\longmapsto wx+2a.
\tag{8}
$$

This is a valid map of $L$ because $wL=L$ and $2a\in L$. In fact, $2a$ lies in its spinor coset, so (8) exchanges the integer and half-integer old lattice cosets. Those two old cosets must not be treated as separately stable under $T_f$.

There is no fixed physical charge. If $wp=p$, each pair would satisfy

$$
x_{2\ell-1}-x_{2\ell}=\frac12.
\tag{9}
$$

For $x\in D$, that difference is an integer; for $x\in D+s$, it is also an integer. Equation (9) is impossible in both cases.

The intertwiner preserves $L_0$. Each finite conformal-weight space splits into physical-charge blocks, which $T_f$ permutes with no fixed block. Its trace consequently vanishes weight by weight:

$$
\boxed{\operatorname{Tr}_{V(g)}\!\left(T_fq^{L_0-M/24}\right)=0.}
\tag{10}
$$

This proves vanishing on the actual twisted module, not only on its oscillator basis. Multiplying $T_f$ by any scalar leaves the conclusion unchanged, so no unresolved centralizer normalization can turn this omitted-pair trace into a nonzero term.

For even $n$, the canonical cyclic type-zero splitting is the splitting by conformal weight modulo one; its integral piece is a sum of the same charge blocks and is $T_f$-stable. Equation (10) remains zero after restriction to that piece, or to the complementary eigenspace of the normalized twisting involution. This does not claim vanishing after projecting onto an eigenspace of the inserted operator $T_f$ itself.

Permuting the quaternion axes gives the same proof for all six ordered pairs of distinct nontrivial elements of $\overline Q$. These are precisely the independent quotient pairs whose lifts fail to commute in $Q_8$.

## Scope

The canonical even-$n$ action has passed the actual-group, parity, integral String, three cyclic restriction, and omitted-pair physical-trace gates. The four possible Spin choices have been distinguished explicitly. A full quotient anomaly calculation, a coherent holomorphic $C_2^2$ orbifold, and its spectral sigma comparison remain separate tasks. The cyclic restriction data and the vanishing result alone are not promoted to those conclusions here.
