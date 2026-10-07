# Review of the integral order-nine neighbor comparison

## Scope

This is an independent complete review of [Integral comparison for the balanced order-nine neighbor](2026-10-07-dyadic-order-nine-integral-neighbor-comparison.md), including all sixteen numbered equations. The [frozen balanced neighbor](../work/order-nine-balanced-neighbor.md), [frozen cube-fixed companion](../work/order-nine-cube-companion.md), and [frozen pure-ninth construction](../work/order-nine-pure-ninth.md) were used as read-only background. The [entry](../ENTRY.md) governs the work. The Markdown style skill is applied.

The review derives the new identities and checks their scope. No frozen certificate or lattice-shell enumeration was rerun. No canonical file, status file, result file, AGENTS.md, or frozen proof was changed.

## Verdict

**PASS.** The actual fixed-lattice calculation, sharp modulo-nine coefficient, integral norm lift, corrected scalar pairing, three-adic inverse, and limited finite-module witness are correct. The final saved wording explicitly restricts the inverse-preservation assertion to three-adic lattices and permits the appropriate extension containing the Weil phases. No mathematical correction remains.

The paper proves an actual counterexample to coefficientwise integrality of the uncorrected quotient by nine. It does not produce a counterexample to the divisibility conjecture. Its corrected quotient is integral, but its required top coefficient modulo three remains unproved.

## Orbit comparison

For an order-nine isometry, a vector outside the cube-fixed subspace has orbit length nine: an orbit of length one or three would be cube-fixed. Positivity makes the number of orbits at each norm finite. Thus equation (5), and consequently equation (1), are exact identities in integral power series.

The graph defining the actual diagonal neighbor consists of pairs $(a,b)$ with $a,b\in R^\perp$ and $b-a\in R$. A cube-fixed vector has zero rational moving component, so $b=0$. The graph condition becomes $a\in R$, proving $M_R^{\nu^3}=F_R$. This is the actual embedded fixed lattice, not a substitution of an arbitrary lattice with the same discriminant form.

On the cube-fixed lattices, the remaining order-three actions have fixed lattices $K=J(9)$ and $J$. Their nonfixed vectors have three-element orbits. This proves both congruences in equation (2), with the argument $9\tau_0$ required by Gram scaling. When $r=8$, the coefficients of $\Theta_{E_8}-1$ are divisible by three, so the claimed coefficientwise divisor three follows. The note correctly avoids the same blanket conclusion for arbitrary $J$.

## Actual fixed lattice

The profile and type-zero existence facts in equation (6) are exactly the facts of the frozen rank-168 construction. The new calculation uses only its rootlessness and actual nine-cycle on the nine $E_8$ factors.

For that cycle, its cube-fixed lattice is $\sqrt3 E_8^3$, and the induced order-three action cycles the three factors. Its fixed residue labels are the diagonal triples modulo $3E_8$, giving equation (7).

Write $u_i=b+3x_i$ and $s=b+x_1+x_2+x_3$. Orthogonal projection of $(u_1,u_2,u_3)/\sqrt3$ onto the fixed subspace gives

\[
\frac{(s,s,s)}{\sqrt3},
\]

whose norm is $\|s\|^2$. Subtracting it gives $\sqrt3(x_i-\bar x)_i$. The projected triple lies in $E_8\otimes A_2^*=(E_8\otimes A_2)^*$ because $E_8$ is unimodular. Conversely, for any projected triple and any desired $s\in E_8$, choosing $b=s-\sum_i x_i$ realizes that projected triple with this fixed component. Thus the two factors vary independently, establishing the lattice equality in equation (8), rather than only an inclusion.

The elementary identity

\[
3\sum_i\|x_i-\bar x\|^2
=\sum_{i<j}\|x_i-x_j\|^2
\]

verifies its norm normalization. A nonconstant triple has at least two nonzero pairwise differences. Each belongs to $E_8$ and has norm at least two, so the moving factor has minimum at least four. The triple $(x,0,0)$ with $x$ an $E_8$ root attains four. Therefore $F_R$ has exactly the 240 roots of its fixed $E_8$ factor.

The original lattice has $9\cdot240=2160$ roots. Every root of $M_R$ outside $F_R$ belongs to a nine-element orbit, so

\[
[q]\Theta_{M_R}\equiv240\equiv6\pmod9,\qquad
[q](\Theta_L-\Theta_{M_R})\equiv-6\equiv3\pmod9.
\]

This proves equation (3) and its exact three-adic valuation assertion without computing the other roots of the neighbor. It directly disproves coefficientwise division by nine for the uncorrected difference.

## Integral norm lift

The moving actions on $C$ and $C_{\mathrm a}$ are pure ninth-cyclotomic. Their cubes fix no nonzero rational vector and act trivially on their discriminant labels. Thus every nonzero vector in a fixed discriminant coset has a three-element cube orbit. At a label fixed by $\tau$, the full order-nine action preserves the coset and has nine-element orbits on its nonzero vectors. The two zero-vector terms cancel in $c^{\mathrm d}=c-c_{\mathrm a}$. This proves equation (9), including the zero label and the invariant-vector assertion.

An invariant coefficient vector on a three-element label orbit is in the image of $3N_\tau$ exactly when its common coordinate is divisible by three. At a fixed label, $3N_\tau$ is multiplication by nine. Therefore equation (10) is equivalent to equation (9), coefficient by coefficient. The displayed representative construction is integral and handles every label orbit. It neither divides an integral averaging operator nor assumes a modular transformation law for $z$.

For the ordinary bilinear coefficient pairing, $N_\tau$ is self-adjoint, and $N_\tau f=3f$. Hence

\[
\langle f,c^{\mathrm d}\rangle
=3\langle f,N_\tau z\rangle
=9\langle f,z\rangle.
\]

This checks the first identity of equation (4), including its normalization. If $z$ changes by $h\in\ker N_\tau$, then $3\langle f,h\rangle=\langle f,N_\tau h\rangle=0$, so the scalar pairing is unchanged in the torsion-free series ring.

The Tate quotient in equation (11) is also exact: each regular label orbit contributes zero and each fixed label contributes one copy of $\mathbf Z/3$. These fixed labels are indexed by $R$. The statement concerns an integral lift of coefficient data, not a new vector-valued modular form.

## Integral correction

The matrix in equation (12) is symmetric because $R\subset R^\perp$. It commutes with $\tau$, and summing twice over an $R$-coset gives

\[
S_R^2=|R|S_R=3^rS_R.
\]

Its relation to the frozen projection is exactly $S_R=3^rP_R$.

Expanding $\langle S_Rf,c\rangle$ gives the sum over all pairs of labels in $R^\perp$ whose difference lies in $R$, each with multiplicity one. This is the actual neighbor graph, so equation (13) has no missing averaging factor. The same calculation applies to the true companion, whose moving vector is indexed through its own gluing to the same $F$.

Since $S_Rf$ is $\tau$-invariant, the preceding norm-lift argument yields

\[
\Theta_{M_R}-\Theta_{M_{R,\mathrm a}}
=9\langle S_Rf,z\rangle.
\]

Subtracting this from the companion difference proves the second identity of equation (4). Both quotients are full-level weight-$12n$ modular forms with zero constant coefficient; hence they are cusp forms. Their Fourier integrality comes from the displayed pairings.

In the branch $3\nmid n$, both actual neighbors split $J$ and have character polynomials divisible by $j$, by the frozen general-rank factorization. Their top $\Delta^n$ coefficients vanish. Thus equation (14) is precisely the top coefficient of the corrected integral cusp form. The earlier statement that the uncorrected quotient has integral top coefficient $P_L(0)/9$ also follows: the companion difference is divisible by nine and $P_{L_{\mathrm a}}(0)$ is divisible by 27. Neither statement implies integrality of every coefficient of the uncorrected quotient.

## Three-adic boundary

Put $m=3^r$. Multiplication gives

\[
(1-S_R)\left(1+\frac{S_R}{1-m}\right)
=1+\frac{S_R-S_R^2}{1-m}-S_R
=1.
\]

The factors commute, so this is the two-sided inverse in equation (15). Since $r>0$, $1-m$ is a three-adic unit. Both maps preserve any $S_R$-stable lattice over $\mathbf Z_3$, or over the ring of integers of a finite extension of $\mathbf Q_3$. They also preserve its $\tau$-invariant submodule because they commute with $\tau$. Reduction modulo three gives $S_R^2=0$ and inverse $1+S_R$.

The final saved text correctly says “three-adic lattice” in both relevant assertions and allows an extension containing the Weil phases. This is the necessary scope: the inverse need not preserve an uncompleted $\mathbf Z$ lattice. No stability of the raw permutation lattice under normalized Fourier transformation is assumed. Commutation with the Weil operators is compatible with the inverse because the latter is a scalar polynomial in $S_R$.

Consequently this correction is an invertible integral change over the three-adic coefficient ring. It cannot create the missing factor three merely by killing a direction of the finite module. That operator statement does not settle divisibility of a specific theta correlation.

## Finite-module witness

There are at least three regular triples because $r=8a>0$. The proposed label has three coordinates equal to one, one in each of three distinct triples. Its ordinary quadratic numerator is $3=0$ in $\mathbf F_3$, so both discriminant quadratic numerators vanish. Its individual triple sums are nonzero, placing it outside $R^\perp$.

Its $\tau$-orbit has length three, and its negative orbit is disjoint because their nonzero entries are respectively one and minus one. Their union therefore has six labels, all outside $R^\perp$. The two proposed test vectors are invariant and antipodally symmetric, have matching quadratic support, and satisfy equation (9). The support also proves $S_Rf^{\mathrm{test}}=0$.

Their pairing is $6\cdot3=18$, so equation (16) gives $18/9=2$, as stated. More explicitly, $z^{\mathrm{test}}=\mathbf1_{\{a,-a\}}$ satisfies $3N_\tau z^{\mathrm{test}}=c^{\mathrm{test}}$ and $\langle(1-S_R)f^{\mathrm{test}},z^{\mathrm{test}}\rangle=2$. Thus the same witness applies directly to the integral corrected pairing. It can be read as coefficient data at positive integer exponents; it need not represent constant terms of theta series.

The note expressly excludes theta realization and modularity claims for these vectors. Its conclusion is exactly that the stated finite orbit and norm constraints alone do not force the extra factor three. Full actual theta identities, modular transformation laws, and additional geometry remain possible sources of the missing condition.

## Final saved-file check

The complete saved comparison note was read again after the three-adic wording clarification. All sixteen numbered equations and their surrounding scope statements pass. The review itself was read back after saving. Only this separate review file was written by this reviewer.
