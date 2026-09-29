# Internal involution route

## Result and scope

Let \(V\) belong to the exact class in [the problem](../input/problem.md), with central charge \(24n\), and let \(g\) be an automorphism of order \(2\) and type zero. Write

\[
d=\dim V_n,\qquad
a=\operatorname{Tr}_{V_n}g,\qquad
e=\dim(V_n)^{g=-1}=\frac{d-a}{2},\qquad
b=\dim V(g)_n.
\]

Here \(V(g)\) is the unique irreducible \(g\)-twisted module. Type zero means that its lowest conformal weight belongs to \(\frac12\mathbb Z\). Then

\[
\boxed{b\equiv a\pmod{24}.}
\tag{1}
\]

If the standard type-zero orbifold \(W=V^{\operatorname{orb}(g)}\) exists in the requested VOA class, then

\[
\boxed{\dim W_n\equiv2d-3e\pmod{24}.}
\tag{2}
\]

In particular, \(3\mid\dim V_n\) if and only if \(3\mid\dim W_n\). Thus the \(3\)-primary part of Lin–Pei is preserved in both directions by every such involution orbifold.

For the \(2\)-primary part, suppose the seed already satisfies Lin–Pei. Put \(D_2=2^{\max(0,2-v_2(n))}\). Then the orbifold satisfies the full conjecture if and only if \(D_2\mid e\). Explicitly:

| Parameter | Remaining condition |
| --- | --- |
| \(n\) odd | \(4\mid\dim(V_n)^{g=-1}\) |
| \(n\equiv2\pmod4\) | \(2\mid\dim(V_n)^{g=-1}\) |
| \(4\mid n\) | None |

No universal assertion about these eigenspace conditions is proved here. In particular, (2) does not establish arbitrary involution closure of the full conjecture.

## Exact modular normalization

Set

\[
G(\tau)=\operatorname{Tr}_Vgq^{L_0-n},
\qquad
H(\tau)=\operatorname{Tr}_{V(g)}q^{L_0-n}.
\]

The twined-to-twisted transformation has coefficient exactly \(+1\):

\[
G(-1/\tau)=H(\tau).
\tag{3}
\]

This is [van Ekeren–Möller–Scheithauer, Proposition 5.5](https://arxiv.org/abs/1507.08142), specifically \(\lambda_{0,i}=1\). It is not an arbitrary phase convention. Their proof does not impose the positive-twisted-weight hypothesis needed later for the orbifold extension.

The ordinary grading gives \(G(\tau+1)=G(\tau)\), and type zero gives \(H(\tau+2)=H(\tau)\). Equation (3) therefore makes \(G\) invariant under \(T\) and \(ST^2S\), which generate \(\Gamma_0(2)\) up to \(-I\). Thus \(G\) is a scalar modular function for \(\Gamma_0(2)\), holomorphic on the upper half-plane and with poles allowed only at its two cusps.

Its expansion at infinity lies in \(\mathbb Z((q))\), because the involution eigenvalues are \(\pm1\). At the other cusp, \(H\) lies in \(\mathbb Z((Q))\), where \(Q=q^{1/2}\), because its coefficients are dimensions and its exponents belong to \(\frac12\mathbb Z\).

For the VOA extension, a sufficient standard hypothesis is positivity of the nonvacuum fixed-point modules, as in the same paper's Theorem 5.16. Equation (1) needs only the modular trace facts just stated; equation (2) additionally concerns the actual standard extension when it exists.

## Integral function ring

Define

\[
t(\tau)=\left(\frac{\eta(\tau)}{\eta(2\tau)}\right)^{24}
=q^{-1}\prod_{m\geq1}(1+q^m)^{-24},
\qquad
u(\tau)=\frac{4096}{t(\tau)}.
\]

The eta transformation law, recorded for example in [DLMF 23.18.5](https://dlmf.nist.gov/23.18.E5), gives

\[
t(-1/\tau)=u(\tau/2),\qquad
u(-1/\tau)=t(\tau/2).
\tag{4}
\]

Both functions are \(\Gamma_0(2)\)-invariant. The function \(t\) has a simple pole at infinity and a simple zero at the cusp zero; \(u\) has the opposite divisor. Their expansions are

\[
t=q^{-1}-24+276q-2048q^2+\cdots,
\qquad
u=4096q+98304q^2+\cdots.
\]

**Integral two-cusp lemma.** A \(\Gamma_0(2)\)-modular function \(F\), holomorphic away from the cusps and integral in the local parameters \(q\) and \(Q\), has a unique expression

\[
F=A_0+\sum_{r\geq1}A_rt^r+\sum_{r\geq1}B_ru^r,
\qquad A_0,A_r,B_r\in\mathbb Z,
\tag{5}
\]

with finitely many nonzero coefficients. Equivalently, this ring is \(\mathbb Z[t,u]\) with \(tu=4096\).

To prove this without an integral-model assumption, remove the principal part at infinity by successive integer multiples of \(t^r\), whose leading term is \(q^{-r}\). Equation (4) shows that each subtraction has an integral expansion holomorphic at the other cusp. Next remove the principal part at the cusp zero by successive integer multiples of \(u^r\); there the transformed leading term is \(Q^{-r}\). These subtractions are integral and holomorphic at infinity. What remains is a globally holomorphic function on the compact modular curve, hence a constant, and that constant is integral by its expansion at infinity. Uniqueness follows from comparing the principal parts at the two cusps.

This argument applies directly to \(F=G\). It establishes precisely the proposed integral ring; it does not infer it merely from rational-function field identities.

## Constant coefficient calculation

For every positive integer \(r\), put

\[
C_r=\operatorname{CT}_q(t^r).
\]

Then

\[
C_r\in24\mathbb Z.
\tag{6}
\]

Indeed, let \(P(q)=\prod_{m\geq1}(1+q^m)\) and \(D=q\,d/dq\). Since

\[
D\log P(q)
=\sum_{m\geq1}\frac{m q^m}{1+q^m}\in q\mathbb Z[[q]],
\]

the coefficient of \(q^r\) in

\[
D(P^{-24r})=-24r(D\log P)P^{-24r}
\]

gives \(rC_r=-24rN_r\) for an integer \(N_r\). Cancellation of the nonzero integer \(r\) proves (6). This is an exact argument for every \(r\), with no modular-form congruence or finite computation assumption.

Applying (5) to \(G\), the two cusp constants are

\[
a=A_0+\sum_{r\geq1}A_rC_r,
\qquad
b=A_0+\sum_{r\geq1}B_rC_r.
\]

They are congruent modulo \(24\), proving (1). Equivalently, the modular trace obeys the stronger congruence

\[
\operatorname{CT}\bigl(G+G|S+G|ST\bigr)
\equiv3\,\operatorname{CT}(G)\pmod{48}.
\]

In the standard extension, \(W=V^{g}\oplus V(g)_{\mathbb Z}\). Because \(n\) is an integer, its weight-\(n\) dimension is therefore

\[
\dim W_n=\frac{d+a}{2}+b.
\]

Substitute \(b=a+24z\) and \(a=d-2e\) to obtain (2).

## Verification and limit

The first constants are

\[
C_1=-24,\quad C_2=1128,\quad C_3=-59712,\quad
C_4=3331176.
\]

Direct integer coefficient calculations checked (6) for \(1\leq r\leq12\). The durable [cusp_check.py](cusp_check.py), run with `uv run research/lin-pei-divisibility/work/cusp_check.py`, independently compares a finite binomial-product expansion with the logarithmic recurrence for powers 1 through 24 at each of the five primes used here. It also verifies the Leech and Leech-square inversion constants 0 and 197736. All checks passed. These finite checks supplement the all-order proof. The trace-audit reviewer independently verified the exact \(S\)-coefficient, the \(\Gamma_0(2)\) invariance, the pole-removal proof of (5), and the final congruence.

For Leech-lattice inversion at central charge \(24\), \(G=t\), so \(a=-24\) and \(b=0\); the formula yields the moonshine weight-one dimension \(0\). For the formal modular calculation \(G=t+24\), the two constants are \(a=0\), \(b=24\), also illustrating (1).

The exact remaining difficulty for general involution closure is the stated eigenspace congruence. Neither integrality of the two cusp expansions nor the type-zero modular transformation law proves it in this argument. A formal function satisfying these modular requirements is not an actual VOA counterexample.

## Odd-prime complement

The same argument gives additional unconditional character congruences for internal type-zero automorphisms of prime order

\[
p\in\{3,5,7,13\}.
\]

Continue to assume \(c=24n\), and assume that the standard orbifold \(W\) exists in the specified VOA class when making a statement about \(W\). Put

\[
d=\dim V_n,\qquad
e=d-\dim(V_n)^g,\qquad
d'=\dim W_n,\qquad K=\frac{24}{p-1}.
\]

Then \(e\) is even and

\[
\boxed{d'\equiv p d-(p+1)e\pmod{2K}.}
\tag{7}
\]

In particular:

| Order \(p\) | Consequence | Divisibility preserved in both directions |
| --- | --- | --- |
| \(3\) | \(d'\equiv3d\pmod8\) | The full required \(2\)-primary part |
| \(5\) | \(d'\equiv5d\pmod{12}\) | The full Lin–Pei divisor |
| \(7\) | \(d'\equiv7d\pmod8\) | The full required \(2\)-primary part |
| \(13\) | \(d'\equiv d\pmod4\) | The full required \(2\)-primary part |

### Aggregated trace

For this proof, use the sums

\[
G=\sum_{a=1}^{p-1}T(0,a),\qquad
H=\sum_{a=1}^{p-1}T(a,0),
\]

where \(T(i,j)\) is the canonical twisted trace for the pair \((g^i,g^j)\). In the type-zero normalization, [EMS, Theorem 5.13](https://arxiv.org/abs/1507.08142) gives phase-free \(S\) and \(T\) covariance when \(24\mid c\). For a matrix in \(\Gamma_0(p)\), the row labels \((0,a)\) are therefore permuted among themselves. Consequently \(G\) is a scalar \(\Gamma_0(p)\)-modular function, and \(G|S=H\).

Both \(G/2\) and \(H/2\) have integral cusp expansions. To see this at infinity, the invariant VOA form pairs the eigenspaces of \(g\) with eigenvalues \(\zeta^j\) and \(\zeta^{-j}\), so their dimensions agree. Since \(p\) is odd, the nonfixed dimension in every grade is even. Summing the \(p-1\) nontrivial powers of \(g\) gives, in each grade,

\[
\sum_{a=1}^{p-1}\operatorname{Tr}(g^a)
=p\dim(\text{fixed space})-\dim(\text{whole space}),
\]

which is even. At the other cusp, the contragredient twisted module satisfies \(V(g^a)'\cong V(g^{-a})\), so inverse pairs have identical graded dimensions. This inverse-twist statement is explicitly used in the proof of EMS Proposition 5.3. The local parameter there is \(Q=q^{1/p}\).

### Eta parameter and constant term

Use

\[
t_p=\left(\frac{\eta(\tau)}{\eta(p\tau)}\right)^K
=q^{-1}\prod_{m\geq1}
(1+q^m+\cdots+q^{(p-1)m})^{-K},
\qquad
u_p=\frac{p^{K/2}}{t_p}.
\]

These are scalar \(\Gamma_0(p)\)-modular functions. For example, the eta-quotient criterion in [Rouse–Webb, introductory equation (2)](https://arxiv.org/abs/1311.1460) applies because the two exponent sums are \(-24\) and \(24\), and the product \(p^{-K}\) is a rational square. The eta transformation gives

\[
t_p|S=u_p(\tau/p),\qquad u_p|S=t_p(\tau/p).
\]

There are two cusps; \(t_p\) has its only pole, of order one, at infinity, and \(u_p\) has its only pole, also of order one, at zero. The same integer pole-removal proof as above puts \(G/2\) in \(\mathbb Z[t_p,u_p]\). Replacing \(24\) by \(K\) in the logarithmic derivative argument proves

\[
\operatorname{CT}(t_p^r)\in K\mathbb Z
\qquad(r\geq1).
\]

Thus the cusp constants of \(G/2\) and \(H/2\) agree modulo \(K\). In terms of

\[
a=\operatorname{CT}G=(p-1)d-pe,\qquad
b=\operatorname{CT}H=\sum_{a=1}^{p-1}\dim V(g^a)_n,
\]

this says \(a\equiv b\pmod{2K}\).

For prime order, the type-zero conformal-weight formula \(ij/p\pmod1\) means that the integer-weight part of each nontrivial twisted module is exactly its canonical invariant summand. Hence the standard orbifold has

\[
d'=d-e+b\equiv p d-(p+1)e\pmod{2K},
\]

as claimed. Substitution of the four values of \(p\), followed by the already proved evenness of \(e\), gives the table. The same independent reviewer checked the four-prime extension against the EMS and Rouse–Webb source texts, including the critical-weight projection and every modulus. No analogous conclusion for other prime orders is asserted from this eta-parameter argument.
