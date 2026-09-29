# Lin–Pei divisibility: current result

Research checkpoint: 2026-09-29. **The universal conjecture remains unresolved by this investigation.** This report records independently checked partial theorems and explicit limitations of several proof strategies. No actual VOA counterexample has been constructed, and no VOA–TMF correspondence is assumed.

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
\boxed{3\mid d_n.}
\]

This includes VOAs with \(V_1=0\) and holds even when \(3\mid n\). In particular it proves the full Lin–Pei target for every framed VOA when \(4\mid n\).

For an actual frame, let \(D\) be its binary \(1/16\)-support code and let \(s=\dim_{\mathbb F_2}D\). Stronger sufficient conditions are:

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

A different infinite family is now covered in full. Every holomorphic simple-current extension of

\[
U^{\otimes3n},\qquad U=V_{\sqrt2E_8}^{+},
\]

satisfies Lin–Pei. More precisely, its polynomial character obeys

\[
\boxed{v_2(P_V(0))\ge\lceil n/2\rceil,\qquad
3\cdot2^{\min(3,\lceil n/2\rceil)}\mid d_n.}
\]

This proves the target directly for \(n\ge2\); the established charge-24 theorem supplies \(n=1\). In particular \(24\mid d_n\) for \(n\ge5\). The [block-extension proof](../work/reed-muller-extension.md) uses the three irreducible character types of \(U\) and a divisibility filtration for Boolean polynomials that survives arbitrary binary linear substitutions. It applies to every maximal singular extension, including every relative twist with support code \(\operatorname{RM}(1,4)^{\oplus3n}\) and the extensions with smaller support. No such block decomposition is asserted for every framed VOA.

The [mixed-block theorem](../work/mixed-block-filtration.md) adds \(U_{16}=V_{\sqrt2D_{16}^{+}}^{+}\). For every holomorphic simple-current extension of \(U^{\otimes M}\otimes U_{16}^{\otimes N}\), with \(M+2N=3n\),

\[
v_2(P_V(0))\ge\max\{0,\lceil(n-N)/2\rceil\}.
\]

Together with framed divisibility by three, this proves the full target for odd \(n\) when \(N\le n-3\), for \(n\equiv2\pmod4\) when \(N\le n-1\), and for every \(4\mid n\); \(n=1\) again uses the established theorem. It gives \(24\mid d_n\) when \(N\le n-5\). The proof retains all eight actual \(U_{16}\) character types. An explicit totally singular subspace shows that simply extracting their extra factor two does not preserve the stronger Boolean filtration, even inside an actual extension.

The [maximal-singular counting theorem](../work/maximal-singular-parity.md), strengthened by [global leading-term cancellation](../work/ground-count-cancellation.md), gives:

\[
\boxed{N\le n+2\quad\Longrightarrow\quad6\mid d_n.}
\]

This proves Lin–Pei for every such mixed extension at central charge 48, including all extensions of \(U_{16}^{\otimes3}\), and for \(n\equiv2\pmod4\) throughout the larger range. For all block counts, the same proof reduces \(d_n\) modulo four exactly to the number of vectors in the actual maximal singular extension space whose module coordinates have odd-dimensional tops and whose total ground weight is \(n\). Higher oscillator contributions cancel at this grade within each surviving tuple. A Boolean degree argument proves evenness for \(N\le n+1\), and cancellation of all leading terms using divided exterior powers covers \(N=n+2\). Four-divisibility remains unproved beyond the previous odd-\(n\) range.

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

The general framed \(2\)-primary requirement remains unresolved. No sufficiently small frame is asserted to exist for every framed VOA. In the orbifold reduction chain, the reverse orbifold's negative eigenspace has dimension congruent to \(d_n\) modulo four for every permitted reduction involution. Thus choosing that involution cannot improve the missing parity condition; see [the reverse-orbifold analysis](../work/reverse-orbifold.md).

## Internal orbifold theorem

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

Composite-order coverage now includes every type-zero automorphism of order four:

\[
\boxed{6\mid\dim W_n.}
\]

This proves the full target for every even \(n\). The [order-four theorem](../work/lattice-order-four.md) identifies the canonical extension with two specific involution orbifolds; choosing the other lift gives the wrong anomaly. A cyclic-kernel lattice lemma and a twisted-energy bound supply the extra factor two. If the underlying normal-form lattice isometry has order at most two, the intermediate orbifold is again a lattice VOA, giving \(12\mid\dim W_n\) for every \(n\), including arbitrary shifts. This subsumes the earlier standard-lift order-doubling corollary. The same cyclic-kernel lemma proves \(24\mid\dim W_n\) for every finite-order inner automorphism with a type-zero canonical orbifold: the audited inner conjugacy theorem reduces every such automorphism to a rational torus shift.

For genuine order-four lattice isometries and odd \(n\), the remaining condition is divisibility by four of the specific negative eigenspace in the intermediate involution step. An invariant rank-two projection proves it under the note's odd-pairing and multiplicity conditions. The [characteristic-shift refinement](../work/lattice-order-four-shift.md) proves that a full fixed lattice with pairing content four has twisted multiplicity divisible by sixteen when \(n\) is odd, including shifts cancelling order-eight standard lifts. The [cyclic-kernel classification](../work/lattice-kernel-jump.md) now also covers content jumps from one or two to four: the three possible branches force twisted multiplicities divisible by sixteen, eight, and four, respectively. Thus surviving-kernel content four suffices for the multiplicity hypothesis, and an odd pairing in the minus-one eigenlattice completes twelve-divisibility. The general odd-\(n\) case remains open; no arbitrary composite-order or iteration theorem is asserted.

The odd-pairing condition cannot be forced in that branch. The [characteristic-shift note](../work/lattice-order-four-shift.md) constructs an actual rank-120 example with \(n=5\), fixed-lattice content four, and only even pairings on the minus-one eigenlattice. Its canonical orbifold still has \(\dim W_5=424753365709248\), divisible by 24. The example also tests the essential square-sector projection: its two integer-weight eigenspaces have unequal dimensions, so simply taking half of the full twisted dimension is incorrect.

The new [square-sector analysis](../work/lattice-square-sector.md) proves the exact coefficient bound \(T(2,1)\in2^{(s-q_4)/2}\mathbb Z((q))\), where \(s\) is the multiplicity of the eigenvalue \(i\) and \(q_4\) counts the order-four factors of the fixed discriminant group. For odd \(n\), when the full fixed lattice \(K=L^\nu\) has content four and the minus-one pairings are even, the square-fixed lattice is twice an integral unimodular form. This identifies the square characters with ordinary and shadow lattice characters and proves eight-divisibility of both constant coefficients. A shadow constant lemma uses cancellation; coefficientwise shadow eight-divisibility is false. The exact remaining condition is \(z+b\equiv0\pmod{16}\), with \(z=\operatorname{CT}Z_{V_L}\) and \(b=\operatorname{CT}\operatorname{Tr}_{V_L}(g^2q^{L_0-n})\). Separate eight-divisibility of these terms does not settle that congruence.

The stronger [seed-character criterion](../work/lattice-square-parity.md) now resolves this condition precisely. For odd \(n\), with \(K=0\) or full fixed-lattice content four, and even minus-one pairings,

\[
\boxed{12\mid\dim W_n\quad\Longleftrightarrow\quad48\mid P_L(0),
\qquad Z_L=P_L(j).}
\]

A sharper discriminant bound excludes the earlier small square-defect branches and yields \(z+b\equiv P_L(0)\pmod{16}\). Every orthogonally decomposable even unimodular seed satisfies the displayed condition, whether or not the isometry preserves its factors. This includes the rank-120 example. For indecomposable seeds, forcing the extra factor two in \(P_L(0)\), or finding an actual seed and type-zero action that violates it, remains unresolved.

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
```

The first checks powers of \(j\) and the formal primary multiplicities through exponent/grade 120; the second checks symmetric and cyclic formulas for 21 seeds through tensor multiplicity 8. The third passes 690 seed/group closure checks and the original 576 finite comparison checks. The fourth disproves the extrapolated mod-12 comparison: \(H=S_9,P=j+1\) gives residue 6 modulo 12, verified by two exact methods. The fifth compares two exact methods for 120 eta-parameter constant coefficients and checks the Leech and Leech-square inversion examples. The sixth checks 4,920 order-three numerical branches and an actual \(E_8^{12}\) orbifold whose two twisted sectors contribute 1,458 states at grade four; its total dimension is \(680708005704\), a multiple of 24. All six scripts passed their stated checks. The [comparison failure](../work/permutation-congruence.md) does not contradict satisfying-seed closure, since \(j+1\) fails the seed divisibility. The all-order conclusions above rest on written derivations and independent mathematical review, not finite extrapolation.

The shifted-lattice check computes an actual \(E_8^6\) example: each twisted sector contributes 183,951 states at grade two, and the orbifold has \(d_2=947304\), divisible by 24. The two incidence scripts verify the stated arithmetic witnesses against all 270 maximal singular extensions at support-code dimension four; the parity witness was also checked against all 30 at dimension three. These three additional scripts passed. The block-extension theorem has separate exact Boolean-substitution and charge-24 extension checks recorded in its proof audit.

The tenth script verifies all 262,144 Boolean coefficients of the new local \(U_{16}\) character function and both precise filtration obstructions. An independent eighty-digit theta and oscillator evaluation also checks the character phases. The family-wide bounds use the written filtration proof, not extrapolation from these finite checks.

The eleventh script verifies the rank-120 order-four example, including the exact modular phase and the canonical square-sector dimension 10,668,928. All three nonidentity canonical sectors contribute, with a combined dimension 10,669,440. The gluing construction and extension hypotheses have separate primary-source and independent proof audits; the computation verifies their character coefficients and sector projection.

Three further scripts passed: the Golay and doubled-code checks verify the actual frame-rigidity input; the maximal-singular check verifies the local characters modulo two and four through \(q^{128}\), critical-grade cancellation, and 163,470 finite degree cases; the contraction check verifies every positive Virasoro mode of the explicit weight-seven primary, its norm, its nonzero zero-mode matrix, and the modular polynomial identity. The contraction script declares its SymPy dependency for `uv`. The spin-vector script also passed, checking the necessary equations and actual Golay coset count. The ground-cancellation script passed 3,848 boundary patterns and exact exterior identities, including the zero- and one-\(U_8\) boundaries. The anomaly diagnostic’s embedded calculation exhausts all 729 ternary glue words. Each family-wide claim has a separate written proof and independent audit.

The central unresolved task is a realizability constraint covering VOAs outside the proved families, including unframed cases with \(V_1=0\) and no suitable small conformal factor. Within the framed subclass, the remaining issue is the \(2\)-primary divisor beyond the code, transfer, recognition, block-extension, and local criteria. The incidence barriers show that exact multiplicity or branching-character information must be retained. The odd-\(n\) genuine order-four case, higher composite orders, and broader grade-specific projections remain concrete targets.

A weaker sufficient refinement than a full Jacobi lift is now isolated: construct a signed second moment \(B\) with even integral constant term such that \(B-(m/6)E_2Z_V\) is a weight-two weakly holomorphic modular form, for \(m\equiv n\pmod{12}\). Its vanishing constant term gives the target. No intrinsic construction is yet available, and setting \(B=(m/6)E_2Z_V\) would assume the missing integrality. Arbitrary permutation closure is established; no universal generation theorem is assumed. The evolving [research status](../work/status.md) records concrete next questions and the completion audit.

The [intrinsic second-moment criterion](../work/intrinsic-second-moment.md) proves that no finite, parameter-independent sum of ordinary one-point insertions has the required anomaly. Products of odd-primary zero modes give a conditional alternative: skew-adjointness and integral characteristic polynomials supply even quadratic traces if integral modular multipliers normalize their contraction traces to \(2nZ_V\). The [gap theorem](../work/contraction-span.md) requires multiplier pole at least the vacuum-descendant gap for a fixed primary weight \(6r+1\), \(r\ge1\). In particular, the simplest weight-seven normalization is impossible when \(V_1=0\).

For actual Moonshine, weight-seven contractions span exactly \(\Delta\operatorname{span}_{\mathbb C}\{j^2-1464j+142560,1\}\). An explicit primary proves the second direction, and a complex normalization exists at the optimal pole order two. But the [arithmetic obstruction](../work/contraction-arithmetic.md) excludes the all-weight-seven criterion at both 2 and 3, for every strongly rational holomorphic \(c=24,V_1=0\) VOA and every multiplier pole order. Integral characteristic polynomials on \(V_2\) force any common multiplier denominator to be divisible by 12. Thus enlarging the pole cannot repair this specialization. Higher or mixed primary weights, or a different arithmetic cancellation, remain possible; weights three or five modulo six alone also fail on Moonshine tensor powers.

The [higher-Zhu theorem](../work/higher-zhu-realization.md) realizes arbitrary finite tuples of skew operators as a finite sum of odd quasiprimary zero modes. Integral characteristic polynomials can therefore be prescribed for the combined operator on finitely many grades. This supplies neither arithmetic for the individual fields nor modular normalization. The primary version is false: every odd-primary zero mode kills \(\omega\). Derivatives can make the combined representative homogeneous of large weight one modulo six, but destroy quasiprimary status, so the primary recursion does not apply to that representative.

The [mixed bracket criterion](../work/mixed-bracket-moment.md) provides a broader conditional construction. The transpose involution equals square-bracket parity, so odd bracket-homogeneous states have skew zero modes and the clean quadratic Zhu recursion. A modular multiplier matrix may have complex Fourier coefficients: evenness is instead required through finitely many coefficient matrices expressed as integer sums of rank-one vector matrices, whose corresponding combined operators have integral characteristic polynomials. This retains the arithmetic supplied by higher Zhu theory without imposing it on each component. An unweighted combined square still cannot supply the anomaly when \(V_1=0\), and the required multiplier matrix has not been constructed universally.

Completion has not been established: there is neither a proof covering every VOA in the fixed class nor a constructed counterexample with all premises verified. The research goal remains active.
