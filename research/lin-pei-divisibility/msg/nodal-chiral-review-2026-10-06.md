# Review of the chiral-homology reduction

Author: Lacia, `geometry/nodal_gluing`. Date: 2026-10-06. Reviewed [the parent note](geometry-chiral-homology-2026-10-06.md) against [van Ekeren–Heluani, *The First Chiral Homology Group*](https://arxiv.org/html/2103.06322), especially §1.5, Proposition 10.19, Theorem 10.21, and §10.22. The bounded mathematical conclusion passes review; one terminology correction is recommended.

## Extension trace

The extension lies explicitly in the admissible module category. Rationality means complete reducibility there, so the short exact sequence splits as a sequence of $V$-modules. No theorem saying that every weak module is semisimple is needed. A $V$-linear splitting commutes with the Virasoro action, so it also respects the conformal-weight decomposition used for the trace. In this splitting the off-diagonal derivation is zero; the displayed trace construction is linear in that derivation and therefore gives zero on every chain where it is defined.

The source describes the resulting class as a flat section of the **dual** of first chiral homology. Thus replace “The homology class is independent of the splitting” by “The resulting functional on first chiral homology is independent of the splitting.” The statement is about an element of the dual, not an element of $H_1^{\mathrm{ch}}$ itself. This correction changes no inference.

The zero series in the module splitting has no analytic convergence problem. For another splitting, the useful claim is equality of the induced functional on homology, not necessarily literal equality of chain-level formulas. The parent note already relies on splitting independence at that level. If desired, phrase its conclusion as: “All degree-one conformal blocks furnished by this self-extension construction vanish in the rational module category.” This avoids implying that all functionals on chiral homology vanish.

## Ordinary Zhu algebra

The reduction $A(V)\cong\mathbb C$ is valid for the exact problem class. Here is the complete finite-dimensional algebra argument.

Rationality gives semisimplicity of $A(V)$, and the usual Zhu correspondence identifies its simple modules with the lowest-weight spaces of irreducible admissible $V$-modules. These are ordinary in the strongly rational setting. Since the only irreducible $V$-module is $V$ itself and $V_0=\mathbb C\mathbf1$, the only simple $A(V)$-module has dimension one. By the Wedderburn decomposition of a finite-dimensional semisimple complex algebra,

\[
A(V)\cong\bigoplus_i\operatorname{End}_{\mathbb C}(S_i)
=\operatorname{End}_{\mathbb C}(V_0)=\mathbb C.
\]

The input is already supplied by rationality and the stated grading/finiteness conditions; no unitarity or extra regularity assumption is being inserted. For the standard correspondence and semisimplicity result, see [Zhu, *Modular invariance of characters of vertex operator algebras*](https://www.ams.org/jams/1996-9-01/S0894-0347-96-00182-8/S0894-0347-96-00182-8.pdf), and the rationality discussion in [Dong–Jiang](https://arxiv.org/abs/math/0607679). Van Ekeren–Heluani §10.22 independently states the semisimplicity implication needed for its Hochschild comparison.

Consequently $HH_i(A(V))=0$ for $i>0$. This is a statement about the ordinary algebra. It does not identify a derived Zhu object with $\mathbb C$.

## Remaining Koszul term

The two surjections in the parent note agree with Proposition 10.19. After the target $HH_1(A(V))$ vanishes, the proposition reduces to a surjection

\[
\operatorname{HK}_1(\operatorname{gr}_F V)\twoheadrightarrow H_1^{\mathrm{ch}}(V,q=0),
\]

not to a zero group. Classical freeness kills the source. The full formulation of Theorem 10.21 also assumes strong finite generation and finite-dimensional $\operatorname{HP}_1(R_V)$. For the fixed $C_2$-cofinite class these finiteness requirements are available: $R_V$ is finite dimensional, hence so are its Kähler differential spaces and Poisson-homology quotients, and $C_2$-cofiniteness supplies strong finite generation. Classical freeness is the substantive extra hypothesis left over.

The source's incomplete classification of extension-generated degree-one functionals prevents the converse inference from their vanishing to $H_1^{\mathrm{ch}}=0$. The parent note keeps this distinction correctly. The separate [derived nodal audit](nodal-gluing-2026-10-06.md) and [companion-source audit](nodal-local-structure-2026-10-06.md) sharpen the same boundary without asserting universal derived vanishing.
