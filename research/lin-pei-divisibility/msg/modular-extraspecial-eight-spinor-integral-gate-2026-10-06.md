# The rank-eight extraspecial integral gate by a half-spin representation

**The first integral gate passes at every even parameter, including $n\equiv2\pmod4$.** Let $G=2_+^{1+6}$ be the order-$128$ real Pauli group on $R=(\mathbb R^2)^{\otimes3}$. Then

\[
\boxed{p_1(R)\text{ has exact order }2\text{ in }H^4(BG;\mathbb Z).}
\tag{1}
\]

Consequently, for the special-unitary Spin lift of the rank-$48n$ representation $6nR$,

\[
\boxed{\lambda(6nR)=3n\,p_1(R)=0\quad\Longleftrightarrow\quad n\text{ is even}.}
\tag{2}
\]

This note proves the upper bound using an actual lift of $R$ itself to $\operatorname{Spin}(8)$ and a half-spin representation. The lower bound is detected on one explicit quaternion subgroup. It addresses only the bounded integral obstruction requested in [the prospect](root-extraspecial-eight-next-2026-10-06.md); it does not establish the quotient anomaly, actual orbifold existence, or spectral comparison.

## Pauli presentation

Index the ordered orthonormal basis of $R$ by binary words $a=(a_1,a_2,a_3)$ in lexicographic order. Let $e_a$ denote the corresponding basis vector. The operators are

\[
X_i e_a=e_{a+\varepsilon_i},\qquad
Z_i e_a=(-1)^{a_i}e_a,\qquad t=-I.
\]

They obey

\[
X_i^2=Z_i^2=t^2=1,\qquad
[X_i,Z_i]=t,
\]

with $t$ central and all generators from different tensor factors commuting. Every element has a unique expression $t^cX_1^{x_1}X_2^{x_2}X_3^{x_3}Z_1^{z_1}Z_2^{z_2}Z_3^{z_3}$. This gives the stated extraspecial group and

\[
A=G/\langle t\rangle\cong C_2^6.
\]

Each $X_i$ and $Z_i$ has four negative eigenvalues and determinant one. Thus $R$ is an oriented real representation.

## An actual Spin lift in dimension eight

Use the negative Clifford convention $e_a^2=-1$, and write

\[
\omega=e_{000}e_{001}e_{010}e_{011}e_{100}e_{101}e_{110}e_{111}.
\]

Then $\omega^2=1$, it is central in $\operatorname{Spin}(8)$, and its orthogonal image is $-I$.

For each $i$, order the four words $a$ with $a_i=0$ lexicographically, and put

\[
f_{i,a}=\frac{e_a-e_{a+\varepsilon_i}}{\sqrt2},\qquad
g_{i,a}=\frac{e_a+e_{a+\varepsilon_i}}{\sqrt2}.
\]

Define the two Clifford lifts by

\[
\widehat X_i=\prod_{a_i=0}f_{i,a},\qquad
\widehat Z_i=\prod_{a_i=0}e_{a+\varepsilon_i}.
\tag{3}
\]

Both products contain four mutually orthogonal unit vectors. They project to $X_i,Z_i$, and each squares to $(-1)^{4\cdot5/2}=1$.

For commuting orthogonal involutions $B,C$ with four-dimensional negative spaces, conjugation of a lift of $C$ by a lift of $B$ multiplies it by

\[
\det(B|_{C^-})=(-1)^{\dim(B^-\cap C^-)}.
\tag{4}
\]

This follows by conjugating the four oriented negative eigenvectors in its Clifford product. For generators belonging to distinct tensor factors the intersection dimension is two, so all the required distinct-factor commutators in (3) equal one.

For a fixed $i$, conjugation by $\widehat Z_i$ sends $f_{i,a}$ to $g_{i,a}$. Since $\widehat X_i^{-1}=\widehat X_i$,

\[
[\widehat Z_i,\widehat X_i]
=\left(\prod_{a_i=0}g_{i,a}\right)
 \left(\prod_{a_i=0}f_{i,a}\right).
\tag{5}
\]

Relative to the ordered block of four vectors $e_a$ followed by the corresponding four vectors $e_{a+\varepsilon_i}$, the orthogonal change to the displayed $g$ block followed by the $f$ block has determinant

\[
\det\left(\frac1{\sqrt2}
\begin{pmatrix}I_4&I_4\\ I_4&-I_4\end{pmatrix}\right)
=(-1)^4=1.
\]

The coordinate permutation placing the $a_i=0$ words first and their partners second is also even. For $i=1,2,3$ its inversion count is respectively $0,4,6$. Therefore the ordered orthonormal product in (5) is exactly $\omega$, with the same sign for all three factors.

All defining relations consequently hold with

\[
t\longmapsto\omega,\qquad
X_i\longmapsto\widehat X_i,\qquad
Z_i\longmapsto\widehat Z_i.
\]

This constructs a genuine homomorphism

\[
\boxed{\widehat\rho:G\longrightarrow\operatorname{Spin}(8)}
\tag{6}
\]

lifting $R$ and carrying parity to its positive volume. The construction uses only the defining Clifford relations; an assumed projective lift would not suffice here.

## Half-spin identity in integral degree four

Let $V_8$ be the universal real vector representation of $\operatorname{Spin}(8)$, and let $S^+$ be the complex half-spin representation on which $\omega$ acts as $+1$. Its complex dimension is eight. The exact integral identity is

\[
\boxed{c_2(S^+)=-p_1(V_8)
\quad\text{in }H^4(B\operatorname{Spin}(8);\mathbb Z).}
\tag{7}
\]

Here is a derivation that retains the integral issue. On a maximal torus let $x_1,x_2,x_3,x_4$ denote the rational Euler roots of the four real rotation planes. The eight half-spin weights are

\[
\frac12(\pm x_1\pm x_2\pm x_3\pm x_4)
\]

with one fixed parity of minus signs. For either parity their sum is zero, and the sum of their squares is $2\sum_i x_i^2$, since all cross coefficients cancel. Thus

\[
c_2(S^+)=-\frac12\sum_{\mu\text{ a weight}}\mu^2
=-\sum_i x_i^2=-p_1(V_8)
\]

rationally. The group $B\operatorname{Spin}(8)$ is $3$-connected and has $\pi_4\cong\mathbb Z$. Hurewicz and universal coefficients therefore give $H^4(B\operatorname{Spin}(8);\mathbb Z)\cong\mathbb Z$. There is no torsion that could distinguish the two integral classes with the same rational image. This proves (7) integrally. No detection assertion for $H^4(BG;\mathbb Z)$ is being inferred from a torus calculation on $G$.

Pull $S^+$ back along (6). Since $t$ acts as $+1$, the resulting complex representation factors through the elementary abelian quotient $A$. It is therefore a direct sum of eight complex sign characters,

\[
\widehat\rho^*S^+=\chi_1\oplus\cdots\oplus\chi_8.
\]

For $a_j=c_1(\chi_j)$ we have $2a_j=0$, including when a character is trivial. Consequently

\[
c_2(\widehat\rho^*S^+)=\sum_{j<k}a_ja_k,
\qquad
2c_2(\widehat\rho^*S^+)=0.
\]

Naturality of (7) now gives the integral upper bound

\[
\boxed{2p_1(R)=0.}
\tag{8}
\]

The proof retains the possibly nonzero pair products of first Chern classes of sign characters. It does not discard this two-torsion contribution.

## Quaternion lower bound

Inside $G$, take

\[
a=X_1Z_1,\qquad b=Z_1X_2Z_2.
\]

They satisfy $a^2=b^2=t$ and $ab=tba$, hence generate $Q\cong Q_8$ with central element $t$. Their action is confined to the first two tensor factors. On that real four-dimensional space it is the defining quaternionic representation $H$; the third tensor factor is trivial. Equivalently, the character is four at the identity, minus four at $t$, and zero elsewhere. Thus

\[
R|_Q\cong H\oplus H.
\tag{9}
\]

Let $\sigma$ be the defining complex two-dimensional representation of $Q_8\subset SU(2)$. Its underlying real representation is $H$, and $H\otimes\mathbb C\cong\sigma\oplus\sigma$. Therefore

\[
p_1(H)=-2c_2(\sigma),\qquad
p_1(R)|_{BQ}=-4c_2(\sigma).
\tag{10}
\]

The class $c_2(\sigma)$ generates $H^4(BQ_8;\mathbb Z)\cong\mathbb Z/8$. One direct justification is the oriented sphere-bundle Gysin sequence: the associated unit sphere bundle has total space homotopy equivalent to $S^3/Q_8$, and the fiber inclusion is the degree-eight covering $S^3\to S^3/Q_8$. Fiber integration in degree three therefore has image $8\mathbb Z\subset H^0(BQ_8;\mathbb Z)=\mathbb Z$. The next map sends one to the Euler class $e(H)=c_2(\sigma)$, while $H^4(S^3/Q_8;\mathbb Z)=0$. This proves the stated cyclic group and generator.

The last class in (10) is nonzero of order two. Together with (8), this proves the exact order assertion (1).

## Consequence for the proposed family

The complex representation $R_{\mathbb C}=R\otimes\mathbb C$ has determinant one. The special-unitary representation

\[
W=(R_{\mathbb C})^{\oplus3n}
\]

has underlying real representation $6nR$. Since $c_1(R_{\mathbb C})=0$,

\[
\lambda(W_{\mathbb R})=-c_2(W)
=-3n\,c_2(R_{\mathbb C})=3n\,p_1(R).
\tag{11}
\]

The complex orientation agrees with the chosen real ordering: interleaving the real and imaginary copies of an eight-dimensional space requires $8\cdot7/2=28$ swaps. On $W$, parity is $-I$ in complex dimension $24n$; its special-unitary Spin lift is $(-1)^{12n}$ times the positive real volume, hence the positive volume.

All other Spin lifts of $6nR$ differ by a character of $G$, and every such character kills its commutator $t$. They are thus indexed by $\operatorname{Hom}(A,C_2)$ and retain the same parity normalization. The frozen central-Spin-character invariance of $\lambda$ applies, so (11) and its vanishing criterion do not depend on that choice.

Since $p_1(R)$ has exact order two, (11) vanishes exactly for even $n$. In particular the integral String obstruction does not exclude the target residue class $n\equiv2\pmod4$. This result permits the remaining first-gate investigations; it does not supply any of their physical or anomaly conclusions.

## Review

The author has read the full saved proof. An independent topological reader also read the entire saved file and passed the actual Spin presentation, the common positive volume sign and inversion counts $0,4,6$, the integral universal half-spin identity, descent to the quotient with the sign-character Chern products retained, the explicit quaternion lower bound, and the orientation, parity, and obstruction calculation for $6nR$. No correction was requested.
