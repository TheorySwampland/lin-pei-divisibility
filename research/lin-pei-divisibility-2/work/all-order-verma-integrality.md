# All-order integral Verma trace

Author derivation, 2026-10-25, continuing from commit 2e9d65c. The [entry](../ENTRY.md) was read in full. Every universal Virasoro Verma trace, at every descendant level, takes the actual coordinate lattice to the binomial polynomial lattice. The normalized trace operators consequently extend with norm at most one on the full Mahler space, in every sewing order. This removes an analytic boundedness question beyond the previously computed second descendant. It does not prove descent on the larger target projection lattice or the vanishing of any remaining actual-kernel source.

The proof uses an auxiliary integral lattice VOA at the same central charge, with a Virasoro highest-weight state of every positive integer weight. It uses no unitary structure on the target and performs no divisibility scan. The same auxiliary highest-weight evaluation has a different use in the [minimal-coordinate countermodel](minimal-coordinate-countermodel.md); here the entire finite descendant space, rather than its top line, is retained.

## Universal polynomial trace

Fix \(c=24n\), \(n\ge1\), and write \(\kappa=c/2\). Let \(S\) be a characteristic-zero coefficient DVR above a prime \(p\), with fraction field \(F\). Let \(\mathcal W\) be the universal vacuum Virasoro algebra at this central charge, and let \(\mathcal B_c\) be its actual coordinate-generated lattice over \(S\).

For the universal Verma module of highest weight \(x\), denote the trace of \(o(a)\) on descendant level \(j\) by

\[
T_j(a)(x)=\operatorname{Tr}_{M(c,x)[j]}o(a).
\tag{1}
\]

Each is a polynomial in \(x\). This can be seen integrally before specializing the central charge. The Virasoro relations have coefficients in \(\mathbb Z[\kappa]\), since

\[
[L_m,L_{-m}]
=2mL_0+\kappa\binom{m+1}{3}.
\tag{2}
\]

The induced Verma module over \(\mathbb Z[\kappa,x]\) has its usual ordered negative-mode PBW basis. All its mode matrices have entries in that polynomial ring.

For completeness, the vertex modes of an ordinary vacuum PBW state also preserve these polynomial matrices. If \(a=L_{-r}b\), \(r\ge2\), Borcherds' iterate identity gives

\[
(L_{-r}b)_k
=\sum_{i\ge0}\binom{r+i-2}{i}
\left(
L_{-r-i}b_{k+i}
+(-1)^r b_{k+1-r-i}L_{i-1}
\right).
\tag{3}
\]

Both sums are finite on each fixed input vector: a term vanishes as soon as its intermediate level is negative. Induction on PBW length proves

\[
T_j(a)(x)\in\mathbb Z[\kappa,x]
\quad\text{for every ordinary vacuum PBW state }a.
\tag{4}
\]

Extending scalars and taking finite rational linear combinations gives (1) for every \(a\in\mathcal W\). This argument uses no inverse Shapovalov matrix. Divided coordinate states may still introduce denominators in their ordinary monomial coefficients; the stronger integer-valued assertion below controls those denominators.

Put

\[
f(Q)=\prod_{r\ge1}(1-Q^r)^{-1}
\]

and use the normalization from the [full nodal lift](full-nodal-character-lift.md):

\[
\mathcal L(a;x,Q)
=f(Q)^{-1}\sum_{j\ge0}T_j(a)(x)Q^j
-\left.f(Q)^{-1}\sum_{j\ge0}T_j(a)(x)Q^j\right|_{x=0}
=\sum_{j\ge0}L_j(a)(x)Q^j.
\tag{5}
\]

The coefficients of \(f^{-1}\) are integers. Thus (4) already gives \(L_j(a)\in x\mathbb Z[\kappa,x]\) on the ordinary PBW lattice in every order. On positive states the first three maps are \(P,D,G\).

## Actual integral descendant lattice

Take the positive-definite even unimodular lattice

\[
\Lambda=E_8^{\oplus3n}
\]

and its standard integral lattice VOA, localized at \(p\) and then extended to \(S\); denote this vertex lattice by \(\mathscr L\). It has finite free graded pieces and is stable under the full supplied positive and negative coordinate distributions. These actual integral and coordinate properties are the accepted construction in the old unit's [coordinate-hull boundary](../../lin-pei-divisibility/work/coordinate-hull-cofiniteness-boundary.md), using Borcherds, Lemma 5.6 and Theorem 5.7, and Carnahan, Definition 2.42 and Lemma 2.43.

The universal vacuum Virasoro algebra embeds in its generic fiber at \(c=24n>1\). Its coordinate lattice \(\mathcal B_c\) maps into \(\mathscr L\), because every generating coordinate coefficient preserves \(\mathscr L\), and the latter is mode closed. This uses the actual coordinate construction, not only a rational identification of conformal vectors.

For every positive integer \(h\), there is a lattice vector \(\alpha\in\Lambda\) of norm \(2h\). Indeed, express \(2h\) as a sum of four integer squares. Their sum is even modulo two, so the resulting vector with four additional zero coordinates belongs to \(D_8\subset E_8\). The lattice state \(e^\alpha\) is an actual Virasoro highest-weight vector of weight \(h\).

At \(c=24n>1\), the Verma module \(M(c,h)\) is irreducible for \(h>0\). The Kac-determinant argument was already supplied in [unitarity reduction](unitarity-reduction.md#virasoro-positivity): its real singular highest weights at these charges are nonpositive. Therefore the rational Virasoro submodule generated by \(e^\alpha\) is exactly \(M(c,h)\), with descendant level \(j\) of dimension equal to the partition number \(p(j)\).

For each \(j\), form the actual intersection

\[
\mathscr M_{h,j}
=M(c,h)[j]\cap\mathscr L_{h+j}.
\tag{6}
\]

It is a finite free \(S\)-lattice of full rank \(p(j)\) in that rational space. To see full rank, clear denominators in a finite rational PBW basis; freeness follows because it is a submodule of a finite free module over a DVR. No perfection or integral PBW basis for this intersection is required.

For \(a\in\mathcal B_c\), the operator \(o(a)\) preserves both terms of the intersection: it preserves the rational Virasoro submodule because \(a\in\mathcal W\), and preserves \(\mathscr L\) because \(a\) is an actual integral state there. Hence

\[
\boxed{T_j(a)(h)\in S
\qquad(a\in\mathcal B_c,\ j\ge0,\ h\in\mathbb Z_{\ge1}).}
\tag{7}
\]

The trace is independent of which full lattice is used to compute it. It is exactly the universal Verma trace in (1), not the trace of the whole lattice-VOA grade and not just the trace on its highest line.

The value at \(h=0\) is integral as well. The exact Verma sequence has highest-weight-one submodule generated by \(L_{-1}|0\rangle\) and vacuum quotient:

\[
0\longrightarrow M(c,1)[1]
\longrightarrow M(c,0)
\longrightarrow\mathcal W\longrightarrow0.
\tag{8}
\]

Here the bracket denotes the one-level shift. At level \(j\), traces are additive, so

\[
T_j(a)(0)
=\operatorname{Tr}_{\mathcal W_j}o(a)+T_{j-1}(a)(1),
\qquad T_{-1}=0.
\tag{9}
\]

The first trace is integral on \(\mathcal W_j\cap\mathscr L_j\), by the same intersection argument; the second is integral by (7). This step also covers the vacuum label.

## All-order binomial integrality

Recall

\[
\operatorname{Bin}_S(x)
=\bigoplus_{m\ge0}S\binom xm,
\qquad
\operatorname{Bin}_S^0(x)=\{g\in\operatorname{Bin}_S(x):g(0)=0\}.
\tag{10}
\]

A polynomial \(g\in F[x]\) taking values in \(S\) at every nonnegative integer lies in this binomial lattice: its finite Newton expansion has coefficients \(\Delta^m g(0)\in S\). Applying this to (7)–(9), then to (5), proves

\[
\boxed{
T_j(\mathcal B_c)\subseteq\operatorname{Bin}_S(x),
\qquad
L_j(\mathcal B_c)\subseteq\operatorname{Bin}_S^0(x)
\quad\text{for every }j\ge0.
}
\tag{11}
\]

This conclusion holds at two as well as three. It does not require an associative native target presentation at two: its inputs are actual coordinate states, their actual auxiliary action and rational Verma polynomials.

The integral coordinate states \(q_m\) from the [binomial Zhu theorem](coordinate-binomial-zhu.md) give a linear section

\[
\sigma:\operatorname{Bin}_S(x)\longrightarrow\mathcal B_c,
\qquad \sigma\binom xm=q_m,\qquad P\sigma=\operatorname{id}.
\tag{12}
\]

On the vacuum in this last equation, \(P\) means the unnormalized highest-line polynomial with \(P(\mathbf1)=1\). The normalized \(L_0\sigma\) is instead \(g\mapsto g-g(0)\). This distinction keeps the constant term in the full stress family.

## Bounded operator in every sewing order

Complete \(S\) to \(\widehat S\), and use the supremum norm on \(C(\mathbb Z_p,\widehat S)\). Every binomial polynomial has norm at most one. Its Mahler basis is orthonormal, so on finite sums \(g=\sum_m a_m\binom xm\), (11) gives

\[
\|T_j\sigma(g)\|_\infty\le\max_m|a_m|,
\qquad
\|L_j\sigma(g)\|_\infty\le\max_m|a_m|.
\tag{13}
\]

For a continuous function the Mahler coefficients tend to zero. The corresponding series of images in (13) therefore converges uniformly and gives the unique continuous extensions

\[
\boxed{
T_j\sigma,\ L_j\sigma:
C(\mathbb Z_p,\widehat S)\longrightarrow C(\mathbb Z_p,\widehat S),
\qquad \|\cdot\|_{\mathrm{op}}\le1.
}
\tag{14}
\]

Every \(L_j\sigma\) kills constants and has value zero at \(x=0\). The estimate is uniform in \(j\); coefficientwise it applies to the complete formal series of normalized operators.

At three the same proof also applies to the earlier section by \(w_m=L_{-2}^m\mathbf1/m!\). Its highest-line polynomials are \((-2)^m\binom{-x/2}{m}\), another orthonormal Mahler basis because \(-2\) is a unit and \(x\mapsto-x/2\) is an automorphism of \(\mathbb Z_3\). Thus the previous explicit seven-shift formula for that section remains useful for calculations, while all its higher normalized trace operators are now bounded by the same argument. The two sections are kept distinct; no equality of their shift formulas is asserted.

This theorem concerns the coordinate section and its coordinate lattice. A general projected target input lies in the larger \(\mathcal K=\pi(A+C)_{>0}\), where its ordinary Verma evaluations can be fractional. No inclusion \(T_j(\mathcal K)\subseteq\operatorname{Bin}_S\), no transfer of auxiliary lattice membership to that target, and no actual secondary-source cancellation follow from (11). The triangular actual-kernel conditions in the full nodal lift remain the arithmetic descent tests.

## Finite symbolic certificate

The accompanying [Verma recursion certificate](finite-secondary-kernel.py) implements (2)–(3) with ordered PBW words and computes \(P,D,G,\mathcal E\) for all ordinary vacuum states through weight eight, keeping the central charge symbolic. It checks the independent highest-line formula and the actual vacuum grade-two action. For example,

\[
\begin{aligned}
P(L_{-2}^2\mathbf1)&=x(x+2),&
D(L_{-2}^2\mathbf1)&=6x,&
G(L_{-2}^2\mathbf1)&=18x,\\
P(\omega)&=x,&D(\omega)&=0,&G(\omega)&=0.
\end{aligned}
\tag{15}
\]

The certificate verifies these finite computations. The all-order assertion (11) is proved by the actual descendant-lattice argument, not extrapolated from the finite output.
