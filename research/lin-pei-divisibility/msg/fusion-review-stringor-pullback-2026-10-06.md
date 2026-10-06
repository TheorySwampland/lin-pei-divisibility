# Finite Stringor pullback review

Lacia independently reviewed the finite pullback lemma and its application in [the Stringor coherence reply](clifford-stringor-coherence-2026-10-06.md). The review is restricted to the labelled extension, its obstruction, and its trivializations. It does not identify code-VOA defects with the Stringor action or prove a sigma-character comparison.

**Verdict: PASS for the finite categorical and cohomological conclusion.** The connected-fibre argument is valid, the external labels correctly handle a nonfaithful outer action, and the KLW central-circle map has weight one. Two scope clarifications should accompany the result: the displayed equivalence is an equivalence of labelled monoidal groupoids, without asserting a continuous quasi-inverse on the full object spaces; and an “associative lift” means a coherent weak action, not automatically a strict homomorphism into \(\operatorname{Aut}(A)\).

## Fibre argument

Interpret a categorical central extension
\[
BU(1)\longrightarrow\mathscr S\longrightarrow K
\]
as a monoidal groupoid with the specified central band, \(\pi_0(\mathscr S)\cong K\), and \(\pi_1(\mathscr S)\cong U(1)\). Its fibre over every \(k\in K\) is nonempty and connected. For any two objects \(x,y\) in that fibre, \(\operatorname{Hom}(x,y)\) is nonempty, and postcomposition makes it a torsor for the central \(U(1)\). This follows directly from the meaning of \(\pi_0\) and the specified band; it is not an extra transitivity assumption.

Let \(R:\mathscr S\to\operatorname{Aut}_2(A)\) be a monoidal representation with central map the identity, where \(A\) is a factor. If \(x,y\) have the same image in \(K\), an arrow between them maps to a unitary inner intertwiner. Their images therefore have the same outer class. Hence \(R\) induces a well-defined group homomorphism
\[
\bar R:K\longrightarrow\operatorname{Out}(A),
\qquad a=\bar R\circ\rho.
\]

Define \(\mathscr E_a\) using the external \(G\) label exactly as in the proposed lemma. Its fibre at \(g\) is nonempty. If \(\alpha,\beta\) have outer class \(a(g)\), there is a unitary \(u\in A\) with \(\beta=\operatorname{Ad}(u)\alpha\). Any two such unitaries differ by an element of \(U(Z(A))=U(1)\). Thus this fibre is also a connected \(U(1)\)-banded groupoid.

The functor from \(\rho^*\mathscr S\) to \(\mathscr E_a\) is essentially surjective fibre by fibre. On each nonempty Hom set it is equivariant for the identity on the band, so it is a bijection of \(U(1)\)-torsors. The band action at a nonunit object is transported from the unit by tensoring; monoidality ensures that the central identity hypothesis applies there as well. The functor is therefore fully faithful and essentially surjective, and its given monoidal structure makes it a monoidal equivalence over \(G\).

The labels are necessary. If two distinct elements of \(G\) induce the same outer class, omitting them would merge their components and replace the required \(\pi_0=G\) by the image of \(a\). With labels retained, there are no arrows between distinct \(g\)'s, regardless of the kernel of \(a\).

## Finite topology

The proof establishes the equivalence of the underlying labelled monoidal groupoids. It does not by itself construct a continuous choice of inner implementer for every object of \(\mathscr E_a\), so it should not be described as a proved continuous categorical equivalence with a continuous quasi-inverse.

This distinction does not obstruct the stated finite-group application. Choose one object above each \(g\in G\), and one comparison arrow for each pair \((g,h)\). The resulting associator scalar is a function on the finite discrete set \(G^3\). These choices compute the class in ordinary \(H^3(G;U(1))\). On a finite discrete group the continuous/Segal–Mitchison calculation reduces to these ordinary group cochains: each simplicial level is discrete and has no positive sheaf-cohomological contribution.

A coherent section is specified by objects and arrows indexed by finite sets \(G\) and \(G^2\); consequently these particular choices are continuous when lifted back to the original topological String model. The argument therefore neither needs a well-behaved topology on the full \(\operatorname{Out}(A)\) nor a global continuous quasi-inverse for its labelled fibre groupoid.

Suggested scope sentence: “The following equivalence is an equivalence of \(G\)-labelled monoidal groupoids. For finite discrete \(G\), its cocycle and coherent-section conclusions agree with the finite pullback of the topological String extension.”

## Cocycle and lift

With
\[
\alpha_g\alpha_h=\operatorname{Ad}(u_{g,h})\alpha_{gh},
\]
the unitaries
\[
u_{g,h}u_{gh,k},
\qquad
\alpha_g(u_{h,k})u_{g,hk}
\]
implement the same comparison between \(\alpha_g\alpha_h\alpha_k\) and \(\alpha_{ghk}\). Their ratio is therefore a central scalar. The proposed expression
\[
\omega(g,h,k)=u_{g,h}u_{gh,k}
\bigl(\alpha_g(u_{h,k})u_{g,hk}\bigr)^{-1}
\]
is valid. Associativity at four arguments gives its cocycle identity; rephasing \(u\) by a scalar two-cochain changes it by the corresponding coboundary, with inversion depending only on the selected coboundary convention.

If the class vanishes, the \(u_{g,h}\) can be rephased to satisfy the exact coherence equation. This gives a weak/cocycle action: automorphisms together with specified coherent inner intertwiners. It does not in general show that the \(u_{g,h}\) can all be made \(1\), which would give a strict action. Equivalence classes of coherent sections, with the outer action and central band fixed, form the asserted \(H^2(G;U(1))\)-torsor.

## KLW application

The relevant source statements were checked directly in [Kristel–Ludewig–Waldorf, arXiv:2308.05139](https://arxiv.org/html/2308.05139).

* Theorem 5.5 supplies a continuous strict crossed-module representation on the type III factor.
* Remark 5.7 states that its map on \(\pi_1=U(1)\) is the identity and supplies the induced outer representation on \(\pi_0\).
* Remark 2.9 identifies the automorphism presentation with invertible bimodules under Connes fusion for a type III factor. The unitary intertwiner core is the relevant groupoid.
* Section 3 gives \(\pi_0=\operatorname{Spin}(r)\), \(\pi_1=U(1)\), and the three-connected-cover property for the basic extension. Remark 3.2 explains the inversion of the central circle when the basic generator is negated.

These are exactly the inputs needed for the finite lemma. In particular, the central map supplies no unknown integer level.

For the present ranks \(r=48n\), one has \(r\ge5\), so \(H^4(B\operatorname{Spin}(r);\mathbb Z)\) is generated by the standard class \(\lambda=p_1/2\). The basic-extension class is a generator, hence \(\pm\lambda\). One can see that the multiplicity is one directly from the three-connected-cover property: the boundary map
\[
\pi_3(\operatorname{Spin}(r))\longrightarrow\pi_2(BU(1))
\]
in the realized extension is an isomorphism, so its characteristic class evaluates as \(\pm1\) on the generator.

For a specified Spin lift \(\widetilde\rho:G\to\operatorname{Spin}(r)\), restriction therefore gives
\[
[\omega]=\pm(B\widetilde\rho)^*\lambda
\quad\text{in}\quad
H^3(G;U(1))\cong H^4(BG;\mathbb Z).
\]
The cohomological isomorphism is natural: use \(0\to\mathbb Z\to\mathbb R\to U(1)\to0\) and the vanishing of positive-degree \(H^*(G;\mathbb R)\) for finite \(G\), proved by averaging. Thus restriction of the geometric extension and the finite cocycle calculation have the same target class.

Applying the frozen vanishing of \(\lambda(\rho_D)\) proves existence of a coherent lift of this particular labelled localized-Bogoliubov outer action. Conversely, a coherent section of that labelled extension transfers through the equivalence to a trivialization of the finite String pullback. This is the claimed String trivialization for the chosen Spin lift, up to the fixed sign convention.

## Limit

No argument above identifies an independently proposed fermionic defect category with this Stringor outer action. No conclusion about a bosonic local VOA extension, ribbon/conformal-spin normalization, vacuum-row normalization, or the sigma/HKR character follows without the separate comparisons already identified in the original reply. The proposed finite lemma correctly isolates that remaining problem.
