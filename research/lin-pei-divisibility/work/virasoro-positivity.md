# Positivity of the universal Virasoro moment

Status: the globally arithmetic states from [the Virasoro construction](virasoro-arithmetic.md) have nonpositive squared traces on every grade and strictly negative squared trace on grade four for every VOA in [the fixed problem](../input/problem.md). Their contraction traces are strictly negative on the entire positive imaginary axis. This proves a universal nonzero anomaly coefficient without assuming unitarity of the full VOA. It does not provide the integral modular normalization required for divisibility.

The [entry](../ENTRY.md) and the stable Virasoro construction were read. This note is a strengthening in a separate file; it does not change the earlier statement or its normalization.

## A positive form for the Virasoro action

Let \(c=24n\). The preceding note establishes the Virasoro decomposition

\[
V=L(c,0)\oplus\bigoplus_{h\geq1}L(c,h)\otimes P_h.
\tag{1}
\]

Every \(L(c,h)\) appearing here has a positive definite Hermitian form with

\[
L(m)^\dagger=L(-m).
\tag{2}
\]

This is [Dong–Lin, *Unitary vertex operator algebras*, Theorems 4.2 and 4.4](https://arxiv.org/html/1308.2361). At the charges in this problem it can also be seen directly: use a rank-\(c\) real Heisenberg Fock module with momentum \((\sqrt{2h},0,\ldots,0)\). Its ground state has Virasoro weight \(h\), and its standard Hermitian form is positive. The nonsingular Verma module embeds into this Fock space for \(h>0\); at \(h=0\), the vacuum Virasoro module embeds. The Heisenberg positivity and tensor-product statements are [Dong–Lin, Propositions 4.9–4.10 and 2.10](https://arxiv.org/html/1308.2361).

Choose any positive definite Hermitian form on each multiplicity space \(P_h\), and make the summands in (1) orthogonal. This produces a positive definite Hermitian form on the graded vector space \(V\), satisfying (2). It makes \(V\) a unitary representation of the vacuum Virasoro VOA. It need not be invariant under vertex operators of states outside that subalgebra, and no unitary structure on the full VOA is inferred.

## Strictly negative squared trace

Use the raw rational states from the preceding note:

\[
u=L[-2]^2\mathbf1,\quad
v_r=L[-r]^2\mathbf1,\quad
a_r=u[0]v_r,\quad
k=2r+3,\qquad r\geq3.
\tag{3}
\]

Let \(a=D a_r\), where \(D\) is any positive integer clearing the two even states' PBW denominators as in the earlier construction. Then \(Q=o(a)\) has integral characteristic polynomial on every \(V_s\).

Both \(o(u)\) and \(o(v_r)\) are self-adjoint for (2). For example, this follows immediately from the reviewed formula

\[
o(v_r)=2p_r\sum_{m\geq1}m^{2r-4}L(-m)L(m)+R_r(L(0)),
\]

whose coefficients are real and whose sums act locally finitely. The analogous formula holds for \(u\). Therefore

\[
Q=D[o(u),o(v_r)],\qquad Q^\dagger=-Q.
\tag{4}
\]

**Proposition.** For every \(s\geq0\),

\[
t_s:=\operatorname{Tr}_{V_s}Q^2
=-\operatorname{Tr}_{V_s}(Q^\dagger Q)
\in2\mathbb Z_{\leq0},
\qquad t_4<0.
\tag{5}
\]

**Proof.** The first equality and nonpositivity follow from (4) on the finite-dimensional positive Hermitian space \(V_s\). Even integrality follows independently from the global integral characteristic polynomial and Newton's identity. The vacuum grade-four block is invariant and has

\[
Q|_{L(c,0)_4}=D\kappa_r
\begin{pmatrix}36&6(c+8)\\-60&-36\end{pmatrix},
\]

where \(\kappa_r\neq0\). It contributes

\[
-144D^2\kappa_r^2(5c+22)<0
\tag{6}
\]

to the squared trace. Every other orthogonal summand contributes a nonpositive number, proving strict negativity. ∎

Thus the nonzero vacuum contribution cannot cancel against nonvacuum Virasoro modules, even when the full VOA has no known unitary structure.

## Contraction without an imaginary-axis zero

Define

\[
T(\tau)=\operatorname{Tr}_V Q^2q^{L(0)-n},
\qquad A(\tau)=Z(a[1]a,\tau).
\tag{7}
\]

Zhu recursion and bracket homogeneity give

\[
F:=T-\frac1{12}E_2A\in M_{2k}^!,
\qquad A\in M_{2k-2}^!.
\tag{8}
\]

The primary source for the recursion is [Dong–Mason, equation (3.7)](https://arxiv.org/html/math/0201318); its application to odd bracket states is proved in [the mixed bracket note](mixed-bracket-moment.md). These traces are holomorphic in the upper half-plane and have convergent Fourier expansions there. In particular, (5) implies

\[
T(iy)=\sum_s t_s e^{-2\pi y(s-n)}<0
\qquad(y>0).
\tag{9}
\]

**Theorem.** For every \(y>0\),

\[
\boxed{A(iy)=2\pi\left(y^{1-2k}T(i/y)+yT(iy)\right)<0.}
\tag{10}
\]

In particular,

\[
\boxed{A(i)=4\pi T(i)<0.}
\tag{11}
\]

**Proof.** Using \(E_2(-1/\tau)=\tau^2E_2(\tau)+6\tau/(\pi i)\), the modular laws of the two forms in (8) give

\[
T(-1/\tau)=\tau^{2k}T(\tau)
+\frac{\tau^{2k-1}}{2\pi i}A(\tau).
\tag{12}
\]

Since \(k\) is odd, substituting \(\tau=iy\) gives

\[
T(i/y)=-y^{2k}T(iy)+\frac{y^{2k-1}}{2\pi}A(iy).
\]

Rearrange and apply (9). ∎

This excludes a zero of \(A\) on the positive imaginary axis and, by modularity, on its full modular-group orbit. In particular, the contraction is not identically zero. At \(i\), the same conclusion follows by observing that a modular form of weight \(2k\equiv2\pmod4\) vanishes there and \(E_2(i)=3/\pi\).

## Consequence at an admissible weight

For a constructed weight \(k=6\ell+1\), \(\ell\geq2\), write

\[
\frac{A}{\Delta^\ell}=P(j).
\tag{13}
\]

Here \(P\in\mathbb Q[j]\) has degree at most \(n+\ell\), because the one-point function has at most a cusp pole of order \(n\). Rationality follows because \(a[1]a\) is a rational vacuum state, its Virasoro action has rational PBW matrices, and (1) has integer multiplicities; successive subtraction of the leading powers of \(j\) then gives rational polynomial coefficients. Since \(\Delta(iy)>0\) and \(j(iy)\) ranges over \([1728,\infty)\), (10) gives

\[
\boxed{P(x)<0\quad\text{for every real }x\geq1728.}
\tag{14}
\]

For the first available choice \(k=13\), this is a nonzero real polynomial \(A/\Delta^2\) of degree at most \(n+2\), with no root in that interval. No assumption of ordinary Virasoro primarity is used.

The remaining normalization problem is still substantial. The polynomial can have zeros elsewhere in the complex \(j\)-plane; dividing by it need not give a multiplier holomorphic in the upper half-plane. Even if several contractions have no common zero, their integral polynomial ideal may fail to contain the target. Positivity proves genuine nonvanishing and prevents cancellation on the imaginary axis, but it does not supply the required integral Bezout identity or Lin–Pei divisibility.

## Review

A focused independent review passed the representation-only Hermitian construction, the noncancellation of the vacuum contribution, convergence, the exact modular transformation and its sign, the imaginary-axis nonvanishing, and the rational polynomial consequence. It independently checked Dong–Lin's module-unitarity theorem. Unitarity of the full VOA is not assumed.
