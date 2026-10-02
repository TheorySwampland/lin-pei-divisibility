# Order-nine defect-one companion

The full [entry](../ENTRY.md) governs this continuation; the Markdown style skill is applied. This note proves a defect-one case by comparing all primitive inserted characters with those of an actual lattice companion. The companion has the same fixed lattice and shift. Its moving root lattice makes its automorphism inner, while a local lifting argument matches the quadratic insertions.

## Result

Let $L$ be positive definite, even, and unimodular of rank $24n$, and let

\[
g=\widehat\nu e^{2\pi i h_0},\qquad
h\in K\otimes\mathbb Q,\qquad K=L^\nu,
\]

be an actual type-zero automorphism of order nine, where $\widehat\nu$ is a standard lift and $\nu$ has exact order nine. Suppose

\[
\chi_\nu=\Phi_1^r\Phi_9^t,
\qquad D=1,
\tag{1}
\]

where $D$ is the primitive twisted defect. Then the canonical holomorphic orbifold $W=V_L^{\operatorname{orb}(g)}$ satisfies

\[
\boxed{24\mid\dim W_n.}
\tag{2}
\]

Every actual allowed fixed shift is included. The absence of a $\Phi_3$ constituent is an explicit hypothesis. Let $d_0$ be the rank modulo three of a Gram matrix of $K$. The first part of the proof treats $d_0=0$; the final proof section uses the existing fixed-current dichotomy to cover every fixed Gram matrix.

## Fixed lattice and cutoff

For now suppose $d_0=0$, so $B(K,K)\subset3\mathbb Z$. Let $\pi_K$ be orthogonal projection onto the fixed space, and put $C=K^\perp\cap L$. Since only $\Phi_1$ and $\Phi_9$ occur,

\[
1+\nu^3+\nu^6=3\pi_K.
\]

Unimodularity gives $\pi_KL=K^*$. The displayed integral operator therefore gives $3K^*\subset K$. Conversely the fixed-Gram hypothesis gives $K/3\subset K^*$. Thus

\[
K=3K^*,\qquad K=\sqrt3\,J,
\tag{3}
\]

where $J$ is positive definite, even, and unimodular. Here $J$ has the same underlying group as $K$ and bilinear form $B/3$; evenness follows because each even integer $B(x,x)$ is divisible by three.

The defect formula and rank identity now give

\[
1=D^2=\frac{3^t}{\det K}=3^{t-r},
\qquad t=r,\qquad 7r=24n.
\]

Consequently, for some positive integer $m$,

\[
r=t=24m,\qquad n=7m.
\tag{4}
\]

The moving space in a cube twist has $3r$ primitive third-root constituents. Its oscillator minimum is therefore $r/3=8m>n$. A fixed shift adds nonnegative momentum energy. Both nonprimitive twisted sectors have zero critical weight space.

The general inclusion $(1-\nu)C^*\subset C$ follows because $\nu$ acts trivially on the discriminant of its coinvariant lattice. Its index is

\[
[C:(1-\nu)C^*]=D^2=1.
\]

Hence

\[
C=(1-\nu)C^*.
\tag{5}
\]

## Actual root companion

Use the root lattice $E_6$ with its fixed-point-free order-nine isometry $\alpha$. One explicit model starts from the diagonal glue of $A_2^3$. If $c$ is an order-three Coxeter isometry of $A_2$, set

\[
\alpha(x_1,x_2,x_3)=(c x_3,x_1,x_2).
\]

The action preserves the diagonal glue, has $\alpha^3=(c,c,c)$, and has characteristic polynomial $\Phi_9$. This model is recorded in [Griess–Lam, Corollary 4.7 and the proof of Theorem 4.8](https://arxiv.org/pdf/1101.2188#page=13). Its odd order places it in the Weyl group of $E_6$, whose quotient in $O(E_6)$ has order two. It acts trivially on the discriminant. The discriminant form of $E_6$ is cyclic of order three with generator of quadratic value $2/3$; this also follows from the diagonal glue of the three $A_2$ discriminant forms.

Put $C_0=E_6^r$ and use $\alpha$ on each factor. There is an isometry to the opposite discriminant form,

\[
\gamma:(A_K,q_K)\longrightarrow(A_{C_0},-q_{C_0}).
\tag{6}
\]

so $q_{C_0}(\gamma x)=-q_K(x)$.

Indeed $A_K=J/3J$, with quadratic form $Q_J/3$, whereas $-q_{C_0}$ is the diagonal form with coefficient $1/3$. The corresponding nondegenerate quadratic forms over $\mathbb F_3$ have dimension $r$ and square determinant: a Gram matrix of $J$ has determinant one, and $r=24m$ is even. The elementary classification of quadratic forms over $\mathbb F_3$ gives (6).

Glue $K\perp C_0$ along the graph of (6). This gives a positive-definite even unimodular lattice $L_0$ of rank $7r=24n$. The isometry

\[
\nu_0=1_K\perp\alpha^{\oplus r}
\]

extends because its moving action is trivial on the discriminant. The fixed lattice in the graph overlattice is exactly $K$, and its rational profile is $\Phi_1^r\Phi_9^r$. Its primitive defect is one.

The same shift $h$ defines

\[
g_0=\widehat{\nu_0}e^{2\pi i h_0}.
\tag{7}
\]

The original odd-order convention gives $9h\in K$, so (7) has exact order nine. Its primitive twisted conformal spectrum is the same as that of $g$: the fixed lattice, shift, oscillator profile, and defect agree. Thus $g_0$ has type zero. Every nonidentity twisted sector is positive because its oscillator minimum is positive.

Every root reflection used for $\nu_0$ acts as a Weyl isometry of $L_0$. A lift of a Weyl isometry and every torus character belong to the inner VOA automorphism group. Therefore $g_0$ is inner. The [finite-order inner theorem](lattice-order-four.md#pure-inner-automorphism-of-any-finite-order), whose general conjugacy input is [Höhn–Möller, Proposition 2.12](https://arxiv.org/html/2010.00849v3#S2.Thmthm12), gives

\[
24\mid\dim W_{0,n},\qquad W_0=V_{L_0}^{\operatorname{orb}(g_0)}.
\tag{8}
\]

The [inner lattice-extension theorem](lattice-order-eight.md#pure-inner-extension-as-a-lattice-voa) also identifies $W_0$ with an actual positive-definite even unimodular lattice VOA.

## Integral operator matching

Put $R=\mathbb Z_{(3)}$, and complete at three for the construction. Write

\[
\mathcal O=\mathbb Z_3[\zeta_9],\qquad \pi=\zeta_9-1,
\qquad \mathcal O^+=\mathcal O\cap\mathbb Q_3(\zeta_9+\zeta_9^{-1}).
\]

Identify the action on either moving rational space with multiplication by $\zeta_9$. Its dual moving lattice is free over $\mathcal O$. Equations (3) and (5), together with unimodular graph gluing, give

\[
L\otimes\mathbb Z_3
=\{(x,y)\in K_3^*\oplus C_3^*:
\overline y=\gamma_3(\overline x)\},
\tag{9}
\]

where $K_3^*/K_3=K_3^*/3K_3^*$ and $C_3^*/C_3=C_3^*/\pi C_3^*$ are identified copies of $\mathbb F_3^r$. The same description holds for $L_0$, with its own moving lattice and glue identification. No decomposition into indecomposable group-ring modules is needed.

Choose a rational self-adjoint operator $A$ on the common fixed space which preserves $K\otimes R$ and has trace one. Such an operator is the orthogonal projection onto a vector $u\in K$ for which $B(u,u)/3$ is a unit at three:

\[
A(x)=\frac{B(x,u)}{B(u,u)}u.
\tag{10}
\]

The unimodularity of $J$ guarantees a vector with this property. Self-adjointness also makes $A$ preserve $K^*\otimes R$.

In (9), lift the reduction of $A$ to any $\mathcal O$-linear moving matrix. The pair preserves the fiber product and commutes with the isometry. Symmetrize using the perfect lattice form. The resulting integral commuting self-adjoint operator still restricts to $A$ on the fixed space.

Let $\beta\in\mathcal O$ be its relative moving trace over $\mathcal O$. Self-adjointness makes $\beta$ real, and reduction in (9) gives

\[
\beta\in\mathcal O^+,\qquad
\beta\equiv\operatorname{Tr}A=1\pmod\pi.
\tag{11}
\]

First perform this construction for the original lattice. The conditions of self-adjointness, commutation, and fixed restriction $A$ are rational linear equations. Their affine solution space contains the constructed three-adic point and has dense rational points. Choose a sufficiently close rational point $S$ so that

\[
S(L\otimes R)\subset L\otimes R,
\qquad S^*=S,
\qquad S\nu=\nu S,
\qquad S|_K=A.
\tag{12}
\]

Its relative moving trace $\beta$ now belongs to the real subfield of $\mathbb Q(\zeta_9)$ and is integral at three. The field trace of $\mathcal O$ lies in $3\mathbb Z_3$: the traces on $1,\zeta_9,\ldots,\zeta_9^5$ are $6,0,0,-3,0,0$. Thus

\[
\operatorname{Tr}S=1+\operatorname{Tr}_{\mathbb Q(\zeta_9)/\mathbb Q}\beta
\in R^\times.
\tag{13}
\]

Next construct a three-adic companion operator with fixed restriction $A$, and call its relative moving trace $\beta_0$. By (11),

\[
\delta=\beta-\beta_0\in\mathcal O^+\cap\pi\mathcal O.
\tag{14}
\]

This discrepancy can be corrected on the moving space alone. Let $P$ be an $\mathcal O$-linear projection onto one coordinate of $C_{0,3}^*$. Every $\mathcal O$-linear endomorphism preserving $C_{0,3}^*$ also preserves $C_{0,3}=\pi C_{0,3}^*$. Its bilinear adjoint therefore preserves $C_{0,3}^*$, the dual of $C_{0,3}$. Hence

\[
U=\tfrac12\bigl(\delta P+(\delta P)^*\bigr)
\tag{15}
\]

preserves $C_{0,3}^*$, vanishes modulo $\pi$, and has relative trace $\delta$. In the last assertion, adjoint conjugates the relative trace and $\delta$ is real. Extend $U$ by zero on the fixed space. Its zero reduction makes it preserve the graph lattice (9).

Adding (15) to the companion operator gives fixed restriction $A$ and relative trace exactly $\beta$. Finally choose a rational companion operator $S_0$ sufficiently close to it, preserving those exact data and integrality at three. The prescribed relative trace is equivalent to the rational equations

\[
\operatorname{Tr}(S_0\nu_0^j)=\operatorname{Tr}(S\nu^j),
\qquad 0\le j\le8.
\tag{16}
\]

These targets are rational because the original operator was rationalized first. The same affine rational-density argument applies. We have constructed rational integral self-adjoint commuting operators with

\[
S|_K=S_0|_K=A,
\qquad
\operatorname{Tr}(S|_{V_{\zeta_9^j}})
=\operatorname{Tr}(S_0|_{V_{\zeta_9^j}})
\quad ((j,9)=1),
\tag{17}
\]

and equal unit total traces.

## Primitive comparison

For a primitive power $a$, the ordinary quadratic inserted character is

\[
q^{\rho_{\mathrm{osc}}-n}\mathcal F(q)
\left\{\Theta_A(q)+\Theta(q)
\bigl(\delta_a(S)+\mathcal E_a(S;q)\bigr)\right\},
\tag{18}
\]

because the defect is one. Here the momentum coset is $K^*-ah$,

\[
\Theta=\sum_{\lambda\in K^*-ah}q^{Q(\lambda)},
\qquad
\Theta_A=\sum_{\lambda\in K^*-ah}\tfrac12B(\lambda,A\lambda)q^{Q(\lambda)}.
\]

The vacuum anomaly and oscillator insertion ratio in (18) depend only on the traces of the insertion operator on the isometry eigenspaces. The formula and canonical conventions are those used in [the primitive-sector sum](order-nine-primitive-sum.md#primitive-insertion-sum).

The fixed lattice, shift, defect, and oscillator multiplicities are identical for the two actual lattices. Equation (17) also identifies their weighted momentum series, anomalies, and oscillator insertion ratios. Therefore every one of the six primitive inserted characters agrees exactly with its companion.

For a primitive twist of a type-zero order-nine automorphism, the whole integer-weight part is its canonical selected constituent. The equality of constant coefficients in (18) is thus equality of the actual selected critical insertion traces, with no averaging denominator.

Let $a_S$ and $a_{S_0}$ be the corresponding invariant Heisenberg quadratic states. The companion's quadratic primary identity and (8) give

\[
\operatorname{Tr}_{W_{0,n}}o(a_{S_0})
=\frac{\operatorname{Tr}S_0}{24}\dim W_{0,n}\in R.
\tag{19}
\]

Its untwisted invariant insertion trace is integral over $R$, by [the stable integral-lattice argument](lattice-order-nine-shift-quadratic.md#untwisted-invariant-lattice). Its two cube sectors have zero critical space by (4). Subtracting the untwisted trace from (19) shows that the sum of its six primitive selected traces is integral over $R$. Equation (18) transfers this conclusion to the original lattice.

The original untwisted invariant insertion trace is likewise integral, and its cube sectors also vanish. Thus

\[
\operatorname{Tr}_{W_n}o(a_S)
=\frac{\operatorname{Tr}S}{24}\dim W_n
\]

is integral over $R$. The displayed rational number therefore belongs to $R$. Since (13) is a unit, $3\mid\dim W_n$. Combining this with the [established divisor eight](lattice-order-nine-projection.md#primitive-inserted-trace) proves (2) when $d_0=0$.

## Surviving-current dichotomy

Return to arbitrary $d_0$ under (1), and let

\[
K_0=\{x\in K:B(h,x)\in\mathbb Z\}.
\tag{20}
\]

If $B(K_0,K_0)$ contains an integer prime to three, its pairing content is one: both $\det K$ and $[K:K_0]$ are powers of three. The [surviving-current argument](order-nine-fixed-kernel.md#general-current-criterion) then gives $24\mid\dim W_n$.

Otherwise $B(K_0,K_0)\subset3\mathbb Z$. The complete [small-defect classification of the fixed kernel](order-nine-fixed-kernel.md#result) applies. At defect one it forces

\[
d_0=0,\qquad r=t=24m,\qquad n=7m.
\tag{21}
\]

The companion proof above therefore covers the remaining case. This proves (2) for every fixed Gram matrix. No additional finite quadratic-form comparison is required.

## Completion without third constituents

Combining (2) with the earlier theorems gives the following complete profile result:

\[
\boxed{\chi_\nu=\Phi_1^r\Phi_9^t,\quad r>0
\quad\Longrightarrow\quad
24\mid\dim(V_L^{\operatorname{orb}(g)})_n.}
\tag{22}
\]

The assumptions on the actual order-nine type-zero automorphism and allowed fixed shift remain in force. Defect $D\ge9$ is covered by [the primitive-sector sum theorem](order-nine-primitive-sum.md), since $r>s=0$. For $D<9$, apply the surviving-current dichotomy again. If currents do not already give the result, the fixed-kernel theorem leaves exactly the defect-one pattern (21) and the defect-three pattern $d_0=2$, $r=t=24m$, with elementary fixed discriminant. The former is (2), and the latter is covered by [the root companion theorem](order-nine-root-companion.md). This proves (22).

If $r=0$, type zero forces $3\mid n$, as proved in [the fixed-kernel analysis](order-nine-fixed-kernel.md#exact-type-condition). The Lin–Pei divisor $24/\gcd(24,2n)$ then divides four, so the established factor eight suffices. Thus every actual order-nine type-zero lattice orbifold without $\Phi_3$ constituents satisfies Lin–Pei, with the stronger divisor 24 proved when $r>0$.

## Scope and review

The comparison proves (2) for every actual shift under (1), including lattices whose order-nine action is genuinely outer. It uses an actual positive-definite even unimodular companion and exact equality of full primitive inserted characters. Equation (22) combines this result with independently proved cases. The argument does not assert a general defect-one theorem when $\Phi_3$ constituents are present.

The author, supervising literature agent, shifted-quadratic author, two independent local reviewers, and research lead passed the complete saved note and its dependencies. The reviews checked the root companion, fiber-product lifting, exact moving-trace correction, rationalization order, equality of primitive insertions, cube cutoff, surviving-current dichotomy, and final scope, including the limited rank-zero conclusion. The primary $E_6$ and inner-automorphism sources were reopened, and the complete fixed-kernel proof was reread independently. Final review status: **PASS**. The proof is algebraic; no numerical certificate is needed.
