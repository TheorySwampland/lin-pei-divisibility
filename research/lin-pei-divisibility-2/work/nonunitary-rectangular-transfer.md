# Nonunitary rectangular transfer over a supplied base

Research date: 2026-10-24. The [entry](../ENTRY.md) was reread in full for this bounded integration. This note combines the existing [rectangular transfer](structural-transfer.md) with the author [completion CFT-type theorem](holomorphic-completion-cft.md), obtained from [socle bosonization](socle-bosonization.md) and the accepted [holomorphic spectral-flow obstruction](background-current-spectral-flow.md). It removes the endpoint CFT-type and zero-weight-support qualification over an already supplied conformal base. The common base, its paired modular reduction, and the arithmetic comparison premises remain. No independent proof audit or new family calculation is included.

## The actual base and its pairing algebra

Let \(U\subset V\) be an actual conformal inclusion, where \(U\) is strongly rational of CFT type and \(V\) is a strongly rational holomorphic CFT-type VOA of central charge \(24n\), \(n\ge1\). No VOA unitarity is assumed. Suppose there is a specified ribbon equivalence

\[
\operatorname{Rep}(U)\simeq
\mathcal C^{\boxtimes m}\boxtimes
(\mathcal C^{\mathrm{rev}})^{\boxtimes m}.
\tag{1}
\]

Here \(\mathcal C\) is a modular tensor category with the ribbon structure appearing in this equivalence. The [conformal-base theorem](nonunitary-extension.md#conformal-subalgebra-theorem) supplies nonnegative lowest weights for all simple \(U\)-modules and identifies their categorical dimensions with positive Frobenius–Perron dimensions. In particular, the factors in (1) carry the corresponding pseudounitary ribbon structure. No positive Hermitian VOA structure is inferred.

For \(\pi\in S_m\), the canonical pairing algebra has underlying object

\[
A_\pi=
\bigoplus_{i_1,\ldots,i_m}
(X_{i_1}\boxtimes\cdots\boxtimes X_{i_m})
\boxtimes
(X^*_{i_{\pi^{-1}(1)}}\boxtimes\cdots
\boxtimes X^*_{i_{\pi^{-1}(m)}}).
\tag{2}
\]

It is a connected étale Lagrangian algebra with trivial twist. This is the canonical full-center construction, followed by tensor products and permutations; see the existing use of [Davydov–Müger–Nikshych–Ostrik, Proposition 4.8 and Remark 4.9(ii)](https://arxiv.org/pdf/1009.2117#page=17). Its construction is algebraic and does not require a \(C^*\)-structure.

The author completion theorem now applies to every \(A_\pi\). Algebraic reconstruction gives an actual simple nonnegative conformal extension; the CFT-type conclusion excludes extra weight-zero vectors. The extension and local-module correspondences, together with the established extension finiteness theorem, give

\[
\boxed{V_\pi\supset U
\text{ strongly rational, holomorphic and of CFT type},
\qquad V_\pi|_U=A_\pi.}
\tag{3}
\]

The reconstruction inputs remain [Huang–Kirillov–Lepowsky, Theorem 3.2 and Remark 3.3](https://arxiv.org/html/1406.3420) and [Creutzig–McRae–Shimizu–Yadav, Theorem 4.10](https://arxiv.org/pdf/2409.14618v2#page=47), in precisely the scope recorded in the completion theorem. The new author theorem supplies the previously missing one-dimensional weight-zero conclusion.

Thus the former condition

\[
\operatorname{Hom}_{\operatorname{Rep}(U)}(M,A_\pi)=0
\quad\text{for every nonvacuum simple }M\text{ with }h_M=0
\tag{4}
\]

is now a consequence of (3), not an additional endpoint premise. Neither unitarity of \(U\) nor unitarity of the reconstructed \(V_\pi\) is required. The supplied unitary VOA–net extension correspondence is replaced by the algebraic reconstruction and completion argument.

This does not prove strict positivity for every simple \(U\)-module: it excludes a nonvacuum zero-weight simple only when it occurs in an eligible actual extension. Nor does the auxiliary inclusion \(U\subset V\) identify the original \(V\) with one of the pairing extensions (3).

## The arithmetic and paired reduction that remain

Let \(f\) be the column of ordinary simple \(U\)-module characters, normalized by \(q^{L_0-n}\), in the simple-label basis determined by (1). Retain the following premises of the original transfer.

1. Choose a number field \(K\), a prime \(\mathfrak p\mid3\), and \(R=(\mathcal O_K)_{\mathfrak p}\). The actual finite-image character representation \(\sigma\) has matrices in \(\operatorname{GL}_r(R)\) in this character basis.
2. The characters have their actual integral Fourier coefficients, rational exponents with a common denominator, holomorphy on the upper half-plane, and finitely many negative powers. These analytic properties are supplied by strong rationality; the asserted \(R\)-integrality of the modular matrices remains a prime-local premise.
3. Put \(k=R/\mathfrak pR\). After a finite extension \(k'/k\) if needed, the paired reduction is compatible with the branching rows: for a factor-label space \(E\) over \(k'\) and an operator \(G\) with \(G^3=I\),

\[
\begin{aligned}
\text{the reduced character-label space}
&\cong\operatorname{End}_{k'}(E^{\otimes m}),\\
\overline{\sigma((ST)^2)}
&=\operatorname{Ad}_{G^{\otimes m}},\\
\overline{a_\pi}(Z)&=\operatorname{Tr}(P_\pi Z).
\end{aligned}
\tag{5}
\]

Here \(a_\pi\) is the actual integral branching row in (2), and \(P_\pi\) permutes the indicated tensor factors. An inverse permutation convention gives the same theorem after relabeling.

Condition (5) is exactly the paired-lattice input retained in the original theorem. There it is obtained from a compatible reduction of the categorical factor matrices: normalize the factor \(ST\) matrix to \(M\) with \(M^6=I\), then take \(G=M^2\). Scalar anomalies cancel between the paired factors. The ribbon-to-character comparison uses the native modular normalization and \(c(U)=24n\), so the character \(T\)-matrix is the twist. The positive vacuum column from the conformal-base theorem fixes the categorical \(S\)-normalization. None of these comparisons requires a positive Hermitian form on \(U\).

The new CFT-type theorem does not, however, produce an integral paired lattice at \(\mathfrak p\). An abstract stable lattice for a finite representation is not silently substituted for the specified character basis and the branching tensors in (5). Stating (5) explicitly avoids any claim that arbitrary reduction or an arbitrary change of lattice preserves those tensors. Once (5) holds, no further unitary input is used by the residual calculation.

## The rectangular congruence

Decompose the \(k'C_3\)-module \(E\) as

\[
E=J_1^{\oplus a}\oplus J_2^{\oplus b}\oplus J_3^{\oplus c},
\qquad d=(a+1)(b+1),
\tag{6}
\]

where \(J_s\) is the size-\(s\) unipotent Jordan block. Assume that the already supplied factorization (1) has

\[
m\ge d.
\tag{7}
\]

This is a condition on the supplied base; the theorem does not enlarge \(m\) while keeping that base and central charge fixed.

Fill a rectangle with \(a+1\) rows and \(b+1\) columns by the first \(d\) tensor positions. Let \(\mathcal R,\mathcal K\subset S_d\) be its row and column permutation groups and define the raw integral Young element

\[
Y_{a,b}=
\left(\sum_{r\in\mathcal R}r\right)
\left(\sum_{s\in\mathcal K}\operatorname{sgn}(s)s\right)
=\sum_{\pi\in S_d}c_\pi\pi.
\tag{8}
\]

Regard these permutations as elements of \(S_m\) fixing the remaining positions. The coefficients satisfy \(c_\pi\in\{0,1,-1\}\) and \(c_{\mathrm{id}}=1\).

**Theorem, using the author completion CFT-type result.** Under (1), (5), (7), and the arithmetic premises above, the actual nonunitary-eligible endpoints (3) satisfy

\[
\boxed{\sum_{\pi\in S_d}c_\pi\,\dim(V_\pi)_n
\equiv0\pmod3.}
\tag{9}
\]

The word “nonunitary” here means that unitarity is not assumed; it does not assert that any endpoint lacks a unitary structure.

The proof is the existing residual argument, unchanged. Modulo projective \(k'C_3\)-modules, \(J_1\) is an even line, \(J_2\) is an odd line, and \(J_3\) vanishes. The raw rectangle (8) annihilates \((k'^{a|b})^{\otimes d}\). The integral signed-permutation identity used here is the one already obtained from the characteristic-zero super hook theorem in [the structural proof](structural-transfer.md#stable-super-vector-space); it involves no division by a hook length.

Consequently \(Y_{a,b}(P)\) factors through a projective \(k'C_3\)-module. Such endomorphisms lie in the image of the conjugation norm, with \(G_F\) denoting the generator on the relevant tensor power,

\[
N_{\operatorname{End}}(T)
=T+G_FTG_F^{-1}+G_F^2TG_F^{-2}
=(\operatorname{Ad}_{G_F}-I)^2T.
\tag{10}
\]

For \(m>d\), tensor this factorization with the remaining positions; tensoring a projective with any \(k'C_3\)-module remains projective. The nondegenerate ordinary trace pairing and (5) therefore give

\[
\sum_\pi\overline{c_\pi}\,\overline{a_\pi}
\in
\operatorname{row}_{k'}\!
\left(\overline{\sigma((ST)^2)}-I\right).
\tag{11}
\]

This is a finite linear system over \(k\), so its solvability over \(k'\) implies solvability over \(k\). The entire argument uses ordinary finite-dimensional algebra in characteristic three. It uses no Hermitian norm, adjoint, \(C^*\)-positivity, or VOA unitarity.

## Descent to the actual graded dimension

The analytic descent is also unchanged. Finite modular image and the \(R\)-integral character matrices make every entry of \(f\) integral over \(R[j]\): take the monic product over its finite modular orbit, whose symmetric coefficients are full modular functions with \(R\)-integral cusp expansions. Thus the entries of \(f(\rho)\), where

\[
\rho=(-1+\sqrt{-3})/2,\qquad j(\rho)=0,
\tag{12}
\]

are integral over \(R\).

Lift (11) to \(R\) and evaluate at \(\rho\), fixed by \((ST)^2\). Reducing in the integral closure at a prime above \(\mathfrak p\) shows that

\[
\sum_\pi c_\pi Z_{V_\pi}(\rho)
=\sum_\pi c_\pi P_{V_\pi}(0)
\tag{13}
\]

lies in that prime. Each \(Z_{V_\pi}=P_{V_\pi}(j)\) is the character of an actual strongly rational holomorphic CFT-type VOA, with \(P_{V_\pi}\in\mathbb Z[j]\). Hence (13) is a rational integer and is divisible by three. The accepted constant-coefficient identity

\[
\dim(V_\pi)_n\equiv P_{V_\pi}(0)\pmod{24}
\tag{14}
\]

proves (9).

Only one prime above three is needed. Ramification is allowed: contraction of the prime to \(\mathbb Z\) gives divisibility by three. No linear independence of the ordinary characters is required. These are the [one-prime descent](structural-transfer.md#one-prime-arithmetic-descent) premises and proof, rather than new consequences of endpoint CFT type.

## What this removes and what it leaves

The sole unitary construction step in the earlier rectangular theorem was the realization of the canonical pairing algebras as eligible CFT-type endpoints. Algebraic reconstruction plus the new completion theorem now replaces that step. With the explicit paired modular reduction (5), the remaining categorical normalization, residual Young-operator calculation, and elliptic arithmetic descent introduce no additional VOA-unitarity hypothesis.

This gives all pairing endpoints over the supplied nonunitary-eligible base, with no zero-weight-support condition. It does not give an actual base with (1), the prime-local lattice in (5), or controlled endpoint values for an arbitrary target. If the original target is to be the identity endpoint, its actual extension algebra must be identified with \(A_{\mathrm{id}}\), or another applicable branching-row comparison must be supplied.

Since \(c_{\mathrm{id}}=1\), control of every other nonzero term in (9) transfers three-primary divisibility to \(V_{\mathrm{id}}\). The endpoints' mere existence does not supply that control; their characters may even coincide, making the relation tautological. The result is a modulo-three relation and supplies no missing modulus-four transfer.

The fixed-base prime-cost obstruction in [the pointed route](holomorphic-structural-route.md) also remains unchanged. A useful common-base construction, a relation across the relevant prime, or suitable control of the other rectangular endpoints is still necessary for universal Lin–Pei. The new result closes endpoint eligibility over the given base, not those arithmetic and connectivity gaps.
