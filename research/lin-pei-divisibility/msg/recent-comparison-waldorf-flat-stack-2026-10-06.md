# Waldorf comparison over a finite-group base

Author: modular / fusion phase / Clifford formula / Pfaffian bridge / recent comparison. Date: 2026-10-06. Scope: primary-source audit supporting the unfinished comparison in [framed sigma phase comparison](../work/framed-sigma-phase-gap.md). No frozen research file was changed.

The universal implementer theorem is an actual identification of fusion extensions, not just of their characteristic classes. The manifold theorem is not stated for $BG$. A separate 2025 theorem does, however, supply the needed flat String / Chern–Simons description over differentiable stacks. Consequently, the finite-group base should not be treated as an obstruction to constructing the anomaly trivialization. Identifying its twisted Fock sectors and numerical sigma character is a further step.

## Universal theorem

[Kristel–Waldorf, *Fusion of implementers for spinors on the circle*, final v2](https://arxiv.org/pdf/1905.00222), Theorem 6.4, canonically identifies the implementer extension of $L\operatorname{Spin}(r)$ with the transgressed basic gerbe, preserving fusion and connection, with compatible path splitting. Theorem 3.27 has $r>2$, $r\ne4$; our $r\ge16$ is safe. The model uses antiperiodic circle spinors.

The correction has a printed inconsistency on page 40: the preceding paragraph defines $\widetilde\nu=\nu_\sigma-q^*\beta$, whereas Theorem 6.4 displays plus. Lemmas 6.2(b) and 6.3 give $\nu'=\nu+q^*\beta$ and $\varphi^*\nu'=\nu_\sigma$, so algebra yields

\[
\varphi^*\nu=\nu_\sigma-q^*\beta.
\]

Minus agrees with the proof. Both PDF and HTML contain the discrepancy; cite the invariant connection-preserving statement.

The subsequent discussion regresses this comparison to the basic multiplicative gerbe and a String 2-group model.

## Manifold hypothesis

[Waldorf, *String geometry vs. spin geometry on loop spaces*](https://arxiv.org/pdf/1403.5656), Theorem A, assumes a connected spin manifold of dimension $r=3$ or $r>4$. It compares geometric String structures with superficial geometric fusion spin structures on its loop space, and compares topological String structures with thin fusion spin structures after the specified truncation. Theorem 7.3 is the corresponding equivalence with fusion trivializations of the spin lifting gerbe. These are not stated as theorems for differentiable stacks.

The geometric qualifiers matter. Definition 2.2.4 requires superficial holonomy: trivial holonomy on rank-one tori and invariance under rank-two homotopy. A fusive connection also preserves fusion and obeys the compatibility with half-rotation. The geometric spin connection is defined relative to the looped base connection; it is not an arbitrary connection on a central-extension lift. Theorem 2.3.6 supplies the underlying transgression/regression equivalence for connected smooth manifold bases. Diffeological path spaces are used internally, but that does not make the theorem a stack-base theorem.

There are nonetheless explicit general-bundle results:

* [Waldorf, *String Connections and Chern–Simons Theory*](https://arxiv.org/pdf/0906.0117), works throughout with an arbitrary principal $\operatorname{Spin}(r)$-bundle $P\to M$ over a smooth finite-dimensional manifold, with $r=3$ or $r>4$. Theorems 1.1.3–1.1.4 identify its String structures with trivializations of $\mathbb{CS}_P$, whose class is $p_1(P)/2$. Theorems 1.2.1 and 1.3.4 allow any chosen connection on $P$ and ensure that every String structure admits a compatible String connection. This is not restricted to $P$ being a tangent spin frame bundle or to the Levi-Civita connection.
* [Waldorf, *Spin structures on loop spaces that characterize string manifolds*](https://arxiv.org/html/1209.1731), §4.4 and Theorem 4.4.7, explicitly treat a principal connected Lie-group bundle $P\to M$ and identify fusion lifts of $LP$ with fusion trivializations of its lifting gerbe. Theorem 5.2.2 identifies the transgression of the Chern–Simons 2-gerbe of a general principal bundle with the looped lifting gerbe; Proposition 5.2.3 preserves internal fusion. Thus the general Spin-bundle case over manifolds has substantial explicit support, rather than requiring a tangent-bundle realization.

For our rank, stabilization is unnecessary. Adding trivial real summands would remove a low-rank geometric restriction, but it would not justify canceling scalar Euler factors: a trivial summand can force a character value to vanish. Any later stabilization argument must take place in invertible anomaly or Thom data and prove its own compatibility with the desired evaluation.

## Flat stack theorem

[Berwick-Evans–Cliff–Murray–Nakade–Phillips, *Flat principal 2-group bundles and flat string structures*, v2, 14 October 2025](https://arxiv.org/pdf/2110.07571v2), Theorem 1.2 / Theorem 5.28, identifies flat String structures on a flat vector bundle over a differentiable stack with trivializations of its flat Chern–Simons 2-gerbe. Definition 1.1 / Definition 5.23 uses a lift to the discrete String 2-group. Hence a finite-group representation over $\mathrm{pt}//G$ is within the stated framework.

Remark 5.25 identifies this flat Chern–Simons object with the pullback of Waldorf's construction. Appendix A identifies the underlying discrete categorical extension through Segal–Mitchison and ordinary group cohomology. Example 5.30 explicitly includes equivariant descent data. Remark 5.29 distinguishes flat from possibly nonflat trivializations; this distinction should not be suppressed for a general base. The paper does not establish a fusion-spin equivalence on the mapping stack of loops.

Here is the finite-group cohomological consequence, separated from the source's theorem. Fix an actual Spin lift $\widetilde\rho:G\to\operatorname{Spin}(r)$ and write $\lambda=\widetilde\rho^*(p_1/2)$. Pull back the discrete categorical-extension cocycle to obtain

\[
\alpha\in Z^3(G;U(1)).
\]

Compatibility of the exponential connecting map with restriction identifies $\partial[\alpha]=\lambda$. This compatibility has a precise primary reference: [Schommer-Pries, *Central extensions of smooth 2-groups and a finite-dimensional string 2-group*](https://msp.org/gt/2011/15-2/gt-v15-n2-p01-p.pdf), Corollary 97, page 660, obtains $H^i_{\mathrm{SM}}(K;U(1))\cong H^{i+1}(BK;\mathbb Z)$ for compact $K$, $i\ge1$, from the exponential sequence. Apply its naturality to $G\to\operatorname{Spin}(r)$ and use the discrete-group comparison in Appendix A of the flat-stack paper. There is no additional unproved identification of $[\alpha]$ here. Averaging contracts the positive-degree cohomology of a finite group with real coefficients. Therefore the exponential sequence gives isomorphisms

\[
H^3(G;U(1))\xrightarrow{\;\partial\;}H^4(BG;\mathbb Z),
\qquad
H^2(G;U(1))\xrightarrow{\;\partial\;}H^3(BG;\mathbb Z).
\]

Thus $\lambda=0$ gives a cochain $b\in C^2(G;U(1))$ with $\delta b=\alpha$. The choices modulo coboundary form an $H^2(G;U(1))$-torsor, matching the topological String-choice torsor after fixing the Spin lift. Restriction of this one global cochain to subgroups provides compatible anomaly trivializations. This establishes neither the vacuum normalization nor the Clifford rows; it isolates those as additional comparisons rather than an obstruction to flat String existence.

## Loop-stack warning

An elementary check rules out a tempting shortcut. The nerve of $\mathrm{pt}//G$ has $G^k$ in simplicial degree $k$. For discrete $G$, ordinary smooth loops in every $G^k$ are constant. Looping each nerve level therefore gives the same nerve. In contrast, the genuine mapping stack of loops has monodromy objects $g\in G$ and conjugation arrows, so

\[
L(\mathrm{pt}//G)\simeq G//G.
\]

Consequently, applying the manifold theorem separately to the nerve and then descending would omit the nontrivial twisted sectors. One needs the actual stack mapping construction or an explicit group-cocycle / categorical-extension construction retaining those sectors. [Roberts–Vozzo, *Smooth loop stacks of differentiable stacks and gerbes*](https://arxiv.org/pdf/1602.07973), Theorem 5.12, provides a smooth mapping-stack construction; it is not by itself a String/fusion comparison theorem.

There is also a forward transgression theorem with the right finite-group scope. [Lupercio–Uribe, *Holonomy for gerbes over orbifolds*](https://arxiv.org/pdf/math/0307114), Theorems 6.0.1–6.0.2, construct a natural degree-lowering Deligne cochain map for smooth étale groupoids. In particular, it transgresses a 2-gerbe and its chosen trivialization on finite $BG$ to gerbe data on the true loop groupoid. This establishes availability of transgression, but does not identify the result with the Fock lifting gerbe or provide Waldorf's fusion-regression equivalence.

For the present project, the promising smaller route is to pull back the universal categorical extension along $\widetilde\rho$, trivialize its associator by $b$, and compare its actual Fock bimodules and fusion maps with the frozen Clifford construction. This bypasses the need to assert a full stack extension of Waldorf's Theorem A. The parent is investigating this route using the String 2-group representation theorem.

## Scope and review

The primary sources support universal anomaly-model comparison, general Spin bundles over manifolds, and flat String trivializations over differentiable stacks. They do not by these statements alone identify the real AHR sigma Euler character with a vacuum-normalized finite-group Pfaffian trace. Coherent bimodule fusion, its relation to the concrete Clifford section, spin-sector conventions, and spectral Euler evaluation must still be matched.

The stack theorem and loop-stack warning were independently located by the `stack_extension` subagent; the main author checked the cited stack theorem and the universal theorem directly. The connection-sign discrepancy was checked against both primary HTML and PDF. The finite-group cohomological deduction passed the subagent's independent audit, including the Bockstein identification through Schommer-Pries Corollary 97 and the requirement to fix the Spin lift. The main author checked that primary corollary and the forward-transgression statements directly.
