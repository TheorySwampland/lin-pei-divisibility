# Conformal factor

For every strongly rational holomorphic complex VOA \(V\) of central charge \(24n\), put \(d=\dim V_n\). A grading-preserving copy of the rational \(3A\) algebra \(U_{3A}\), whose conformal vector is ambient quasiprimary, forces

\[
\boxed{12\mid d.}
\tag{1}
\]

Thus it implies the full Lin–Pei divisor \(12/\gcd(12,n)\), for every positive \(n\). No frame, positive definite Hermitian form, rational commutant, or hypothesis on \(V_1\) is needed. If \(V_1=0\), the quasiprimary condition is automatic. The existence of such a copy is an additional hypothesis; it is not established for every VOA in the target class.

This note develops the spectral criterion in [framed-trace-review.md](framed-trace-review.md), verifies concrete rational extensions that supply the missing power of two, and records the limitation of the first weight-two trace and Casimir identities. The new family theorem and its normalization were independently audited by the focused trace reviewer.

## Quasiprimary criterion

Normalize the nondegenerate invariant symmetric bilinear form by \(B(\mathbf1,\mathbf1)=1\). This normalization gives \(B(\omega,\omega)=12n\). Suppose \(e\in V_2\) is a Virasoro vector of central charge \(c_e\), and suppose

\[
L(1)e=0.
\tag{2}
\]

Then \(e\) and \(\omega-e\) are commuting Virasoro vectors. In particular, the explicit commuting-complement hypothesis in the earlier spectral criterion follows from (2).

Here is a direct verification. Skew symmetry gives \(e_1\omega=2e\). The operator \(e_1\) is self-adjoint for \(B\), because \(e\) is quasiprimary of weight two. Hence

\[
2B(e,\omega)
=B(e_1e,\omega)
=B(e,e_1\omega)
=2B(e,e).
\]

Since \(e_3e=(c_e/2)\mathbf1\), invariance gives \(B(e,e)=c_e/2\). Consequently

\[
L(2)e=(c_e/2)\mathbf1.
\]

The products \(\omega_j e\), for \(j=0,1,2,3\), are respectively \(Te,2e,0,(c_e/2)\mathbf1\), and they vanish for larger \(j\). These are exactly \(e_j e\). Thus \((\omega-e)_j e=0\) for every \(j\geq0\). The mode commutator formula gives commuting fields; subtracting the corresponding Virasoro modes gives central charge \(24n-c_e\) for the complement.

When \(V_1=0\), condition (2) holds for every \(e\in V_2\). When \(V_1\neq0\), it remains a condition to check. Merely specifying the central charge of a Virasoro vector does not supply the rational-module spectrum used below.

## Spectral theorem

Let \(U\) be a rational VOA with conformal vector \(e\) and central charge \(c_e\), and let \(U\hookrightarrow V\) be a grading-preserving embedding. The embedding need not identify \(e\) with \(\omega\). Assume \(L(1)e=0\), and assume the irreducible admissible \(U\)-modules are ordinary, with lowest weights in \((1/M)\mathbb Z\), where \(M\) is a positive integer. Then

\[
\operatorname{Tr}_{V_n}e_1=\frac{c_e d}{24},
\qquad
\frac{M c_e d}{24}\in\mathbb Z.
\tag{3}
\]

If \(A=M c_e\) is an integer, this yields

\[
\boxed{\frac{24}{\gcd(24,A)}\mid d.}
\tag{4}
\]

The ambient grading makes \(V=\bigoplus_{m\geq0}V_m\) an admissible \(U\)-module: for \(a\in U_k\subseteq V_k\), the operator \(a_j\) shifts this grading by \(k-j-1\). Rationality therefore decomposes \(V\) into the classified irreducible admissible \(U\)-modules. The spectrum of \(e_1=L_e(0)\) lies in \((1/M)\mathbb Z\), and each \(V_m\) is stable under \(e_1\). This proves that \(M\operatorname{Tr}_{V_n}e_1\) is integral. Regularity of every weak \(U\)-module is unnecessary here.

For completeness, the trace equality follows from

\[
v=e-\frac{c_e}{24n}\omega,
\]

which is primary of weight two by the previous section. Zhu modularity makes its one-point function a scalar weakly holomorphic modular form of weight two. Holomorphicity gives a one-dimensional modular representation; the integral normalized exponents make \(T=1\), and the relation \(S^2=(ST)^3\) then makes \(S=1\). A weight-two weakly holomorphic form for the full modular group has zero constant term, by the residue theorem on its compact modular curve. Thus

\[
0=\operatorname{Tr}_{V_n}\left(e_1-\frac{c_e}{24n}L(0)\right)
=\operatorname{Tr}_{V_n}e_1-\frac{c_e d}{24}.
\]

The modularity input is Proposition 3.1 and equation (3.4) of [Dong–Mason, Rational Vertex Operator Algebras and the Effective Central Charge](https://arxiv.org/html/math/0201318). The form and adjoint identities used above are recorded in its §2.

## Rational extension

Three explicit rational algebras give the following consequences.

| Algebra \(U\) | Central charge \(c_e\) | Lowest module weights | \(M\) | \(M c_e\) | Divisor of \(d\) |
|---|---:|---|---:|---:|---:|
| \(W(4/5)=L(4/5,0)\oplus L(4/5,3)\) | \(4/5\) | \(0,2/5,2/3,1/15\) | 15 | 12 | 2 |
| \(W(6/7)=L(6/7,0)\oplus L(6/7,5)\) | \(6/7\) | \(0,1/7,5/7,4/3,1/21,10/21\) | 21 | 18 | 4 |
| \(U_{3A}\) | \(58/35\) | \(0,1/7,5/7,2/5,19/35,4/35\) | 35 | 58 | 12 |

Repeated lowest weights are suppressed in the table. The \(2/3\) and \(1/15\) modules of \(W(4/5)\) each occur in a pair, so that algebra has six irreducible modules. The \(4/3,1/21,10/21\) modules of \(W(6/7)\) each occur in a pair, so it has nine.

Rationality and the module classifications of the first two extensions are Theorems 2.1 and 2.5 of [Sakuma–Yamauchi, Vertex operator algebra with two Miyamoto involutions generating \(S_3\)](https://arxiv.org/abs/math/0207117). That paper constructs the \(3A\) algebra and its modules in §4, with rationality proved in Theorem 4.10. A concise explicit list of its six irreducible lowest weights is Theorem 4.4 of [Höhn–Lam–Yamauchi, McKay's \(E_6\) observation on the largest Fischer group](https://www.math.ksu.edu/~gerald/papers/e6Aug17_2011.pdf). Its equation (4.1) realizes \(U_{3A}\) as an extension of \(W(4/5)\otimes W(6/7)\), giving the central charge \(4/5+6/7=58/35\).

Substituting the last row into (3) gives

\[
35\operatorname{Tr}_{V_n}e_1=\frac{29d}{12}\in\mathbb Z,
\]

which proves (1). This is a sufficient condition on actual embedded VOAs, not a statement about a formal character with those coefficients.

There is an independent normalization check. The \(3A\) algebra contains an Ising factor and its displayed \(W(6/7)\) factor. Their spectra force \(3\mid d\) and \(4\mid d\), respectively, when their embeddings have commuting ambient complements. The resulting divisor is again 12.

In particular, any \(V\) with \(V_1=0\) and a grading-preserving copy of \(U_{3A}\) satisfies the full target. A single eligible \(W(6/7)\) factor supplies the complete 2-primary target for every \(n\); a separate source of the factor 3 is still needed when \(3\nmid n\).

## Ordinary Virasoro limitation

The rational extensions in the table matter: the full module spectrum of an ordinary unitary Virasoro minimal model never supplies a factor of two through (4).

Write the unitary series as

\[
c_m=1-\frac{6}{m(m+1)},\qquad m\geq3,
\]

with lowest weights

\[
h_{r,s}=\frac{((m+1)r-ms)^2-1}{4m(m+1)},
\quad
1\leq r\leq m-1,\quad1\leq s\leq m.
\tag{5}
\]

This is the standard Kac list, also recalled in §2.1 of the Sakuma–Yamauchi paper above, with a shifted parameter convention. At \(m=3\), the least common denominator is \(M=16\), so \(M c_m=8\) gives the Ising divisor 3.

For every \(m\geq4\), the least common denominator of the full list (5) is exactly \(M=4m(m+1)\). Indeed the numerator for \((r,s)=(2,2)\) is 3. An allowed pair with \((m+1)r-ms\) divisible by 3 is \((3,1)\), \((1,2)\), or \((1,3)\), according as \(m\equiv0,1,2\pmod3\). Its numerator is not divisible by 3. The greatest common divisor of all numerators is therefore 1.

Consequently

\[
M c_m=4\bigl(m(m+1)-6\bigr)\in8\mathbb Z.
\]

Formula (4) yields 3 when \(m\equiv1\pmod3\), and yields 1 otherwise. This proves the asserted absence of a factor of two for the full unitary Virasoro spectrum. A restricted collection of modules in a particular ambient embedding can have a smaller denominator; this calculation does not exclude a stronger conclusion in that situation.

## Weight-two trace

The residue argument has a universal linear formulation. For quasiprimary \(u\in V_2\), write \(L(2)u=\beta\mathbf1\). Then

\[
\boxed{\operatorname{Tr}_{V_n}u_1=\frac{\beta d}{12}.}
\tag{6}
\]

Indeed \(u-(\beta/(12n))\omega\) is primary of weight two. Since \(B(\omega,u)=\beta\), equation (6) is also

\[
\operatorname{Tr}_{V_n}u_1=\frac{d}{12}B(\omega,u).
\tag{7}
\]

The identity extends to every \(u\in V_2\). Strong self-contragredience gives \(L(1)V_1=0\). Set \(a=L(1)u\) and \(u'=u-\tfrac12Ta\); then \(u'\) is quasiprimary and \(L(2)u'=L(2)u\). The zero mode of \(Ta\) is \(-a_0\), whose trace on \(V_n\) is zero because \(a_0\) is skew-adjoint for the nondegenerate invariant form on that grade. Thus (6) for \(u'\) implies (6) for \(u\).

These are exact first-moment identities. A generic element of the complex Griess algebra has no supplied rational spectral denominator, so (6) alone does not turn its trace into a divisibility theorem.

## Griess algebra limitation

At \(c=48\), \(n=2\), and \(V_1=0\), put \(A=V_2\) and \(r=\dim A\). The Griess product is \(u\cdot v=u_1v\), its identity is \(E=\omega/2\), and its invariant form satisfies \(B(E,E)=6\). Equation (7) says

\[
\operatorname{Tr}_{A}L_u=\frac{r}{6}B(E,u),
\tag{8}
\]

where \(L_u\) denotes multiplication by \(u\).

The following finite-dimensional data satisfy every identity just listed for every positive integer \(r\):

\[
A=\mathbb C^r,\qquad
E_iE_j=\delta_{ij}E_i,\qquad
E=\sum_i E_i,\qquad
B(E_i,E_j)=\frac6r\delta_{ij}.
\tag{9}
\]

For \(u=\sum_i u_iE_i\), both sides of (8) are \(\sum_i u_i\). The form is symmetric, nondegenerate, and invariant; \(B(\omega,\omega)=24\) and \(\omega\cdot\omega=2\omega\) have the required normalization. In particular \(r=1\) passes these algebraic and first-trace constraints, while failing the desired divisor 6.

This is a formal local algebra, not a VOA counterexample. It proves only that these particular weight-two identities do not logically force the target. Higher-weight consistency, modularity with additional insertions, or further integrality data might rule it out.

The first Casimir is an equivalent reformulation. For dual bases \(u_i,u^i\) of \(A\), define

\[
\lambda_2=\sum_i u^i\cdot u_i.
\]

Invariance gives \(B(\lambda_2,v)=\operatorname{Tr}_A L_v\), so nondegeneracy and (7) give

\[
\lambda_2=\frac r{12}\omega.
\tag{10}
\]

The data (9) also satisfy (10). Over \(\mathbb C\), the dual basis absorbs its rational coefficient; no integral lattice in \(A\) has been supplied. Thus this first Casimir identity adds no arithmetic constraint to (8).

## Remaining question

The new theorem supplies a concrete sufficient family beyond full frames and weight-one Lie algebras. It does not close the universal problem. The full ambient conformal vector is always available, but \(M=1\) and \(c_e=24n\) make (3) tautological. The subsequent [embedding audit](conformal-embedding.md) gives actual obstructions to forcing the particular factors above: a charge-48 inversion orbifold has only integer-charge weight-two Virasoro vectors, and a charge-192 framed VOA has no \(3A\) factor. Both satisfy divisibility. The charge-48 example also admits a useful integer-charge projection with integral spectrum at the distinguished grade. A universal argument would therefore need broader spectral structure; none is established here.

The later [higher-trace analysis](higher-trace.md) proves integrality of the parameter for an actual graded embedding of a standard Jordan VOA into a strongly rational VOA. It also computes the exact charge-48 quadratic trace correction and exhibits a nonzero correction in the actual inversion example. Thus universal weight-four primary-trace vanishing cannot supply the missing structure.
