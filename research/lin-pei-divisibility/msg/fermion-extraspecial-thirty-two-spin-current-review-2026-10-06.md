# Fermion review of the real-thirty-two Spin and current gate

**The independent direct calculation passes.** This review treats the prescribed Pauli representation in real dimension thirty-two. It proves its signs in that dimension, including all anisotropic words, before using the resulting lift on the positive GSO seed. It does not establish an orbifold extension or compare a String orientation.

## Ordered Clifford lift

Index the positively oriented real basis by $u\in\mathbb F_2^5$ in increasing integer order

\[
\operatorname{index}(u)=u_1+2u_2+4u_3+8u_4+16u_5.
\]

Use $e_u^2=-1$. The negative-volume lifts of $X_i$ and $Z_i$ have sixteen unit-vector factors each. Their squares are $(-1)^{16\cdot17/2}=1$. Distinct-factor commuting generators have eight common negative directions; their lift commutator is $(-1)^{16\cdot16-8}=1$.

For the same factor, put $a_i=0$ and $b=a+\epsilon_i$, where $\epsilon_i$ is the binary coordinate vector, with the allowed $a$ in increasing order. Then

\[
\xi_i\zeta_i
=\prod_a\frac{e_a-e_b}{\sqrt2}\prod_a e_b
=\prod_a\frac{1+e_ae_b}{\sqrt2}.
\]

The grouping sign is $(-1)^{\binom{16}{2}}=1$. The pair-basis inversion counts for $i=1,\ldots,5$ are respectively

\[
0,\quad8,\quad24,\quad56,\quad120.
\]

Thus the pair basis has positive orientation in every case. This is the positive sixteen-quarter-plane lift, and its square is $+\omega_{32}$. The generator relations consequently define the actual homomorphism

\[
s_R:G\longrightarrow\operatorname{Spin}(32),
\qquad s_R(t)=+\omega_{32}.
\]

## Every anisotropic word

For $z\ne0$, let $D_z$ be the ordered Clifford product of the sixteen basis vectors satisfying $z\cdot u=1$, and put $D_0=1$.

Choose the least significant nonzero coordinate of $z$ as the dependent coordinate of this affine hyperplane. The other four coordinates, in their natural order, parametrize its ordered sixteen points without changing their integer ordering. A linear change of the five ambient coordinates therefore induces an affine permutation of four free binary coordinates. Every such permutation is even: a translation consists of eight transpositions, and an elementary transvection of four transpositions.

It follows that the basis permutation $P_B$, for $B\in\operatorname{GL}(5,2)$, satisfies the exact blade identity

\[
P_BD_zP_B^{-1}=D_{B^{-T}z}.
\]

The ambient permutation is itself orientation preserving, since a five-dimensional transvection has eight transpositions. All these identities therefore lift to Spin conjugation.

For the first two coordinate hyperplanes, the cross-inversion count is $120$ and the intersection has eight basis vectors. Hence the Clifford product sign is $(-1)^{120+8}=1$. Using the preceding exact covariance for any independent pair, and the square-one identity for an equal pair, gives

\[
D_zD_{z'}=D_{z+z'}.
\]

Let $H_{32}$ be the normalized real Walsh matrix. It has determinant $+1$. On the negative space of a coordinate $Z_i$, its change-of-basis matrix to the ordered negative eigenvectors of $X_i$ is the normalized Walsh matrix $H_{16}$, also of determinant $+1$. Thus

\[
C_x=H_{32}D_xH_{32}^{-1}
\]

has $C_{\epsilon_i}=\xi_i$ with no central sign. In particular $s_R(P(x,z))=C_xD_z$. The identity $P_BH_{32}=H_{32}P_{B^{-T}}$ implies

\[
P_B(C_xD_z)P_B^{-1}=C_{Bx}D_{B^{-T}z}.
\]

The general linear group is transitive on pairs with $x\cdot z=1$: choose $x$ followed by a basis of $\ker z$. All $31\cdot16=496$ anisotropic Pauli words are consequently conjugate to the already calibrated positive lift $\xi_1\zeta_1$. No dimension-sixteen sign theorem enters this argument.

An independent exact-integer computation was executed with Python through uv. It checked all thirty-one nonzero diagonal words and every nonzero pair $(x,z)$. All $496$ anisotropic $16\times16$ unnormalized Walsh minors were $+2^{32}$, and all $465$ nonzero singular pairs had zero minor. Dividing by $32^8$ gives the positive anisotropic Clifford scalar $1/256$, as required for sixteen quarter planes. It also checked the five inversion counts and the positive determinants of both normalized Walsh matrices.

## Actual GSO action

Now let $n$ be positive and even and put $k=3n/2$. Taking $k$ ordered real blocks gives

\[
s:G\longrightarrow\operatorname{Spin}(48n),
\qquad s(t)=\prod_{j=1}^k\omega_{32,j}=+\omega_{48n}.
\]

The block inclusions have even Clifford degree, so no reordering sign appears. The complex rank $24n$ is divisible by eight; the raw positive volume is therefore the element acting positively on the selected even half-spin representation.

Under the actual zero-mode action on $V_{D_{24n}^+}$, the kernel in Spin is $\{1,\omega_{48n}\}$ and the central element $-1$ acts as the nontrivial spinor sign $\tau$. Hence the displayed lift descends to a faithful action of $A=G/\langle t\rangle$. All $1024$ Spin lifts, including the displayed one, are its changes by characters $\chi:A\to C_2$; each still sends $t$ to the selected positive volume.

The direct anisotropic conjugacy gives the toral parameter

\[
a=(\tfrac14)^{24n}.
\]

A character change adds the quantum sign, represented by replacing $a$ with $a+\epsilon_1$. The actual lattice-twisted minimum is consequently

\[
\rho_\chi(v)=\frac{3n+\chi(v)}4\qquad(q(v)=1).
\]

For completeness, the two lattice cosets give minimum squared norm $(24n)/16$ for $a$. For $a+\epsilon_1$, the nearest integer and half-integer vectors both have the wrong $D$-parity; the minimal correction adds $1/2$ to squared norm. Dividing by two gives the stated additional $1/4$ in conformal weight.

A nonzero singular word has $24n$ positive and $24n$ negative real eigenvalues after repetition. Either Spin lift is conjugate to the usual half-angle representative: orient the negative space to match its volume lift and then orient the positive space to keep the total orientation. Equivalently, reversing one axis in each eigenspace conjugates the two lifts. Both branches have the exact minimum

\[
\rho_\chi(v)=\frac{3n}{2}\qquad(q(v)=0,\ v\ne0).
\]

Thus the cyclic type is

\[
T_\chi(v)=(n+\chi(v))q(v)\pmod2.
\]

For the required even $n$, the canonical choice has vanishing cyclic types. This is a numerical cyclic conclusion, with no general quotient-anomaly assertion supplied by this review.

## Fixed current and level

The five $Z_i$ have thirty-two distinct simultaneous real eigenlines, so their commutant consists of diagonal matrices. Commuting with the five translations $X_i$ then makes all diagonal entries equal. Consequently

\[
\operatorname{End}_G(R)=\mathbb R,\qquad
\operatorname{End}_G(R^{\oplus k})=I_{32}\otimes M_k(\mathbb R).
\]

Taking skew-adjoint elements gives the exact invariant current Lie algebra

\[
\mathfrak{so}(48n)^G=I_{32}\otimes\mathfrak{so}(k).
\]

The spinor summand of the seed starts at weight $3n\ge6$, so there is no additional seed weight-one summand.

For $k\ge6$, the standard long-root normalization is

\[
B_{\mathfrak{so}(k)}(X,Y)=\frac12\operatorname{Tr}_{\mathbb R^k}(XY).
\]

Restriction of the ambient level-one form multiplies this form by $32$. The fixed affine current level is therefore $32$. When $n=2$ and $k=3$, the standard $A_1$ form is instead $\frac14\operatorname{Tr}_{\mathbb R^3}(XY)$; the actual level is $64$. These claims concern the ordinary positive affine level, with the same conventional sign used on both compact real forms.

Every nonidentity canonical twisted module starts strictly above weight one: the least possible minimum is $3n/4\ge3/2$. Its constituents cannot add currents in any subsequently constructed extension. Extension existence is a separate gate.

## Whole-file review

**PASS, without correction.** After the independent calculation above, Lacia read the entire saved [Spin and current gate](clifford-extraspecial-thirty-two-spin-current-gate-2026-10-06.md) and its complete [integer checker](clifford-extraspecial-thirty-two-spin-check-2026-10-06.py). The saved checker was then executed with uv and passed all assertions.

The complete proof correctly covers the presentation, actual generator signs, ordered hyperplane multiplication, exact Walsh conjugacy of every anisotropic word, positive global parity even when $k$ is odd, all character modifications, faithful full-seed quotient action, both cyclic minimum calculations, and the exceptional $A_1$ level. Its orthogonal Lie types and dimension formula also agree with the independently computed multiplicity algebra.

In particular, the identity involving the two anisotropic shifted-lattice cosets has the correct parity: the integer all-ones vector has even sum $24n$. The singular-sector minimum is attainable in either parity branch by changing signs of half-integer coordinates. Neither step uses a complex structure on the odd-dimensional multiplicity space.

The proof retains the stipulated scope and does not promote the cyclic calculation to a complete anomaly or extension theorem. No frozen gate or canonical output was changed during this review.
