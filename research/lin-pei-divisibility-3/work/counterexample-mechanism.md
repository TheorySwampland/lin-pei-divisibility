# Counterexample construction through conformal extension

## Result

No counterexample satisfying the [full problem](../input/01-lin-pei-divisibility.md) was obtained. The independent construction attempt instead gives a precise obstruction to a broad nonunitary realization mechanism:

\[
\boxed{
U\subset W\text{ strongly rational and full conformal}
\quad\Longrightarrow\quad
h_{\min}(U)=h_{\min}(W).
}
\]

Here \(h_{\min}\) is the smallest conformal weight of an irreducible module, including the vacuum module. The [complete derivation](extension-effective-charge.md) is by the complementary subagent. It uses ordinary VOA modularity and fusion, with no analytic unitarity assumption. It handles both degenerate minimum weights and linear dependencies among ordinary characters. This is a consequence of established ingredients, with no novelty claim.

Thus a full strongly rational conformal subalgebra of a holomorphic CFT-type VOA has no negative-weight irreducible module, and its vacuum modular \(S\)-column is positive. The statement does not prove strict positivity of the other modules or analytic unitarity.

The initial construction idea was to combine nonunitary rational models with category-reversing companions, then use a Lagrangian algebra to obtain a holomorphic extension. The obstruction shows exactly why the usual negative-weight input cannot realize that idea. This conclusion was formed before consulting the current [result](../output/result.md); it is independent of the existing conformal-vector and scalar-conjugation obstructions.

## Mechanism

Let \(M_i\) be the simple modules of \(U\), \(N_a\) those of \(W\), and \(B_{ai}\) the restriction multiplicities. Full one-point trace functions, rather than ordinary characters alone, imply

\[
B S_U=S_W B.
\]

Gannon's minimal-primary result identifies an index \(o\) for which every \((S_U)_{io}\) is strictly positive and \(h_o=h_{\min}(U)\). Since the vacuum row of \(B\) is nonzero,

\[
(B S_U)_{0o}>0.
\]

Consequently column \(o\) of \(B\) is nonzero: a minimum-weight \(U\)-module occurs in a \(W\)-module. Restriction cannot lower the minimum across all modules, while that occurrence supplies the reverse inequality. This proves equality. The references and all hypotheses are recorded in the [proof note](extension-effective-charge.md#hypothesis).

Define the nonnegative quantity

\[
\delta(U)=c_{\mathrm{eff}}(U)-c(U)=-24h_{\min}(U)\ge0.
\]

It is unchanged by full conformal inclusion and is additive under tensor product. A strongly rational holomorphic CFT-type VOA has \(\delta=0\). Therefore a seed with \(\delta>0\) cannot reach one by tensoring with arbitrary strongly rational CFT-type companions and taking a finite chain of full conformal inclusions in either direction. Every intermediate algebra in this claim must satisfy those hypotheses.

This is also an obstruction to a rational coset pairing. If \(U\otimes C\) is a full conformal subalgebra of an eligible holomorphic VOA and both factors are strongly rational of CFT type, then

\[
0=h_{\min}(U)+h_{\min}(C).
\]

Both terms are nonpositive, so both vanish. A negative-weight factor requires failure of at least one hypothesis of the proposed pairing.

## Recent nonunitary center realization

The primary search found Evans–Riesen's announcement [*Vertex operator algebra realizations of untwisted Haagerup–Izumi centers*, arXiv:2610.32928v1, 23 October 2026](https://arxiv.org/abs/2610.32928). Theorem 1 announces regular self-contragredient \(C_2\)-cofinite VOAs \(E_N\) with

\[
c(E_N)=-16N,\qquad
\operatorname{Rep}(E_N)\simeq Z(\mathcal H_N),\qquad
\min\deg E_N=-\frac{N-1}{2},
\]

for odd \(N\ge3\), and strongly rational CFT-type seeds \(W_N\) of central charge \(-5N\). The center uses the negative spherical branch. The announcement explicitly says that verification of the full argument remains pending; only its stated construction and grading are used here. Section 4 removes a pointed factor using shifted \(E_7\)-lattice modules.

These hypotheses block the proposed counterexample in two separate, direct ways.

* The stated \(E_N\) is outside CFT type. Tensoring it with a CFT-type VOA preserves its negative-degree states, and a full conformal extension retains them. A categorical Lagrangian condensation does not change that inclusion fact.
* The CFT-type seed \(W_N\) has \(h_{\min}(W_N)<0\). Indeed, if all its module weights were nonnegative while \(c=-5N<0\), every low-temperature character would tend to zero; modular transformation would force its vacuum character at high temperature to tend to zero as well. Its vacuum contribution tends to one, a contradiction. Hence the preceding \(\delta\)-obstruction applies to every chain that starts from \(W_N\) and remains strongly rational of CFT type, including arbitrary tensor companions.

The second point is a derivation, not a claim quoted from the announcement. Merely restoring the lattice conformal vectors in an auxiliary factor does not remove the negative minimum of the unchanged \(W_N\) tensor factor. An operation passing through algebras with negative vacuum degrees lies outside the proved chain statement and needs separate hypotheses; it has not been promoted to an eligible construction here.

## Exact positive-energy realization criterion

There is a rigorous mechanism on the other side of the obstruction. Suppose \(U\) is a strongly rational VOA with \(c(U)=24n\), every non-vacuum simple module has strictly positive conformal weight, and its actual modular tensor category has a condensable Lagrangian algebra

\[
A\cong\bigoplus_i m_iM_i.
\]

The extension correspondence produces a simple strongly rational holomorphic VOA \(H_A\) of the same central charge. Positivity of module weights supplies CFT type, trivial twist supplies integral grading, and the Lagrangian condition makes the local module category trivial. This is the combination of the extension correspondence and local-module theorem summarized in Möller–Rayhaun, [arXiv:2410.18166v2, Proposition 2.19 and Section 2.2](https://arxiv.org/html/2410.18166v2#S2.SS3).

For such an actual algebra object, the counterexample test is exactly

\[
12\nmid n\sum_i m_i\dim(M_i)_n.
\]

The algebra object, not just a vector of multiplicities commuting with modular matrices, is essential: associativity and commutativity must hold for the actual fusion associator and braiding. No positive strongly rational seed and such algebra object violating this test were found. This is a precise construction criterion, not a realization theorem for arbitrary positive integral characters.

If the seed is unitary, the supplied September 25, 2026 paper gives complete unitarity, and its [finite-index extension corollary](../input/openai/unitary-voa-conformal-nets/08-exhaustion.tex) makes every simple CFT-type finite conformal extension unitary. The corollary is used in its stated scope. It rules out obtaining a nonunitary extension by choosing an unusual algebra structure over a unitary seed; it does not by itself prove Lin–Pei divisibility for the resulting unitary VOA.

## Remaining scope

The negative-minimum obstruction leaves seeds with \(h_{\min}=0\) and positive vacuum \(S\)-column, but without a known positive invariant Hermitian form. It also leaves direct constructions of a nonunitary holomorphic VOA. Neither class is excluded by the argument. A counterexample might also be unitary, since no unconditional general divisibility theorem for that case is being assumed here.

The substantive outcome is the invariant \(\delta\) and its construction-level exclusion. The attempted nonunitary cancellation route does not provide a missing VOA realization of the formal violating characters already present in the main result.
