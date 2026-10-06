# Quaternion action and vanishing mixed twisted trace

The proposed canonical quaternion action passes the actual-group gate. For even $n$, all three quotient involutions are the type-zero cyclic cases from the frozen quartic theorem. The physical traces for the six independent ordered pairs in the quotient $C_2^2$ vanish on every conformal-weight space. This vanishing uses the actual twisted-module intertwiner and holds for every choice of its scalar.

This note proves those physical statements. It does not infer the full quotient anomaly or the existence of a coherent noncyclic holomorphic orbifold from its cyclic restrictions; that separate gate belongs to the parent construction.

## Actual quaternion action

Put $r=12n$ and $N=2r=24n$. Take $r$ copies of the defining representation $U$ of $SU(2)$, with quaternion generators

\[
I=\begin{pmatrix}i&0\\0&-i\end{pmatrix},
\qquad
J=\begin{pmatrix}0&1\\-1&0\end{pmatrix},
\qquad K=IJ.
\]

They satisfy $I^2=J^2=K^2=-1$ and $IJ=-JI$. Their action on $U^{\oplus r}\cong\mathbb C^N$ lies in $SU(N)$ and gives an actual homomorphism

\[
Q_8\longrightarrow SU(N)\longrightarrow\operatorname{Spin}(2N).
\]

The underlying real dimension is $2N=48n$. The central quaternion element $t=-1$ acts on it by $-I_{2N}$.

Let $\omega$ be the positive volume lift of $-I_{2N}$. The canonical special-unitary lift sends $t$ to $+\omega$. For example, start with the terminal plane angles $(\pi)^N$ and adjust one by $-N\pi$ to obtain a determinant-one path. Its Spin endpoint changes by $(-1)^{N/2}=(-1)^{12n}=1$. Equivalently, the spin representation restricts to $\Lambda^*\mathbb C^N$, and $\omega$ has the positive-chirality action because $N$ is divisible by eight.

The positive GSO extension is the actual lattice VOA

\[
V=V_L,
\quad L=D_N^+=D_N\cup(s+D_N),
\quad s=\tfrac12(1^N).
\]

Its Spin action comes from the current zero modes on all finite conformal-weight spaces. The volume element $+\omega$ acts trivially on $V$, while the Spin kernel element $-1$ acts as the quantum involution $\tau$, positive on $V_{D_N}$ and negative on $V_{s+D_N}$. Thus the supplied quaternion action descends to an actual faithful action of

\[
A=Q_8/\langle t\rangle\cong C_2^2
\]

on the whole VOA $V$. Faithfulness follows already on its current algebra: none of $I,J,K$ acts as the scalar $\pm I_{2N}$ on the real fermions, so none induces the identity adjoint action. This is an actual quotient action, not merely a permutation of module labels.

## Integral String check

There is a short independent calculation of the canonical String obstruction. The defining complex rank-two bundle $U$ over $BQ_8$ has unit-sphere bundle with total space

\[
EQ_8\times_{Q_8}S^3\simeq S^3/Q_8.
\]

In the oriented sphere-bundle Gysin sequence, fiber integration from $H^3(S^3/Q_8;\mathbb Z)$ to $H^0(BQ_8;\mathbb Z)$ is multiplication by eight: restriction to the fiber is the degree-eight covering $S^3\to S^3/Q_8$. Since the quotient is a closed oriented three-manifold, the sequence gives

\[
H^3(BQ_8;\mathbb Z)=0,
\qquad
H^4(BQ_8;\mathbb Z)=\mathbb Z/8\{u\},
\quad u=c_2(U).
\]

Because $c_1(U)=0$, the supplied representation has

\[
\lambda=-c_2(U^{\oplus12n})=-12n\,u.
\]

It is therefore String exactly when $n$ is even, with one equivalence class of String trivializations for that Spin lift. This uses the integral identity on $BSU$, not division of a torsion Pontryagin class.

There are four normalized Spin lifts of the same orthogonal representation: they differ by $\operatorname{Hom}(Q_8,C_2)\cong C_2^2$, and every such character is trivial on $t$. Their integral $\lambda$ is the same. Indeed, central multiplication $\operatorname{Spin}(2N)\times C_2\to\operatorname{Spin}(2N)$ has no mixed degree-four class because $B\operatorname{Spin}(2N)$ is three-connected. The restriction of $\lambda$ to its kernel $C_2$ is zero: factor it through $\operatorname{Spin}(3)=SU(2)$, where the real adjoint three-plane has $\lambda=-2c_2$; on the central $C_2$, this is $-2x^2=0$. Thus all four lifts admit String structures for even $n$. Their bosonic cyclic restrictions nevertheless distinguish them, as follows.

## Three actual cyclic restrictions

Use the lattice chart which diagonalizes $I$ and put

\[
a=\tfrac14(1,-1)^r.
\]

The actual quotient involution $g=\bar I$ is exactly $\exp(2\pi i a(0))$ on the full $V_L$. To see the phase on its spinor part, use the determinant-one torus path in the displayed $SU(2)$ representation: its angles are opposite in every pair and require no additional Spin correction.

Changing the signs of the $r=12n$ negative coordinates sends $a$ to $v=\tfrac14(1^N)$. There are an even number of sign changes, so this is a $D_N^+$ lattice isometry and an orientation-preserving change of real complex-plane chart. Conjugation sends the inner automorphism to $\exp(2\pi i v(0))$ on the entire lattice VOA. Thus its restriction is the canonical $s_0$ branch of the [quartic comparison](../work/quartic-fermion-sigma-comparison.md), with $m=3n$; no quantum involution has been introduced.

The three quaternion axes are conjugate in $SU(2)$. Consequently all three actual quotient involutions have

\[
\rho=\frac{3n}{4},
\qquad\operatorname{type}=n\pmod2.
\]

For even $n$, all three are type zero and their actual cyclic orbifolds are isomorphic to the lattice VOA $V_{L_{3n}}$ from that theorem.

For a nontrivial Spin character of $Q_8$, exactly two of the three noncentral cyclic subgroups change lift. Their quotient actions acquire $\tau$, becoming the $s_1$ branch with twisted minimum $(3n+1)/4$. For even $n$ these two restrictions have type one. Thus the canonical lift is the only one of the four normalized lifts with all three bosonic cyclic restrictions of type zero. This distinction persists despite their equal global String obstruction.

## Actual mixed-pair intertwiner

Let $g=\bar I$ and $h=\bar J$ in $A$. They commute as VOA automorphisms, although their quaternion lifts have commutator $t$. Their action on the lattice Heisenberg space is particularly simple. Write $\sigma$ for the permutation that swaps the two coordinates in each of the $r$ complex pairs. The actual matrix $J$ includes a sign in each pair, but these scalar phases cancel on the Cartan currents. Therefore

\[
h(H_v)=H_{\sigma v},
\qquad \sigma a=-a.
\tag{1}
\]

The unique irreducible $g$-twisted $V_L$-module can be realized by Li's $\Delta(-a,z)$ construction. Its Heisenberg momentum decomposition is

\[
M=\bigoplus_{x\in L}\mathcal F_{x-a},
\qquad p=x-a,
\qquad L_0=\frac{\|p\|^2}{2}+\text{integer oscillator degree}.
\tag{2}
\]

The sign and energy formula follow from [Chigira–Lam–Miyamoto, Proposition 3.1](https://arxiv.org/pdf/2104.03098#page=5). Uniqueness of the irreducible twisted module for a holomorphic VOA is recalled in [van Ekeren–Möller–Scheithauer, §2](https://arxiv.org/html/1507.08142#S2).

An actual intertwiner implementing $h$ exists: pulling the module action back by $h$ gives another irreducible $g$-twisted module because $hg=gh$, so uniqueness supplies an isomorphism. Choose such an operator $T_h$ with covariance

\[
T_hY_M(u,z)T_h^{-1}=Y_M(hu,z).
\tag{3}
\]

It is unique up to a nonzero scalar. It preserves $L_0$ because $h$ fixes the conformal vector. Applying (3) to the Heisenberg zero modes and using (1) forces

\[
T_h\mathcal F_p=\mathcal F_{\sigma p}.
\tag{4}
\]

This statement concerns the actual intertwiner, including whatever lattice cocycle phases occur in it. It is not an assumption that $T_h$ is a bare permutation of oscillators.

In the old lattice labels $x$ of (2), equation (4) is the affine transformation

\[
x\longmapsto \sigma x+2a,
\tag{5}
\]

because $\sigma a=-a$. This transformation stays in $L$: $2a=s+(0,-1)^r\in L$, since $r$ is even. It exchanges the integral and spinor cosets of $L$. Omitting the translation $2a$ would produce the wrong twisted-module action.

The independent [explicit chart construction](fusion-review-quaternion-centralizer-trace-2026-10-06.md) realizes the same operator with every cocycle coefficient retained. In the equivalent $+a$ chart, choose a bimultiplicative lattice cocycle $\epsilon$, and write the actual untwisted action as $J_0e^\lambda=\eta_J(\lambda)e^{\sigma\lambda}$. Then an actual centralizer intertwiner is

\[
\mathcal J e^\lambda
=\eta_J(\lambda)\epsilon(\sigma\lambda,-2a)
e^{\sigma\lambda-2a},
\]

with the corresponding permutation of Heisenberg creation operators. The translation is the twisted-module isomorphism $T_{-2a}:M^{-a}\to M^{+a}$, defined by $T_{-2a}e^\lambda=\epsilon(\lambda,-2a)e^{\lambda-2a}$. Bimultiplicativity verifies its covariance directly. Since $J_0^2=1$ on $V_L$, its scalar square is

\[
\mathcal J^2=\eta_J(-2a)\epsilon(2a,-2a)\,\mathrm{id}.
\]

This supplies an explicit version of (3)–(5), rather than choosing the charged-state phases to be one. The opposite signs of the old-label translations in the two displays are exactly the change from the $-a$ to the $+a$ Li chart.

## Vanishing and scalar normalization

There is no momentum fixed by (4). For each coordinate pair, fixedness would imply

\[
x_{2j-1}-\frac14=x_{2j}+\frac14,
\quad\text{hence}\quad x_{2j-1}-x_{2j}=\frac12.
\]

Every $x\in L$ has either all integral or all half-integral coordinates, so this difference is always an integer. This is impossible.

For each conformal weight, positive definiteness of $L$ bounds the momentum norm, leaving finitely many momentum spaces; each relevant oscillator piece is also finite-dimensional. Equation (4) permutes these charge blocks with no fixed block. Hence the actual matrix trace vanishes separately on every conformal-weight space:

\[
\boxed{\operatorname{Tr}_{M}\!\left(T_h q^{L_0-N/24}\right)=0.}
\tag{6}
\]

All scalar issues are harmless for this equality, for a precise reason. Since $h^2=1$ on $V_L$, equation (3) and irreducibility imply $T_h^2=\kappa\,\mathrm{id}$ for some $\kappa\ne0$. Rescaling by a square root makes $T_h$ an involution; a remaining sign, or a scalar prescribed by a global anomaly trivialization, still acts by multiplying every already-zero graded trace. Thus (6) holds for the canonical intertwiner whenever global orbifold data supply one, without needing to guess its numerical phase. The assertion is stronger than vanishing for one conveniently chosen scalar normalization.

For even $n$, the normalized action of $g$ on its own twisted module is $e^{2\pi iL_0}$, which preserves every charge block. Consequently inserting $gh$ instead of $h$, or first projecting to integral twisted weights, also gives zero by the same argument. Simultaneous conjugation in the actual $SU(2)$ action reduces any independent ordered pair of nontrivial elements of $A$ to this chart. Therefore all six independent ordered-pair traces vanish, for every compatible scalar normalization.

These are exactly the quotient commuting pairs with no commuting lifts in $Q_8$. The physical zero holds already at the twisted-module level and for every $n\ge1$; its use in an actual holomorphic $A$-orbifold requires the separate global anomaly and extension gate. No conclusion about that gate is inferred from the zero alone.

## Review

The [actual-action gate](clifford-quaternion-actual-action-gate-2026-10-06.md), its [independent inserted-trace check](fermion-quaternion-inserted-trace-gate-2026-10-06.md), and the [explicit twisted-chart proof](fusion-review-quaternion-centralizer-trace-2026-10-06.md) agree with the construction above. Both assigned reviewers read this complete saved note and passed their respective group/String and twisted-intertwiner sections. The sole requested correction was the LaTeX delimiter in (6), now fixed. The parent also read the full proof and the explicit cocycle construction and reported PASS.
