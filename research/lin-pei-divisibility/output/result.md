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

The [singular-plane theorem](../work/transverse-plane.md) now removes every block-count restriction from six-divisibility:

\[
\boxed{6\mid d_n\qquad\text{for every mixed extension.}}
\]

This proves Lin–Pei for all even \(n\) in the mixed family, including every \(U_{16}^{\otimes9}\) extension at charge 144. In a local \(A_{16}\) module space, let \(P\) be the distinguished singular plane whose three nonzero labels have lowest-space dimension sixteen. A local orthogonal shear fixes \(P^\perp\) pointwise and preserves every full module character. An exact six-extension identity then expresses twice the original character as a signed sum of four actual extension characters with integral-charge lattice currents, each giving twelve-divisibility. The shear need not lift to a VOA automorphism.

The stronger [local-support theorem](../work/local-support-reduction.md) proves \(12\mid d_n\) for every \(n\) whenever the maximal singular extension space contains **any nonzero vector supported on a single block**, of either type. A local \(U_{16}\) label in \(P^\perp\setminus P\) supplies neighboring full lattice extensions with current pairing one. For a singular label outside \(P^\perp\), an explicit character-preserving involution pairs two of the three opposite neighbors; the remaining neighbor has a level-one affine \(\mathfrak{sl}_2\). Both arguments make the entire right side divisible by 24. A nonzero local label in \(P\) gives twelve directly by the earlier pairing-two criterion. A local \(U_8\) label supplies \(V_{\sqrt2E_8}\) and current pairing two directly. This includes and strengthens the preceding local-plane conditions.

Consequently, any remaining mixed-family counterexample has odd \(n\), lies outside the established filtration range, and has zero intersection with every individual local module space. By maximal singularity this is equivalent to surjectivity of every coordinate projection. These necessary conditions do occur in actual extensions, so the reduction does not settle the remaining case.

The [paired-fermion theorem](../work/paired-fermion.md) also proves \(12\mid d_n\) when two half-weight pair sectors on three different blocks share the same label at their common block. Their actual superextensions contain three free fermions, giving an embedded affine \(A_1\) at level two. In the remaining case, the labeled half-weight graph is a matching, \(V_1\) splits into commuting block-pair ideals, and \(\dim V_1\le248M+240N\). This criterion does not require a nonzero local intersection.

An actual [two-block obstruction](../work/pair-replacement.md) proves that \(U_8\otimes U_{16}\) contains no conformal \(U_8^{\otimes3}\): the modular dimension ratio forces one added simple current, after which the hypothetical extension has a minimum-weight fusion graph with at least three components instead of two. Thus a pair with zero supported intersection cannot undergo that replacement while the external factors are retained. An explicit charge-72 extension has no one- or two-block support and has \(V_1=0\). For a specified character-coordinate realization, its [exact surviving ground count](../work/circulant-ground-count.md) is 64512, proving the required modulo-four condition. Two pattern families contribute two modulo four and cancel. This is a verified example, not a universal ground-count theorem.

The separate [six-extension support proposition](../work/local-support-incidence.md) excludes one proposed odd-coefficient shortcut. When the original extension has no local support, if three opposite planes all have local support, at least one of the other two planes in the original plane's family has local support too. Consequently three uncovered planes related by product-character symmetries cannot be paired with three covered opposite planes in that configuration. Other character identities and larger changes of frame remain possible.

The [character-stabilizer classification](../work/character-stabilizer.md) determines every orthogonal map preserving all individual product characters: it acts within blocks and permutes equal blocks, with local groups \(O_{10}^+(2)\) and \(2_+^{1+28}\rtimes(\mathrm{GL}_2(2)\times S_{16})\). It therefore preserves the local intersection dimensions and cannot transport these remaining spaces into the covered class. An exact average over all 527 singular-line neighbors of a \(U_8\) block has coefficient 510 on the original elliptic value, recovering only the known factor two. These limitations concern the specified symmetry and averaging mechanisms, not all possible character or frame arguments.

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

Composite-order coverage now includes every type-zero automorphism of order four of a lattice VOA:

\[
\boxed{6\mid\dim W_n.}
\]

This proves the full target for every even \(n\). The [order-four theorem](../work/lattice-order-four.md) identifies the canonical extension with two specific involution orbifolds; choosing the other lift gives the wrong anomaly. A cyclic-kernel lattice lemma and a twisted-energy bound supply the extra factor two. If the underlying normal-form lattice isometry has order at most two, the intermediate orbifold is again a lattice VOA, giving \(12\mid\dim W_n\) for every \(n\), including arbitrary shifts. This subsumes the earlier standard-lift order-doubling corollary. The same cyclic-kernel lemma proves \(24\mid\dim W_n\) for every finite-order inner automorphism with a type-zero canonical orbifold: the audited inner conjugacy theorem reduces every such automorphism to a rational torus shift.

The completed [kernel classification and square-character argument](../work/lattice-even-kernel.md#general-sufficient-condition) now gives the sufficient condition

\[
\boxed{48\mid P_L(0)\quad\Longrightarrow\quad12\mid n\dim W_n,
\qquad Z_{V_L}=P_L(j),}
\]

for **every type-zero order-four automorphism** of a lattice VOA. For odd \(n\), its conclusion is the stronger \(12\mid\dim W_n\). Every nontrivially orthogonally decomposable even unimodular seed satisfies this condition, even when the automorphism mixes its factors. The [binary Construction-A theorem](../work/lattice-seed-exclusion.md) also proves the condition for every even unimodular lattice with a norm-two orthogonal frame. Hence every type-zero order-four orbifold of either seed family satisfies Lin–Pei.

For genuine order-four lattice isometries and odd \(n\), the remaining condition is divisibility by four of the specific negative eigenspace in the intermediate involution step. An invariant rank-two projection proves it under the note's odd-pairing and multiplicity conditions. The [characteristic-shift refinement](../work/lattice-order-four-shift.md) proves that a full fixed lattice with pairing content four has twisted multiplicity divisible by sixteen when \(n\) is odd, including shifts cancelling order-eight standard lifts. The [cyclic-kernel classification](../work/lattice-kernel-jump.md) now also covers content jumps from one or two to four: the three possible branches force twisted multiplicities divisible by sixteen, eight, and four, respectively. Thus surviving-kernel content four suffices for the multiplicity hypothesis, and an odd pairing in the minus-one eigenlattice completes twelve-divisibility. The general odd-\(n\) case remains open; no arbitrary composite-order or iteration theorem is asserted.

The odd-pairing condition cannot be forced in that branch. The [characteristic-shift note](../work/lattice-order-four-shift.md) constructs an actual rank-120 example with \(n=5\), fixed-lattice content four, and only even pairings on the minus-one eigenlattice. Its canonical orbifold still has \(\dim W_5=424753365709248\), divisible by 24. The example also tests the essential square-sector projection: its two integer-weight eigenspaces have unequal dimensions, so simply taking half of the full twisted dimension is incorrect.

The new [square-sector analysis](../work/lattice-square-sector.md) proves the exact coefficient bound \(T(2,1)\in2^{(s-q_4)/2}\mathbb Z((q))\), where \(s\) is the multiplicity of the eigenvalue \(i\) and \(q_4\) counts the order-four factors of the fixed discriminant group. For odd \(n\), when the full fixed lattice \(K=L^\nu\) has content four and the minus-one pairings are even, the square-fixed lattice is twice an integral unimodular form. This identifies the square characters with ordinary and shadow lattice characters and proves eight-divisibility of both constant coefficients. A shadow constant lemma uses cancellation; coefficientwise shadow eight-divisibility is false. The exact remaining condition is \(z+b\equiv0\pmod{16}\), with \(z=\operatorname{CT}Z_{V_L}\) and \(b=\operatorname{CT}\operatorname{Tr}_{V_L}(g^2q^{L_0-n})\). Separate eight-divisibility of these terms does not settle that congruence.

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

This is not a VOA counterexample. The [outer-quotient corollary](../work/seed-theta-obstruction.md#every-order-four-automorphism) proves \(12\mid\dim W_n\) for every type-zero order-four automorphism whenever \(O(L)/W_{\mathrm{root}}\) has no element of order four. The chamber-preserving normal form then has underlying isometry of order at most two. For \(A_{120}[11]\), this quotient is \(C_2\), so every shifted presentation is covered. The same applies to the family \(A_{m^2-1}[m]\) at rank divisible by twenty-four. Separately, a preserved full-rank sum of even-rank \(A\) root components excludes the original full-fixed-content-four action by the [root calculation](../work/lattice-seed-exclusion.md). A counterexample from the remaining order-four criterion would require both the bad seed constant and an actual compatible type-zero action. No such pair has been constructed.

The [equivariant neighbor theorem](../work/lattice-neighbor-parity.md) excludes another actual search family. If a seed is \(M\perp E_8^3\), and the isometry preserves each summand and squares to minus one on each \(E_8\), every stable even first two-neighbor has polynomial constant divisible by 384. The new lattice may be indecomposable. This statement concerns that first step; it does not assert parity preservation through arbitrary subsequent neighbors.

The [Griess odd-shell theorem](../work/griess-odd-shell.md) covers every lattice \(L(M,N,k)\) from an actual even Niemeier polarization, for every \(k\ge3\), with roots allowed in all inputs. Every positive odd-index theta coefficient is divisible by sixteen. For odd \(k\), this proves \(48\mid P_L(0)\), hence \(12\mid\dim W_k\) for every type-zero order-four automorphism of the seed. For even \(k\), the universal divisor six already proves Lin–Pei. The proof uses the shell second-moment identity, even two-neighbors, and exact support counts, without enumerating polarizations. The [scaled-\(E_8\) proof](../work/rooted-griess-parity.md) separately covers every even unimodular overlattice of \((\sqrt2E_8)^9\).

For every odd \(k\ge3\), the [explicit signed-coordinate action](../work/griess-order-four.md) has an order-four type-zero standard lift and produces an actual holomorphic orbifold with \(X_1=0\) and \(12\mid\dim X_k\). Its odd twists have minimum \((9k+3)/8\), and its square twist has minimum \(3(k-1)/2\). For \(k\ge5\), all lie above the distinguished grade. This supplies actual current-free examples within the proved family, while the divisibility result also covers other type-zero order-four actions on the seeds.

For the remaining odd-parameter seeds, the [finite shell formula](../work/lattice-shell-parity.md) computes \(P_L(0)/2\pmod8\) from actual odd-indexed shell counts and explicit finite weights. It does not assume that an order-four action makes every relevant shell divisible by eight. At rank 72 a rootless seed has \(P_L(0)\equiv N_3\pmod{48}\); at rank 120 the rootless formula is \(P_L(0)\equiv N_5+12N_3+16N_2\pmod{48}\). Here \(N_m\) counts vectors of norm \(2m\).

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

Consequently **every type-zero order-four automorphism on any such seed satisfies Lin–Pei**, whether or not it preserves that gluing. The theorem also completes **every type-zero order-four action admitting a fixed-point-free shifted-lift lattice presentation**. The shift is removable by conjugacy. For odd \(n\), odd minus-one pairings use the established projection argument; even pairings force the Gaussian model with \(J\ne0\). The conclusion in both branches is the stronger \(12\mid\dim W_n\). For even \(n\), the earlier universal factor six suffices. This does not cover every presentation with a nonzero fixed space, or assert good seed parity in the odd-pairing branch.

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

The central unresolved task is a realizability constraint covering VOAs outside the proved families, including unframed cases with \(V_1=0\) and no suitable small conformal factor. Within the framed subclass, the remaining issue is the \(2\)-primary divisor beyond the code, transfer, recognition, block-extension, and local criteria. The incidence barriers show that exact multiplicity or branching-character information must be retained. The odd-\(n\) order-four case with a nonzero fixed space, higher composite orders, and broader grade-specific projections remain concrete targets. Fixed-point-free order-four presentations are now covered.

A weaker sufficient refinement than a full Jacobi lift is now isolated: construct a signed second moment \(B\) with even integral constant term such that \(B-(m/6)E_2Z_V\) is a weight-two weakly holomorphic modular form, for \(m\equiv n\pmod{12}\). Its vanishing constant term gives the target. No universal intrinsic construction is yet available, and setting \(B=(m/6)E_2Z_V\) would assume the missing integrality. Arbitrary permutation closure is established; no universal generation theorem is assumed. The evolving [research status](../work/status.md) records concrete next questions and the completion audit.

The [intrinsic second-moment criterion](../work/intrinsic-second-moment.md) proves that no finite, parameter-independent sum of ordinary one-point insertions has the required anomaly. Products of odd-primary zero modes give a conditional alternative: skew-adjointness and integral characteristic polynomials supply even quadratic traces if integral modular multipliers normalize their contraction traces to \(2nZ_V\). The [gap theorem](../work/contraction-span.md) requires multiplier pole at least the vacuum-descendant gap for a fixed primary weight \(6r+1\), \(r\ge1\). In particular, the simplest weight-seven normalization is impossible when \(V_1=0\).

For actual Moonshine, weight-seven contractions span exactly \(\Delta\operatorname{span}_{\mathbb C}\{j^2-1464j+142560,1\}\). An explicit primary proves the second direction, and a complex normalization exists at the optimal pole order two within that weight-seven family. But the [arithmetic obstruction](../work/contraction-arithmetic.md) excludes the all-weight-seven integral-multiplier criterion at both 2 and 3, for every strongly rational holomorphic \(c=24,V_1=0\) VOA and every multiplier pole order. Integral characteristic polynomials on \(V_2\) force any common multiplier denominator to be divisible by 12. Thus enlarging the pole cannot repair this specialization. Higher or mixed primary weights, or a different arithmetic cancellation, remain possible; weights three or five modulo six alone also fail on Moonshine tensor powers.

The [higher-Zhu theorem](../work/higher-zhu-realization.md) realizes arbitrary finite tuples of skew operators as a finite sum of odd quasiprimary zero modes. Integral characteristic polynomials can therefore be prescribed for the combined operator on finitely many grades. This supplies neither arithmetic for the individual fields nor modular normalization. The primary version is false: every odd-primary zero mode kills \(\omega\). Derivatives can make the combined representative homogeneous of large weight one modulo six, but destroy quasiprimary status, so the primary recursion does not apply to that representative.

The [mixed bracket criterion](../work/mixed-bracket-moment.md) provides a broader conditional construction. The transpose involution equals square-bracket parity, so odd bracket-homogeneous states have skew zero modes and the clean quadratic Zhu recursion. A modular multiplier matrix may have complex Fourier coefficients: evenness is instead required through finitely many coefficient matrices expressed as integer sums of rank-one vector matrices, whose corresponding combined operators have integral characteristic polynomials. This retains the arithmetic supplied by higher Zhu theory without imposing it on each component. An unweighted combined square still cannot supply the anomaly when \(V_1=0\), and the required multiplier matrix has not been constructed universally.

The [skew-square span theorem](../work/skew-square-span.md) makes the finite arithmetic condition explicit. For a surjective parameter map to \(\mathfrak{so}(V_s)\), the required coefficient-matrix decomposition exists exactly when its scalar trace is an even integer, except at \(\dim V_s=4\), where a Pfaffian condition is also needed. Nilpotent squares span the trace-zero part in dimensions three and at least five; dimension two has a separate proof. Higher Zhu enlargement can ensure that surjectivity, but cannot force the trace to be even.

The [Moonshine matrix theorem](../work/moonshine-matrix.md) realizes the full criterion for every actual tensor power \((V^\natural)^{\otimes n}\). Two weight-seven primary states give \(T_1-\rho T_0=t_1E_2\Delta\); a matrix with pole two then gives \(B=(n/6)E_2J^n\). Separate support congruences modulo three and four make every contributing grade trace even. Adding odd bracket states with zero multiplier rows supplies the required finite decompositions. For \(n=1\), the separate traces are \((0,0,4,-8)\); for \(n=2\), they are \((0,0,65736,-384,65880)\). This establishes actual feasibility beyond the earlier integral-multiplier obstruction. Tensor closure already gave divisibility for this family; a universal noncircular source of normalization and grade arithmetic is still missing.

The [finite redistribution theorem](../work/anomaly-redistribution.md) describes the exact correction space. If anomaly-free corrections span all zero-sum grade profiles, and no contributing grade has dimension four, then the mixed criterion, given complex normalization, is equivalent to Lin–Pei. Such surjectivity would not prove the missing total arithmetic. For all bracket-weight-seven Moonshine states, it fails at every fixed pole: the correction dimension is at most \(R-2\), while the zero-sum profile space has dimension \(R-1\). At pole three the correction is \(Q(-129,192,-63)\). This leaves mixed weights outside the obstruction.

The [descendant analysis](../work/redistribution-descendant.md) also proves that the global zero-mode kernel is bracket-graded, and excludes realizing a nonconstant polynomial in energy times an anomalous zero mode by one finite state. Its quadratic trace would have excessive quasimodular depth. These are global obstructions; higher Zhu interpolation on any specified finite grade range remains valid.

The [Virasoro arithmetic theorem](../work/virasoro-arithmetic.md) supplies a complementary universal construction. Every target VOA has a Virasoro-stable graded integer lattice, and its vacuum Virasoro subalgebra contains nonzero skew zero modes with integral characteristic polynomials on every grade simultaneously, in each odd bracket weight at least nine. The construction uses rational bracket descendants and commutators, without assuming an integral form of the full VOA. Weight thirteen avoids the earlier weight-nine elliptic obstruction. These states supply globally compatible even quadratic traces; the required modular normalization remains unproved. Their traces depend only on the Virasoro multiplicities, so their existence alone does not rule out the formal character barriers.

Their contractions are universally nonzero by [Virasoro representation positivity](../work/virasoro-positivity.md). Every squared trace is nonpositive and the grade-four trace is strictly negative, using a positive form for the Virasoro action without assuming full VOA unitarity. The exact modular transformation gives \(A(iy)<0\) for all \(y>0\). In particular, the weight-thirteen polynomial \(A/\Delta^2\) has no zero on \([1728,\infty)\); complex zeros and the integral normalization problem remain.

For actual Moonshine, [mixed weights seven and nine](../work/mixed-redistribution.md) do supply the entire zero-sum redistribution space at pole two. The extra vacuum commutator gives a nonzero correction proportional to \((1,-1)\), allowing every profile \((z,-4-z)\). Its polynomial multiples span all weakly holomorphic weight-two forms as full anomaly-free traces. This removes the earlier fixed-weight deficit in this example, without proving universal or higher-pole profile surjectivity.

The [minimal pole-one theorem](../work/mixed-pole-one.md) goes further at charge 24: every specified VOA with \(V_1=0\) admits the full mixed criterion using exactly three states of bracket weights \(7,7,5\), with

\[
B=\frac{E_2J+D_qj}{6},\qquad \beta_2=-4.
\]

Four explicit rank-one terms complete its finite arithmetic decomposition. No additional states, integral form, unitarity, or Moonshine uniqueness are assumed. Pole zero is impossible in this class, so pole one is minimal. The charge-24 divisor is already immediate when \(V_1=0\); the new result is the concrete intrinsic realization and its optimal pole, while larger-charge normalization remains unresolved. Its polynomial identities, rank-two operators, and four-square decomposition passed exact checks and independent review.

With \(V_1=0\), the [grade-three calculation](../work/commutator-grade-three.md) shows exactly why the same argument does not transfer directly to higher charge. On \(V_3\), the commutators split as \(Q_5=K+M\), \(Q_7=-9K-M\), where \(K\) has rank two and \(M\) is governed by the primary part of \(u_0v\). The latter is nonzero in an actual Moonshine-square example. Its trace introduces the additional Griess-algebra quadratic moment at charge 48. A normalized combination has integral characteristic polynomials on both grades, but a direct cross multiplier between weights five and seven vanishes at pole one. Other states or decompositions remain possible.

For \(c=48\) and \(V_1=0\), the [modular system](../work/mixed-charge48.md) gives the exact next compatibility problem. A nonisotropic weight-seven primary annihilating both active grades exists unconditionally. For the specified commutator family with \(d=\dim V_2>1\), the leading weight-five coefficient is \(t/2520\). Any pole-one normalization forces

\[
\beta_2=-5040+\frac{128(d+377928)}{m+3300},\qquad
\beta_2+\beta_3=\frac{d-72}{3},
\]

where \(m\) is an actual quadratic Griess-trace ratio; \(m=-3300\) forbids this family's normalization. The remaining modular contraction direction and grade-three arithmetic are specified exactly but are not established universally. In particular, a formal solution of the modular equations does not realize arbitrary contractions in a VOA.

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

Finite higher-Zhu augmentation completes the arithmetic of both even-profile constructions. Pole one is minimal. These are actual constructions for every specified pair of factors, without a uniqueness assertion for charge-24 VOAs; they do not prove a universal charge-48 contraction theorem.

There is also a finite algebraic reduction of the common-zero problem. The [differential-normalization theorem](../work/contraction-differential.md) proves that the actual weight-thirteen Virasoro contraction and its Serre derivatives through order \(3(n+2)\) admit a rational weakly holomorphic modular Bezout identity equal to one. Realizing these derivatives in the module of actual odd-state contractions remains an additional, unproved requirement. The exact Ward formula retains the extra quadratic trace and descendant terms; derivative closure and the separate arithmetic compatibility are not inferred.

The first derivative at central charge 24 now has an [explicit actual membership certificate](../work/virasoro-derivative-membership.md). Ten odd vacuum-Virasoro contractions, with nineteen rational multiplier monomials and denominator \(1728\Delta\), give \(\delta A_{13}\) for every target VOA at that charge, without a condition on \(V_1\). Verification recomputes the full PBW products and the identity in independent formal Serre jets. Further derivatives, arbitrary central charge, and arithmetic compatibility remain open.

The [cyclic character obstruction](../work/lattice-orbifold-character.md) also shows that full scalar order-four modular data alone cannot supply lattice-seed parity. Starting from an actual rank-72 action, adding 24 to the seed identity trace alone preserves every other trace and all sixteen formal ordinary characters' positivity, integrality, modular transformations, minima and quantum-dimension limits. It adds six to the formal orbifold's critical dimension, violating the required divisor four. This is a formal obstruction to the listed constraints; no modified lattice or VOA is constructed.

Completion has not been established: there is neither a proof covering every VOA in the fixed class nor a constructed counterexample with all premises verified. The research goal remains active.
