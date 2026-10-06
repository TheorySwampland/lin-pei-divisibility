# Half-spin integral gate review

Status: **PASS without correction** after reading the complete current [half-spin proof](modular-extraspecial-eight-spinor-integral-gate-2026-10-06.md), with the full unit entry and bounded extraspecial assignment already read. This review concerns every section of the saved proof, including its explicit lift and integral characteristic-class argument. No downstream anomaly or VOA inference is made.

## Explicit Clifford lift

The six proposed generator lifts have four orthogonal negative vectors each, so their squares are $(-1)^{10}=1$ and their orthogonal images are the stated Pauli generators. For generators in different tensor factors, the two negative spaces meet in dimension two. Conjugation of the negative-space volume therefore contributes determinant $+1$, proving all distinct-factor commutators are trivial.

For the same factor, conjugation by $\widehat Z_i$ sends every $f_{i,a}$ to $g_{i,a}$. The commutator is the product of the four $g$ vectors followed by the four $f$ vectors. The displayed orthogonal matrix has determinant $(-1)^4=1$. The three coordinate reorderings have inversion counts $0,4,6$, respectively, all even. Hence every same-factor commutator is the positive ordered volume $\omega$, rather than its negative. Since $\omega$ is central in $\operatorname{Spin}(8)$ and has square one, the full extraspecial presentation holds and gives an actual homomorphism carrying $t$ to $\omega$.

As a separate exact check, Clifford multiplication was implemented on the $256$ ordered basis blades with $e_i^2=-1$. Each $\widehat X_i$ was represented with exact dyadic coefficients by multiplying its four unnormalized differences and dividing by four; each $\widehat Z_i$ is an integral blade. All six generator squares and all fifteen unordered generator commutators were checked. The three same-factor commutators were $+\omega$ and the other twelve were the identity. This corroborates the symbolic sign derivation above.

## Integral half-spin identity

Either half-spin representation has eight weights $\tfrac12(\pm x_1\pm x_2\pm x_3\pm x_4)$ with fixed sign parity. Their sum is zero. Each diagonal square has total coefficient two and all mixed terms cancel. Therefore the rational torus calculation gives

\[
c_2(S^+)=-\sum_i x_i^2=-p_1(V_8).
\]

The proof promotes this equality to an integral identity on $B\operatorname{Spin}(8)$, where it is valid: that space is three-connected, its fourth homotopy group is $\mathbb Z$, and Hurewicz plus universal coefficients give torsion-free $H^4\cong\mathbb Z$. Equality of these two integral classes follows from their equal rational images there. Pullback is performed only after this integral equality has been established. Thus no torsion information about $BG$ is discarded by a rational calculation.

For the half-spin summand chosen in the note, $\omega$ acts as $+1$. The pulled-back representation consequently kills $t$ and factors through $A=C_2^6$. It is the direct sum of eight complex sign lines; a real half-spin structure is compatible but is not needed for the Chern argument. Their integral first Chern classes are killed by two, so twice every pair product is zero. The note correctly retains these pair products and concludes only $2c_2(S^+|_G)=0$. Combined with the integral universal identity, this gives $2p_1(R)=0$.

## Exact lower bound and family

The proposed generators $a=X_1Z_1$ and $b=Z_1X_2Z_2$ both square to $t$ and anticommute. They therefore give an actual quaternion subgroup with the same parity. On the first two real tensor factors they give the real quaternion module, and the third factor supplies multiplicity two. Consequently $R|_{Q_8}=H\oplus H$ and $p_1(R)|_{BQ_8}=-4c_2(\sigma)$.

The sphere-bundle Gysin argument correctly identifies $c_2(\sigma)$ as a generator of $H^4(BQ_8;\mathbb Z)=\mathbb Z/8$, rather than merely identifying the abstract group. Thus the restriction is nonzero of order two, proving the global order is exactly two.

Finally $(R_{\mathbb C})^{\oplus3n}$ is special unitary and realifies to $6nR$ with the correct orientation: the pairing permutation contributes $(-1)^{28}=1$. Parity has determinant-one path correction $(-1)^{12n}=1$, hence maps to positive volume. The integral identity

\[
\lambda(6nR)=3n\,p_1(R)
\]

has no Chern cross term because $c_1(R_{\mathbb C})=0$. All $64$ Spin lifts differ by characters killing $t$, and the frozen central-character argument preserves $\lambda$ itself. Thus every such lift has vanishing String obstruction exactly when $n$ is even, including $n\equiv2\pmod4$.

The complete saved proof passes. Its conclusion is restricted to the integral obstruction and normalized Spin data; the remaining physical and spectral gates are not supplied by this review.
