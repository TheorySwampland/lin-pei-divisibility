# Finite root adjunction and source

Research date: 2026-10-27, continuing from local commit `ccba9f2`. The [entry](../ENTRY.md) and current next step were read in full. The actual ramified countermodel admits a finite repair by adjoining forty-eight root states, each obtained by dividing an old weight-one state by the uniformizer once. The resulting full hull is the good standard lattice order. For a fixed original dual input, the number of occurrences of these added roots measures an exact sequence of source poles. This gives a finite repair and its literal source comparison; it does not determine the boundedness of \(H/M\).

## Depth-one repair

Use the actual orders \(M\subseteq H\subseteq L\) in the [ramified finite-seed construction](ramified-finite-seed-coordinate-obstruction.md), over

\[
R=\mathbb Z_3[\varpi],\qquad \varpi^6=3,
\qquad F=\mathbb Q_3(\varpi).
\tag{1}
\]

Here \(L\) is the standard normalized self-dual order for \(V_{E_8^{\oplus3},F}\). The original \(\omega\) is unscaled; a nonconformal strong generator of weight \(h\) is rescaled by \(\varpi^h\). Choose the generators charge homogeneous, as allowed in that construction.

Every negative-mode strong word of weight one is a single weight-one generator, up to vacuum operations. Since the original strong generators span \(L\), their weight-one part spans \(L_1\). The rescaled construction consequently gives the exact equality

\[
\boxed{M_1=\varpi L_1.}
\tag{2}
\]

Choose a root basis \(\alpha_1,\ldots,\alpha_{24}\) of \(E_8^{\oplus3}\), and put

\[
\mathscr S=\{e^{\alpha_i},e^{-\alpha_i}:1\le i\le24\}.
\tag{3}
\]

Every \(s\in\mathscr S\) lies in \(L_1\) and satisfies \(\varpi s\in M\subseteq H\). The accepted standard lattice generation theorem, recorded in the [primitive lattice model](primitive-lattice-c2-model.md#integral-input-and-statement), says that the states (3) generate \(L\) under the actual vertex modes. Since \(L\) is fully coordinate stable,

\[
\boxed{
\langle H,\mathscr S\rangle_{\mathrm{mode,coordinate}}=L.
}
\tag{4}
\]

Thus this finite set of depth-one adjunctions repairs the infinite \(C_2\)-quotient of \(H\). No assertion that an arbitrary finite adjunction repairs an arbitrary target is made. Equation (4) uses the supplied good lattice and its finite generating states.

## Exact return with a fixed old dual input

Fix \(\alpha=\alpha_1\) and \(n\ge1\). The accepted [charge-source calculation](ramified-charge-source-growth.md#original-dual-and-source) supplies the same original vector in both dual orders:

\[
u_n=\varpi^{-n}e^{n\alpha}\in M^\#\cap H^\#.
\tag{5}
\]

For \(r\ge0\), let \(\mathcal I_r(u_n)\subset F\) be the \(R\)-span of vacuum coefficients of finite actual words using exactly one occurrence of \(u_n\), at most \(r\) occurrences of states from \(\mathscr S\), and arbitrary old states of \(H\). Allow all integer modes, the supplied coordinate distributions, and conformal-grade projections. Scalars in the expressions belong to \(R\). Each added-root occurrence is counted even if several such occurrences are first combined into an intermediate state.

**Theorem.** The full return module is

\[
\boxed{\mathcal I_r(u_n)=\varpi^{-\min(r,n)}R.}
\tag{6}
\]

For the upper bound, write \(\ell(\gamma)=(\gamma,\alpha)/2\). The actual charge-cost inclusion from the source calculation gives

\[
H_{h,\gamma}\subseteq
\varpi^{\lceil|\ell(\gamma)|\rceil}L_{h,\gamma}.
\tag{7}
\]

Every added root \(\beta\) has \(|\ell(\beta)|\le1\), by Cauchy's inequality and \(\alpha^2=\beta^2=2\). A vacuum contribution containing \(r'\le r\) added roots and old charges \(\gamma_j\) must satisfy

\[
n+\sum_j\ell(\gamma_j)+\sum_{a=1}^{r'}\ell(\beta_a)=0.
\tag{8}
\]

Its old input factors therefore contribute at least

\[
\sum_j\lceil|\ell(\gamma_j)|\rceil
\ge\max(0,n-r')
\tag{9}
\]

powers of \(\varpi\). After removing these factors and the explicit \(\varpi^{-n}\) from (5), all remaining inputs lie in \(L\), and every allowed operation preserves \(L\) and charge. The vacuum coefficient has valuation at least \(-\min(r',n)\), hence at least \(-\min(r,n)\). Decomposing arbitrary old inputs into their finite charge support proves this for every word and every finite linear combination. Intermediate weights are unrestricted.

The bound is attained by a literal mode word. Set \(s=\min(r,n)\) and start with the old state

\[
a_{n-s}=\varpi^{n-s}e^{-(n-s)\alpha}\in M\subseteq H,
\tag{10}
\]

using the vacuum when \(s=n\). For \(k=n-s+1,\ldots,n\), use the new root \(e^{-\alpha}\) and the unit leading mode

\[
(e^{-\alpha})_{-2k+1}e^{-(k-1)\alpha}
=\epsilon_k e^{-k\alpha},\qquad \epsilon_k\in\{1,-1\}.
\tag{11}
\]

After exactly \(s\) new-root occurrences, the output is a unit times \(\varpi^{n-s}e^{-n\alpha}\). Its actual mode \(2n^2-1\) on \(u_n\) is a unit times \(\varpi^{-s}\mathbf1\), because

\[
(e^{-n\alpha})_{2n^2-1}e^{n\alpha}
=\epsilon\mathbf1,\qquad \epsilon\in\{1,-1\}.
\tag{12}
\]

This proves the reverse inclusion in (6), without using a projected vacuum functional or discarding any intermediate output.

## Original carrier comparison

For a fixed scalar \(\xi\in F^\times\), all the returns with at most \(r\) new-root occurrences are integral exactly when

\[
\boxed{v_\varpi(\xi)\ge\min(r,n).}
\tag{13}
\]

Already \(\mathcal I_1(u_n)=\varpi^{-1}R\). Thus no normalized mode-closed order can contain \(H\), the root \(e^{-\alpha}\), and the unscaled old-dual vector \(u_n\) simultaneously. The repair (4) exists because it retains the old primal order, not every old dual vector as a new integral state.

The exact clearing cost of this particular old input in the good order is

\[
\boxed{
\min\{a\ge0:\varpi^a u_n\in L\}=n.
}
\tag{14}
\]

Indeed, \(e^{n\alpha}\) is primitive in the standard lattice. This agrees with the limiting return cost in (6). Consequently finite depth-one adjunction does not imply a uniform bound for transporting all original dual inputs: the fixed input family (5) has unbounded costs in (14).

The coupled canonical coevaluation has a different, exact comparison. Write \(B(e^{n\alpha},e^{-n\alpha})=\varepsilon_n\in R^\times\). An old primal basis vector and its old dual are \(\varpi^ne^{n\alpha}\) and \(\varepsilon_n^{-1}\varpi^{-n}e^{-n\alpha}\); their tensor is

\[
(\varpi^ne^{n\alpha})\otimes
(\varepsilon_n^{-1}\varpi^{-n}e^{-n\alpha})
=\varepsilon_n^{-1}e^{n\alpha}\otimes e^{-n\alpha}.
\tag{15}
\]

The other charge direction gives the second term of the same canonical block. Both terms are already integral in \(L\otimes_RL\). More generally, self-duality of \(L_h\) makes the unchanged full rational coevaluation \(C_h\) integral in \(L_h\otimes_RL_h\) in every grade. No scalar has been inserted into \(C_h\). Thus the finite repair preserves this coupled rational source with an integral new tensor carrier, while (6) and (14) quantify why individual old dual legs cannot be replaced by new integral legs independently.

These literal tensor equalities do not supply a comparison map on an original torsion presentation or prove that its selected class is unchanged. Such a map must retain its own relations and normalization. Nor does (4) or the return calculation prove boundedness or unboundedness of \(H/M\); the latter remains a separate question about the least coordinate hull before adjoining (3).

## Author check

The new statements are the automatic equality (2), the finite repair (4), and the exact all-word return module (6). Their proofs use weight-one strong spanning, the accepted lattice generation theorem, the charge-cost bound, and the two explicit leading modes (11)–(12). The upper bound includes arbitrary intermediate weights and coordinate distributions. The individual-input and coupled-coevaluation carriers are kept separate throughout.
