# Divided Virasoro trace

Status: proved; the constituent calculations, actual-VOA countertest, and complete author and independent saved-file reviews have passed.

The natural cubic divided zero mode is integral, but its trace need not vanish modulo three, even for a VOA in the fixed strongly rational holomorphic class. For the charge-48 example from [the reviewed framed family](framed-generating-parity-barrier.md),

\[
W=U_{32}\otimes V_{E_8}^{\otimes2},
\qquad Z_W=j(j-991),
\qquad d_1=497,\quad d_2=210000,
\]

the exact result is

\[
\boxed{
\operatorname{Tr}_{W_2}
\frac{o(L_{-2}^3\mathbf1)}3
=3367102\equiv1\pmod3.
}
\tag{1}
\]

This rules out universal vanishing of this specified divided trace. It is not a counterexample to Lin–Pei: the critical dimension \(210000\) is divisible by 24. The actual construction and character are reused from the completed family theorem.

## Integral cubic operator

Let \(V\) be in the fixed class, with central charge \(c=24n\), \(n\ge1\), and write \(d_N=\dim V_N\). Use the finite-free graded conformal model \(V_A\) of [the local-model theorem](local-conformal-model.md), with the original conformal vector. For a homogeneous state \(a\), put \(o(a)=a_{\operatorname{wt}(a)-1}\). Define

\[
H=L_0,\qquad
S_m=L_{-m}L_m,\qquad
Q_3=o(L_{-2}^3\mathbf1),
\]

\[
\mathcal T=
\sum_{a,b\ge1}
\left(
L_{-a}L_{-b}L_{a+b}
+L_{-(a+b)}L_aL_b
\right).
\]

Exact normal ordering gives

\[
\boxed{
Q_3=
H(H+2)(H+4)
+3\sum_{m\ge1}(2H-m+4)S_m
+3\mathcal T.
}
\tag{2}
\]

The full boundary calculation is in [the power-state trace calculation](../msg/2026-10-06-power-state-trace-review.md). Every sum is finite on a fixed nonnegative grade. Consequently

\[
\mathcal B_3:=\frac{Q_3}{3}
=\frac{H(H+2)(H+4)}3
+\sum_{m\ge1}(2H-m+4)S_m
+\mathcal T
\tag{3}
\]

preserves \(V_A\). All mode products are integral, and on grade \(N\) its scalar term is the integer

\[
\frac{N(N+2)(N+4)}3
=2\binom N3+6\binom N2+5N.
\tag{4}
\]

Thus division by three is proved as an endomorphism statement on any integrally graded Virasoro-stable lattice. It does not assert that \(L_{-2}^3\mathbf1/3\) belongs to the state lattice.

## Grade-two calculation

Put \(b=L_{-2}^2\mathbf1\) and \(U_k=b_{k+3}\). Normal ordering and the translation relation \([U_1,L_{-1}]=4U_0\) give

\[
Q_3=(H+4)U_0+
\sum_{m\ge1}
\left(L_{-m}U_m+U_{-m}L_m\right).
\tag{5}
\]

On the vacuum descendant \(\omega\),

\[
U_0\omega=(c+8)\omega,\qquad
U_2\omega=3c\mathbf1,\qquad
L_2\omega=\frac c2\mathbf1.
\]

The remaining terms in (5) vanish, including \(U_{-2}L_2\omega\), since \(U_{-2}\mathbf1=0\). Hence

\[
Q_3\omega=(9c+48)\omega.
\tag{6}
\]

For a primary of weight \(h\), \(U_0\) acts by \(h(h+2)\), and \(Q_3\) by \(h(h+2)(h+4)\). In particular a weight-two primary has eigenvalue 48.

For a weight-one primary \(u\), let \(v=L_{-1}u\). Then

\[
U_0v=12v,\qquad U_1v=12u,\qquad
U_{-1}u=3v,\qquad L_1v=2u.
\]

Thus (5) gives \(Q_3v=(6\cdot12+12+6)v=90v\).

The required splitting of \(V_2\) is elementary over characteristic zero. Self-contragredience gives \(L_1V_1=0\), and \(L_1L_{-1}=2I\) on \(V_1\). Therefore \(L_{-1}V_1\) is a \(d_1\)-dimensional summand with complement \(\ker L_1\). On that complement, \(L_2\omega=(c/2)\mathbf1\ne0\), so there is a further splitting into \(\mathbb C\omega\) and the weight-two primary subspace. Their dimensions are \(1\) and \(d_2-d_1-1\). The three eigenvalues give

\[
\boxed{
\operatorname{Tr}_{V_2}Q_3
=(9c+48)+90d_1+48(d_2-d_1-1)
=9c+42d_1+48d_2.
}
\tag{7}
\]

At \(c=48\), the divided trace is \(144+14d_1+16d_2\). For \(Z_W=j(j-991)\), coefficient extraction gives

\[
d_1=1488-991=497,\qquad
d_2=744^2+2\cdot196884-991\cdot744=210000.
\]

Substitution proves (1). Since (3) is integral, this is the trace of an actual integral divided endomorphism after reduction modulo three. Changing the finite-free arithmetic model does not change its characteristic-zero trace.

## Quadratic comparison

The analogous weight-four state is

\[
s_2=(L_{-2}^2-L_{-4})\mathbf1.
\]

Normal ordering gives

\[
\mathcal B_2:=\frac{o(s_2)}2
=\binom H2+\sum_{m\ge1}S_m.
\tag{8}
\]

This also preserves the local model. Rectangular trace cyclicity between \(V_N\) and \(V_{N-m}\), followed by the Virasoro commutator, gives

\[
\operatorname{Tr}_{V_N}S_m
=
\sum_{j=1}^{\lfloor N/m\rfloor}
\left(2m(N-jm)+2n(m^3-m)\right)d_{N-jm}.
\tag{9}
\]

Every summand is even, so

\[
\operatorname{Tr}_{V_n}\mathcal B_2
\equiv\binom n2d_n\pmod2.
\tag{10}
\]

Equation (10) supplies no automatic vanishing. On the universal vacuum Virasoro vertex algebra of charge 48, the one-dimensional grade-two space has \(\mathcal B_2=25\) and \(\mathcal B_3=160\), both nonzero at their respective primes. This latter example tests the scope of universal vertex identities; it is not in the strongly rational holomorphic class. The actual-class cubic obstruction is (1).

## Arithmetic scope

Write \(p=u\pi^e\) in the DVR \(A\). Vanishing of an operator on \(V_A/\pi V_A\) gives division by \(\pi\) only. Division by \(p\) requires vanishing over \(A/pA\) or an independent factorization. The ring \(A/pA\) may be nonreduced. Equations (3) and (8) prove division by the rational primes themselves, including the ramified case.

The [power-state source and mode audit](../msg/2026-10-06-virasoro-power-state-source.md) treats the characteristic-two and characteristic-three central-state identities, their validity over \(A/pA\), and full centrality after a stronger generator rescaling. Over \(A/pA\), their ordinary zero mode is \(L_0^p-L_0=0\), an integer-grading identity. Centrality and operator divisibility do not make the divided trace vanish; (1) disproves that inference for the cubic lift.

The lift must also be specified. For homogeneous lifts of the same weight, replacing \(s\) by \(s+pt\) changes \(o(s)/p\) by \(o(t)\), and changes its trace accordingly. The displayed Virasoro polynomials choose concrete lifts. A construction attached only to the reduced central state would need a normalization or a quotient controlling this ambiguity.

The calculation leaves open different combinations of divided states or operations using additional VOA multiplication data. Any such proposal must supply its own trace identity. The [longer calculation](../msg/duality-divided-virasoro-trace-2026-10-06.md) records the related grading and commutator comparisons.

## Review

The normal-order formula and trace recurrence passed the [power-state calculation review](../msg/2026-10-06-power-state-trace-review.md). The actual-family example, all three grade-two eigenvalues, and exact trace passed the [independent divided-trace review](../msg/2026-10-06-triangle-divided-trace-review.md), followed by its complete saved-file check. The [research-lead review](../msg/root-local-degeneration-review-2026-10-06.md) accepted their scope and requested this concise durable note. The [complete author saved-file review](../msg/duality-divided-virasoro-trace-author-review-2026-10-06.md) and [complete independent saved-file review](../msg/2026-10-06-triangle-divided-trace-final-review.md) both passed. Only review-status prose and the final review link changed after that gate.
