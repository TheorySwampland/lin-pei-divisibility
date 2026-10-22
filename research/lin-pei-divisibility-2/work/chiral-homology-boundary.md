# Chiral homology boundary

Status: source-based route reduction and its direct consequences, recorded 2026-10-22. The statements below cover every VOA in the specified problem, without unitarity. They do not establish the Lin–Pei congruence. No independent proof review was commissioned.

## Question

Chiral homology uses the actual vertex products in its differential. It is therefore a possible source of information absent from formal character and permutation tests. A tempting shortcut is to replace the elliptic chiral complex by the Hochschild complex of Zhu's algebra. For a holomorphic rational VOA the latter algebra is especially simple. The shortcut nevertheless loses exactly the part that cannot be discarded in the present problem.

Write

\[
A_0=A(V),\qquad R=V/C_2(V),\qquad
A=\operatorname{gr}^{\mathrm{Li}}V,
\qquad I=\ker(JR\longrightarrow A).
\tag{1}
\]

Here \(JR\) is the arc algebra, with its translation derivation. Classical freeness means \(I=0\).

## Universal nonvanishing

For every target VOA,

\[
\boxed{A_0=\mathbb C,\qquad I\ne0,\qquad
\operatorname{HK}_1(A)\ne0.}
\tag{2}
\]

The first assertion follows from rationality and holomorphicity: the finite semisimple algebra \(A_0\) has a unique simple module, namely the one-dimensional vacuum top level. The relevant source theorem is Song–Zeng, [arXiv:2606.14407v1, Theorem 4.9](https://arxiv.org/html/2606.14407v1#S4): classical freeness implies \(R\cong\operatorname{gr}A_0\). Their Theorem 5.1 applies this to exclude classical freeness for every nontrivial holomorphic CFT-type VOA.

One can see the contradiction in the present setting at its first positive weight. Let \(s>0\) be the least weight with \(V_s\ne0\). Such a weight exists because \(c=24n\ne0\). For homogeneous \(a,b\), the weight of \(a_{-2}b\) is \(\mathrm{wt}(a)+\mathrm{wt}(b)+1\). If both inputs have positive weight, this exceeds \(s\). If one input is the vacuum, the product is either zero or a translation of a state of weight \(s-1\), again zero. Thus

\[
(C_2(V))_s=0,\qquad R_s=V_s\ne0.
\tag{3}
\]

But \(\operatorname{gr}A_0=\mathbb C\) is concentrated in weight zero. The stated classical-freeness theorem therefore forces \(I\ne0\).

For the last assertion in (2), use the Koszul complex

\[
K_\bullet(A)=\bigwedge_A^\bullet\Omega^1_A,
\qquad \iota_T(da)=Ta.
\tag{4}
\]

The equivalence \(\operatorname{HK}_1(A)=0\Longleftrightarrow I=0\) is [van Ekeren–Heluani, arXiv:1804.00017v4, Theorem 13.7](https://arxiv.org/html/1804.00017v4#S13). Its finite-type hypothesis holds because \(R\) is finite-dimensional. This proves (2).

This is a nonzero complex vector space, not an integral torsion group. Equation (2) alone supplies no factor of two or three.

## Nodal correction

The exact statement relevant to the degeneration is [van Ekeren–Heluani, arXiv:2103.06322v1, Proposition 10.19](https://arxiv.org/html/2103.06322v1#S10): there are surjections

\[
H_1^{\mathrm{ch}}(V,q=0)\longrightarrow HH_1(A_0),
\qquad
\operatorname{HK}_1(A)\longrightarrow
\ker\bigl(H_1^{\mathrm{ch}}(V,q=0)\longrightarrow HH_1(A_0)\bigr).
\tag{5}
\]

Here \(q=0\) means the specialized chiral complex in that source; it is not an assertion that homology commutes with an arbitrary base change. Since \(HH_1(\mathbb C)=0\), (5) becomes

\[
\boxed{\operatorname{HK}_1(A)\twoheadrightarrow
H_1^{\mathrm{ch}}(V,q=0).}
\tag{6}
\]

Thus every possible first nodal class comes from the extra Li-filtration relation, rather than from a nontrivial Hochschild class of the ordinary Zhu algebra. The source of (6) is always nonzero by (2). Its quotient can still be zero: neither (2) nor (6) proves nonvanishing of nodal or smooth chiral homology. The vanishing theorem obtained by assuming classical freeness is unavailable for every target in this problem.

There is a second restriction on one proposed way of detecting such a class. Every self-extension of an ordinary admissible \(V\)-module splits by rationality. With a module splitting, the off-diagonal vertex-operator derivation is zero. Consequently the higher trace construction from such a self-extension is zero. This does not exhaust all chiral cohomology functionals; it only excludes that specific construction.

## Source boundary

The 2021 source's Corollary 12.2(c) invokes classical freeness of every simple affine level-one VOA. That premise cannot be used for \(L_1(E_8)\) together with the 2026 theorem above. This conflict affects that proof premise; it does not prove that the corollary's homological conclusion is false. The present argument uses the separately stated conditional theorem and the surjections (5), not the disputed blanket example premise.

The later [Zuevsky, arXiv:2607.24719v1, Section 11](https://arxiv.org/html/2607.24719v1#S11) retains classical freeness in its vanishing result. Increasing the genus in that result therefore does not make it applicable to the target class. No result of that preprint is needed for (2)–(6).

## Remaining construction

The full chiral complex remains a possible route because it retains actual OPE information. A useful next construction would identify an integral cycle or torsion invariant in its Li-relation contribution and compare it with the finite boundary phase of the relative-index test. One cannot obtain this by replacing the complex with \(HH_\bullet(A_0)\), by assuming the classical-freeness collapse, or by taking an ordinary module self-extension.

There are also two separate arithmetic requirements. The integral local model inherited from the old unit need not have cofinite reduction, as its [coordinate-hull countermodel](../../lin-pei-divisibility/work/coordinate-hull-cofiniteness-boundary.md) proves. And integrality of operators does not imply integrality of modular-weight extraction. A proposed integral chiral construction must specify which cycle is integral and how its trace is normalized; complex vanishing theorems do not supply those data.

The subsequent [conformal torsion theorem](integral-zhu-defect.md) adds a model-independent obstruction at two for the explicitly defined ordinary-circle quotient: for a current-free target, its reduced conformal class is nonzero although its generic class is zero. A derived construction using that quotient must retain its torsion. The [enlarged integral higher-Zhu presentation](higher-zhu-relative-trace.md) imposes additional divided-translation relations and has different torsion. Its identification with a completed native algebra is used only in the source's stated scope; the comparison must be tracked. The [cyclic OPE construction](tate-ope-differential.md) gives an explicit relative cycle with divided Euler weight, but its global sewing comparison and its relation to the Pfaffian phase remain unproved.

The [secondary Zhu trace calculation](zhu-secondary-trace.md) identifies an additional requirement: dividing a torsion boundary and taking its physical trace is not invariant under the choice of lift. The canonical ambiguity quotient can erase the full required prime component even in accepted target examples. A derived trace must provide a correction that cancels this ambiguity while preserving the selected value. The later [collision-boundary module](collision-finite-trace.md) retains the full order-four arithmetic, and the [corrected local Casimir](nondegenerate-collision-trace.md) gives its exact selected coefficient. Identification with an equivariant global sewing class and cancellation remain unconstructed.

The subsequent [higher Ward descent](higher-ward-descent.md#the-derived-gluing-object-now-exists) identifies an actual derived gluing algebra in Nafcha's September 2026 work. Self-gluing uses Hochschild chains over the derived nonunital chiral Zhu algebra with its specified punctured-normalization bimodule. Its zeroth homology is ordinary Zhu; holomorphicity does not supply a collapse of the higher derived algebra. The results are in characteristic zero. An integral model and a cyclic enhancement compatible with that actual bimodule remain necessary before using a Connes operator or the prospective torsion obstruction \([B\omega]\).
