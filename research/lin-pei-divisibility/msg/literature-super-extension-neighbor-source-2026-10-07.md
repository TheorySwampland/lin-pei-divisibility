# Superextension and bosonic neighbour source gate

Status: bounded primary-source lookup on 2026-10-07. The sources below provide actual extensions and their regularity. The conditional construction lemma makes explicit the finite quadratic and positivity data still supplied by the permutation-construction lane. This note does not treat fixed-point rationality alone as an orbifold-extension theorem.

## Extension source

[Creutzig–Kanade–McRae, arXiv:1705.05017v2, Theorem 4.2](https://arxiv.org/html/1705.05017v2#S4.Thmrema2), restating Creutzig–Kanade–Linshaw Theorem 3.9, gives the following two cases. For an order-two simple current \(J\) in a vertex tensor category of a simple VOA \(U\), categorical dimension \(+1\) and twist \(+1\) give an ordinary extension \(U\oplus J\). Categorical dimension \(+1\) and twist \(-1\) give a superextension with even part \(U\) and odd part \(J\), of integral and half-integral conformal weights respectively. The categorical-dimension sign must be checked; the twist alone does not decide statistics.

[Creutzig–McRae–Shimizu–Yadav, arXiv:2409.14618v2, Theorem 4.10, PDF p. 47](https://arxiv.org/pdf/2409.14618v2#page=47), proves strong rationality for a simple nonnegatively integer-graded VOA extension of a strongly rational VOA. Its [Theorem 4.21, PDF p. 52](https://arxiv.org/pdf/2409.14618v2#page=52), gives the corresponding superextension result: the extension is simple and nonnegatively half-integer graded, its even part is integer graded, and the original strongly rational VOA lies in that even part. The source uses nonnegative grading in its regularity definition. In the application below, the unique-vacuum CFT condition follows separately from strictly positive weights in every added summand.

For an alternative last step, [Höhn–Möller, arXiv:2303.17190v2, Proposition 2.6](https://arxiv.org/html/2303.17190v2#S2.Thmthm6), proves strong rationality of a superextension when its even part is strongly rational and its odd part is a positive-weight order-two simple current.

## Conditional construction lemma

Let \(U\) be a nice VOA: strongly rational, with strictly positive conformal weights in all its nonvacuum irreducible modules. Suppose its canonical ribbon category is pointed, with metric group \((D,q)\) of order 16. Label its simple modules \(M_x\), where \(M_0=U\), and use additive quadratic-form notation. Suppose there are independent elements \(t,f\in D\) such that

\[
2t=2f=0,\qquad q(t)=0,\qquad q(f)=\frac12,
\qquad b(t,f)=0.
\tag{1}
\]

Then there is an actual nice self-dual SVOA

\[
A=U\oplus M_t\oplus M_f\oplus M_{f+t},
\qquad
A_{\overline0}=U\oplus M_t,
\quad A_{\overline1}=M_f\oplus M_{f+t}.
\tag{2}
\]

Here is a derivation from the cited theorems, rather than a general SVOA orbifold assumption. Positivity makes the categorical dimensions of the simple currents \(+1\). First apply the ordinary case of CKM Theorem 4.2 to form \(E=U\oplus M_t\). The product of the two nonvacuum summands onto \(U\) is nonzero; consequently every nonzero ideal meets \(U\), proving simplicity. The summand \(M_t\) has positive conformal weight, so \(E\) is of CFT-type, and CMSY Theorem 4.10 gives strong rationality.

The module category of \(E\) has metric group

\[
D_E=t^\perp/\langle t\rangle,
\qquad |D_E|=4.
\tag{3}
\]

This is the ordinary local-module construction, identified with actual VOA modules by [CKM Theorem 3.65](https://arxiv.org/html/1705.05017v2#S3.Thmrema65). In this pointed situation, induction is free on the simple-module labels; [CKM Proposition 4.5](https://arxiv.org/html/1705.05017v2#S4.Thmrema5) identifies the resulting irreducibles. Every nonvacuum \(E\)-module restricts to positive-weight nonvacuum \(U\)-modules, so \(E\) is nice.

The image \(\bar f\in D_E\) is a nonzero order-two element of norm \(1/2\). Its simple module is \(J=M_f\oplus M_{f+t}\), as a \(U\)-module. Apply CKM Theorem 4.2 again, now its fermionic case, to obtain \(A=E\oplus J\). Positivity and the same nonzero-product ideal argument give CFT-type and simplicity. CMSY Theorem 4.21, or Höhn–Möller Proposition 2.6, gives strong rationality.

For self-duality, the nondegenerate group \(D_E\) has order four and

\[
\bar f^\perp=\langle\bar f\rangle.
\tag{4}
\]

Thus there is exactly one untwisted induction orbit, the vacuum orbit. CKM's local-module equivalence and free induction imply that \(A\) is its only irreducible untwisted module, with parity reversal identified as in the ordinary definition of a self-dual SVOA. The canonically twisted modules restrict to the other \(E\)-module labels, which all have strictly positive weights. Hence \(A\) also satisfies the SVOA positivity condition and is nice.

This proves the extension gate once (1), the order-16 pointed category, and positivity of \(U\) have been established. In particular, one need not assert a new unrestricted cyclic or solvable super-orbifold theorem or solve a four-summand associator problem separately. The construction lane owns the actual permutation action, twisted-sector identification, and verification of these hypotheses.

## Bosonic neighbour source

[Höhn–Möller, Proposition 3.5 and its preceding construction](https://arxiv.org/html/2303.17190v2#S3.SS3), applies to every nice self-dual SVOA \(A\) with \(c\in8\mathbb Z_{\ge0}\), including \(c=96\). Its even part \(B=A_{\overline0}\) has the four-element hyperbolic metric group. Writing its simple modules as \(B,F,R_+,R_-\), with norms \(0,1/2,0,0\), the two extensions

\[
W_+=B\oplus R_+,
\qquad W_-=B\oplus R_-
\tag{5}
\]

are actual nice self-dual ordinary VOAs. This general statement is independent of the paper's later classification at \(c\le24\).

The module description in [Höhn–Möller §2.5](https://arxiv.org/html/2303.17190v2#S2.SS5), together with its §3.1 metric group, identifies the unique irreducible Ramond module as \(R=R_+\oplus R_-\), whose parity eigenspaces are the displayed \(B\)-modules. Reversing Ramond parity exchanges the two neighbour labels. Therefore, by subtracting (5),

\[
Z_{W_+}-Z_{W_-}
=\operatorname{str}_{R}q^{L_0-c/24}.
\tag{6}
\]

This last equality is a direct deduction from the actual module decompositions, not an additional physical bosonization assumption.

If \(A\) has an \(N=1\) vector, its odd Ramond zero mode satisfies \(G_0^2=L_0-c/24\). On each finite-dimensional eigenspace with eigenvalue different from \(c/24\), \(G_0\) is an invertible parity-reversing map, so its superdimension is zero. Thus the right-hand side of (6) is the constant integer Ramond index \(I\). At \(c=24n\), taking constant Fourier coefficients yields

\[
\dim(W_+)_n-\dim(W_-)_n=I.
\tag{7}
\]

An odd index therefore supplies an actual bosonic neighbour with odd critical dimension, once the self-dual nice \(N=1\) SVOA and its index have been constructed. The recurrence and the parity convention of the proposed permutation construction are separate inputs, not proved by these source citations.

## Check

The author inspected the exact primary statements, the full Höhn–Möller neighbourhood construction and positivity definition, and checked the two-step extension argument and (3)–(7). The construction lane was given the theorem numbers directly. No new agent, canonical edit, or commit was made.
