# Sixteen-dimensional Pauli Spin and parity gate

The real Pauli representation $R=(\mathbb R^2)^{\otimes4}$ of $G=2_+^{1+8}$ admits an explicit lift to $\operatorname{Spin}(16)$ carrying its central parity $t$ to **positive** Clifford volume. Consequently the direct-sum representation $3nR$ admits an actual positive-parity Spin lift for every $n\ge1$. There are $256$ Spin lifts over either fixed oriented representation, and all have the same positive parity value.

This is a bounded Spin and orientation result. It does not determine the integral String obstruction, construct a physical extension, or assert a sigma comparison.

## Ordered representation

Use the standard real matrices

\[
X=\begin{pmatrix}0&1\\1&0\end{pmatrix},
\qquad Z=\operatorname{diag}(1,-1).
\]

Index the ordered orthonormal tensor basis by $a=(a_1,a_2,a_3,a_4)\in\mathbb F_2^4$ in lexicographic order. Write its basis vectors as $e_a$. The generators act by

\[
X_i e_a=e_{a+\varepsilon_i},
\qquad Z_i e_a=(-1)^{a_i}e_a.
\]

Each has eight negative eigenvalues, and hence determinant one. They obey

\[
X_i^2=Z_i^2=t^2=1,
\qquad [X_i,Z_i]=t=-I,
\]

with $t$ central and all generators from distinct tensor factors commuting. The normal forms $t^c\prod_iX_i^{x_i}\prod_iZ_i^{z_i}$ give the stated group of order $512$. Its center and commutator subgroup are $\langle t\rangle$, and its abelianization is $A=C_2^8$.

Use the negative Clifford convention $e_a^2=-1$ and define the positive ordered volume

\[
\omega_{16}=e_{0000}e_{0001}\cdots e_{1111}.
\]

It is central in $\operatorname{Spin}(16)$, has square $(-1)^{16\cdot17/2}=1$, and projects to $-I_{16}$.

## Generator lift

For a fixed $i$, order the eight words with $a_i=0$ lexicographically and put

\[
f_{i,a}=\frac{e_a-e_{a+\varepsilon_i}}{\sqrt2},
\qquad
g_{i,a}=\frac{e_a+e_{a+\varepsilon_i}}{\sqrt2}.
\]

Set

\[
\widehat X_i=\prod_{a_i=0}f_{i,a},
\qquad
\widehat Z_i=\prod_{a_i=0}e_{a+\varepsilon_i},
\tag{1}
\]

using these fixed orders. Each product is the Clifford volume of an eight-dimensional negative eigenspace, so its orthogonal image is the desired involution. Each squares to

\[
(-1)^{8\cdot9/2}=1.
\tag{2}
\]

For commuting orthogonal involutions $B,C$, conjugation of the negative-space volume of $C$ by a Spin lift of $B$ multiplies it by $\det(B|_{C^-})$. This is $(-1)^{\dim(B^-\cap C^-)}$. For any two Pauli generators from distinct tensor factors, the common negative eigenspace has dimension four: each choice of their two eigenvalue signs has multiplicity $16/4=4$. Hence every required distinct-factor commutator of the lifts in (1) is one.

For a fixed factor, conjugation by $\widehat Z_i$ sends every $f_{i,a}$ to $g_{i,a}$. Since $\widehat X_i^{-1}=\widehat X_i$,

\[
[\widehat Z_i,\widehat X_i]
=\left(\prod_{a_i=0}g_{i,a}\right)
 \left(\prod_{a_i=0}f_{i,a}\right).
\tag{3}
\]

The $g$ block followed by the $f$ block is an orthonormal basis of all sixteen coordinates. Relative to the block of the eight $e_a$ with $a_i=0$ followed by their eight partners, its determinant is

\[
\det\left(\frac1{\sqrt2}
\begin{pmatrix}I_8&I_8\\ I_8&-I_8\end{pmatrix}\right)
=(-1)^8=1.
\tag{4}
\]

The permutation from the original lexicographic order to that zero-coordinate block followed by its partner block is also even. For $i=1,2,3,4$, its inversion counts are respectively

\[
0,\quad16,\quad24,\quad28.
\]

Explicitly the count is $\binom{2^{i-1}}2\,2^{2(4-i)}$: a zero block in a later prefix crosses a one block in each earlier prefix. Therefore the product in (3) is exactly $+\omega_{16}$ for every factor.

All defining relations consequently hold with

\[
\boxed{\widehat\rho(t)=\omega_{16},\qquad
\widehat\rho(X_i)=\widehat X_i,\qquad
\widehat\rho(Z_i)=\widehat Z_i.}
\tag{5}
\]

This constructs a genuine homomorphism $G\to\operatorname{Spin}(16)$ over the given orthogonal representation. The reverse same-factor commutator is also $\omega_{16}$ because this central element has order two. The result is an actual lift, not only an inference from the eigenvalue counts of individual elements.

## Direct sum and actual parity

Order $3n$ copies of $R$ consecutively, retaining the lexicographic order inside each copy. Their even Clifford algebras commute inside the Clifford algebra of the orthogonal direct sum. Define

\[
\widehat\rho_n(g)=\prod_{j=1}^{3n}\widehat\rho_j(g)
\in\operatorname{Spin}(48n),
\tag{6}
\]

where $\widehat\rho_j$ is (5) embedded in the $j$th orthogonal block. The commuting even factors make (6) a homomorphism, and its orthogonal image is precisely $3nR$.

At central parity it gives

\[
\boxed{\widehat\rho_n(t)
=\omega_{16,1}\omega_{16,2}\cdots\omega_{16,3n}
=\omega_{48n}.}
\tag{7}
\]

The last equality is the ordered product defining the positive total volume; no block permutation or extra sign is introduced. In particular, there is no odd-$n$ exception to positive parity. This construction does not require pairing the real copies into a complex representation, so it applies directly when $3n$ is odd.

## All Spin choices

For a fixed oriented representation with one lift, any other lift differs by a unique character into the central kernel $\{\pm1\}$ of the Spin cover. Here

\[
\operatorname{Hom}(G,C_2)
=\operatorname{Hom}(A,C_2)\cong C_2^8.
\]

Thus both $R$ and $3nR$ have exactly $256$ Spin splittings over their fixed oriented bundles. Every character kills $t$, since $t$ is a commutator. All $256$ lift choices therefore retain the parity values in (5) and (7); none changes them to negative volume.

The family lift can be twisted directly by any character. Restricting attention to a uniform choice of the same twisted lift on every block is unnecessary and would conceal choices when the number of blocks is even.

For the separate integral obstruction calculation, the frozen universal central-character argument applies in ranks sixteen and $48n$: changing the Spin lift preserves $\lambda$ itself. Indeed central multiplication has no mixed degree-four term on $B\operatorname{Spin}\times BC_2$, while the restriction of $\lambda$ to the central kernel factors through the weight-two Spin circle and vanishes. This leaves the value and order of the common class to the independent integral gate.

## Boundary

The oriented Pauli representation, all generator relations in Spin, the sign of central parity, the actual direct-sum lift for every $n$, and its complete character-twist family are established. The supervising independent reader read this entire saved file and passed its squares, commutators, orientation counts, direct-sum parity, all $256$ Spin choices, and central-twist invariance without correction. No String vanishing or physical conclusion is included.
