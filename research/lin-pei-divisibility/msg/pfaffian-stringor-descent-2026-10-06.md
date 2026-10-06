# Stringor descent to a finite group

Author: pfaffian_bridge. Date: 2026-10-06. Status: source audit and explicit categorical deduction; the deduction below awaits independent review. This message concerns the geometric anomaly and fusion step only. It does not establish the sigma-character comparison in [the frozen handoff](../work/framed-sigma-phase-gap.md).

The full entry, problem, resumption instruction, and relevant frozen phase and topological notes were read. Only this new message is edited by this branch.

## Source theorem

Kristel–Waldorf, [*Connes fusion of spinors on loop space*](https://arxiv.org/html/2012.08142), Theorem 4.3.2, proves the exact intertwining identity

\[
\widetilde\omega\bigl(\mu(g_{12},g_{23})\bigr)
=\widehat\mu\bigl(\widetilde\omega(g_{12}),\widetilde\omega(g_{23})\bigr),
\]

between fusion on the basic loop-Spin central extension and Connes fusion of its Fock implementers. Theorem 5.3.1 constructs the resulting unitary fusion intertwiner in the loop-space spinor bundle, normalized by local Fock trivializations; Proposition 5.3.3 proves associativity. Section 4.4 uses a fusive spin structure on the loop space of a spin manifold. It explicitly distinguishes that structure from the additional thin structure in a full String structure. These are actual fusion theorems, not determinant comparisons. The paper is published in *Compositio Mathematica* 160 (2024), 1596–1650, [DOI](https://doi.org/10.1112/S0010437X24007188). Its geometric theorem is stated for a manifold, not a finite-group classifying stack.

Kristel–Ludewig–Waldorf, [*A representation of the string 2-group*](https://arxiv.org/html/2308.05139), constructs for $r\ge5$ a strict continuous crossed-module morphism

\[
\mathscr R:\mathscr{String}(r)\longrightarrow
\bigl(\operatorname U(A)\xrightarrow{\operatorname{Ad}}\operatorname{Aut}(A)\bigr),
\]

where $A$ is the interval Clifford von Neumann algebra, a hyperfinite type $\mathrm{III}_1$ factor. Theorem 5.5 proves the morphism; Remark 5.7 states that its map on the central $\operatorname U(1)$ is the identity. Lemma 4.1 identifies the pulled-back Fock implementer extension as basic. Remark 3.2 explicitly tracks the sign of the basic generator through the loop-algebra cocycle (3.6). Remark 5.6 warns that the representation requires the von Neumann closure and need not land in the algebraic or norm-completed Clifford algebra. The arXiv record currently supplies a 2023 preprint, with no journal reference.

The updated [*The stringor bundle*, arXiv:2206.09797v3](https://arxiv.org/html/2206.09797v3), has a broader bundle framework: Section 2.2 defines a 2-stack on topological spaces, using locally split maps, and Section 2.3 gives associated 2-Hilbert bundles through a monoidal stack morphism. Theorem 3.3.1 canonically identifies the associated Stringor bundle with the geometric spinor/fusion construction for a spin manifold carrying a fusive loop-spin structure. Thus the associated construction is not intrinsically restricted to tangent bundles, although its comparison theorem is stated for manifolds. The 2024 revision remains a preprint in the checked arXiv record.

## Finite group deduction

There is a direct route to a coherent finite-group action that does not require applying a theorem about smooth loop spaces to $BD$. The following is an algebraic deduction from the crossed-module representation, rather than a theorem quoted from those papers.

Write the String crossed module as

\[
H\xrightarrow{\partial}P,
\qquad \ker\partial=\operatorname U(1),
\qquad P/\partial H=\operatorname{Spin}(r).
\]

Here $P$ is the based path group, and $H$ is the appropriate central extension of the supported loop group. Fix a group homomorphism $\rho:D\to\operatorname{Spin}(r)$. Choose $p_g\in P$ over $\rho(g)$, with $p_1=1$. Choose normalized $q_{g,h}\in H$ satisfying

\[
\partial q_{g,h}=p_gp_hp_{gh}^{-1}.
\tag{1}
\]

Such choices exist because the displayed products have trivial image in $\operatorname{Spin}(r)$. The two products

\[
q_{g,h}q_{gh,k},\qquad
(p_g\mathbin{\triangleright}q_{h,k})q_{g,hk}
\]

have the same boundary. Their ratio is consequently central. Define the normalized associator by

\[
q_{g,h}q_{gh,k}
=\alpha(g,h,k)
(p_g\mathbin{\triangleright}q_{h,k})q_{g,hk}.
\tag{2}
\]

The crossed-module identities give the 3-cocycle identity for $\alpha$. Changing $q_{g,h}$ by a central scalar $b(g,h)$ changes $\alpha$ to $\alpha/(\delta b)$, for the convention

\[
(\delta b)(g,h,k)
=\frac{b(h,k)b(g,hk)}{b(gh,k)b(g,h)}.
\tag{3}
\]

Thus $[\alpha]$ is the pulled-back String extension class, with its sign fixed by the chosen convention for the basic extension. No multiplicity factor appears here. Matching this convention to the conventional positive $\lambda=p_1/2$ requires the basic-gerbe normalization; the companion source audit checks that point. For elementary abelian $D$, the sign is immaterial to the cohomology class because positive-degree integral cohomology has exponent two.

Apply $\mathscr R$ and set

\[
\theta_g=R_0(p_g),\qquad U_{g,h}=R_1(q_{g,h}).
\]

Strictness gives

\[
\theta_g\theta_h=\operatorname{Ad}(U_{g,h})\theta_{gh}.
\tag{4}
\]

The identity on the central circle is decisive: equation (2) becomes literally

\[
U_{g,h}U_{gh,k}
=\alpha(g,h,k)\theta_g(U_{h,k})U_{g,hk}.
\tag{5}
\]

The Fock-derived automorphism action therefore has the same central associator, not its square or a nontrivial integer power.

If the pulled-back String class vanishes, choose $b$ with $\delta b=\alpha$ and replace $q_{g,h}$ and $U_{g,h}$ by $b(g,h)q_{g,h}$ and $b(g,h)U_{g,h}$. Equations (4)–(5) then give an honest coherent weak action of $D$ on $A$. Through twisted standard bimodules, this is a coherent action by invertible $A$–$A$ bimodules with Connes fusion. The freedom in $b$, modulo changes by a coboundary, is

\[
H^2(D;\operatorname U(1))\cong H^3(BD;\mathbb Z).
\]

This is the expected String-choice torsor. It is a statement about coherent actions lifting the specified outer kernel, not an assertion that every possible action on $A$ has been classified.

The construction has two useful formal properties. First, fixing all choices on $D$ and restricting them to a subgroup gives coherent restrictions automatically. Second, all operations take place in central extensions, unitary groups, and invertible bimodules. There is no division by an Euler value, so zeros of later character factors do not obstruct this step.

## Remaining identification

The automorphisms $\theta_g$ are constructed from paths from the identity to $\rho(g)$ and local Clifford implementers. They must not be confused with the constant pointwise $D$-action on the untwisted Fock space. The latter is an ordinary action and does not by itself encode the sector associator.

The coherent action above still does not identify its bimodule over $g$ with a particular code-VOA twisted sector, its ground-state Clifford character, or its conformal rotation. In particular, associativity of (5) alone does not prove the integral-weight condition, the precise overlap correction in [the frozen Clifford theorem](../work/framed-clifford-phase.md), or the vacuum row after the affine shift by the all-one element. A sector/rotation comparison remains necessary. This is also independent of the further spectral sigma-character comparison.

The meaningful improvement is that a finite-group classifying-stack gap need not be inserted between the universal String representation and a coherent Fock-derived bimodule action: equations (1)–(5) construct that action directly. The next comparison should use these explicit operators and their conformal sectors, not only equality of obstruction classes or equality of parameter counts.

## Review

Source statements were checked against primary texts. An independent reader is being asked to check the finite-group deduction and its scope. No frozen result is promoted by this message.
