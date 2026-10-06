# Fermion-net comparison audit

Date: 2026-10-06. Scope: whether a primary source identifies the localized Bogoliubov String representation of Kristel–Ludewig–Waldorf with free-fermion conformal-net defects, including scalar intertwiners, fusion, and parity.

**Result:** the audited sources do not supply that comparison theorem. The Douglas–Henriques draft announces the relevant fermionic String model but omits its crucial proof. KLW proves the local-algebra representation and fixes its central scalar action, without identifying it with defect sectors. This is a precise remaining comparison problem, rather than evidence of a contradiction between the constructions.

## Draft status

The [author’s TringWP.pdf](http://andreghenriques.com/PDF/TringWP.pdf) and [the Tring.pdf mirror](https://ncatlab.org/nlab/files/Tring.pdf) are byte-identical, 22-page PDFs, with SHA256 `e2e64a396ccdd9b720dec6f0943b8514bf1890236684f830335e8150538fff35`. The author HTTP download was retrieved directly after browser fetching failed.

In the printed pagination:

* Proposition 2.2, pp. 5–6, defers the essential boundary-map surjectivity to §4.4.
* Theorem 2.3, p. 6, deduces that the realization of the fermionic 2-group is the 3-connected cover of \(O(n)\), for \(n\geq5\).
* Page 22 has placeholders in §§4.2–4.3 and an empty §4.4. The proposed proof is therefore absent in both files.
* Proposition 4.1, pp. 20–21, also has an unfinished modular-conjugation argument; Remark 4.2 cites Wassermann for even rank.
* Remark 4.3, p. 21, describes the pointwise path-group action on the local fermion algebra. [Draft](https://ncatlab.org/nlab/files/Tring.pdf)

## Published overview

Douglas–Henriques, [*Topological modular forms and conformal nets*, §5](https://arxiv.org/html/1103.4187), describes a string structure on \(V\) using an invertible \(\mathrm{Fer}(V)\)-\(\mathrm{Fer}(n)\) defect. The kernel of its automorphism 2-group over \(SO(V)\) is the groupoid of graded complex lines, with homotopy type \(\mathbb Z/2\times BS^1\). The boundary is asserted to be an isomorphism in rank at least five, with the proof assigned to *Geometric string structures*. Section 4 explicitly requires graded nets.

Thus the published overview records the intended theorem but does not repair the missing draft calculation, specify its comparison with KLW, or identify finite-group twisted-sector intertwiners.

## Proven KLW statement

In [KLW, *A representation of the string 2-group*](https://arxiv.org/html/2308.05139):

* Remark 4.3 identifies the local Clifford completions \(I\mapsto A_I\) as a conformal net.
* Lemma 5.4 puts interval-supported loop implementers in \(\mathrm U(A)\); its proof uses evenness and twisted duality.
* Theorem 5.5 constructs the strict continuous representation \(\mathscr R:\mathscr{String}(d)\to\mathscr U(A)\), where \(A\) is the local von Neumann factor.
* Remark 5.7 proves \(\pi_1\mathscr R=\mathrm{id}_{\mathrm U(1)}\).

The target here is the automorphism 2-group of one algebra. No theorem identifies this map with the Douglas–Henriques defect construction; the searchable article has no occurrence of “defect”. Its central scalar identity is established, but transporting that identity to a particular defect-sector model requires a comparison functor.

## Mathematical consequence

The following is an inference about what a successful comparison must preserve, not an additional cited theorem.

For a graded line, multiplication by \(z\in\mathrm U(1)\) preserves degree. In particular, the morphism \(-\mathrm{id}_{\mathbb C[0]}\) is different from the object \(\mathbb C[1]\). Complex bilinearity gives

\[
(z\,u)\boxtimes(w\,v)=zw\,(u\boxtimes v).
\]

Consequently, a complex-linear monoidal comparison would carry an associator coboundary to the same scalar rephasing, provided it sends the central circle by \(z\mapsto z\) and respects the chosen even intertwiner spaces. This explains exactly why a comparison only of geometric realizations is insufficient for the requested scalar normalization and parity statement.

The construction suggested by the local formulas would first identify path Bogoliubov automorphisms on CAR generators, then extend them to the relevant defect sectors, prove natural compatibility with Connes fusion and its associator, and check the central-circle and grading maps. Equality on CAR generators addresses the first step only. Neither shared Fock-space origins nor an abstract String homotopy type establishes the remaining steps.

For the phase-gap argument, the safe reusable input from this audit is KLW’s even localized implementer representation with central weight one. The defect interpretation remains unverified by these sources. The DH announcement may guide an independent proof, but should not be cited as an available proof of the exact KLW-to-defect bridge.
