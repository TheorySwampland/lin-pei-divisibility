# Compact fusion anomaly comparison

Status: proved from the actual finite-subgroup tensor structure and the compact anomaly-class theorem specified below; whole-file author readback PASS and the research lead's sole independent whole-proof review PASS. Proof frozen. This note constructs an ordinary anomaly comparison and its commuting-line naturality. It does not identify a VOA quotient with a TMF class or construct the subsequent String trivialization.

## Statement

Put \(G=\operatorname{Spin}(2N)\), with \(N=24n\), and \(B=V_{D_N^+}\). Use the actual compact inner action, including its kernel if present. The finite two-subgroup categories and all actual pullback functors are those obtained from twisted intertwining operators, as in the “Actual local tensor structure” and “Inner conjugation” arguments of [three-primary-anomaly-descent.md](three-primary-anomaly-descent.md#actual-local-tensor-structure). Those arguments apply verbatim at the prime two: finite two-groups are solvable, and the universal-intertwiner and crossed-braiding arguments are independent of the prime. The class input is the proved theorem [compact-fusion-anomaly-class.md](compact-fusion-anomaly-class.md):

\[
\alpha(B,P)=\lambda|_{BP}
\quad\text{for every finite two-subgroup }P\leq G,
\qquad \lambda=p_1/2.
\tag{1}
\]

There is one comparison obtained over the compact two-local model whose restrictions compare the actual finite two-subgroup anomaly gerbes with the restrictions of \(\lambda\). It is coherent under subgroup restriction and the chosen compact linking-system morphisms. Its induced comparison of commuting-pair anomaly lines is natural under **every actual conjugation in \(G\)**. The latter assertion concerns the transgressed lines; it does not assert a coherently chosen natural isomorphism at every higher level for every element of the discrete group \(G^\delta\).

The construction uses the actual tensor data, including their inner-conjugation homotopies. Equality (1) by itself is not the assembly argument.

## Coefficient

Use additive notation for scalar coefficients and the canonical band

\[
A=U(1)\otimes_{\mathbb Z}\mathbb Z_{(2)}
  =\mathbb R/\mathbb Z_{(2)}.
\tag{2}
\]

The displayed identification is induced by localization of \(0\to\mathbb Z\to\mathbb R\to U(1)\to0\). In particular, it does not choose a projection of arbitrary phases onto two-power roots of unity. Localization preserves all positive cohomology of a finite two-group, since its kernel is the odd-order torsion in \(U(1)\). All gerbes below have the vacuum rigidification. For a group \(D\), their full comparison space is

\[
\mathscr G_A(D)=\operatorname{Map}_*(BD,K(A,3)).
\tag{3}
\]

Its homotopy groups are reduced cohomology in degrees \(3-i\). Thus the degree-zero scalar, which would change the vacuum rigidification, is absent.

There is a natural map of coefficient targets

\[
b:K(A,3)\xrightarrow{\partial}K(\mathbb Z_{(2)},4)
       \longrightarrow K(\mathbb Z_2,4).
\tag{4}
\]

If \(D\) is locally finite, (4) induces an equivalence on the based comparison spaces. Here is a proof that includes the lower coherence groups. Every positive integral homology group of \(BD\) is torsion: group homology commutes with the filtered union of the finite subgroups of \(D\). Hence positive cohomology with any rational vector-space coefficient vanishes. Apply this first to \(\mathbb R\) in (2), and then to \(\mathbb Z_2/\mathbb Z_{(2)}\), which is also a rational vector space. The resulting coefficient maps give

\[
H^j(BD;A)\xrightarrow{\ \sim\ }
H^{j+1}(BD;\mathbb Z_{(2)})
\xrightarrow{\ \sim\ }H^{j+1}(BD;\mathbb Z_2)
\quad(j\geq1).
\tag{5}
\]

Also \(H^1(BD;\mathbb Z_2)=0\), and reduced degree-zero cohomology vanishes. These statements identify every homotopy group of the two based mapping spaces, proving the claim. The equivalence is natural under actual group homomorphisms. In particular, its inverse can be used on a whole coherent diagram, not just on its set of isomorphism classes.

One must apply (4) **before** passing through two-completion. An ordinary \(K(A,3)\) target cannot in general be transported across completion. For example, \(H^3(B\mu_{2^\infty};\mu_{2^\infty})\cong\mathbb Z_2\), whereas \(H^3(BS^1;\mu_{2^\infty})=0\). The degree-four \(\mathbb Z_2\) target in (4) avoids this problem.

## Finite descent

The actual invertible core \(\mathcal C_P\) of the \(P\)-twisted category gives an object of \(\mathscr G_A(P)\). For inclusions of two-subgroups, the universal twisted intertwining operator gives the tensor restriction comparison. Actual pullback by \(x\in G\) is the functor \(T_x\), with its tensorator determined by that same universal property. Its coherence follows from \(T_xT_y=T_{xy}\) on module operations. For \(p\in P\), crossed braiding identifies \(T_p\) with categorical conjugation by the object in the \(p\)-sector; its hexagon and pentagon supply the further inner-conjugation compatibilities. These are statements about actual functors and their coherence, not only about their anomaly classes. The source is [McRae, Theorem 4.15, the discussion following Remark 4.16, and Appendix A](https://arxiv.org/html/1910.13226v2#S4.SS2), with the restriction argument recorded in the dependency above.

Let \(\Gamma\leq G\) be any finite subgroup and \(S_\Gamma\) a Sylow two-subgroup. The finite covering \(E\Gamma/S_\Gamma\to B\Gamma\) has odd degree. Its Čech terms have the form

\[
X_r\simeq E\Gamma\times_\Gamma(\Gamma/S_\Gamma)^{r+1}
\simeq\coprod_{[\mathbf x]}B\!\left(\bigcap_{i=0}^{r}x_iS_\Gamma x_i^{-1}\right).
\tag{6}
\]

Every stabilizer in (6) is a two-group. The actual restriction and pullback functors, including their inner identifications when coset representatives change, give a coherent gerbe on the unaugmented Čech diagram. Effective descent gives a gerbe \(\mathcal A_\Gamma\) on \(B\Gamma\). Equivalently, on ordinary cochains the Čech differential has the transfer contraction \(d^{-1}\operatorname{Tr}_{p_0}\), where \(d=[\Gamma:S_\Gamma]\) is a unit in the coefficient band. This is the calculation in [three-primary-anomaly-descent.md](three-primary-anomaly-descent.md#sylow-cover), with three replaced by two.

The needed uniqueness is **marked descent uniqueness**: the space of descended objects equipped with an identification of their pullback with this entire fixed Čech datum is contractible. This follows from the equivalence between maps from the realized Čech nerve and its homotopy limit of mapping spaces. It is not the incorrect assertion that the unmarked \(H^2(B\Gamma;A)\)-torsor vanishes.

Consequently the construction is coherent under inclusions and actual conjugations of finite subgroups. To compare choices of Sylow covers, pass to a common refinement; to compare a subgroup inclusion, conjugate its Sylow into the chosen larger Sylow and use the corresponding map of covers. The marked descent equivalence transfers all these maps and coherences. This constructs an anomaly gerbe for a nonsolvable \(\Gamma\) without asserting the existence or regularity of \(B^\Gamma\).

In particular, the descended gerbe retains the canonical inner-conjugation homotopy for **every** \(u\in\Gamma\), including elements of odd or mixed order. To see the datum explicitly, retain each Čech term as the action groupoid \(\Gamma\ltimes(\Gamma/S_\Gamma)^{r+1}\). Conjugation by \(u\) acts on it by the functor \(C_u\) sending a tuple \(\mathbf x\) to \(u\mathbf x\) and an arrow \(g\) to \(ugu^{-1}\). There is a natural transformation \(C_u\Rightarrow\operatorname{Id}\) whose component at \(\mathbf x\) is the actual arrow \(u^{-1}:u\mathbf x\to\mathbf x\). It commutes with all Čech face and degeneracy maps. For two elements, these transformations compose by \((uv)^{-1}=v^{-1}u^{-1}\), with the associativity coherence inherited from group multiplication.

The gerbe datum on these groupoids uses actual pullback for representative-changing arrows and the specified crossed-braiding homotopy for arrows in a stabilizer. Every stabilizer is still a two-group. Thus the displayed natural transformation is carried to the prescribed inner-conjugation comparison; no twisted category for \(\langle P,u\rangle\) is needed. Marked descent sends it to the usual homotopy \(Bc_u\simeq\operatorname{Id}_{B\Gamma}\), which on a categorical central extension is conjugation by its degree-\(u\) object. It also sends its composition coherence. This proves the all-element inner compatibility subsequently used for the defects in (10), rather than assuming it only for the initial two-subgroups.

For a locally finite subgroup \(D\leq G\), the finite-subgroup poset is filtered, and

\[
BD\simeq\operatorname{hocolim}_{\Gamma\leq D,\ \Gamma\text{ finite}}B\Gamma.
\tag{7}
\]

The coherent finite data therefore give \(\mathcal A_D\) on \(BD\), with restriction, actual conjugation, and inner-conjugation compatibility retained. No exhaustion-dependent choice or separate inverse-limit assertion about cohomology is required here.

## Chain model

Choose a maximal discrete two-toral subgroup \(S\leq G\). Let \((S,\mathcal F,\mathcal L)\) be its compact linking-system model, and let \(\widetilde{\mathcal L}\) be the category of selected **actual** transporter lifts in the construction of [Broto–Levi–Oliver, §9, particularly Lemma 9.11 and Proposition 9.12](https://msp.org/gt/2007/11-1/gt-v11-n1-p06-p.pdf#page=84). The construction first removes the rational-vector-space quotient of a centric centralizer and then quotients the remaining locally finite odd-order kernel. Distinguished inclusions in \(\widetilde{\mathcal L}\) are represented by the identity element of \(G\); this is explicit in [Belmont–Castellana–Grbić–Lesh–Strumila, Definition 4.13](https://arxiv.org/html/2301.09259#S4).

For a proper centric-radical chain \(\sigma=(P_0<\cdots<P_k)\), set

\[
H_\sigma=\operatorname{Aut}_{\widetilde{\mathcal L}}(\sigma)
\leq\bigcap_iN_G(P_i),
\qquad
\Gamma_\sigma=\operatorname{Aut}_{\mathcal L}(\sigma).
\tag{8}
\]

Here \(H_\sigma\) is an actual subgroup of \(G\), and \(\Gamma_\sigma\) is its quotient in the linking system. The quotient is virtually discrete two-toral; evaluation at a node embeds it into the corresponding linking automorphism group. The kernel of \(H_\sigma\to\Gamma_\sigma\) consists of the odd-order elements centralizing the largest node, and is locally finite of odd order. Surjectivity follows by lifting the automorphism of the largest node and restricting along the distinguished inclusions. These facts follow from the chain-lifting argument in [BCGLS, Lemmas 3.7–3.11 and Proposition 4.14](https://arxiv.org/html/2301.09259#S3).

Both the kernel and quotient are locally finite, and so is \(H_\sigma\). Explicitly, a finitely generated subgroup has finite image in the quotient; its intersection with the kernel has finite index, is finitely generated by Schreier's lemma, and is finite by local finiteness of the kernel. Thus (7) supplies an actual gerbe on every \(BH_\sigma\).

The word “finite” for the odd kernel in the printed proof of BCGLS Proposition 4.14 is too strong in general: odd torsion in a central torus is already infinite. The argument here uses local finiteness, as in BLO Proposition 9.12, and does not use that finiteness claim.

The relevant normalizer decomposition is an uncompleted categorical decomposition. Write \(\mathcal I=\overline{s}(\mathcal F^{cr})\) for the finite poset of fusion classes of proper centric-radical chains. [BCGLS, Theorem 3.16](https://arxiv.org/html/2301.09259#S3) identifies \(|\mathcal L|\) with a homotopy colimit over \(\mathcal I\). The underlying construction is [Libman, §4, Proposition 4.5, and Theorem 5.1](https://msp.org/agt/2006/6-3/agt-v6-n3-p08-p.pdf#page=13): subdivide the heighted EI category, project to its chain-orbit poset, and push down the constant point. Its value at a chain is naturally equivalent to the classifying space of that chain's automorphism group. It retains the restriction and conjugation maps, with their natural transformations.

The same formal construction applies to \(\widetilde{\mathcal L}^{cr}\). Its morphisms factor uniquely as an isomorphism followed by the distinguished inclusion of the image; its height and chain isomorphism classes agree with those downstairs. Infinite morphism sets do not enter the formal proof. Denote the resulting diagram by \(\widetilde\delta\). Then

\[
\operatorname{hocolim}_{\mathcal I}\widetilde\delta
\simeq|\widetilde{\mathcal L}^{cr}|,
\qquad
\widetilde\delta([\sigma])\simeq BH_\sigma.
\tag{9}
\]

There is no additional \(BP_i\) factor in (9): the input of the categorical pushdown is the constant point.

## Actual assembly

Here is the coherence in (9) explicitly. Choose representative chains and actual transporter representatives \(g_a\) for the chain-face arrows. The induced homomorphism \(\theta_a:H_\sigma\to H_\tau\) is a subgroup inclusion followed by actual conjugation. For composable arrows, their chosen representatives give an inner defect

\[
u_{b,a}=g_bg_ag_{ba}^{-1}\in H_{\mathrm{target}},
\qquad
\theta_b\theta_a=c_{u_{b,a}}\theta_{ba},
\qquad
\theta_c(u_{b,a})u_{c,ba}=u_{c,b}u_{cb,a}.
\tag{10}
\]

The gerbe maps for \(\theta_a\) come from (7). The specified inner-conjugation homotopies give the comparison for \(u_{b,a}\). The last identity in (10), together with the actual pentagon and hexagon, supplies the next compatibility. These are precisely the twisting data retained by Libman's categorical pushdown. Hence they define a homotopy-coherent cone from \(\widetilde\delta\) to \(K(A,3)\), and therefore an actual map

\[
\widetilde a:|\widetilde{\mathcal L}^{cr}|\longrightarrow K(A,3).
\tag{11}
\]

This step would fail for independently chosen pairwise equivalences between local gerbes. The marked finite descent and its actual inner data are what supply (10).

The projection to \(\mathcal L^{cr}\) removes locally finite odd kernels. With any \(\mathbb Z_{(2)}\)-module coefficient, positive cohomology of such a kernel vanishes. One can see this from its integral homology, which is odd torsion in positive degree: both \(\operatorname{Hom}\) and \(\operatorname{Ext}\) against a coefficient on which all odd integers are invertible vanish. Equivalently, use exact coinvariants, the argument in BLO Proposition 9.12 extending the finite-kernel lemma. On the chain diagrams this gives a cohomology equivalence in every degree; the homotopy-colimit cochain construction preserves it. Explicitly, if \(q:|\widetilde{\mathcal L}^{cr}|\to|\mathcal L^{cr}|\) is the projection, pullback goes in the direction

\[
q^*:\operatorname{Map}(|\mathcal L^{cr}|,K(A,3))
\xrightarrow{\ \simeq\ }
\operatorname{Map}(|\widetilde{\mathcal L}^{cr}|,K(A,3)).
\]

It is an equivalence on the full comparison spaces, and on their compatible vacuum-rigidified versions. Therefore there is a descended gerbe \(a_{\mathcal L}\) equipped with \(q^*a_{\mathcal L}\simeq\widetilde a\); the space of such marked descents is contractible. The equivalence \(|\mathcal L^{cr}|\simeq|\mathcal L|\) then puts it on \(|\mathcal L|\).

Compose this gerbe with (4). The resulting map has the two-complete target \(K(\mathbb Z_2,4)\), so the equivalence

\[
|\mathcal L|^{\wedge}_2\simeq BG^{\wedge}_2
\tag{12}
\]

from the compact linking-system model now applies to the entire mapping space. For these Eilenberg–Mac Lane targets, this also follows by passing through all \(\mathbb Z/2^r\) coefficients and their homotopy inverse limit. The equivalence (12) is used with its actual transporter marking: [BLO, proof of Proposition 9.12(b), p. 401](https://msp.org/gt/2007/11-1/gt-v11-n1-p06-p.pdf#page=87), constructs \(j:|\widetilde{\mathcal L}|\to BG\) from the functor to the one-object topological category \(B(G)\) that sends each actual transporter arrow \(g\) to that same element \(g\in G\). The completed zigzag \(|\mathcal L|^{\wedge}_2\leftarrow|\widetilde{\mathcal L}|^{\wedge}_2\xrightarrow{j^{\wedge}_2}BG^{\wedge}_2\) supplies (12). Consequently the pullback of \(\lambda\), including its conjugation homotopies, is the restriction of the actual compact gerbe. It is not specified using an arbitrary equivalence of completed spaces.

We obtain a map \(a:BG^{\wedge}_2\to K(\mathbb Z_2,4)\). On every finite subgroup of \(S\), it is the image under (4) of the actual anomaly gerbe. The node \(S\) and its distinguished inclusion ensure this agreement with the originally marked local data.

By (1) and [compact-fusion-anomaly-class.md](compact-fusion-anomaly-class.md), the class of \(a\) is \(\lambda\). Hence there is a homotopy

\[
F:a\simeq\lambda\quad\text{over }BG^{\wedge}_2.
\tag{13}
\]

Moreover \(H^3(BG;\mathbb Z_2)=0\), so the global comparison class is unique. Since \(BG\) is three-connected, the remaining positive homotopy groups of the based comparison space also vanish. Restricting (13) to locally finite subgroup terms and using the natural equivalence (5) lifts it back to comparisons of the actual \(A\)-gerbes, with their vacuum rigidifications and their chain-diagram coherence. This is the promised single compact-fusion comparison.

## Conjugation on a finite subgroup

The selected transporter construction does not by itself assert all higher naturality for the full discrete group \(G^\delta\). For the commuting-line application, the remaining issue has a finite-group solution.

Fix a finite two-subgroup \(P\), any band-preserving graded comparison \(F_P\), and \(K=C_G(P)\). Pullback by \(x\in K\) fixes sector labels. Isomorphism classes of band-preserving monoidal autoequivalences with fixed labels are \(H^2(P;A)\): after fixing simple objects, their tensorators are normalized two-cocycles, and monoidal natural isomorphisms change them by coboundaries. This group is finite and two-primary. Compare the actual pullback action with the action supplied by the compact \(\lambda\)-gerbe, and write their difference as

\[
d:K\longrightarrow H^2(P;A),\qquad x\longmapsto d_x.
\tag{14}
\]

Composition of pullbacks makes (14) a homomorphism. Its value is independent of \(F_P\): changing that comparison adds the same fixed-label two-cocycle on both sides, and fixed-label autoequivalences act trivially on this \(H^2\).

Let \(2^e\) annihilate \(H^2(P;A)\). Every element of the connected compact group \(K^0\) lies in a torus and has a \(2^e\)-th root in \(K^0\). Therefore \(d|_{K^0}=0\), without a continuity assumption on \(d\). Thus (14) factors through the finite component group.

Choose a maximal discrete two-toral subgroup \(R\leq K\) mapping onto a Sylow two-subgroup of \(\pi_0K\); the compact-group Sylow statement is [BLO, Proposition 9.3](https://msp.org/gt/2007/11-1/gt-v11-n1-p06-p.pdf#page=75). Every \(r\in R\) has finite two-power order. Since \(R\) centralizes \(P\), the group \(Q=P\langle r\rangle\) is a finite two-group. Equation (1) gives a band-preserving \(Q\)-graded monoidal comparison. Such a comparison intertwines categorical inner conjugation by the object in the \(r\)-sector. Actual crossed braiding identifies that conjugation with \(T_r\) on \(\mathcal C_P\), and the same identification holds for the compact gerbe. Consequently \(d_r=0\). The independence of \(F_P\) just proved permits this argument to use any comparison on \(Q\).

The image of a homomorphism from a finite group to a two-group is already attained on a Sylow two-subgroup. Hence \(d\) vanishes on all of \(K\). In multiplicative notation, a representative cocycle \(c_x\) for this zero class is a coboundary, so for commuting \(g,h\in P\),

\[
\frac{c_x(g,h)}{c_x(h,g)}=1.
\tag{15}
\]

This is exactly the discrepancy on commuting-pair lines, with the common inverse convention giving the same conclusion. No coherent selection of the individual cobounding one-cochains is needed for (15).

For completeness, this centralizer argument handles arbitrary conjugators, including those involving noncentric finite subgroups. By [BLO, Theorem 3.6](https://msp.org/gt/2007/11-1/gt-v11-n1-p06-p.pdf#page=22), a fusion isomorphism between subgroups of \(S\) factors into restrictions of automorphisms of centric-radical subgroups. Lift these factors to the selected actual transporter category. Their product and a given actual conjugator induce the same map on the finite source subgroup, and hence differ by an element of its centralizer. The comparison (13) controls the lifted factors; (15) removes the remaining discrepancy on commuting lines. Conjugating a finite two-subgroup into \(S\) gives the same conclusion for subgroups anywhere in \(G\). Thus the induced commuting-line comparison is independent of these choices and is natural under every actual \(G\)-conjugation.

The finiteness of \(P\) is essential in the proof of (14): its \(H^2\) target has bounded two-power exponent. No assertion of that kind is made for an infinite two-toral subgroup. Likewise, vanishing of (14) does not supply all \(H^1(P;A)\)-level composition coherences for arbitrary elements of \(K\).

## Normalized residual

Here is the exact trace consequence available for a subsequent construction. Suppose the actual trace lines and a proposed geometric trace model have been compared using (13), with multipliers aligned and the vacuum normalization recorded. Suppose their residual \(\xi_g(h)\), on commuting two-elements, satisfies the usual centralizer-character law, alternation, and the subgroup restrictions supplied by this one comparison. The preceding section gives its ambient conjugation naturality. These are hypotheses about the trace-line realization; the present note does not infer them from the anomaly class alone.

Any commuting pair in the simply connected compact group \(G\) lies in a common maximal torus. Indeed the centralizer of one element is connected, and a maximal torus of that centralizer containing the other element also contains the first, which is central there. Use ambient conjugation to place the pair in a fixed torus \(T\), and write \(\operatorname{ord}(h)=2^k\). Choose \(g'\in T[2^\infty]\) with \((g')^{2^k}=g\). The subgroup \(A'=\langle g',h\rangle\) is finite and abelian. Within that one subgroup, alternation and the character law give multiplicativity in both variables, while restriction identifies its value on \((g,h)\) with the prescribed value. Thus

\[
\xi_g(h)
=\xi_{(g')^{2^k}}(h)
=\xi_{g'}(h)^{2^k}
=\xi_{g'}(h^{2^k})
=1.
\tag{16}
\]

Equivalently, the compatible alternating bicharacter on \(T[2^\infty]\) is trivial because a torsion divisible group has zero tensor square. The argument uses one coherent comparison and an actual finite enlargement \(A'\); independently normalized comparisons at separate torus cutoffs would not suffice.

This establishes the anomaly-comparison and residual-rigidity input. The actual quotient descent, its relationship to a particular trace model, and the chosen String trivialization remain separate steps.

## Review

Whole-file author readback, including all 16 numbered displays and the explicit pullback of mapping spaces, PASS. The research lead's sole independent whole-proof review also passed after the local clarifications of all-element inner-conjugation descent and the actual transporter marking of the compact gerbe. Those added paragraphs received author readback and reviewer verification. The review checked the cited BCGLS, Libman, and BLO constructions, including the locally finite odd kernel. The proof is frozen. Primary-source checking used the existing source-audit helper; no additional whole-file review was commissioned. No canonical result or repository index is changed by this note.
