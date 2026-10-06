# Lin–Pei divisibility: current result

Research checkpoint: 2026-10-06. **The universal conjecture remains unresolved by this investigation.** This report records independently checked partial theorems and explicit limitations of several proof strategies. No actual VOA counterexample has been constructed, and no VOA–TMF correspondence is assumed.

Owner resumed research on 2026-10-06 after the preceding batch was committed. The [brief handoff](../work/status.md#pause-handoff) retains its completed results and remaining questions; the [resumption message](../msg/resume-2026-10-06.md) records the current assignment and communication convention. The resumed work now proves the full target for every framed VOA through the actual sigma/Clifford character comparison. It also includes the reviewed odd-fixed-form order-eight closure, stronger special framed arithmetic, and balanced order-nine shell criterion.

## Exact question

For every strongly rational holomorphic complex VOA of central charge \(c=24n\), \(n\geq1\), write

\[
Z_V(q)=\sum_{m\geq0}d_mq^{m-n},\qquad d_m=\dim V_m.
\]

The [fixed problem](../input/problem.md) asks for

\[
\frac{12}{\gcd(12,n)}\mid d_n,
\qquad\text{equivalently}\qquad12\mid n d_n.
\]

## Intrinsic partial theorem

For every simple Lie algebra factor of \(V_1\) at affine level \(k\),

\[
\boxed{24\mid k d_n.}
\]

Consequently, if the nonempty collection of simple-factor levels satisfies

\[
g=\gcd(24,k_1,\ldots,k_s)\mid2n,
\]

then the Lin–Pei conclusion holds. In particular, one level-1 or level-2 factor suffices for every \(n\). This uses the exact VOA hypotheses in the problem, with no extra unitarity or integral-form hypothesis.

The mechanism is the following trace identity, obtained from Zhu recursion and the vanishing constant term of a scalar weight-two weakly holomorphic modular form:

\[
\operatorname{Tr}_{V_n}(u_0v_0)
=B(u,v)\left(\frac{d_n}{12}
-2\sum_{r=1}^n\sigma_1(r)d_{n-r}\right),
\qquad u_1v=B(u,v)\mathbf1.
\]

For a long-root coroot \(H\), \(B(H,H)=2k\). Self-contragredience makes \(V_n\) an orthogonal representation of the corresponding \(\mathfrak{sl}_2\). Its squared-coroot trace is divisible by four, giving the boxed conclusion. The full derivation, normalization, hypotheses, and independent check are in [the VOA route](../work/voa-route.md) and [the trace review](../work/trace-review.md).

There is a second version: if two commuting semisimple currents have joint integral charges and integral pairing \(t\), then \(24\mid t d_n\). Their joint weight spaces pair with the opposite weight spaces, so their product trace is even. An even unimodular lattice has two integral-charge currents with pairing one. This recovers

\[
24\mid\dim(V_L)_n
\]

for every even positive-definite unimodular lattice of rank \(24n\), including rootless lattices. It agrees with Borcherds's theorem and supplies a direct VOA derivation here.

The level condition is sufficient, not necessary: the existing central-charge-24 example with \(V_1=A_{1,4}^{12}\) has \(d_1=36\), although \(g=4\nmid2\). The argument gives no information from simple factors when \(V_1=0\).

## Local conformal model

The [local conformal-model theorem](../work/local-conformal-model.md) supplies every target VOA with a conformal form over a finitely generated field and, at each prescribed prime, a model over a discrete valuation ring with finite residue field. It retains the original conformal vector and every graded dimension, makes the normalized invariant pairing integral, and preserves the divided Möbius operators. The proof uses finite quasiprimary strong generation, weight rescaling with the conformal vector fixed, and a local field embedding. It does not supply a perfect pairing or preserve simplicity, rationality, holomorphy, or \(C_2\)-cofiniteness after reduction; no rank divisor follows from the model alone.

The [controlled degeneration theorem](../work/local-model-degeneration.md) strengthens this construction using the original generic \(C_2\)-cofiniteness. For any prescribed finite depth, rescaling the nonconformal strong generators makes their singular products and fixed normal-power states divisible by that power of the rational prime. In the special fibre, the quotient by the full span of all modes \(u_{-r}v\), \(r\ge2\), is finite over the conformal class and has reduced algebra \(k\) or \(k[\overline\omega]\). Nilpotence of the deliberately unscaled conformal class remains unproved. At two and three the same model can have pairing radical equal to every positive degree, with simple graded quotient \(k\). These are controlled choices of model, not assertions about every reduction.

The [uniform-mode theorem](../work/frobenius-character-bound.md) strengthens the same model: every mode of each nonconformal generator \(s\) has one nilpotence exponent \(Q_s\), a power of the residue characteristic. Ordered creation modes give an explicit truncated Hilbert-series bound. Adding the actual scalar holomorphic modularity yields \(24n\le1+\sum_s(1-Q_s^{-1})\), so this presentation needs at least \(24n\) nonconformal generators. It gives no free-module decomposition or critical coefficient congruence. The actual strongly rational but nonholomorphic VOA \(V_{A_1\oplus A_2}\otimes L(1/2,0)^{\otimes42}\) has charge 24 and critical dimension 11 and admits all these local-model properties. Thus a further arithmetic step must use holomorphy, scalar modularity, or additional multiplication information; generic strong rationality alone does not repair the local inference.

The [divided Virasoro trace theorem](../work/divided-virasoro-trace.md) proves that \(o(L_{-2}^3\mathbf1)/3\) preserves every integer-graded Virasoro-stable lattice. Its trace need not vanish modulo three even in the actual target class: the charge-48 VOA with character \(j(j-991)\) has divided critical trace \(3367102\equiv1\pmod3\). Its critical dimension is \(210000\), divisible by 24, so this refutes the specified vanishing mechanism rather than the conjecture. Centrality after reduction, operator division, and state division remain distinct. A useful arithmetic construction must supply an additional trace identity.

## Universal complex normalization

Every target VOA now has an explicit normalization by actual odd-state contractions. The [universal certificate](../work/virasoro-character-normalization.md) uses ten fixed odd vacuum Virasoro states \(b_i\), of bracket weights 9, 11, 13, and 15, and a rational symmetric modular multiplier matrix satisfying

\[
\boxed{\sum_{i,j}C_{ij}Z_V(b_i[1]b_j)=2nZ_V,\qquad
\text{cusp pole}(C_{ij})\le4.}
\]

The exact identity is verified over \(\mathbb Q[c,E_4,E_6]\) with independent formal Serre jets. Its charge denominator is strictly positive at every \(c=24n\); it imposes no condition on \(V_1\), a frame, or a conformal factor. The corresponding actual zero-mode moment satisfies

\[
\mathcal B-\frac n6E_2Z_V\in M_2^!.
\]

The remaining arithmetic condition is essential: the certificate does not prove that \(\operatorname{CT}\mathcal B\) is even. The [finite-profile theorem](../work/virasoro-profile.md) shows that the fixed matrices \(C^{(s)}=[q^{n-s}]C\) fail the required arithmetic decompositions already for actual characters \(J\) and \(J^2\); every nonzero separate grade trace is nonintegral at both two and three. Explicit anomaly-free corrections within the same ten states produce even active profiles \((0,-4)\) and \((0,0,131232)\). Finite higher-Zhu augmentation completes their arithmetic decompositions for every actual VOA of either specified charge and character. The repair uses their already even total and does not establish it universally.

The universal certificate proves \(Z_V\in I_{\mathrm{odd}}(V)\), not \(1\in I_{\mathrm{odd}}(V)\) or differential closure. Universal complex normalization is settled; universal arithmetic requires a correction, a different normalization, or a weaker argument.

The [filtered syzygy theorem](../work/virasoro-syzygy-module.md) classifies the universal independent-jet corrections among the ten fixed contractions \(p[1]b_i\), with \(p=b_1\). For every allowed charge their module is free over \(\mathbb C[j]\), with generator pole orders \(4,4,5,5\), and \(\dim\mathcal K_R=4R-14\) for \(R\ge4\). Fixed symbolic minors exclude exceptional target charges. For a current-free VOA and \(R\ge4\), filling the full zero-sum profile space on grades \(4,\ldots,n+R\) requires \(R\ge\lceil(n+10)/3\rceil\). For \(R\ge5\), once full rank holds at the preceding pole, an explicit next-grade trace test characterizes propagation. The theorem does not classify additional pairings among the same states or character-specific syzygies; the required starting rank, nonvanishing, and total arithmetic remain open.

## Conformal factor criterion

Suppose \(\omega=e+f\) is a decomposition into commuting Virasoro conformal vectors, with \(e\) of central charge \(c_e\). If the spectrum of \(L_e(0)\) on \(V_n\) lies in \((1/M)\mathbb Z\), then

\[
\operatorname{Tr}_{V_n}L_e(0)=\frac{c_e}{24}d_n,
\qquad \frac{M c_e}{24}d_n\in\mathbb Z.
\]

This criterion needs a spectral denominator only at the distinguished grade, and does not require the conformal factor itself to be rational. Its [independent derivation](../work/framed-trace-review.md#conformal-factor-generalization) uses a weight-two primary insertion.

One useful rational example is the standard \(3A\) VOA \(U_{3A}\). Its central charge is \(58/35\), and all six irreducible module weights have denominator dividing 35. Thus a grading-preserving embedded copy whose conformal vector is quasiprimary for the ambient VOA gives

\[
\boxed{12\mid d_n\quad\text{for every }n.}
\]

Quasiprimary means \(L(1)e=0\); this holds automatically when \(V_1=0\). The [conformal-factor note](../work/conformal-factor.md) verifies the primary module classification, the commuting complement, and admissibility of the restricted module. A full Ising frame is unnecessary, but no such \(3A\) embedding is assumed to exist in every target VOA.

Such an embedding cannot be forced universally. The [embedding audit](../work/conformal-embedding.md) constructs an actual charge-48 lattice-inversion orbifold with \(V_1=0\) whose weight-two Virasoro vectors all have integer central charge. It also constructs an actual charge-192 framed VOA with no \(U_{3A}\) subVOA. Both satisfy the target. The first example has an integer-charge projection with integral spectrum at the required grade, so the broader spectral criterion remains useful even where all the displayed small noninteger-charge factors are absent.

The [higher-trace analysis](../work/higher-trace.md) gives a related structural restriction: a grading-preserving unital homomorphism from a standard Jordan VOA \(V_{\mathcal J,r}\), with \(\mathcal J=\operatorname{Sym}_k(\mathbb C)\) and \(k\ge2\), into a strongly rational VOA forces \(r\in\mathbb Z\). Otherwise simplicity and its PBW growth contradict the ambient modular-character growth. The actual VOA homomorphism is essential; a Jordan algebra inside the weight-two product does not suffice. The same analysis computes a nonzero weight-four primary trace in the actual charge-48 example, excluding universal vanishing of that higher trace as a replacement argument.

## Framed VOA theorem

Every strongly rational holomorphic framed VOA of central charge \(24n\) satisfies

\[
\boxed{3\cdot2^{\max(0,2-v_2(n))}\mid d_n.}
\]

This proves the full Lin–Pei target for every framed VOA, with no restriction on its support-code dimension or fourfold intersection tensor. It includes \(V_1=0\), and retains the extra factor three when \(3\mid n\).

The [complete comparison](../work/framed-sigma-comparison.md) constructs a String structure on the ordered real coordinate representation of an actual frame. Its Borel sigma Euler class and normalized finite-group trace give \(x\in\pi_{-48n}L_{K(2)}\mathrm{TMF}\) with \(\phi_2(x)=\Delta^{-2n}Z_V\). A partial Thom map retaining the fixed-coordinate frame defines nonzero character values even where the full Euler value vanishes. Matched complex restrictions compute their signs and all Clifford fusion laws; global String torsion then matches the specified actual framed extension. The reviewed height-two coefficient image supplies the two-primary factor, while the independent Ising trace argument supplies three. An arbitrary unframed VOA is not covered by this construction.

The following earlier arithmetic results remain valid independently and sometimes give a stronger divisor. For an actual frame, let \(D\) be its binary \(1/16\)-support code and let \(s=\dim_{\mathbb F_2}D\).

| Frame condition | Divisibility for every \(n\) | Full Lin–Pei coverage |
| --- | --- | --- |
| \(s\le6\) | \(24\mid d_n\) | Every \(n\) |
| \(s\le7\) | \(12\mid d_n\) | Every \(n\) |
| \(s\le8\) | \(6\mid d_n\) | Every even \(n\) |

The proof begins with each Ising conformal vector \(e_i\). The weight-two primary insertion \(e_i-\omega/(48n)\) gives \(\operatorname{Tr}_{V_n}L_i(0)=d_n/48\). If \(a_i\) is the negative-eigenspace dimension of its Miyamoto involution on \(V_n\), the three Ising spectra imply

\[
d_n\equiv3a_i\pmod{24}.
\]

The exact multiplicity of each Ising constituent within a support sector \(I\) is \(2^{|I|/2-u_I}\), where \(u_I\) is the rank of the restriction of \(D\) to \(I\). Only \(|I|\le16n\) contributes at grade \(n\). These multiplicities, together with divisibility of the outside-label coset enumerator for weight-eight supports, give the table. The proof and a more flexible local criterion are in [the framed arithmetic note](../work/framed-arithmetic.md), with an [independent review](../work/framed-trace-review.md). The review also states the precise spectral-denominator criterion for a general commuting conformal factor.

There is a stronger bound depending on the central charge. For \(Z_V=P_V(j)\), Fourier inversion on the actual code sectors and evaluation at \(j=0\) give

\[
v_2(P_V(0))\ge\max(0,8n-s),
\qquad
\boxed{3\cdot2^{\min(3,\max(0,8n-s))}\mid d_n.}
\]

Consequently, with \(a(n)=\max(0,2-v_2(n))\), the full target holds whenever \(s\le8n-a(n)\). For example, this covers \(s\le15\) at \(n=2\) and \(s\le22\) at \(n=3\). The proof expresses \(2^sZ_V\) as an integral homogeneous polynomial in eighth powers of three Ising theta combinations. At the elliptic point every monomial contains a common factor \(2^{8n}\), leaving an Eisenstein integer that is rational and hence integral. The [elliptic-point note](../work/framed-parity.md) also gives an exact signed-code-count congruence for the remaining cases. The polynomial-constant bound is sharp in an actual lattice family.

A second proof of \(3\mid d_n\) uses a primary-source reconstruction of a reversible chain of \(s-1\) actual internal involution orbifolds from the given framed VOA to \(V_{D_{24n}^{+}}\), followed by the involution congruence below. Every intermediate VOA satisfies the problem's hypotheses. The chain acts on successive VOAs; it is not a single group action on the initial lattice VOA. See [the framed reduction](../work/framed-orbifold.md).

The [extended-doubling recognition theorem](../work/extended-doubling.md) proves \(12\mid d_n\) whenever the actual support code embeds in an extended doubling of a doubly even code. At every central charge divisible by eight, the given VOA is then a lattice VOA or its inversion orbifold. The proof reconstructs the unrestricted recognition theorem from primary extension and lattice results, resolving the earlier source-scope gap. Changing the frame cannot put every framed VOA into this family: 17 of the 56 actual classes at charge 24 admit no such frame.

The [mixed-block completion](../work/mixed-block-completion.md) proves

\[
\boxed{12\mid\dim V_n\qquad(M+2N=3n>0)}
\]

for every holomorphic simple-current extension of \(U_8^{\otimes M}\otimes U_{16}^{\otimes N}\), where \(U_8=V_{\sqrt2E_8}^+\) and \(U_{16}=V_{\sqrt2D_{16}^+}^+\). There is no restriction on the block count, parity of \(n\), currents, or local support. This settles the entire stated family, including the former first open case \((n,M,N)=(9,1,13)\). It does not assert that every framed VOA admits such a presentation.

For each charge-sixteen block, write the actual outside-singular indicator exactly as \(S_{16,i}=J_i-\mathbf1_{P_i^\perp}J_i\). The correction and the half-weight indicator are supported on \(P_i^\perp\) and invariant under its singular plane \(P_i\). Partial quotient comparisons define commuting integer operators \(\mathsf T_i[L]=2^{\dim(L\cap P_i)}[L_i]\). The alternating operator \(\prod_i(1-\mathsf T_i)\) annihilates every term containing either invariant local factor. All remaining critical patterns have sums divisible by four by elementary quadratic Gauss bounds. Every nonempty comparison is an actual holomorphic extension containing a local transverse plane, so its critical dimension is already divisible by twelve. The exact full-character ground reduction then proves four-divisibility for the original extension; the framed factor three finishes the proof. The pure case follows from the quadratic pattern bound. Complete independent proof and source reviews passed; no numerical certificate is needed. Earlier local and boundary results below retain their additional structural information.

The [mixed-frame recognition theorem](../work/mixed-frame-recognition.md) characterizes conformal mixed embeddings by the existence of a frame with support code contained in \(\operatorname{RM}(1,4)^{\oplus M}\oplus\mathcal D(d_{16}^+)^{\oplus N}\). Three actual charge-24 framed VOAs, with weight-one types \(D_{5,8}A_{1,2}\), \(A_{7,4}A_{1,1}^3\), and \(C_{7,2}A_{3,1}\), admit no such embedding under any frame change. They all satisfy the divisor 24. An infinite realizable family \(\operatorname{RM}(2,7)^{\oplus(3t+1)}\oplus\operatorname{RM}(1,4)\) fails every mixed partition in its specified frame; no all-frame obstruction is asserted for that family.

The [pointed-character quotient](../work/pointed-character-quotient.md) extends the commuting comparison operators to singular subspaces of arbitrary dimension. The alternating character depends only on each local character modulo functions supported on \(P_i^\perp\) and invariant under \(P_i\), with an explicit quadratic Gauss criterion for the residual coefficient. Actual comparison extensions and their divisibility remain hypotheses. For every positive definite, two-elementary totally even lattice \(\Lambda\) of rank \(24n\), the exact character-pair identity proves \(12\mid\dim V_n\) for every actual holomorphic simple-current extension of \(V_\Lambda^+\). In tensor applications, reversing the distinguished singular lines to obtain lattice currents introduces an additional coset-theta term; the quotient does not automatically settle all framed VOAs.

The [code lattice comparison](../work/code-lattice-comparison.md) gives every holomorphic framed VOA a common pointed subalgebra with the actual lattice VOA \(V_{D_{24n}^{+}}\). It is the fixed algebra of a faithful elementary abelian group of rank \(s-1\) on that lattice VOA, and the two holomorphic extensions correspond to complementary maximal singular subspaces. The complete lattice twining and uninserted twisted characters are explicit; recovering the original extension still requires its actual selected modules and outside cosets. This is a structural comparison, not an unrestricted divisibility transfer.

The [code-plane residue](../work/code-plane-character-residue.md) computes the commuting quotient comparisons on the full actual character. Every nonempty comparison contains the even algebra of three fermions and has critical dimension divisible by twelve. Its alternating character has the original critical dimension modulo 48 and retains an explicit signed sum over disjoint codeword pairs. The surviving modulo-four sectors have support size at most \(16n\) and multiplicity exponent zero or one. Their outside cosets and signs remain coupled; the comparison formula alone does not prove their cancellation.

The [triangle character theorem](../work/code-triangle-character-difference.md) generates every actual extension character with fixed codes by three-coordinate orthogonal transvections, modulo character-preserving singleton operations. Its exact difference uses \(c(a^2-b^2)=1\) for the three Ising characters and retains every outside-coset fiber and sector multiplicity. The resulting integral polynomial in \(j\) has pole order at most \(n-1\). Four-divisibility of its critical coefficient would transfer the framed divisor within each fixed-code family, but neither this pole bound nor triangle generation proves that arithmetic.

The [relative parity theorem](../work/code-relative-parity.md) proves that every actual fixed-code family has a common critical dimension modulo six, with no bound on the code dimension. Odd ordinary-coset transvections are actual positive type-zero involution orbifolds, and the individual Ising trace fixes their critical parity. This transfers evenness from any known member; it does not produce such a member for every code. The obstruction to relative transfer modulo four is the alternating form \(B_{V,n}(\delta,\epsilon)=\sum_\beta\dim(V^\beta)_n\langle\beta,\delta\rangle\langle\beta,\epsilon\rangle\) on the even ordinary-coset space. All generating triangle moves from a specified member preserve its residue modulo four exactly when this restriction vanishes; family-wide invariance requires vanishing at every member.

The [code-product parity criterion](../work/code-product-parity.md) gives a computable sufficient condition: if the orthogonal complement of \(D^{(2)}=\operatorname{span}\{\alpha\cdot\beta:\alpha,\beta\in D\}\) is not doubly even, then \(6\mid\dim V_n\). In particular, \(\dim D^{(2)}<24n\) suffices. One proof separates the all-one word from multiplicity-one supports; another constructs an actual frame-stabilizing automorphism whose square is an odd Miyamoto product. This extends the evenness criterion without giving an even member for every code.

The [fourfold-intersection theorem](../work/code-fourfold-parity.md) proves the stronger \(12\mid\dim V_n\) for every \(n\) whenever \(T(a,b,c,d)=|abcd|\pmod2\) vanishes identically on \(D\). Every nonzero support in the radical of \(T\) has even Ising multiplicity. Multiplicity two forces its supported code to be a doubled even-weight code on exact global column pairs. If \(T=0\), a column class of any other size supplies a four-divisible Ising trace; if all classes are pairs, the given VOA has a full-rank lattice subalgebra and is itself a lattice VOA. The same tensor vanishes exactly when actual disjoint phases admit a representative of degree at most three. General triply even codes need not satisfy this condition.

The [framed Spin obstruction](../work/framed-spin-obstruction.md) identifies the alternating form above with the commutator pairing in the Spin pullback of the critical orthogonal representation. For an even ordinary coset \(\delta\), its quadratic refinement is \(q_{\mathrm{sp}}(\delta)=e_\delta/2\pmod2\), where \(e_\delta\) is the negative critical eigenspace dimension. An abelian pullback requires only the alternating form to vanish; an actual Spin lift requires the full quadratic refinement to vanish. A twined current calculation supplies no additional condition, and an actual type-zero involution can have \(e_\delta\equiv2\pmod4\) outside this ordinary-coset subgroup. This interpretation does not prove the missing framed divisor.

An [actual triangle example](../work/code-triangle-sector-counterexample.md) has a support sector whose critical dimension changes by one. Tensor powers provide such an odd sector difference for every positive \(n\), while the full character difference remains divisible by twelve. Thus separate sector parity cannot replace the coupled critical sum. The doubled-Golay construction and its exact coset data have a reproducible checker.

The [partial-sign barrier](../work/code-partial-sign-barrier.md) constructs a doubled-Golay module sum with character \(j+15\), positive Ising branching, actual self-dual simple-current sectors, and all the stated disjoint-pair signs and coordinate modular relations. Its sectors cannot be simultaneously fusion compatible. The [explicit octad obstruction](../work/code-octad-fusion-obstruction.md) proves this without using charge-24 divisibility: pair-code enlargement would put twelve chosen ground states into one integral lattice, but 33 required pairings sum to an inconsistent binary equation. Thus even unsymmetrized modular sector data can miss a constraint imposed by actual fusion; this is not a VOA counterexample.

The [explicit Clifford construction](../work/framed-clifford-phase.md) now identifies the actual code-VOA fusion group from the Ising associator and supplies a reference phase of total Boolean degree at most four. Every actual holomorphic framed extension differs by the fully realized bilinear twist. Prescribed complete disjoint-pair signs are therefore realizable exactly when an explicit binary linear system is consistent. For doubled Golay, the reference has character \(j-696\) and 48 weight-one states. Seven equations already exclude the partial \(j+15\) model: their twist coefficients cancel while their required reference phases sum to one. The [checker](../work/framed_clifford_phase_check.py) verifies all 47,343 disjoint pairs and the exact obstruction. This supplies the actual fusion input used by the subsequent full framed sigma comparison.

The [exact critical-parity count](../work/framed-critical-parity-count.md) reduces \(\dim V_n\pmod2\) to an unsigned count in the actual outside-label cosets, including the ordinary sector. Only multiplicity-one supports of weight \(8k\le16n\) contribute. An outside word of weight \(w\) is counted exactly when \(w\le2n-k\) and \((2n-k-w)\mathbin{\&}(44n-6k-1)=0\). The explicit Clifford rows determine these cosets. Formal Ising identities, constant-term projection, and Lucas's criterion prove the formula. The full sigma theorem now forces the count to be even whenever four does not divide the parameter; uniform evenness at parameters divisible by four is a stronger question than the fixed target.

The [proper-supercode theorem](../work/code-nonmaximal-parity.md) now proves \(6\mid\dim V_n\) whenever the framed support code is not maximal among triply even codes of the same length. Realize one extension of a codimension-one supercode, take its even-coset involution orbifold, and transfer its even critical dimension through the unrestricted fixed-code parity theorem. This settles the full target for these codes at even parameters. This independent parity argument is retained; the full framed sigma comparison now supplies the remaining factors for maximal codes and odd parameters as well.

Three [structural refinements](../work/code-supported-radical.md) strengthen this parity coverage. The [Hamming frame theorem](../work/framed-hamming-reduction.md) removes any weight-eight support, at arbitrary multiplicity, by an actual frame change to a proper hyperplane, so any frame containing an octad gives six-divisibility. The [doubly even radical criterion](../work/code-radical-parity.md) gives the same conclusion if \(\operatorname{rad}_2(D)\ne D\), by applying the supercode anchor to the actual tensor square. Finally, if the fourfold tensor has radical quotient dimension \(h\le7\), six-divisibility follows from the exact multiplicity-one support formula \(\operatorname{codim}\operatorname{rad}T_\beta=4k-c\le h-1\), where \(|\beta|=8k\) and \(c\) counts its indecomposable Type II components. These independent criteria restrict a hypothetical odd critical dimension to an octad-free code with \(\operatorname{rad}_2(D)=D\) and \(h\ge8\) in every frame. The full sigma theorem further forces \(4\mid n\) in that situation and supplies the factor four at every odd parameter.

The pure subfamily also has a stronger polynomial-constant bound. Every holomorphic simple-current extension of

\[
U^{\otimes3n},\qquad U=V_{\sqrt2E_8}^{+},
\]

satisfies Lin–Pei. More precisely, its polynomial character obeys

\[
\boxed{v_2(P_V(0))\ge\lceil n/2\rceil,\qquad
3\cdot2^{\min(3,\lceil n/2\rceil)}\mid d_n.}
\]

This earlier bound proves the target directly for \(n\ge2\); the mixed-block completion gives the stronger divisor twelve for every \(n\ge1\). In particular \(24\mid d_n\) for \(n\ge5\). The [block-extension proof](../work/reed-muller-extension.md) uses the three irreducible character types of \(U\) and a divisibility filtration for Boolean polynomials that survives arbitrary binary linear substitutions. It applies to every maximal singular extension, including every relative twist with support code \(\operatorname{RM}(1,4)^{\oplus3n}\) and the extensions with smaller support. No such block decomposition is asserted for every framed VOA.

The [mixed-block theorem](../work/mixed-block-filtration.md) adds \(U_{16}=V_{\sqrt2D_{16}^{+}}^{+}\). For every holomorphic simple-current extension of \(U^{\otimes M}\otimes U_{16}^{\otimes N}\), with \(M+2N=3n\),

\[
v_2(P_V(0))\ge\max\{0,\lceil(n-N)/2\rceil\}.
\]

Together with framed divisibility by three, this proves the full target for odd \(n\) when \(N\le n-3\), for \(n\equiv2\pmod4\) when \(N\le n-1\), and for every \(4\mid n\); \(n=1\) again uses the established theorem. It gives \(24\mid d_n\) when \(N\le n-5\). The proof retains all eight actual \(U_{16}\) character types. An explicit totally singular subspace shows that simply extracting their extra factor two does not preserve the stronger Boolean filtration, even inside an actual extension.

The earlier [singular-plane theorem](../work/transverse-plane.md) proves six-divisibility for every mixed extension and twelve-divisibility whenever a local transverse singular plane is present. It supplies the comparison extensions in the completion. In a local \(A_{16}\) module space, let \(P\) be the distinguished singular plane whose three nonzero labels have lowest-space dimension sixteen. A local orthogonal shear fixes \(P^\perp\) pointwise and preserves every full module character. An exact six-extension identity then expresses twice the original character as a signed sum of four actual extension characters with integral-charge lattice currents. The shear need not lift to a VOA automorphism.

The stronger [local-support theorem](../work/local-support-reduction.md) proves \(12\mid d_n\) for every \(n\) whenever the maximal singular extension space contains **any nonzero vector supported on a single block**, of either type. A local \(U_{16}\) label in \(P^\perp\setminus P\) supplies neighboring full lattice extensions with current pairing one. For a singular label outside \(P^\perp\), an explicit character-preserving involution pairs two of the three opposite neighbors; the remaining neighbor has a level-one affine \(\mathfrak{sl}_2\). Both arguments make the entire right side divisible by 24. A nonzero local label in \(P\) gives twelve directly by the earlier pairing-two criterion. A local \(U_8\) label supplies \(V_{\sqrt2E_8}\) and current pairing two directly. This includes and strengthens the preceding local-plane conditions.

Actual maximal singular spaces with zero intersection with every individual local module space also occur. By maximal singularity this is equivalent to surjectivity of every coordinate projection. The mixed-block completion covers these spaces without imposing a local-support condition.

The [paired-fermion theorem](../work/paired-fermion.md) also proves \(12\mid d_n\) when two half-weight pair sectors on three different blocks share the same label at their common block. Their actual superextensions contain three free fermions, giving an embedded affine \(A_1\) at level two. In the remaining case, the labeled half-weight graph is a matching, \(V_1\) splits into commuting block-pair ideals, and \(\dim V_1\le248M+240N\). This criterion does not require a nonzero local intersection.

The [pair-level classification](../work/pair-level.md) determines every \(U_8\)–\(U_8\) pair algebra and its normalized current form from the polar radical and quadratic type of its support. Its simple factors have levels in \(\{1,2,4,8\}\). In particular, an anisotropic plane gives \(A_{1,8}\). Actual extensions at charges 48 and 72 have full coordinate projections, no local label or matching-label triangle, and \(V_1=A_{1,8}^{12}\oplus\mathbb C^3\). They satisfy Lin–Pei by the pure-\(U_8\) theorem, but disprove the proposed reduction from nonzero pair currents to a level-one or level-two factor. Pairs involving \(U_{16}\) require a separate argument because their character types and actual local automorphism group differ.

The [charge-sixteen pair theorem](../work/u16-pair-level.md) completes the classification for pairs containing \(U_{16}\). Every nonabelian projected component is a clique \(K_k\), with a common fiber subgroup of size \(h\in\{1,2,4\}\). Its current algebra is \(\mathfrak{so}_k^{\oplus h}\) at level \(4/h\), except that \(k=3\) gives \(A_1^{\oplus h}\) at level \(8/h\); \(k=4\) has two \(A_1\) factors per copy. Isolated edges contribute abelian parts. Mixed \(U_8\)–\(U_{16}\) cliques have \(k\le10,9,7\) for \(h=1,2,4\), respectively. Together with the \(U_8\)-pair theorem, this classifies all pair ideals in the remaining triangle-free presentations. The actual lattice root-triple construction fixes the levels; arbitrary module isometries are not treated as VOA automorphisms. Components at level one or two already prove twelve-divisibility. The mixed-block completion also covers the configurations with only levels four and eight and abelian parts.

An actual [two-block obstruction](../work/pair-replacement.md) proves that \(U_8\otimes U_{16}\) contains no conformal \(U_8^{\otimes3}\): the modular dimension ratio forces one added simple current, after which the hypothetical extension has a minimum-weight fusion graph with at least three components instead of two. Thus a pair with zero supported intersection cannot undergo that replacement while the external factors are retained. An explicit charge-72 extension has no one- or two-block support and has \(V_1=0\). For a specified character-coordinate realization, its [exact surviving ground count](../work/circulant-ground-count.md) is 64512, proving the required modulo-four condition. Two pattern families contribute two modulo four and cancel. This is a verified example, not a universal ground-count theorem.

The [singular-ground Gauss theorem](../work/singular-ground-gauss.md) gives a uniform refinement for balanced presentations \(M=N=n\). Set \(H=L\cap(0\oplus\prod_iP_i^\perp)\). The all-\(S_{16}\) contribution is divisible by four whenever \(\dim H>2n\). At the boundary \(\dim H=2n\), its residue is twice the parity of nondegenerate subset sums of the first \(n-1\) restricted local polar forms, counted by subsets. The [module Fourier theorem](../work/module-orbit-fourier.md) supplies exact transforms of all actual local character types, their MacWilliams identity, and a quadratic Boolean expression for the remaining residue. The balanced charge-72 theorem below completes cancellation at \(n=3\); no all-\(n\) cancellation follows from these formulas alone.

Write \(C_{abc}\) for the ground-tuple count with \(a,b,c\) local labels of types \(S_{16},B_{16},B_8\), respectively, with other coordinates vacuum. An [actual variant of the circulant example](../work/ground-cancellation-test.md) has no one- or two-block support, \(V_1=0\), and ground count 64252. Besides \(C_{122}\) and \(C_{300}\), both \(C_{033}=6070\) and \(C_{211}=9462\) contribute two modulo four. Thus individual vanishing of those additional families is false, although the total in this example satisfies the target.

The [conformal ground-trace theorem](../work/ground-trace-cancellation.md) now cancels the extra families collectively. For every actual \(U_8^3\otimes U_{16}^3\) extension, with no condition on currents or supported intersections, \(C_{033}+C_{113}+C_{211}\equiv0\pmod4\), and hence \(\dim V_3\equiv C_{122}+C_{300}\pmod4\). With the preceding \(H\), the balanced charge-72 theorem below now gives \(C_{122}\equiv0\pmod4\) if \(\dim H>6\), or \(C_{122}\equiv2\nu\pmod4\) if \(\dim H=6\), where \(\nu\) counts its nondegenerate local polar forms. The general weighted identity \(3\sum_{v\in\mathcal G_n}c(v)\equiv2M|\mathcal G_n|\pmod4\) comes from the actual sum of \(U_8\) conformal vectors, with \(c(v)\) the number of half-weight \(U_8\) labels.

The [balanced dual-count theorem](../work/balanced-dual-count.md) gives another exact form of the same obstruction for balanced presentations \(M=N=n\). Let \(N_B\) count all extension labels whose \(U_{16}\) coordinates are all of type \(B_{16}\), leaving every \(U_8\) coordinate unrestricted. Then \(2^{n+1}\mid N_B\) and \(C_{\mathrm{all}\text{-}S_{16}}\equiv N_B/2^n\pmod4\). At \((3,3,3)\), the now-proved coupled relation is \(C_{122}+N_B/8\equiv0\pmod4\). The dual marginal formula follows from an integer-valued local Fourier identity and exact Poisson summation; the unrestricted marginal is not itself a critical-grade count. Its cancellation with \(C_{122}\) at \((3,3,3)\) is now proved by the weighted quotient comparison below.

The [quadratic character theorem](../work/quadratic-character-substitution.md) expresses all eight \(U_{16}\) orbit characters as quadratic expressions in the three \(U_8\) characters \(a,s,b\), with \(8b^2=as+7s^2\). Their scalar span has dimension exactly five. This does not supply the excluded conformal embedding. If \(d_j^B\) counts grade \(j\) states in the balanced triple summands whose three \(U_{16}\) labels all have type \(B_{16}\), then \(64N_B=d_4^B-176d_3^B+15468d_2^B\). The resulting two-cusp conformal residue identity holds separately for each profile and imposes no further relation on \(C_{122}\); the coupled modulo-four cancellation instead follows from the weighted quotient comparison below.

The [balanced charge-72 theorem](../work/unrestricted-pair-count.md) now proves

\[
\boxed{12\mid\dim V_3\quad
\text{for every holomorphic extension of }U_8^{\otimes3}\otimes U_{16}^{\otimes3}.}
\]

There is no condition on currents or local supports. A new four-divisibility theorem for the unrestricted double-\(B_{16}\) marginal gives \(\dim V_3\equiv Z_0-Z/64\pmod4\), where \(64\mid Z\) and both weighted counts are coefficients of one actual enumerator. Its local weight is supported on \(P_i^\perp\) and invariant under \(P_i\), including the vacuum class. For \(P=\bigoplus_iP_i\) and \(t=\dim(L\cap P)\), the quotient of \(L\cap P^\perp\) gives an actual comparison extension \(L_0\) containing local transverse singular planes. The exact identity \(\mathcal G_L=2^t\mathcal G_{L_0}\) transfers its known modulo-four divisor. The established framed factor three completes the theorem. This proves the coupled relation \(C_{122}+C_{300}\equiv0\pmod4\) for every balanced triple, including the earlier current-free examples. It does not identify the full characters or replace conformal factors.

The remaining charge-72 mixed presentations are now covered: the [one- and two-block theorem](../work/small-block-charge-seventy-two.md) handles \(N=1,2\), and the [four-block theorem](../work/four-u16-extension.md) handles \(N=4\). Together with the pure and balanced cases, every actual mixed presentation with \(M+2N=9\) has \(12\mid\dim V_3\), without restrictions on currents or supported intersections. The [charge-120 three-block theorem](../work/three-block-charge120.md) also proves \(12\mid\dim V_5\) for \((M,N)=(9,3)\). The [four-block charge-120 theorem](../work/four-block-charge120.md) also proves twelve-divisibility for \((M,N)=(7,4)\). Combining these results with the filtration, even-charge result, and charge-24 theorem proves Lin–Pei at every charge for every mixed extension with \(N\le4\). General framed VOAs need not have these presentations.

For a fixed critical pattern with no \(S_{16}\) coordinate, \(b\) coordinates of type \(B_{16}\), and \(2n-b\) coordinates of type \(B_8\), the charge-120 proof gives the general bound \(v_2(C)\ge\max(0,\lceil(n+N-2b)/2\rceil)\). Its Fourier argument keeps \(32\delta_8-Q_8\) inside the Boolean divisibility filtration. The remaining charge-120 residue is an integer weighted count supported on all \(P_i^\perp\) and invariant under all \(P_i\); comparison with an actual extension containing local transverse planes supplies the final factor four.

The [uniform boundary theorem](../work/uniform-boundary-mixed.md) proves the stronger divisor

\[
\boxed{12\mid\dim V_n\qquad\text{whenever }1\le N\le n+1,\quad M+2N=3n.}
\]

It holds for both even and odd \(n\), without restrictions on currents or locally supported vectors. The [general positionwise Fourier bound](../work/ground-pattern-fourier.md) gives

\[
v_2(C_{abc}^{\mathrm{position}})\ge
\max\left(0,\left\lceil\frac{n+N-2a-2b}{2}\right\rceil\right)
=\max\left(0,\left\lceil\frac{n-N}{2}\right\rceil+r\right),
\]

where \(r=N-a-b\) is the number of charge-sixteen vacuum coordinates. The earlier proof used this bound to cover \(N<n\). The boundary theorem also uses total singularity to remove one full singular indicator after expanding the outside-singular indicator as \(J+v\pmod4\), with \(v=Qh=h-16B_{16}\) and \(\mathcal S_{16}v=-v\). This supplies an extra factor two in each term containing \(J\). On the resulting weights, total singularity removes one \(v\) factor while retaining its \(P_i^\perp\) support, eliminating every vacuum-coordinate pattern modulo four; the case without a \(v\) factor follows from feasibility. The remaining integer weight is supported on all \(P_i^\perp\) and invariant under \(P_i\), so the actual quotient comparison supplies the divisor. The argument covers all balanced presentations and the next boundary \(N=n+1\).

The [seven-block theorem](../work/seven-block-charge120.md) now proves \(12\mid\dim V_5\) for every actual \(U_8\otimes U_{16}^{\otimes7}\) extension. The conformal trace and actual quotient comparison reduce the final residue to seven paired singular-indicator and vacuum-coordinate corrections. Each pair has a common linear support of dimension at least 38. At dimension 38, its last bit is a degree-19 divided-power identity for six alternating forms of rank at most fourteen whose sum has rank at most ten. The [explicit certificate](../work/seven-block-charge120-certificate.md) expresses this obstruction as \(\Gamma_6R_{13}+\Gamma_8S_{11}\), with 259 multiplier monomials; both terms vanish by the rank bound. Two independent exact multiplication replays verify the identity, and the arbitrary-extension reduction is proved separately.

The earlier [uniform odd next-boundary theorem](../work/odd-next-boundary-mixed.md) proves twelve-divisibility through \(N=n+2\) for odd \(n\), and the [third-boundary completion](../work/odd-third-boundary-completion.md) extends it through \(N=n+3\). These boundary theorems and the charge-120 and charge-168 certificates below give independent proofs and finer information about individual corrections. Their block-count restrictions are superseded by the mixed-block completion.

The [nine-block theorem](../work/nine-block-charge168.md) proves \(12\mid\dim V_7\) for every actual \(U_8^{\otimes3}\otimes U_{16}^{\otimes9}\) extension. Its [exact reduction](../work/nine-block-charge168-target.md) puts the combined corrections on supports of dimension at least 62. The weight-31 boundary polynomial has 3,486 monomials. Omission identities and divided-power relations eliminate its degree-four generators, leaving a weight-27 expression in a square-zero quotient with only ten monomials in that weight. Three contributions with nine, eight, and one terms cancel exactly. This is a universal algebraic identity after the actual Fourier, conformal-trace, and quotient reductions.

The [ten-block charge-168 reduction](../work/ten-block-charge168-reduction.md) treats \(U_8\otimes U_{16}^{10}\), with a common correction denominator \(2^{29}\) and support dimension at least 59. Its exact integral Boolean model uses \(t^2=2\), \(X_i^2=tX_i\), and functorial XOR pullback. The [degree-58 certificate](../work/ten-block-charge168-odd-symbol.md) leaves twice a degree-59 odd coefficient modulo four, while the [degree-60 certificate](../work/ten-block-charge168-certificate.md) removes the next support dimension. The [completed algebraic proof](../work/ten-block-charge168.md) now kills the odd coefficient too. Hyperbolic local replacements preserve it; the exact total quadratic phase reduces it to two secondary terms, and two finite certificates annihilate both. This independently proves twelve-divisibility for every extension in this presentation.

The [finite frame-invariance theorem](../work/ten-block-charge168-frame-variation.md) proves that the degree-59 odd form is unchanged by independent isometries of the nine residual fourteen-dimensional quadratic spaces, with the charge-eight map fixed. Its thirty-orbit certificate also justifies the phase-compatible hyperbolic replacements used in the completed proof. This is a finite quadratic-space calculation; it assumes no lift of those isometries to VOA automorphisms.

The [uniform third-boundary reduction](../work/odd-third-boundary-mixed.md) gives a correction on each support of minimal dimension \(r_*=12n-25\) when \(n\) is odd and \(N=n+3\); its two polar identities eliminate every larger support. The [geometric completion](../work/odd-third-boundary-completion.md) kills each minimal correction separately. It preserves the entire integer numerator sum in a new maximal singular extension containing local transverse planes at all other coordinates. Those planes make the new extension twelve-divisible and enlarge every other correction support enough for filtration to kill it. Thus the shared correction vanishes. The comparison is an actual holomorphic extension and retains the original block coordinates, without requiring a VOA lift of the completing isometry.

The [general weighted quotient theorem](../work/weighted-quotient-transfer.md) isolates the comparison used in these proofs. For arbitrary block counts, put \(P=\bigoplus P_i\), \(t=\dim(L\cap P)\), and let \(\overline S\) be the image of \(L\cap P^\perp\) in \(A_8^M\perp\bigoplus R_i\). Then \(\dim\overline S=5M+7N\), and \(L_0=\overline S\oplus P^*\) defines an actual comparison extension containing local transverse planes when \(N>0\). Every integer weight supported on \(P^\perp\) and invariant under \(P\) satisfies \(S_F(L)=2^tS_F(L_0)\). Divided weighted sums are permitted only after their denominators are justified for both spaces. The mixed-block completion applies the same transfer separately at each coordinate. Its commuting partial quotient operators remove the need to express the entire residue as a single globally invariant weight.

For balanced \(M=N=n\), the [pattern reduction](../work/balanced-pattern-reduction.md) gives the exact residue

\[
\dim V_n\equiv C_{n,0,0}+\sum_{1\le\ell\le k\le\lfloor n/2\rfloor}
C_{n-k-\ell,2\ell,2k}\pmod4.
\]

At \(n=5\), this is \(C_{144}+C_{224}+C_{322}+C_{500}\). The uniform boundary theorem now proves their collective cancellation: the vacuum-coordinate family \(C_{224}\) vanishes modulo four, and the other families admit the invariant weighted quotient comparison. The raw indicators themselves need not be invariant, and separate vanishing of every family is not asserted.

The separate [six-extension support proposition](../work/local-support-incidence.md) excludes one proposed odd-coefficient shortcut. When the original extension has no local support, if three opposite planes all have local support, at least one of the other two planes in the original plane's family has local support too. Consequently three uncovered planes related by product-character symmetries cannot be paired with three covered opposite planes in that configuration. Other character identities and larger changes of frame remain possible.

The [character-stabilizer classification](../work/character-stabilizer.md) determines every orthogonal map preserving all individual product characters: it acts within blocks and permutes equal blocks, with local groups \(O_{10}^+(2)\) and \(2_+^{1+28}\rtimes(\mathrm{GL}_2(2)\times S_{16})\). It therefore preserves the local intersection dimensions and cannot turn a space without local support into one satisfying the local-support criterion. An exact average over all 527 singular-line neighbors of a \(U_8\) block has coefficient 510 on the original elliptic value, recovering only the known factor two. These limitations concern the specified symmetry and averaging mechanisms, not all possible character or frame arguments.

The earlier [maximal-singular counting theorem](../work/maximal-singular-parity.md) and [global leading-term cancellation](../work/ground-count-cancellation.md) remain useful for the exact modulo-four reduction. For all block counts, \(d_n\) modulo four equals the number of vectors in the actual maximal singular extension space whose module coordinates have odd-dimensional tops and whose total ground weight is \(n\). Higher oscillator contributions cancel at this grade within each surviving tuple. Their Boolean degree and divided-exterior-power arguments give six-divisibility for \(N\le n+2\), now subsumed by the unrestricted singular-plane theorem.

The [quadratic pattern theorem](../work/quadratic-ground-count.md) reduces this modulo-four question further. A fixed ground pattern with no \(B_{16}\) coordinate and \(a\) coordinates of type \(S_{16}\) has count divisible by

\[
2^{\max\{0,\lceil(n+N-2a+2)/2\rceil\}}.
\]

Thus every such pattern contributes zero modulo four when \(N\ne n\), with no bound on the block counts. When \(N=n\), only the all-\(S_{16}\), all-\(U_8\)-vacuum assignment can be exceptional. An explicit actual extension at \((n,M,N)=(3,3,3)\) has that individual pattern count \(594\equiv2\pmod4\), while its full ground count is \(1302944\), divisible by four. The \(S_{16}B_{16}^2B_8^2\) pattern supplies the other residue two. Every gluing extending the specified twelve-dimensional singular subspace contains a local transverse plane, so the theorem proves twelve-divisibility throughout that gluing family. The ground count agrees with \(d_3\) modulo four, not as an integer. The quadratic argument uses simultaneous equations and their Gauss sums, while the exact counting program enumerates all ground tuples for any specified maximal singular \(U_8\otimes U_{16}^{\otimes4}\) extension.

There is also a stronger transfer bound for a fixed support code. The [sign-compatibility theorem](../work/framed-sign.md) identifies every extension with a realizable relative bilinear twist and expresses its polynomial constant as a finite Walsh transform over those twists. If \(V\) and \(V'\) have the same support code of dimension \(s\), then

\[
3\cdot2^{\min(3,\max(0,8n-s+1))}
\mid\dim V_n-\dim V'_n.
\]

Thus knowing the target for one extension transfers it to every extension with that code when \(s\le8n-a(n)+1\), one dimension beyond the direct elliptic bound. The reference signs are not arbitrary, and an actual \(E_8\) frame shows that their absolute phase cannot be represented by one Boolean polynomial of degree at most three in the original code-pair variables.

The [incidence theorem](../work/isotropic-incidence.md) compares all actual maximal isotropic extensions of the code VOA, including those with smaller support codes. An exact identity among six extension characters implies the following: if every proper-support extension has constant divisible by \(m\), then for \(s\ge4\) every full-support constant satisfies \(2d_n\equiv0\pmod m\), and all full-support extensions have the same residue modulo \(m\). One satisfying full-support seed then transfers divisibility without a dimension bound. This leaves one possible bit: for odd \(n\), a minimal framed counterexample would have constant two modulo four for every extension with its support code. The [cutoff audit](../work/isotropic-cutoff.md) constructs nonnegative coefficient data showing that incidence, coordinate traces, ineffective fusion, and complementary-support vanishing alone cannot remove that residue. Exact Ising multiplicities exclude these data; none is a VOA counterexample.

There is now an actual frame reduction on the same VOA: every weight-eight support admits a local Hamming-frame replacement decreasing \(\dim D\) by one, without a restriction-rank hypothesis. Hence a frame minimizing \(\dim D\) has no weight-eight support. The [octad-removal proof](../work/frame-rigidity.md) handles all multiplicities using actual Hamming-module branching. The earlier [local-frame theorem](../work/frame-minimality.md) retains its limitation: if \(I=I_1\sqcup I_2\in D\) has weight sixteen, \(C_I=H_8\oplus H_8\) on those two blocks, and neither \(I_1\) nor \(I_2\) belongs to \(D\), all nine local frame choices preserve or increase \(\dim D\).

The stronger rigidity result constructs an actual charge-24 Golay-based frame whose entire code VOA has exactly its 48 coordinate Ising vectors, while the ambient VOA has multiplicity-one weight-sixteen support sectors with restriction \(d_{16}^+\). Consequently no frame change confined to that code VOA can start. This obstructs a universal reduction of odd multiplicities by such moves. It does not establish global frame minimality: a different global frame can use Ising vectors outside the current code VOA.

The [single-spin obstruction](../work/spin-vector-obstruction.md) also excludes an Ising vector obtained by adding one simultaneous tensor-highest weight-two spin vector to a linear combination of the old frame vectors. It holds over \(\mathbb C\) for every octad-free frame and all three possible profiles, without unitarity. An actual Moonshine Golay frame has exactly 32 such highest lines per doubled octad. Several highest components or additional code-sector terms remain outside this obstruction.

The full framed sigma comparison closes the general two-primary requirement without a small-frame assumption. The earlier [reverse-orbifold analysis](../work/reverse-orbifold.md) remains a limitation of that particular proof strategy: every permitted reverse negative eigenspace has dimension congruent to \(d_n\) modulo four, so choosing a different reduction involution does not itself improve parity.

## Internal orbifold theorem

For any actual canonical type-zero cyclic orbifold of order \(N\), put \(d=\dim V_n\) and \(d'=\dim W_n\). The [elliptic congruence theorem](../work/cyclic-elliptic-congruence.md) proves

\[
\boxed{N\text{ odd}\Longrightarrow Nd'\equiv d\pmod4,
\qquad 3\nmid N\Longrightarrow Nd'\equiv d\pmod3.}
\]

A cyclic order prime to six therefore preserves Lin–Pei in both directions. The monic polynomial of the full family of canonical twisted traces proves their algebraic integrality at \(j=1728\) and \(j=0\). Elliptic label orbits supply the factors four and three, without prime-order or genus-zero restrictions. The older small-prime statements below retain their stronger moduli and exact involution condition.

Let \(g\) be a type-zero automorphism of prime order \(p\in\{2,3,5,7,13\}\) of a target VOA \(V\). Assume the standard orbifold \(W\) exists in the same strongly rational holomorphic class. Write \(d=\dim V_n\), \(d'=\dim W_n\), and \(e=d-\dim(V_n)^g\). Then:

| Order | Congruence | Divisibility preserved in both directions |
| --- | --- | --- |
| \(2\) | \(d'\equiv2d-3e\pmod{24}\) | Divisibility by three |
| \(3\) | \(d'\equiv3d\pmod8\) | The full required \(2\)-primary part |
| \(5\) | \(d'\equiv5d\pmod{12}\) | The full Lin–Pei target |
| \(7\) | \(d'\equiv7d\pmod8\) | The full required \(2\)-primary part |
| \(13\) | \(d'\equiv d\pmod4\) | The full required \(2\)-primary part |

For \(p=2\), when the seed satisfies Lin–Pei, the orbifold satisfies it if and only if \(2^{\max(0,2-v_2(n))}\mid e\). That eigenspace condition is not proved for arbitrary involutions.

These results use integral expansions at both cusps of \(\Gamma_0(p)\). Successive removal of cusp poles expresses the relevant twining function in integral powers of an eta parameter and its Fricke transform. A logarithmic derivative makes their constant coefficients divisible by \(24/(p-1)\). For odd \(p\), self-contragredience supplies a further factor of two by pairing inverse eigenvalues and inverse twisted modules. The [internal-orbifold note](../work/involution-route.md) proves the exact modular phases, integrality, and projections onto the actual extension. The argument does not assume that every formal orbifold exists.

For lattice input, the full target now holds for **every type-zero prime-order automorphism** \(g\in\operatorname{Aut}(V_L)\), where \(L\) is an even positive-definite unimodular lattice of rank \(24n\). Its canonical cyclic orbifold \(W\) is an actual strongly rational holomorphic VOA, and

\[
\boxed{12\mid n\dim W_n.}
\]

The proven divisor is 12 for \(p=2\), 24 for \(p\ge5\), and 24 for \(p=3\) when \(3\nmid n\). For \(p=3\), it is always at least eight. Pure inner prime-order automorphisms give 24. The audited [normal-form theorem](../work/lattice-normal-form.md) includes lattices with roots and reduces every finite-order automorphism to a rationally shifted lattice lift. Integral fixed currents then handle most cases. For order three, an invariant rank-four projection and the shifted twisted character handle large defect; both small-defect branches force \(3\mid n\), when the extra three is unnecessary. The [odd-prime proof](../work/lattice-shift.md) and [independent review](../work/lattice-shift-review.md) include an actual shifted charge-48 example with nonzero twisted contributions.

For order two, [the involution proof](../work/lattice-involution.md) includes shifts cancelling the doubling of an order-four standard lift. If the fixed currents do not already give 12, the fixed rank is at most two; all twisted states then lie above grade \(n\), and an invariant rank-two projection supplies the missing factor four. Positivity and every extension hypothesis are checked.

For the fixed-point-free subfamily, the stronger divisor 24 holds for every odd prime, including order three when \(3\mid n\). Its twisted modules start above grade \(n\), and the earlier [eta-product proof](../work/lattice-prime-orbifold.md) and [projection proof](../work/lattice-projection.md) apply directly. The broader theorem allows twisted states at the distinguished grade and therefore needs the new multiplicity calculation.

Composite-order coverage now proves the full target for **every actual type-zero order-four automorphism of every lattice VOA**:

\[
\boxed{12\mid n\dim W_n.}
\]

For odd \(n\), the stronger divisor twelve holds for \(\dim W_n\) itself. The [completed proof](../work/even-charge-orbit.md#completion-of-the-order-four-lattice-case) includes rational shifts and shifts cancelling lift doubling. For even \(n\), the earlier universal divisor six suffices. The [order-four theorem](../work/lattice-order-four.md) identifies the canonical extension with two specific involution orbifolds; choosing the other lift gives the wrong anomaly. A cyclic-kernel lattice lemma and a twisted-energy bound supply the extra factor two. If the underlying normal-form lattice isometry has order at most two, the intermediate orbifold is again a lattice VOA, giving \(12\mid\dim W_n\) for every \(n\), including arbitrary shifts. This subsumes the earlier standard-lift order-doubling corollary. The same cyclic-kernel lemma proves \(24\mid\dim W_n\) for every finite-order inner automorphism with a type-zero canonical orbifold: the audited inner conjugacy theorem reduces every such automorphism to a rational torus shift.

The [cyclic elliptic theorem](../work/cyclic-elliptic-congruence.md) now proves Lin–Pei for every actual type-zero lattice automorphism of order \(N\) satisfying

\[
\boxed{\bigl(v_2(N)\le2\ \text{or}\ 4\mid n\bigr)
\quad\text{and}\quad
\bigl(v_3(N)\le1\ \text{or}\ 3\mid n\bigr).}
\]

All powers of every other prime are unrestricted. The [canonical factor lemma](../work/lattice-mixed-order.md#canonical-cyclic-factor), valid without coprimality, supplies two separate towers: first take the required two-power or three-power subgroup with lattice input, then transfer that prime component through the complementary quotient. Its actual quotient phase and positivity are checked. More generally, this reduces the cyclic lattice problem to its two-primary and three-primary prime-power cases. The earlier listed mixed orders and powers of five are included; genuine order eight and order nine remain the first unrestricted prime-power questions.

The [metacyclic character transfer](../work/metacyclic-character-transfer.md) extends this arithmetic to actual coherently trivialized anomaly-free \(G=C_\ell\rtimes_\phi C_p\) orbifolds, where \(\ell\) is prime, \(\gcd(\ell,p)=1\), and \(r=\operatorname{ord}(\phi)\mid p\). The exact commuting-pair identity is \(rZ_G=rZ_{C_p}+Z_{C_{\ell p/r}}-Z_{C_{p/r}}\). Any divisor prime to \(r\) transfers from these three cyclic orbifolds. The full nonabelian orbifold is an explicit existence hypothesis; it is not inferred from cyclic existence.

The [finite-group elliptic theorem](../work/finite-group-elliptic-congruence.md) applies to any actual target VOA \(V\), with \(V^G\) strongly rational, one coherent trivialization of the full anomaly, and an actual holomorphic extension \(W\) with the stated magnetic-sector decomposition. It gives \(|G|\dim W_n\equiv\dim V_n\pmod4\) when \(|G|\) is odd, and the analogous congruence modulo three when \(3\nmid|G|\). Hence Lin–Pei transfers in both directions for \(\gcd(|G|,6)=1\). The proof fixes the actual ribbon and character normalization before using elliptic-point orbits; it assumes neither arbitrary fixed-point rationality nor extension existence.

The [odd cyclic lattice theorem](../work/lattice-odd-order-eight.md) proves \(8\mid\dim W_n\) for every actual type-zero odd-order lattice orbifold, including rational fixed shifts. Averaged quadratic currents and inverse-sector pairing extend this to [odd groups preserving the Heisenberg algebra](../work/lattice-odd-group-eight.md). The [Cartan reduction](../work/lattice-odd-group-cartan.md) removes that preservation requirement for arbitrary odd finite groups under the full actual orbifold hypotheses above. Each abelian subgroup admits a stable Cartan and an actual extension with the coherently restricted labels; integer inclusion–exclusion over two-generated abelian subgroups then transfers eight-divisibility. The whole group need not preserve a Cartan. These orbifolds have divisor 24 when \(3\nmid|G|\), and satisfy Lin–Pei also when \(3\mid n\).

The [odd-group existence theorem](../work/lattice-odd-group-existence.md) discharges the separate rationality and existence hypotheses for a lattice input. For every odd finite \(G\le\operatorname{Aut}(V_L)\) whose full anomaly class vanishes, each coherent trivialization constructs an actual strongly rational holomorphic magnetic extension. Solvable fixed-point regularity, positivity of lattice twisted modules, the actual odd-order ribbon twist, and a direct local-module calculation verify the extension machinery. It has divisor eight, strengthened to 24 when \(3\nmid|G|\). The full anomaly condition remains essential; cyclic anomaly restrictions alone are not substituted for it.

The [lattice-subalgebra theorem](../work/lattice-subalgebra-odd-group-eight.md) gives a relative version for an actual \(V\) containing a positive even lattice subalgebra \(V_M\) with commuting conformal coset. If an odd group preserves this subalgebra and its Heisenberg algebra, and the same actual coherent orbifold hypotheses hold, then \(8\mid t\dim W_n\), where \(t\) is the greatest common divisor of the Gram entries of \(M\). If \(3\nmid|G|\), then \(24\mid t\dim W_n\). Thus the exact available divisors are \(8/\gcd(8,t)\) and \(24/\gcd(24,t)\), respectively. Twisted lattice regularity and integral current charges permit arbitrary multiplicity spaces; no rationality or holomorphicity of the coset, and no determinant restriction on \(M\), is imposed.

The [dihedral theorem](../work/finite-group-character-induction.md), combined with the odd cyclic divisor eight, gives \(4\mid\dim W_n\) for every actual coherently anomaly-free dihedral lattice orbifold of odd rotation order \(m\). Its exact identity is \(Z_{D_{2m}}=Z_{C_2}+(Z_{C_m}-Z_L)/2\). The cyclic three-primary theorem supplies Lin–Pei whenever \(v_3(m)\le1\) or \(3\mid n\); the stronger divisor twelve holds when \(3\nmid m\), or when \(v_3(m)=1\) and \(3\nmid n\). This includes every odd prime rotation order. Prime-local Burnside induction reduces general coherent subgroup sums to extensions of two-generated abelian prime-to-\(p\) groups by \(p\)-groups. It retains all \(p\)-groups and does not supply their missing arithmetic.

A [realized metacyclic example and its tensor powers](../work/metacyclic-character-transfer.md#tensor-family) give an unframed family \(T_k\) of charge \(72k\) with \(\dim(T_k)_{3k}\equiv8^k\pmod{24}\), hence never divisible by three. Every member nevertheless satisfies Lin–Pei because \(3\mid n\). Its low weight-two dimension excludes both an Ising frame and an abelian lifted-lattice presentation preserving the Heisenberg algebra; its arithmetic also excludes the stated standard \(U_{3A}\) factor. Thus these examples test coverage beyond the framed and small-factor classes.

The [inner-kernel compression theorem](../work/lattice-order-eight.md#inner-kernel-compression) applies beyond the literal order list. If an actual type-zero lattice automorphism has order \(N=ma\) and \(g^m\) is inner, its canonical subgroup orbifold is an even unimodular lattice VOA and the residual action has actual order \(m\) and type zero. Every proved lattice theorem for order \(m\) therefore applies to the full action. In particular, every order-eight action admitting a normal-form lattice isometry of order at most four satisfies Lin–Pei.

For arbitrary order eight, the [canonical tower](../work/lattice-order-eight.md) proves \(3\mid\dim W_n\). With \(U=V_L^{\operatorname{orb}(g^2)}\) and \(B\) the grade-\(n\) negative-eigenspace dimension of its specific residual type-zero involution, \(\dim W_n\equiv B\pmod4\). The exact missing condition is \(2^{\max(0,2-v_2(n))}\mid B\). If the normal-form fixed rank is \(r\) and \(11r<8n\), all odd twists lie above grade \(n\); the target then becomes \(24\mid n\dim U_n\). The completed order-four theorem does not automatically give that stronger divisor. An explicit formal \(\Lambda^9\) character perturbation preserves the stated lower-order divisors and scalar modular data while changing the final coefficient by six. It has no asserted VOA realization.

The [order-eight defect theorem](../work/lattice-order-eight-defect.md) adds a genuine order-eight branch. If the full nonzero fixed lattice has pairing content eight, its order-eight discriminant rank obeys \(q_8=r\le\min(t,s,u)\). Actual type zero forces the common odd-twist multiplicity \(D\ge4\) whenever \(4\nmid n\); the four odd characters agree and their canonical total \(E\) is divisible by \(4D\). The example \(E_8^9\) realizes \(D=4,E=16\). An odd pairing in the minus-one lattice supplies \(24\mid\dim U_n\), making Lin–Pei equivalent to \(8\mid nE\). Thus full fixed content eight plus an odd minus-one pairing proves the target for every \(n\), with divisor twelve for \(\dim W_n\) whenever \(4\nmid n\). The [content-two minus-lattice theorem](../work/order-eight-even-minus.md) now also gives \(24\mid\dim U_n\) when the minus-one lattice has pairing content two, for every fourth-twist defect \(D_4\). For even \(D_4\), the [square-current argument](../work/order-eight-square-current.md) controls the selected sector using an alternating form on its complement. At \(D_4=1\), the [fixed-lattice theorem](../work/order-eight-fixed-lattice.md) gives \(\pi_FQ=F/2\) and even minus-one charges on pure-\(F\) twisted momenta, including odd underlying unimodular forms and cancelling shifts. Thus full fixed content eight is covered whenever the minus-one content is one or two; the higher-content refinements below give additional coverage and exact remaining criteria. The content-two branch gives divisor six for every \(n\) and twelve when \(4\nmid n\).

The [even fixed-form theorem](../work/order-eight-even-fixed-form.md) now constrains both higher minus-lattice contents. If \(A_N\cong(\mathbb Z/8)^r\oplus(\mathbb Z/4)^a\), then \(8\mid a\). Minus-lattice content four has \(a\ge8\), giving primitive-square, fourth-twist, and odd-twist defects at least \(256,16,4096\), respectively. Minus-lattice content eight has \(a=0\), \(D_2=D^2\), and \(D_4=1\) or \(D_4\ge4\). These statements retain the exact shift phases and do not infer actual lattices from feasible numerical tuples.

For full fixed content eight and minus-lattice content four, the [completion theorem](../work/order-eight-content-four-completion.md) proves \(96\mid P_L(0)\), \(24\mid\dim U_n\), and \(12\mid\dim W_n\) for every \(n\), including indecomposable seeds. The earlier [current theorem](../work/order-eight-content-four.md) supplies the exact criterion

\[
12\mid\dim W_n\quad\Longleftrightarrow\quad24\mid\dim U_n
\quad\Longleftrightarrow\quad96\mid P_L(0).
\]

The completion splits off a free rank-seven local orbit module, constructs an integral commuting endomorphism of trace one, and proves that its weighted seed-theta coefficients are divisible by eight. The current identity then forces the criterion for every permitted seed. The general identity is \(\operatorname{CT}(E_2P(j))\equiv P(0)+48[j]P\pmod{96}\); removing the linear term here uses the actual lattice congruence \(P_L(X)\equiv X^n\pmod2\) and the structural exclusion of \(n=1\).

An [explicit sharp example](../work/order-eight-sharp-content-four.md) realizes this higher-content branch: an even unimodular overlattice of \(E_8\otimes A_7\), glued by a specified free subgroup \((\mathbb Z/8)^4\), is combined with an eight-cycle on \(E_8^8\). The resulting rank-120 action has \((r,t,s,u)=(8,16,16,16)\), full fixed content eight, minus-lattice content four, and actual type-zero standard lift. Its defects \((D,D_2,D_4)=(4096,256,16)\) attain all three bounds. Its odd twists lie above the critical grade and \(P_L(0)=0\), so its orbifold has the proved divisor twelve.

For full fixed and minus-lattice content eight with \(D_4\ge4\), the [fourth-twining reduction](../work/order-eight-content-eight.md) leaves a sharper exact condition. If \(n\equiv2\pmod4\), Lin–Pei is equivalent to \(48\mid P_L(0)\). For odd \(n\), that divisor already holds, and the remaining condition is \(P_L(0)/48+A_4/32\equiv0\pmod2\), where \(A_4\in32\mathbb Z\) is the actual critical coefficient of the \(g^4\)-twined product of two minus-lattice currents with pairing eight times an odd integer. The zero-glue higher-defect case is now covered by the odd-parameter theorem below; the remaining odd cases retain this exact criterion. The general defect-one branch remains open.

The [shifted defect-one construction](../work/order-eight-odd-neighbor.md) gives a separate actual rank-120 family with full fixed and minus-lattice content eight and \(D_4=1\). It uses an explicit even neighbor of \((D_{12}^{+})^8\), a rank-24 even unimodular lattice \(B\) with a fourvolution, and a characteristic shift cancelling the standard lift's order doubling. If \(R\) is the number of roots of \(B\), its canonical orbifold satisfies

\[
\dim W_5=161540985140544+(R-720)94505733018\in24\mathbb Z.
\]

The exact fourth-sector projection gives \(\dim W_5=\dim U_5/2\); the final divisor uses \(4\mid R\). For \(B\) the Leech lattice, \(\dim W_5=93496857367584\) and \(W_1\) is \(D_{12}\) at level eight. The general defect-one branch remains open.

The [rootless defect-one example](../work/order-eight-odd-leech.md) gives an actual rank-216 shifted construction from an even neighbor of eight odd-Leech copies and a Leech fourvolution. It has full fixed and minus-lattice content eight, \(D_4=1\), and \(W_1\cong\mathbb C^{24}\). Its exact canonical dimension is \(\dim W_9=13170510262933238622524352\), divisible by 24. The fourth-sector insertion and its phase are retained. This is one satisfying example, not a completion of the defect-one branch.

The [primitive-moment reduction](../work/order-eight-primitive-moment.md) removes the characteristic fourth phase from the higher-defect odd-parameter parity: the sum of the ordinary and fourth-inserted current moments is congruent modulo 64 to an ordinary weighted theta series supported outside \(L^{\nu^4}\), divided by the oscillator denominator. Its signed orbits with nonzero current weight have length sixteen, reducing the critical condition to a specified coefficient modulo four; only half-norm shells congruent to \(n\pmod4\) contribute. An actual rank-168 example has noncritical coefficient \(352\equiv32\pmod{64}\), excluding coefficientwise sixty-four-divisibility. The zero-glue part is settled below; this reduction alone does not evaluate the general critical convolution.

The [complement-glue theorem](../work/order-eight-complement-glue.md) proves \(48\mid P_L(0)\) and \(48\mid\operatorname{CT}(E_2Z_L)\) whenever the local complement of the regular order-eight summand has nontrivial glue between its \(\Phi_4\) and \(\Phi_8\) constituents. Precisely, \(e=\ell((L^{\nu^4})^*/L^{\nu^4})-4\operatorname{rk}L^\nu>0\), in the full fixed-content-eight and minus-content-eight branch. An integral Gaussian-coordinate operator and signed momentum orbits prove this seed statement for every \(n\). The existing criterion then proves Lin–Pei when \(n\equiv2\pmod4\) and \(D_4\ge4\). The even-parameter zero-glue case is covered below; the next theorem also covers part of the odd-parameter branch.

The [even-parameter closure](../work/order-eight-even-zero-glue.md) completes the full fixed-content-eight and minus-content-eight branch for every even \(n\), including zero complement glue and \(D_4=1\). In the zero-glue case with \(n\equiv2\pmod4\), an exact rational projection onto a binary plane in the pure \(\Phi_4\)-lattice has integral spectrum at two on the actual selected fourth sector, because \(g^4\) fixes its lattice VOA pointwise. Its critical trace gives \(12\mid\dim U_n\), hence \(6\mid\dim W_n\). For zero glue, \(4\nmid n\), and \(D_4\ge4\), an auxiliary opposite involution also proves \(48\mid\operatorname{CT}(E_2Z_L)\) and \(48\mid P_L(0)\). The odd-parameter condition remains outside this completion.

The [odd-parameter zero-glue theorem](../work/order-eight-odd-zero-glue.md) now proves \(24\mid\dim U_n\) and \(12\mid\dim W_n\) when \(n\) is odd, \(e=0\), and \(D_4\ge4\), under the same full-content-eight hypotheses. Symmetrizing the exact binary projection under \(\nu\) gives trace four. The actual pointwise action on the pure fourth-root lattice forces every negatively phased nonzero weighted momentum into a signed orbit of size eight, giving the missing critical trace factor. The selected fourth sector is retained throughout. Together with the even-parameter theorem, this covers the zero-glue branch except odd \(n\) with \(D_4=1\).

The [odd fixed-form defect-one theorem](../work/order-eight-odd-defect-one.md) now proves \(12\mid\dim W_n\) for odd \(n\), zero complement glue, fourth defect one, and odd unimodular \(P=K/\sqrt8\), under the same full-content-eight hypotheses. An [equivariant root replacement](../work/order-eight-odd-root-replacement.md), obtained from modular Hermitian classification and the global determinant norm, retains the entire fourth fixed lattice. Compatible lifts match every nonzero canonical trace pair; a shared quadratic insertion proves that the seed critical dimensions differ by a multiple of 96. The companion has inner fourth power and is covered by order-four compression. Thus only even \(P\) remains in this zero-glue defect-one branch.

The [even fixed-form companion](../work/order-eight-even-companion.md) reduces the remaining even-\(P\) branch to a companion with moving lattice \(\sqrt2E_8^{r/2}\), preserving the entire fourth fixed lattice \(Q\), its action, and all nonidentity canonical traces. Equivariant dyadic Hermitian classification includes the exact subnormal norm ideal. The orbifold character difference is one eighth of the seed character difference, and a shared insertion gives \(\dim W_n\equiv\dim(W_c)_n\pmod{12}\). The fourth power fixes \(V_Q\) pointwise but is noninner on the companion, so the odd-form compression does not apply. A frame for the arbitrary retained lattice or its orbifold is not established. The companion divisor is now proved whenever the fixed rank is eight, at every allowed ambient rank; the general larger fixed-factor case remains open, with E8 factors and the component criterion covered below.

The [ordinary-lattice residue theorem](../work/order-eight-even-fourth-residue.md) gives a second exact reduction of this branch. With \(A=L\cap\ker(\nu^2+1)\), the actual lattice \(J=A+2A^*\) is even unimodular of rank \(24m\), where \(m=n-r/4>0\) is odd. For \(U=V_L^{\operatorname{orb}(g^2)}\) and \(C_X=\operatorname{CT}(E_2Z_X)\), one has \(2\dim U_n\equiv C_L+C_J\pmod{48}\), and the original target is equivalent to \(48\mid P_L(0)+P_J(0)\). The proof retains the canonical projection of full momentum blocks and all oscillator insertions. The simplification uses the exact general identity \(\operatorname{CT}(E_2P(j))\equiv P(0)\pmod{720}\) for every integral polynomial \(P\). The fixed-rank-eight case of this residue is now proved below for every allowed ambient rank; the general larger fixed-factor case remains open, with E8 factors and the component criterion covered below.

The [rank-seventy-two theorem](../work/order-eight-even-rank72.md) closes the entire remaining even fixed-form, zero-glue, fourth-defect-one branch at \(n=3\). The actual rank-sixteen fixed factor is \(E_8^2\) with factor exchange. Its equivariant finite coupling constructs a rank-forty even unimodular overlattice \(T\) of \(R=\sqrt2Q^*\). The norm-four shell of \(T\) is divisible by sixteen, and the exact Niemeier coset identities make the added shell congruent to minus the root number of \(J\). Hence \(\#R_4\equiv\#J_2\pmod{16}\), precisely the dual-theta residue, and \(12\mid\dim(V_L^{\operatorname{orb}(g)})_3\). The proof uses actual gluing and finite quadratic Fourier sums; it assumes no integral splitting of the Niemeier lattice and uses no rank-72 shell inventory.

The [fixed-rank-eight theorem](../work/order-eight-even-rank-eight.md) proves the same divisor twelve for every allowed odd \(n\) when \(r=\operatorname{rank}L^\nu=8\), hence for every positive odd \(m=n-2\). The full \(E_8\) coset contraction reduces the dual-theta residue to the parity of one coefficient \(b_{4m-1}\) in a level-four modular-form basis. Poisson summation expresses the opposite cusp as an actual signed lattice theta series. The fourvolution makes every positive coefficient of its normalized series divisible by four; an integral triangular cusp coordinate then forces \(b_{4m-1}\) even. This supplies the actual opposite-cusp information absent from the earlier scalar perturbation and proves all ambient ranks in this fixed-rank family.

The [exceptional-factor theorem](../work/order-eight-even-exceptional-factor.md) extends divisor twelve to every allowed fixed rank under the additional global hypothesis \(P_F\cong E_8^{r/4}\). Both eigensublattices of the actual involution are rootless, forcing its \(E_8\) factors to occur in exchanged pairs. Modulo sixteen, the exact coupled theta series retains only one anisotropic label in one such pair. The proved cusp lemma applies separately to each pair inside the same lattice \(J\), establishing the residue. The global decomposition of \(P_F\) is an explicit extra hypothesis; no decomposition of \(J\), or classification of an arbitrary \(P_F\), is assumed.

The [component-degree theorem](../work/order-eight-even-component-degree.md) proves a further family under the actual exchanged-factor hypothesis \((P_F,\sigma)\cong(P_0\perp P_0,\mathrm{swap})\), where \(P_0\) has rank \(r\). If \(J=\perp_iJ_i\) is an actual orthogonal sum of positive even unimodular lattices and \(r+\max_i\operatorname{rank}J_i<24m\), then \(12\mid\dim W_n\). The new universal input is \(\deg_B(\theta_a^X/2\bmod2)\le\lfloor\operatorname{rank}X/6\rfloor\) for every nonzero two-coset of every positive even unimodular lattice. Two nonzero components vanish in the weighted contraction modulo two; the remaining component degrees fall below its critical coefficient. The decomposition need not be invariant under the fourvolution or compatible with the finite coupling. This covers every paired factor when \(J\) is an orthogonal sum of Niemeier lattices, at every allowed parameter; \(m=1\) uses the separate rank-eight theorem. It includes the paired \(D_{16}^+\) family under that component condition. For arbitrary \(J\), the [D16 cusp reduction](../msg/geometry-d16-pair-cusp-gate-2026-10-06.md) still leaves a singular-coset parity; the corresponding stable-neighbor identity retains cross-label terms and does not yet transfer the divisor.

The [general neighbor coefficient lemma](../msg/2026-10-06-arithmetic-general-neighbor-review.md) also proves \(16\mid\operatorname{CT}[\eta^{-24m}(\Theta_T(\tau/2)-1)]\) for every positive definite even unimodular lattice \(T\) of rank \(24m+8s\), where \(m\ge1\) and \(0\le s<3m\) are integers. The actual finite coupling constructs such a neighbor containing \(\sqrt2Q^*\) throughout the even branch. Cancellation from its complementary cosets remains unproved in general; the fixed-rank-eight cusp argument does not assume it.

The [ramified-glue theorem](../work/order-eight-ramified-glue.md) proves Lin–Pei for every \(n\) in the full fixed-content-eight and minus-content-eight branch when a Gaussian glue coordinate has Smith exponent one. Intrinsically, for \(\mathcal D=(L^{\nu^4})^*/L^{\nu^4}\), this condition is \(b_1=\dim_{\mathbb F_2}\mathcal D+2r-2\operatorname{rank}(\nu-1\mid\mathcal D)>0\). When \(4\nmid n\), it gives the stronger \(24\mid\dim U_n\) and \(12\mid\dim W_n\). A rational quadratic state of trace four has four-divisible critical trace on the actual square orbifold, including the selected fourth-twisted sector. Glue with only exponent-two coordinates remains outside this theorem.

The [exponent-two glue reduction](../work/order-eight-exponent-two-glue.md) treats the remaining \(e>0,b_1=0\) branch. It splits the local complement into a unimodular Gaussian part, free modules of rank six, and a pure primitive-eighth part. A rational quadratic operator of trace four reduces the odd-\(n\) condition to a normalized weighted theta coefficient on the primitive-eighth lattice, with only half-norm shells congruent to \(n\pmod8\) contributing. An actual rank-96 lattice excludes an unweighted coefficientwise shortcut, without violating Lin–Pei.

The [opposite-involution theorem](../work/order-eight-opposite-involution.md) closes this branch whenever the unimodular Gaussian multiplicity \(b_0=s-r-e/2\) is positive. It constructs an actual type-zero shifted involution with fixed lattice equal to the primitive-eighth lattice and defect \(2^{b_0}\). An exact traceless-insertion comparison supplies the missing factor two. Thus Lin–Pei holds for every \(n\) in this subcase, with \(24\mid\dim U_n\) and \(12\mid\dim W_n\) when \(4\nmid n\). For odd \(n\), the exponent-two branch with \(b_0=0\) and the higher-rank zero-glue case with \(D_4=1\) and even \(P=K/\sqrt8\) remain open; the latter is now proved at every ambient rank when the fixed rank is eight, whenever the larger fixed factor is a sum of E8 lattices, and under the paired-factor component criterion above.

The [opposite-involution limit](../work/order-eight-opposite-limit.md) rules out two shortcuts in the remaining \(b_0=0\) case. An integral commuting trace-two operator killing \(L^{\nu^2}\), whose symmetrization has zero trace on the primitive-eighth space, cannot make every momentum weight on the actual affine dual coset integral: polarization and a Gaussian trace calculation force its trace to be divisible by four. The associated Klein-four quadratic comparison gives exactly the existing opposite-involution identity. Neither observation excludes cancellation of the actual weighted critical shell sum.

The [covered-neighbor theorem](../work/order-eight-covered-neighbor.md) constructs an actual equivariant two-neighbor in the remaining exponent-two branch with \(b_0=0\). It preserves the fixed and minus-one lattices and changes two Gaussian Smith exponents from two to one, reaching the covered ramified branch. Compatible actual lifts give \(2(\operatorname{ch}U'-\operatorname{ch}U)=\operatorname{ch}\Omega'-\operatorname{ch}\Omega\), where \(U,U'\) are the square orbifolds and \(\Omega,\Omega'\) the fourth-power involution orbifolds. For odd \(n\), the original target is therefore equivalent to \(48\mid\dim\Omega'_n-\dim\Omega_n\). This last congruence remains unproved.

A [positive local moment model](../work/order-eight-split-moment-limit.md) shows a limit of the ordinary quadratic strategy at zero complement glue. A rank-48 carrier unimodular at two has a positive weighted norm-four shell of mass \(4536\equiv24\pmod{48}\), with moment tensor \(378\,\mathrm{Id}\). It satisfies every ordinary quadratic critical seed identity and the stated local and numerical type constraints. The carrier is not globally unimodular, and the formal theta series has no asserted modularity or VOA realization. This excludes only deducing the missing factor from those retained constraints alone.

The [local trace obstruction](../work/order-eight-local-trace.md) explains why the successful three-adic quadratic method does not directly settle the full-content-eight fixed and minus branch. Full fixed content eight splits off an orthogonal even unimodular free \(\mathbb Z_2[C_8]\)-module. When the minus lattice also has content eight, the complement has a rational orthogonal complex structure. Every integral self-adjoint endomorphism commuting with the action then has trace divisible by four, preventing the trace-two-modulo-four normalization sought by that strategy. The actual shifted family attains trace ideal \(4\mathbb Z_2\), even with integral quadratic momentum values. This is an obstruction to the specified method, not a failure of Lin–Pei.

The [fixed-kernel audit](../work/lattice-order-eight-kernel.md) refutes replacing full fixed content eight by surviving-kernel content eight in the auxiliary bound \(D\ge4\). Actual type-zero examples on \(E_8^9\) have scalar defects one and two, but four ground states per odd sector and total odd contribution 16. Their last-factor isometries contain Weyl actions, so they do not refute a further statement restricted to chamber-preserving normal forms. Neither violates Lin–Pei.

The [quadratic trace theorem](../work/lattice-order-nine-quadratic.md) now proves Lin–Pei for **every actual fixed-point-free type-zero order-nine lattice action**. Writing its characteristic polynomial as \(\Phi_3^s\Phi_9^t\), it gives the stronger divisor \(24\mid\dim W_n\) whenever \(s>0\). If \(s=0\), type zero forces \(3\mid n\), and the established divisor eight supplies the target. For \(s>0\), the [local module lemma](../work/order-nine-local-projector.md) gives an integral three-adic commuting projector with constituent traces \((2,0)\) or \((2,6)\). Symmetrization and rational approximation turn it into an actual invariant quadratic Heisenberg state with the same traces. In the previously unresolved range \(t\ge3n\), its critical trace is three-integral on the untwisted invariant space and on each contributing cube-ground space, where the selected dimension cancels the possible denominator three. The weight-two one-point identity supplies the missing factor. This covers fixed-point-free normal forms and their conjugates; nonzero fixed spaces and rational fixed shifts remain outside this theorem.

Every actual type-zero order-nine lattice orbifold has \(8\mid\dim W_n\). The [order-nine projection theorem](../work/lattice-order-nine-projection.md) supplies \(24\mid\dim W_n\) when the underlying isometry has order nine and a \(\nu\)-invariant rank-four rational subspace has a basis in \(M_3=L\cap\ker(\nu^2+\nu+1)\) with Gram determinant prime to three, and either the primitive defect \(D\ge9\) or the primitive critical sectors vanish. For characteristic polynomial \(\Phi_1^r\Phi_3^s\Phi_9^t\), the cutoff is \(6s+2t>9r\); it holds when \(K=0\). The witness follows from \(v_3(\det M_3)<s\); in particular \(K=0,t<2n\) suffices. The proof retains individual selected \(g^3,g^6\) sectors through their partial-energy spectra. An actual rootless Leech family has genuine outer order nine, \(W_1=0\), and divisor 24; its first case has charge 96. Neither the witness nor the needed defect bound is asserted universally.

The [fixed-kernel theorem](../work/order-nine-fixed-kernel.md) proves \(24\mid\dim W_n\) for every allowed rational shift whenever \(r>s+t+2\). More precisely, the surviving fixed kernel has an odd-at-three current pairing if the Gram rank of the full fixed lattice modulo three exceeds two, or if its rank-two nonsingular quotient is anisotropic. In the residual \(s=0\) case with every pairing in the surviving fixed kernel \(K_0\) divisible by three, both nonprimitive critical sectors vanish. Primitive defect below nine permits only the two necessary Smith patterns with \(r=t=24k\), \(n=7k\), and defect one or three. Their numerical feasibility is not a construction. The note gives an exact remaining untwisted theta-coefficient criterion.

The [local trace classification](../work/order-nine-fixed-trace.md) determines the commuting trace ideal over \(\mathbb Z_3\): it is the full ring exactly when an indecomposable summand has rank prime to three, is \(9\mathbb Z_3\) for a free \(\mathbb Z_3[C_9]\)-module, and is \(3\mathbb Z_3\) otherwise. In particular \(r\ne s\) supplies a unit-trace operator, and \(s>r\) supplies one annihilating the fixed space. Self-adjoint rational replacements preserve the needed traces and local integrality.

The [shifted quadratic theorem](../work/lattice-order-nine-shift-quadratic.md) proves \(24\mid\dim W_n\) for **every actual type-zero order-nine normal form whose lattice isometry has exact order nine and \(s>r\)**, allowing every permitted rational fixed shift. It also covers \(r>s\) with primitive defect \(D\ge81\), and \(r=s\) with \(D\ge27\) when the local commuting trace ideal is \(\mathbb Z_3\). A further sufficient region is \(r\ne s\), \(t\ge3n\), and \(6s+2t>9r\). The proof retains canonical selection in both cube sectors: if \(b\) counts the fixed discriminant's order-nine elementary divisors, the action on the finite symplectic defect group has fixed-space dimension \(k=t-b\). The associated defect representation’s eigenspace multiplicities clear the quadratic trace denominators. For \(s>r\), small \(k\) instead forces a pure \(\Phi_3\) local summand. No universal unit-trace assertion is used.

The [smaller-defect shift theorem](../work/order-nine-small-defect-shift.md) strengthens the \(r>s\) range to \(D\ge27\), and to \(D\ge9\) when the full fixed Gram matrix has nonzero rank modulo three. If that rank is at least three, the fixed-current criterion already applies without a defect bound. Actual type zero forces \(Q(9h)\equiv-3t\pmod9\); on a unit fixed summand, a rational quadratic operator has unit trace and makes the shift's quadratic numerator divisible by nine, using a rank-one correction when needed. The resulting primitive and selected cube trace denominators are cleared by the stated defects. Every allowed rational fixed shift is retained.

The [primitive-sector sum theorem](../work/order-nine-primitive-sum.md) completes the \(r>s\), \(D\ge9\) range, with every allowed fixed shift. When the full fixed Gram matrix vanishes modulo three, the six primitive momentum cosets agree up to sign; their common character permits the quadratic momentum and vacuum terms to be summed before testing integrality. The same proof covers \(r=s\), \(d_0=0\), \(D\ge9\) with unit local trace ideal, where \(d_0\) is the fixed Gram rank modulo three. A separate fixed-space projection gives \(24\mid\dim W_n\) for any profile when \(D\ge3\) and either \(d_0=1\), or \(d_0=2\) with \(3h\in K^*\). Defect one and some defect-three cases require further input.

The [defect-three correction](../work/order-nine-defect-three-correction.md) also proves \(24\mid\dim W_n\) when \(r>s\), \(d_0=0\), and \(D=3\), for every allowed fixed shift. For an integral commuting self-adjoint operator \(S\), the summed primitive trace has residue controlled by \(\ell_v(S)=(2q_S(v)+t_9(S))/3\), where \(v=9h\) and \(t_9\) is the trace on the primitive-ninth constituent. An indecomposable lattice summand supplies a rational integral correction with total trace divisible by three and \(\ell_v=-2\). It cancels this residue exactly while preserving unit total trace; selected cube multiplicities clear the remaining denominators. Before the companion refinements below, these criteria leave only \(D=3\), \(d_0=2\), and \(3h\notin K^*\) among \(r>s\), \(D\ge3\). Defect one and the other balanced cases need separate input.

The [elementary-discriminant root companion](../work/order-nine-root-companion.md) also proves \(24\mid\dim W_n\) when \(r>s\), \(D=3\), \(d_0=2\), and the fixed discriminant has exponent three, for every allowed shift. A positive definite even unimodular companion has the same fixed lattice, shift, oscillator profile, and defect, but an inner root-lattice action. A common fixed quadratic insertion identifies all primitive inserted characters, and the selected cube multiplicities clear the cube insertion denominators. This closes the preceding bad-shift case when no order-nine elementary divisor occurs in the fixed discriminant.

The [even cube companion](../work/order-nine-even-cube-companion.md) and [odd cube companion](../work/order-nine-odd-cube-companion.md) extend the defect-three result to order-nine fixed-discriminant factors. Write \(A_K\cong(\mathbb Z/3)^{a_1}\oplus(\mathbb Z/9)^b\) and \(k=t-b\). For \(r>s,D=3,d_0=2\), every allowed shift is covered whenever \(k\) is even or \(s>b\), with \(24\mid\dim W_n\). The second construction replaces \(A_2\perp E_6\) by \(A_8\), then removes a nonsquare cyclic order-nine discriminant line. Both use actual inner companions, common primitive insertion data, and integral selected cube traces. The remaining bad-shift case is excluded by the global determinant theorem below.

The [Eisenstein determinant theorem](../work/order-nine-eisenstein-determinant.md) proves that \(s=b\) forces the order-nine fixed Jordan block to have square unit determinant. Its pure third constituent, after dividing its bilinear form by three, is a global positive integral unimodular Eisenstein Hermitian lattice. The determinant condition contradicts the last odd-\(k\), defect-three shift case. Consequently every actual type-zero lattice orbifold whose underlying isometry has exact order nine, \(r>s\), and \(D\ge3\) satisfies \(24\mid\dim W_n\), with every allowed fixed rational shift.

The [fixed-unit correction](../work/order-nine-fixed-unit-correction.md) removes the defect bound from the cases \(d_0=1\), and \(d_0=2\) with \(3h\in K^*\), for every comparison between \(r\) and \(s\). It proves \(24\mid\dim W_n\) even when \(D=1\). A moving quadratic correction cancels the summed primitive residue, and both cube insertions are integral before selection.

The [defect-one fixed-plane theorem](../work/order-nine-fixed-plane-defect-one.md) also covers \(r>s,D=1,d_0=2\) when \(k=t-b\) is odd and at least seven, with every allowed fixed shift and arbitrary order-nine fixed-discriminant factors. Its bad-shift branch has \(k\equiv1\pmod6\); an actual inner root companion and a shared fixed-plane insertion give the divisor 24. The [endpoint theorem](../work/order-nine-fixed-plane-endpoint.md) now covers \(k=1\) as well, completing every odd \(k\) in this branch. Its companion graph matches the fixed cube momenta, modular covariance matches the inserted cube twining traces, and length-three momentum orbits make their selected trace difference integral. Neither individual selected cube trace is asserted integral.

The [defect-one companion theorem](../work/order-nine-defect-one-companion.md) completes every actual order-nine type-zero lattice normal form whose underlying exact-order-nine isometry has no \(\Phi_3\) constituent. It gives \(24\mid\dim W_n\) whenever its fixed rank \(r>0\); when \(r=0\), type zero and the established divisor eight already imply Lin–Pei. The new defect-one proof matches the fixed quadratic operator and every individual primitive-ninth eigenspace trace with those of an actual inner \(E_6\)-root companion. Both cube critical spaces vanish. The fixed-current dichotomy and the preceding defect-three and large-defect results finish the full \(s=0\) profile, retaining every allowed fixed shift. Defect-one profiles with \(s>0\) remain outside this completion.

The [mixed defect-one theorem](../work/order-nine-mixed-defect-one.md) further gives \(24\mid\dim W_n\) when \(D=1,d_0=0\), the fixed discriminant has exponent three, and \(s>0\). Here \(K=\sqrt3J\) with \(J\) even unimodular. A family of actual root companions spans every required fixed self-adjoint insertion and both moving absolute traces. The six-primitive critical trace is therefore integral for the original action; selected cube multiplicities clear its remaining denominators. The result includes every allowed shift and transfers only that critical trace, not integrality of the entire primitive series.

The [even-rank defect-one theorem](../work/order-nine-even-defect-one.md) removes the exponent-three restriction when \(D=1,d_0=0,r>s\) and \(k=t-b\) is positive and divisible by six. It permits arbitrary order-nine fixed-discriminant factors. Splitting off their local regular summands preserves a unit-trace insertion; projectors from one norm class span the remaining fixed self-adjoint operators. Actual inner companions then transfer the six-primitive critical trace, while the selected cube traces are integral. The result is again \(24\mid\dim W_n\) for every allowed shift; odd \(k\) is not covered by this theorem.

The [shifted-neighbor theorem](../work/order-nine-defect-one-neighbor.md) and [standard-shift theorem](../work/order-nine-defect-one-standard.md) complete the remaining odd \(k\) in the range \(D=1,d_0=0,r>s\). When \(h\notin K^*\), an actual equivariant three-neighbor has defect three, and its three primitive momentum cosets partition the original coset. When \(h\in K^*\), exact torus conjugation removes the shift; an integral rank-seven block supplies a trace-one insertion whose moving absolute traces vanish, making the six-primitive sum integral. These results and the even-rank theorem prove Lin–Pei for every shift in this fixed-Gram range. The standard-shift theorem gives divisor 24; the nontrivial-shift theorem gives 24 when \(3\nmid n\), while its exceptional rank-27 local pattern uses the established factor eight and forces \(3\mid n\).

The [balanced order-nine reduction](../work/order-nine-balanced-quadratic.md) treats \(r=s\), \(t>r\), when the full fixed Gram matrix is nine times a matrix unimodular at three. Every permitted fixed shift is conjugate away, and the exact canonical congruence is \(9\dim W_n\equiv P_L(0)\pmod{27}\). Thus \(24\mid\dim W_n\) is equivalent to \(27\mid P_L(0)\). The proof includes primitive defect nine by cancelling its insertion traces against the selected cube sectors. The seed congruence remains unproved in general; when \(3\mid n\), the existing divisor eight already proves Lin–Pei.

The [balanced shell criterion](../work/order-nine-balanced-shell.md) makes that obstruction finite. For \(3\nmid n\), let \(N_m\) count seed vectors of half-norm \(m\), and put \(p_a(b)=[q^b]\prod_{j\ge1}(1-q^j)^{-a}\). Then \(\dim W_n\equiv\sum_{b=0}^{\lfloor(n-1)/3\rfloor}(N_{n-3b}/9)p_{8n}(b)\pmod3\). Every quotient is integral by the actual order-nine orbits. The proof cancels the divided Eisenstein correction for all allowed parameters. At \(n=4\) the residue is \(N_4/9+2N_1/9\); at \(n=7\) it is \(N_7/9+2N_4/9+2N_1/9\). Universal cancellation of these shell sums is not yet proved.

The [sharp nineteen-neighbor example](../work/order-nine-prime-neighbor.md) supplies an actual rank-96 balanced seed with profile \((r,s,t)=(8,8,12)\), root system \(D_7^9\), fixed lattice \(E_8(9)\), and cube-fixed lattice \(E_8(3)^3\). Its order-nine isometry preserves a chamber, its seed constant is \(P_L(0)=27\cdot2^{19}\), and its actual canonical orbifold has \(\dim W_4=9614243496=24\cdot400593479\). Thus the balanced seed divisor 27 is sharp: it cannot be strengthened to 81. An independent exact enumeration and separate canonical-sector review certify this example; they do not prove the general shell cancellation.

The [cube-fixed companion theorem](../work/order-nine-cube-companion.md) now constructs an actual companion for every balanced input, preserving both \(K\) and \(F=L^{\nu^3}\) and every nonidentity canonical trace. An equivariant finite quadratic-form isometry glues \(F\) to moving \(A_2\) triples and pure ninth-root \(E_6^4\) blocks. The companion has polynomial constant divisible by 27, and its orbifold has divisor 24. The exact comparison is \(Z_W-Z_{W_a}=(P_L-P_{L_a})/9\in\mathbb Z[j]\). This proves coefficientwise divisibility by nine, but the additional condition \(27\mid P_L(0)-P_{L_a}(0)\) remains open; common local data do not supply it.

The [stable balanced-neighbor theorem](../work/order-nine-balanced-neighbor.md) constructs a different actual reference directly from the fixed embedding. For \(r>0\), write \(K=3J\) in the fixed rational space, put \(L_0=\{x\in L:(x,J)\subset\mathbb Z\}\), and set \(M_R=L_0+J\). Both neighbor indices are \(3^r\), its fixed lattice is the unimodular \(J\), and \(M_R=J\perp E_R\). Throughout the residual branch \(3\nmid n\), its character satisfies \(P_{M_R}\in j\mathbb Z[j]\). On the actual discriminant module, the singular norm-map image \(R\) gives a rational Fourier-compatible projection with exact identity \(\Theta_L=3^{-r}\Theta_{M_R}+\langle f_\perp,c_\perp\rangle\). Consequently the complementary polynomial has integral constant \(P_\perp(0)=P_L(0)\), and the unresolved condition is precisely \(27\mid P_\perp(0)\). The other coefficients need not be integral. A larger stable-neighbor family supplies actual satisfying orbifolds; at \(r=8\), its complete 2240-member theta average also has polynomial constant zero. That average retains fiber sums and does not determine the original within-fiber correlation. No transfer to the original balanced orbifold is inferred.

An [actual pure-ninth construction](../work/order-nine-pure-ninth.md) supplies a rank-168 example in this balanced trace-ideal-three class. It combines an \(E_8\) nine-cycle with two tetracode-glued rank-48 lattices carrying pure \(\Phi_9^8\) actions. Its profile is \((r,s,t)=(8,8,24)\), fixed lattice is \(E_8(9)\), and \(\dim W_7=30418115583100042944\), divisible by 24. The explicit lattice matrices, actual lift, and selected character coefficients are checked; this is a satisfying example, not a completion of the balanced class.

The [shifted permutation example](../work/order-nine-shifted-permutation.md) shows that a three-adic unit trace cannot be forced for every order-nine action with fixed vectors. On \(E_8^3\perp E_8^9\), a three-cycle and nine-cycle combined with a specified root shift give an actual type-zero outer order-nine action. Its fixed-current pairings are divisible by three, and every integral commuting endomorphism has trace divisible by three. Nevertheless, its canonical orbifold has \(\dim W_4=226920745848\), divisible by 24, and \(W_1=E_{7,3}\oplus E_{8,9}\oplus\mathbb C\). The exact cube-sector projection uses trace \(249\zeta_3^2\); the cube ground is not in the selected invariant space. This disproves the auxiliary trace-unit assertion while satisfying Lin–Pei.

A separate [Leech elliptic theorem](../work/lattice-order-nine-leech.md) proves \(24\mid\dim(W_m)_m\) for every standard diagonal tensor power of the actual fixed-point-free Leech order-nine action of characteristic polynomial \(\Phi_3^3\Phi_9^3\). Every such orbifold is actual, has no weight-one states, and lacks the earlier rank-four Gram-unit projection witness. At charge 48 its character is \(j^2-1488j+203688\), with critical dimension \(43920\). For \(m\ge2\), the elliptic calculation gives \(v_3(P_m(0))\ge2m-2\); that stronger valuation is claimed for the polynomial constant, not for the critical dimension.

For general fixed-point-free genuine order-nine lattice actions, the same note proves \(v_3(\det L^{\nu^3})\le2t\). It improves the sufficient projection range to \(t<12n/5\), with \(s+3t=12n\), and proves that each selected nonprimitive sector has three-divisible dimension at every integer grade. Primitive critical sectors vanish, reducing the extra factor three to the actual untwisted invariant critical space; the quadratic trace theorem now supplies this factor when \(s>0\).

The [equivariant discriminant theorem](../work/order-nine-discriminant-gluing.md) strengthens this to \(t<3n\), equivalently \(s>t\). For the primitive third-root lattice \(F\), put \(A=\nu-\nu^2\) and \(d=\log_3|\Delta_F/A\Delta_F|\). Equivariant unimodular gluing gives \(d\le\min(s,t)\), and the alternating form \(B(u,Av)\bmod3\) has rank \(s-d\). The required Gram-unit witness exists exactly when \(d<s\). In the remaining numerical range \(t>3n\), all nonidentity twisted sectors lie above the critical grade; at \(t=3n\), the selected cube-ground contribution is already divisible by three. The quadratic trace theorem now resolves the Lin–Pei requirement in both ranges, with the stronger factor three when \(s>0\).

The [exact order-nine residue](../work/lattice-order-nine-residue.md) gives

\[
9P_W(0)\equiv P_L(0)+8c_0\pmod{27},
\]

where the actual cube-twining character is \(Q(z)\), \(z=(\eta(\tau)/\eta(3\tau))^{12}\), and \(c_0=[z^0]Q\) is divisible by the cube-twisted defect \(D_h\). Every fixed-point-free type-zero order-nine seed has \(72\mid P_L(0)\). If \(D_h\ge27\), in particular if \(t\ge6\), the missing factor is exactly \(3\mid\dim W_n\iff27\mid P_L(0)\). For \(n\ge2\), that seed condition suffices for divisor 24 even in the small-defect case. This covers every such action on an orthogonal sum of at least two Niemeier lattices, allowing the action to mix factors, and diagonal actions on at least two arbitrary fixed-point-free type-zero order-nine seeds. In rootless rank 48, the residual \(s=t=6\) case is equivalent to \(27\mid N_4(L)\); its cube-fixed lattice has \(N_4(F)=27+D_h>0\), excluding a seed of minimum norm at least six in that branch. The [rank-48 shell theorem](../work/order-nine-rank48-shell.md) independently proves \(27\mid N_4(L)\) there by harmonic-theta second moments and the local projector. More generally, the quadratic trace theorem and the exact residue force \(27\mid P_L(0)\) whenever \(s>0\) and \(t\ge6\).

An [actual Coxeter–Todd construction](../work/order-nine-coxeter-todd.md) gives a rootless rank-48 even unimodular seed by tetracode gluing of \(K_{12}^4\), with \(\Phi_3^6\Phi_9^6\) action, cube-fixed lattice \(K_{12}\), and \(30240\) norm-four vectors. Its orbifold has \(W_1=0\), \(\dim W_2=4176\), and character \(j^2-1488j+163944\). Every diagonal tensor power has divisor 24 at its critical grade and \(v_3(P_{W_m}(0))\ge4m-2\). This family has no earlier rank-four Gram-unit witness. The construction is certified by an actual integral rank-48 Gram matrix and isometry; no new orbifold isomorphism type is claimed.

The [order-nine boundary theorem](../work/order-nine-elliptic-boundary.md) gives the exact condition \(3\mid\dim(U^k)_n\) when \(3\nmid n\), for the specific canonical order-three quotient of \(U=V_L^{\operatorname{orb}(g^3)}\). An integral nonnegative formal sector deformation preserves the exact lattice seed character while changing the intermediate and final constants by 24 and 8. It retains full modular covariance and the first-step divisor, but has no asserted VOA realization. Thus those modular and coefficient conditions alone do not settle the remaining factor three.

The completed [kernel classification and square-character argument](../work/lattice-even-kernel.md#general-sufficient-condition) now gives the sufficient condition

\[
\boxed{48\mid P_L(0)\quad\Longrightarrow\quad12\mid n\dim W_n,
\qquad Z_{V_L}=P_L(j),}
\]

for **every type-zero order-four automorphism** of a lattice VOA. For odd \(n\), its conclusion is the stronger \(12\mid\dim W_n\). Every nontrivially orthogonally decomposable even unimodular seed satisfies this condition, even when the automorphism mixes its factors. The [binary Construction-A theorem](../work/lattice-seed-exclusion.md) also proves the condition for every even unimodular lattice with a norm-two orthogonal frame. Hence every type-zero order-four orbifold of either seed family satisfies Lin–Pei.

For genuine order-four lattice isometries and odd \(n\), the remaining condition is divisibility by four of the specific negative eigenspace in the intermediate involution step. An invariant rank-two projection proves it under the note's odd-pairing and multiplicity conditions. The [characteristic-shift refinement](../work/lattice-order-four-shift.md) proves that a full fixed lattice with pairing content four has twisted multiplicity divisible by sixteen when \(n\) is odd, including shifts cancelling order-eight standard lifts. The [cyclic-kernel classification](../work/lattice-kernel-jump.md) now also covers content jumps from one or two to four: the three possible branches force twisted multiplicities divisible by sixteen, eight, and four, respectively. Thus surviving-kernel content four suffices for the multiplicity hypothesis, and an odd pairing in the minus-one eigenlattice completes twelve-divisibility. The new current-orbit arguments below complete the remaining even-pairing branches. No arbitrary composite-order or iteration theorem is asserted.

The odd-pairing condition cannot be forced in that branch. The [characteristic-shift note](../work/lattice-order-four-shift.md) constructs an actual rank-120 example with \(n=5\), fixed-lattice content four, and only even pairings on the minus-one eigenlattice. Its canonical orbifold still has \(\dim W_5=424753365709248\), divisible by 24. The example also tests the essential square-sector projection: its two integer-weight eigenspaces have unequal dimensions, so simply taking half of the full twisted dimension is incorrect.

The new [square-sector analysis](../work/lattice-square-sector.md) proves the exact coefficient bound \(T(2,1)\in2^{(s-q_4)/2}\mathbb Z((q))\), where \(s\) is the multiplicity of the eigenvalue \(i\) and \(q_4\) counts the order-four factors of the fixed discriminant group. For odd \(n\), when the full fixed lattice \(K=L^\nu\) has content four and the minus-one pairings are even, the square-fixed lattice is twice an integral unimodular form. This identifies the square characters with ordinary and shadow lattice characters and proves eight-divisibility of both constant coefficients. A shadow constant lemma uses cancellation; coefficientwise shadow eight-divisibility is false. The exact remaining condition is \(z+b\equiv0\pmod{16}\), with \(z=\operatorname{CT}Z_{V_L}\) and \(b=\operatorname{CT}\operatorname{Tr}_{V_L}(g^2q^{L_0-n})\). Separate eight-divisibility of these terms does not settle that congruence; the new square-fixed current argument does.

The stronger [seed-character criterion](../work/lattice-square-parity.md) now resolves this condition precisely. For odd \(n\), with \(K=0\) or full fixed-lattice content four, and even minus-one pairings,

\[
\boxed{12\mid\dim W_n\quad\Longleftrightarrow\quad48\mid P_L(0),
\qquad Z_L=P_L(j).}
\]

A sharper discriminant bound excludes the earlier small square-defect branches and yields \(z+b\equiv P_L(0)\pmod{16}\). The [content-one kernel theorem](../work/lattice-kernel-one.md) proves the same equivalence after a jump from full fixed content one to surviving content four. The [remaining content-two theorem](../work/lattice-even-kernel.md) separates square-fixed current cases from two further cases with exactly this criterion. In those cases the square's surviving fixed lattice is \(\sqrt2J\) with \(J\) even unimodular; an even/odd neighbor identity and the shadow expansion give the same congruence modulo sixteen. This completes the kernel cases and proves the general sufficient condition above.

The extra parity is not a property of every actual indecomposable seed. The [explicit lattice calculation](../work/seed-theta-obstruction.md) constructs the even unimodular indecomposable lattice \(A_{120}[11]\) with

\[
P_L(0)=36558611902824\equiv24\pmod{48}.
\]

This is not a VOA counterexample. The [outer-quotient corollary](../work/seed-theta-obstruction.md#every-order-four-automorphism) proves \(12\mid\dim W_n\) for every type-zero order-four automorphism whenever \(O(L)/W_{\mathrm{root}}\) has no element of order four. The chamber-preserving normal form then has underlying isometry of order at most two. For \(A_{120}[11]\), this quotient is \(C_2\), so every shifted presentation is covered. The same applies to the family \(A_{m^2-1}[m]\) at rank divisible by twenty-four. Separately, a preserved full-rank sum of even-rank \(A\) root components excludes the original full-fixed-content-four action by the [root calculation](../work/lattice-seed-exclusion.md). The completed order-four theorem rules out such an action in every branch where bad seed parity would violate Lin–Pei. It does not imply that every seed has good parity.

The [equivariant neighbor theorem](../work/lattice-neighbor-parity.md) excludes another actual search family. If a seed is \(M\perp E_8^3\), and the isometry preserves each summand and squares to minus one on each \(E_8\), every stable even first two-neighbor has polynomial constant divisible by 384. The new lattice may be indecomposable. This statement concerns that first step; it does not assert parity preservation through arbitrary subsequent neighbors.

The [Griess odd-shell theorem](../work/griess-odd-shell.md) covers every lattice \(L(M,N,k)\) from an actual even Niemeier polarization, for every \(k\ge3\), with roots allowed in all inputs. Every positive odd-index theta coefficient is divisible by sixteen. For odd \(k\), this proves \(48\mid P_L(0)\), hence \(12\mid\dim W_k\) for every type-zero order-four automorphism of the seed. For even \(k\), the universal divisor six already proves Lin–Pei. The proof uses the shell second-moment identity, even two-neighbors, and exact support counts, without enumerating polarizations. The [scaled-\(E_8\) proof](../work/rooted-griess-parity.md) separately covers every even unimodular overlattice of \((\sqrt2E_8)^9\).

For every odd \(k\ge3\), the [explicit signed-coordinate action](../work/griess-order-four.md) has an order-four type-zero standard lift and produces an actual holomorphic orbifold with \(X_1=0\) and \(12\mid\dim X_k\). Its odd twists have minimum \((9k+3)/8\), and its square twist has minimum \(3(k-1)/2\). For \(k\ge5\), all lie above the distinguished grade. This supplies actual current-free examples within the proved family, while the divisibility result also covers other type-zero order-four actions on the seeds.

For arbitrary odd-parameter seeds, the [finite shell formula](../work/lattice-shell-parity.md) computes \(P_L(0)/2\pmod8\) from actual odd-indexed shell counts and explicit finite weights. It does not assume that an order-four action makes every relevant shell divisible by eight. At rank 72 a rootless seed has \(P_L(0)\equiv N_3\pmod{48}\); at rank 120 the rootless formula is \(P_L(0)\equiv N_5+12N_3+16N_2\pmod{48}\). Here \(N_m\) counts vectors of norm \(2m\).

The [quaternion root-glue theorem](../work/d4-glue-family.md) covers every discriminant gluing of \(N=\sqrt2J\) and \(M=D_4^{4n}\), where \(J\) is any positive definite even unimodular lattice of rank \(8n\). These gluings exist and satisfy

\[
\boxed{\Theta_L(\tau)\equiv\Theta_J(2\tau)\pmod{16}.}
\]

For odd \(n\), this proves \(48\mid P_L(0)\), hence twelve-divisibility for every type-zero order-four orbifold of the seed. For even \(n\), the universal factor six already gives Lin–Pei. At \(n=3\), taking \(J\) to be Leech makes every such gluing indecomposable, with exactly the root system \(D_4^{12}\). The proof uses a quaternion action free on nonzero vectors within each \(D_4\) discriminant coset and opposite-vector pairing on the other cosets. Its displayed action has an outer class of order at most two, but the seed-parity conclusion applies to every type-zero order-four automorphism.

The [Gaussian gluing model](../work/gaussian-glue-model.md) describes the fixed-point-free family with minus-one lattice \(\sqrt2J\), where \(J\) is even unimodular. For Gaussian complement \((M,\iota)\), \(\iota^2=-1\), write \(t=\operatorname{rank}J\) and \(2s=\operatorname{rank}M\). The model identifies the precise quotient for gluing, including the defect \([M:(1-\iota)M^*]=2^{s-t}\), and gives the exact positive odd-shell identity \(a_m(L)=a_m(M)+8S_m(f)\). At rank 72 with \(t=s=24\), \(8\mid a_3(M)\), and the exact condition is

\[
48\mid P_L(0)\quad\Longleftrightarrow\quad a_3(M)/8+S_3(f)\equiv0\pmod2.
\]

Here \(S_3(f)\) is an explicit finite count from the actual discriminant gluing. The [current-orbit theorem](../work/gaussian-current-orbit.md) now proves the cancellation, with the stronger result

\[
\boxed{48\mid P_L(0)\quad\text{for every actual Gaussian graph seed with }J\ne0.}
\]

It holds for all \(s\ge t>0\), without rootlessness or type zero. Choose two currents of pairing two from \(\sqrt2J\). Independent sign and Gaussian-unit actions make their mixed quadratic trace divisible by eight on every grade, including the exceptional pure summands. The corrected modular trace identity gives \(48\mid\operatorname{CT}(E_2Z_L)\), while the exact congruence \(\operatorname{CT}(E_2P(j))\equiv P(0)\pmod{720}\) proves the claim.

Consequently **every type-zero order-four automorphism on any such seed satisfies Lin–Pei**, whether or not it preserves that gluing. The theorem also completes **every type-zero order-four action admitting a fixed-point-free shifted-lift lattice presentation**. The shift is removable by conjugacy. For odd \(n\), odd minus-one pairings use the established projection argument; even pairings force the Gaussian model with \(J\ne0\). The conclusion in both branches is the stronger \(12\mid\dim W_n\). For even \(n\), the earlier universal factor six suffices. This earlier theorem does not assert good seed parity in the odd-pairing branch. The new arguments next cover every presentation with a nonzero fixed space.

The [square-fixed current theorem](../work/square-fixed-current-orbit.md) extends the seed result to \(F=L^{\nu^2}=\sqrt2J\), with \(J\) integral unimodular, whenever one of the fixed or minus-one eigensublattices has pairing content two. The signed powers of \(\nu\) give eight-element mixed momentum orbits; pure \(F\) momenta have two even charges. A pairing-ideal argument then gives \(48\mid P_L(0)\). Odd-\(n\) type zero and the discriminant bounds force this content condition in every previously remaining full-even square-fixed branch. The action on \(F^*/F\) may be nontrivial, and \(J\) need not be even.

The [asymmetric current theorem](../work/even-charge-orbit.md) handles both index-two square-kernel branches. Here \(F_0=\sqrt2J\subset F\) has index two and \(J\) is even unimodular. For the minus-one lattice \(N\), the reviewed Smith bounds produce \(h\in N\cap2F^*\), \(k\in N\), with \((h,k)\equiv2\pmod4\). Pure momenta outside \(F_0\) either have zero charges or form four-element orbits with even charge product. All shell traces are again divisible by eight, giving \(48\mid P_L(0)\). An exhaustive audit against the fixed-kernel classification shows that these two arguments close every branch left by the earlier projection and current theorems. This proves the all-order-four conclusion above; it does not assert \(48\mid P_L(0)\) for every seed or cover type-two actions.

The separate [odd-neighbor action proof](../work/odd-neighbor-action-obstruction.md) covers every equivariant finite odd-neighbor chain from \(A_{m^2-1}[m]\) with the original rational signed-permutation isometry retained. Equality of its embedded local action at two forces the orbifold into a proved branch even when the neighbor loses the original roots. The full order-four theorem now subsumes this divisibility conclusion; the direct local obstruction does not assume preservation of seed parity.

The separate [Niemeier coset identities](../work/niemeier-coset-parity.md), [Gaussian modular relation](../work/gaussian-modular-rigidity.md), [Leech specialization](../work/leech-glue-parity.md), and [glue-independence lemma](../work/gaussian-glue-independence.md) retain more detailed coefficient information. In particular, the rank-72 mixed parity reduces to the pairing of norm-four Niemeier and norm-eight Gaussian cosets. The current argument proves that this pairing cancels \(a_3(M)/8\) modulo two; individual Gaussian coset eight-divisibility remains false.

The [equivariant odd-neighbor construction](../work/odd-neighbor-search.md) retains all action hypotheses and gives a search beyond the original signed-coordinate presentation. Eighty specified 5-neighbor presentations of a Leech-cubed seed produce indecomposable rank-72 lattices with four initial theta series, all passing the seed criterion. The default example has \(\Theta_L=1+125584q^2+11747328q^3+O(q^4)\) and \(P_L(0)=-99947520\). Its Gaussian complement has a nonzero discriminant coset with exactly four norm-two vectors, so uniform eight-divisibility of all such coset shells is false. The corresponding minus-one shell has sixteen vectors and the full seed still has good parity. The finite search neither proves parity preservation under all odd neighbors nor constructs a counterexample.

The [prime-thirteen construction](../work/prime-thirteen-neighbor.md) supplies eighteen further actual indecomposable neighbor presentations, each with \(\Theta_L=1+51328q^2+4984320q^3+O(q^4)\) and \(P_L(0)=-56810496\). The unchanged minus-one lattice is \(\sqrt2E_8^3\). An exact marked calculation gives \(|M_6|=37120\) and checks all 360 relevant norm-five Gaussian cosets, whose counts are individually divisible by eight in the default example. No isometry distinction among these eighteen presentations is asserted.

The [square-current theorem](../work/lattice-square-current.md) closes further odd-\(n\) cases without an odd-pairing assumption on the minus-one lattice. It applies when the fixed lattice has even pairings and a vector of norm two modulo four, while the surviving kernel has pairings divisible by four. The square \(g^2\) then fixes \(V_F\) pointwise, where \(F=L^{\nu^2}\), and its currents give \(24\mid\dim U_n\), hence \(12\mid\dim W_n\). For fixed-lattice content one or two, the kernel multiplicity theorem extends to all surviving-kernel contents divisible by four, adding the rank-one case with contents two and eight. In every odd-\(n\) case not already settled by currents in \(W\), it gives the exact equivalence \(12\mid\dim W_n\) if and only if \(24\mid\dim U_n\).

The type-zero condition on the original order-four action is essential to that remaining target. The [anomaly diagnostic](../work/lattice-order-four-anomaly.md) constructs an actual \(A_2^{12}\) Niemeier fourvolution of type two whose square is type zero and has \(\dim U_1=36\). This violates the stronger intermediate divisor 24, while satisfying Lin–Pei. Its ternary glue, lift order, anomaly, and weight-one dimension are checked explicitly.

## Arithmetic reduction and closure

Every target character is a monic polynomial \(P(j)\in\mathbb Z[j]\) of degree \(n\), and

\[
\operatorname{CT}_qP(j)\equiv P(0)\pmod{24}.
\]

An elementary proof uses \(E_4\equiv1\pmod{24}\) and the logarithmic derivative of \(\prod_{m\geq1}(1-q^m)^{-24r}\). Thus the unknown universal constraint is exactly \(12\mid nP(0)\). The congruence transfers that question; it does not settle it. See [the modular route](../work/modular-route.md) and its [independent review](../work/arithmetic-review.md).

The following closure statements are proved in [the construction route](../work/construction-route.md):

* Tensor products of satisfying VOAs satisfy the target.
* A tensor product of holomorphic factors of central charges \(8k_i\), totaling \(24n\), has \(24\mid d_n\) if any factor's charge is not divisible by 24. Such a product character has a positive power of \(j\) as a polynomial factor.
* If \(f\in\mathbb Z[j]\), \(D=\gcd(24,\operatorname{CT}f)\), and \(G_{f,N}\) is the full symmetric-product DMVV coefficient, then \(D/\gcd(D,N)\mid\operatorname{CT}G_{f,N}\).
* The same divisibility holds for an integral regular cyclic-permutation orbifold character with the ordinary orbifold sum without discrete torsion. Its constant term is \(N^{-1}\sum_{d\mid N}J_2(N/d)\operatorname{CT}(f^d)\), where \(J_2\) is the Jordan totient of order two.

The last two identities prove Lin–Pei preservation for an actual holomorphic orbifold with the stated character formula, once the seed satisfies the conjecture. They do not establish the existence of every formal orbifold or identify its fixed-point algebra with a holomorphic extension.

Preservation is now proved for **every finite permutation group** \(H\le S_N\) with the ordinary character formula without discrete torsion. For every \(f\in\mathbb Z[j]\),

\[
\boxed{\gcd(12,\operatorname{CT}f)\mid N\operatorname{CT}F_H(f).}
\]

In particular \(12\mid m\operatorname{CT}f\) implies \(12\mid mN\operatorname{CT}F_H(f)\). The [permutation-closure proof](../work/permutation-closure.md) first establishes that an integral polynomial \(f(j)\) is the specialization of an integral weakly holomorphic Jacobi form of weight zero and index \(m\) exactly when \(12\mid m\operatorname{CT}f\). The refined permutation sum preserves integrality and multiplies the index by \(N\); its weight-two Taylor identity then gives the divisor. The Jacobi lift is an auxiliary arithmetic object, and is not claimed to be a physical refined character. The stronger base-24 statements above remain specific to their proven cases.

The full \(n=1\) case follows from the rigorous Schellekens-list theorem, independently of Moonshine uniqueness; all possible dimensions are multiples of 12. The residue class \(12\mid n\) is tautological. The [literature audit](../work/literature-audit.md) verifies these scopes and separates established arithmetic from conditional TMF input.

The [TMF normalization audit](../work/tmf-character-normalization.md) proves the exact equivalence \(\Delta^{-2n}Z_V\in\operatorname{im}(\pi_{-48n}\mathrm{TMF})\) if and only if the target divisor holds. It follows from the known integral image basis and \([q^0]Z_V\equiv P_V(0)\pmod{24}\), without constructing a class from \(V\). The positive normalization \(\Delta^nZ_V\) demands a stronger divisor and already fails to lift for the actual charge-24 \(A_{1,4}^{12}\) example. The inspected 2024–2026 sources supply approximations, announced constructions, or complex modular geometry; none of the checked statements establishes the required universal integral character lift.

The [height-two construction](../work/tmf-k2-character-obstruction.md) retains the required two-primary coefficient obstruction in \(R=L_{K(2)}\mathrm{TMF}\): the degree-\(-48n\) edge image is \(\Delta^{-2n}(A_n\mathbb Z_2+j\mathbb Z_2[[j]])\), where \(A_n=2^{\max(0,2-v_2(n))}\). The [full framed sigma comparison](../work/framed-sigma-comparison.md) now constructs a String lift whose actual Borel sigma Euler trace equals \(\Delta^{-2n}Z_V\) for every specified framed extension. This gives \(A_n\mid\dim V_n\); together with the independent framed factor three it proves the full target for every framed VOA. The earlier [phase handoff](../work/framed-sigma-phase-gap.md) is historical: its reference comparison gap is closed. No corresponding lift for an arbitrary unframed VOA is constructed.

The [nonvanishing decomposition](../work/sigma-nonvanishing-decomposition.md) expresses every admissible virtual sign representation at a nonzero Euler pair as an integer combination of rank-sixteen affine-flat blocks avoiding the zero fibre. For independent holonomies each block lies in a shifted vacuum row or column. The [overlap complex-description theorem](../work/sigma-overlap-complex-restriction.md) realizes the restrictions of one fixed normalized Spin lift and String structure by complex bundles on every subgroup generated by the parity word and at most three codewords. The [complex cubical calculation](../work/complex-sigma-clifford-comparison.md) supplies the spectral phase on those matched restrictions. The full comparison then uses one intrinsic, framed partial Thom character on every holonomy pair, including where the full Euler class vanishes. Its exact frame transitions give all Clifford fusion laws, one global torsion change normalizes the vacuum, and a further torsion change reaches every actual relative extension. Thus the local descriptions now yield a coherent global comparison.

The [odd-holonomy obstruction](../work/odd-holonomy-sigma-obstruction.md) limits a direct extension of this Borel trace to mixed-order fermion groups. At the prime two, the trace for the explicit parity-by-three group is one third of its parity-subgroup trace, whereas its actual type-zero bosonic orbifold has a different lattice character. Both global Spin and String data exist and have the specified normalization. Thus these data alone do not identify the full physical orbifold character; this is a comparison obstruction, not a Lin–Pei counterexample.

The [quartic fermion comparison](../work/quartic-fermion-sigma-comparison.md) proves the exact spectral/physical equality for scalar quarter-turns on \(N=8m\) complex fermions. Exactly one of the two parity-normalized Spin lifts induces a type-zero bosonic quotient, and its sigma Euler character agrees pointwise with the actual fermion trace after the parity shifts. The averaged character is that of the explicit even unimodular lattice \(L_m\); the other lift gives \(Z_{D_N^+}-Z_{L_m}\), with the same eta normalization. At \(N=24\), the two normalized characters are \(j-120\) and 504. These lattices have norm-four frames, so the new result tests the comparison beyond elementary binary groups without enlarging the proved VOA class. A general finite two-group comparison still requires its actual coherent sector normalization and treatment of quotient pairs with noncommuting lifts.

The [quaternion comparison](../work/quaternion-fermion-sigma-comparison.md) supplies a nonabelian example for every positive even \(n\). The canonical \(Q_8\) representation on \(48n\) real fermions has a global String lift, and its bosonic \(C_2^2\) quotient has zero full anomaly and an actual strongly rational holomorphic extension \(\mathcal W\). All six quotient pairs without commuting lifts have zero trace on the actual twisted modules, independently of their scalar normalization. The two character sums therefore give

\[
Z_{\mathcal W}=\frac{3Z_{V_{L_{3n}}}-Z_{V_{D_{24n}^+}}}{2},
\qquad
\phi_2(\tau_{Q_8}e_\sigma)=\Delta^{-2n}Z_{\mathcal W}.
\]

Both coherent discrete-torsion choices have this character. The character average gives divisor twelve; the actual weight-one factor \(C_{12n,1}\) gives the stronger divisor twenty-four by the established intrinsic current theorem. Framing and isomorphism of the two extensions are not asserted. Other normalized Spin choices have the same vanishing String obstruction but nonzero quotient anomalies, so they do not satisfy this actual-extension construction.

The [dihedral comparison](../work/dihedral-fermion-sigma-comparison.md) extends this construction to every positive \(n\), including odd parameters. For the order-eight dihedral action on \(48n\) real fermions, exactly two parity-normalized Spin lifts have anomaly-free bosonic quotient. Each gives actual strongly rational holomorphic extensions with

\[
Z_{\mathcal W}=\frac{Z_{V_{L_{3n}}}+2Z_{V_{P_n}}-Z_{V_{D_{24n}^+}}}{2},
\qquad
\phi_2(\tau_{D_8}e_\sigma)=\Delta^{-2n}Z_{\mathcal W}.
\]

Here \(P_n\) is the explicit reflection-orbifold lattice in that theorem. A modified \(D_{16}\) representation supplies one global String reference whose two binary vacuum defects agree; the single global torsion adjustment therefore normalizes both simultaneously while retaining the good cyclic-four restriction. The six quotient pairs without commuting lifts again have zero actual trace. Both coherent discrete-torsion choices have the displayed character, and ordinary lattice divisibility gives \(12\mid\dim\mathcal W_n\). At \(n=1\), the character is \(j-444\) and the critical dimension is \(300\), so divisor twenty-four does not hold throughout this family. A corresponding general finite-two-group comparison is still unproved.

The [eight-dimensional extraspecial gate](../work/extraspecial-eight-first-gate.md) determines the full obstruction for the real Pauli group \(2_+^{1+6}\) acting on \(48n\) fermions: its relevant Pontryagin class has exact order two, and among all 64 normalized Spin actions the bosonic quotient has zero full anomaly exactly for the canonical action at even \(n\). The [actual extension and frame theorem](../work/extraspecial-eight-framed-orbifold.md) constructs the \(2^{15}\) coherent magnetic extensions in that case. Compact triality on each embedded \(V_{D_4}\) block gives a full pointwise fixed Ising frame, inherited by every extension. Their weight-one algebra is \(D_{3n}\) at level eight, but they are already covered by the full framed theorem: \(3\cdot2^{\max(0,2-v_2(n))}\mid\dim\mathcal W_n\). All 2016 ordered quotient pairs with anticommuting lifts have zero actual twisted trace. No equality among the extension characters, or comparison with the original nonabelian group's sigma transfer, is asserted.

The [real-sixteen Pauli construction](../work/extraspecial-sixteen-unframed-orbifold.md) gives an actual unframed family. For every positive even \(n\), its canonical \(C_2^8\) quotient action on \(V_{D_{24n}^+}\) has \(2^{28}\) coherent magnetic extensions \(W_{n,c}\), all strongly rational and holomorphic, with current algebra \(D_{3n/2}\) at level sixteen. Every extension is unframed for even \(n\ge4\): its weight-two space is the invariant seed space, where an Ising frame would have a zero-mode trace \(1/2\) on the odd fermion ground space, while the sixteen-dimensional Pauli multiplicities force an integer trace. The [critical-character theorem](../work/extraspecial-sixteen-character-divisibility.md) proves \(6\mid\dim(W_{n,c})_n\) for every positive even \(n\) and every coherent choice. An external orthogonal complex structure proves untwisted evenness; the actual twisted Fock representation and its coherent ground character give one common parity for all 120 contributing fluxes. Their even number supplies the remaining factor two, with factor three from the level-sixteen currents. At \(n=6\), every critical dimension is \(2142418604476683264+14928N_+(c)\), hence divisible by 48. Averaging over actual coherent choices gives \(\mathbb E N_+=105/2\), so at least two extensions have different actual characters. No arbitrary sign distribution, pairwise distinctness of all choices, or original-group sigma comparison is assumed.

## Background-charge BRST realization

The [background-charge construction](../work/background-charge-brst.md) realizes \(V_n\) as finite relative BRST cohomology concentrated in one ghost degree for every \(n\), without unitarity. A rank-two Lorentzian background charge supplies the compensating central charge, and an algebraic quartet argument proves concentration. A finite momentum slice has Euler character \(Z_V\), but every fixed polynomial momentum moment on that slice is a polynomial in \(q\,d/dq\) and cannot have the required nonzero \(E_2Z_V\) anomaly. For \(n\ge2\), the full momentum sum fails finiteness. These constructions also work for the formal Virasoro-module countermodels, so this realization alone gives no divisibility.

## Verified obstruction to a formal proof

The formal characters \(j^n+1\) have positive integral Virasoro-primary multiplicities at every positive weight, but violate the target whenever \(12\nmid n\). For \(n\geq2\), the variants \(J^n+1\), \(J=j-744\), additionally have no weight-one state and retain nonnegative integral Virasoro multiplicities in all weights. Complete bounds, including the vacuum descendant subtraction, are in [the modular route](../work/modular-route.md). These are representations of the Virasoro algebra, not constructions of holomorphic VOAs.

Further checks also leave a realization gap:

* Every finite tower of arbitrary finite permutation transforms of the displayed formal seeds preserves integrality, positivity, modularity, a unique leading vacuum term, and nonnegative integral Virasoro-primary multiplicities. The \(J^n+1\) towers also retain \(V_1=0\) for \(n\geq2\). The proof constructs graded centralizer representations with rescaled Virasoro actions, without vertex operators or actual twisted sectors; see [the general permutation route](../work/permutation-general.md).
* A degree-48 invariant polynomial in Ising characters has nonnegative integral symmetrized multiplicities, vacuum multiplicity one, and specialization \(j+1\). The exact module multiplicities of an actual framed VOA exclude this polynomial, pinpointing information lost by symmetrization; see [the framed route](../work/framed-route.md).
* Published complex modular amplitudes through genus four allow arbitrary central-charge-24 current dimension. The newer all-genus Teichmüller construction covers the target class, but supplies no required integral sewing or index statement. See [the geometry route](../work/geometry-route.md), including the checked scope of its sources.
* The actual Moonshine character has no nonnegative integral Jacobi lift at index one: the unique vacuum coefficient would force two charged states at energy zero, where its character constant is zero. Thus an intrinsic refinement at index \(n\) must allow cancellations. The [integral-refinement audit](../work/geometric-integrality.md) also proves that local integral coevaluation requires unimodular invariant pairings; ordinary integral vertex products are insufficient. A hypothetical VOA with \(\dim V_2=1\) at charge \(24n\) cannot have a self-dual degree-two integral form over \(\mathbb Z_{(3)}\) containing its conformal vector. This is a restriction on an extra integral structure, not a VOA nonexistence result.
* A universal auxiliary multiplier cannot provide the missing signed refinement: if \(Z_VA_n(\tau,z)\) is an integral weight-zero Jacobi lift at index \(m\) for every actual charge-\(24n\) VOA and specializes to \(Z_V\), then \(12\mid m\). Two actual seeds with no common character zero prove this, even if the multiplier is initially allowed to be meromorphic. Charge-preserving Euler characteristics of complexes with that same auxiliary factor have the same obstruction. The [signed-refinement analysis](../work/signed-refinement.md) also rules out the normalized balanced nonzero-mode product \(R^{2m}\) at the second-order anomaly identity.
* Admissible changes of conformal vector on a fixed underlying vertex algebra preserve the VOA isomorphism class and character; see [the conformal-shift obstruction](../work/conformal-shift.md).

None of these statements proves the universal claim false. They identify conditions too weak to prove it, and preserve the distinction between formal partition data and an actual VOA.

The [genus-two arithmetic theorem](../work/genus-two-arithmetic.md) adds a precise conditional result. If an integral Siegel Fourier form of weight \(12n\) has Witt restriction \((\Delta^nP(j))\otimes(\Delta^nP(j))\), then \(12/\gcd(12,n)\) divides \(P(0)^2\). For an actual character this proves the full target for even \(n\), and half its divisor for odd \(n\). Fourier integrality is an additional premise and is false for actual VOAs in general, as the counterexample below proves. At charge 24 the complete Fourier-integral family permits the formal character \(J+6\), showing that this premise and the two boundary restrictions still miss the odd-parameter factor two. Separately, the actual \(E_8^3\) normalized theta function has standard sewing coefficient \(25/12\), despite integral Siegel Fourier coefficients; the two coordinate notions of integrality must be distinguished.

The [genus-three weight-twelve theorem](../work/genus-three-arithmetic.md) removes that charge-24 formal exception under the stronger genus-three premise. For every integer \(d\), the unique rational genus-three form with full diagonal restriction \(f_d^{\otimes3}\), where \(f_d=E_4^3+(d-744)\Delta\), is Fourier-integral exactly when \(12\mid d\). A primitive integral basis has triple-diagonal image \(288\mathbb Z\) after setting each elliptic \(E_4\) to zero. In particular the formal character \(J+6\) has no such integral genus-three lift. This is an exact weight-twelve result; it proves neither the higher-weight integral image nor universal VOA Fourier integrality.

An independent [genus-three coefficient bound](../work/genus-three-coefficient-bound.md) proves, at every prime, that the full diagonal coefficient box through six detects weight-36 forms, and the box through one detects weight-12 forms. The proof uses genus-two trace bounds and torsion evaluation, repairing the needed low-weight implication without relying on the problematic higher-genus product estimate. The weight-twelve integral-basis argument therefore has an independent finite-determination input.

The [weight-36 arithmetic theorem](../work/genus-three-weight36.md) proves that every genus-three Siegel modular form of weight 36 with Fourier coefficients integral at two satisfies \(\lambda(F)\in32\mathbb Z_{(2)}\). Here \(\lambda=(\ell\otimes\ell\otimes\ell)W_3\), with \(\ell(g)=-27302400[q^0]g+108900[q]g-672[q^2]g+[q^3]g\). An exact certificate gives \(55\lambda(F)=32\sum_T n_Ta(F;T)\) using 93 Fourier coefficients; its identity is checked on all 102 monomials of a known complex spanning family. It makes no full integral-image or determining-box claim and needs no coefficient bound. For an actual charge-72 VOA with this additional integrality premise and the usual diagonal factorization, \(\lambda(F)=P_V(0)^3\) gives the full divisor \(4\mid\dim V_3\). The actual charge-72 example below disproves that premise even for the selected 93 coefficients.

The [odd-weight Witt theorem](../work/genus-three-odd-witt.md) proves the all-parameter bound \(\lambda(F)\in16\mathbb Z_{(2)}\) for every odd \(n\) and every Fourier-integral genus-three form of weight \(12n\), where \(\lambda\) selects the constant coefficient in the triple elliptic \(j\)-polynomial. Under actual diagonal factorization, \(\lambda=P_V(0)^3\), so \(4\mid\dim V_n\). Combining this with the genus-two theorem would prove the full Lin–Pei conjecture for every \(n\) if the normalized forms were Fourier-integral at two and three. The modular implication is established for all parameters; its universal VOA premise is false.

The [actual nonintegrality theorem](../work/genus-two-nonintegrality.md) disproves universal normalized Siegel Fourier integrality. An \(m\)-cycle orbifold of tensor powers of the charge-24 VOA with weight-one algebra \(A_{1,4}^{12}\), followed by a Moonshine tensor factor, is an actual strongly rational holomorphic VOA of charge \(24(m+1)\). Its Fourier coefficient at \(\begin{psmallmatrix}1&1/2\\1/2&1\end{psmallmatrix}\) is \(144m-72+36/m\). At \(m=8\) this is \(2169/2\); powers of two and three give unbounded denominators at the respective prime. The coefficient follows from the universal current formula \(C_{111}-6\dim V_1+6c\), with Heisenberg normalization and the period-map correction included. The same boundary obstructs an integral genus-three lift. Every member nevertheless has critical dimension divisible by 24 through its Moonshine factor. Thus the conditional arithmetic theorems remain valid, while a universal higher-genus proof needs weaker arithmetic or a different refinement.

An [actual charge-72 example](../work/genus-two-charge72-nonintegrality.md) sharpens the obstruction at the first unresolved odd parameter. A root-\(A_2\) rank-32 lattice inversion gives \(A_{1,4}\); a swap orbifold of its square followed by an \(E_8\) factor has \(V_1=A_{1,8}\oplus E_{8,1}\). Its same genus-two coefficient is \(27615/2\). The corresponding genus-three boundary index occurs with nonzero weight in the 93-row certificate, so even integrality restricted to all selected coefficients fails. This VOA has \(24\mid\dim V_3\) by its level-one factor and is not a Lin–Pei counterexample.

The [genus-two first-box obstruction](../work/genus-two-box-one-obstruction.md) rules out universal integrality of a current-sensitive polynomial combination of its four first-box coefficients. At any fixed prime \(p\), coefficients in \(\mathbb Z_{(p)}[\dim V_1,c]\) can give an integral value on every actual VOA only if the current-contraction term cancels identically. The remaining expression depends only on elliptic data. A family with unbounded affine levels proves this obstruction; no statement about higher coefficient boxes follows.

The [genus-three descent theorem](../work/genus-three-siegel-descent.md) now supplies the actual complex form for every target VOA: its normalized Teichmüller section descends uniquely to a full-group Siegel modular form of weight \(12n\), holomorphic at the cusps, with the usual genus-two boundary and separating factorizations. The even Hodge weight, the genus-three Torelli cover, and extension across the codimension-two decomposable locus prove this. Fourier integrality remains a separate and false universal premise.

The [triangle calculation](../work/genus-three-triangle-nonintegrality.md) gives \([q_1q_2q_3]\mathcal C/4=K_2/2-K_1+2(N-c)\) and the full-rank \(A_3\) coefficient \(K_2/2-6K_1+24(N-c)\), where \(\mathcal C=[x_{12}x_{13}x_{23}]F_V\), \(N=\dim V_1\), and \(K_i=\operatorname{Tr}(A^i)\) for the raised current Killing form. The actual charge-72 example above gives respectively \(3455015/8\) and \(2891259/8\). Thus coefficientwise integrality fails even for this weaker triangle statistic and for a positive-definite Fourier index. The distinct normalized triangle constant \(\operatorname{CT}(\mathcal C/[4(\Delta_1\Delta_2\Delta_3)^n])=nt^3/288\), with \(t=\operatorname{CT}(E_2Z_V)\), is integral at two for odd \(n\) exactly when the required critical divisor four holds. Its integrality is not independent input.

The [genus-three first-box theorem](../work/genus-three-box-one-obstruction.md) classifies universally integral polynomial-weighted linear statistics on all indices with diagonal entries at most one. At any fixed prime, such a statistic must cancel both current contractions \(K_1\) and \(K_2/2\), reducing to a polynomial in \(N,c\); for constant weights the resulting span is \(1,N-c,(N-c)^2,(N-c)^3\). This uses actual VOAs with unbounded affine levels across all positive charges. At fixed charge, any integer multiplier clearing either \([q_1q_2q_3]\mathcal C/4\) or the \(A_3\) Fourier coefficient must be divisible by \(L_n^2/\gcd(L_n^2,18)\), where \(L_n=\operatorname{lcm}(1,\ldots,n)\). The multiplier bound concerns these two individual coefficients. The linear classification assumes polynomial weights in \(\mathbb Z_{(p)}[N,c]\) across all charges; its nonlinear extension is stated next, and larger boxes remain outside both results.

The [polynomial first-box theorem](../work/genus-three-polynomial-obstruction.md) extends this classification to arbitrary nonlinear polynomial statistics. For \(R=\mathbb Z_{(p)}\), or \(R=\mathbb Z\), a polynomial \(P\in R[N,c,K_1,K_2/2]\) has values in \(R\) on every actual target VOA if and only if \(P\in R[N,c]\). With constant polynomial coefficients in the seven box entries, the resulting algebra is exactly \(R[N-c]\). Two independently variable permutation lengths and the highest weighted degree in a \(p\)-adic limit prove the assertion. It concerns fixed polynomials across all positive charges; rational statistics, fixed-charge assertions, and larger boxes are not covered.

The [charge-32 theorem](../work/genus-two-charge32.md) proves Fourier integrality of the actual normalized genus-two form for every strongly rational holomorphic complex VOA with \(c=32\) and \(V_1=0\), without a unitarity assumption. An explicit integral polynomial in primitive Igusa generators is identified by separating factorization and the vanishing first sewing coefficient. The Barnes–Wall orbifold supplies an actual example; its tensor cube at charge 96 lies outside the tensor closure of lattice and charge-24 VOAs. This enlarges the verified genus-two integrality class, while its Lin–Pei divisor was already known.

## Verification and next step

The exact-integer checks were run with `uv`:

```sh
uv run research/lin-pei-divisibility/work/modular_check.py
uv run research/lin-pei-divisibility/work/construction_check.py
uv run research/lin-pei-divisibility/work/permutation_general_check.py
uv run research/lin-pei-divisibility/work/permutation_congruence_check.py
uv run research/lin-pei-divisibility/work/cusp_check.py
uv run research/lin-pei-divisibility/work/lattice_defect_check.py
uv run research/lin-pei-divisibility/work/lattice_shift_check.py
uv run research/lin-pei-divisibility/work/isotropic_incidence_check.py 4 --barrier
uv run research/lin-pei-divisibility/work/isotropic_cutoff_check.py 4 --closed
uv run research/lin-pei-divisibility/work/isotropic_cutoff_check.py 4 --parity-witness
uv run research/lin-pei-divisibility/work/mixed_block_check.py
uv run research/lin-pei-divisibility/work/lattice_order_four_check.py
uv run research/lin-pei-divisibility/work/frame_rigidity_check.py
uv run research/lin-pei-divisibility/work/maximal_singular_parity_check.py
uv run research/lin-pei-divisibility/work/contraction_check.py
uv run research/lin-pei-divisibility/work/spin_vector_check.py
uv run research/lin-pei-divisibility/work/ground_count_cancellation_check.py
uv run research/lin-pei-divisibility/work/moonshine_matrix_check.py
uv run research/lin-pei-divisibility/work/seed_theta_check.py
uv run research/lin-pei-divisibility/work/ground_count_exact.py 0 1 2
uv run research/lin-pei-divisibility/work/balanced_ground_example.py
uv run research/lin-pei-divisibility/work/redistribution_check.py
uv run research/lin-pei-divisibility/work/lattice_shell_parity_check.py
uv run --with sympy python research/lin-pei-divisibility/work/virasoro_arithmetic_check.py
uv run research/lin-pei-divisibility/work/mixed_redistribution_check.py
uv run research/lin-pei-divisibility/work/transverse_plane_check.py
uv run research/lin-pei-divisibility/work/structured_ground_count.py
uv run research/lin-pei-divisibility/work/local_support_check.py
uv run research/lin-pei-divisibility/work/character_stabilizer_check.py
uv run research/lin-pei-divisibility/work/commutator_grade_three_check.py
uv run research/lin-pei-divisibility/work/lattice_orbifold_character_check.py
uv run research/lin-pei-divisibility/work/mixed_charge48_check.py
uv run research/lin-pei-divisibility/work/odd_neighbor_check.py --samples 4
uv run research/lin-pei-divisibility/work/odd_neighbor_check.py --complement
uv run research/lin-pei-divisibility/work/pair_replacement_check.py
uv run research/lin-pei-divisibility/work/local_support_incidence_check.py
uv run research/lin-pei-divisibility/work/paired_fermion_check.py
uv run research/lin-pei-divisibility/work/circulant_ground_count.py
uv run research/lin-pei-divisibility/work/tensor_griess_moment_check.py
uv run research/lin-pei-divisibility/work/tensor_contraction_rank_check.py
uv run research/lin-pei-divisibility/work/split_neighbor_check.py --sample
uv run research/lin-pei-divisibility/work/split_neighbor_check.py --split --coset
uv run research/lin-pei-divisibility/work/gaussian_beta_modular_check.py
uv run --with sympy python research/lin-pei-divisibility/work/virasoro_contraction_probe.py
uv run --with sympy python research/lin-pei-divisibility/work/virasoro_derivative_check.py
uv run --with sympy python research/lin-pei-divisibility/work/virasoro_parameter_check.py
uv run --with sympy python research/lin-pei-divisibility/work/kernel_primary_trace_check.py
uv run research/lin-pei-divisibility/work/module_orbit_fourier_check.py
uv run research/lin-pei-divisibility/work/singular_ground_gauss_check.py
uv run research/lin-pei-divisibility/work/ground_cancellation_test.py
uv run research/lin-pei-divisibility/work/pair_level_check.py
uv run research/lin-pei-divisibility/work/mixed_primary_casimir_check.py
uv run research/lin-pei-divisibility/work/ground_trace_cancellation_check.py
uv run --with sympy python research/lin-pei-divisibility/work/virasoro_character_check.py
uv run research/lin-pei-divisibility/work/balanced_dual_count_check.py
uv run research/lin-pei-divisibility/work/cyclic_elliptic_check.py
uv run --with sympy python research/lin-pei-divisibility/work/virasoro_profile_check.py
uv run research/lin-pei-divisibility/work/extremal_charge48_check.py
uv run research/lin-pei-divisibility/work/extremal_primary_moment_check.py
uv run research/lin-pei-divisibility/work/quadratic_character_substitution_check.py
uv run research/lin-pei-divisibility/work/u16_pair_level_check.py
uv run research/lin-pei-divisibility/work/unrestricted_pair_count_check.py
uv run research/lin-pei-divisibility/work/small_block_charge_seventy_two_check.py
uv run research/lin-pei-divisibility/work/four_u16_extension_check.py
uv run research/lin-pei-divisibility/work/three_block_charge120_check.py
uv run research/lin-pei-divisibility/work/extremal_primary_associativity_check.py
uv run research/lin-pei-divisibility/work/extremal_quartic_trace_check.py
uv run research/lin-pei-divisibility/work/four_block_charge120_check.py
uv run research/lin-pei-divisibility/work/order_eight_polynomial_check.py
uv run research/lin-pei-divisibility/work/order_nine_eta_check.py
uv run research/lin-pei-divisibility/work/balanced_pattern_reduction_check.py
uv run --with sympy python research/lin-pei-divisibility/work/virasoro_syzygy_module_check.py
uv run research/lin-pei-divisibility/work/ground_pattern_fourier_check.py
uv run research/lin-pei-divisibility/work/below_diagonal_mixed_check.py
uv run research/lin-pei-divisibility/work/extremal_commutator_spectrum_check.py
uv run research/lin-pei-divisibility/work/extremal_symmetric_product_check.py
uv run research/lin-pei-divisibility/work/extremal_quartic_anisotropy_check.py
uv run research/lin-pei-divisibility/work/order_eight_sharp_content_four_check.py
uv run research/lin-pei-divisibility/work/uniform_boundary_mixed_check.py
uv run research/lin-pei-divisibility/work/extremal_grade_four_arithmetic_check.py
uv run research/lin-pei-divisibility/work/extremal_descendant_filter_check.py
uv run research/lin-pei-divisibility/work/order_eight_odd_neighbor_check.py
uv run research/lin-pei-divisibility/work/order_nine_coxeter_todd_check.py
uv run research/lin-pei-divisibility/work/seven_block_charge120_certificate_check.py
uv run research/lin-pei-divisibility/work/seven_block_charge120_check.py
uv run research/lin-pei-divisibility/work/extremal_descendant_moment_check.py
uv run research/lin-pei-divisibility/work/extremal_intrinsic_normalization_check.py
uv run research/lin-pei-divisibility/work/order-nine-shifted-permutation.py
uv run research/lin-pei-divisibility/work/order_eight_content_four_local_check.py
uv run research/lin-pei-divisibility/work/nine_block_charge168_target_check.py
uv run research/lin-pei-divisibility/work/ten_block_charge168_reduction_check.py
uv run research/lin-pei-divisibility/work/ten_block_charge168_certificate_check.py
uv run research/lin-pei-divisibility/work/nine_block_charge168_check.py
uv run research/lin-pei-divisibility/work/order_eight_odd_leech_check.py
uv run research/lin-pei-divisibility/work/odd_next_boundary_mixed_check.py
uv run research/lin-pei-divisibility/work/ten_block_charge168_odd_symbol_check.py
uv run research/lin-pei-divisibility/work/ten_block_charge168_frame_variation_check.py
uv run research/lin-pei-divisibility/work/odd_third_boundary_mixed_check.py
uv run research/lin-pei-divisibility/work/order_nine_balanced_check.py
uv run research/lin-pei-divisibility/work/order_nine_pure_ninth_check.py
uv run research/lin-pei-divisibility/work/order_nine_prime_neighbor_check.py
uv run research/lin-pei-divisibility/work/ten_block_charge168_odd_certificate_check.py
uv run research/lin-pei-divisibility/work/order_eight_split_moment_check.py
uv run python research/lin-pei-divisibility/work/genus_three_witt_check.py research/lin-pei-divisibility/work/genus_three_raw_box3.json
uv run python research/lin-pei-divisibility/work/genus_three_box_three_verify.py
uv run research/lin-pei-divisibility/work/code_triangle_sector_counterexample_check.py
uv run research/lin-pei-divisibility/work/code_partial_sign_barrier_check.py
uv run research/lin-pei-divisibility/work/code_octad_fusion_obstruction_check.py
uv run research/lin-pei-divisibility/work/framed_clifford_phase_check.py
```

The first checks powers of \(j\) and the formal primary multiplicities through exponent/grade 120; the second checks symmetric and cyclic formulas for 21 seeds through tensor multiplicity 8. The third passes 690 seed/group closure checks and the original 576 finite comparison checks. The fourth disproves the extrapolated mod-12 comparison: \(H=S_9,P=j+1\) gives residue 6 modulo 12, verified by two exact methods. The fifth compares two exact methods for 120 eta-parameter constant coefficients and checks the Leech and Leech-square inversion examples. The sixth checks 4,920 order-three numerical branches and an actual \(E_8^{12}\) orbifold whose two twisted sectors contribute 1,458 states at grade four; its total dimension is \(680708005704\), a multiple of 24. All six scripts passed their stated checks. The [comparison failure](../work/permutation-congruence.md) does not contradict satisfying-seed closure, since \(j+1\) fails the seed divisibility. The all-order conclusions above rest on written derivations and independent mathematical review, not finite extrapolation.

The shifted-lattice check computes an actual \(E_8^6\) example: each twisted sector contributes 183,951 states at grade two, and the orbifold has \(d_2=947304\), divisible by 24. The two incidence scripts verify the stated arithmetic witnesses against all 270 maximal singular extensions at support-code dimension four; the parity witness was also checked against all 30 at dimension three. These three additional scripts passed. The block-extension theorem has separate exact Boolean-substitution and charge-24 extension checks recorded in its proof audit.

The tenth script verifies all 262,144 Boolean coefficients of the new local \(U_{16}\) character function and both precise filtration obstructions. An independent eighty-digit theta and oscillator evaluation also checks the character phases. The family-wide bounds use the written filtration proof, not extrapolation from these finite checks.

The eleventh script verifies the rank-120 order-four example, including the exact modular phase and the canonical square-sector dimension 10,668,928. All three nonidentity canonical sectors contribute, with a combined dimension 10,669,440. The gluing construction and extension hypotheses have separate primary-source and independent proof audits; the computation verifies their character coefficients and sector projection.

Three further scripts passed: the Golay and doubled-code checks verify the actual frame-rigidity input; the maximal-singular check verifies the local characters modulo two and four through \(q^{128}\), critical-grade cancellation, and 163,470 finite degree cases; the contraction check verifies every positive Virasoro mode of the explicit weight-seven primary, its norm, its nonzero zero-mode matrix, and the modular polynomial identity. The contraction script declares its SymPy dependency for `uv`. The spin-vector script also passed, checking the necessary equations and actual Golay coset count. The ground-cancellation script passed 3,848 boundary patterns and exact exterior identities, including the zero- and one-\(U_8\) boundaries. The anomaly diagnostic’s embedded calculation exhausts all 729 ternary glue words. Each family-wide claim has a separate written proof and independent audit.

The Moonshine matrix script passes the exact Laurent identities and separate even grade traces for tensor powers one through twelve; the all-power proof uses congruences, not extrapolation. The seed script passes the exact theta and character polynomials for \(A_{24}[5]\), \(A_{48}[7]\), and \(A_{120}[11]\). A separate coordinate dynamic program and Laurent elimination independently reproduce the rank-120 calculation. The new order-four kernel proofs and the skew-square span theorem have independent mathematical reviews.

The exact ground-count script reproduces totals \(60372,60520,60420\) for three specified maximal singular extensions, and agrees with direct enumeration on a smaller test space. The balanced-example script constructs a rank-42 maximal singular space in dimension 84, checks its required intersection, and counts the exceptional pattern exactly as 594. Both computations and the uniform quadratic proof passed independent review. These checks do not infer universal divisibility from sample extensions.

The redistribution check passes the exact pole-three profile and invariants, and verifies correction rank \(R-2\) through pole twelve. The unconditional dimension upper bound, rather than finite rank checks or an unproved nonvanishing theorem for Ramanujan's tau function, supports the fixed-weight obstruction.

The finite-shell check passes 3,060 Euler-weight comparisons and 72 exact Lagrange-inversion basis checks. The Virasoro check verifies the bracket energy-mode polynomials, symbolic grade-four commutator, invariant transpose, and squared trace. Its every-grade arithmetic conclusion rests on the reviewed PBW lattice proof. The Griess family theorem has separate whole-proof and orbit reviews.

The mixed redistribution check passes the weight-nine anomaly polynomial, its exact cancellation with the weight-seven pair, and its nonzero grade profile. The universal Virasoro positivity theorem has a separate independent proof and source review.

The singular-plane check passes the pointwise six-plane incidence identity and verifies the shear on all 262,144 local module labels. The structured ground-count check reproduces all six pattern families and their total \(1302944\) for the balanced example. Both programs and the complete proof of unrestricted six-divisibility and conditional twelve-divisibility passed independent review.

The local-support check passes the second involution and its neighbor permutation on all 262,144 module labels, and verifies the even lattice extensions and current pairing one for 29,380 representatives. The stronger theorem for any nonzero local label passed independent proof review.

The character-stabilizer check passes both minimal-weight graphs, all 1,024 coefficient identities for the \(U_8\) neighbor average, the local transformations on all 262,144 labels, and the six-dimensional quotient incidence audit. The grade-three commutator check passes all block matrices, traces, characteristic factors and the actual Heisenberg normalization. The cyclic-character check reproduces the baseline coefficient \(23205888\) and its formal perturbation \(23205894\); preservation of all ordinary coefficients follows from adding six at one grade in four components. Each claim has an independent proof review.

The charge-48 check passes the complete formal normalization equations, the primary-kernel dimension bound, the actual leading contraction coefficient, and the chosen family's trace compatibility formulas. The odd-neighbor check reproduces all 80 presentations and the complete Gaussian-coset series \(4q+776q^2+94640q^3+O(q^4)\); a separate enumeration independently confirms the default neighbor and coset counts. The Gaussian model, quaternion seed family, indecomposability proof and finite differential-normalization bound each passed independent whole-proof review.

The ten new programs also pass: the pair graph and all twenty-one support ranks, eight quotient point choices, exact Clifford current normalization, the complete 64512 ground count, both tensor moment calculations, eighteen prime-thirteen presentations and all 360 marked cosets, six Gaussian modular-basis identities, PBW trace checks, and the explicit ten-contraction derivative certificate. Independent proof reviews cover the actual extension, orbit-current, tensor realization and derivative-membership conclusions. The Gaussian orbit theorem is a proof for every stated seed, not an extrapolation from the neighbor checks.

Ten further exact checks pass: the central-charge-uniform Virasoro identity, the charge-48 primary trace formula, the actual module Fourier matrices and Boolean residue formula, the balanced singular-ground Gauss criterion, the 64252 ground-count variant, and the complete U8 pair-level classification with its actual examples, both primary-Casimir identities, the weighted ground-trace cancellation, the universal character-normalization certificate, and the exact balanced dual marginal. The full order-four proof and the retained odd-neighbor action theorem passed independent whole-note mathematical review. Their conclusions use the written orbit and lattice classification arguments, not sample enumeration.

Six additional exact checks pass: elliptic label cycles through order 128; fixed universal profiles and formal-syzygy repairs; the extremal charge-48 differential equation; its primary trace and characteristic-factor obstruction; quadratic character identities with both projected-sector cusp constants; and the complete charge-sixteen pair classification. Independent reviews cover the all-order elliptic proof, canonical tower consequence, order-eight current-sector and fixed-lattice arguments, fixed-kernel counterexamples to the auxiliary defect bound, and every intrinsic deduction. These do not assert existence of the extremal candidate or extrapolate universal divisibility.

The balanced charge-72 check also passes all local Fourier combinations, the complete Boolean coefficient table and dimension bounds, the weighted coefficient identity, and \(P_i\)-translation invariance on all 262,144 local labels. Independent whole-proof reviews establish the arbitrary-extension quotient comparison and actual comparison-VOA existence; the theorem is not inferred from extension samples.

Five further exact checks pass: the one-, two-, and four-block charge-72 arguments, the three-block charge-120 Fourier bounds and quotient residue, the extremal primary associativity constants, and the repeated-zero-mode quartic recursion. Independent whole-proof reviews establish the stated family-wide conclusions; finite checks do not assert VOA realization or settle the universal conjecture.

Four additional checks pass: the charge-120 four-block Fourier proof; the corrected weighted polynomial congruence on powers of \(j\) and 93 actual lattice seeds; the level-three and level-nine eta identities through rigorous modular coefficient bounds; and the balanced pattern formula on 24,496 index cases. Independent mathematical reviews establish the general scope and retain the unresolved parity conditions.

The filtered-module checker also passes: it recomputes all ten symbolic contractions, the rank-six cusp minor, and fixed pole-three and pole-four minors with positive shifted charge factors. The all-pole statement follows by the reviewed leading-vector induction, with scope restricted to the ten specified contractions.

The general pattern check passes 70,328 feasible patterns and 828,596 subset sizes. The uniform mixed-range check passes the exact Fourier eigenfunction, translation invariance on all 262,144 local labels, and 13,808 parameter cases. The written filtration and quotient proofs establish all parameters, with independent whole-proof review; no extension-space sampling is used.

The commutator-spectrum and symmetric-product checks also pass their exact projection, adjoint, modular-trace, dimension, and finite-grade characteristic-polynomial identities. Their independent reviews retain the conditional existence hypothesis and distinguish a bounded grade-three realization from a global arithmetic argument.

Two further exact checks pass: the nonzero harmonic quartic trace and the sharp lattice construction, including all 4,096 gluing elements, the fixed-lattice indices, lift parity, conformal weight, and three defects. Both written arguments received independent complete reviews. The former is conditional on an actual extremal VOA; the latter constructs an actual satisfying lattice orbifold.

The next-grade check passes the exact normal-order blocks, quadratic traces, and integral norm obstruction. The descendant-filter check reconstructs the higher-Zhu coefficients and verifies transpose compatibility, with its restriction identity supplied by the cited theorem. The shifted defect-one check passes the odd-neighbor theta series, both canonical inserted traces, all constant coefficients, and the affine critical-dimension formula. All three arguments received independent review. The order-nine residue has a separate whole-proof review, retaining all negative Laurent powers and the actual cube-twisted normalization.

The Coxeter–Todd check passes exact rank-12 minimum enumeration, all 252 minimal discriminant classes, the integral rank-48 Gram and isometry construction, shell and character coefficients, selected ground dimensions, and tensor valuations. The fixed-point-free order-nine completion has independent full-proof reviews, including an additional review outside its author subtree; its all-parameter conclusion rests on the written local algebra and actual quadratic trace, not on the example.

The uniform-boundary check passes the local filtration certificates, 4,000 pointwise quadratic-charge profiles, 16,852 feasible patterns with 102,023 nonempty singular-indicator terms, and the all-charge coverage corollaries. Independent full proof review verifies the total-singularity removal and actual quotient comparison, including the balanced and even-parameter cases.

The two seven-block checks independently reconstruct and replay the fixed 259-monomial certificate. They also verify the local filtration symbols, all six critical patterns, exact scalar and support bounds, and the symbol formulas under explicit binary-linear pullbacks with rank drops. Independent full-proof reviews verify the actual-extension reduction, including the comparison space and the common denominator; the finite identity is not extrapolated to larger block counts. The two-adic local trace obstruction has independent complete algebraic reviews.

The descendant-moment check verifies the exact Ward recursions and closed formulas, then checks the quadratic coefficient content through grade 82. The intrinsic-normalization check verifies exact polynomial and determinant certificates for the minimal pole and full profile image. Independent whole-note reviews retain the conditional existence hypothesis and distinguish these bounded-family results from the already-known nonintegral total.

The shifted order-nine check reproduces the exact E8 charge enumeration and every critical sector coefficient. Independent complete reviews establish the actual normal form, shifted minima, trace obstruction, and canonical cube phase; the coefficient script does not replace those arguments.

The content-four local check verifies the exact rank-seven orbit-ring pairing, trace-one operator, and even norm identity for its order-four eigenspace. Independent complete proof reviews establish the orthogonal splitting, signed-orbit theta divisibility, and current identity that complete the full fixed-content-eight/minus-content-four branch.

The two charge-168 checks reproduce the sparse nine-block obstruction and its omission identities, and the ten-block integral algebra, normalized sum, local odd symbols, and symmetric even target. Independent complete reviews establish the actual-extension reductions. The two subsequent replays verify every coefficient of the sixteen-orbit even-boundary certificate and the nine-block structural cancellation, respectively. The uniform next-boundary check verifies the general correction bounds and reconstructs seven coefficient-support cases; independent complete proof reviews establish the identity for all odd parameters. The odd-symbol replay checks all 454 output orbits of the degree-58 certificate and the exact local phase factorizations. The subsequent two-certificate replay checks all 820 coefficients that annihilate the final degree-59 odd form. The complete actual-symbol proof passed independent review; the geometric completion separately proves the full odd third boundary by preserving integer numerator sums.

The frame-variation replay checks every coefficient of the thirty-orbit certificate, retaining the distinguished local rank relation and fixed charge-eight factor. The third-boundary check verifies 2,448 actual ground patterns, both polar extractions, the top coefficient cancellation, and the charge-eight hyperbolic symbols. The balanced order-nine check reproduces the critical Eisenstein moments and the smallest-defect cancellation; the pure-ninth check constructs the integral lattice and isometry and evaluates the canonical sectors. Each new theorem has separate complete proof review. The genus-three weight-twelve basis, root-triple coefficient, and integral-image calculation also passed exact verification and independent complete review.

The local order-nine classification, shifted quadratic theorem, primitive-sector sum theorem, and defect-three correction passed complete proof reviews, including audits outside the author team. The review checked primary module and twisted-sector sources, rational replacement, all-grade selected cube multiplicities, and every stated multiplicity and defect range.

The rootless order-eight check reproduces the actual theta and shadow series, Hauptmodul identities, canonical inserted constants, and exact critical averaging. The construction and phase proof passed independent complete reviews. The primitive-moment and conditional genus-two arguments also received complete proof and primary-source review; their unresolved premises and critical parity are retained.

The ramified-glue theorem passed complete independent reviews of rational replacement, the quadratic normalization, and each actual projected sector. The local moment check verifies the full tensor, all cross entries, positive shell weights, numerical profile, and critical normalization; its scope remains local and formal.

The pointed-character quotient and mixed-frame recognition statements passed complete proof and primary-source reviews. The order-nine companion theorems passed independent audits of actual lattice gluing, inner automorphisms, operator matching, selected sectors, and every stated profile and shift. The opposite-involution proof passed separate checks of lift doubling, characteristic shifts, type zero, controlled momentum denominators, and the exact canonical trace identity.

The weight-36 genus-three certificate has two independent exact reconstructions and a standalone Python verifier. All 102 column identities pass, using 93 nonzero coefficient rows and common odd denominator 55. The raw theta generation has separately checked signed source orbits, 128-bit integer bounds, all 1216 triple-diagonal restriction coefficients, and a direct 336-monomial check of the weight-12 cusp generator. Matrix rank 97 is not identified with the dimension of the full modular-form space, which is 99. The arithmetic theorem and its conditional VOA consequence passed complete independent review.

The actual Fourier-nonintegrality family passed independent derivations of the current contraction, normalization, and period-map correction, together with primary-source and whole-proof audits of the cyclic extensions. The code comparison, plane residue, triangle generation, and expanded order-nine companion theorems also passed independent complete reviews. These are exact structural arguments; their scopes do not depend on numerical sampling.

The odd-weight Witt theorem, first-box obstruction, charge-72 construction, unrestricted code-parity transfer, even-rank defect-one transfer, global Eisenstein determinant, and covered-neighbor transfer each passed complete independent proof review. The doubled-Golay checker verifies the exact support rank, multiplicity, and coset minimum behind the actual odd-sector example. The all-parameter claims use the written proofs; the code computation verifies the concrete example.

The even-parameter order-eight closure, fixed-unit and fixed-plane order-nine refinements including the endpoint, framed Spin and code-product criteria, metacyclic and dihedral transfers, and prime-local subgroup reduction passed complete independent mathematical review. The partial-sign checker verifies its positive sector selection and formal character; the octad checker verifies the twelve Golay words and directly replays the 33-equation contradiction. Genus-three descent, the triangle formulas, and both first-box conclusions received independent proof and source audits. The TMF audit separately checks normalization, actual examples, and the scope of the inspected primary literature.

The explicit Clifford phase, fourfold-intersection divisor, finite-group elliptic transfer, odd-group Cartan reduction, relative lattice-content theorem, odd zero-glue closure, both odd defect-one order-nine theorems, and nonlinear first-box obstruction passed independent whole-proof review. Primary-source audits cover the module, category, Cartan, and twisted-restriction bridges. The Clifford checker passed all three exact checks; independent matrix replay verified both local reference pairings in the three-neighbor proof. The exact framed parity count and odd-group existence theorem also passed complete independent reviews and final research-lead review. The full framed sigma comparison has now passed author, Clifford, topology, finite-frame, and research-lead review, including complete saved-file audits. These establish the actual character equality and the full framed divisor; obsolete candidate normalizations are explicitly superseded. The frozen checker inventory was not rerun for this proof integration. These checks establish the stated scopes, not the universal conjecture.

The central unresolved task is a realizability constraint covering VOAs outside the proved families, including unframed cases with \(V_1=0\) and no suitable small conformal factor. The full framed subclass is now covered. The incidence barriers retain their methodological point: exact multiplicity or branching-character information cannot be discarded in those reductions. All type-zero order-four lattice presentations are covered. Every fixed-point-free type-zero order-nine normal form is also covered, as is every exact-order-nine profile without a primitive-third constituent. The needed prime-power cases with nonzero fixed spaces or higher orders, the remaining genuine order-eight cases, and broader grade-specific projections remain concrete targets.

A weaker sufficient refinement than a full Jacobi lift is now isolated: construct a signed second moment \(B\) with even integral constant term such that \(B-(m/6)E_2Z_V\) is a weight-two weakly holomorphic modular form, for \(m\equiv n\pmod{12}\). Its vanishing constant term gives the target. The new ten-state Virasoro construction supplies the anomaly intrinsically for every target VOA; evenness of its constant term remains the missing arithmetic input. Arbitrary permutation closure is established; no universal generation theorem is assumed. The evolving [research status](../work/status.md) records concrete next questions and the completion audit.

The [intrinsic second-moment criterion](../work/intrinsic-second-moment.md) proves that no finite, parameter-independent sum of ordinary one-point insertions has the required anomaly. Products of odd-primary zero modes give a conditional alternative: skew-adjointness and integral characteristic polynomials supply even quadratic traces if integral modular multipliers normalize their contraction traces to \(2nZ_V\). The [gap theorem](../work/contraction-span.md) requires multiplier pole at least the vacuum-descendant gap for a fixed primary weight \(6r+1\), \(r\ge1\). In particular, the simplest weight-seven normalization is impossible when \(V_1=0\).

For actual Moonshine, weight-seven contractions span exactly \(\Delta\operatorname{span}_{\mathbb C}\{j^2-1464j+142560,1\}\). An explicit primary proves the second direction, and a complex normalization exists at the optimal pole order two within that weight-seven family. But the [arithmetic obstruction](../work/contraction-arithmetic.md) excludes the all-weight-seven integral-multiplier criterion at both 2 and 3, for every strongly rational holomorphic \(c=24,V_1=0\) VOA and every multiplier pole order. Integral characteristic polynomials on \(V_2\) force any common multiplier denominator to be divisible by 12. Thus enlarging the pole cannot repair this specialization. Higher or mixed primary weights, or a different arithmetic cancellation, remain possible; weights three or five modulo six alone also fail on Moonshine tensor powers.

The [higher-Zhu theorem](../work/higher-zhu-realization.md) realizes arbitrary finite tuples of skew operators as a finite sum of odd quasiprimary zero modes. Integral characteristic polynomials can therefore be prescribed for the combined operator on finitely many grades. This supplies neither arithmetic for the individual fields nor modular normalization. The primary version is false: every odd-primary zero mode kills \(\omega\). Derivatives can make the combined representative homogeneous of large weight one modulo six, but destroy quasiprimary status, so the primary recursion does not apply to that representative.

The [mixed bracket criterion](../work/mixed-bracket-moment.md) provides a broader conditional construction. The transpose involution equals square-bracket parity, so odd bracket-homogeneous states have skew zero modes and the clean quadratic Zhu recursion. A modular multiplier matrix may have complex Fourier coefficients: evenness is instead required through finitely many coefficient matrices expressed as integer sums of rank-one vector matrices, whose corresponding combined operators have integral characteristic polynomials. This retains the arithmetic supplied by higher Zhu theory without imposing it on each component. An unweighted combined square still cannot supply the anomaly when \(V_1=0\), while the new ten-state certificate supplies a universal complex multiplier matrix with cusp pole at most four. Its fixed finite arithmetic decomposition fails for actual \(J\) and \(J^2\); the reviewed corrections repair those classes, while universal corrected arithmetic remains open.

The [skew-square span theorem](../work/skew-square-span.md) makes the finite arithmetic condition explicit. For a surjective parameter map to \(\mathfrak{so}(V_s)\), the required coefficient-matrix decomposition exists exactly when its scalar trace is an even integer, except at \(\dim V_s=4\), where a Pfaffian condition is also needed. Nilpotent squares span the trace-zero part in dimensions three and at least five; dimension two has a separate proof. Higher Zhu enlargement can ensure that surjectivity, but cannot force the trace to be even.

The [Moonshine matrix theorem](../work/moonshine-matrix.md) realizes the full criterion for every actual tensor power \((V^\natural)^{\otimes n}\). Two weight-seven primary states give \(T_1-\rho T_0=t_1E_2\Delta\); a matrix with pole two then gives \(B=(n/6)E_2J^n\). Separate support congruences modulo three and four make every contributing grade trace even. Adding odd bracket states with zero multiplier rows supplies the required finite decompositions. For \(n=1\), the separate traces are \((0,0,4,-8)\); for \(n=2\), they are \((0,0,65736,-384,65880)\). This establishes actual feasibility beyond the earlier integral-multiplier obstruction. Tensor closure already gave divisibility for this family; universal complex normalization is supplied separately, but the fixed matrix fails grade arithmetic and a universal repair remains open.

The [finite redistribution theorem](../work/anomaly-redistribution.md) describes the exact correction space. If anomaly-free corrections span all zero-sum grade profiles, and no contributing grade has dimension four, then the mixed criterion, given complex normalization, is equivalent to Lin–Pei. Such surjectivity would not prove the missing total arithmetic. For all bracket-weight-seven Moonshine states, it fails at every fixed pole: the correction dimension is at most \(R-2\), while the zero-sum profile space has dimension \(R-1\). At pole three the correction is \(Q(-129,192,-63)\). This leaves mixed weights outside the obstruction.

The [descendant analysis](../work/redistribution-descendant.md) also proves that the global zero-mode kernel is bracket-graded, and excludes realizing a nonconstant polynomial in energy times an anomalous zero mode by one finite state. Its quadratic trace would have excessive quasimodular depth. These are global obstructions; higher Zhu interpolation on any specified finite grade range remains valid.

The [Virasoro arithmetic theorem](../work/virasoro-arithmetic.md) supplies a complementary universal construction. Every target VOA has a Virasoro-stable graded integer lattice, and its vacuum Virasoro subalgebra contains nonzero skew zero modes with integral characteristic polynomials on every grade simultaneously, in each odd bracket weight at least nine. The construction uses rational bracket descendants and commutators, without assuming an integral form of the full VOA. Weight thirteen avoids the earlier weight-nine elliptic obstruction. These states supply globally compatible even quadratic traces. The new ten-state certificate supplies universal complex modular normalization, whose fixed rational coefficients fail the stronger grade-by-grade arithmetic on actual examples; a universal correction remains unproved. Their traces depend only on the Virasoro multiplicities, so their existence alone does not rule out the formal character barriers.

Their contractions are universally nonzero by [Virasoro representation positivity](../work/virasoro-positivity.md). Every squared trace is nonpositive and the grade-four trace is strictly negative, using a positive form for the Virasoro action without assuming full VOA unitarity. The exact modular transformation gives \(A(iy)<0\) for all \(y>0\). In particular, the weight-thirteen polynomial \(A/\Delta^2\) has no zero on \([1728,\infty)\); the individual contraction may still have complex zeros, while the new ten-state character certificate bypasses this issue for complex normalization. Arithmetic compatibility remains open.

For actual Moonshine, [mixed weights seven and nine](../work/mixed-redistribution.md) do supply the entire zero-sum redistribution space at pole two. The extra vacuum commutator gives a nonzero correction proportional to \((1,-1)\), allowing every profile \((z,-4-z)\). Its polynomial multiples span all weakly holomorphic weight-two forms as full anomaly-free traces. This removes the earlier fixed-weight deficit in this example, without proving universal or higher-pole profile surjectivity.

The [minimal pole-one theorem](../work/mixed-pole-one.md) goes further at charge 24: every specified VOA with \(V_1=0\) admits the full mixed criterion using exactly three states of bracket weights \(7,7,5\), with

\[
B=\frac{E_2J+D_qj}{6},\qquad \beta_2=-4.
\]

Four explicit rank-one terms complete its finite arithmetic decomposition. No additional states, integral form, unitarity, or Moonshine uniqueness are assumed. Pole zero is impossible in this class, so pole one is minimal. The charge-24 divisor is already immediate when \(V_1=0\); the new result is the concrete intrinsic realization and its optimal pole, while the new universal certificate supplies larger-charge complex normalization at pole at most four, with arithmetic and pole-one realization still unresolved in general. Its polynomial identities, rank-two operators, and four-square decomposition passed exact checks and independent review.

With \(V_1=0\), the [grade-three calculation](../work/commutator-grade-three.md) shows exactly why the same argument does not transfer directly to higher charge. On \(V_3\), the commutators split as \(Q_5=K+M\), \(Q_7=-9K-M\), where \(K\) has rank two and \(M\) is governed by the primary part of \(u_0v\). The latter is nonzero in an actual Moonshine-square example. Its trace introduces the additional Griess-algebra quadratic moment at charge 48. A normalized combination has integral characteristic polynomials on both grades, but a direct cross multiplier between weights five and seven vanishes at pole one. Other states or decompositions remain possible.

For \(c=48\) and \(V_1=0\), the [modular system](../work/mixed-charge48.md) gives the exact next compatibility problem. A nonisotropic weight-seven primary annihilating both active grades exists unconditionally. For the specified commutator family with \(d=\dim V_2>1\), the leading weight-five coefficient is \(t/2520\). Any pole-one normalization forces

\[
\beta_2=-5040+\frac{128(d+377928)}{m+3300},\qquad
\beta_2+\beta_3=\frac{d-72}{3},
\]

where \(m\) is an actual quadratic Griess-trace ratio; \(m=-3300\) forbids this family's normalization. The remaining modular contraction direction and grade-three arithmetic are specified exactly but are not established universally. In particular, a formal solution of the modular equations does not realize arbitrary contractions in a VOA.

The [primary-grade trace theorem](../work/kernel-primary-trace.md) now expresses the full kernel contraction in actual finite trace data. For \(a,b\in K\), where \(K\subset P_7\) kills grades two and three,

\[
Z_V(a[1]b)=-\frac{\langle a,b\rangle}{12012}\Delta F_{\mathrm{gap}}(j)
+H(a,b)\Delta(j-720),
\]

where \(F_{\mathrm{gap}}(j)=j^3-2208j^2+(5173027/5)j-33290928\), and \(H\) is the compression trace of the insertion on \(P_2\). The conformal-line contribution is exactly \(-17\langle a,b\rangle/5460\). The kernel image has dimension two exactly when \(H\) is not proportional to the restricted invariant form. If \(\dim V_2=1\), it has dimension exactly one. No such VOA's existence or nonexistence is asserted; this case cannot be included in a universal rank-two claim without an independent exclusion.

The [primary Casimir theorem](../work/mixed-primary-casimir.md) identifies a concrete common input for the charge-48 pole-one construction. If \(\mathcal C_4\) is the primary projection of the Griess Casimir, then \(\eta(a,u)=\langle a,\Pi_{P_7}(u_{-2}\mathcal C_4)\rangle/35\) controls the mixed contraction, while \(m(u)=(11d+120)/1572-\langle\mathcal C_4,u_{-1}u\rangle/(24\langle u,u\rangle)\). A nonisotropic \(u\) with \(m\ne-3300\) and \(\Pi_{P_7}(u_{-2}\mathcal C_4)\notin K^\perp\) supplies a complex pole-one normalization using three actual states. Neither \(\mathcal C_4\ne0\) nor a large kernel dimension proves that noncontainment. If \(\mathcal C_4=0\), every such mixed contraction vanishes and \(m\) has the displayed rational baseline; the full kernel rank and arithmetic do not follow.

The [extremal charge-48 audit](../work/extremal-charge48-audit.md) retains the unresolved existence of the \(V_1=0,\dim V_2=1\) candidate. If it exists, its lowest-primary Casimirs through weight eleven lie in the vacuum Virasoro module, and it is generated by its \(42{,}987{,}519\)-dimensional weight-three primary space. These algebraic deductions require no full VOA unitarity. The [primary moment](../work/extremal-primary-moment.md) gives \(\operatorname{Tr}_{V_3}o(a)^2=-26182\langle a,a\rangle\), for \(a\in P_3\), while an integral characteristic polynomial of \(o(a)|V_3\) forces \(\langle a,a\rangle\in8\mathbb Z\). A norm-one primary therefore has even quadratic trace but fails that operator's characteristic-polynomial condition. Neither nonexistence nor sufficiency follows.

The [primary associativity theorem](../work/extremal-primary-associativity.md) adds actual OPE constraints for that hypothetical extremal VOA. The alternating primary-three product \(\psi\) necessarily fails Jacobi: its Jacobiator has trace pairing \((48175/2)\langle\psi(a,b),c\rangle\). The primary-five map \(F:\Lambda^2P_3\to P_5\), \(F(a\wedge b)=\Pi_{P_5}(a_0b)\), satisfies \(FF^*=41I\). Hence \(G=F^*F\) obeys \(G^2=41G\), with explicit coefficients quadratic in \(\psi\) and rank \(8{,}463{,}511{,}703{,}277\), matching the character. The surviving primary-five action explains why VOA associativity does not imply Jacobi for the projected product.

The [commutator-spectrum theorem](../work/extremal-commutator-spectrum.md) gives three explicit nonzero eigenvalues \(-8375/8,-325/8,3/8\) for \(a\wedge b\mapsto[\psi_a,\psi_b]\) on \(\Lambda^2P_3\). The actual primary-three zero modes generate all of \(\mathfrak{so}(V_3)\). Mixed odd bracket states of weights at most nine explicitly realize every skew operator on \(V_3\) while killing grades zero through two; one combined state has characteristic polynomial \(X^{42987518}(X^2+1)\) on \(V_3\). This supplies arithmetic only on that truncation, not on later grades or within a normalized multiplier matrix.

The [next-grade arithmetic obstruction](../work/extremal-grade-four-arithmetic.md) shows that the canonical rank-two state has the same global zero mode as \(k'(a)=L[-2]a/18-a/24\). Its grade-four quadratic trace is

\[
\operatorname{Tr}_{V_4}o(k'(a))^2=-\frac{1759991}{3}\langle a,a\rangle.
\]

At the norm \(8/3\) producing the displayed integral grade-three characteristic polynomial, this trace is \(-14079928/9\), so grade-four integrality fails. More generally, characteristic-polynomial integrality on both grades forces \(\langle a,a\rangle\in24\mathbb Z\), with the corresponding statement over every \(\mathbb Z_{(p)}\). This is necessary only for this explicit family; other mixed states can change later grades. The [explicit descendant filter](../work/extremal-descendant-filter.md) preserves this rank-two action through grade three and kills grade four using ordinary weights at most fifteen. It supplies no modular-multiplier compatibility or global arithmetic.

The [closed descendant moment](../work/extremal-descendant-moment.md) determines the entire quadratic trace matrix for \(a\in P_3\) and \(L[-2]a\), including its bilinear polarization. Its coefficient checks through grade 82 impose exactly the already-known norm condition \(\langle a,a\rangle\in24\mathbb Z\); sufficiency for all quadratic coefficients or full characteristic polynomials is not asserted. For the full finite family \(P_3\oplus L[-2]P_3\), the [normalization theorem](../work/extremal-intrinsic-normalization.md) proves that cusp pole two is minimal and that the separate grade-three/four profiles are exactly \((t,-71/3-t)\). The nonintegral total is already forced by the hypothetical character's constant-term identity and adds no existence obstruction. The new content is the exact minimal pole and profile image for this specified family.

The [symmetric primary-product theorem](../work/extremal-symmetric-product.md) proves that \(S:\operatorname{Sym}^2P_3\to P_4\), \(S(a,b)=\Pi_{P_4}(a_1b)\), satisfies \(SS^*=1593I\). Its Gram projection has rank \(40{,}448{,}921{,}875\), again agreeing with the character. A crossing identity expresses its tensor in terms of \(\psi\), the bilinear form, and a constrained fully symmetric quartic tensor. These identities neither construct the hypothetical VOA nor exclude it.

The [quartic anisotropy theorem](../work/extremal-quartic-anisotropy.md) further proves that \(\langle S(a,a),S(a,a)\rangle\) cannot be a fixed multiple of \(\langle a,a\rangle^2\). An exact nonzero squared trace of the harmonic part of the symmetric quartic tensor proves this algebraically, without positivity. This excludes discarding that self-OPE datum as norm-only; it makes no corresponding claim about the full fourth zero-mode trace, where other terms can still cancel.

The [quartic trace reduction](../work/extremal-quartic-trace.md) gives \(\operatorname{Tr}_V o(a)^4q^{L_0-2}=\mathcal R_a+\kappa(a)\Delta\), with a finite explicit vacuum-projection recursion for \(\mathcal R_a\) and \(\kappa(a)=-\langle C_{12},a_{-1}^3a\rangle\). It isolates the first primary functional beyond design eleven. The remainder is not asserted to depend only on the norm, and neither this functional nor the quartic associativity constraint proves nonexistence or integral zero-mode arithmetic.

For every actual \(V=U\otimes W\), with both factors of charge 24 and vanishing weight one, the [tensor contraction theorem](../work/tensor-contraction-rank.md) proves the missing rank statement. Norm-one primary tensors of weights \((2,5)\) and \((3,4)\) annihilate both active grades, and their contractions satisfy

\[
A_{25}-A_{34}=-\frac{23}{315}\Delta(j-720).
\]

Together with their common nonzero leading coefficient, this realizes the full two-dimensional kernel image. The specified total-Virasoro commutator family therefore has a complex pole-one normalization whenever \(m\ne-3300\) in this tensor class.

The [tensor Griess calculation](../work/tensor-griess-moment.md) gives \(\operatorname{Tr}_{U_2}o(p)^2=4620\langle p,p\rangle\) for \(p\in P_2(U)\). A nonisotropic primary confined to one factor has \(m=2542\); the relative conformal vector has \(m=0\). Both choices force nonintegral grade profiles, whereas complex linear combinations realize every \(m\), including a choice giving \((\beta_2,\beta_3)=(0,131232)\). A separate construction using three states from one factor gives

\[
B=\frac{E_2J^2+J D_qj}{3},\qquad
(\beta_2,\beta_3)=(9888,121344).
\]

Finite higher-Zhu augmentation completes the arithmetic of both even-profile constructions. Pole one is minimal. These are actual constructions for every specified pair of factors, without a uniqueness assertion for charge-24 VOAs; they do not prove a universal charge-48 pole-one or kernel-rank theorem.

There is also a finite algebraic reduction of the common-zero problem. The [differential-normalization theorem](../work/contraction-differential.md) proves that the actual weight-thirteen Virasoro contraction and its Serre derivatives through order \(3(n+2)\) admit a rational weakly holomorphic modular Bezout identity equal to one. Realizing these derivatives in the module of actual odd-state contractions remains an additional, unproved requirement for this differential route. The exact Ward formula retains the extra quadratic trace and descendant terms; derivative closure and the separate arithmetic compatibility are not inferred.

The [uniform first-derivative certificate](../work/virasoro-parameter-membership.md) now proves \(\delta A_{13}\) belongs to the actual odd-contraction ideal for **every target charge \(c=24n\)**, with no restriction on \(V_1\). Ten odd vacuum-Virasoro contractions use eighteen modular multiplier monomials and cusp pole at most one. Their explicit common charge denominator is strictly positive at every \(24n\). The verifier recomputes the full PBW identity over \(\mathbb Q[c,E_4,E_6]\) in independent Serre jets. This extends the earlier charge-24 certificate. Further derivative membership and arithmetic compatibility remain open; differentiating the certificate alone does not prove closure.

The direct [character certificate](../work/virasoro-character-normalization.md) bypasses derivative iteration and proves the universal complex normalization stated above. Its ten contraction operators have formal-jet orders at most five, whereas \(\delta^3A_{13}\) has a nonzero sixth-jet coefficient. Thus the fixed family cannot supply that independent-jet derivative identity at any pole order. This does not prevent direct character membership and does not prove nonmembership after specializing to an actual character. The finite arithmetic condition remains separate in either route.

The [cyclic character obstruction](../work/lattice-orbifold-character.md) also shows that full scalar order-four modular data alone cannot supply lattice-seed parity. Starting from an actual rank-72 action, adding 24 to the seed identity trace alone preserves every other trace and all sixteen formal ordinary characters' positivity, integrality, modular transformations, minima and quantum-dimension limits. It adds six to the formal orbifold's critical dimension, violating the required divisor four. This is a formal obstruction to the listed constraints; no modified lattice or VOA is constructed.

Completion has not been established: there is neither a proof covering every VOA in the fixed class nor a constructed counterexample with all premises verified. The research goal is active again following Owner's 2026-10-06 resumption.
