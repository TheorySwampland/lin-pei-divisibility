# Order-nine root companion

The full [entry](../ENTRY.md) governs this continuation; the Markdown style skill is applied. This note proves the remaining defect-three case when the fixed discriminant is elementary. It constructs a second, actual even unimodular lattice with the same fixed lattice and primitive inserted characters. The comparison action is inner, so its integral currents supply the needed divisibility. No predecessor note is modified.

## Result

Let $L$ be positive definite, even, and unimodular of rank $24n$, and let

\[
g=\widehat\nu e^{2\pi i h_0},\qquad
h\in K\otimes\mathbb Q,\qquad K=L^\nu,
\]

be an actual type-zero automorphism of order nine, and put $W=V_L^{\operatorname{orb}(g)}$. Here $\widehat\nu$ is a standard lift and $\nu$ has exact order nine. Write

\[
\chi_\nu=\Phi_1^r\Phi_3^s\Phi_9^t,\qquad r>s,
\]

and let $D$ be the primitive twisted defect. Let $d_0$ be the rank modulo three of a Gram matrix of $K$, and write

\[
K^*/K\cong(\mathbb Z/3)^{a_1}\oplus(\mathbb Z/9)^b.
\]

Then

\[
\boxed{D=3,\quad d_0=2,\quad b=0
\quad\Longrightarrow\quad
24\mid\dim(V_L^{\operatorname{orb}(g)})_n.}
\tag{1}
\]

Every rational fixed shift allowed by actual order nine and type zero is covered. The [primitive-sector sum theorem](order-nine-primitive-sum.md#fixed-unit-part-at-defect-three) already treats $3h\in K^*$, so the proof below assumes

\[
3h\notin K^*.
\tag{2}
\]

In particular, the result closes the defect-three $s=0$ branch of [the fixed-kernel analysis](order-nine-fixed-kernel.md), whose fixed discriminant is elementary. The theorem does not assert the same construction when $b>0$.

## Fixed lattice arithmetic

Put $R=\mathbb Z_{(3)}$ and $v=9h\in K$. The fixed discriminant has only prime divisor three. Since $d_0=2$ and $b=0$,

\[
\det K=3^{r-2},\qquad a_1=r-2.
\]

The primitive defect formula gives

\[
2=s+t-(r-2),\qquad r=s+t.
\tag{3}
\]

Actual type zero imposes $Q(v)\equiv-3t\pmod9$, hence $Q(v)\in3\mathbb Z$, where $Q(x)=B(x,x)/2$. This is the [shift norm congruence](order-nine-small-defect-shift.md#norm-of-the-shift).

The reduced Gram form of $K$ has a two-dimensional nondegenerate quotient. By (2), the image of $v$ in that quotient is nonzero. Its norm is zero modulo three. The quotient is therefore a hyperbolic plane, and the hyperplane orthogonal to $v$ is totally isotropic for the full reduced Gram form. Consequently the index-three sublattice

\[
\widetilde K=\{x\in K:B(v,x)\equiv0\pmod3\}
\tag{4}
\]

has every Gram entry divisible by three. Dividing its Gram matrix by three gives an even integral lattice $J$ with

\[
\widetilde K\cong J(3),\qquad
\det J=\frac{[K:\widetilde K]^2\det K}{3^r}=1.
\tag{5}
\]

Evenness survives division by three because three is odd. Thus $J$ is positive definite, even, and unimodular. In particular

\[
r=8a\quad(a\ge1),\qquad
24n=r+2s+6t=3r+4t,
\]

\[
\boxed{t=6(n-a)\ge6.}
\tag{6}
\]

The index-three inclusion $\widetilde K\subset K$ also determines the finite quadratic type of $K$. The discriminant form of $J(3)$ identifies with $J/3J$, with quadratic function $Q_J/3$. Its associated quadratic space over $\mathbb F_3$ is split: its dimension is $8a$ and its determinant is a square. Over $\mathbb F_3$, an even-dimensional nonsingular form is split precisely when its determinant has square class $(-1)^{\dim/2}$.

The group $K/\widetilde K$ is an isotropic line in that split space. Therefore

\[
(K^*/K,q_K)\text{ is the split elementary quadratic form of dimension }r-2.
\tag{7}
\]

Multiplying a hyperbolic form by minus one preserves its isometry type, so $-q_K$ has the same description. The finite-field facts here follow directly by diagonalizing into coefficients $1,-1$: a pair $\langle1,-1\rangle$ is hyperbolic, and $\langle1,1\rangle\cong\langle-1,-1\rangle$.

## Moving root lattice

Start with

\[
C_0=A_2^s\perp E_6^t.
\tag{8}
\]

Its rank is $2s+6t$, and its elementary discriminant has dimension $s+t=r$. The discriminant generators of $A_2$ and $E_6$ have quadratic values $1/3$ and $-1/3$ respectively. Thus its quadratic form over $\mathbb F_3$ is diagonal with $s$ coefficients $1$ and $t$ coefficients $-1$. By (6), $t$ is even; with $r=8a$, this is a split form.

Choose an isotropic line $H\subset C_0^*/C_0$. One explicit choice uses the nonzero generator in each of three $E_6$ factors: the sum of their quadratic values is $-1$, which vanishes modulo $\mathbb Z$. Such a choice is available because $t\ge6$. Define

\[
C=\{x\in C_0^*:x\bmod C_0\in H\}.
\tag{9}
\]

This is a positive-definite even lattice of index three over $C_0$. Its discriminant form is

\[
(C^*/C,q_C)\cong H^\perp/H,
\]

which is split and elementary of dimension $r-2$. Equations (7)–(9) supply an isometry to the opposite discriminant form,

\[
\psi:(K^*/K,q_K)\longrightarrow(C^*/C,-q_C).
\tag{10}
\]

so $q_C(\psi(x))=-q_K(x)$.

Glue along its graph:

\[
L_{\mathrm a}=
\{(x,y)\in K^*\perp C^*:[y]=\psi([x])\}.
\tag{11}
\]

The graph is isotropic and has order $|K^*/K|=|C^*/C|$. Hence $L_{\mathrm a}$ is positive definite, even, and unimodular, with rank $r+2s+6t=24n$. Both $K$ and $C$ embed primitively and are each other's orthogonal complement. This is an actual lattice construction for every fixed lattice in the stated hypotheses; it does not depend on a theta-series realization assumption.

## Weyl action

On each $A_2$ factor use a Coxeter element of order three and characteristic polynomial $\Phi_3$. On each $E_6$ factor use a Weyl element of order nine and characteristic polynomial $\Phi_9$.

For a direct construction of the second element, write $A=A_2$ and take a discriminant representative $\omega\in A^*$ with $Q(\omega)=1/3$. The familiar glue model is

\[
E_6=A^3+\mathbb Z(\omega,\omega,\omega).
\tag{12}
\]

If $c$ is the order-three Coxeter element of $A$, then

\[
\alpha(x_1,x_2,x_3)=(cx_3,x_1,x_2)
\tag{13}
\]

preserves (12), because $c$ acts trivially on $A^*/A$. Moreover $\alpha^3=(c,c,c)$, and

\[
\chi_\alpha(X)=\det(X^3-c)=X^6+X^3+1=\Phi_9(X).
\tag{14}
\]

This construction is recorded in [Griess–Lam, Corollary 4.7 and the proof of Theorem 4.8](https://arxiv.org/pdf/1101.2188#page=13). Since the quotient of the $E_6$ root-system automorphism group by its Weyl group has order two, the odd-order element (13) is Weyl. The same glue model gives $q_{E_6}=-1/3$: the quotient of the diagonal isotropic line in the $A_2^3$ discriminant is represented by $(1,-1,0)$, of value $2/3$.

Let $\mu$ be the product of these root isometries on $C_0$. Every root reflection acts trivially on the discriminant of its root lattice. Thus $\mu$ preserves (9) and acts trivially on $C^*/C$: for $y\in C^*\subset C_0^*$, one has $(\mu-1)y\in C_0\subset C$. Consequently

\[
\nu_{\mathrm a}=1_K\perp\mu
\tag{15}
\]

extends to an isometry of (11). It has exact order nine and profile $(r,s,t)$. Its fixed lattice is exactly $K$, since its moving rational space is fixed-free and the graph condition in (11) excludes additional fixed vectors from $K^*\setminus K$.

Each root reflection used above is also a root reflection of $L_{\mathrm a}$. Therefore $\nu_{\mathrm a}$ lies in the Weyl group of $L_{\mathrm a}$, even if the glue adds further roots. Choose a standard lift and set

\[
g_{\mathrm a}=\widehat\nu_{\mathrm a}e^{2\pi i h_0}.
\tag{16}
\]

The same $h$ is a rational fixed vector, and $9h=v\in K\subset L_{\mathrm a}$. Odd-order standard lifts have order nine, so (16) has actual order nine. Its fixed momentum coset, primitive oscillator minimum, and defect agree with those for $g$. In particular its type is zero, and

\[
D_{\mathrm a}=3^{(s+t-(r-2))/2}=3.
\tag{17}
\]

Every nonidentity power has positive moving oscillator energy, since the $E_6$ order-nine block and its cube are fixed-free. The canonical orbifold $W_{\mathrm a}=V_{L_{\mathrm a}}^{\operatorname{orb}(g_{\mathrm a})}$ is therefore an actual strongly rational holomorphic VOA.

## Inner comparison

The automorphism $g_{\mathrm a}$ is inner. Indeed a Weyl isometry has an inner lift, and every other lift differs by a torus character, which is inner as well. The extra shift in (16) is also inner. For arbitrary positive-definite even lattices, the relevant outer quotient and finite-order conjugacy statements are [Höhn–Möller, Propositions 2.10 and 2.12](https://arxiv.org/html/2010.00849v3#S2.Thmthm10). They imply that $g_{\mathrm a}$ is conjugate to a pure torus shift $e^{2\pi i z_0}$, with $9z\in L_{\mathrm a}$.

Here is the integral-current argument at order nine, stated explicitly. Put

\[
M=\{x\in L_{\mathrm a}:B(z,x)\in\mathbb Z\}.
\]

Then $[L_{\mathrm a}:M]\mid9$, so $\det M\mid81$. The lattice subVOA $V_M$ is fixed pointwise by the torus shift and is contained in its actual orbifold. Its currents consequently have integral semisimple charges on that orbifold, as in [the surviving-current argument](lattice-shift.md#surviving-integral-current).

The pairing content of $M$ has only prime divisor three. It cannot be divisible by three, because that would force $3^{24n}\mid\det M$, whereas $24n>4$ and $\det M\mid3^4$. Its content is therefore one. The [integral-current trace criterion](voa-route.md#integral-charge-torus-criterion) gives

\[
\boxed{24\mid\dim(W_{\mathrm a})_n.}
\tag{18}
\]

This step does not infer divisibility backwards through an orbifold. It proves it directly for the actual auxiliary inner action.

## Common quadratic operator

Choose a rational unit part of the fixed Gram form,

\[
K\otimes R=U_R\perp K_1,
\qquad\operatorname{rank}U_R=2,
\qquad\det U_R\in R^\times,
\qquad B(K_1,K_1)\subset3R.
\]

Let $P_U$ be its rational orthogonal projection and $v_U=P_Uv$. By (2), $v_U\notin3U_R$; type zero gives $Q(v_U)\in3R$. Choose $w\in U_R$ with $B(v_U,w)\in R^\times$, and define

\[
T(x)=B(x,w)w,
\qquad\gamma=-\frac{Q(v_U)}{3q_T(v)}\in R,
\qquad S=P_U+3\gamma T.
\tag{19}
\]

These are rational operators. Extend $S$ by zero on the moving space in each of the two rational lattice spaces. The [exact fixed-unit construction](order-nine-small-defect-shift.md#fixed-unit-part) gives

\[
S^*=S,\qquad S\nu=\nu S,\qquad
q_S(v)=0,\qquad\operatorname{Tr}S\equiv2\pmod{3R}.
\tag{20}
\]

The corresponding commutation relation with $\nu_{\mathrm a}$ also holds. Since the Gram form on $U_R$ is a unit, both $P_U$ and $T$ preserve every integral completion containing $K\otimes R$. In particular

\[
S(L\otimes R)\subset L\otimes R,
\qquad S(L_{\mathrm a}\otimes R)\subset L_{\mathrm a}\otimes R.
\tag{21}
\]

More intrinsically, any operator supported on $K\otimes\mathbb Q$ preserves a unimodular completion $L\otimes R$ if and only if

\[
S(K^*\otimes R)\subset K\otimes R.
\tag{22}
\]

This follows from $\pi_KL=K^*$ and $L\cap K_{\mathbb Q}=K$. The criterion is independent of the discriminant anti-isometry, so the comparison does not require a specially chosen glue.

Let $a_S$ denote the corresponding invariant Heisenberg quadratic state in each lattice VOA and its orbifold. The primary weight-two identity is

\[
\operatorname{Tr}_{W_n}o(a_S)
=\frac{\operatorname{Tr}S}{24}\dim W_n,
\tag{23}
\]

and likewise for $W_{\mathrm a}$. This is the [quadratic identity](lattice-order-nine-shift-quadratic.md#actual-sector-and-quadratic-identity); the states in the two different VOAs need not be identified beyond their common fixed-space operator.

## Equality of primitive insertion

For a primitive residue $j\bmod9$, the two twisted modules have the same fixed lattice $K$, momentum coset $K^*-jh$, moving multiplicities $(s,t)$, oscillator minimum, and defect $D=3$. Since $S$ is supported on the fixed space, its twisted anomaly is zero and only its integer-frequency fixed oscillators contribute to the oscillator insertion.

Thus the complete ordinary inserted characters agree for each primitive $j$. Explicitly, with the common uninserted oscillator product $\mathcal F_j$,

\[
A_j(q)=3q^{\rho_{\mathrm{osc}}-n}\mathcal F_j(q)
\left(
\sum_{\beta\in K^*-jh}q_S(\beta)q^{Q(\beta)}
+\operatorname{Tr}S\,\mathcal L(q)
\sum_{\beta\in K^*-jh}q^{Q(\beta)}
\right),
\tag{24}
\]

where $\mathcal L(q)=\sum_{m\ge1}\sigma_1(m)q^m$. The right side is identical for $L$ and $L_{\mathrm a}$. This uses the actual shifted module formula for arbitrary unimodular lattices, quoted and checked in [the primitive-sector sum note](order-nine-primitive-sum.md#common-primitive-character).

For primitive powers, the power of a standard lift is still trivial on the same fixed lattice $K$. Therefore (24) has no additional fixed momentum shift. In the canonical type-zero orbifold, the full integer-weight part of a primitive twist is its selected constituent. Its critical inserted trace is consequently the constant coefficient of (24), without a centralizer averaging denominator. It follows that the sum $P$ of all six selected primitive critical insertion traces is exactly the same for the original and auxiliary orbifolds.

No equality of their untwisted or cube characters is asserted or needed.

## Integral remainder and transfer

Use a common algebraic field containing the finite sector eigenvalues and the eigenvalues of $S$, and let $\mathcal O$ be the integral closure of $R$ in that field. The untwisted invariant insertion traces belong to $\mathcal O$ in both constructions, by (21) and the stable integral lattice argument from [the shifted quadratic theorem](lattice-order-nine-shift-quadratic.md#untwisted-invariant-lattice).

For a cube twist, let $F$ be its fixed lattice in the relevant completion and write a momentum as $\beta=\pi_F\lambda-jv/9$, with $j=3$ or $6$. The common operator has $S\pi_F=S$ and $q_S(v)=0$, so

\[
q_S(\beta)=q_S(\lambda)-\frac j9B(\lambda,Sv)\in\tfrac13R.
\tag{25}
\]

Its oscillator insertion has integral frequencies and its anomaly vanishes. The fixed-space dimension on the cube's finite symplectic label group depends only on $K$ and the profile:

\[
k=t-b=t\ge6.
\tag{26}
\]

The [selected cube multiplicity theorem](lattice-order-nine-shift-quadratic.md#selected-cube-multiplicity) gives divisibility by $3^{\lceil k/2\rceil-1}\ge9$ on every fixed-momentum defect eigenspace. Nonfixed momentum orbits retain the full defect, of dimension at least $3^{\lceil k/2\rceil}\ge27$. These factors clear (25). Therefore the two selected cube insertion traces are integral over $R$ in each orbifold.

Let $I$ and $I_{\mathrm a}$ denote the sums of the untwisted and cube critical insertion traces in the two constructions. Both belong to $\mathcal O$. The common primitive sum gives

\[
\frac{\operatorname{Tr}S}{24}\dim W_n=I+P,
\qquad
\frac{\operatorname{Tr}S}{24}\dim(W_{\mathrm a})_n=I_{\mathrm a}+P.
\tag{27}
\]

By (18), the second left side belongs to $R$. Hence $P\in\mathcal O$, and then the first left side belongs to $\mathcal O$. It is rational, so it lies in $\mathcal O\cap\mathbb Q=R$. Equation (20) now yields $3\mid\dim W_n$. Combining this with the established divisor eight proves (1).

## Scope and review

The decisive comparison preserves the fixed lattice, the actual shift, and the primitive inserted characters. It uses a second actual even unimodular lattice and an inner action whose divisibility is independently known from its integral currents. Neither a formal theta perturbation nor reverse transfer through an order-three orbifold is used.

The elementary-discriminant hypothesis $b=0$ is used in the root-lattice discriminant construction. Order-nine discriminant factors require a separate comparison and are not covered by this note. The statement also leaves defect one outside its scope.

The author, supervising literature agent, rank-120 reviewer, root-comparison reviewer, and local-algebra integration reviewer passed the complete saved note. Two additional focused readers passed the assembled argument. The research lead also passed a complete proof and primary-source audit. The reviews checked every displayed equation, the finite-field split calculation, actual discriminant gluing, Weyl lift and inner-current bridge, common integral operator, exact primitive-character comparison, cube bounds, and final rational descent. The primary Griess–Lam and Höhn–Möller passages were independently reopened. Final review status: **PASS**. The note is frozen with the stated $b=0$, defect-three scope; the proof is algebraic and requires no numerical certificate.
