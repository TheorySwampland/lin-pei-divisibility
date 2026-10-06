# Eight-dimensional extraspecial obstruction review

Status: **PASS** after reading the complete current [obstruction note](modular-extraspecial-eight-integral-obstruction-2026-10-06.md), the complete [entry](../ENTRY.md), and the [bounded assignment](root-extraspecial-eight-next-2026-10-06.md). No mathematical correction is required. The quaternion sphere-bundle argument used by the note was also read directly in its linked source note. An additional independent reviewer checked the Spin lift, parity, and lift-independence calculation.

## Integral Chern check

For the real Pauli matrices, $T_v^{\mathsf T}=(-1)^{q(v)}T_v$ and conjugation acts by the character $B(-,v)$. Thus the $28$ skew basis matrices give the asserted actual decomposition of $\Lambda^2R$ into sign lines. Exchanging each hyperbolic coordinate with its partner identifies the character labels with the same quadratic form, so the coordinate counts apply to the Chern roots as written.

Independent enumeration of all $64$ binary labels gives $28$ anisotropic labels, six coordinate counts equal to $16$, three hyperbolic-pair counts equal to $10$, and twelve other pair counts equal to $8$. Consequently the square coefficients in $c_2$ are $\binom{16}{2}=120$, and its mixed coefficients are $16^2-10=246$ or $16^2-8=248$. Every product of first Chern classes of sign lines is killed by two. Their even coefficients therefore prove $c_2(\Lambda^2W)=0$ integrally; no generation or detection assertion about all of $H^4(BG;\mathbb Z)$ is needed.

The integral splitting-principle identity is

\[
c_2(\Lambda^2W)=6c_2(W)+21c_1(W)^2.
\]

Every Pauli generator has determinant one, so $c_1(W)=0$ and $6C=0$. Since the group has exponent four and $W$ is real, $\psi^3W=W$ by equality of characters. The integral Chern-root identity $c_2(\psi^3W)=9c_2(W)$ gives $8C=0$. Subtraction gives $2C=0$ directly. This argument never passes to the rational Chern character and never divides a torsion class. The standard integral splitting and Adams-operation framework is described in [Hatcher, *Vector Bundles and K-Theory*, §2.3 and Chapter 3](https://pi.math.cornell.edu/~hatcher/VBKT/VB.pdf).

## Exact lower bound

For $a=X_1Z_1$ and $b=Z_1X_2Z_2$, both quadratic values are one and $B(a,b)=1$. Hence $a^2=b^2=t$ and $ab=-ba$, giving the claimed $Q_8$ subgroup. The restricted complex character is four times the standard quaternion character, so $W|_{Q_8}=U^{\oplus4}$ and $P|_{Q_8}=-4c_2(U)$.

The free action on $S^3$ identifies its Borel sphere bundle with $S^3/Q_8$ up to homotopy. In the integral Gysin sequence, fibre integration is multiplication by eight because the fibre inclusion corresponds to the degree-eight covering. Thus $c_2(U)$ generates $H^4(BQ_8;\mathbb Z)=\mathbb Z/8$, and $-4c_2(U)$ is nonzero of exact order two. Together with the upper bound, this proves that $P$ has exact order two globally.

## Spin and parity check

Pairing the $6n$ real blocks produces $(W^{\oplus3n})_{\mathbb R}$ and the actual special-unitary lift through $SU(24n)$. Each paired orientation agrees with the product orientation because the interleaving permutation has sign $(-1)^{28}=1$.

At $t$, take a determinant-one path with $12n$ complex-plane angles ending at $+\pi$ and $12n$ ending at $-\pi$. Relative to the product of all positive half-turn factors, its Spin endpoint is $(-1)^{12n}\omega=\omega$. This verifies positive volume directly.

There are exactly $64$ lifts in total, or $63$ alternatives to any selected lift. Their ratios are the characters of $G/\langle t\rangle=C_2^6$, and every character kills $t$. All preserve the same parity normalization.

The integral special-unitary identity gives $\lambda=-3nC=3nP$. Equality for all lifts does not follow merely from equality of $p_1$, but the note supplies the needed stronger argument: central $C_2$ lies in the weight-two Spin circle, where $\lambda=2z^2$, hence restricts to zero on $BC_2$. Three-connectedness of $B\operatorname{Spin}(48n)$ removes every mixed degree-four Künneth term. Twisting by any character therefore preserves $\lambda$ itself. It follows that all $64$ lifts admit a String structure exactly when $n$ is even, including $n\equiv2\pmod4$.

## Scope

This review certifies the exact global obstruction and all normalized Spin choices. It does not infer vanishing of the bosonic quotient anomaly, existence of a VOA extension, a choice or uniqueness of String trivialization, or any spectral comparison. Those remain separate gates.
