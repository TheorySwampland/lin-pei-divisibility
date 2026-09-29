# Rooted Griess parity

The full entry, fixed problem, current status, and [triple-Leech analysis](triple-leech-parity.md) were read. This note applies the Markdown skill and continues the actual polarized-lattice search on 2026-09-29.

## Result

Every rank-72 positive definite even unimodular lattice \(L\) containing a full sublattice

\[
Q\cong(\sqrt2E_8)^{\perp9}
\]

satisfies

\[
\boxed{48\mid P_L(0),\qquad \Theta_L=\Delta^3P_L(j).}
\tag{1}
\]

Consequently every actual Griess lattice \(L(M,N,3)\) constructed from \(U\cong E_8^3\) satisfies (1), for every even polarization. The polarization need not preserve the three \(E_8\) summands. Neither the result nor its proof assumes that \(L\) decomposes.

Together with the reviewed [order-four seed criterion](lattice-square-parity.md), (1) excludes these rooted polarizations from the proposed counterexample search. This does not cover arbitrary rooted Niemeier choices of \(U\).

## Actual lattice inclusion

Use [Griess, *Rank 72 high minimum norm lattices*, Notation 2.4 and 2.6, Proposition 2.8](https://arxiv.org/html/0910.2055). Put \(\Upsilon=U/\sqrt2\), and take even unimodular \(M,N\subset\Upsilon\) with

\[
M+N=\Upsilon,\qquad I:=M\cap N=2\Upsilon.
\]

The actual lattice is

\[
L(M,N,3)=
\{(x_1+w,x_2+w,x_3+w):x_i\in M,\ w\in N,\ x_1+x_2+x_3\in I\}.
\]

It contains \(I^{\perp3}\): set \(w=0\) and take each \(x_i\in I\). When \(U=E_8^3\), this gives

\[
I^{\perp3}=(\sqrt2U)^{\perp3}\cong(\sqrt2E_8)^{\perp9}.
\tag{2}
\]

Proposition 2.8 supplies even unimodularity, since \(N\) is even. This inclusion is independent of the chosen polarization. Griess's Lemma 2.5 and Proposition 3.3 give actual examples, although the direct-sum examples there are not needed for the general exclusion.

## Coset theta coefficient

Write \(R=\sqrt2E_8\), so \(R^*=E_8/\sqrt2\) and \(R^*/R\cong E_8/2E_8\). A coset represented by \(u\in E_8\) contributes

\[
\theta_{\bar u}(\tau)=\sum_{x\in u+2E_8}q^{x^2/4}.
\]

The quadratic form on \(E_8/2E_8\) is \(u^2/2\bmod2\). Its Weyl-group orbits have sizes \(1,120,135\): the zero class, the nonsingular classes, and the nonzero singular classes. This orbit statement is explicitly recorded in [Dutour Sikirić–Hulek, *Moduli of polarised Enriques surfaces — Computational aspects*, immediately before Theorem 4.3](https://londmathsoc.onlinelibrary.wiley.com/doi/10.1112/jlms.12828). Let \(z,a,s\) denote the corresponding common theta series.

The identity \(\Theta_{E_8}=E_4=1+240\sum_{k\ge1}\sigma_3(k)q^k\) determines their coefficients. In particular,

\[
\begin{aligned}
z&=1+240q^2+O(q^4),\\
a&=2q^{1/2}+56q^{3/2}+252q^{5/2}+O(q^{7/2}),\\
s&=16q+128q^2+448q^3+O(q^4).
\end{aligned}
\tag{3}
\]

For the nonsingular class, divide the norm-\(2,6,10\) shell counts \(240,6720,30240\) by 120. For the nonzero singular class, divide the norm-\(4,8,12\) counts by 135 after removing the zero coset: these numerators are \(2160,17520-240,60480\). The zero-coset formula follows directly from \(2E_8\). Thus (3) uses actual lattice cosets and fixes the rescaling explicitly.

## Modulo-sixteen count

Since \(Q\subset L\) and \(L\) is integral, \(L\subset Q^*\). The theta series is therefore the sum of the products of the nine coset series over the actual subgroup \(L/Q\subset Q^*/Q\). Each product appears once.

Every allowed product contains an even number of \(a\) factors: these have exponents in \(\tfrac12+\mathbb Z\), while \(z\) and \(s\) have integral exponents, and \(L\) is even. A factor \(s\) makes every coefficient through degree three divisible by 16. Four or more \(a\) factors do the same, because each of their coefficients is even. The product containing only \(z\) factors has constant one and no degree-one or degree-three coefficient.

The only remaining possibility is exactly two \(a\) factors and seven \(z\) factors. Its degree-one coefficient is four. Its degree-three coefficient is

\[
[q^3]a^2z^7
=2\cdot2\cdot252+56^2+7\cdot240\cdot4
=10864\equiv0\pmod{16}.
\tag{4}
\]

Writing \(\Theta_L=1+A_1q+A_2q^2+A_3q^3+\cdots\), summation over the actual glue subgroup gives

\[
4\mid A_1,\qquad16\mid A_3.
\tag{5}
\]

This argument does not need the minimum-four bound for Griess lattices. In that subfamily \(A_1=0\), but the stronger overlattice statement allows roots.

## Polynomial constant

The integral triangular expansion is

\[
\Theta_L=E_4^9+c_1E_4^6\Delta+c_2E_4^3\Delta^2+c_3\Delta^3,
\qquad c_3=P_L(0).
\]

Modulo 16, \(E_4\equiv1\), while

\[
\Delta\equiv q+8q^2+12q^3,\qquad
\Delta^2\equiv q^2,\qquad
\Delta^3\equiv q^3\pmod{(16,q^4)}.
\]

Comparing coefficients gives

\[
P_L(0)\equiv A_3-12A_1\equiv0\pmod{16}.
\tag{6}
\]

The established lattice theorem gives \(24\mid P_L(0)\), in the polynomial formulation of [Hopkins, *Algebraic Topology and Modular Forms*, Theorem 5.10](https://arxiv.org/html/math/0212397). Combining this with (6) proves (1).

## Review

The framed_chain_review agent independently approved the orbit normalization, the low-degree coset counts, the glue argument, and the polynomial comparison. Its independent truncated-product calculation checked all 30 nine-factor profiles having an even anisotropic count, obtaining (5) in every case. The actual Griess inclusion and the requirement that the output be even were checked directly against the primary source. No claim about the remaining rooted Niemeier polarizations is made here.
