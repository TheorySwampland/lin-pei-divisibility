# Balanced cube companion review

**PASS for the actual gluing, character comparison (3), and the stated companion divisor, conditional on the equivariant finite-form isometry (1).** The finite-form construction is assigned to a separate reviewer and is not used here without that hypothesis. This review concerns the new [cube companion candidate](literature-balanced-cube-companion-2026-10-06.md); it does not claim the remaining factor three for the original orbifold.

The frozen [balanced reduction](../work/order-nine-balanced-quadratic.md) supplies the shift removal, standard-lift convention, and canonical modular normalization. No old certificate was rerun.

## Actual graph completion

Write $\mu$ for the specified action on

\[
C_{\mathrm a}=A_2^{3r}\perp N(E_6^4)^c.
\]

The twisted three-cycle on a triple of $A_2$ factors has cube equal to the Coxeter element on each factor. Its characteristic polynomial is $\Phi_9$, so it and its cube are fixed-point-free. Its discriminant action is the ordinary three-cycle, because an $A_2$ Coxeter element acts trivially on $A_{A_2}$. The action on each $N(E_6^4)$ factor has polynomial $\Phi_9^4$ and preserves its tetracode glue. Consequently $\mu$ has polynomial $\Phi_9^{r+4c}=\Phi_9^t$, and $\mu^3$ has no fixed vectors.

Assuming (1), its graph is a maximal isotropic subgroup of $A_F\perp A_{C_{\mathrm a}}$. The resulting lattice $L_{\mathrm a}$ is positive definite, even, and unimodular. Its rank is

\[
3r+6t=9r+24c=24(3a+c)=24n.
\]

Equivariance extends $\tau\perp\mu$ to an isometry of this actual graph completion. It has exact order nine because $t>r$ and $c>0$. The graph embeddings of both constituent lattices are primitive. Since $\tau^3=1$ and $\mu^3$ is fixed-point-free,

\[
(L_{\mathrm a})^{\nu_{\mathrm a}^3}
=L_{\mathrm a}\cap F_{\mathbb Q}=F.
\]

The primitive fixed lattice is then $F^\tau=K$, with the same embedding and the same action on $F$. No global regular decomposition of the original lattice is required for these conclusions.

## Shift, order, and type

For clarity, apply the frozen balanced shift-removal argument to the original automorphism before comparing characters. It conjugates every allowed fixed shift away, leaving a standard lift of the original $\nu$. This preserves the canonical orbifold character. Thus the comparison includes all shifts allowed by the balanced theorem, not only an initially unshifted presentation.

Choose a standard lift of $\nu_{\mathrm a}$. Its order is exactly nine because the lattice isometry has odd order nine. The unshifted primitive momentum coset is $K^*$ in both lattices and contains zero. Therefore both actual lowest weights are

\[
\rho=\frac{3r+7t}{27}.
\]

The original type-zero hypothesis, equivalently the frozen condition $c\equiv a\pmod3$, makes the companion type zero as well. Every nonidentity power has positive moving oscillator energy, so the canonical orbifold exists in the same strongly rational holomorphic class.

The standard lift is trivial on $K$. Its third and sixth powers are trivial on $F$: their lattice-lift phases on $F$ are signs, and these powers have order three. Hence no unidentified character on $F$ occurs in the cube twining functions. This odd-order fact is essential to deriving equality from the fixed lattice data alone.

Individual $N(E_6^4)$ factors need not have type-zero lifts. No separate orbifold of such a factor is required: type zero is established for the entire action on $L_{\mathrm a}$.

## Nonzero canonical trace

After shift removal, the primitive untwisted twining functions depend only on $K$ and the common isometry profile. The cube untwisted twining functions depend only on $F$ and that profile. The preceding phase check makes both statements exact. In particular,

\[
Z_{0,1}=Z^{\mathrm a}_{0,1},
\qquad Z_{0,3}=Z^{\mathrm a}_{0,3}.
\]

There are precisely three $\mathrm{SL}_2(\mathbb Z)$ orbits of row pairs in $(\mathbb Z/9)^2$, distinguished by $\gcd(i,j,9)$. They are the primitive orbit of size $72$, the nonzero cube orbit of size $8$, and the zero pair. The first two are represented by $(0,1)$ and $(0,3)$ respectively.

Canonical type-zero modular covariance at central charge $24n$ has no remaining phase. It therefore matches every pair other than $(0,0)$. Applying the canonical orbifold average gives exactly

\[
Z_W-Z_{W_{\mathrm a}}
=\frac19\bigl(Z_L-Z_{L_{\mathrm a}}\bigr)
=\frac{P_L(j)-P_{L_{\mathrm a}}(j)}9.
\]

This is an equality of full actual characters. It does not substitute a whole cube-twisted module for its selected constituent. Both orbifold characters have integral polynomials in $j$, so the quotient polynomial above belongs to $\mathbb Z[j]$. Equivalently, the numerator polynomial is divisible coefficientwise by nine; a further factor of three has not been obtained.

## Companion divisor and scope

Because $N(E_6^4)^c$ is unimodular, the graph condition only involves $F$ and $A_2^{3r}$. Thus the seed lattice splits globally as

\[
L_{\mathrm a}=L_{\mathrm{reg}}\perp N(E_6^4)^c,
\qquad \operatorname{rank}L_{\mathrm{reg}}=9r=72a.
\]

The rank-24 $E_6^4$ lattice has $288$ roots, hence weight-one dimension $24+288=312$ and character $j-432$. Therefore

\[
P_{L_{\mathrm a}}(j)=P_{L_{\mathrm{reg}}}(j)(j-432)^c,
\qquad
P_{L_{\mathrm a}}(0)=P_{L_{\mathrm{reg}}}(0)(-432)^c\in27\mathbb Z.
\]

Here $c>0$, and $P_{L_{\mathrm{reg}}}\in\mathbb Z[j]$. If the frozen hypotheses allow $a=0$, the same argument uses the rank-zero lattice character $P_{L_{\mathrm{reg}}}=1$.

The balanced theorem applies to this companion because its actual fixed lattice is the same $J(9)$ and its profile is unchanged. It gives

\[
24\mid\dim(W_{\mathrm a})_n
\]

for every parameter allowed here, including those with $3\mid n$. This conclusion uses the theorem for the complete companion action, not a factorwise orbifold assertion.

For the original orbifold, the balanced theorem still gives only the exact equivalence

\[
24\mid\dim W_n
\quad\Longleftrightarrow\quad
27\mid P_L(0)-P_{L_{\mathrm a}}(0).
\]

When $3\nmid n$, this is the remaining Lin–Pei condition. When $3\mid n$, it asks for a stronger divisor than Lin–Pei requires. The candidate correctly leaves this congruence unproved; matching all nonzero trace pairs supplies division by nine, not the missing divisibility by twenty-seven.

## Review outcome

No mathematical correction is needed in the assigned part, subject to the independent verification of (1). An explicit sentence invoking the frozen shift removal before the standard-lift comparison would make its all-shift scope easier to audit. The construction and exact comparison are a valid reduction; they do not complete the balanced residual theorem.
