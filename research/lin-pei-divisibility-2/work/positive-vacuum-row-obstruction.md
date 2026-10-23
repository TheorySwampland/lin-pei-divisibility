# A positive vacuum row forces a negative ordinary weight

Research date: 2026-10-24. This bounded continuation combines [ordinary-module socle charge translation](socle-charge-translation.md) with the vector version of the [centered Jacobi recursion](background-current-jacobi.md). Under an explicit positivity premise on the ordinary-trace modular vacuum row, a non-CFT VOA has a negative-weight **untwisted** ordinary module. No positivity assumption on a twisted sector is used. This is an author deduction, without an independent proof review.

## Precise premise

Let \(V\) be simple, rational, self-contragredient, \(C_2\)-cofinite and nonnegatively integer graded. Let \(M_0=V,M_1,\ldots,M_s\) be its irreducible ordinary untwisted modules, with lowest weights \(h_i\), and assume that \(c\) and all \(h_i\) are real. Assume the usual ordinary one-point modular transformation theorem, with matrix \(S\) indexed by these trace functions and convention

\[
\chi_i(-1/\tau)=\sum_j S_{ij}\chi_j(\tau).
\tag{1}
\]

The additional sign premise is exactly

\[
\boxed{\qquad S_{0j}\in\mathbb R_{\geq0}\text{ for all }j,
\qquad S_{00}>0.\qquad}
\tag{2}
\]

These are entries of the actual ordinary-trace modular matrix. Positivity of Frobenius–Perron dimensions, or an abstract categorical normalization, is not substituted for (2).

**Theorem.** If \(V_0\ne\mathbb C1\), let \(N>0\) be the even socle self-OPE order in [socle bosonization](socle-bosonization.md). Then some irreducible ordinary untwisted module in the positive support of the vacuum row satisfies

\[
\boxed{\qquad h_j\leq-\frac N8<0,
\qquad S_{0j}>0.\qquad}
\tag{3}
\]

In particular, (2) together with nonnegative lowest weights for all irreducible ordinary modules forces \(V\) to be of CFT type.

## Vector trace comparison

Use the grading-preserving conformal structure supplied by bosonization, and its actual current \(J\), for which

\[
J_1J=N1,\qquad L_1J=-N1.
\tag{4}
\]

The conformal adjustment leaves \(L_0\), the central charge, the ordinary zero modes, and hence the ordinary trace functions unchanged. The modular matrix for their one-point transformations is therefore the same matrix used in (1).

On every \(M_i\), the actual module field equation makes \(D=J_0\) semisimple with integral charges. The explicit charge bound in the module translation note proves local uniform convergence of

\[
F_i(z,\tau)=\operatorname{Tr}_{M_i}
e^{2\pi iz(D-N/2)}q^{L_0-c/24}.
\tag{5}
\]

The centered moment recursion applies componentwise, and ordinary one-point modularity mixes its components by \(S\). Thus

\[
F_i(z/\tau,-1/\tau)
=e^{\pi iNz^2/\tau}\sum_j S_{ij}F_j(z,\tau).
\tag{6}
\]

No extra spanning theorem or new convergence hypothesis is needed here: the bound already proved for every ordinary module supplies the analytic passage from the moment identities to (6).

For real \(t\), put

\[
G_{j,t}(\tau)=e^{\pi iNt^2\tau}F_j(t\tau,\tau)
=\operatorname{Tr}_{M_j}
q^{L_0+tD+N(t^2-t)/2-c/24}.
\tag{7}
\]

This expression is used as a convergent trace; no identification of its shifted grading with an untwisted module is required. At \(\tau=iT\), \(T>0\), every summand of \(G_{j,t}\) is positive real. Setting \(i=0\), \(z=t\tau\) in (6) gives

\[
\sum_jS_{0j}G_{j,t}(iT)=F_0(t,i/T).
\tag{8}
\]

Reality of the centered charges gives \(|F_0(t,i/T)|\leq\chi_0(i/T)\). Using (1), (2), and positivity of the left side of (8),

\[
\sum_jS_{0j}G_{j,t}(iT)
\leq\sum_jS_{0j}\chi_j(iT).
\tag{9}
\]

At \(t=1/2\), the original vacuum in \(M_0\) has shifted energy \(-N/8\). Its single positive contribution, together with \(S_{00}>0\), yields

\[
S_{00}\exp\!\left(2\pi T\left(\frac c{24}+\frac N8\right)\right)
\leq\sum_jS_{0j}\chi_j(iT).
\tag{10}
\]

Let \(h_* =\min\{h_j:S_{0j}>0\}\). There are finitely many ordinary modules, and their top dimensions are positive integers, so

\[
\sum_jS_{0j}\chi_j(iT)
=e^{2\pi T(c/24-h_*)}\bigl(C_*+o(1)\bigr),
\qquad C_*>0.
\tag{11}
\]

Comparing exponential growth in (10)–(11) gives \(h_*\leq-N/8\), proving (3).

## Scope

The negative weight in (3) belongs to an ordinary untwisted module, selected by the modular comparison. The argument does not claim that the specific order-two Li twist is itself untwisted. Its additional sign premise remains (2); no categorical comparison proving that premise is supplied here. Under the stated real-weight and ordinary modularity assumptions, the existing module translation and scalar-current recursion provide the remaining analytic inputs.
