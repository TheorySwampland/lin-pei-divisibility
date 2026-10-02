# Seed divisibility from complement glue

The full [entry](../ENTRY.md) and [fixed problem](../input/problem.md) govern this continuation, and the Markdown skill is applied. This note proves an additional factor two in the seed constant when the local fourth-root and primitive-eighth components have nontrivial glue. The argument uses a complete ordinary seed moment and does not assume that a local summand splits off globally.

## Result

Let \(L\) be a positive definite even unimodular lattice of rank \(24n\), and let \(\nu\) have order eight. Suppose \(K=L^\nu\ne0\) and \(N=L\cap\ker(\nu+1)\) both have full bilinear pairing content eight. Put

\[
r=\operatorname{rk}K=\operatorname{rk}N,\qquad Q=L^{\nu^4},
\qquad e=\ell(A_Q)-4r,
\tag{1}
\]

where \(A_Q=Q^*/Q\) is an elementary two-group and \(\ell(A_Q)=\log_2|A_Q|\). Write \(Z_L=P_L(j)\) and \(C_L=\operatorname{CT}(E_2Z_L)\). Then

\[
\boxed{e>0\quad\Longrightarrow\quad48\mid C_L\quad\text{and}\quad48\mid P_L(0).}
\tag{2}
\]

This seed statement holds for every \(n\); it uses no condition on the type of a lift.

Consequently, let \(g=\widehat\nu e^{2\pi i h_0}\) have actual order eight and type zero, and put \(W=V_L^{\operatorname{orb}(g)}\). Under the hypotheses of the [content-eight criterion](order-eight-content-eight.md), including \(D_4\ge4\), one obtains

\[
\boxed{n\equiv2\pmod4,\quad e>0
\quad\Longrightarrow\quad12\mid n\dim W_n.}
\tag{3}
\]

The proof does not settle the even-\(n\) case with \(e=0\), or the remaining combined seed and fourth-current parity at odd \(n\).

## Local discriminant

Work over \(\mathbb Z_2\), retaining the original bilinear form \(B\). The [regular splitting](order-eight-local-trace.md#local-splitting) gives an integral orthogonal decomposition

\[
L\otimes\mathbb Z_2=M\perp T,
\qquad M\cong\mathbb Z_2[C_8]^r.
\tag{4}
\]

The rational complement \(T\) has only \(\Phi_4\) and \(\Phi_8\) constituents. Let

\[
V_4=\ker(\nu^2+1)\subset T\otimes\mathbb Q_2,
\qquad A=T\cap V_4,
\]

and let \(\pi_4\) be orthogonal projection from \(T\otimes\mathbb Q_2\) to \(V_4\). Unimodularity of \(T\), and primitivity of \(A\), give

\[
\pi_4T=A^*,\qquad
2A^*=(1+\nu^4)T\subseteq A.
\tag{5}
\]

The operator \(1+\nu^4\) is twice the identity on \(V_4\) and zero on the primitive-eighth constituent.

To identify the parameter in (1), a free regular module satisfies

\[
(1+\nu^4)M=M^{\nu^4}.
\]

The projection formula for the unimodular lattice \(M\) also gives \((1+\nu^4)M=2(M^{\nu^4})^*\). Since \(M^{\nu^4}\) has rank \(4r\), its discriminant group is \((\mathbb Z/2)^{4r}\). Moreover

\[
Q\otimes\mathbb Z_2=M^{\nu^4}\perp A.
\]

It follows that

\[
\boxed{e=\log_2|A^*/A|.}
\tag{6}
\]

In particular \(e>0\) says exactly that the \(\Phi_4\) and \(\Phi_8\) constituents of \(T\) do not split orthogonally as unimodular lattices. This interpretation concerns the local complement in (4), not a proposed global decomposition of \(L\).

## Integral endomorphism

On \(V_4\), let multiplication by \(i\) be \(\nu\), and put

\[
O=\mathbb Z_2[i],\qquad \pi=1+i.
\]

Both \(A\) and \(A^*\) are free \(O\)-lattices. The ring \(O\) is a discrete valuation ring, and (5) gives an \(O\)-basis \(u_1,\ldots,u_b\) of \(A^*\) such that

\[
A=\bigoplus_{j=1}^b\pi^{a_j}Ou_j,
\qquad a_j\in\{0,1,2\},\qquad
\sum_j a_j=e.
\tag{7}
\]

Here \(\pi^2=2i\), and \(b=\dim_{\mathbb Q_2(i)}V_4\). The basis need not be orthogonal.

Choose \(j\) with \(a_j>0\), and let \(E_j\) be its coordinate projection on \(A^*\). Define an endomorphism \(P\) on \(L\otimes\mathbb Q_2\), zero on \(M\) and on the primitive-eighth constituent of \(T\), by

\[
\begin{array}{c|c|c}
a_j&P|_{V_4}&\operatorname{Tr}P\\\hline
1&\pi E_j&2\\
2&2E_j&4.
\end{array}
\tag{8}
\]

Both choices map \(A^*\) into \(A\), so (5) shows that \(P(T)\subseteq A\subseteq T\). Thus \(P\) is integral on \(L\otimes\mathbb Z_2\) and commutes with \(\nu\). The traces in (8) are the ordinary \(\mathbb Q_2\)-traces of multiplication by \(1+i\) and by \(2\) on one Gaussian coordinate. Self-adjointness of \(P\) is not needed.

For \(\lambda\in Q\), its \(T\)-component lies in \(A\). Equation (7) therefore gives

\[
\begin{array}{c|c|c}
a_j&P\lambda_T&B(\lambda,P\lambda)\\\hline
1&\pi^2Ou_j\subseteq2A^*&2\mathbb Z_2\\
2&2\pi^2Ou_j\subseteq4A^*&4\mathbb Z_2.
\end{array}
\tag{9}
\]

The orthogonality in (4) removes the \(M\)-component from this pairing. For arbitrary \(\lambda\in L\), integrality of \(P\) gives \(B(\lambda,P\lambda)\in\mathbb Z_2\).

## Signed orbit

Consider the ordinary weighted theta series

\[
\Theta_P=\sum_{\lambda\in L}
B(\lambda,P\lambda)q^{\lambda^2/2}
\in\mathbb Z_2[[q]].
\tag{10}
\]

Its weight is invariant under the finite group \(\langle\nu,-1\rangle\), because \(P\) commutes with \(\nu\). A nonzero weight requires a nonzero \(V_4\)-component. Zero momentum, pure primitive-eighth vectors, and vectors in \(L^{\nu^2}\) therefore contribute zero; short orbits among them need no divisibility estimate.

If \(\lambda\in Q\), that component forces its \(\nu\)-orbit to have length four. Its signed orbit therefore has size at least four. Equation (9) makes its contribution divisible by eight when \(a_j=1\), and by sixteen when \(a_j=2\).

If \(\lambda\notin Q\), it has a nonzero primitive-eighth component as well. Its \(\nu\)-orbit has length eight, and negation cannot belong to that orbit. Indeed, negating a nonzero \(\Phi_4\)-component requires an exponent congruent to two modulo four, whereas negating a nonzero primitive-eighth component requires an exponent congruent to four modulo eight. These conditions are incompatible. The signed orbit has size sixteen, and its integral weight supplies a multiple of sixteen in either case.

Thus

\[
\boxed{
\Theta_P\in
\begin{cases}
8\mathbb Z_2[[q]],&a_j=1,\\
16\mathbb Z_2[[q]],&a_j=2.
\end{cases}}
\tag{11}
\]

No assumption on a canonical twisted-sector projection enters this orbit argument.

## Seed constant

Multiplication by \(\eta^{-24n}\in q^{-n}\mathbb Z[[q]]\) preserves (11). The [contracted seed-moment identity](order-eight-content-four-completion.md#seed-constant-and-orbifold) states

\[
\operatorname{CT}\bigl(\eta^{-24n}\Theta_P\bigr)
=\frac{\operatorname{Tr}P}{12}C_L.
\tag{12}
\]

It applies to every endomorphism, without a self-adjointness condition. Since each coefficient is a finite tensor contraction, the ordinary quadratic-current identity extends linearly to the \(\mathbb Q_2\)-endomorphism used here; no complex realization of its two-adic coefficients is assumed.

For \(a_j=1\), (11)–(12) give \(C_L/6\in8\mathbb Z_2\). For \(a_j=2\), they give \(C_L/3\in16\mathbb Z_2\). Both cases imply

\[
16\mid C_L.
\]

The seed theorem already gives \(24\mid C_L\), so \(48\mid C_L\). Finally the [polynomial normalization](order-eight-content-eight.md#arithmetic-consequence) gives \(C_L\equiv P_L(0)\pmod{48}\), proving (2). For the actual type-zero orbifold, the existing even-\(n\) equivalence (3) of that note proves the conclusion (3) here.

## Review

The integral endomorphism and complete signed-orbit proof were derived by the four_cusp reviewer and independently checked by the author. Both then freshly read and passed the complete saved note. The supervising arithmetic reviewer, the separate dyadic_trace_audit reviewer, and the research lead independently passed complete saved-note reviews, including the exact discriminant length, nonorthogonal Smith projection, zero-weight short orbits, mixed-component orbit length, current normalization, and stated scope. No finite lattice sampling is used in the proof. Final review status: **PASS**.
