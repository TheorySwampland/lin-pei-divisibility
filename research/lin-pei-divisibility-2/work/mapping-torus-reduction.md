# Mapping-torus monodromy and its quotient

Research date: 2026-10-22. The entry was read in full. The integral mapping-torus realization, finite eta character, and Pfaffian filling state in [ope-boundary-trivialization.md](ope-boundary-trivialization.md) are retained without another audit. This note records new restrictions on simplifying the closing monodromy. They concern the universal geometric detector; they do not assert that its value on an actual VOA is nonzero.

## Relative mapping-class quotient

Put

\[
e=48n-21=2m+1,\qquad m=24n-11\ge13.
\]

Let \(W^{e}\) be the accepted compact string filling of the closed, \(7\)-connected fiber \(F^{e-1}=\partial W\). Let \(\Gamma_F\) be the group of components of orientation-preserving diffeomorphisms together with an actual lift to the fixed string structure. Thus a monodromy includes the identification of its spin and string data, not merely invariance of their isomorphism classes. Write

\[
E_W=\operatorname{im}\bigl(\pi_0\operatorname{Diff}^{\mathrm{String}}(W)
\longrightarrow\Gamma_F\bigr).
\]

Use the bounding spin structure on the base circle to form the total string structure on a mapping torus. Then

\[
\tau_F:\Gamma_F\longrightarrow\Omega_e^{\mathrm{String}},
\qquad [\phi]\longmapsto[T_\phi]
\tag{1}
\]

is a homomorphism and vanishes on \(E_W\).

To prove additivity, form the \(F\)-bundle over a pair of pants whose two incoming monodromies are \(\phi,\psi\) and whose outgoing monodromy is \(\phi\psi\). The actual string lifts define the vertical string structure: the base retracts to a graph, so the two chosen lifts supply its gluing data. Equip the pair of pants with a spin structure restricting to the bounding structure on all three circles and use its string refinement. The total space is a string bordism proving

\[
[T_{\phi\psi}]=[T_\phi]+[T_\psi].
\]

The identity product bounds, and an extension \(\widetilde\phi:W\to W\) supplies the string filling \(T_{\widetilde\phi}\) of \(T_\phi\). These arguments prove the assertions directly. Mapping-torus bordism homomorphisms and their geometric stabilization also appear in [Krannich, *Mapping class groups of highly connected \((4k+2)\)-manifolds*, §4.1](https://doi.org/10.1007/s00029-020-00600-7).

There is no hidden loss from the spin lift. For a \(7\)-connected \(F\), its spin structure and its string refinement are unique up to isomorphism. Changing the monodromy's central spin lift changes its bordism class by the product of \(F\) with the nonbounding spin circle. That product bounds \(W\times S^1\), so it is zero here. The possible string-gluing ambiguity lies in \(H^2(F;\mathbb Z)=0\). Thus one may also work with ordinary orientation-preserving mapping classes after accounting for these choices.

Consequently the corrected Pfaffian holonomy factors through

\[
\boxed{\quad
C(F,W)=\Gamma_F^{\mathrm{ab}}/\operatorname{im}(E_W).
\quad}
\tag{2}
\]

Equivalently, (2) is the cokernel of the map on first homology of the corresponding diffeomorphism classifying spaces. This quotient records the part of monodromy not removed by commutators and filling extensions.

## Stabilization and finite order

Choose a representative fixing an embedded disc, after isotopy, and stabilize by

\[
W_g=W\mathbin{\natural}g(S^m\times D^{m+1}),
\qquad
F_g=F\mathbin{\#}g(S^m\times S^m),
\qquad
\phi_g=\phi\mathbin{\#}\mathrm{id}.
\tag{3}
\]

The fiberwise connected-sum trace is a string bordism from \(T_{\phi_g}\) to the disjoint union of \(T_\phi\) and standard product mapping tori. Each additional product bounds \((S^m\times D^{m+1})\times S^1\). Therefore

\[
\tau_{F_g}(\phi_g)=\tau_F(\phi).
\tag{4}
\]

For the accepted detector \(b_n\), its fractional relative-genus image has order

\[
a_n=\frac{24}{\gcd(24,2n)}.
\tag{5}
\]

Equations (1)–(5) have three immediate consequences.

*   A monodromy in the identity component, including an element of any connected circle or torus action, has zero detector.
*   A monodromy extending over its string filling has zero detector. Stabilization cannot turn the accepted monodromy into such a map while retaining its universal detector when \(a_n>1\).
*   If its class in (2), or its stabilized mapping class, has finite order \(r\), then \(a_n\mid r\). Finite order alone therefore does not supply cancellation.

These are statements about preserving the full secondary image. Preserving only the value of a particular \(\chi_V\) would require the weaker order \(a_n/\gcd(a_n,\dim V_n)\), whose triviality is precisely the unresolved divisibility statement.

## Obstruction to a standard highly connected fiber

There is a stronger obstruction at the prime three. To distinguish it from (3), now take a fiber consisting entirely of standard handles,

\[
Q_g=\mathop{\#}\nolimits^g(S^m\times S^m),\qquad m=24n-11,
\tag{6}
\]

with any orientation-preserving monodromy. Such a mapping torus has a string-bordism class in the image of framed bordism.

Here is the precise deduction. Let \(\tau_{>m}BO\to BO\) denote the \(m\)-connected cover, and let \(\Omega_*^{\tau_{>m}}\) denote bordism with a lift of the stable normal bundle to this cover. Since \(m\ge13\), forgetting part of this lift gives a string structure. Krannich's §4.1 construction first chooses a disc-fixed monodromy on \(Q_g\), removes the product disc from its mapping torus, and caps the resulting \(S^1\times S^{2m-1}\) boundary with \(D^2\times S^{2m-1}\). This is surgery on the base-circle section. The resulting manifold \(\widetilde T_\phi\) has the specified \(\tau_{>m}BO\)-structure. The surgery trace is a string bordism, using the compatible spin framing of that circle; the preceding lift-choice argument removes any ambiguity in the original mapping-torus class.

The Schultz–Wall statement recalled there is that, for odd \(m\),

\[
\operatorname{coker}(J)_{2m+1}
\longrightarrow\Omega_{2m+1}^{\tau_{>m}}
\tag{7}
\]

is surjective with cyclic kernel. It is an isomorphism when \(m\equiv1\pmod4\), as in the present dimensions. In particular, the composite from \(\pi_{2m+1}^{s}=\Omega_{2m+1}^{\mathrm{fr}}\) is surjective. After forgetting to string bordism, (7) proves the framed-origin claim. This uses the refined mapping-torus construction and the stated bordism theorem, not a claim that the original fiber is a sphere.

The three-primary tmf Hurewicz image is determined by [Belmont–Shimomura, *Beta families arising from a \(v_2^9\) self map on \(S/(3,v_1^8)\)*, Theorem 6.5](https://arxiv.org/html/2109.01059v2#S6). Its positive-degree generators have degrees

\[
3,\qquad 72t+10i\ (1\le i\le4),\qquad
72t+13,\qquad72t+37,
\qquad t\ge0.
\]

The degree-three generator occurs only once. Consequently

\[
\operatorname{im}\bigl(\pi_{24k+3}^{s}
\longrightarrow\pi_{24k+3}\mathrm{tmf}\bigr)_{(3)}=0
\qquad(k>0).
\tag{8}
\]

The string orientation on a framed manifold is the tmf Hurewicz map, followed by periodicization when needed. Since \(e=24(2n-1)+3\), (8) implies that every mapping torus with fiber (6) has zero three-primary image under the string orientation to TMF.

The bridge to the fractional detector is the compatible relative orientation into the cusp cofiber: its boundary is the TMF orientation \(\sigma(b)\), and if \(\sigma(b)=0\), its lift lies in the image of \(KO((q))_{e+1}\), which contributes only the even-integral ambiguity and hence zero fractional relative class; see the exact-sequence argument in [relative-index-class.md](relative-index-class.md). This implication also holds after localization at three.

On the other hand, the accepted \(b_n\) has nonzero three-primary secondary image whenever \(3\nmid n\), by (5). Therefore

\[
\boxed{\quad
3\nmid n\ \Longrightarrow\
b_n\text{ cannot retain its secondary image on a fiber }Q_g,
\text{ for any }g\text{ and any monodromy}.
\quad}
\tag{9}
\]

Thus a normalization that removes all the lower-degree topology of the actual \(7\)-connected fiber loses the required three-primary detector. This does not exclude a Torelli reduction on the actual fiber, nor a correction by a nonextendable diffeomorphism with zero bordism image.

## Consequence for rigidity

The circle-action rigidity theorem of [Dong–Liu–Ma, *Elliptic genus and vertex operator algebras*, Theorem 2.1](https://arxiv.org/abs/math/0201135) concerns equivariant Dirac indices. Its Remark 2.2 gives a family extension at the equivariant Chern-character level. Neither statement determines the flat corrected Pfaffian holonomy. Moreover, connected-circle monodromy lies in the zero-detector component described above. A closing argument must therefore control the actual class in (2), or identify additional zero-detector corrections on the actual fiber, while retaining the OPE-dependent trivialization.
