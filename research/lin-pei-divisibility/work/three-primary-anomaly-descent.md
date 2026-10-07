# Three-primary anomaly-gerbe descent

Status: proof complete; author readback and the sole independent whole-proof review passed. The proof is frozen. The [entry](../ENTRY.md) and [fixed problem](../input/problem.md) were read, and the Markdown style skill is applied.

This note upgrades the stable anomaly class to a coherently marked ordinary anomaly gerbe. It uses actual twisted-module categories only for three-subgroups. It neither assumes rationality of a nonsolvable fixed-point VOA nor constructs its full twisted-module category. The final operator comparison remains a separate premise.

## Result

Let \(V\) be a strongly rational holomorphic complex VOA and let \(\Gamma\leq\operatorname{Aut}(V)\) be finite. For each three-subgroup \(P\leq\Gamma\), retain the actual braided \(P\)-crossed category \(\mathcal C_P\) of twisted \(V\)-modules, including its tensor products, associator, group action, and crossed braiding. Retain the restriction comparisons and the pullback functors induced by actual elements of \(\Gamma\). Do not replace these data by independently normalized skeletal categories.

The anomaly of \(\mathcal C_P\) is an ordinary \(U(1)\)-banded anomaly gerbe \(\mathcal A_P\) on \(BP\), with class in \(H^3(P;U(1))\cong H^4(BP;\mathbb Z)\). Here a gerbe means its full Picard higher groupoid: objects, comparisons, and the coherences between comparisons are retained. Rigidification uses the vacuum unit. There is a three-local anomaly gerbe \(\mathcal A_{\Gamma,(3)}\) on \(B\Gamma\), with coherent equivalences

\[
\left.\mathcal A_{\Gamma,(3)}\right|_{BP}
\simeq (\mathcal A_P)_{(3)}
\qquad(P\leq\Gamma\text{ a three-subgroup}),
\tag{1}
\]

compatible with subgroup restriction, conjugation by every element of \(\Gamma\), and the inner-conjugation homotopies supplied by the crossed structure. The object together with its full descent identification is determined up to equivalence; this does not say that an anomaly class has no automorphisms.

For a Sylow three-subgroup \(S\) and \(d=[\Gamma:S]\), its class is the previously used stable-transfer class

\[
[\mathcal A_{\Gamma,(3)}]
=d^{-1}\operatorname{cor}_S^\Gamma[\mathcal A_S].
\tag{2}
\]

More generally, let \(\mathcal L\) be an ordinary three-local anomaly gerbe on \(B\Gamma\). If its restriction has the same class as \(\mathcal A_P\) for every three-subgroup, then a single global comparison

\[
\mathcal A_{\Gamma,(3)}\simeq\mathcal L
\tag{3}
\]

exists. Restricting this comparison through (1) gives compatible comparisons with all the actual local anomaly gerbes. Thus there is no additional higher-limit obstruction beyond the class comparison, once the actual crossed restriction and conjugation data have been retained. Equation (3) does not preserve arbitrary independently prescribed local gauges: its descent maps and trivialization must be recorded as the common choice.

## Coefficient and rigidification

Use the canonical localization of the scalar band

\[
A=U(1)\otimes_{\mathbb Z}\mathbb Z_{(3)}.
\tag{4}
\]

Multiplication by every integer prime to three is an automorphism of \(A\). The map \(U(1)\to A\) is surjective, with kernel the roots of unity whose order is prime to three. Indeed \(U(1)\) is divisible, so denominators prime to three can be absorbed before taking the quotient. For a finite three-group \(P\), multiplication by \(|P|\) is invertible on that kernel; averaging therefore makes its positive group cohomology vanish. Consequently localization induces isomorphisms

\[
H^j(P;U(1))\xrightarrow{\ \sim\ }H^j(P;A)
\qquad(j\geq1).
\tag{5}
\]

This preserves the local anomaly class, comparison torsor, and coherences after unit rigidification. It does not require projecting each original VOA scalar to a three-power root of unity. There is no canonical projection \(U(1)\to\mu_{3^\infty}\) being used here. If the categorical anomaly is initially written with scalar band \(\mathbb C^\times\), its positive-real factor has vanishing positive cohomology for finite groups, so it gives the same anomaly and comparison classes as its phase band.

An ordinary \(A\)-banded anomaly gerbe is modeled by maps into \(K(A,3)\), or equivalently by the degree-three truncation of the ordinary cochain complex. The comparison classes form an \(H^2(-;A)\)-torsor, with lower cohomology describing the further coherences. Unit rigidification means the full based mapping groupoid \(\operatorname{Map}_*(BP,K(A,3))\): all comparisons and higher coherences are the identity at the vacuum base point. Its homotopy groups are \(\widetilde H^{3-i}(BP;A)\), so the \(H^0\) scalar is removed and (5) preserves every remaining local comparison level. The descent calculation below uses ordinary cochains before imposing this compatible vacuum rigidification. This is an ordinary Eilenberg–Mac Lane construction, not a statement about arbitrary objects of \(\operatorname{Pic}(\mathrm{TMF})\).

## Actual local tensor structure

Every three-group is solvable. Thus fixed-point regularity provides the strongly rational fixed algebras needed for the actual categories \(\mathcal C_P\); see [Carnahan–Miyamoto, Corollary 5.25](https://arxiv.org/html/1603.05645v4#S5.SS5) and [Gannon–Riesen, Theorem 2.2](https://arxiv.org/html/2410.00809v1#S2). Holomorphicity makes each twisted sector have one invertible simple object. Its invertible core is the categorical central extension whose associator is the anomaly gerbe. Choosing one simple object and one intertwiner in every relevant degree produces a cocycle representative, but those choices are not needed to form the gerbe.

The precise source for the required compatibility is [McRae, Theorem 4.15 and the paragraphs following Remark 4.16](https://arxiv.org/html/1910.13226v2#S4.SS2). That theorem constructs the actual braided crossed structure. The ensuing discussion characterizes tensor products by a universal twisted intertwining operator, units by the module vertex operation, associativity by the equality of product and iterate matrix coefficients, and crossed braiding by analytic continuation through a specified half-turn. Appendix A constructs the pullback tensorators and verifies their coherence by the universal property.

Here is the restriction argument, rather than an assumption that different orbifold constructions agree. For \(P\leq Q\), a twisted intertwining operator is defined by the same full-\(V\) analytic duality conditions in either construction. The conditions on grading, truncation, derivative, and branches are the same. Restriction of a \(V^P\)-intertwining operator gives a \(V^Q\)-intertwining operator. Conversely, full-\(V\) duality includes duality for every field in \(V^P\); on the \(P\)-twisted modules those fields are untwisted, giving the ordinary \(V^P\)-intertwining condition. Thus the two universal properties represent the same intertwining-operator space. They give a unique tensor comparison preserving the universal operator. The source's descriptions of the unit, associator, and crossed braiding then show that this comparison preserves them as well. Coherence for a chain of subgroups follows by uniqueness.

For \(x\in\Gamma\), actual pullback is

\[
T_x(W,Y_W)=(W,Y_W\circ(x^{-1}\otimes1)).
\tag{6}
\]

It sends the full-\(V\) intertwining identities to the identical identities with inputs changed by \(x^{-1}\), and it preserves the conformal operator and chosen analytic branches. The universal property therefore gives its tensorator between \(\mathcal C_P\) and \(\mathcal C_{xPx^{-1}}\). On module operations, \(T_xT_y=T_{xy}\); uniqueness of the tensorator forces the corresponding monoidal coherence. This applies also when \(\langle P,x\rangle\) is nonsolvable: only the source and target three-subgroup categories occur. No category for that larger group is invoked.

The comparison of these definitions with a different definition of noncommuting twisted intertwining operators is not needed. McRae's Remark 4.16 explicitly leaves one such comparison open; the argument here consistently uses the construction and universal property in that paper.

## Inner conjugation

Strict pullback on module objects alone would omit an essential part of the descent datum. For \(p\in P\), choose an invertible object \(M_p\) in the \(p\)-sector. The crossed braiding gives

\[
c_{M_p,X}:M_p\otimes X\longrightarrow T_p(X)\otimes M_p.
\tag{7}
\]

Tensoring with \(M_p^{-1}\) and using evaluation identifies \(\operatorname{Ad}_{M_p}\) with \(T_p\). The crossed hexagon makes this identification compatible with multiplication of \(p\) and \(q\); the associator pentagon gives the next compatibility. The construction is independent of selecting scalar fusion bases, because it is expressed in the actual category. Replacing \(M_p\) by an isomorphic object carries the whole construction along that isomorphism.

These are exactly the homotopies needed when a subgroup embedding represented by \(x\) is represented instead by \(qx\), with \(q\) in the target subgroup. Restriction, actual pullback, and (7) therefore give a coherent anomaly-gerbe diagram on subgroup transporters, including the inner identifications used to pass to quotient groupoids. The hexagon and pentagon used here take place within three-subgroups. They do not require fusion of arbitrary elements of \(\Gamma\).

## Sylow cover

Use an actual finite covering-space model

\[
f:E\Gamma/S\longrightarrow E\Gamma/\Gamma
\tag{8}
\]

of degree \(d\), identifying these spaces up to homotopy with \(BS\) and \(B\Gamma\). Its augmented Čech nerve has \(X_{-1}=B\Gamma\) and

\[
X_r=(BS)^{\times_{B\Gamma}(r+1)}
\simeq E\Gamma\times_\Gamma(\Gamma/S)^{r+1}
\simeq\coprod_{[\mathbf x]}BP_{\mathbf x},
\qquad
P_{\mathbf x}=\bigcap_{i=0}^{r}x_iSx_i^{-1}.
\tag{9}
\]

The coproduct is indexed by diagonal \(\Gamma\)-orbits of coset tuples. Every stabilizer \(P_{\mathbf x}\) is a three-group. A face map forgetting a coordinate corresponds to a stabilizer inclusion; changing an orbit representative corresponds to actual conjugation. Different choices of such a conjugating element differ by the inner transformations handled in (7).

Assign the gerbe of the actual category \(\mathcal C_{P_{\mathbf x}}\) to each component in (9). The restriction and conjugation comparisons just proved supply the face, degeneracy, and representative-change maps. Their coherences supply a homotopy-coherent Čech datum. In particular, the datum retains the scalar information in comparisons of conjugation maps; it is not merely the list of stable classes \([\mathcal A_P]\).

## Transfer contraction

The descent calculation can be made directly in ordinary cochains. Let \(p_i:X_r\to X_{r-1}\) forget coordinate \(i\), and let

\[
\delta=\sum_i(-1)^i p_i^*,
\qquad
h=\frac1d\operatorname{Tr}_{p_0}.
\tag{10}
\]

Every \(p_i\) is a finite cover of degree \(d\). On singular cochains, transfer sums over the lifts of a simplex and commutes with the cochain differential. Pullback and transfer obey base change for the Cartesian squares obtained by forgetting two different coordinates. In particular, \(\operatorname{Tr}_{p_0}p_0^*=d\), whereas for \(i>0\) base change identifies \(\operatorname{Tr}_{p_0}p_i^*\) with \(p_{i-1}^*\operatorname{Tr}_{p_0}\). Therefore

\[
h\delta+\delta h=1
\tag{11}
\]

on the augmented Čech cochain complex. The first term of \(h\delta\) is the identity; each remaining term cancels its corresponding term in \(\delta h\). This also applies at the augmentation, using \(d^{-1}\operatorname{Tr}_f f^*=1\). All denominators are legitimate in (4).

Thus the augmentation from cochains on \(B\Gamma\) to the total Čech complex is a quasi-isomorphism. Equivalently, the ordinary Picard higher groupoid of anomaly gerbes on \(B\Gamma\) satisfies this descent. The same contraction applies in each vertical cohomological degree, so all positive Čech columns vanish on the cohomological descent spectral sequence. This proves that no independent higher-limit obstruction survives in the anomaly, comparison, or coherence degrees. It is stronger than checking only degree three.

Applying this equivalence to the actual coherent datum in (9) proves (1). Applying it to comparisons and their coherences gives the corresponding marked comparison statement. Uniqueness here is the usual uniqueness of a descended object together with its entire descent identification; global gerbe automorphisms and the indicated comparison torsors are retained.

The class is (2): restriction to \(S\) gives the supplied class, and restriction is injective on three-local positive cohomology because transfer after restriction is multiplication by \(d\). Stable restriction and the Mackey formula show that the normalized transfer in (2) has that restriction.

One can also express the construction by the ordinary additive norm of gerbes. In the next display all gerbes are localized as in (4). The double-coset formula and the coherent comparisons above give

\[
\begin{aligned}
\operatorname{res}_P^\Gamma N_S^\Gamma(\mathcal A_S)
&\simeq
\bigotimes_{[x]\in P\backslash\Gamma/S}
N_{P\cap xSx^{-1}}^P\!\left(
\operatorname{res}_{P\cap xSx^{-1}}^P\mathcal A_P\right)\\
&\simeq
\mathcal A_P^{\otimes d}.
\end{aligned}
\tag{12}
\]

The second step is the ordinary projection formula: the norm of a restricted gerbe is its tensor power by the covering degree. The sum of the displayed degrees is \(d\). Inverting that power in the three-local Picard groupoid is another form of the descent construction. Equations (10)–(11) supply a cochain proof, so (12) is not an appeal to a norm for a generalized cohomology theory.

## Comparison and operator scope

For (3), form the difference gerbe \(\mathcal D=\mathcal A_{\Gamma,(3)}\otimes\mathcal L^{-1}\). Its restriction to \(S\) has zero class. Transfer injectivity gives \([\mathcal D]=0\) on \(B\Gamma\), so a global trivialization exists. Pull it back through the recorded descent equivalences. This chooses one coherent family of comparisons with the actual local categories, rather than unrelated trivializations on different abelian subgroups.

The possible global comparison classes form the usual \(H^2(\Gamma;A)\)-torsor. Transgression of a chosen comparison aligns the ordinary inertia gerbes, compatibly with conjugation. Its double transgression has the corresponding mapping-class naturality. On a finite three-subgroup, (5) returns the comparison and trivialization classes to actual \(U(1)\) phases. In particular, a residual row character has finite three-power image; a character of a three-group valued in the prime-to-three kernel of localization is trivial. Thus localization cannot hide an extra physical row character.

For the monomial Spin envelope in the current application, the [anomaly class comparison](odd-gso-anomaly-transfer.md#combined-three-primary-conclusion) on every three-subgroup identifies the descended ordinary anomaly class with the restriction of \(\lambda\). Stable transfer then gives a global ordinary gerbe comparison as in (3), without asserting nonsolvable orbifold regularity.

This is a categorical choice of common anomaly normalization. It is not yet an equality of specified trace sections or of chosen matrix implementers. To apply [wreath phase rigidity](wreath-phase-rigidity.md), the geometric realization must be compared with the actual centralizer operators in the single-inertia gauge induced by this common comparison, including the rotation operator and literal multiplication cocycle. The current toral benchmark is the half-phase gauge

\[
C_g(h)
=e^{-\pi i\langle v_g,v_h\rangle}\,\phi^K_g(h),
\qquad
C=e^{-\pi i\langle v,w\rangle}K
=e^{\pi i\langle v,w\rangle}F.
\tag{13}
\]

Its multiplier includes the coboundary and carry terms of this half phase. Replacing it by the full \(F\)-to-\(K\) correction would give the wrong operator normalization. This note proves neither that the geometric operator uses (13) nor that its normalized trace is the prescribed spectral class. Those are the separate [toral comparison](toral-sigma-differential-comparison.md) and physical operator gates.

Once those gates supply literal multiplier and rotation agreement, the descended comparison provides the required single ambient-natural family. Local character laws then follow from comparing actual implementers in the aligned gauge, and the finite wreath theorem applies. No additional class-transfer or gerbe-descent obstruction remains at that stage.

All norm and contraction statements here concern ordinary anomaly gerbes represented by ordinary cochains. They do not assert \(N\operatorname{res}=d\) on general \(\operatorname{Pic}(\mathrm{TMF})\) objects, transfer sigma Thom classes, or construct an integral character comparison from categorical equivalence alone.

## Review

The author read the entire saved proof and all thirteen displays, including the complete source-specific restriction argument, and corrected a typographical error in (12). The sole independent reviewer personally read the entire proof and all thirteen displays, checked the primary-source restriction and conjugation argument, and returned **PASS**, requesting only the explicit based-mapping formulation of vacuum rigidification now included above. The author reread the final saved proof after that clarification. The proof is frozen. No canonical result file is changed by this note.
