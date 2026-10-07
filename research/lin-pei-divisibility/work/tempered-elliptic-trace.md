# Tempered elliptic trace

Status: bounded proof and primary-source record; whole-file author readback PASS and the research lead's sole independent whole-proof review PASS. Proof frozen. This note establishes the available all-pair transfer and locates the remaining sigma-orientation input. It does not identify an actual magnetic VOA character with a tempered class.

## Integral transfer

Let \(\mathcal E\to\mathcal M_{\mathrm{Ell}}^{\mathrm{or}}\) be the universal oriented spectral elliptic curve. Retain its **full** torsion \(\mathcal E[\mathbf P^\infty]\), including every prime. Write \(\mathbb T\) for its tempered global spectrum and \(\mathbb T^{\mathbf BH}\) for its value on the finite-group orbispace \(\mathbf BH\). The bold classifying-space notation distinguishes this value from ordinary Borel cohomology.

[Balderrama–Davies–Linskens, Theorem 5.1.2 and Example 5.1.7](https://arxiv.org/html/2603.17853v1#S5.SS1) construct

\[
\mathbb T=\Gamma\underline{\mathcal O}_{\mathcal E[\mathbf P^\infty]}
\in\operatorname{CAlg}(\operatorname{Sp}^{\mathrm{gl}}_\pi),
\qquad \mathbb T^{\mathbf B1}\simeq\mathrm{TMF}.
\tag{1}
\]

This is a \(\pi\)-ambidextrous global spectrum. In particular every finite group \(H\), including a nonabelian one, has an integral, \(\mathrm{TMF}\)-linear transfer

\[
\tau_H:\mathbb T^{\mathbf BH}\longrightarrow\mathrm{TMF}.
\tag{2}
\]

The sheaf construction and its transfer descend over the elliptic moduli stack: see Theorem 5.1.2's limit-preserving assertion, §5.2, and Example 5.3.7. Proposition 5.3.3 gives base change for the cohomology of finite \(H\)-orbispaces; Theorem 5.3.10 gives the homological version. Example 5.1.8 makes the global Tate \(q\)-expansion compatible with these transfers. These are maps of spectra preserving integer degree, not assertions about an unconstructed String orientation. The underlying spectrum in (1) can be localized at two or at \(K(2)\); the elliptic coefficient construction still retains the full torsion group.

## Character formula

The normalization of (2) follows directly from [Lurie, *Elliptic Cohomology III*, Example 3.4.5, Theorem 4.3.2, Corollary 4.3.4, and §7.4](https://www.math.ias.edu/~lurie/papers/Elliptic-III-Tempered.pdf). Work first over an affine oriented elliptic coefficient ring \(A\), and pass to a rational splitting algebra where the full torsion is identified with \(\Lambda=(\mathbb Q/\mathbb Z)^2\). This passage computes a trace already defined integrally. The character equivalence identifies the relevant loop orbispace as

\[
L^\Lambda(\mathbf BH)
\simeq\operatorname{Hom}_{\mathrm{cts}}(\widehat{\mathbb Z}^{\,2},H)//H
\simeq\coprod_{[(g,h)],\ gh=hg}\mathbf B C_H(g,h).
\tag{3}
\]

Indeed a continuous map from \(\widehat{\mathbb Z}^{\,2}\) is precisely a commuting pair of finite-order elements. Its automorphisms under conjugation are the common centralizer. After the full rational splitting the remaining divisible group is zero, whose tempered theory is ordinary rational cohomology by Variant 4.2.6. Remark 7.4.9 intertwines transfers with the character equivalence; Proposition 7.4.12 gives the rational transfer of \(BK\to *\) as multiplication by its mass \(1/|K|\). Therefore, for a class \(x\) of any fixed integer degree,

\[
\operatorname{ch}(\tau_Hx)
=\sum_{[(g,h)],\ gh=hg}
\frac{\operatorname{ch}_{g,h}(x)}{|C_H(g,h)|}
=\frac1{|H|}\sum_{gh=hg}\operatorname{ch}_{g,h}(x).
\tag{4}
\]

The second equality is orbit–stabilizer. All commuting pairs occur, including odd and mixed orders. Remark 7.4.8 supplies coefficient-change compatibility. Thus the normalization is exactly the full orbifold normalization once the appropriate class and its actual sector characters have been supplied. This does not alter the Borel calculation in [mixed-order-sigma-trace-boundary.md](mixed-order-sigma-trace-boundary.md): the domain of (2) is a different theory.

## Centralizer decomposition

There is also a useful integral local form of (3). Let \(A\) be a complex-periodic \(K(2)\)-local coefficient ring of a supersingular elliptic deformation at two. Work over a splitting of its odd torsion, for example with a chosen odd Tate basis over a strictly henselian coefficient ring. Its oriented full torsion then has the form

\[
\mathcal E[\mathbf P^\infty]
\simeq\mathbf G_A^{\mathcal Q}\oplus\Lambda_{\mathrm{odd}},
\qquad
\Lambda_{\mathrm{odd}}
=\bigoplus_{\ell\ne2}(\mathbb Q_\ell/\mathbb Z_\ell)^2.
\tag{5}
\]

Here \(\mathbf G_A^{\mathcal Q}\) is the Quillen two-divisible group determined by the formal group of \(A\). For a fixed finite \(H\), only torsion dividing its exponent is needed; a finite étale splitting of that odd torsion suffices for the following decomposition. In particular no inversion of two is involved.

Apply the character equivalence with \(\Lambda_{\mathrm{odd}}\). The maps from its Pontryagin dual are exactly the commuting odd-order pairs in \(H\). Lurie's Theorem 4.2.5 identifies Quillen-tempered cohomology with Borel cohomology for **every** orbispace when \(A\) is \(K(2)\)-local. Consequently, after the stated splitting,

\[
A_{\mathcal E[\mathbf P^\infty]}^{\mathbf BH}
\simeq
\prod_{[(a,b)]\,\mathrm{odd},\ ab=ba}A^{BC_H(a,b)}.
\tag{6}
\]

This is an equivalence of \(\mathbf E_\infty\) \(A\)-algebras, valid for arbitrary finite \(H\). It is a product indexed by conjugacy classes, rather than by raw pairs. Transfer compatibility identifies (2) over this splitting with

\[
\tau_H(x)
=\sum_{[(a,b)]\,\mathrm{odd},\ ab=ba}
\tau^{\mathrm{Borel}}_{C_H(a,b)}(x_{a,b}).
\tag{7}
\]

The transfers on the right are the height-two ambidextrous transfers, as identified in Balderrama–Davies–Linskens, Example 5.1.3. Their generalized characters sum over commuting two-elements of the centralizer. Every commuting pair \((g,h)\) has a unique decomposition into its commuting odd and two-primary parts; conversely these parts reconstruct \((g,h)\). The centralizer weight inside (7) therefore gives exactly (4). There is no additional division by the orbit size of the odd pair.

The splitting and its changes of Tate basis are part of the descent datum. Moreover, a nonzero odd marking does not ensure an odd stabilizer after quotienting by \(H\)-conjugation. For example, in \(S_3\), a transposition conjugates an order-three element \(a\) to \(a^{-1}\). The odd-pair class \([(a,1)]\) is inversion-stable. Thus the elliptic involution combined with that conjugation can survive in the stabilizer. A tameness assertion for a marked point alone cannot be substituted for descent of (6).

## Specified class comparison

[Davies, Theorems A and B](https://arxiv.org/html/2311.07958v3) compare elliptic and tempered cohomology as natural multiplicative functors on finite orbispaces, with coefficient-stack functoriality. For finite \(H\), this includes the representation-sphere orbispace \(S^V//H\) and its zero and basepoint sections from \(\mathbf BH\), not just the coefficient value at \(\mathbf BH\). Taking the reduced theory therefore transports a **supplied** elliptic Thom class and its cup-product Thom isomorphism to tempered cohomology. Its pullback along the zero section transports the Euler class.

In particular, if a real rank-\(d\) representation has an actual supplied sigma trivialization of its reduced representation twist, the resulting Euler class and transfer have degrees

\[
e_\sigma(V)\in\pi_{-d}\mathbb T^{\mathbf BH},
\qquad
\tau_He_\sigma(V)\in\pi_{-d}\mathrm{TMF}.
\tag{8}
\]

This is a consequence at the level of specified classes. It does not assert the genuine-global equivalence still formulated as Davies's Conjecture D, and it does not need that conjecture to define the tempered transfer of an already transported class. It also does not manufacture a Thom class from its Borel restriction.

## Orientation boundary

The sharp current source is [Lin–Yamashita, *Topological Elliptic Genera I*, v3, Definition 2.88, Remark 2.102, Fact 2.104, and Conjecture 2.105](https://arxiv.org/html/2412.02298v3#S2.SS3). Their datum is a **chosen real Borel String lift**, producing a genuine equivalence \(\mathrm{TMF}[V-\dim V]\simeq\mathrm{TMF}\), natural and multiplicative and compatible with the usual sigma orientation after completion. Fact 2.104 asserts this for a full subcategory containing tori, \(U(n)\), \(SU(n)\), and \(Sp(n)\), closed under finite products; its proof is deferred to forthcoming Meier–Yamashita work. Subgroup closure is not asserted. The extension to all compact Lie groups is explicitly Conjecture 2.105.

Restriction can therefore treat finite-group data when the entire String representation and prescribed lift extend to an allowed ambient group. An embedding of the finite group in a unitary group alone does not supply that extension. In particular the cited fact supplies neither arbitrary finite real Spin representations with only a specified two-local String lift nor the required normalization on their odd-holonomy sectors.

The remaining input for the magnetic application is an actual class in the full elliptic or tempered theory whose prescribed String and sector normalization yield the VOA traces in (4). The integral all-pair transfer, the odd-centralizer decomposition, and their coherent coefficient descent are available independently of that input.

## Review

Author whole-file readback and the research lead's sole independent whole-proof review both passed all eight numbered displays, the source scope, and the inversion-stabilizer qualification. The independent review directly checked the cited Lurie, Balderrama–Davies–Linskens, Davies, and Lin–Yamashita statements. The proof is frozen. Only this bounded source note is new, with no canonical result or repository-index edit.
