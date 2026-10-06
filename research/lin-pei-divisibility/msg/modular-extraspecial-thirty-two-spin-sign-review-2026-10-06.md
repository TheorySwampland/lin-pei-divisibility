# Independent review of the real thirty-two-dimensional Spin and current gate

**PASS.** The entire saved [Spin and sign proof](modular-extraspecial-thirty-two-spin-sign-gate-2026-10-06.md), including every numbered display and its scope statement, has been read independently. No mathematical correction is required. The review checks the actual ordered Clifford lift, rather than only its orthogonal character.

## Ordered relation

With $e_u^2=-1$, each specified negative-sixteen-space volume squares to $(-1)^{136}=1$. For generators in distinct tensor factors, the common negative eigenspace has dimension eight, so the induced determinant and the Spin commutator are both positive. For a same-factor pair, moving the sixteen partner vectors into adjacent positions costs $\binom{16}{2}=120$ transpositions. The resulting product is exactly

\[
\widehat X_i\widehat Z_i
=\prod_{u_i=0}\frac{1+e_ue_{u+\varepsilon_i}}{\sqrt2}.
\]

In the source's increasing integer order, the paired coordinate permutation has $2^{5-i}\binom{2^{i-1}}2=8(2^{i-1}-1)$ inversions: $0,8,24,56,120$. Each is even. Squaring this quarter product therefore gives $+\omega_{32}$, with no dependence on a change of tensor-bit convention. These relations establish the actual homomorphism and its central sign.

## Complete quarter sign

The hyperplane orientation argument is valid. Solving for the least significant nonzero coordinate of $z$ parametrizes $I_z$ affinely by four bits in increasing order: the solved coordinate depends only on higher bits and cannot change a comparison determined by the most significant differing free bit. Every induced affine permutation of those four bits is even, since translations have eight transpositions and elementary transvections have four. The ambient linear permutations are likewise even on thirty-two points.

This proves the exact Clifford covariance of $D_z$. For distinct labels, reduction to $I_{\varepsilon_1},I_{\varepsilon_2}$ is legitimate. Their cross-inversion count is $\sum_{r=0}^{15}r=120$ and their intersection has eight elements. The extra negative squares therefore contribute an even exponent, establishing $D_zD_{z'}=D_{z+z'}$ for every pair, including the equal and zero cases.

The five-variable normalized Walsh matrix has determinant $+1$. Its restriction from the negative $Z_i$ basis to the specified negative $X_i$ basis is the four-variable normalized Walsh matrix, also of determinant $+1$. Thus $C_x=HD_xH^{-1}$ is exactly the product of the chosen $X_i$ lifts. The source's covariance then sends every pair with $x\cdot z=1$ to $(\varepsilon_1,\varepsilon_1)$. There are $31\cdot16=496$ such pairs. Consequently all canonical anisotropic words have the positive sixteen-plane quarter branch and scalar part $2^{-8}$.

The Walsh-minor consequence has the correct orientation and exponent. In the exterior expansion of $C_x$, the coefficient of the ordered blade $D_z$ is $\det H[I_z,I_x]$. Its Clifford scalar pairing with $D_z$ introduces no sign because a degree-sixteen blade squares to one. Rescaling its sixteen columns by $\sqrt{32}$ multiplies the determinant by $2^{40}$, so the unnormalized minor is $2^{40}2^{-8}=+2^{32}$.

## Repetition and choice

Even Clifford elements on separate blocks commute. The ordered product of $k$ positive block volumes is $+\omega_{32k}$ for every $k$, including odd $k=3n/2$. The same oriented block conjugacies give the positive $16k=24n$-plane quarter reference. Every other lift is its product with a scalar character of $G$. There are $|\operatorname{Hom}(G,\{\pm1\})|=2^{10}=1024$ choices, and all characters vanish on the derived element $t$. Thus all lifts have positive central parity; only the specified canonical lift is asserted to have every canonical quarter word positive.

The paired special-unitary comparison also passes. The product of two identical Spin lifts is independent of their common scalar ambiguity and descends to a lift of $SO(32)\to SO(64)$. It agrees with the lift obtained through $SO(32)\subset SU(32)$ by connectedness and its identity value. The block-to-complex coordinate permutation has $\binom{32}{2}=496$ inversions, so this comparison preserves the specified positive orientation. It is applied precisely when $k$ is even.

## Current normalization and boundary

The $4^5=1024$ tensor Pauli matrices span the full real matrix algebra, giving commutant $I_{32}\otimes\operatorname{End}(\mathbb R^k)$ and fixed skew part $\mathfrak{so}(k)$. The seed spinor begins in weight $3n>1$. The cited semispin action kills positive volume and lets scalar Spin $-1$ act trivially on the currents, so every scalar-character choice has the stated same fixed current algebra.

For $k\ge6$, restriction of the ambient normalized form $\tfrac12\operatorname{Tr}_{32k}$ gives $32$ times $\tfrac12\operatorname{Tr}_k$, hence level $32$. At the allowed exceptional value $n=2$, $k=3$, the normalized $A_1$ form is $\tfrac14\operatorname{Tr}_3$; the level is therefore $64$. The source's $A_1$, $D_{3n/4}$, and $B_{(3n-2)/4}$ cases and dimension $k(k-1)/2$ all agree with these normalizations.

This verdict certifies the actual Spin/sign and fixed-current gate only. It supplies no integral String class, quotient anomaly, extension existence, orbifold coherence phase, or sigma comparison. The source correctly reserves transfer of the fixed current to an orbifold extension for a separate nonvacuum-weight argument.
