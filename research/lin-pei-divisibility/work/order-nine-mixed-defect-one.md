# Order-nine mixed defect-one companion

The full [entry](../ENTRY.md) governs this continuation; the Markdown style skill is applied. This note proves the elementary-discriminant defect-one case with both third and ninth cyclotomic constituents. Several actual root companions supply enough integral quadratic insertion data to span the original insertion. Only the critical coefficient of the sum over primitive powers is transferred.

## Result

Let $L$ be positive definite, even, and unimodular of rank $24n$, and let

\[
g=\widehat\nu e^{2\pi i h_0},\qquad
h\in K\otimes\mathbb Q,\qquad K=L^\nu,
\]

be an actual type-zero automorphism of order nine, where $\widehat\nu$ is a standard lift and $\nu$ has exact order nine. Write

\[
\chi_\nu=\Phi_1^r\Phi_3^s\Phi_9^t,
\qquad s>0,
\qquad A_K\cong(\mathbb Z/3)^{a_1}\oplus(\mathbb Z/9)^b.
\]

Let $d_0$ be the rank modulo three of a Gram matrix of $K$, and let $D$ be the primitive twisted defect. Then

\[
\boxed{D=1,\quad d_0=0,\quad b=0
\quad\Longrightarrow\quad24\mid\dim W_n,
\qquad W=V_L^{\operatorname{orb}(g)}.}
\tag{1}
\]

Every actual fixed shift is included. The hypothesis $r>s$ will follow from the displayed assumptions. The case $s=0$ is already proved, with fewer restrictions on the fixed Gram matrix, in [the defect-one companion theorem](order-nine-defect-one-companion.md).

## Fixed arithmetic

Put $R=\mathbb Z_{(3)}$, $Q(x)=B(x,x)/2$, and $v=9h\in K$. The discriminant of $K$ has only prime divisor three. The assumptions $d_0=b=0$ give

\[
A_K\cong(\mathbb Z/3)^r,\qquad
B(K,K)\subset3\mathbb Z,\qquad \det K=3^r.
\]

Consequently

\[
K=\sqrt3\,J,
\tag{2}
\]

where $J$ has the same underlying group as $K$ and bilinear form $B_J=B/3$. This is a positive-definite even unimodular lattice: its determinant is one, and its squared norms are even because they are even integers divisible by three before rescaling. Write $r=8a$.

The defect formula and rank identity become

\[
1=D^2=\frac{3^{s+t}}{\det K},\qquad
r=s+t,\qquad 3r+4t=24n.
\tag{3}
\]

Thus $t=6(n-a)$ is a positive multiple of six, since $\nu$ has exact order nine. Both $r$ and $t$ are even, so $s$ is even. In particular,

\[
r\ge8,\qquad s\ge2,\qquad t\ge6,
\qquad r>s.
\tag{4}
\]

Moreover $3h=v/3\in K^*$. Hence all six primitive momentum cosets $K^*-jh$, $(j,9)=1$, agree up to sign. A quadratic insertion has the same momentum series on either sign.

## Actual root companion

Use the moving root lattice

\[
C=A_2^s\perp E_6^t.
\tag{5}
\]

On each $A_2$ take its order-three Coxeter element. On each $E_6$ take the order-nine Weyl isometry $\alpha$ with characteristic polynomial $\Phi_9$. Its explicit diagonal-glue construction from $A_2^3$ is recalled in [the preceding companion proof](order-nine-defect-one-companion.md#actual-root-companion), following [Griess–Lam, Corollary 4.7 and the proof of Theorem 4.8](https://arxiv.org/pdf/1101.2188#page=13). Both actions are Weyl and act trivially on their discriminant groups. Let $\mu$ be their product.

The discriminant values of the displayed root factors are respectively $1/3$ and $-1/3$, with quadratic-form convention $q(x)=Q(x)\bmod\mathbb Z$. On the other side,

\[
(A_K,q_K)=(J/3J,Q_J/3),
\qquad Q_J(x)=B_J(x,x)/2.
\]

The coefficient determinant of $Q_J$ modulo three is square, because $\det J=1$ and $r$ is even. The opposite discriminant form of $C$ has coefficient determinant $(-1)^s=1$. Both nondegenerate forms have dimension $r=s+t$. The classification of quadratic forms over $\mathbb F_3$ therefore gives an isometry

\[
\gamma:(A_K,q_K)\longrightarrow(A_C,-q_C).
\tag{6}
\]

For every such isometry, form the graph lattice

\[
L_\gamma=
\{(x,y)\in K^*\perp C^*:[y]=\gamma([x])\}.
\tag{7}
\]

It is positive definite, even, and unimodular of rank $24n$. The isometry $\nu_\gamma=1_K\perp\mu$ extends to (7), has exact order nine, and has fixed lattice exactly $K$ and profile $(r,s,t)$. Its primitive defect is one.

The same fixed shift defines

\[
g_\gamma=\widehat\nu_\gamma e^{2\pi i h_0},
\qquad W_\gamma=V_{L_\gamma}^{\operatorname{orb}(g_\gamma)}.
\tag{8}
\]

The condition $9h\in K$ gives actual order nine. The fixed lattice, shift, oscillator profile, and defect agree with the original data, so the primitive twisted conformal spectrum agrees and the type is zero. Every nonidentity power has positive moving oscillator minimum. Thus (8) is an actual canonical holomorphic orbifold.

The root reflections defining $\mu$ are root reflections of $L_\gamma$. Its lift and the fixed torus shift are inner VOA automorphisms. The finite-order inner theorem, recorded in [the pure-inner argument](lattice-order-four.md#pure-inner-automorphism-of-any-finite-order) and using [Höhn–Möller, Proposition 2.12](https://arxiv.org/html/2010.00849v3#S2.Thmthm12), gives

\[
24\mid\dim(W_\gamma)_n
\quad\text{for every }\gamma.
\tag{9}
\]

The freedom to choose $\gamma$ will be essential for realizing different insertion operators.

## Universal primitive functional

Let $S$ be a rational self-adjoint operator commuting with the relevant isometry and integral on the relevant lattice over $R$. Write

\[
A=S|_{K\otimes\mathbb Q},\qquad
t_3=\operatorname{Tr}(S|_{V_3}),\qquad
t_9=\operatorname{Tr}(S|_{V_9}).
\]

These data satisfy

\[
A\in\operatorname{SAEnd}_R(J\otimes R),\qquad
t_3\in R,\qquad t_9\in3R.
\tag{10}
\]

Indeed restriction preserves the fixed lattice, and rescaling its form does not change self-adjointness. Stable constituent lattices make both absolute traces integral at three. The stronger assertion for $t_9$ follows from the field-trace ideal of $\mathbb Z_3[\zeta_9]$, as proved in [the integral cyclotomic trace calculation](order-nine-primitive-sum.md#integral-operator-and-cyclotomic-trace). The abbreviation $\operatorname{SAEnd}$ means self-adjoint endomorphisms for $B_J$.

Define the common series

\[
\Theta(q)=\sum_{\beta\in K^*-h}q^{Q(\beta)},
\qquad
\Theta_A(q)=\sum_{\beta\in K^*-h}\tfrac12B(\beta,A\beta)q^{Q(\beta)},
\qquad
\mathcal L(y)=\sum_{m\ge1}\sigma_1(m)y^m.
\]

Let $\mathcal F$ be the common uninserted oscillator product and $\rho_{\mathrm{osc}}$ its minimum. The sum of the six ordinary primitive inserted characters is

\[
\begin{aligned}
\mathcal P(A,t_3,t_9)
=q^{\rho_{\mathrm{osc}}-n}\mathcal F\Bigl\{
6\Theta_A+\Theta\bigl[\,
&\frac{t_3}{3}+\frac{7t_9}{27}
+6\operatorname{Tr}(A)\mathcal L(q)\\
&+t_3\bigl(\mathcal L(q^{1/3})-3\mathcal L(q)\bigr)\\
&+\frac{t_9}{9}\bigl(\mathcal L(q^{1/9})-3\mathcal L(q^{1/3})\bigr)
\,\bigr]\Bigr\}.
\end{aligned}
\tag{11}
\]

This is exactly the primitive oscillator and anomaly sum in [the defect-three correction, equations (6)–(7)](order-nine-defect-three-correction.md#exact-primitive-residue), now with defect factor one. In particular, the formula uses absolute constituent traces; it does not require equality of the separate relative cyclotomic traces. All remaining data in (11) are common to the original lattice and every companion.

For a primitive type-zero twist, its full integer-weight space is its canonical selected constituent. Thus

\[
P(A,t_3,t_9)=\operatorname{CT}\mathcal P(A,t_3,t_9)
\tag{12}
\]

is the sum of the six actual selected critical insertion traces. It is an $R$-linear functional on the module

\[
\mathcal T=
\operatorname{SAEnd}_R(J\otimes R)\oplus R\oplus3R.
\tag{13}
\]

The following argument will prove $P(\mathcal T)\subset R$. It makes no assertion that every coefficient of (11) is integral.

## Integral companion value

For every actual companion and every integral commuting self-adjoint $S$, equation (9) and the quadratic primary identity give

\[
\operatorname{Tr}_{(W_\gamma)_n}o(a_S)
=\frac{\operatorname{Tr}S}{24}\dim(W_\gamma)_n\in R.
\tag{14}
\]

The untwisted invariant insertion trace is integral in an algebraic extension of $R$, by [the stable integral-lattice argument](lattice-order-nine-shift-quadratic.md#untwisted-invariant-lattice).

Both cube traces are integral there as well. To spell out the denominator bound, let $F$ be the cube fixed lattice and write its momentum as $\beta=\pi_F\lambda-jv/9$ for $j=3$ or $6$. Self-adjointness and commutation give

\[
q_S(\beta)=q_S(\pi_F\lambda)
-\frac j9B(\lambda,Sv)+\frac{j^2}{81}q_S(v).
\tag{15}
\]

The average $\pi_F=(1+\nu^3+\nu^6)/3$ puts the first term in $\tfrac13R$. The middle term has that same denominator bound. Since $S$ preserves $K\otimes R$ and $B(K,K)\subset3\mathbb Z$, one has $q_S(v)\in3R$, so the last term does too. Oscillator frequencies have denominator at most three, and the cube anomaly is $t_9/18\in\tfrac13R$. Hence every inserted energy has denominator at most three in the integral closure.

In the cube's finite symplectic label group, the fixed dimension is $k=t-b=t\ge6$. The [selected cube multiplicity theorem](lattice-order-nine-shift-quadratic.md#selected-cube-multiplicity) supplies a factor $3^{\lceil k/2\rceil-1}\ge9$ on every selected defect eigenspace at fixed momentum. Nonfixed momentum orbits retain the full defect, at least $3^{\lceil k/2\rceil}\ge27$. These factors clear (15) and the oscillator and anomaly denominators. This reasoning applies equally to the original lattice.

Subtracting the untwisted and cube traces from (14) shows that (12), evaluated on every realized companion operator, is integral over $R$. Formula (11) has rational coefficients, so its critical coefficient is rational. We conclude

\[
P(A,t_3,t_9)\in R
\quad\text{for every realized companion triple.}
\tag{16}
\]

No unit-trace assumption on the companion operator is used here.

## Rank-one companion operator

Choose $u\in J\otimes R$ of unit norm at three and let

\[
P_u(x)=\frac{B_J(x,u)}{B_J(u,u)}u.
\tag{17}
\]

It is rational, self-adjoint, and integral on both $K\otimes R$ and $K^*\otimes R$. On $A_K$, it induces the orthogonal projection onto the nonsingular line generated by the image of $u$.

If $Q_J(u)\equiv1\pmod3$, choose (6) to carry this line to the discriminant of one $E_6$ factor. If $Q_J(u)\equiv-1\pmod3$, choose it to carry the line to one $A_2$ factor. These are exactly the corresponding line norms in $-q_C$. In either case the orthogonal complements have the same dimension and determinant, so the line isometry extends to a full isometry (6).

Use $P_u$ on the fixed space, the identity on the chosen moving factor, and zero on the remaining moving factors. These actions induce matching projections on the graph discriminants; hence they preserve (7) over $R$. They are self-adjoint and commute with $\nu_\gamma$. Their triples are respectively

\[
(P_u,0,6),\qquad (P_u,2,0).
\tag{18}
\]

The companion is allowed to depend on $u$. All these operators evaluate the same functional $P$.

The projectors (17), for all unit-norm $u$, span the first factor of (13) over $R$. Here is an exact proof. Choose an orthogonal basis $e_1,\ldots,e_r$ of $J\otimes R$ with unit squared norms; rational Gram elimination gives such a basis. Put

\[
R_u(x)=B_J(x,u)u=B_J(u,u)P_u(x).
\]

Diagonal tensors are $R_{e_i}$. If the squared norms of $e_i,e_j$ have the same residue sign, then $e_i+e_j$ has unit norm and

\[
R_{e_i+e_j}-R_{e_i}-R_{e_j}
\tag{19}
\]

is their mixed tensor. If their signs differ, choose $k\ne i,j$. Both $u_\pm=e_i+e_j\pm e_k$ have unit norm. Their mixed tensor is exactly

\[
\tfrac12(R_{u_+}+R_{u_-})
-R_{e_i}-R_{e_j}-R_{e_k}.
\tag{20}
\]

Diagonal and mixed tensors span all self-adjoint endomorphisms because $B_J$ is unimodular. Equations (19)–(20) therefore prove the assertion over $R$ itself, without a completion or density argument. It follows from (18) that every fixed operator $A$ occurs in the $R$-span of realized triples, with some unwanted traces in $R\oplus3R$.

## Independent moving trace

We now generate the full remaining $R\oplus3R$. First choose a rank-two rational subspace $H\subset J\otimes\mathbb Q$ whose integral lattice over $R$ is unimodular and whose reduced quadratic form is anisotropic. Such a plane exists: diagonalize the reduced nondegenerate form, select two entries of the same sign, and lift their span. The common fixed orthogonal projection $P_H$ is integral over $R$.

Over $\mathbb F_3$,

\[
\langle1,1\rangle\cong\langle-1,-1\rangle.
\tag{21}
\]

For example the columns $(1,1)$ and $(1,-1)$ have Gram matrix $-I$ relative to $I$. Thus the finite plane induced by $H$ can be matched either to the discriminants of two $A_2$ factors or to those of two $E_6$ factors in $-q_C$. The complementary forms again match. The two choices of (6), with identity on the selected pair of moving factors and zero on the others, give realized triples

\[
(P_H,4,0),\qquad(P_H,0,12).
\tag{22}
\]

Both choices are available by (4). Their difference generates $(0,4,-12)$ in the $R$-span.

On a single $E_6$ factor define

\[
U=\frac{2-\alpha-\alpha^{-1}}4
=\frac{(1-\alpha)(1-\alpha^{-1})}4,
\tag{23}
\]

and extend it by zero on the fixed space and every other moving factor. The Weyl action is trivial on the discriminant, so $(1-\alpha)E_6^*\subset E_6$. The determinant $\det(1-\alpha)=\Phi_9(1)=3=\det E_6$ shows that this inclusion is equality. Consequently (23) sends $E_6^*\otimes R$ into $E_6\otimes R$. It acts as zero on the discriminant and preserves every graph lattice (7). It is self-adjoint and commuting, and its absolute trace is

\[
\operatorname{Tr}_{V_9}U=\frac{12-0-0}4=3.
\]

Thus $(0,0,3)$ is realized. Together with the difference of (22), it gives

\[
(0,1,0)=\tfrac14(0,4,-12)+(0,0,3).
\tag{24}
\]

Equations (18)–(24) prove that the realized companion triples span all of $\mathcal T$. Only finitely many are needed for any specified triple. By $R$-linearity and (16),

\[
\boxed{P(\mathcal T)\subset R.}
\tag{25}
\]

## Transfer to the original lattice

Equation (4) gives $r>s$. The [fixed-part trace theorem](order-nine-fixed-trace.md#result), including self-adjointness and rational replacement, therefore supplies a rational self-adjoint $\nu$-commuting operator $S$ with

\[
S(L\otimes R)\subset L\otimes R,
\qquad\operatorname{Tr}S\in R^\times.
\tag{26}
\]

Its triple satisfies (10), so (25) makes its selected primitive critical sum integral. Its untwisted and cube contributions are integral by the same arguments used above. The quadratic primary identity consequently gives

\[
\frac{\operatorname{Tr}S}{24}\dim W_n
=\operatorname{Tr}_{W_n}o(a_S)
\in R.
\tag{27}
\]

As before, integrality initially holds in an algebraic extension and descends because the left side is rational. The unit trace in (26) implies $3\mid\dim W_n$. Together with the [established factor eight](lattice-order-nine-projection.md#primitive-inserted-trace), this proves (1).

## Scope and review

The proof covers every actual mixed action satisfying $D=1$, $d_0=0$, and $b=0$, including arbitrary allowed fixed shifts and genuinely outer original actions. Its comparisons use actual even unimodular root companions. Individual primitive inserted characters need not agree across those companions; their six-term sum has the common linear formula (11), and only its critical coefficient is transferred. The note does not settle general defect one with order-nine fixed-discriminant factors or a nonzero fixed Gram rank modulo three.

The author, supervising literature agent, shifted-quadratic author, two independent local reviewers, and research lead passed the complete saved note and its dependencies, including every displayed equation. The reviews checked the actual graph companions, both exact projector identities, anisotropic-plane comparison, moving trace correction, universal primitive sum, arbitrary-operator cube integrality, and critical-coefficient transfer. A separate dependency reviewer independently checked the primitive formula and cube bound; the primary root and finite-order inner sources were reopened. No mathematical correction or scope change was required. Final review status: **PASS**. The note is frozen with the stated elementary-discriminant defect-one scope. The argument is algebraic and needs no numerical certificate.
