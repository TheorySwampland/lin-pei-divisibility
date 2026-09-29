# Lattice projection trace

The full [entry](../ENTRY.md) and [problem](../input/problem.md) were read on 2026-09-29. This note closes the order-three gap left by the eta-product proof in [the prime lattice-orbifold note](lattice-prime-orbifold.md). It uses an invariant partial Heisenberg conformal vector, even when the orbifold has no weight-one current.

## Result

Let \(L\) be a positive-definite even unimodular lattice of rank \(24n\), and let \(\nu\) be a fixed-point-free isometry of order three. Let \(g\) be its standard lift and \(W=V_L^{\operatorname{orb}(g)}\) its standard holomorphic orbifold. Then

\[
\boxed{24\mid\dim W_n.}
\tag{1}
\]

The lift, type-zero condition, positivity, and all strong-rationality hypotheses of this actual construction were checked in the previous note. That note proves \(8\mid\dim W_n\) and proves that the two nontrivial twisted modules have lowest conformal weight \(4n/3>n\). The new ingredient below gives the missing factor of three for every \(n\).

Together with the previous prime-order calculation, this proves the full Lin–Pei target for every fixed-point-free prime-order lattice orbifold under the stated standard-lift construction. More precisely, the proven divisor is 12 for order two and 24 for every odd prime. No existence claim for a lattice isometry with arbitrary numerical parameters is intended.

## Projection criterion

Suppose a strongly rational holomorphic extension \(W\) of \(V_L^g\) belongs to the target class, has central charge \(24n\), retains the lattice conformal vector, and satisfies

\[
W_n=(V_L^g)_n.
\tag{2}
\]

Let \(S\subset L\otimes\mathbb Q\) be a \(\nu\)-invariant rational subspace of dimension \(r\), with an integral basis \(s_1,\ldots,s_r\) for some full-rank lattice in \(S\). Set \(G=(B(s_i,s_j))\). Positive definiteness makes \(G\) invertible. The partial Heisenberg conformal vector is

\[
e_S=\frac12\sum_{i,j}(G^{-1})_{ij}s_i(-1)s_j(-1)\mathbf1.
\tag{3}
\]

It has central charge \(r\), and \(\omega-e_S\) is its commuting Virasoro complement. Because \(S\) is invariant and \(\nu\) is an isometry, \(e_S\) is fixed by \(g\). Thus both vectors lie in \(V_L^g\subset W\), although the individual Heisenberg currents need not lie there. The Heisenberg decomposition by an orthogonal subspace and its complement is also stated in [Chu–Lin, Theorems 1.2–1.3](https://arxiv.org/html/1508.02963v3).

In the lattice Fock space of momentum \(\alpha\in L\), the zero mode \(L_S(0)\) of (3) has eigenvalues

\[
\frac12 B(\operatorname{pr}_S\alpha,\operatorname{pr}_S\alpha)+k
=\frac12\mathbf q_\alpha^{\mathsf T}G^{-1}\mathbf q_\alpha+k,
\quad \mathbf q_\alpha=(B(s_i,\alpha))_i\in\mathbb Z^r,
\quad k\in\mathbb Z_{\ge0}.
\tag{4}
\]

This follows directly from the zero-mode momentum term and the integer oscillator number in the Heisenberg conformal vector. Taking

\[
M=2|\det G|
\]

puts every eigenvalue in \((1/M)\mathbb Z\). Since \(L_S(0)\) commutes with \(g\), the same denominator controls its restriction to the fixed subspace, and therefore to \(W_n\) by (2).

The already independently audited [conformal-factor trace identity](framed-trace-review.md#conformal-factor-generalization) gives

\[
\operatorname{Tr}_{W_n}L_S(0)=\frac r{24}\dim W_n,
\qquad 24\mid Mr\dim W_n.
\tag{5}
\]

For completeness, the insertion \(e_S-(r/(24n))\omega\) is primary of weight two. Its scalar modular one-point function has zero constant coefficient, giving the first equation. The spectral denominator in (4) gives the second. The spectral hypothesis is needed only on \(W_n\), not on the whole extension; this is why the absence of twisted states at that grade is sufficient.

In particular, if \(3\nmid r\det G\), then (5) proves \(3\mid\dim W_n\).

## An invariant subspace at three

The required subspace exists for every unimodular lattice with a fixed-point-free order-three isometry. Since \(\nu\) is fixed-point-free,

\[
1+\nu+\nu^2=0.
\]

Set \(A=\nu-\nu^2=1+2\nu\); then \(A^2=-3\). It cannot send all of \(L\) into \(3L\), because that would give \(A^2L\subset9L\), whereas \(A^2L=-3L\). Choose \(v\in L\) with \(Av\notin3L\). Unimodularity makes the pairing on \(L/3L\) nondegenerate, so there is \(u\in L\) with

\[
B(u,Av)\not\equiv0\pmod3.
\tag{6}
\]

Write

\[
B(u,u)=2a,\quad B(v,v)=2b,\quad
x=B(u,v),\quad y=B(u,\nu v).
\]

The Gram matrix of \(u,\nu u,v,\nu v\) is

\[
G=\begin{pmatrix}
2a&-a&x&y\\
-a&2a&-x-y&x\\
x&-x-y&2b&-b\\
y&x&-b&2b
\end{pmatrix}.
\tag{7}
\]

For example, \(B(u,\nu u)=-a\) follows by pairing \(u\) with \(u+\nu u+\nu^2u=0\), and \(B(\nu u,v)=-x-y\) follows in the same way. Direct determinant expansion gives

\[
\det G=(3ab-x^2-xy-y^2)^2
\equiv(x-y)^4\pmod3.
\tag{8}
\]

But \(B(u,Av)=x+2y\equiv x-y\pmod3\), so (6) proves that \(\det G\) is prime to three. In particular, these four vectors are linearly independent. Their rational span \(S\) is \(\nu\)-invariant, since \(\nu^2u=-u-\nu u\) and likewise for \(v\). Thus \(r=4\) and \(3\nmid r\det G\), as required.

## Application and boundary

For the order-three orbifold, all nontrivial twisted modules start at weight \(4n/3\), so (2) holds. Apply (5) to the four-dimensional subspace constructed above. Since \(M=2\det G\), it gives

\[
\frac{\det G}{3}\dim W_n\in\mathbb Z.
\]

The determinant is prime to three, proving \(3\mid\dim W_n\). Combine this with the eta-product result \(8\mid\dim W_n\) to obtain (1).

This argument does not assert that the rank-four Heisenberg algebra embeds in \(W\): its invariant conformal vector is enough. Nor does it require a globally bounded denominator for \(L_S(0)\) on all twisted sectors. If twisted sectors contribute at the distinguished grade, their traces require additional analysis. That analysis is supplied in [the later lattice-defect theorem and corollary](lattice-defect.md): fixed currents and twisted multiplicities extend full Lin–Pei coverage to every prime-order lattice isometry with type-zero standard lift, including order-doubled involutions.

## Verification

An exact symbolic determinant expansion with `uv run --with sympy python` verified (8), and all 81 substitutions of \(a,b,x,y\) modulo three verified its reduction. These calculations check the displayed matrix identity; the existence of \(u,v\), the projection argument, and the all-order divisor follow from the written proof. Independent review is recorded separately in [the projection review](lattice-projection-review.md).
