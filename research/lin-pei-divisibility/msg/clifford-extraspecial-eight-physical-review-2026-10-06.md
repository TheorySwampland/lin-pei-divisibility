# Review of the eight-dimensional extraspecial physical gate

**PASS.** Lacia read the entire saved [physical gate](fusion-extraspecial-eight-physical-gate-2026-10-06.md), including all extension and discrete-torsion statements, the exact charged-state intertwiner and its scalar square, all trace claims, and the final current algebra. No mathematical correction is required. The reviewed scope is the physical gate as written, with the frozen first gate as input; no spectral comparison is inferred.

## Extension and positivity

The extension argument has the required hypotheses in rank six. The seed is a positive-definite unimodular lattice VOA, and $A=C_2^6$ is finite solvable. [Carnahan–Miyamoto, Corollary 5.25](https://arxiv.org/html/1603.05645v4#S5.SS5) supplies the regular self-contragredient fixed VOA; its inherited vacuum and nonnegative grading give CFT type. The cited regularity implication supplies rationality and $C_2$-cofiniteness. No group-rank restriction occurs in this input.

[Gannon–Riesen, Theorem 3.1](https://arxiv.org/html/2410.00809v1#S3.SS1) applies after this strong-rationality check. The zero actual anomaly gives $\operatorname{Rep}(U)\simeq\mathcal Z(\operatorname{Vec}_A)$. Its restriction formula gives every $(v,\chi)$ exactly once in the corresponding actual twisted module because the centralizer is abelian with one-dimensional ordinary characters. Thus the count $64^2=4096$ and the claimed invertibility are correct.

Every nonvacuum simple $U$-module is positive: in the untwisted sector it omits the unique weight-zero vector, and otherwise it inherits the positive frozen twisted minimum. This justifies the needed use of the positivity-dependent calculation in the proof of [van Ekeren–Möller–Scheithauer, Theorem 4.1](https://arxiv.org/html/1507.08142#S4). In particular the VOA twist agrees with braided self-exchange. The proof uses $q_\Omega=-q_\Delta$ and the displayed formula for self-braiding, so it yields $c_{X,X}=e^{2\pi i q_\Delta(X)}$, with the sign used in the main note. Theorem 4.2 then gives the full strong-rationality and holomorphicity conclusions for an isotropic self-orthogonal subgroup.

The magnetic subgroup is isotropic for that actual conformal twist, and its orthogonal complement is itself by the character pairing. This establishes a genuine holomorphic extension with inherited conformal vector. The extension is not being assumed in order to derive its required conformal grading.

## Discrete torsion

The cohomology choices form $H^2(A,U(1))\cong(C_2)^{15}$, since the alternating commutator identifies this group with $\operatorname{Hom}(\Lambda^2A,U(1))$. The kernel of the commutator map is the symmetric extension class, which vanishes because $U(1)$ is divisible; upper-triangular binary cocycles realize every alternating bicharacter.

Changing the tensorator by a cocycle changes the central character at flux $v$ by $b_c(v,-)$, as in the graph (5). Any inverse convention gives the same graph here because every value is $\pm1$. Alternation gives $b_c(v,v)=1$, so the graph is isotropic for the actual conformal twist. Its order is $64$, hence it is Lagrangian in the nondegenerate group of order $4096$. Every one of these choices therefore supplies the stated extension. Nothing in this argument proves that the resulting VOAs or characters are pairwise different, and the main note correctly makes no such claim.

## Exact pair chart

For an anticommuting pair of unitary matrices, choosing a basis $f_j$ of one eigenspace of $P$ and its image $Qf_j$ in the other gives exactly (6), including the sign $\epsilon=Q^2$. Multiplying the whole basis by one unit scalar corrects the determinant of the basis change and leaves both matrices unchanged. Thus the conjugacy can be chosen inside $SU(24n)$ and lifts the specified canonical Spin action, not merely its orthogonal image.

For $q(v)=1$, the opposite-quarter path is traceless. For $q(v)=0$, making the half-angle path traceless changes the Spin endpoint by $(-1)^{6n}=1$. Both shifts in (7) are therefore the exact canonical branches. The insertion acts on the Cartan algebra by the pair-swap permutation for either value of $q(w)$. Its other signs remain in $\eta_H$ and have not been discarded.

The positive Li-shift convention is valid because these actual quotient automorphisms are involutions and $2u\in L$. In both cases $d=\sigma u-u=\mp2a$ lies in the spinor coset of $L$, as the number $r=12n$ of negative half-coordinates is even. The identities $\sigma d=-d$ and preservation of the physical shifted lattice follow.

## Intertwiner and scalar square

The displayed $T_d$ covers the identity between the two Li realizations: it preserves the physical charge and every oscillator creation operator. Its covariance coefficient identity is exactly bimultiplicativity of $\varepsilon_L$, and the powers of the formal coordinate agree because $\mu+\sigma u=\mu+d+u$. The natural $H$ map covers the actual insertion. Their composite (11) therefore implements that insertion on every lattice field and every Heisenberg field.

The scalar square (12) is correct. Acting twice on $e^\mu$ gives coefficient

$$
\eta_H(\mu)\eta_H(\sigma\mu+d)
\varepsilon_L(\sigma\mu,d)
\varepsilon_L(\mu-d,d).
$$

The actual charged-state product and $H^2=1$ give

$$
\eta_H(\sigma\mu+d)
=\eta_H(\sigma\mu)\eta_H(d)
\frac{\varepsilon_L(\mu,-d)}{\varepsilon_L(\sigma\mu,d)},
\qquad
\eta_H(\mu)\eta_H(\sigma\mu)=1.
$$

Substitution reduces the square to

$$
\eta_H(d)\varepsilon_L(\mu,-d)\varepsilon_L(\mu-d,d)
=\eta_H(d)\varepsilon_L(-d,d).
$$

Every $\mu$-dependent coefficient cancels, exactly as claimed. No choice setting $\eta_H=1$ is needed. This also shows why retaining the actual normalizer lift and its coefficients is sufficient; an explicit numerical evaluation of this scalar is unnecessary for the following zero trace. Irreducibility makes any other actual intertwiner a scalar multiple.

## Trace and current

Equation (13) is the decisive fixed-charge obstruction for both source types. Each old lattice coordinate difference is integral, while each paired physical difference is half-integral. Therefore the pair-swap permutation fixes no physical charge. At every conformal weight, the intertwiner permutes finitely many charge blocks without a fixed block, so its trace is zero independently of oscillator action, cocycle coefficients, or scalar normalization. The integral-weight restriction is also a sum of complete such blocks. Thus all $63\cdot32=2016$ claimed ordered-pair traces vanish, including every globally coherent normalization and every discrete-torsion modification. This does not claim zero on a further eigenspace projection for the insertion itself.

The complete current calculation is also correct. The simultaneous $Z_i$ eigenbasis and transitive $X_i$ translations give the real scalar commutant; the identical calculation with complex coefficients gives absolute irreducibility. Passing to $6n$ copies gives fixed skew-adjoint algebra $I_8\otimes\mathfrak{so}(6n)$. The positive GSO spinor sector starts at $3n$ and contributes no weight-one state. The normalized form is half the vector trace on both orthogonal algebras, so restriction multiplies it by exactly $8$. Since the seed level is one, the affine level is eight.

The frozen nontrivial twisted minima are at least $3/2$ for positive even $n$. No selected twisted constituent can add a weight-one state. Every graph extension has the untwisted summand $U$ alone and consequently has current algebra $D_{3n,8}$ of dimension $3n(6n-1)$. In particular the smallest parameter gives $D_{6,8}$ and dimension $66$. The inherited operator products preserve the computed level.

The independent [current-level audit](fermion-extraspecial-eight-current-level-gate-2026-10-06.md) and the [current and trace constituent](clifford-extraspecial-eight-current-trace-gate-2026-10-06.md) agree with these conclusions. The final statement that a separately verified conformal frame inside $U$ is inherited by every extension is immediate from their conformal inclusion; this does not itself assert the existence of such a frame.
