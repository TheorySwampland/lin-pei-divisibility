# Tempered discrete-torsion unit

Status: bounded construction complete; author whole-file readback PASS and the research lead's sole independent whole-proof review PASS. Proof frozen. This note constructs an actual tempered spectral unit for a specified degree-three torsion class. It does not construct a reference equivariant sigma Thom class.

## Statement

Let \(\mathbb T\) be the full-torsion tempered elliptic theory of [tempered-elliptic-trace.md](tempered-elliptic-trace.md). A finite group \(G\), with no commutativity assumption, and a class \(\delta\in H^3(BG;\mathbb Z)\) determine a unit

\[
u_\delta\in\bigl(\pi_0\mathbb T^{\mathbf BG}\bigr)^\times,
\qquad
u_0=1,\qquad u_{\delta+\delta'}=u_\delta u_{\delta'}.
\tag{1}
\]

The construction is natural under group homomorphisms and coherent under change of oriented elliptic coefficient base. It is defined before character evaluation, before rationalization, and before choosing a torsion splitting. Its full elliptic character is the usual cocycle commutator on every commuting pair, including odd and mixed orders. On supersingular height-two completion at two, its Borel image is the Ando–French complex sigma-orientation change of lift. The conversion to the real String convention has the coefficient minus one specified below.

Here \(\mathbf BG\) is the finite-group orbispace. For an ordinary space \(X\), write \(\underline X\) for the cofree orbispace whose value at a test classifying space \(BT\) is \(\operatorname{Map}(BT,X)\). This distinction matters for the Eilenberg–Mac Lane space used in the construction.

## Finite homology algebra

Work over an affine oriented spectral elliptic base \(A\), with classical elliptic curve \(E/\pi_0A\). Put \(K_n=K(\mathbb Z/n,2)\), and use the full torsion \(E[\mathbf P^\infty]\). Define

\[
C_n=A_{E[\mathbf P^\infty]}^{\underline K_n},
\qquad H_n=C_n^\vee=\operatorname{Hom}_A(C_n,A).
\tag{2}
\]

[Lurie, *Elliptic Cohomology III*, Theorem 4.4.1, Proposition 4.4.7, Remark 4.4.14, Construction 4.4.15, Theorem 4.4.16, and Lemma 4.4.17](https://www.math.ias.edu/~lurie/papers/Elliptic-III-Tempered.pdf) supply finite projectivity, the symmetric monoidal dual-cohomology functor, and its description by alternating pairings. In particular, addition on \(K_n\) makes \(H_n\) an actual \(\mathbf E_\infty\) \(A\)-algebra. For prime-power \(n\), their universal cup-product construction identifies

\[
\operatorname{Spec}\pi_0H_n
\cong\operatorname{Alt}^{2}(E[n]).
\tag{3}
\]

The right side parametrizes pairings to \(\mathbb G_m\) which are fppf-locally commutators of central extensions. It is finite flat of rank \(n\): the exterior square of a height-two, dimension-one divisible group has height one, and Cartier duality preserves its torsion rank. Chinese remaindering and Künneth give the same conclusion for every \(n\). This is the spectrum of the **homology** algebra, not the spectrum of the cohomology algebra.

The precise meaning of \(\operatorname{Alt}^2\) at two cannot be replaced by the equation \(b(x,x)=1\); see [Hopkins–Lurie, *Ambidexterity*, Definition 3.2.5, Example 3.2.7, and Theorem 3.5.1 with Corollaries 3.5.3–3.5.5](https://www.math.ias.edu/~lurie/papers/Ambidexterity.pdf). The following argument verifies the required stronger condition for the Weil pairing.

## Weil trivialization

The theta group of \(\mathcal O_E(n[0])\) is a central extension of \(E[n]\) by \(\mathbb G_m\). Its existence over an arbitrary base follows from [Mumford, *On the Equations Defining Abelian Varieties II*, §6, Proposition 1, pp. 76–77](https://www.dam.brown.edu/people/mumford/alg_geom/papers/1967a--EqDefAVIIcomp-GT.pdf). Its commutator is the Weil pairing \(e_n\), with the commutator order fixed to the Ando–French convention. For invertible \(n\), this identification is recorded in [Cremona–Fisher–O'Neil–Simon–Stoll, *Explicit n-descent I*, §1.6](https://mathe2.uni-bayreuth.de/stoll/papers/paperI-01-03-06.pdf).

The identification also holds in characteristics dividing \(n\). Both pairings are defined over the universal smooth Weierstrass ring \(\mathbb Z[a_1,a_2,a_3,a_4,a_6,\Delta^{-1}]\). Their equality over \(\mathbb Q\) extends over this ring because \(E[n]^2\) is finite flat and its coordinate ring is torsion-free over \(\mathbb Z\). Base change and Weierstrass descent then give the equality over every elliptic base. Thus \(e_n\) belongs to the precise \(\operatorname{Alt}^2\) in (3), including at two.

Perfectness of \(e_n\) now gives a canonical isomorphism

\[
(\mathbb Z/n)_{\pi_0A}
\xrightarrow{\ \sim\ }\operatorname{Alt}^2(E[n]),
\qquad k\longmapsto e_n^k.
\tag{4}
\]

Indeed, on every geometric fibre the pairings \(e_n^k\), viewed as morphisms of group schemes, are distinct: equality for \(k\) and \(l\) would imply that \([k-l]\) annihilates \(E[n]\). This forces \(n\mid k-l\). The target is finite flat of rank \(n\), so its \(n\) distinct geometric points exhaust each fibre and (4) is an isomorphism. This argument compares scheme morphisms even when \(E[n]\) has few geometric points.

Combining (3) and (4) gives \(\pi_0H_n\cong\prod_{\mathbb Z/n}\pi_0A\). Lift its idempotents to split the actual commutative ring spectrum:

\[
H_n\simeq\prod_{k\in\mathbb Z/n}H_{n,k}
\simeq\prod_{k\in\mathbb Z/n}A.
\tag{5}
\]

For the second equivalence, each factor is a projective rank-one \(A\)-module, and its unit \(A\to H_{n,k}\) is an isomorphism on \(\pi_0\). Finite projectivity implies \(\pi_*H_{n,k}\cong\pi_*A\otimes_{\pi_0A}\pi_0H_{n,k}\), so this unit is an equivalence. The spectral idempotent splitting is valid without connectivity; [Baker–Richter, §3, immediately before Lemma 3.7](https://arxiv.org/html/0710.5097#S3), recalls its discrete mapping-space form.

Select the factor \(k=1\). Its projection is a canonical \(\mathbf E_\infty\) augmentation \(\epsilon_n:H_n\to A\). Dualizing gives

\[
U_n:A\longrightarrow C_n,
\qquad
\mu^*U_n=U_n\boxtimes U_n,
\qquad 0^*U_n=1.
\tag{6}
\]

These are coherent identities: they are dual to the commutative algebra structure and its unit. Pullback along \(-1:K_n\to K_n\) supplies the multiplicative inverse, so \(U_n\) is an actual spectral unit. Base change preserves (2)–(5), the Weil section, and the labelled projection. The space of commutative algebra maps from \(\prod A\) to \(A\) is discrete, with its points specified by idempotent partitions of the base. In particular the component of the projection labelled \(1\) is contractible. Consequently its naturality carries all required higher coherence, rather than only equality of \(\pi_0\)-classes.

## Independence of finite level

For \(m=kn\), let \(i:\mathbb Z/n\to\mathbb Z/m\) be multiplication by \(k\), and let \(r:\mathbb Z/m\to\mathbb Z/n\) be reduction. The universal cup products satisfy

\[
i\circ\operatorname{cup}_n\circ(r\times r)
=[k]\circ\operatorname{cup}_m.
\tag{7}
\]

The pairing associated to \(i^*U_m\), pulled back along \([k]:E[m]\to E[n]\) in both variables, is therefore \(e_m(P,Q)^k\). Weil compatibility gives

\[
e_n(kP,kQ)=e_m(P,Q)^k.
\tag{8}
\]

Since \([k]:E[m]\to E[n]\) is faithfully flat, (8) identifies this pairing with \(e_n\). Equations (3)–(5) then identify the augmentation with \(\epsilon_n\). Discreteness of the augmentation spaces promotes these identifications to coherent transition maps for all divisibilities \(n\mid m\). This conclusion is proved on the universal finite algebra, without assuming that characters detect classes on \(BG\).

There is an equivalence of cofree orbispaces

\[
\mathop{\operatorname{colim}}_{n\mid m}\underline K(\mathbb Z/n,2)
\simeq\underline K(\mathbb Q/\mathbb Z,2).
\tag{9}
\]

To check it, evaluate at a finite test group \(T\). The homotopy groups of \(\operatorname{Map}(BT,K(M,2))\) are \(H^{2-j}(BT;M)\) for \(0\le j\le2\). A bar resolution has finitely many generators in each degree, so these groups commute with the filtered coefficient colimit \(\mathbb Q/\mathbb Z=\operatorname{colim}\mathbb Z/n\). The mapping spaces are truncated, which proves (9) objectwise. Tempered cohomology takes this colimit to a limit. The coherent units in (6) therefore define a unit \(U_\infty\) on \(\underline K(\mathbb Q/\mathbb Z,2)\).

For a finite group \(G\), the Bockstein map

\[
\beta:K(\mathbb Q/\mathbb Z,2)\longrightarrow K(\mathbb Z,3)
\tag{10}
\]

has fibre \(K(\mathbb Q,2)\). Its effect on based mapping spaces out of \(BG\) is an equivalence: the fibre has homotopy groups \(\widetilde H^{2-j}(BG;\mathbb Q)=0\) for \(0\le j\le2\), and the obstruction in \(H^3(BG;\mathbb Q)\) vanishes. Thus a specified based representative of \(\delta\) has a contractible space of lifts \(\widetilde\delta\) through (10). Set

\[
u_\delta=\widetilde\delta^*U_\infty.
\tag{11}
\]

This proves independence from finite Bockstein lifts, including differences arising from reductions of integral degree-two classes. It also proves naturality and the additive law in (1). The constructions commute with elliptic coefficient change, so descent over the oriented elliptic moduli stack gives (11) in the actual global theory \(\mathbb T\). Taking units commutes with the limits used here. No averaging over stack stabilizers occurs.

## Sigma comparison

Let \(A\) now be a height-two Morava elliptic coefficient theory at two. Its two-divisible group is the Quillen group. Lurie's Theorem 4.2.5 identifies the Quillen two-primary tempered theory with ordinary Borel cohomology. The comparison from the full-torsion theory to Borel cohomology is the projection to the zero odd-holonomy component. Write \(w\in A^0K(\mathbb Z,3)^\times\) for the unit obtained by restricting the ordinary complex sigma orientation to the fibre of \(BU\langle6\rangle\to BSU\).

[Ando–French, Lemma 8.6, Theorem 9.1, and §10](https://arxiv.org/pdf/math/0308068) show that \(\beta_{2^r}^*w\) is group-like and that its universal cup-product pairing is the Weil pairing, with the convention fixed above. The finite-projective classification (3) identifies it with the factor \(1\). Therefore

\[
U_{2^r}=\beta_{2^r}^*w
\quad\text{in }A^0K(\mathbb Z/2^r,2).
\tag{12}
\]

This equality is established on the universal Eilenberg–Mac Lane space before pullback to any finite, possibly nonabelian, \(BG\). Under the Borel comparison, the odd-primary finite spaces have trivial reduced two-complete cohomology, so their units restrict to \(1\). Equations (9)–(12) consequently give

\[
u_\delta\big|_{\mathrm{Borel}}=\delta^*w.
\tag{13}
\]

Thus multiplication by \(u_\delta\) is the actual change of a **complex** sigma Thom class when the \(BU\langle6\rangle\) lift changes by \(\delta\). For the real String lift \(\ell\) used in this research unit, [unitary-spin-sigma-comparison.md, Integral String transport](unitary-spin-sigma-comparison.md#integral-string-transport) fixes the complex lift variation as \(\ell_V(\ell+\delta)-\ell_V(\ell)=-\delta\), because \(\lambda=-c_2\). Its real String correction is therefore \(u_{-\delta}\) in this complex convention. This is a normalization statement, not a choice of independent signs in individual sectors.

## Character and boundary

Choose \(n\) divisible by \(|G|\), a finite Bockstein representative \(\delta_n\in H^2(BG;\mathbb Z/n)\), and a cocycle \(c:G\times G\to\mathbb Z/n\) representing it. After inverting \(n\), on a full level-\(n\) splitting with ordered basis \((P,Q)\) of \(E[n]\), the universal pairing and naturality give, for every commuting pair,

\[
\operatorname{ch}_{g,h}(u_\delta)
=e_n(P,Q)^{\,c(g,h)-c(h,g)}.
\tag{14}
\]

Indeed pullback to the subgroup generated by the pair evaluates its central extension on the two torus generators; their commutator is the exponent in (14). With \(\zeta=e_n(P,Q)\) and \(\alpha(g,h)=\zeta^{c(g,h)}\), this is \(\alpha(g,h)/\alpha(h,g)\), the discrete-torsion factor in Ando–French §10. Changes of level, basis, and cocycle act through the same natural construction, so (14) is an evaluation of (11), not its definition. No two-primary restriction on \(g\) or \(h\) is imposed.

Given a reference full elliptic or tempered Thom trivialization, multiplication by these units defines a coherent family indexed by degree-three lift changes, with the Borel normalization and characters proved above. This does not itself construct that reference trivialization, identify its absolute sector character with a magnetic VOA trace, or identify the family with a separately specified genuine equivariant String orientation. In particular an ambient unitary argument still cannot replace the announced orientation input in Lin–Yamashita Fact 2.104 by a theorem proved here. Those are separate boundaries from the actual unit (11).

## Review

The author read the complete saved proof and all fourteen numbered displays; readback PASS. The research lead's sole independent whole-proof review also passed all fourteen displays, directly checking the cited Mumford theta extension over an arbitrary base, the characteristic-zero Weil comparison, the exact Hopkins–Lurie alternating-pairing scheme, Lurie's finite-projective classification, the spectral idempotent argument, and Ando–French's sigma comparison. The resulting wording clarification explicitly distinguishes the Quillen two-primary theory from full-torsion tempered cohomology and identifies the Borel map with the zero odd-holonomy projection. The author read back that clarification and the final review metadata. The proof is frozen. Supporting source checks are not additional whole-proof reviews. Only this bounded proof note is new. No canonical result, repository index, staging, or commit is changed by this branch.
