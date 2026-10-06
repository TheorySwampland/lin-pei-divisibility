# Component degree and actual-scope review

Reviewer: Lacia, geometry/triangle_review/cc_bridge. Date: 2026-10-06. Verdict: **PASS with no correction**. Lacia read the complete [entry](../ENTRY.md), the entire saved [component-degree theorem](../work/order-eight-even-component-degree.md), and the entire [nodal scope audit](nodal-component-degree-actual-scope-review-2026-10-06.md), then independently checked the argument and the frozen inputs below. No finite test was run and no canonical or frozen file was changed.

## Hypothesis and actual coupling

The theorem retains the actual order-eight, type-zero, standard-lift and fixed-shift hypotheses, odd positive \(n\), nonzero full-content-eight fixed lattice, full-content-eight negative lattice, \(e=0\), \(D_4=1\), and even \(K/\sqrt8\). These are the hypotheses of the [ordinary residue theorem](../work/order-eight-even-fourth-residue.md), read in full. There is no omitted independent requirement that the negative rank equal \(r\): equation (1) of the [higher-content fixed-form calculation](../work/order-eight-even-fixed-form.md#setup-and-result) gives \(t=r+a\), with \(a=0\) exactly in its content-eight case.

The additional isometry \((P_F,\sigma)\cong(P_0\perp P_0,\mathrm{swap})\) is a global lattice hypothesis. It makes \(\operatorname{rank}P_0=r\), while \(\operatorname{rank}P_F=2r\). The complete [finite-coupling proof](2026-10-06-even-fourth-finite-coupling.md) supplies precisely the equivariant quadratic embedding and exact dual graph used in the theorem. In particular \(f(a,0)\) is a full class in \(J/2J\), with zero component in \(H\), rather than a union of classes modulo \(H\).

The ordinary residue theorem gives actual \(J=A+2A^*\), rank \(24m\), \(m=n-r/4>0\) odd, and \(\iota^2=-1\). The finite embedding has dimension \(2r\), so \(r\le12m\). Since \(8\mid r\) but \(12m\equiv4\pmod8\) for odd \(m\), equality is impossible. Hence \(r<12m\) is a consequence of the actual hypotheses, not an additional assumption.

## Integral degree calculation

For rank \(d=8k\), the scalar coset modularity argument has phase \((-i)^{4k}=1\). The index-six valence bound is \(2k\), proving that the \(2k+1\) monomials \(C^{2k-j}B^j\) span. Their unit leading coefficients prove both integral coordinates and saturation under divisibility by any integer. Thus all congruences used in the proof hold as homogeneous polynomial congruences at the stated weight.

For the zero class, \(\theta^X_0-C^{d/4}\) has even Fourier coefficients and fixed weight. Saturation therefore gives its even polynomial coefficients. For a nonzero class, antipodal pairing proves integrality of \(\theta^X_a/2\), with positive exponent support and the specified parity.

The new single-coset degree bound also checks independently. Poisson summation gives the normalization \(2^{d+1}(\theta^X_a/2)|S\in1+2q'\mathbb Z[[q']]\). Applying the exact cusp transformations to the two \(K_0=C^2-64B^2\) bases gives respectively

\[
d_t=2^{12t-4k+1}c_{k-t},\qquad
d_t=2^{12t-4k+4}c_{k-1-t}.
\]

Division by the indicated integral units and inversion of the monic integral coordinate \(z\) prove \(d_0=1\) and even positive-index coefficients. This establishes their integrality before using their valuations. For positive \(t\), an odd original coefficient requires \(t\ge\lceil k/3\rceil\) in either case. The constant-index coefficient is even, except for the odd-parity rank-eight case, where it equals one and gives \(CB\). Therefore the stated sharper parity bounds, and hence the uniform bound \(\deg_B(\theta^X_a/2\bmod2)\le\lfloor d/6\rfloor\), are valid in every rank under consideration.

The actual orthogonal decomposition of \(J\) gives the exact product of full coset theta series. A nonzero label has at least one nonzero component. If it has \(s\) such components, division by two leaves the exact factor \(2^{s-1}\) in equation (14). For \(s\ge2\) the term is even, including in its homogeneous coordinates. For \(s=1\), the degree bounds for \(P_0\) and the one nonzero component add, while each zero component contributes only a power of \(C\) modulo two. Every term has the common total degree \(r/4+6m\). Consequently

\[
\deg_B\le\lfloor r/6\rfloor+\lfloor d_i/6\rfloor
\le(r+d_{\max})/6<4m
\]

forces the actual coefficient \(b_{4m}\) to vanish modulo two. No preservation or permutation of the displayed components by \(\iota\), and no alignment of the finite coupling with those components, enters this factorization.

## Frozen reduction and return

The complete [general weighted gate](2026-10-06-dyadic-general-swap-weighted-gate.md) was reread. It uses the same weighted form and exact dual graph, proves the two-nonzero-label divisor by the actual fourvolution, and disposes of the pure critical term using \(r<12m\). Its final relation is exactly \(\mathcal D\in8\mathbb Z\) and \(\mathcal D/8\equiv b_{4m}\pmod2\). Thus no pure contribution is omitted in the component argument, and its new conclusion is \(16\mid\mathcal D\).

The complete [companion theorem](../work/order-eight-even-companion.md), [companion theta congruence](root-even-companion-theta-2026-10-06.md), and [dual-theta reformulation](2026-10-06-arithmetic-even-dual-theta-gate.md) were also reread. The companion retains \(Q\) and its action, hence \(F,K,N,A,J\), and preserves the fixed shift, actual order, type, and required residue hypotheses. The actual transfer is

\[
16\mid\mathcal D
\Longrightarrow16\mid C_{L_c}+C_J
\Longrightarrow48\mid C_{L_c}+C_J
\Longrightarrow12\mid\dim(V_{L_c}^{\operatorname{orb}(g_c)})_n
\Longrightarrow12\mid\dim(V_L^{\operatorname{orb}(g)})_n.
\]

The second implication uses \(24\mid C_{L_c},C_J\); the third is the actual ordinary residue equivalence; the fourth uses the proved equality of critical dimensions modulo twelve. The theorem assumes no independent companion divisor.

## Niemeier boundary and scope

The strict inequality \(r<12m\) makes \(d_{\max}\le12m\) sufficient. For an actual orthogonal sum of Niemeier lattices, \(d_{\max}=24\), so all positive odd \(m\ge3\) are covered for every actual allowed paired factor \(P_0\). When \(m=1\), the inequalities \(0<r<12\) and \(8\mid r\) force \(r=8\). The complete frozen [fixed-rank-eight theorem](../work/order-eight-even-rank-eight.md) was reread: it proves the original orbifold divisor in every allowed positive odd \(m\), without a decomposition hypothesis on \(J\). Its use here is therefore exact; the new strict component bound is not asserted at that boundary.

For \(P_0=D_{16}^{+}\), \(r=16\) forces odd \(m\ge3\), and the Niemeier bound applies directly. The conclusion is conditional on an actual global exchanged pair and an actual qualifying orthogonal decomposition. It asserts neither decomposition of arbitrary \(J\), realizability of arbitrary finite couplings, nor closure of the unrestricted paired-factor residue.

A separate child audit independently reread the scope and transfer inputs and confirmed the companion chain, rank identification, strict inequality, and complete Niemeier boundary treatment. The present reviewer checked the new cusp-degree and component arguments separately and then reread this entire saved review.
