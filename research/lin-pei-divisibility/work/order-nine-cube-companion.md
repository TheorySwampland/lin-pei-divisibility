# Cube-fixed companion for balanced order nine

The full [entry](../ENTRY.md) governs this continuation. The Markdown style skill is applied. This note constructs an actual companion for every lattice in the [balanced order-nine reduction](order-nine-balanced-quadratic.md), preserving both fixed lattices and every nonidentity canonical twist–insertion character. It proves an exact character comparison. The additional modulo-27 theta congruence needed for the original Lin–Pei question remains open.

## Result

Let $L$ be positive definite, even, and unimodular of rank $24n$, with an exact order-nine isometry $\nu$ and an actual type-zero automorphism $g=\widehat\nu e^{2\pi i h_0}$ as in the balanced reduction. Assume

\[
\chi_\nu=\Phi_1^r\Phi_3^r\Phi_9^t,
\qquad K=L^\nu=J(9),\qquad t>r,
\tag{1}
\]

where $J$ is positive even unimodular. The established arithmetic and fixed-lattice conclusions are

\[
r=8a,\qquad t=r+4c,\qquad n=3a+c,\qquad
c>0,\quad c\equiv a\pmod3,
\qquad F=L^{\nu^3}=B(3),
\tag{2}
\]

where $B$ is positive even unimodular of rank $3r$. Put $\tau=\nu|_F$, also viewed as an isometry of $B$. Then there is an actual positive even unimodular lattice $L_{\mathrm a}$ with an exact order-nine isometry $\nu_{\mathrm a}$ of the same rational profile such that

\[
L_{\mathrm a}^{\nu_{\mathrm a}^3}=F,
\qquad L_{\mathrm a}^{\nu_{\mathrm a}}=K,
\qquad \nu_{\mathrm a}|_F=\tau.
\tag{3}
\]

The equalities identify the embedded lattices and their forms. In addition,

\[
L_{\mathrm a}=L_{\mathrm{reg}}\perp N(E_6^4)^c,
\qquad \operatorname{rank}L_{\mathrm{reg}}=9r=72a,
\tag{4}
\]

where $L_{\mathrm{reg}}$ is positive even unimodular. Write $Z_L=P_L(j)$ and $Z_{L_{\mathrm a}}=P_{L_{\mathrm a}}(j)$ in the classical coordinate $j=E_4^3/\Delta$. The standard lift of $\nu_{\mathrm a}$ is type zero and has an actual canonical holomorphic orbifold $W_{\mathrm a}$. For the original canonical orbifold $W$,

\[
\boxed{Z_W-Z_{W_{\mathrm a}}
=\frac{P_L(j)-P_{L_{\mathrm a}}(j)}9\in\mathbb Z[j].}
\tag{5}
\]

The companion has

\[
P_{L_{\mathrm a}}(j)=P_{L_{\mathrm{reg}}}(j)(j-432)^c,
\qquad 27\mid P_{L_{\mathrm a}}(0),
\qquad 24\mid\dim(W_{\mathrm a})_n.
\tag{6}
\]

Thus every coefficient of $P_L-P_{L_{\mathrm a}}$ is divisible by nine. The original stronger divisor $24\mid\dim W_n$ is equivalent to the still-unproved condition

\[
27\mid P_L(0)-P_{L_{\mathrm a}}(0).
\tag{7}
\]

When $3\nmid n$, this is exactly the residual Lin–Pei condition. No assertion that the original lattice splits as in (4) is made.

## Equivariant finite form

The [regular splitting criterion](order-nine-fixed-trace.md#regular-splitting-criterion) and its [cube-fixed consequence](order-nine-balanced-quadratic.md#local-splitting-and-shift) show that $B\otimes\mathbb Z_3$ is free of rank $r$ over $\mathbb Z_3[C_3]$, with a perfect invariant form. Moreover $B^\tau=J(3)$, since the same fixed subgroup has form $J(9)$ after scaling $B$ by three.

Choose a free orbit basis $e_1,\ldots,e_r$, and put $\mathcal N=1+\tau+\tau^2$. The vectors $\mathcal Ne_i$ form a $\mathbb Z_3$-basis of $B^\tau\otimes\mathbb Z_3$. For the Hermitian group-Gram matrix $H$, its augmentation satisfies

\[
\operatorname{aug}(H)_{ij}
=B_B(e_i,\mathcal Ne_j)
=\frac13B_B(\mathcal Ne_i,\mathcal Ne_j).
\tag{8}
\]

It is therefore a Gram matrix of $J\otimes\mathbb Z_3$. This is only a local basis calculation.

Reduce modulo three. The ring $A=\mathbb F_3[C_3]$ has involution $\bar z=z^{-1}$ and maximal ideal $\mathfrak m=(z-1)$ with $\mathfrak m^3=0$. Since $J$ has determinant one, the nonsingular augmentation form has square determinant and is isometric to the identity over $\mathbb F_3$. Indeed diagonalization gives entries $\pm1$, with an even number of minus signs, and each pair of minus signs is isometric to a pair of plus signs. Apply the corresponding constant basis change, so $H=I+T$ with every entry of $T$ in $\mathfrak m$.

Every entry of $T^3$ vanishes. In characteristic three this gives $H^3=(I+T)^3=I$. Use the Hermitian coordinate convention $f^*Hg$, where $*$ is conjugate transpose. The invertible column basis matrix $P=H$ then satisfies

\[
P^*HP=H^*HH=H^3=I.
\tag{9}
\]

For the equivalent convention $f^{\mathsf T}H\bar g$ used in the earlier group-Gram calculation, take $P=\bar H$ instead; the resulting congruence is again $H^3=I$. Consequently the ordinary reduced form of $B$ is equivariantly the coefficient pairing on $A^r$, or the dot product on $r$ regular triples.

Identify $A_F=F^*/F$ with $B/3B$ by $x\mapsto x/3$. Its discriminant quadratic form is $q_F(x)=Q_B(x)/3\pmod{\mathbb Z}$. Relative to the dot product, the numerator of $-q_F$ has coefficient $-1/2=1$ in $\mathbb F_3$. This agrees with the $A_2$ discriminant generator of quadratic value $1/3$. We have proved the equivariant isometry

\[
\boxed{(A_F,-q_F,\tau)
\cong(A_{A_2^{3r}},q_{A_2^{3r}},\text{$r$ disjoint three-cycles}).}
\tag{10}
\]

The assertion remains valid for $r=0$, with zero groups.

## Actual gluing

Use the actual lattice $N=N(E_6^4)$ and its pure $\Phi_9^4$ action constructed in [the prime-neighbor note](order-nine-prime-neighbor.md#root-lattice-model). Set

\[
C_{\mathrm a}=A_2^{3r}\perp N^c.
\]

Group the $A_2$ factors into $r$ triples. If $\gamma$ is an $A_2$ Coxeter element, act on each triple by

\[
(x_0,x_1,x_2)\longmapsto(\gamma x_2,x_0,x_1).
\tag{11}
\]

Its cube is $(\gamma,\gamma,\gamma)$, so its characteristic polynomial is $\Phi_9$. The Coxeter element acts trivially on the $A_2$ discriminant group, making the induced discriminant action the three-cycle in (10). Use the pure ninth-root action on $N^c$. The resulting action on $C_{\mathrm a}$ has characteristic polynomial $\Phi_9^{r+4c}=\Phi_9^t$ and exactly the finite form and action in (10).

Glue $F\perp C_{\mathrm a}$ along the graph of an equivariant anti-isometry (10). The graph is maximal isotropic: both discriminant groups have order $3^{3r}$, and the graph has that same order. Its overlattice $L_{\mathrm a}$ is therefore even and unimodular, and it is positive definite. The action preserves the graph and hence the actual overlattice.

The embeddings of $F$ and $C_{\mathrm a}$ are primitive. A vector in the overlattice whose $C_{\mathrm a}$ rational component vanishes has zero discriminant coordinate there; the graph condition then forces its $F$ component to lie in $F$. Thus $L_{\mathrm a}\cap F_{\mathbb Q}=F$, and the other assertion follows in the same way. The cube fixes precisely $F_{\mathbb Q}$ on the rational space, proving (3). Exact order nine follows from $c>0$.

Since $N^c$ is unimodular, no graph coordinate couples to it. It splits off globally, proving (4). The rank-24 seed character is $Z_N=j-432$, so (6)'s factorization and its divisor 27 follow.

The companion has the same unshifted conformal minimum as the original standard lift, because its rational eigenvalue profile agrees. The original shift is removed by the torus conjugation already proved in [the balanced reduction](order-nine-balanced-quadratic.md#local-splitting-and-shift). Hence the complete companion action is type zero. Every nonidentity power has positive moving oscillator energy, so the same established cyclic-orbifold existence theorem gives the actual $W_{\mathrm a}$. This argument uses type zero of the complete action; no separate type-zero assertion is needed for an individual $N$ factor. Applying the balanced reduction to the companion proves its last divisibility in (6).

## Character comparison

For an odd-order standard lift, its action on fixed momenta is trivial, and its powers are standard lifts. Thus, writing $T_{ij}$ for the canonical twist–insertion functions, the two nonidentity untwisted representatives are

\[
T_{01}=\Theta_K\frac{\eta(3\tau)^{t-r}}{\eta(9\tau)^t},
\qquad
T_{03}=\Theta_F\frac{\eta(\tau)^{3(t-r)}}{\eta(3\tau)^{3t}}.
\tag{12}
\]

All six primitive powers have the first function; both nonidentity cube powers have the second. The actual equality of $K,F$, their forms, and the rational profile makes these functions identical for $L$ and $L_{\mathrm a}$.

The nonzero pairs in $(\mathbb Z/9)^2$ form two $\mathrm{SL}_2(\mathbb Z)$ orbits, with representatives $(0,1)$ and $(0,3)$, distinguished by whether $\gcd(i,j,9)$ equals one or three. Type-zero canonical modular covariance at central charge $24n$ has no residual phase. Applying the same modular transformation to the two equal representative functions proves equality for every nonzero label pair.

Canonical projection gives

\[
Z_W=\frac19\sum_{i,j\bmod9}T_{ij}.
\tag{13}
\]

Only the zero pair can differ between the two constructions. Subtracting (13) proves (5). Both actual holomorphic characters lie in $\mathbb Z[j]$, so the claimed coefficientwise divisibility by nine follows. Since $(j-432)^c\equiv j^c\pmod9$, the coefficients of $j^d$ in $P_L$ for $0\le d<c$ are in particular divisible by nine.

Finally the balanced reduction gives $24\mid\dim W_n$ exactly when $27\mid P_L(0)$. Combining it with (6) proves the equivalence (7). Matching fixed lattices, equivariant discriminant forms, and nonzero canonical characters supplies the factor nine in (5); it does not by itself supply the further factor three in (7).

## Review

The author read back the complete saved proof, with particular attention to the Hermitian coordinate convention, primitive embeddings, the original shift, and canonical phases. The [independent whole-candidate review](../msg/normal-form-balanced-cube-companion-review-2026-10-06.md) passes the finite isometry, actual companion, and exact character comparison. Its [finite-form review](../msg/rank120-cube-companion-discriminant-review-2026-10-06.md), with an additional independent reader, passes (8)–(10). Its [gluing and character review](../msg/triple-leech-balanced-cube-companion-review-2026-10-06.md) passes the actual completion and canonical comparison. The [research lead's independent complete saved-file review](../msg/root-balanced-companion-review-2026-10-06.md#saved-file-gate) also passes every equation and the exact scope. Final author, independent, and research lead status: **PASS**. This note is frozen. The modulo-27 theta difference remains explicitly open. No predecessor certificate was rerun.
