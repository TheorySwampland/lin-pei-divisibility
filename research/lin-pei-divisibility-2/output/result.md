# Lin–Pei divisibility: research result

Checkpoint: 2026-10-27, after the forty-fifth research batch. **The specified universal proposition remains unresolved.** An actual finite-seed model in the target category disproves the proposed automatic residual certificate, while a good containing model still exists. The complete charged state tuple, its primitive canonical numerator, full lower-deck return and finite physical endpoint residual are now explicit. The complete transfer's first placement has a literal finite physical-circle witness; its second placement and original normalization remain. The full primary lift exposes two inverse-Gram costs against one factor of three. Actual correlator, cyclic-field and finite Virasoro constructions identify their remaining source terms without proving arithmetic cancellation. No counterexample satisfying the complete Lin–Pei hypotheses has been constructed. These author results have not received an independent proof review.

Owner resumed exploration on 2026-10-27. The goal remains active under the later instruction to work until weekly quota is about 1%, finish the current natural batch, then pause and check every subagent. The latest derivations and remaining conditions are collected in [the complete-source and finite-seed result](#complete-source-and-finite-seed-obstruction) and the [research status](../work/status.md).

## Exact target

For every strongly rational holomorphic complex VOA \(V\) of central charge \(24n\), \(n\geq1\), the [problem](../input/01-lin-pei-divisibility.md) asks for

\[
\boxed{12\mid n\dim V_n.}
\]

The class includes VOAs for which no unitary structure is supplied. The September 25, 2026 [unitary VOA–net paper](../input/openai/unitary-voa-conformal-nets/README.md), pinned at commit `1581d4c`, is used directly under its stated hypotheses. It does not remove that distinction.

The [previous unit](../../lin-pei-divisibility/output/result.md) already records the full central-charge-24 case, substantial proper subclasses, and the exact character reduction

\[
Z_V=P_V(j),\qquad P_V\in\mathbb Z[j],\qquad
\dim V_n\equiv P_V(0)\pmod{24}.
\]

The present batch uses those results and concentrates on general mechanisms.

## Net transfer

The [net-gauging theorem](../work/net-gauging-transfer.md) starts with a unitary target \(V\), a finite group \(G\) preserving its unitary structure, and a coherent trivialization of its full net orbifold anomaly. Let \(\mathcal B\) be the resulting magnetic holomorphic net extension of \(A_V^G\). Its vacuum energy spaces are finite-dimensional; put

\[
d_V=\dim V_n,\qquad d_{\mathcal B}=\dim\mathcal H_{\mathcal B}[n].
\]

The transfer is

\[
\begin{aligned}
|G|\text{ odd}&\quad\Longrightarrow\quad |G|d_{\mathcal B}\equiv d_V\pmod4,\\
3\nmid|G|&\quad\Longrightarrow\quad |G|d_{\mathcal B}\equiv d_V\pmod3.
\end{aligned}
\]

Thus Lin–Pei transfers in both directions when \(\gcd(|G|,6)=1\); each prime component transfers under its respective condition. If the endpoint is itself the associated net of a unitary target VOA, this is a transfer between the actual VOA coefficients.

The advance is that **strong rationality of the full fixed-point VOA \(V^G\) is unnecessary for this trace theorem**. Every commuting pair generates a finite abelian subgroup \(H\), for which \(V^H\) is strongly rational. The supplied correspondence compares the actual magnetic extension over that base. Restricting the same global solitons and their product intertwiners gives compatible trace normalization for all these subgroups. The old elliptic-point argument then applies to the resulting full commuting-pair sum.

This does not prove strong rationality of \(V^G\), construct a TMF class, or connect every target to an already divisible seed. It also retains the unitary hypothesis and the stated anomaly datum. These are material limits on its use for the universal problem. The [bridge analysis](../work/net-bridge.md) separates these limits from what the supplied theorem actually establishes.

There is also a version for an arbitrary irreducible finite-index holomorphic local extension of \(A_V^G\). Its Q-system determines a subgroup \(K\leq G\) on which the anomaly is trivial, and the extension factors through the corresponding magnetic \(K\)-gauging. The congruences then use \(|K|\). In particular, \(\gcd(|G|,6)=1\) ensures full transfer for every such extension, even when the full \(G\)-anomaly is nonzero.

## Transfer among several extensions

The [structural transfer theorem](../work/structural-transfer.md) supplies a different mechanism, including cases where a scalar comparison of two endpoints is impossible. Suppose an actual unitary strongly rational base \(U\), of central charge \(24n\), has specified category

\[
\operatorname{Rep}(U)\simeq\mathcal C^{\boxtimes m}\boxtimes(\mathcal C^{\mathrm{rev}})^{\boxtimes m}.
\]

The supplied extension correspondence constructs every holomorphic permutation-pairing extension \(V_\pi\), \(\pi\in S_m\). Assume the character representation is integral at a specified prime above three, in the compatible paired lattice. Write its single-factor order-three elliptic operator as

\[
H=J_1^a\oplus J_2^b\oplus J_3^c
\]

over the residue field. For \(d=(a+1)(b+1)\) and \(m\geq d\), the raw Young symmetrizer of the \((a+1)\)-by-\((b+1)\) rectangle gives integer coefficients \(c_\pi\in\{0,1,-1\}\), with \(c_{\mathrm{id}}=1\), such that

\[
\boxed{\sum_{\pi\in S_d}c_\pi\dim(V_\pi)_n\equiv0\pmod3.}
\]

The proof sends a super vector space of dimension \(a|b\) into the stable representation category of \(C_3\). The rectangular operator vanishes there; a norm calculation turns this into an elliptic character relation. A certificate at one prime above three suffices for the resulting rational-integer congruence, including ramified primes.

This constructs all the endpoints over an existing base. It does not construct that base for an arbitrary target or control the other endpoint values. The same note proves that, when the elliptic representation has at least two nonprojective blocks, tensoring a two-endpoint scalar certificate with a cancellable auxiliary factor cannot repair it. The new relation uses several endpoints instead of relying on that failed scalar comparison.

The [construction analysis](../work/common-base-construction.md) resolves two universal candidates for finding the base. Every conformal subalgebra and finite extension retaining a full holomorphic tensor factor keeps that factor in all endpoints. The canonical diagonal fields generate exactly the swap fixed-point VOA, while the canonical Longo–Rehren and multi-interval inclusions of a holomorphic net have index one. A universal common Virasoro subnet does exist, but its inclusions have infinite, non-discrete index. These constructions do not provide the required finite base or controlled endpoint values.

The [prime-cost calculation](../work/holomorphic-structural-route.md) gives an exact limitation for paths through one pointed conformal base. If its holomorphic endpoints have Lagrangian supports \(I,J\) in a finite metric group, every path has total \(p\)-adic relative-index cost at least

\[
d_p(I,J)=v_p([I:I\cap J]),
\]

and the inherited prime-neighbor construction attains equality at every prime. A path avoiding \(p\) exists precisely when \(I_p=J_p\). Common tensor stabilization preserves this minimum, even when intermediate Lagrangians are entangled. This does not prohibit a path using a different conformal base. It shows that longer paths or this stabilization cannot repair the prime exclusion in the existing transfer argument.

For the nonpointed rectangular relation, the new [completion CFT theorem](../work/holomorphic-completion-cft.md) removes the separate zero-weight-support condition on algebraic pairing endpoints over an already supplied eligible conformal base. It does not supply that base, the integral modular lattice, or controlled values of the other endpoints. The unitary VOA–net correspondence retains its own unitary hypotheses; this endpoint result uses algebraic VOA reconstruction.

The resulting [nonunitary rectangular transfer](../work/nonunitary-rectangular-transfer.md) is now stated explicitly. For an actual base with the paired ribbon factorization and compatible character-basis integral reduction, let the factor's residual order-three action be \(J_1^a\oplus J_2^b\oplus J_3^c\). If the supplied number of tensor slots satisfies \(m\ge(a+1)(b+1)\), the same raw Young element gives the modulo-three relation above among actual strongly rational holomorphic CFT-type pairing endpoints, without assuming VOA unitarity. The residual and elliptic-descent proof needs no further unitary input once that paired model is supplied. This does not construct the model, identify an arbitrary target with the identity endpoint, control the other endpoint values, or supply modulus-four transfer.

The new [dyadic pairing lattice](../work/dyadic-pairing-lattice.md) supplies a genuine modulus-four analogue under a compatible paired lattice over the full ring \(R/4R\). If the residual order-four operator has blocks \(J_s^{a_s}\), put \(r=a_1+2a_2+3a_3\). Every \(J_4\) block lifts to a free \(C_4\)-summand. With at least \(r+1\) supplied tensor positions, the raw alternating operator therefore gives

\[
\sum_{\pi\in S_{r+1}}\operatorname{sgn}(\pi)\dim(V_\pi)_n
\equiv0\pmod4.
\]

The proof factors through a projective \((R/4R)[C_4]\)-module and uses the full order-four norm; elliptic evaluation contracts the entire ideal \(4R\), even at a ramified prime. A specified stable decomposition into character lines and augmentation-twisted lines gives the stronger rectangular degree \((a+1)(b+1)\). Residual parity alone cannot replace these premises: an inflated regular \(C_2\)-module has a parity certificate whose failure modulo four persists in every tensor power. Actual paired lattices, sufficient tensor slots and controlled comparison values remain necessary.

There is also a denominator-free [ruling relation](../work/lagrangian-ruling-transfer.md) over a supplied split rank-four pointed base. Each of its two families contains \(p+1\) Lagrangian supports, and their full branching sums are equal. In an actual anomaly-free \(G=(\mathbb Z/p)^2\) orbifold, with coherent normalization, this becomes

\[
\boxed{Z_V+\sum_{\beta\in\Lambda^2G^*}Z_{V_{G,\beta}}
=\sum_{\substack{H\le G\\|H|=p}}Z_{V_H}.}
\]

All endpoints are actual eligible VOAs. The identity crosses relevant-prime index steps and retains every modulus, including four, without an integral modular-matrix premise. It is the unique relation among those labelled branching rows. Its exact constant-modular-deformation obstruction shows why endpoint availability alone does not supply additional divisibility: modulo \(p^e\), a necessary coefficient vector is constant on each ruling, with constants \(a,b\) satisfying \(p(a+b)=0\).

The [rank-six calculation](../work/klein-branching-relation.md) makes these local relations complete over a larger split pointed base at two and three. The Klein correspondence identifies all supports with points and planes of projective three-space. Exact integer minors of determinants \(-1\) and \(128\) prove that every branching relation modulo any power of the relevant prime is generated by local rank-four ruling relations. The [certificate](../work/klein-branching-certificate.py) uses only integer arithmetic. This is a complete finite comparison calculus for that supplied base; it still requires control of other endpoint values and does not place an arbitrary target in such a base.

The [full branching discriminant](../work/branching-discriminant.md) measures which additional congruence vectors are left by the constant modular-deformation test. For \(M_{L,K}=|L\cap K|\), its nonzero prime-local elementary-divisor valuations are \(0^8,1^6,2^1\) at two and \(0^{20},1^{19},2^1\) at three, as certified by [exact rational elimination](../work/branching-discriminant-certificate.py). Modulo the exact local ruling relation module, \(\ker(M\bmod p^e)\) is therefore \((\mathbb Z/2)^6\oplus\mathbb Z/2^{\min(e,2)}\) or \((\mathbb Z/3)^{19}\oplus\mathbb Z/3^{\min(e,2)}\). The prime-square direction is the sum over one whole ruling. For an actual anomaly-free rank-three elementary abelian action, that character sum is

\[
S_+=(p+1)\left(\sum_{|H|=p}Z_{V_H}-pZ_V\right).
\]

This is an exact expression through actual cyclic endpoints. The discriminant only says that constant modular deformations cannot exclude a collective congruence in that direction; it does not prove the congruence or determine those endpoint values.

For a supplied paired base \(\operatorname{Rep}(U)\simeq\mathcal C\boxtimes\mathcal C^{\mathrm{rev}}\), the [spectral integrality theorem](../work/paired-character-spectral-integrality.md) now gives

\[
\boxed{\det(\lambda I-X(\tau))\in\mathbb Z[j,\lambda],}
\]

where \(X\) is the matrix of actual ordinary characters in dual paired labeling. Each determinant coefficient has integral Fourier coefficients and is invariant under the conjugation modular action; its full modular invariance makes it a polynomial in \(j\). This proof divides by no factorial and assumes no integral modular matrix. Cyclic pairing extensions of \(U^{\otimes k}\) have actual characters \(P_k(j)=\operatorname{Tr}X^k\), and the determinant yields

\[
P_{mp^r}(j)\equiv P_{mp^{r-1}}(j^p)\pmod{p^r},
\qquad p\nmid m.
\]

These are congruences between actual endpoints at different central charges. They do not imply the required divisibility at the original charge. At either elliptic point, the integral spectral polynomial constructs a lattice stable under both \(X\) and the finite elliptic operator. Thus the earlier global character-basis integrality premise can be replaced by a pointwise joint lattice, provided it has useful projective or augmentation blocks. An explicit rank-one idempotent on a regular group representation proves that imposing character stability can destroy those blocks; joint lattice existence alone is insufficient.

The complementary [canonical arithmetic order](../work/paired-character-order.md) works with the actual character matrix for all paired slots. If \(M_0\) is its original label matrix order and \(\Gamma\) the finite paired modular image, then

\[
\mathcal B=\bigcap_{\gamma\in\Gamma}\gamma M_0,
\qquad
\mathcal B^\#=\sum_{\gamma\in\Gamma}\gamma M_0.
\]

Every pairing permutation lies in \(\mathcal B\), all actual Fourier coefficients lie in its trace dual, and every row in \(\mathcal B\) has an arithmetically integral elliptic value. For a separately chosen invariant tensor order \(M\), put \(\mathcal O=\mathcal B\cap M\) and let \(t\) be elliptic conjugation. The exact finite defect for descending a modulus-four certificate is

\[
\frac{\mathcal O\cap((t-1)M+4M)}{(t-1)\mathcal O+4\mathcal O}.
\]

For invariant pairing combinations this is the selected Tate norm obstruction from \(M/\mathcal O\). If either the actual Fourier denominator defect or the selected norm defect has valuation \(\delta<v_\varpi(2)\), rational-integer descent still retains the full factor four. Thus the unresolved arithmetic premise is explicit finite descent or denominator control, rather than existence of an invariant lattice. Useful bases, useful block type, and endpoint control remain necessary.

The [Perron calculation](../work/perron-spectral-norm-obstruction.md) now restricts that spectral premise. Actual positivity of \(X(i)\) gives a unique positive Perron line fixed by the elliptic operator \(S\). If its spectral root is separated modulo the relevant prime, the integral spectral projector places this trivial line in every joint lattice. A norm certificate on that line forces the augmentation of its pairing row to be divisible by four. More generally, a fully étale spectrum forces this condition on every rank-one spectral character. Thus useful operator-norm certificates require nonseparated spectral support. The actual reverse-category partner provides a rank-one paired matrix, but its cyclic endpoints are tensor powers of the original target; those powers can lose the second bit. The note also gives exact selected norm defects and a lower bound for the categorical conductor. A full conductor estimate can therefore be too weak even when a selected trace could suffice.

The [selected spectral trace formula](../work/selected-spectral-trace.md) gives such a separate sufficient criterion. For an actual pairing combination \(Y\), decompose its product spectrum into \(\mathbb Q_2\)-Galois orbits, retaining their integer multiplicities \(B_\theta\). Its exact endpoint value is

\[
x_Y=\sum_{[\theta]}B_\theta\,
\operatorname{Tr}_{\mathbb Q_2(\theta)/\mathbb Q_2}(\theta).
\]

Nilpotent spectral parts make no contribution to these traces. Put \(L=\mathbb Q_2(\theta)\), with ramification index \(e_L\), different exponent \(d_L\), and normalized valuation \(v_L\). The local trace-ideal formula gives the sufficient condition

\[
\boxed{
v_2(B_\theta)+
\left\lfloor\frac{v_L(\theta)+d_L}{e_L}\right\rfloor\ge2
\quad\text{for every contributing orbit}.
}
\]

Then \(4\mid x_Y\), even if the operator norm class remains nonzero. Only precision \(\mathfrak P_L^{\max(0,(2-v_2(B_\theta))e_L-d_L)}\) is needed for an exact residual test. The different is that of the field's integer ring; a polynomial discriminant cannot replace it without the corresponding order hypothesis. This reduces the selected arithmetic to finite spectral data, but uniform ramification, a useful base and endpoint control remain unproved.

The [CM inertia calculation](../work/cm-spectral-inertia.md) now distinguishes two Galois actions that the trace criterion needs. For the actual paired matrix, Shimura reciprocity makes every relevant ray-class conjugate of \(X(i)\) or \(X(\rho)\) a modular conjugate. This constrains its entry field, but does not identify the stabilizers of its spectral roots with categorical label permutations. For a product root \(\theta\), let \(G_r\) be the lower inertia groups in a splitting field, \(n_\theta=[\mathbb Q_p(\theta):\mathbb Q_p]\), and \(o_r\) the number of \(G_r\)-orbits on its embeddings. The exact permutation conductor is

\[
a_\theta=\sum_{r\ge0}\frac{|G_r|}{|G_0|}(n_\theta-o_r),
\qquad
\frac{a_\theta}{n_\theta}=\frac{d_\theta}{e_\theta}.
\]

For a unit root with unit coefficient, the full field-trace ideal supplies \(p^s\) precisely when \(a_\theta\ge s n_\theta\). Tame inertia alone cannot supply even the first full factor this way. A separate Hensel–Krasner comparison identifies the local root fields of the fibers at \(i,\rho\) when the maximum derivative valuation in the squarefree fiber at \(j=0\) is below \(3\) at two, or \(3/2\) at three. This transfers spectral-field information under that explicit bound; it does not prove the needed bound or conductor.

The [positive formal deformation](../work/positive-spectral-deformation.md) proves that a broad set of preserved character data cannot supply the missing arithmetic. For sufficiently large \(M\) divisible by twelve, put

\[
\widetilde X=j^M X+I.
\]

This formal matrix retains the modular action, nonnegative Fourier coefficients, positive ground and high-temperature dimensions, integral spectral polynomial, and spectral power-trace identities throughout the pairing tower. A uniform partition estimate also preserves nonnegative Virasoro-primary multiplicities throughout the entire tower. If \(s\) is the size of \(X\), then at \(\rho\) the identity \(\widetilde X=I\) makes the critical residues rank traces \(s^{\#\mathrm{cycles}}\). At \(i\), its individual root fields are unchanged by the affine transformation \(\lambda\mapsto1+1728^M\lambda\), while the polynomial discriminant acquires an arbitrarily large valuation. This is explicitly a formal deformation, not an actual VOA or a counterexample. A universal argument must use actual multiplication, endpoint relations, or stronger spectral arithmetic to exclude it.

The [current-sewing argument](../work/current-sewing-elliptic-divisor.md) supplies actual multiplication data that this deformation cannot preserve. If \(e(V)\) is the number of level-one \(E_8\) simple factors in \(V_1\), regularity of their holomorphic affine subalgebra gives an actual tensor factorization by \(V_{E_8}^{\otimes e(V)}\). Its character has an elliptic zero of order \(e(V)\), so

\[
\boxed{3\operatorname{ord}_{j=0}P_V\ge e(V).}
\]

Thus even one such factor forces \(P_V(0)=0\) and \(24\mid\dim V_n\). Ten normalized adjoint-square Casimir moments distinguish every simple current type and positive level. Finite moment interpolation then shows that current-only sewing through genus \(22\lfloor\dim V_1/3\rfloor+1\) determines their multiplicities. Any actual realization of the formal positive deformation must therefore discard all the stabilized level-one \(E_8\) factors and alter one of those finite current-sewing coefficients, despite preserving the current dimension. This excludes retaining those actual products or sewing data; it does not exclude a realization with different products.

The [actual cyclic endpoint construction](../work/cyclic-endpoint-current-transport.md) now transports current products along the pairing tower. Compatible open-chain extensions embed in every sufficiently long cycle. CFT type makes every nontrivial closed label walk have positive integral total weight, so each weight-one state occupies one interval of length at most \(s=|\operatorname{Irr}\mathcal C|\). The [current locality theorem](../work/cyclic-current-locality.md) bounds adjoint ranks, localizes every simple ideal, and proves, for an explicit single threshold \(K\),

\[
\boxed{(W_k)_1\cong\mathfrak g_*^{\oplus k}\qquad(k>K),}
\]

preserving the invariant form and affine levels. Thus every current sewing moment scales by \(k\) beyond that same threshold, and \(e(W_k)=ke_*\). This is a theorem about actual current products, with no unitarity premise or claimed tensor decomposition of the full VOA.

If one open-chain extension has a level-one \(E_8\) current factor, equivalently if one \(W_k\) with \(k>K\) has such a factor, then \(e_*>0\). Every sufficiently long \(P_k\) consequently vanishes at zero. The finite spectral identity \(P_k(0)=\operatorname{Tr}X(\rho)^k\) and a Vandermonde argument then make \(X(\rho)\) nilpotent. Hence every cyclic endpoint, and every permutation endpoint built from its cycles, satisfies full \(24\)-divisibility of its critical character coefficient. The existence of a suitable paired base and of this local factor has not been proved universally.

The [open-chain theorem](../work/open-chain-commutant.md) identifies the actual mutual commutants, with compatible embeddings,

\[
\operatorname{Com}(B_r,B_{r+t})=B_t,
\qquad \operatorname{Com}(B_r,W_{r+t})=B_t.
\]

It also makes iteration coherent: blocking \(t\) adjacent sites and then \(r\) gives the same \(B_{rt}\) and \(W_{rt}\). The [boundary-current calculation](../work/open-chain-current-boundary.md) separates repeated interior simple factors from fixed left and right boundary factors, preserving affine levels. Its current charge satisfies

\[
c_{\mathrm{cur}}(B_\ell)=\ell c_*-\delta,
\qquad \delta\ge0,\qquad c_*\le24n.
\]

Equality of current charge and total central charge forces the residual coset to be trivial, by the canonical lattice–affine inclusion and a bounded nonnegative character argument; no rationality assumption on an arbitrary coset is used. If the bulk charge saturates, the Witt class of its affine algebra is pointed, and is trivial when its abelian current dimension is zero. These restrictions are conditional on saturation.

The same open-chain theorem supplies a universal limitation on the local-current strategy. For a nontrivial transitive solvable permutation base \(U=(V^{\otimes m})^G\), every nonvacuum base module has lowest weight at least one. Whenever a paired ribbon realization is specified, \((B_\ell)_1=U_1^{\oplus\ell}\) and \((W_k)_1=U_1^{\oplus k}\) for \(k\ge2\). All nonabelian levels in the diagonal \(U_1\) are multiplied by \(m\ge2\), and its current charge is strictly below \(24nm\). Odd cyclic permutation bases do supply actual paired categories, but this universal construction cannot force a local level-one \(E_8\) factor or charge saturation. A further consequence of the noncurrent products is needed.

The [local holomorphic factor theorem](../work/local-holomorphic-factor-transfer.md) extends the positive transfer beyond currents. Suppose an actual open interval has a grading-compatible factor \(B_\ell\cong H\otimes C\), where \(H\) is holomorphic of charge \(24h>0\), and factor its character as \(A(j)=\prod_f f(j)^{a_f}\) into monic irreducibles. Disjoint interval embeddings and regular holomorphic splitting give \(A^{\lfloor k/\ell\rfloor}\mid P_k\). Applying a fixed Vandermonde inverse in the \(f\)-adic valuation then proves

\[
\prod_f f^{\lceil ka_f/\ell\rceil}\mid P_k,
\qquad
\prod_f f^{\lceil ra_f/\ell\rceil}\mid e_r.
\]

Thus \(\operatorname{rad}A\) divides every cyclic and permutation endpoint character, including the shortest one. A charge-24 factor has \(A=j+a\) with \(12\mid a\), and therefore forces \(12\mid P_k(0)\) for every endpoint. This uses an actual tensor factor and its vertex products, not merely its representation category.

The same note proves a uniform obstruction to constructing that factor in the universal prime cyclic base \(U=(V^{\otimes m})^{C_m}\). Every nonvacuum open path has two twisted boundary factors, each of lowest weight at least \(\rho=n(m-1/m)\). Hence a factor generated in weights below \(2\rho\) lies in \(U^{\otimes\ell}\). Its actual diagonal permutation-twisted traces would force all \(m+1\) isogeny neighbors of each character root into the at most \(n\) roots of \(P_V\). A homomorphism-lattice bound gives at least \((m+1)/(\pi\sqrt m)\) distinct neighbors. Consequently, for every odd prime \(m>16n^2\), no interval contains a nontrivial holomorphic charge-\(24h\) factor generated below \(2n(m-1/m)\). Extension-sector generators above that threshold and other bases remain possible.

The [cyclic code construction](../work/cyclic-permutation-code-interface.md) identifies the actual endpoint as a discrete-torsion orbifold

\[
W_k\cong\operatorname{Orb}_{H,\alpha}(V^{\otimes mk}),
\qquad
H=\ker\!\left(\Sigma:(\mathbb Z/m)^k\to\mathbb Z/m\right),
\qquad
\alpha(a,c)=\zeta_m^{\sum_{u<t}a_tc_u}.
\]

For even \(k\), alternating physical reflections also give a conformal isomorphism with its full complementary quantum-symmetry orbifold. These statements retain the products. However, every interface intertwining the unchanged common base factors through the \(H\)-average and kills an explicit \((m-1)\)-dimensional subspace of the actual critical grade. The self-orbifold projection has the further product defect \(r\sum_{\ell\ne0}Y(x_\ell,z)y_{-\ell}\); paired charged top states make this omitted channel return the vacuum. Thus neither the projection relations nor the actual self-orbifold isomorphism alone establishes a selected arithmetic trace comparison.

The [selected charged contraction](../work/selected-charged-interface-trace.md) now reaches that observable itself. On the actual two-block extension, with \(N=2nm\) and prime \(m>\max(2n,3)\), the chosen charged top is \(V_n\otimes V_n\). Its physical reflection interchange has trace \(d_n\), giving an actual OPE contraction with vacuum coefficient \(d_n\). For the interface \(D=mrP_B\), the full charged-mode recursion is

\[
(1-q^N)F=K-q^N E,\qquad
E=\sum_i\operatorname{Tr}([D,X_i]Y_iq^{L_0-N}).
\]

The lowest coefficients of both \(F\) and \(E\) are \(m d_n\); at the critical grade, \(X_i\) kills the base channel and \(F_0=K_0\). The selected vacuum return therefore cancels the interface correction exactly. The original higher charged contraction uses top and intermediate inverse Gram matrices. The actual self-orbifold isomorphism transports this entire corrected equation, so it supplies no second equation omitting \(E\).

The [charged sewing reduction](../work/charged-sewing-reduction.md) removes the independent charged level-\(2N\) inverse Gram from that retained defect. Actual skew symmetry and adjointness express the two returns through finite base mode words, then through Zhu classes \(K_N,C_{2N}\in A(U)\otimes A(U)\). The reflection interchange gives

\[
E_0=m\operatorname{Tr}_{V_n}
\rho_+\bigl(\mu_{r_0}(K_N-C_{2N})\bigr),\qquad
\mu_{r_0}(a\otimes b)=a*r_0(b).
\]

Here \(\mu_{r_0}\) is linear, and \(\rho_+\) is the actual permutation-twisted base action, so no scalar action on \(V_n\) is inferred. Base inverse Gram matrices at weights \(N,2N\) and the coordinate factorials remain. The first nonopposite three-charge product is identified with seed sewing of genus \((m-1)/2\ge n\), while the shifted normal-product pairing has genus \(m-1\ge2n\). All descendant returns in the three-charge vacuum Jacobi identity sum to one, giving pairing symmetry rather than vanishing. The curve \(y^m=x(x-1)\) has an explicit smooth proper model away from \(m\), including two and three; geometric good reduction does not supply integral conformal-block descent or the selected trace bound.

The [charged higher-Zhu construction](../work/charged-higher-zhu-operator.md) identifies the retained operator precisely. The actual permutation action gives

\[
\Phi_{m,n}:A(U)\twoheadrightarrow A_n(V)
\cong\bigoplus_{s\le n}\operatorname{End}(V_s),\qquad
E_0=m\operatorname{Tr}_{V_n}o\bigl(\Phi_{m,n}(\kappa_N)\bigr).
\]

For actual Gram-dual vectors \(a_i,b^j\in V_n\), a finite DLM residue state \(P_n(a_i,b^j)\) acts as \(E_{ij}\) on \(V_n\) and zero below it. The state lift \(m^{-1}\overline{\Delta_m(1)^{-1}P_n(a_i,b^j)}\) lies in \(U_{\le4n}\) and has the same operator. Its conductor is at most \(\delta_n+v_\pi(n!)+c_m(4n)\), retaining the actual dual pairing and coordinate costs. Genuine positive-coordinate stability improves this to \(\delta_n\). The deck projector itself has only the unit denominator \(m\). These are actual field insertions, without an integral higher-Zhu isomorphism or saturated kernel assertion. Their operator image contains trace-one matrix units under the stated perfect-pairing hypothesis, so membership in that image alone cannot force the selected trace to be divisible.

The specific charged class now has two explicitly evaluated orthogonal contributions. The [stress calculation](../work/charged-stress-residue.md) splits the actual coevaluations at both base weights and gives

\[
\Omega_{m,n}=\delta_N I+\Omega_{\rm cur}+\Omega_{\rm rem},
\qquad \delta_N\in\frac14+2\mathbb Z_{(2)}.
\]

The [single-current derivative calculation](../work/charged-current-trace.md) gives, with \(d=\dim V_1\), \(N=2nm\), \(q_N=\binom{3N-1}{N}\), and the actual current Casimir \(\mathsf C\),

\[
\Omega_{\rm cur}=2dI+\frac{2q_N-5}{Nm}\mathsf C,
\qquad
\operatorname{Tr}_{V_n}\mathsf C
=\frac d{12}\operatorname{CT}_q(E_2P_V(j)).
\]

For a current lattice acting integrally on the critical state lattice, let \(\delta_{\rm cur}\) clear its actual inverse current Gram tensor. Tracelessness of the current action and symmetry of that tensor give \(\pi^{\delta_{\rm cur}}\operatorname{Tr}\mathsf C\in2R\) at two, and in \(R\) at three. Consequently

\[
\pi^{\delta_{\rm cur}}n\operatorname{Tr}\Omega_{\rm cur}\in R
\quad\text{at both primes},
\]

uniformly in the auxiliary prime. This controls the single-current derivative row, not the whole affine sector. The stress/complement contribution remains: integrality of the full trace requires the complementary quarter residue to cancel. Even a unimodular full base lattice can give nonintegral orthogonal complementary coevaluations; their actual conductors are retained in the stress calculation.

The [selected separating calculation](../work/elliptic-separating-stress.md) also gives a precise arithmetic target using actual genus-two sewing. Project the weight-four coefficient at \((i,i)\) onto the vacuum Virasoro subalgebra and divide by \(E_4(i)^2\). Its value is

\[
K_4(V)=
\frac{(nP_V(1728)+51840P'_V(1728))^2}
{17280n(60n+11)}.
\]

Since \(60n+11\) is prime to six,

\[
\boxed{
12\mid n\dim V_n
\quad\Longleftrightarrow\quad
cK_4(V)\in\mathbb Z_{(2)}\cap\mathbb Z_{(3)}.
}
\]

This identifies exactly the needed denominator bound; it does not prove it. The full sewing coefficient contains an independent nonvacuum contraction, and the orthogonal projection need not be integral. Every positive formal Virasoro-primary character already supports the restricted stress sewing calculation, including formal characters violating this bound. Actual nonvacuum multiplication or a justified selected integral structure must supply the missing input.

The [local CM calculation](../work/stress-cm-local-obstruction.md) isolates the missing arithmetic input more sharply. Multiplication by \(c\) already makes the selected weight-four Virasoro coevaluation integral at two and three. The normalized square-bracket state \(a_4\), however, cannot belong to any ordinary-weight-graded integral VOA lattice closed under all products at either prime: its conformal coefficient forces a fractional conformal vector, whose zero mode is nonintegral on a nonzero grade with weight prime to that prime. Thus an ordinary graded integral-state argument is unavailable.

At a good-reduction CM lift of \(j=1728\), let \(\kappa=c_4(E,\eta)\), and let \(e=v_\pi(p)\). The valuations are \(v_\pi(\kappa)=2e\) at two and \(e\) at three. For every integral character polynomial, its geometric stress section is automatically integral:

\[
\mathcal F_{a_4}(E,\eta)
=\frac{\kappa}{60}\bigl(nP(1728)+51840P'(1728)\bigr)\in\mathcal O.
\]

The desired condition is its additional vanishing modulo \(\kappa\), in a residue module of length \(2e\) or \(e\), respectively. This vanishing is exactly the relevant prime component of Lin–Pei. Integral evaluation of the unnormalized section therefore supplies no new divisibility; an actual multiplication or conformal-block argument must prove this specified residue vanishes.

The [supersingular descent theorem](../work/supersingular-stress-descent.md) proves, on the full formal supersingular moduli stack at either prime and at every finite thickness,

\[
H^0(\widehat{\mathcal M}_{\mathrm{ss},W/p^r},\lambda^4)
=c_4(W/p^r)[[j]].
\]

The proof uses the effective wild automorphism action on the full deformation neighborhood, then lifts by \(p\)-adic induction without averaging. Consequently an actual regular filtered replacement of the stress section, preserving its specified CM residue modulo four at two or modulo three at three, would prove the corresponding target divisibility. Constructing that replacement is the missing arithmetic step. The unchanged rational stress section generally cannot extend; its leading coefficient already has the forbidden denominator. Curve-direction divided connections and the stabilizer of the CM fiber do not supply full moduli descent or the residue match.

The [finite projective-jet calculation](../work/projective-jet-stress-counterterm.md) now excludes the first raw vacuum repair. With \(w=L_{-2}\mathbf1\), \(q=L_{-2}^2\mathbf1-\frac35L_{-4}\mathbf1\), \(\gamma=2(60n+11)/5\), and \(h(f)=\beta-\alpha^2\) for \(f(z)=z+\alpha z^2+\beta z^3+\cdots\), the exact positive-coordinate action is

\[
R_fw=w+\frac c2h(f)\mathbf1,\qquad
R_fq=q+\gamma h(f)w+\frac{\gamma c}{4}h(f)^2\mathbf1.
\]

Wild supersingular automorphisms have differential one and \(h=1\). They prevent an equivariant scalar projective parameter. More strongly, the free carrier \(\langle\mathbf1,w,q\rangle\) admits no regular weight-four splitting with unit top coefficient modulo three or modulo four. At two the proof uses the full deformation action and the forced form \(B\bmod2=t^2F(j)\) of the lower weight-two coefficient; it does not assume the wild automorphism fixes a CM thickening.

A hypothetical integral bracket parameter would make \(Q(r)=q-\gamma rw+\gamma cr^2\mathbf1/4\) preserve the required CM residue. An ordinary parameter cannot be substituted: \(Q_{\rm ord}(r)=Q_{\rm br}(r-1/12)\), and its trace correction at \(i\) is \(n(60n+11)(12r-1)^2P(1728)/60\). Nonvacuum integral glue or a construction only after taking the trace can evade the raw-carrier obstruction, but must retain this shift.

The [Weierstrass trace construction](../work/weierstrass-trace-counterterm.md) supplies such an actual trace-level repair. Put \(u=60n+11\), use the standard invariant \(c_6=-E_6\) on the Tate chart, and let \(W=DP=c_4^2c_6P'/\Delta\). The chart expression

\[
R_P=\frac{b_2W+c_4jP'}{12}
\]

is integral by the Weierstrass invariant identity. Subtracting the two specified integral chart counterterms from the actual bracket trace gives the global regular section

\[
\Sigma=c_4S_P,\qquad
S_P=j(j-1728)P''+
\bigl((4/5-2n)j-1152\bigr)P'
+\frac{n(5n+1)}5P\in\mathbb Z[1/5][j].
\]

Its degree is at most \(n-1\), but the exact difference is
\(\Sigma-\mathcal F_{a_4}=(u/60)c_4(nP-2jP')\).
Writing \(\Theta\) for the specified CM vacuum residue, at \(j=1728\) this changes it by \(u\Theta=-\Theta\) in the relevant residue module. Thus regular descent is achieved at trace level, while the required residue preservation remains precisely unproved.

The [primary repair ideal](../work/primary-trace-repair-ideal.md) describes the actual nonvacuum alternative. Integral weight-two primary traces have \(F_v=(Dj)R_v(j)\), and their weight-four descendants have \(F_{b_v}=E_4\Psi R_v\), where
\(\Psi R=j(j-1728)R'+(7j/6-1152)R\).
At the CM point, \(\Psi R(1728)=864R(1728)\), so these integral descendant corrections preserve the selected residue. Their normalized repair ideals are contained in \((j)\): modulo three they are generated by \(jR_v\), and for the allowed half-descendant class modulo four by \(j(3R_v+2jR'_v)\). They cannot remove the constant obstruction \(nP(0)\). Actual quasiprimary glue with unit vacuum return can repair the ordinary finite-coordinate anomaly, but bracket transport retains the scalar \(n(60n+11)\mathbf1/60\). The existence of such glue is conditional, and its scalar term still requires a separate arithmetic mechanism.

The [primary-pair relation](../work/primary-pair-constant-relation.md) reaches the constant term using an actual symmetric tensor \(C\) of weight-four primaries. Let \(r\) be its contraction, \(u_0=60n+11\), \(D_C\) the normalized difference between its weight-eight product trace and its two-zero-mode trace at \(i\), and \(H_C\) its nonvacuum weight-four return. Zhu's actual two-point identity gives

\[
nr(60n+109)P(1728)
=1209600nu_0D_C
-5080320rP'(1728)-1680nu_0H_C.
\]

For a unit contraction, it suffices that \(v_2(D_C)\ge-6-v_2(n)\) and \(v_3(D_C)\ge-2-v_3(n)\), together with the stated nonvacuum bounds. The latter are proved when \(C\) is integral in an actual ordinary OPE lattice with primitive vacuum: explicit ordinary primary projection gives \(v_2(H_C)\ge-1-v_2(n)\) and \(v_3(H_C)\ge-v_3(n)\). The completed pair trace is \(E_4^2\mathcal D_C(j)\), with \(\deg\mathcal D_C\le n\), so grades through \(n\) determine the remaining finite arithmetic test. Ordinary mode integrality alone gives only \(v_2(\mathcal D_C)\ge-8\), \(v_3(\mathcal D_C)\ge-4\); the exact cylinder vacuum coefficients account for this loss. Thus a unit contraction and the improved selected two-point bound remain additional inputs, with every tensor conductor retained. This is an actual multiplication relation, not a proof of that bound or universal primary-lattice perfection.

The [primary-pair vacuum residue](../work/primary-pair-vacuum-residue.md) sharpens the dyadic limit of this approach. For an ordinary integral primary pair, without requiring symmetry,

\[
256\mathcal D_C(j)-3rP(j)\in4\mathcal O[j].
\]

Half-symmetrizing an integral pair has the same trace polynomial and does not change this congruence. Thus the needed improvement of its constant trace bound is already equivalent to the corresponding \(nrP(0)\) congruence. An uncontrolled low-conductor trace correction cannot be assumed to cancel it.

The [critical-grade return calculation](../work/critical-pair-zhu-return.md) gives a finite operator formulation. For the completed pair trace \(M_C\),

\[
\mathcal D_C(0)=\operatorname{CT}\bigl[(E_6/E_4^3)M_C\bigr].
\]

The positive coefficients of \(E_6/E_4^3\) lie in \(72\mathbb Z\), so the leading contribution is the trace of the actual weight-eight bracket product on \(V_n\), with the recorded conductor-sensitive remainder. Ordinary Zhu multiplication on that higher grade has the exact return

\[
o(u*v)-o(u)o(v)
=\sum_{r\ge1}\bigl(u_{3-r}v_{3+r}+v_{3-r}u_{3+r}\bigr).
\]

Every term factors through a lower actual grade. For symmetric \(C\) this is twice the corresponding ordered sum; the vacuum intermediate contribution has trace \(2r\binom{n+3}{7}\), without an assertion that the other returns cannot cancel it. The full generating trace is an integral Lambert series. Within the stated tensor-conductor ranges, the desired bound becomes the trace bound for the explicit finite mixed-weight state \(J_C=K_8-\sum u*v\). The required arithmetic improvement remains unproved.

## Constraint on a conformal base

There is also a result covering the full nonunitary scope. If \(A\hookrightarrow V\) is a strongly rational conformal subalgebra of a strongly rational holomorphic VOA, then

\[
\min_i h_i(A)=0,\qquad S_{i0}>0\quad\text{for every irreducible }A\text{-module}.
\]

Thus its canonical categorical dimensions are positive Frobenius–Perron dimensions. The [proof](../work/nonunitary-extension.md) combines the rank-one extension modular invariant with the unique positive minimal column of the modular matrix; it allows a degenerate lowest conformal weight and does not assume unitarity.

Consequently, a full rational tensor base cannot contain a factor with a negative-weight irreducible module or a nonpseudounitary category. Abstract mirror categories and their canonical Lagrangian algebra do not supply an eligible holomorphic CFT-type extension in that situation. This constrains a general counterexample strategy, but does not promote categorical positivity to a positive Hermitian structure on the VOA. For a general base, nonvacuum modules of weight zero outside the extension are not excluded.

The new [finite-symmetry argument](../work/extension-vacuum-positivity.md) gives a stronger conclusion for a specified class. A simple nonnegative conformal extension with an actual finite automorphism group fixing a strongly rational CFT-type base has one-dimensional weight zero: averaging supplies a normalized invariant form and annihilates the nilradical of the weight-zero algebra, while simplicity excludes its nontrivial idempotents. For a pointed conformal base, a hypothetical nonvacuum weight-zero module would lie in an isotropic cyclic subgroup. The inherited actual isotropic extension and this lemma give a contradiction. Thus every nonvacuum simple module of that pointed base has strictly positive weight.

Applied to cyclic fixed-point algebras, this derives strict positivity of every nontrivial twisted module of a strongly rational holomorphic CFT-type VOA. This is an author argument for the separate conjecture stated by Möller in 2018, using the inherited extension theorem; it is not attributed to the weaker published nonnegativity result, and remains subject to review.

For an actual conformal base with ribbon category \(\mathcal Z(\operatorname{Vec}_G^\omega)\), its electric algebra reconstructs to a holomorphic CFT-type VOA \(W\) with \(W^G=U\). The preceding cyclic conclusion and the twisted-sector occurrence theorem make every nonvacuum \(U\)-module positive. Consequently every connected étale trivial-twist extension over this base is CFT type, and Lagrangian endpoints are holomorphic. This removes the earlier zero-weight-support condition over these nonpointed bases without assuming unitarity. The general CFT-type conclusion for étale extensions is now supplied by the completion theorem below. Strict positivity of every module over a general nonpointed base, and construction of a useful common base for an arbitrary target, remain open; the rectangular relation retains its integral modular-lattice premise.

## Holomorphic completion of CFT type

The [completion CFT theorem](../work/holomorphic-completion-cft.md) proves a general extension result. If \(U\subset V\) is a strongly rational CFT-type conformal subalgebra of a target holomorphic VOA and \(A\) is any connected étale algebra in \(\operatorname{Rep}(U)\), its actual extension embeds in a strongly rational holomorphic CFT-type VOA:

\[
U\subset A\subset H,\qquad A_0=H_0=\mathbb C1.
\]

The existing completion construction supplied simplicity, regularity, self-contragredience, nonnegative grading and holomorphicity. The new step proves one-dimensional weight zero without unitarity, low-weight generation, restrictions on the ground algebra, or group-theoretic restrictions on the fusion support.

Suppose instead that the local Frobenius ground algebra \(B=H_0\) is nontrivial, and normalize its socle generator \(b\) by \(\lambda(b)=1\). Simplicity makes \(Y(b,z)b\) nonzero. Its first nonzero power \(N\) is positive and even. The full normal-product null relations in [socle bosonization](../work/socle-bosonization.md) give an actual current \(h\) satisfying

\[
h_{-1}b=Tb,\qquad h_0b=Nb.
\]

The jet recurrence eliminates nonintegral ground charges and their Jordan parts. A translation correction produces a scalar-level current \(J\) with \(J_1J=N1\) and the same socle field equation. Dressing the actual field of \(b\) gives an injective map \(\mathcal A(z)\) with \(z\partial_z\mathcal A=\mathcal A J_0\). Its integral Laurent powers force \(J_0\) to be semisimple with integral spectrum on every grade. A grading-preserving conformal correction makes \(L_1J=-N1\).

The established nonprimary spectral-flow construction then produces an ordinary finite-order twisted module with

\[
L_0^{(t)}=L_0+tJ_0+\frac N2(t^2-t).
\]

The [ordinary-module charge translation](../work/socle-charge-translation.md) gives an explicit square-root charge bound directly from the field equation and contragredient duality. Thus \(t=1/2\) already produces an ordinary twist of order at most two with original vacuum weight \(-N/8\). This contradicts the holomorphic twisted-weight bound in its explicitly non-CFT scope. Thus \(H_0=\mathbb C1\), and \(A_0\subset H_0\) proves the result. The [moment-filtration argument](../work/current-moment-filtration.md) independently constructs the same first-order socle equation and feeds the same global bosonization step. Both are author arguments awaiting independent review. The [positive modular-row comparison](../work/positive-vacuum-row-obstruction.md) also gives a nonholomorphic consequence: under its explicit nonnegative ordinary-trace vacuum-row premise, a non-CFT VOA has an untwisted ordinary module of lowest weight at most \(-N/8\). It does not infer that sign premise from categorical positivity.


This resolves the earlier higher-detector and completion current-lifting gap. It proves positive lowest weight for every nonvacuum simple occurring in an actual étale extension over \(U\). It does **not** put every simple \(U\)-module into such an extension, so general strict positivity of all base modules is not an automatic consequence. The earlier [ground-monodromy theorem](../work/holomorphic-charged-sewing.md) retains its stronger strict-positivity conclusion under its additional monodromy hypothesis.

Several earlier routes remain useful as results with separate scope:

| Topic | Established result | Present role |
| --- | --- | --- |
| Finite current realization | [Adjoint compression](../work/adjoint-current-compression.md), [spectral support](../work/current-spectral-support.md), [physical density](../work/physical-density-weight.md) give the conditional outer-derivation interval \(2N-2s+3\le w_N(E)\le5N+K\), a Casimir-support lower bound, and a coefficient-map density bound \(4N\). | These estimates do not themselves prove innerness. The socle field equation bypasses that quantitative gap for the completion theorem. |
| Actual ground channel | [Ground obstruction](../work/extension-ground-obstruction.md), [socle channel](../work/socle-vacuum-channel.md), [local induction](../work/zero-weight-induction-defect.md) and [differential isotropy](../work/ground-differential-isotropy.md) identify an even primary singlet, nonlocal ground return, and an isotropic positive ground-generated algebra. | Their hypothetical non-CFT holomorphic completion is now excluded. They do not prove universal vanishing of the separate base-module defects \(D_X\) and \(K_{X,Y}\). |
| Physical separability | [Separable-base descent](../work/separable-base-descent.md) excludes a normalized envelope retraction, bounded projective replacement, projector-corner transport and derived residue transport preserving the physical operators over a nontrivial local Frobenius ground algebra. | These are algebraic limitations of those constructions, rather than outstanding requirements for completion CFT type. |
| Earlier sufficient criterion | [Finite base criterion](../work/base-vacuum-finite-criterion.md), [zero-sector theorem](../work/zero-weight-monodromy-route.md), [finite symmetry](../work/extension-vacuum-positivity.md), and [grading tower](../work/top-weight-zero-comparison.md) give other proofs under narrower premises. | Their CFT-type conclusions are subsumed by the new completion argument in the standing extension setting; stronger module-positivity statements retain their own hypotheses. |

The former scalar-anomaly, higher-detector, complex-charge and separating-sewing records remain available as the derivation history and as conditional statements in broader settings. Their earlier descriptions of the completion-vacuum gap are superseded by this theorem. The precise remaining structural task is a useful actual common base and arithmetic transfer at the relevant primes, with controlled endpoint values. The exact pointed-base prime cost is unchanged.

## Universal obstruction

The following results sharpen the search for a general proof.

* **Permutation data are insufficient even after resolution.** The formal violating characters \(j^n+1\) support positive integral characters for every centralizer sector, the untwisted quantum-double modular data and quantum dimensions, and every subgroup/discrete-torsion permutation sum, including finite towers. These data do not include actual vertex products. The [proof](../work/universal-orbifold.md) therefore obstructs arguments using only those data; it is not a VOA counterexample.
* **Automatic supersymmetrization fails in two general constructions.** The swap fermionic neighbour of \(V\otimes V\) has no odd weight-\(3/2\) state for \(n\geq2\), and its Ramond supertrace has a pole. More generally, a compatible supercurrent in a standard tensor product \(V\otimes B\) with nonnegative-energy \(B\) would require \(\omega_V\) to belong to the vertex subalgebra generated by \(V_1\). See the [swap argument](../work/universal-orbifold.md#universal-swap-fermionization) and [tensor argument](../work/net-bridge.md#supersymmetry-boundary). Neither obstructs Lin–Pei's trivial right-moving supersymmetry.
* **Virasoro positivity does not close the unitary gap.** Every target already has a positive Hermitian form for its Virasoro action, but compatibility of its conjugation with all vertex products is unproved. Every target has infinite length over its Virasoro subalgebra, so that subalgebra cannot serve as the finite unitary rational base required by the extension theorem. Scalar conjugation preserves the character, and allowed conformal-vector changes preserve VOA isomorphism. The [unitarity analysis](../work/unitarity-reduction.md) also shows that canonical conjugate doubling has an indefinite pairing.

The second batch adds a restriction on the actual common state-to-mode map. Let \(\mathcal Z(V)\) be the algebra of finite noncommutative polynomials in ordinary zero modes. Then

\[
\mathcal Z(V)\cap\operatorname{FinRank}(V)=0,
\qquad L(-1)L(1)\notin\mathcal Z(V).
\]

The [intrinsic proof](../work/intrinsic-ope.md) constructs a polynomial translation representation and identifies the vacuum character in its specialization at formal energy zero. It also gives an explicit integral, locally finite completion that does produce every grade projector. Its critical trace is the constant \(\dim V_n\), already modular for any value of that integer. The missing step is compatibility with a local insertion or sewing operation; operator integrality and scalar modularity alone do not force the divisor.

The subsequent [finite-trace theorem](../work/finite-trace-support.md) closes a stronger possibility: if a finite zero-mode polynomial has zero trace on every sufficiently high grade, then its trace is zero on every grade. Thus finite trace cancellation cannot replace the critical projector. The proof also gives a character \(\beta\) of the actual zero-mode algebra with \(\beta(L_0)=n\), determined by bracket-vacuum projection. It corrects omitted integration constants in the cited recursion's coefficient homogeneity formula. Finite projector approximations all have weight-zero trace component \(Z_V\), although their limit has constant trace \(\dim V_n\); this explicitly locates a discontinuity in passing to the completion.

The [arithmetic calculation](../work/zero-mode-arithmetic.md) now identifies a canonical element of that actual algebra:

\[
K=5\bigl(o(L_{-2}^2\mathbf1)-L_0(L_0+2)\bigr)
=10\sum_{m\ge1}L_{-m}L_m,
\qquad \beta(K)=-\frac n{12}.
\]

Its matrices preserve a Virasoro integral lattice on every grade, and \(\operatorname{Tr}_{V_s}K\in20\mathbb Z\). Nevertheless,

\[
\beta(\mathbb Z[K])=\mathbb Z[1/\delta_n],
\qquad \delta_n=12/\gcd(12,n).
\]

Thus no nonzero finite multiple of \(\beta\) is integral on the whole operator ring when \(\delta_n>1\). The same operator proves that \(\beta\) never factors through any finite higher Zhu algebra: its value on \(K\) is negative, while \(K\) is nonnegative on every physical grade under the already available Virasoro Hermitian form. The critical central fiber has independent physical and bracket-vacuum cyclic traces.

There is a selected first-moment formulation. For the standard cylinder KdV charge \(I_3\),

\[
5I_3|_{V_n}=K|_{V_n}+\frac n{12}I,
\qquad
\operatorname{Tr}_{V_n}(5I_3)
\equiv\frac{n\dim V_n}{12}\pmod{\mathbb Z}.
\]

This trace integrality is equivalent to the target. At the relevant primes the operator itself cannot preserve any full integral lattice, even when its trace is integral. A proof must therefore establish this particular trace or relative pairing; requiring an integral operator or an integral character on all moments is demonstrably too strong.

## Selected OPE primitive

The [circle transgression](../work/selected-kdv-cycle.md) now uses products outside the vacuum Virasoro subalgebra. Holomorphy gives a finite field-level relation

\[
\omega=\sum_i\lambda_i a_i\circ b_i
\]

in the ordinary Zhu presentation. If \(A_s=a_{h-1-s}\) raises energy by \(s\), and similarly for \(B_s\), the exact operator identity is

\[
o(a\circ b)=\sum_{s\ge1}s(A_sB_{-s}-B_sA_{-s}).
\]

On \(V_n\) only \(1\le s\le n\) contribute. Expanding the inputs into descendants of quasiprimary states converts the trace to

\[
n\dim V_n=\sum_{i,s}\lambda_i Q_i(s)
\operatorname{Tr}_{V_n}(U_{i,s}V_{i,-s}),
\]

where the explicit integer polynomial \(Q_i\) has a factor \(2s^2\) for equal weight parity and \(2s\) for opposite parity. In an existing mode-closed DVR model, the mixed traces are integral. Thus the finitely many conditions \(\lambda_iQ_i(s)/12\in R\) give a sufficient certificate at that prime, permitting fractional primitive coefficients.

The [secondary-trace calculation](../work/zhu-secondary-trace.md) proves that this coefficientwise certificate cannot cover the full target class. The same coefficients would force \(12\mid m\dim V_m\) for every \(m\le n-2\). In particular it would require \(6\mid\dim V_2\) when \(n\ge4\), contradicted by the inherited actual target with \(n=2^{10414}\) and \(\dim V_2=1\). That target itself satisfies Lin–Pei. The exact OPE formulas survive; a universal argument must use the selected grade's mixed-trace cancellation or another refinement.

This is an actual OPE primitive, but not automatically a physical cyclic boundary. Universally,

\[
\operatorname{Tr}_{V_2}o((L_{-1}\omega)\circ\omega)
=4\dim V_1+4c\ne0.
\]

Consequently ordinary Zhu boundaries cannot simply be discarded when taking traces on higher physical grades.

This also obstructs the naive secondary trace of a torsion Zhu relation. If \(dc=Dv\) and \(t_m(v)=\operatorname{Tr}_{V_m}o(v)\), changing the lift to \(c+Db\) changes \(t_m(v)/12\) by \(t_m(db)/12\). With boundary trace ideal \(J_m=t_m(dC_1)\), the canonical ambiguity quotient is exactly \(R/(12R+J_m)\). Accepted target examples make \(J_m=R\) at each relevant prime, destroying its entire component. A correction cochain is required. For current-free targets, the same note also fixes a conformal projection of every Zhu primitive to \(1/(12n)\); clearing a torsion presentation does not remove this normalization.

The [selected Ward construction](../work/selected-trace-correction.md) now supplies an explicit integral elliptic deformation \(d_q\) of that circle map. Its kernel is

\[
\mathcal P(x,q)=\frac{x}{(x-1)^2}
+\sum_{s\ge1}\frac{s q^s}{1-q^s}(x^s+x^{-s}),
\]

and every coefficient is a finite sum of actual singular OPE products. The graded trace annihilates \(d_q\). At a selected grade, its correction is exactly \(W_m=-t_m d\), so adding \(W_m(c)/(12D)\) cancels the lift variation but also cancels the entire original value. Every linear correction preserving lift independence has the form \(W_m/12+f\), with \(f\) integral; the remaining task is to supply such an additional cochain with the required cycle periods and critical value.

The same note explains why finite compression and a local heat equation do not automatically supply it. The finite compression cocycle is already an integral cyclic coboundary. The cokernel of \(D_q-n\) retains off-critical pieces \(R/(m-n)\), of unbounded prime-power exponent in the full series. The local theta kernels also forget a scalar unit whose selected normalized heat defect can change by \(n/12\). Global modular and divisor normalization can fix a theta potential; this local ambiguity is not asserted to survive those conditions. Identifying the resulting normalization with an actual VOA determinant remains additional work.

The [higher Ward continuation](../work/higher-ward-descent.md) identifies the actual global frame using Carpi–Codogni's holomorphic covacua theorem, which does not assume unitarity. To separate character conventions, write \(\mathcal Z(q)=\operatorname{Tr}_Vq^{L_0}\), \(\chi=q^{-n}\mathcal Z\), and \(P=\prod_{m\ge1}(1-q^m)\). The vacuum section is

\[
F_V=P^{24n}\mathcal Z=\Delta^n\chi,
\qquad
\frac1{12}D_q\log P^{24n}
=-2n\sum_{m\ge1}\sigma_1(m)q^m\in\mathbb Z[[q]].
\]

Thus the universal unit is a twelfth power and its normalized logarithmic contribution is integral. The cusp monomial \(q^n\) still contributes \(n/12\). The covariant derivative satisfies \(P^{-24n}(D_q-nE_2)F_V=q^nD_q\chi\); its critical coefficient vanishes because the connection term removes the very contribution under study. The theorem is complex analytic and supplies no integral sewing comparison. The conformal-block functional is horizontal, while the actual vacuum insertion is additional data; replacing \(F_V\) by \(F_V+a\Delta^n\) preserves the line and all lower coefficients but changes the critical coefficient by \(a\). This is a perturbation of sections, not a VOA construction.

## Secondary obstruction

The [secondary-index calculation](../work/secondary-net-index.md) defines an algebraic class

\[
s(V)=\left[-\frac{\Delta^{-2n}Z_V}{12}\right]
\in\frac{\mathbb C((q))}{\mathrm{MF}^{!}_{2-24n}+2\mathbb Z((q))}
\]

and computes it completely:

\[
\operatorname{ord}s(V)=\frac{24}{\gcd(24,\dim V_n)},
\qquad
2n\,s(V)=0\ \Longleftrightarrow\ 12\mid n\dim V_n.
\]

This algebraic statement needs no unitarity. The proposed interpretation through three right-moving free fermions identifies a specific secondary-genus target, but constructing its field-theoretic realization for every net and proving the required \(2n\)-annihilation remain additional tasks. The known multiplier-24 nullhomotopy supplies only the tautological range. Projecting ordinary net evaluation diagrams onto \(V_n\) is not a valid sector-intertwiner operation. A direct multiplicative character assignment on invertible net Morita classes is also [excluded](../work/morita-character-boundary.md): such an assignment would make all these characters units, whereas an actual lattice character has a zero at a smooth elliptic point.

The newer [doubled modular functor comparison](../work/morita-character-boundary.md#doubled-modular-functor) retains the endomorphism algebra of the conformal-block space and therefore loses scalar line twists. For a holomorphic target that closed-surface algebra is simply the scalar algebra. Recovering its simple module with a projective action does not choose the required scalar lift. Likewise, a matrix Higman map sends the identity to \(dI_d\) while remaining an isomorphism on center and cocenter; its nondegeneracy imposes no divisibility on \(d\). An integral comparison preserving the selected character or identity class is additional data.

## Geometric relative test

The [relative-index image theorem](../work/relative-index-class.md) now constructs, for every \(n\geq1\), an actual class

\[
y_n\in\pi_{48n-20}(M\mathrm{Spin}/M\mathrm{String})
\]

with relative Witten genus

\[
\operatorname{Wit}_{\mathrm{rel}}(y_n)
=\frac n6E_2\Delta^{2n-1}+F_n+2H_n,
\quad F_n\in\mathrm{MF}^{!}_{24n-10,\mathbb Q},
\quad H_n\in\mathbb Z((q)).
\]

The image in the quotient by these two ambiguities is exactly cyclic of order \(24/\gcd(24,2n)\). The proof combines the periodic TMF cusp-cofiber duality with a spin-null string lift obtained from the string-orientation source spectrum and the spin-bordism splitting. A triangular constant-term pairing handles the full infinite-rank modular-form lattice. The [Toda construction](../work/relative-toda-generator.md) additionally gives literal representatives modulo modular forms alone in the first two degrees; those examples are not the basis of the all-degree proof.

For the character of an arbitrary target, the numerical expression obeys

\[
\frac12[q^0]\left(
\Delta\,\Delta^{-2n}Z_V\,
\operatorname{Wit}_{\mathrm{rel}}(y_n)\right)
\equiv\frac{n\dim V_n}{12}\pmod{\mathbb Z}.
\]

The geometric test is therefore available in every degree. The following finite analytic realization sharpens the remaining requirement.

## Finite boundary phase

The [finite eta construction](../work/net-relative-pairing.md) needs only an ordinary Dirac operator with a finite virtual real twist. Put \(d=48n-20\), \(B_V=\Delta^{1-2n}Z_V\), and write \(\Theta(T;q)=\sum_{r\ge0}\Theta_r(T)q^r\) for the symmetric-power Witten twist of the reduced real tangent bundle. Define

\[
E_V(T)=\sum_{r=0}^{3n-1}[q^{-r}]B_V\,\Theta_r(T).
\]

This is a finite bundle expression determined by the dimensions through grade \(3n-1\); it does not require a real form of \(V\). The half-index density factors as

\[
\frac12\bigl[\widehat A(T)\operatorname{ch}(E_V(T)_{\mathbb C})\bigr]_d
=\lambda(T)Q_V(T),\qquad \lambda=p_1/2.
\]

The factorization follows from the zero constant term of weight-two modular forms. For a geometric string refinement with \(dH=\lambda\), the reduced eta invariant therefore defines the flat bordism character

\[
\chi_V(M)=\frac12\xi(D_{M,E_V})-\int_M H\wedge Q_V
\pmod{\mathbb Z},
\qquad
\chi_V:\Omega^{\mathrm{String}}_{48n-21}\longrightarrow\mathbb R/\mathbb Z.
\]

The real twist and \(d\equiv4\pmod8\) make the complex APS index even, justifying the half-index normalization. Cylinder comparison proves independence of the differential choices refining a fixed topological string structure. On the boundary \(b_n=\partial y_n\),

\[
\boxed{\chi_V(b_n)=\frac{n\dim V_n}{12}
=\operatorname{Tr}_{V_n}(5I_3)\pmod{\mathbb Z}.}
\]

The last equality is a numerical comparison with the actual operator above; it is not an assertion that this operator is an integral index. On the subgroup of spin-nullbordant string classes, \(\chi_V\) has exact order

\[
\frac{\delta_n}{\gcd(\delta_n,\dim V_n)}.
\]

Thus the analytic phase exists and the remaining sufficient statement is its triviality on \(b_n\). Ordinary APS integrality retains this boundary correction and does not prove its cancellation.

The same note gives a stronger limitation on an annulus-only argument. For every \(n\), the violating function \(j^n+1\) is realized by a unitary positive-energy Virasoro representation with finite energy spaces, a unique invariant vacuum vector, trace-class round annuli, and a holomorphic bounded representation of the full centrally extended annulus semigroup. Every integral highest-weight summand is realized inside a lattice VOA, so their sum is an actual locally normal representation of \(\mathrm{Vir}_{24n}\). Its phase is \(n/12\), nonzero whenever \(\delta_n>1\).

This representation supplies no state-field multiplication creating its extra primaries from the vacuum, and is not a holomorphic VOA or a vacuum net extension. It shows that the missing cancellation must use additional local fields and their sewing, beyond the Virasoro representation, gravitational cocycle and annulus operations.

## OPE bundle and Pfaffian transport

The [next construction](../work/ope-boundary-trivialization.md) realizes the phase as an unsquared Pfaffian holonomy. String surgery and the twisted-double construction replace \(b_n\), in its exact integral string-bordism class, by a mapping torus of a closed, seven-connected, string-nullbordant fiber \(F^{48n-22}\). The corrected inverse Pfaffian line over the parameter circle has

\[
\operatorname{hol}(\gamma_n)
=\exp\left(2\pi i\frac{n\dim V_n}{12}\right).
\]

The real index parity of the fiber is zero because its twist extends over a filling. Thus neither a square nor a base-spin sign loses the two-primary information. The real Dai–Freed construction supplies a canonical nonzero filling state, parallel on families where that filling extends. The remaining condition is compatibility of this state with the closing monodromy. A nonzero section of the underlying topological line is insufficient; the corrected flat connection must be preserved.

There is also an actual fiberwise OPE realization. For \(N=3n-1\), the vertex-superalgebra bundle

\[
\underline V\otimes\mathcal H(TF_{\mathbb C})
\otimes\mathrm{SF}(1)
\]

has central charge \(24N\), and its critical weight \(N\) even-minus-odd bundle is \(E_V(TF)_{\mathbb C}\). Here \(\mathcal H\) is the Heisenberg bundle and \(\mathrm{SF}(1)\) has two odd weight-one symplectic fermions. This is a fiberwise bundle with the actual multiplication of \(V\), not a sheaf of chiral differential operators on the base. No real form compatible with all those products is assumed.

The first universal mixed candidate, \(\mathsf Q=o(:\!\psi T_V\!:)\), fails nilpotence. For every \(n\ge2\), no odd auxiliary correction of conformal weight three repairs it even on the critical bundle. The proof isolates a nonzero component proportional to \(L_{-N}\mathbf1\) in \(\mathsf Q^2\).

The [BRST and BV continuation](../work/pfaffian-ope-descent.md) now constructs a different nilpotent differential. A constant background-charge hyperbolic plane and ordinary ghosts give a finite global BRST complex with shifted Euler super-bundle \(E_V(TF)_{\mathbb C}\). Its parallel quartet contraction identifies its cohomology with the original critical bundle. A real Virasoro form suffices for its unsquared Pfaffian comparison, without assuming a real form of the full OPE. Thus this resolution preserves the full phase rather than cancelling it; its dependence on \(V\) is still through the stress tensor. The original critical super-space has strictly positive Euler rank, excluding an acyclic differential on that unchanged finite space.

Finite BV contraction independently gives determinant-line cohomology. Gaussian spectral-band elimination constructs the inverse Pfaffian transitions, with connection defect \(\tfrac12\operatorname{Tr}(D^{-1}\nabla D)\). The actual real family index over the parameter circle is already zero, so a smoothing taming exists; its eta connection can nevertheless retain the same nontrivial holonomy. These constructions leave a precise task: a distinguished residual volume compatible with the prescribed analytic and string-corrected connection across the closing monodromy. The fiber remains high-dimensional; ordinary worldsheet sewing does not automatically supply that operation.

The [mapping-class calculation](../work/mapping-torus-reduction.md) further locates the closing datum in the abelianized string mapping-class group modulo maps extending over the filling. Connected-circle monodromy has zero detector. When \(3\nmid n\), replacing the entire fiber by a connected sum of standard products \(S^{24n-11}\times S^{24n-11}\), with arbitrary monodromy, cannot retain its three-primary detector: those mapping tori come from framed bordism, whose tmf Hurewicz image vanishes in the required degree. The actual fiber's lower-degree topology cannot simply be removed in that range.

## Geometric target

There is now an exact finite-rank formulation of the desired congruence. On the smooth complex stack \(\mathcal M_{1,1}\), with Hodge line \(\lambda\),

\[
12\mid n\dim V_n
\quad\Longleftrightarrow\quad
\det(V_n\otimes\lambda^n)\simeq\mathcal O.
\]

This uses \(\operatorname{Pic}(\mathcal M_{1,1})\simeq\mathbb Z/12\), and is explicitly a reformulation. The [geometric analysis](../work/universal-geometry.md) shows that the recent modular-curve state-bundle construction sees the square of this line. Its missing order-two component is the sign line associated with permuting the three nonzero two-torsion points. A symmetric nondegenerate pairing does not supply its orientation. The linear bundle and connection also exist for the formal violating Virasoro modules.

An equivalent arithmetic formulation uses \(F_V=\Delta^nP_V(j)\). Its required divisibility by three or parity is exactly specified supersingular vanishing. For odd \(n\), the factor four needs a thicker arithmetic condition: on

\[
E_0:y^2+y=x^3,\qquad \omega_0=\frac{dx}{2y+1},
\]

one needs

\[
F_V(E_0,\omega_0)=(-27)^nP_V(0)\equiv0\pmod4.
\]

The [arithmetic note](../work/supersingular-obstruction.md) proves these equivalences and gives formal forms with identical characteristic-two data but different residues modulo four. Neither ordinary modularity nor reduction modulo two supplies the missing conclusion.

## Actual sewing and derived relation

The [sewing calculation](../work/sewing-critical-determinant.md) locates the critical coefficient in an actual genus-three OPE sewing sector. Put grade \(h\) around a triangle or square in the tetrahedral stable graph and vacuum on the complementary edges. Creation and pairing reduce the entire sector to

\[
\sum_{h\ge0}(\dim V_h)(t_1\cdots t_r)^h,
\qquad r=3,4.
\]

One sewing Euler derivative gives \(n\dim V_n\) at the critical coefficient. Every contributing diagonal label is fixed by the cyclic symmetry. Even with an additional perfect integral lattice, the corresponding tensor spaces have nonzero Tate classes. Hence free-orbit counting or projectivity of those raw tensor spaces cannot provide the divisor. A further OPE differential would have to cancel the fixed contribution. The note also identifies the limits of extracting an orientation from closed scalar contractions or ordinary curve duality.

The [chiral-homology analysis](../work/chiral-homology-boundary.md) identifies a relevant retained term. Applying Song–Zeng's June 2026 theorem, every nontrivial target VOA fails classical freeness. Therefore the translation Koszul group \(\operatorname{HK}_1(\operatorname{gr}^{\mathrm{Li}}V)\) is nonzero and surjects onto the first nodal chiral homology, while the ordinary Zhu algebra is \(\mathbb C\). The quotient may still vanish; no nonvanishing of smooth chiral homology is asserted. Classical-freeness collapse is unavailable for the entire target class, and ordinary admissible self-extensions split. An integral derived construction must retain the extra Li-filtration relations rather than replace them by the ordinary Zhu Hochschild complex.

There is now an [unavoidable integral defect](../work/integral-zhu-defect.md) at two for the current-free part of the target class. In every graded, mode-closed DVR model \(M\) with \(M_1=0\), finite free grades and \(\omega\in M\), the conformal line is saturated and

\[
\operatorname{pr}_2 O_R(M)\subseteq2M_2.
\]

It follows that the conformal class \([\omega]\) survives in the reduced **ordinary-circle quotient**. It is nevertheless torsion because the generic Zhu algebra is the vacuum field; every annihilator is divisible by two. This excludes a flat rank-one collapse for that explicitly defined quotient, even with an additional perfect pairing. It does not establish the same conclusion for a native integral Zhu algebra with additional relations.

The [higher-Zhu analysis](../work/higher-zhu-relative-trace.md) makes the enlarged integral relation module explicit: it includes every \(T^{(k)}a-\binom{-\mathrm{wt}(a)}k a\). In a current-free model at two, \(T^{(2)}\omega-3\omega\) has exact annihilator \(2R\) in the ordinary-circle quotient, but maps to zero in this enlarged presentation. These divided-translation relations have zero physical zero modes, so they leave the boundary-trace ambiguity unchanged. No conclusion that the enlarged quotient's conformal class vanishes is inferred.

The source's completed native-algebra theorem has a material scope qualification: despite its broad abstract, Griffin invokes invertibility of two in the ancillary Lie construction. This report uses that identification at three. At two, the enlarged presentation is retained as a module, without asserting its associativity or equality with that completed quotient. At both primes its physical zero-mode image is nevertheless a finite free associative order, and its kernel is exactly the presentation's torsion. Exact transition sequences retain the resulting torsion and congruence gluing.

The [native completion calculation](../work/native-completion-defect.md) gives a conditional finite replacement while retaining those terms. Assume the integral special fiber is finite and the native associative presentation exists in the stated prime scope. Over a complete DVR, let \(\tau\) be its presentation torsion. Then \(\tau=F+\pi\tau\) for a finite torsion module \(F\), and for a sufficiently large \(a\),

\[
D=\pi^a\tau=\pi D
\]

is its maximal divisible submodule. Completion is exactly the finite quotient by \(D\), preserving the physical order and the bounded critical discriminant quotient. Derived reduction still retains \(D[\pi^b]\); ordinary completion cannot be substituted for that reduction. Generic holomorphicity does not supply the integral special-fiber finiteness premise, and the native associativity premise at two remains separate.

For this finite algebra \(A\), the [projective-rank calculation](../work/native-projective-rank.md) proves that \(K_0(A)\to K_0(A/\tau)\) is split surjective, with kernel generated by torsion projectives. The generic image is determined by the gcd of indecomposable generic multiplicities in each physical grade, with no additional cross-grade relation from presentation torsion. The vacuum-to-positive-grade derived tensor factors through the torsion kernel of the vacuum projective cover. Ordinary perfect-complex characteristic traces on that generically acyclic passage are trivial; a secondary trace remains necessary. Thus a finite native algebra would provide a controlled comparison target, not by itself the missing divisibility.

The [rescaled-generator construction](../work/rescaled-strong-generator.md) gives a more controlled integral model for that finiteness premise. Keep \(\omega\) unscaled and multiply each nonconformal strong generator of weight \(h_i\) by \(\pi^{Nh_i}\). Generic \(C_2\)-nilpotence has finite homogeneous witnesses whose negative-mode weight loss is at least one. A sufficiently large common \(N\) clears their denominators while retaining the actual mode, Hasse-translation and positive-coordinate closure. The resulting \(C_2\)-algebra is a quotient of

\[
R[z,y_1,\ldots,y_t]/(y_1^{L_1},\ldots,y_t^{L_t}),
\qquad z\longmapsto[\omega].
\]

It is therefore finite over \(R[\omega]\). The [conformal-tail calculation](../work/conformal-tail-defect.md) shows that its special reduced support is exactly a point or an affine conformal line. Its high-weight tail has a uniform torsion bound. Special-fiber cofiniteness is equivalent to nilpotence of \([\omega]\); increasing the rescaling exponent cannot repair failure of that condition in this smaller model.

Let \(H\) be its full negative-coordinate hull and \(M\) the preceding model. Actual divided coordinate states force \([\omega]^2=0\) modulo two and \([\omega]^3=0\) modulo three in \(H/C_2(H)\). They make the image of the old \(C_2\)-quotient finite in the special fiber, but the hull can add new divided classes. Its exact remaining obstruction is

\[
\boxed{E=H/(M+C_2(H)).}
\]

Each graded piece is a finite torsion subquotient of the pairing discriminant. Special-fiber cofiniteness of \(H\) is equivalent to finite graded support of \(E\), by graded Nakayama. Generic cofiniteness and conformal nilpotence in the hull do not establish that support bound.

The new [coordinate character theorem](../work/negative-coordinate-c2-character.md) resolves the enlargement structure. The span \(N\) of all negative-coordinate distributions on the original positive-coordinate model is already mode closed, so \(H=N\). Actual covariance gives, integrally,

\[
D C_2(H)\subseteq C_2(H),
\qquad [Da]=[D\mathbf1][a].
\]

Thus the entire negative-coordinate action on the quotient is multiplication by a commutative vacuum character. The [translation-commutator calculation](../work/coordinate-frobenius-tower.md) proves that this character depends only on the coefficient of \(z^{-1}\) in the coordinate. At every prime, a faithfully flat Vandermonde localization and integral formal inversion factor the remaining finite jets into translation commutators; equality descends separately in every graded coefficient. This uses the formal action with divided translations, rather than an assertion about the group of points over a finite field.

The actual states \(q_m=(-1)^m[a^m]U(z+a/z)\mathbf1\), with classes \(\gamma_m\), consequently satisfy the divided-power product law. At odd primes their classes equal those of \(L_{-2}^m\mathbf1/m!\); at two the coordinate states are retained. For the selected rescaled model one obtains

\[
\boxed{
\Gamma_R(x)[y_1,\ldots,y_s]/(y_i^{L_i})
\twoheadrightarrow H/C_2(H),
\qquad x^{[m]}\longmapsto\gamma_m.
}
\]

In the special fiber, \(\Gamma_k(x)=k[z_0,z_1,\ldots]/(z_r^p)\), with \(z_r=x^{[p^r]}\). Hence the reduced special-fiber algebra is exactly \(k\), and the entire remaining finiteness question is

\[
\boxed{
H\otimes_Rk\text{ is }C_2\text{-cofinite}
\quad\Longleftrightarrow\quad
q_{p^r}\in C_2(H)+\pi H
\text{ for all sufficiently large }r.
}
\]

If the tail starts at \(r=R_0\), its dimension is at most \(p^{R_0}\prod_iL_i\). A generic relation \(\pi^b[\omega]^D=0\) gives the integral torsion bound \(\pi^{b+v_\pi(p)(r+v_p((D-1)!))}\gamma_{p^r}=0\) for \(p^r>D\), but not the required special-fiber vanishing. The kernel is computed using all target states; restricting to Virasoro products would lose possible nonconformal relations. The arbitrary enlargement defect has therefore been reduced to one explicit Frobenius tower, whose eventual vanishing remains unproved.

The [coordinate Poisson calculation](../work/coordinate-poisson-boundary.md) proves that every \(\gamma_m\) is central for the integral zero-mode bracket, including against arbitrary nonconformal states and including possible torsion. The full bracket span is consequently a finite module over the divided-coordinate image. At three, \(L_2\) descends after also quotienting by this bracket span, with

\[
L_2(\gamma_m[v])
=\gamma_m[L_2v]+(h+m-1)\gamma_{m-1}[v],
\qquad \operatorname{wt}(v)=h.
\]

This is an action on Poisson coinvariants, not on the original \(C_2\)-quotient. All previously constructed positive-energy projector states \(E_{N,k}\) lie integrally in \(C_2(H)\): their coordinate has zero \(z^{-1}\)-coefficient. Their nonzero physical zero modes therefore cannot be used as evaluations of the divided-coordinate classes.

The [positive-Hasse defect](../work/positive-hasse-c2-defect.md) rules out automatic descent of the full positive-coordinate action. With \(E_r=L_1^r/r!\), every positive homogeneous \(a\) satisfies

\[
\boxed{
E_{p^e}T^{(p^e)}a\equiv a\pmod{C_2(H)+\pi H}
\qquad(p^e>2\operatorname{wt}(a)-1).
}
\]

The input \(T^{(p^e)}a\) is itself a \(C_2\)-state. Thus unrestricted positive-Hasse saturation recovers every positive class, including the potentially surviving Frobenius tower. An exact triangular defect also prevents lower-order finite corrections from cancelling a unit-leading highest defect; divided \(L_2\) has its own explicit defect at three. A useful Cartier operation would have to control the actual boundary witnesses and these corrections. None of these results proves eventual tower vanishing.

The [integral coordinate Zhu theorem](../work/coordinate-binomial-zhu.md) retains the missing lower-weight corrections explicitly. For the universal Virasoro coordinate hull \(W_R\),

\[
A_0^{\mathrm{pres}}(W_R)\cong
\operatorname{Bin}_R(x)=\bigoplus_{m\ge0}R\binom xm,
\qquad [q_m]=\binom xm,
\]

and the exact product is

\[
[q_i]*[q_j]=
\sum_{r=0}^{\min(i,j)}
\frac{(i+j-r)!}{r!(i-r)!(j-r)!}[q_{i+j-r}].
\]

Torsionfreeness is proved before descending this identity from the fraction field, including at two. Every displayed state relation therefore has an integral witness in the actual target. At three its native algebra \(Z\) is a finite left module over this binomial image, generated by the bounded nonconformal monomials. At two the state spanning theorem is unconditional, while the associative native-target interpretation retains its existing qualification. The Rees relation is \(\widetilde q_{p^r}^{\,p}=t^{2(p-1)p^r}\widetilde q_{p^r}\) modulo the prime; its associated graded relation is only the known nilpotence of the divided-power digit.

The [native spectrum theorem](../work/coordinate-native-spectrum.md) gives an exact finiteness criterion for a selected model. The reduced coordinate image in \(Z/\pi Z\) is \(\operatorname{LC}(S_V,k)\) for an actual closed set \(0\in S_V\subseteq\mathbb Z_p\), defined by all native coordinate relations. Then

\[
\widehat Z\text{ is finite over }R
\quad\Longleftrightarrow\quad |S_V|<\infty.
\]

In this case its completed coordinate subalgebra is exactly

\[
R\times\prod_{\lambda\in S_V\setminus\{0\}}
R/(\pi^{b_\lambda}),
\qquad f\longmapsto\bigl(f(0),(f(\lambda)\bmod\pi^{b_\lambda})_\lambda\bigr).
\]

These need not be central blocks of the whole target algebra. Finite native completion does not establish \(C_2\)-tower vanishing: the generic map from \(C_2\) to the associated graded Zhu algebra already kills the nonzero conformal class, and nonzero \(p\)-adic spectral points can have infinitely many nonzero digits.

The [relation-height theorem](../work/coordinate-relation-height.md) makes the original requirement sharper. In the actual finite free surjection \(F\twoheadrightarrow A=(H/C_2(H))\otimes k\) over \(D=\Gamma_k(x)=k[z_r]/(z_r^p)\), each vanished digit gives a relation \(z_re_0\) independent modulo \(\mathfrak m\ker(F\to A)\), and a nonzero \(\operatorname{Tor}_1^D(k,A)_{2p^r}\). Eventual tower vanishing therefore requires a new independent relation at every sufficiently large height. A uniform vertex-algebra recursion could produce them; a fixed finite list multiplied only by divided coordinates cannot. Indeed every nonzero finitely presented graded \(D\)-module retains a free divided-power tail and is infinite-dimensional.

Automatic finiteness for the allowed minimal rescaled models is now **false**. The [minimal coordinate countermodel](../work/minimal-coordinate-countermodel.md) uses the actual holomorphic lattice VOA \(V_{E_8^3}\), its self-dual coordinate integral lattice \(L\), and the saturated Virasoro intersection \(U=L\cap\mathcal W\). Primitive lattice primary states occur at every nonnegative integral highest weight, so \(P(U)\subseteq\operatorname{Bin}_R(x)\). In weight \(2m\), the functional \(m![x^m]P\) is integral, kills the full \(C_2(U)\), and takes \(q_m\) to one. Rescaling the nonconformal strong generators into \(pL\) places their actual minimal coordinate hull inside \(U+pL\), while retaining every \(q_m\). It follows that

\[
\Gamma_{\mathbb F_p}(x)
\longrightarrow (H/C_2(H))\otimes\mathbb F_p
\longrightarrow\Gamma_{\mathbb F_p}(x)
\]

is a split pair. Every coordinate digit survives. At three, the actual native algebra also has the split coordinate quotient \(\operatorname{Bin}_{\mathbb F_3}(x)\), giving \(S_H=\mathbb Z_3\); its completed native algebra is not finite. This closes the minimality gap in the earlier boundary example. It is not a Lin–Pei counterexample and does not exclude the existence of better integral models. It does exclude deriving either finiteness conclusion from the rescaling and minimal-hull conditions alone.

The [primitive lattice theorem](../work/primitive-lattice-c2-model.md) now provides a better model for that same target and a general integral construction. For every positive-definite even lattice with basis \(\alpha_i\), put \(d_i=(\alpha_i,\alpha_i)\). Its standard integral vertex algebra has full \(C_2\)-quotient spanned by

\[
\left(\prod_i s_{\lambda_i}(\alpha_i)\right)e^\gamma,
\qquad \lambda_i\subseteq d_i\times d_i,\qquad
|(\alpha_i,\gamma)|\le d_i.
\]

Primitive opposite-exponential products truncate both complete and elementary symmetric functions with unit coefficients. An integral coefficient induction identifies ordinary Fock multiplication with the quotient product, and Jacobi–Trudi gives the displayed Schur bound. There are at most \(\prod_i(2d_i+1)\binom{2d_i}{d_i}\) generators. This proves finite integral full \(C_2\) at every prime, with an explicit weight bound; the same argument handles standard lattice modules. The smaller overscaled hull remains a countermodel because it need not contain these primitive boundary witnesses.

The [cofinite extension theorem](../work/cofinite-base-extension.md) preserves this mechanism under explicit all-weight hypotheses. Suppose an unchanged conformal base \(U\) has finite integral full \(C_2\), and an actual finite extension has coordinate-stable module lattices \(M_i\) with finite relative quotients \(M_i/C_2^U(M_i)\). If all actual mode products have a uniform conductor \(D\), then

\[
H_N=U\oplus\bigoplus_{i>0}\varpi^N M_i,\qquad N\ge D,
\]

is an actual coordinate-stable integral model, with integral normalized pairing and a full \(C_2\) weight bound independent of \(N\). It is the minimal coordinate hull of finitely many specified actual states. This constructs a sufficient better-model property; a finite generic module decomposition alone supplies neither its integral module quotients nor its uniform conductor. Universal existence and the selected secondary trace remain open.

The [relative translation theorem](../work/relative-translation-c2.md) sharpens these sufficient module conditions. Put

\[
Q_U^{\mathrm{tr}}(M)=
M\Big/\left(C_2^U(M)+\sum_{r\ge1}T^{(r)}M\right).
\]

Over a base with finite full \(C_2\), this quotient is finite exactly when \(M\) has finitely many differential strong generators, allowing negative base modes and divided translations. A positive-coordinate and Hasse-translation-stable module over an already fully coordinate-stable base is automatically stable under negative coordinate distributions: the coordinate-character identity gives a surjection on these quotients, and weight induction forces its negative orbit to equal \(M\). No finiteness premise is needed for that equality. In an actual extension, every divided translate is a negative product with the vacuum, so these smaller module quotients already surject onto its full \(C_2\)-quotient.

The [finite three-point theorem](../work/finite-threepoint-conductor.md) then removes the all-mode conductor premise under explicit dual-generation hypotheses. For each actual channel, suppose its two input lattices and the **actual graded dual** of its output lattice have finite differential strong generating sets. Integral Jacobi, transpose and Möbius identities reduce every scalar three-point coefficient to an integral linear combination of the finitely many generator-triple coefficients, strictly decreasing total weight at each step. Their smallest valuation is the exact uniform OPE conductor. Finite evaluation also identifies the entire integral intertwiner lattice with a finite-dimensional subspace intersected with a free integral lattice. Thus finite primal and actual-dual quotients, together with those finite coefficients, suffice for the rescaled model above. The following coordinate-module theorem now supplies both module conditions over a good base; generic fusion finiteness alone still does not supply that base.

The [cofinite coordinate-module theorem](../work/cofinite-coordinate-module.md) proves those module inputs at both primes. A finite enlarged native level-zero presentation is needed only as a vector space. Actual interpolation states \(E_m\), obtained from the fixed coordinate \(z+t z/(1-z)^2\), act on every genuine residual bottom of absolute integer weight \(h\) by \(\binom hm\). Lucas interpolation separates distinct integer weights. Consequently only finitely many absolute bottom weights occur, and every compatible module lattice is generated from a fixed bounded range using ordinary modes and Hasse translations. No characteristic-two associativity premise enters this argument.

The division-free [integral mode-spanning theorem](../work/integral-mode-spanning.md) supplies the essential passage to the relative quotient. Filter mode words by the sum of state weights. Full \(C_2\) replacements and commutators lower that filtration; the remaining symbols commute. Seed truncation and negative-product relations leave finitely many mode variables, whose generating polynomials are nilpotent because long normal products belong to \(C_2(U)\). Nilpotent polynomials over a commutative ring have nilpotent coefficients. This proves finite full relative \(C_2\) for any finitely mode-generated module, without factorial division or a prior finite-grade assumption. Moving Hasse translations to the left gives finite \(Q_U^{\mathrm{tr}}\).

Applying bounded generation to the **actual graded dual** gives both required quotients. Compatible lattices in the same rational module are uniformly commensurable in all grades, and the residual coordinate-compatible category has finite length. There is also a construction: close finite rational seeds under positive coordinates, take their ordinary integral mode orbit, prove its grade finiteness by the spanning theorem, then take Hasse closure. The automatic negative-stability theorem supplies the remaining coordinate action. Therefore a good fully coordinate-stable finite-full-\(C_2\) conformal base and a finite ordinary integer-graded rational module decomposition now suffice for the cofinite extension construction. Constructing that base for every target, and the selected secondary trace cancellation, remain unresolved.

The [uniform pairing theorem](../work/uniform-pairing-conductor.md) turns this generation bound into an exact finite discriminant test. For the actual integral extension lattice \(H\) and its form-dual \(H^\#\), let \(b_U\) be the good base's absolute generation bound and \(\delta_h\) the largest grade-\(h\) Gram Smith exponent. Then

\[
\delta=\max_{h\le b_U}\delta_h,
\qquad
\operatorname{Ann}_R(H^\#/H)=\pi^\delta R,
\qquad \pi^\delta H^\#\subseteq H.
\]

Every critical matrix-unit state therefore has the same sufficient conductor \(\pi^\delta\), and that scalar kills every presentation-torsion transition cokernel. It does not annihilate the entire presentation-torsion group. The whole discriminant is generated by its finite low block and has bounded length in the coordinate-compatible category, though it need not be finite over \(R\). Simultaneous state actions through grade \(N\) have the cumulative sufficient bound \(\sum_{h=1}^N\delta_h\le N\delta\); a uniform conductor for the whole growing matrix product is not asserted.

The remaining base problem cannot be settled by checking finitely many monic power witnesses. The [integral local-nilpotence theorem](../work/integral-local-nilpotence.md) proves that every positive class of the selected full coordinate hull is already integrally nilpotent, including in the accepted noncofinite hull. Every finitely generated subalgebra of its full \(C_2\)-quotient is finite over \(R\). Cofiniteness here is equivalent to finite ordinary strong generation of the **entire** coordinate hull. The [primitive-witness rescaling criterion](../work/primitive-witness-rescaling.md) is a finite valuation system for prescribed actual OPE and power-witness expressions with the conformal vector fixed. Feasibility constructs a finite-full-\(C_2\), positively coordinate-stable model; full negative-coordinate stability remains separate. Infeasibility excludes those expressions under diagonal rescaling, including after ramification, not every possible model or witness.

The [Frobenius transition theorem](../work/frobenius-native-transition.md) describes the finite-characteristic quotient independently of those existence questions. If an actual characteristic-\(p\) vertex algebra \(Q\) has weights in \(q\mathbb Z\), \(q=p^a\), and \(Y_Q(u,z)=Y_W(u,z^q)\) under the supplied deflation, then

\[
C_2(Q)=C_2(W),\qquad
A_N^{\mathrm{pres}}(Q)\cong
A_{\lfloor N/q\rfloor}^{\mathrm{pres}}(W).
\]

These are equalities of actual state relations and products, using the full negative-product \(C_2\)-span and enlarged native circle presentation. Lucas coefficients account for every circle and higher product; the original characteristic-two associativity qualification remains. Successive native transitions are identities unless \(q\mid N\), and then give the corresponding transition of \(W\). Zero-mode orders on matching physical horizons also agree. Applied to the actual ternary radical quotient, a better model with finite full \(C_2\) makes its charge-\(8n\) Frobenius quotient cofinite. At the relevant critical weight \(3\nmid n\), its reduced transition kernel is zero. This does not commute reduction with the original integral transition kernel or remove its Tor and higher pairing-layer data; it gives no dimension congruence by itself.

The [spectral module theorem](../work/native-spectral-module.md) adds a representation-theoretic description. If the reduced native algebra is generated by at most \(d\) elements as a left module over \(C=\operatorname{LC}(S_V,k)\), every spectral point occurs in a simple module of dimension at most \(d\). Finiteness of \(S_V\) is equivalent to finiteness of those simple-module isomorphism classes, and at three to the corresponding bounded-bottom graded-simple admissible modules. The actual right fibers \(k_\lambda\otimes_C(Z/\pi Z)\) form a faithful matrix family of size at most \(d\), and \(J(Z/\pi Z)^d=0\). Generic holomorphy cannot exclude these residue-characteristic modules; the countermodel has one-dimensional bottom modules at every \(\lambda\in\mathbb Z_3\).

The physical creation and annihilation calculation gives another concrete object at both primes. The annihilation lattice in \(M_N^*\) is exactly \(B(M_N,-)\), so the trace ideal of the corresponding transition algebra is \(B(M_N,M_N)\subseteq R\). A native cocenter contraction, in its stated source scope, retains the marked value \(N\dim V_N\); the physical contraction exists independently at both primes. Lifting the selected rational coevaluation to its integral cocenter requires \(N\dim V_N/12\) to lie in this pairing ideal, an unproved and potentially stronger condition.

The [direct integral composition theorem](../work/dyadic-state-channel.md#integral-composition-on-every-old-grade) now proves \(B_N^{\mathrm{mode}}=B_N\) at both primes. Generalized Zhu residues with integer coefficients realize each successive mode composition simultaneously on every grade through \(N\), including words passing through higher intermediate grades. If a word passes through a negative grade on the maximal input, it is zero on the whole range. The recursion produces an actual finite integral state. This places the previously constructed \(\binom H2,\binom H3\) in the state order at two as well as three. It concerns finite physical images; native associativity at two and general ordinary realization of divided coordinate distributions are not inferred.

The [critical state construction](../work/critical-transition-state.md) now removes the state-realization gap for this particular rank-one ideal. For \(u,v\in M_N\), the finite integral state

\[
S_N(u,v)=\operatorname{Res}_z
\frac{(1+z)^{2N}}{z^{2N+1}}
Y(u,z)\bigl((-1)^N e^{L_1}v\bigr)
\]

has zero modes zero on every grade below \(N\), and \(o_N(S_N(u,v))=uB(v,-)\). It is a sum of two explicit relations of the level-\(N-1\) presentation. Therefore the pairing ideal \(T_N=M_N\otimes B(M_N,-)\) lies in the physical image of the presentation transition kernel at two as well as three, without assuming a native associative presentation at two. The remaining physical transition discrepancy is killed by the largest Gram elementary divisor. If the grade pairing is perfect, the full critical matrix block splits off integrally.

The [derived order calculation](../work/critical-order-descent.md) is exact for the actual suborder \(A=R\oplus T_N\). Put \(d=\operatorname{rank}M_N>0\), \(t=d^2\), and \(B(M_N,M_N)=gR\). Then

\[
\operatorname{Tor}_k^A(R,R)
\cong(R/gR)^{\,t^k-t^{k-1}+\cdots+(-1)^{k-1}t},
\qquad
HH_0(T_N)\cong R\oplus(R/gR)^{d^2-1}.
\]

A proper value ideal forces infinite projective dimension of the vacuum module. For a unit ideal there is an explicit resolution of length at most one, with \([A]-[R]=d[Ae]\). Its critical trace is exactly \(d\), without a new factor twelve. The free cocenter generator has physical trace \(g\), so its torsion does not change the selected coordinate \(Nd/(12g)\). Additional information must enter through the larger actual critical order or a specified secondary pairing. The same note locates possible energy gluing modulo four at two and modulo nine at three; those splittings alone impose no rank congruence.

The [full-field transition calculation](../work/critical-quotient-relation.md) now identifies the earlier containment exactly. If \(K_N\) is the enlarged-presentation transition kernel, \(I_N\) the physical critical state ideal, and \(\tau_N\) the presentation's \(R\)-torsion, then

\[
\operatorname{im}(K_N\to I_N)=T_N,\qquad
I_N/T_N\cong\operatorname{coker}(\tau_N\to\tau_{N-1}).
\]

For an arbitrary homogeneous field \(a\), put \(J_r(a)=a_{\mathrm{wt}(a)-1+r}\), \(p_a=J_{-N}(a)\mathbf1\), and \(q_a=J_N(a)|_{M_N}\). Integral Jacobi gives \(o(C_{N-1,0}(a,b))=p_aq_b-p_bq_a\) on the critical grade, and \(o(C_{N-1,t}(a,b))=(-1)^{t+1}p_bq_a\) for \(t\ge1\). These determine every transition generator; the states \(S_N\) give a canonical module section onto \(T_N\). The excess physical operators act faithfully on \(D_N=M_N^\#/M_N\). The new [critical projector construction](../work/selected-scalar-channel.md) supplies its identity action integrally, settling the previously conditional scalar-membership test. It does not annihilate the normalized trace on that torsion action.

There is also now a concrete higher sewing object. [Nafcha's derived nodal gluing](../work/higher-ward-descent.md#the-derived-gluing-object-now-exists) uses the derived nonunital chiral Zhu algebra \(\mathfrak Z^0\); self-gluing is Hochschild homology with the specified punctured-normalization bimodule. Holomorphy identifies \(H_0(\mathfrak Z^0)=\mathbb C\), but the source does not prove general higher-homology vanishing. These September 2026 theorems are in characteristic zero. An integral cyclic enhancement must also address the actual coefficient bimodule: a general bimodule does not automatically carry a Connes operator. If such an enhancement is constructed and \(bc=D\omega\), its first negative-cyclic lifting obstruction is the \(D\)-torsion class \([B\omega]\in H_1\). Ordinary Jacobi compatibility already holds for the fractional trace cochain and does not establish its integrality.

The [integral cyclic continuation](../work/integral-derived-sewing.md) constructs a concrete comparison mixed complex. Adjoin the canonical finitary operators \(\mathcal K=M\otimes M^\vee\) to the actual finite mode-word algebra \(\mathcal U\), and use the normalized cyclic chains of \(\mathcal U+\mathcal K\) containing a finitary factor. For \(e=P_n\), the idempotent Chern chain gives the explicit negative-cyclic cycle

\[
\Xi_n\equiv n\left(
e+u(1-2e)\otimes\bar e^{\otimes2}
+6u^2(2e-1)\otimes\bar e^{\otimes4}
\right)\pmod{12}.
\]

Its integral finitary trace is \(nd_n\). Thus the selected cyclic-lift problem is solved in this comparison complex, including its order-four term. Descent to actual derived chiral sewing remains additional: a state \(S_N\) has a nonzero higher-grade operator tail beyond its critical rank-one action, and the native annihilation rows can be smaller than the canonical dual. The unselected boundary \(2L_0=[L_1,L_{-1}]\) does not resolve this; after projection its boundary acquires an edge term with trace \(-2nd_n\).

The same note constructs the cylinder's integral Hasse-translation bar. Its degree-one boundaries generate exactly the divided-translation relations, and its first degree-two maps display the coefficients two and three explicitly. On the vacuum weight-zero part, truncation at divided order \(p^r\) gives \(H_1=Re_{p^r}\) with \(e_1=p^r e_{p^r}\); the comparison cone has \(H_1=R/p^rR\). These unary comparison classes need not survive the full collision complex. The degree-zero residue line stays integral, while the normalized degree-one functional does not extend through this saturation.

The [first smoothing comparison](../work/cyclic-sewing-comparison.md) now transports the idempotent Chern chain strictly through an actual mixed-complex map. For the ordinary zero-mode algebra \(\mathcal Z\), put \(P=P_n\), \(Q=1-P\), and use its formal unitization. The two homomorphisms \(\sigma(\lambda,z)=\lambda I+z\) and \(\vartheta(\lambda,z)=\lambda I+Qz\) have difference \(C(\sigma)-C(\vartheta)\) landing in relative finitary chains. It sends the old-unit Chern chain to that of \(P\), including degree two and four. Replacing the source unit by the conformal Hamiltonian leaves the specified first obstruction \([B(H-ne_{\mathcal Z})]\) in the kernel complex. The ordinary zero-mode extension is algebra-split, and an integral trace proves its state tail has nonzero Hochschild class whenever its critical pairing is nonzero. It cannot furnish the missing transgression by itself.

Specializing Nafcha's actual first smoothing boundary gives the full operator \(o(S_N(u,v))\), including every higher-grade tail. An integral energy-twisted bar primitive yields the exact trace relation

\[
\tau_q(o(S_N(u,v)))
=\sum_{r\ge N}\frac{q^r}{1-q^r}\tau_q(o(G_r)),
\qquad \tau_0(o(G_N))=B(v,u),
\]

where the \(G_r\) are explicit integral singular-OPE states. Thus the first Ward correction already cancels the critical coefficient, as well as the tail. Canonical mixed coevaluation gives an integral comparison with output \(M^\#\); these maps \(M\to M^\#\) have no intrinsic self-composition for transporting the higher terms of \(\Xi_n\). Neither calculation proves the selected cyclic class vanishes.

The [colored composition](../work/colored-sewing-composition.md) now supplies two actual puncture directions and a selected vacuum-channel composition. Creation \(R\to M_n\) and dual annihilation \(M_n\to R\) compose without a return map on all of \(M^\#\). An explicit integral separability homotopy gives

\[
(b+zB)Y=\operatorname{ch}^-(P_n)-d_n\operatorname{ch}^-(P_0).
\]

It transports the existing degree-two and degree-four terms, with the whole higher homotopy retained. Multiplication by \(n\) sends \(\Xi_n\) to \(nd_n\operatorname{ch}^-(P_0)\); the endpoint is still nonzero. The actual finite-word puncture tensor also has vanishing first Tor, with the first possible derived correction explicitly a degree-two multiplication syzygy. No integral identification with the entire native derived gluing object is assumed.

Keeping only original state rows instead gives a two-object order whose cocenter is

\[
R[P_0]\oplus(R/\mathfrak d_n)\alpha,\qquad
\alpha=[P_n-d_nP_0],\qquad
\mathfrak d_n=\operatorname{Ann}_R(M_n^\#/M_n).
\]

The cleared coevaluation gives a bar primitive of \(\mathfrak d_n\alpha\). If \(\nu J_n\subseteq R\), where \(J_n=B(M_n,M_n)\), the integral boundary cochain \(\nu t_{M_n}b\) defines an actual \(\operatorname{Ext}^1\) linking class with value \(\nu d_n\bmod R\) on \(\alpha\). Thus \(\nu=n/12\) gives the desired phase whenever \(nJ_n\subseteq12R\), including the accepted conformal-line branch. Full dual rows kill the torsion class but make this fractional cochain nonintegral. A holomorphic comparison must preserve both the class and its normalization.

## Self-dual module and corrected insertion

The [module interpolation theorem](../work/self-dual-module-interpolation.md) removes a specific pairing obstruction without assuming a self-dual vertex algebra. For the coefficient DVR \(R\) with uniformizer \(\pi\), make the single extension \(S=R[t]/(t^2-\pi)\), and put \(M'=M\otimes_RS\), \(\mathcal N=(M')^\#\). In every grade define

\[
L_h=\sum_{j\ge0}t^{-j}
\bigl(M'_h\cap t^{2j}\mathcal N_h\bigr).
\]

Then \(M'\subseteq L=L^\#\subseteq\mathcal N\), with finite free grades of the original ranks. The construction is basis independent and functorial for maps preserving both original lattices. It therefore preserves every actual \(M'\)-mode and the supplied coordinate distributions. The proof uses Smith exponents for a pair of lattices and a direct bilinear valuation bound, so it includes residue two without diagonalizing the symmetric form by congruence. The extension is uniform over all grades.

This gives an integral self-pairing propagator for the graded \(M'\)-module \(L\). Its products satisfy \(Y(L)L\subseteq\mathcal N\), with closure defect

\[
(L_a/M'_a)\otimes(L_b/M'_b)
\longrightarrow \mathcal N_{a+b-m-1}/L_{a+b-m-1}.
\]

The target pairs perfectly with \(L/M'\) by a finite linking form. Vanishing of all resulting trilinear defects is exactly the condition that \(L\) be a vertex subalgebra. The following obstruction shows that this vanishing is false as a universal claim. The vacuum generates only \(M'\) under the original fields, so self-duality of the module does not identify it with the integral vacuum object.

The [multiplication descent theorem](../work/module-multiplication-descent.md) constructs the genuine vertex overorder

\[
U=\operatorname{span}_S\{u_mv:u,v\in L\},\qquad
\mathcal A(L)=\{a:Y(a)L\subseteq L((z))\}=U^\#.
\]

It satisfies \(M'\subseteq\mathcal A(L)\subseteq L\subseteq U\subseteq\mathcal N\), with \(\mathcal A(L)^\#=U\). In each grade, \(U/L\) and \(L/\mathcal A(L)\) are perfectly linking-dual, and the discriminant length of \(\mathcal A(L)\) is twice the length of \(U/L\). This measures the exact improvement over the original model. If \(L\) is not closed, adjoining all its products instead generates the entire generic vertex algebra, including the fraction field in vacuum degree. A unit-normalized intertwiner returning \(L\) to \(M'\) exists only when \(L=M'\).

There is an actual obstruction to eliminating the defect. A perfect bracket-closed current lattice makes its closed cubic theta contraction integral. The accepted charge-216 target has this invariant equal to \(9/2\), which is nonintegral above two after every finite ramified extension. It therefore has **no perfect integral graded vertex lattice**, although its Lin–Pei divisibility holds. The same invariant gives a positive lower bound on the remaining discriminant of \(\mathcal A(L)_1\). This does not contradict the perfect module theorem.

Even the weaker unit pairing-value condition is unavailable universally. In the allowed branch \(V_2=F\omega\), every coordinate-hull type vertex model \(P\), including \(\mathcal A(L)\), has \(P_2=S\omega\). The opposite field of \(\omega/(12n)\in P^\#\) proves

\[
rB(P_r,P_r)\subseteq12nS,\qquad
B(P_n,P_n)\subseteq12S.
\]

Thus its critical pairing-value ideal remains proper at both primes. The earlier finite-resolution comparison requiring a unit ideal stays conditional.

The [discriminant construction](../work/discriminant-sewing-invariant.md) places the actual defect in a vertex object. With \(A=\mathcal A(L)\), \(H=L/A\), and \(K=U/L\), all products descend to \(\mu:H\otimes H\to K\), whose linking cubic has zero common radical. The actual mode-word filtration begins \(F_0=A,F_1=L,F_2=U\). Its associated graded quotient through degree two is \(A\oplus H\oplus K\), with a cube-zero positive-degree ideal and generic fiber \(V_F\).

One further layer \(J=F_3/U\) is necessary for the linking trace. The degree-three pairing induced by \(B\bmod S\) is invariant and pairs \(H\) perfectly with \(K\); its vacuum output is the actual torsion space \(F_3V_0/S\mathbf1\). If the largest exponents of \(H_h\) are unbounded, then \(F_3=V_F\). Nevertheless, a finite subquotient over \(S/t^eS\), for suitable \(e\), retains all critical defect data and a perfect invariant pairing. Its physically marked \(A\oplus H\) fails vertex closure exactly by \(\mu\); another Lagrangian subalgebra is closed, so ordinary unmarked Witt reduction discards the defect. The intermediate colored-row torsion has the same annihilator as \(H_n\).

The [marked defect comparison](../work/marked-defect-characteristic.md) now constructs the actual normalized vertex-extension class. Its \(H\times H\to K\) component is unchanged by every allowed section change, so the class vanishes exactly when the physical multiplication defect vanishes. For the free lattice \(P=A_n\), its canonical tensor \(\chi_n=\sum_i p_i\otimes(p^i+L_n)\) is a relative bar cycle. Actual creation and opposite-field annihilation give

\[
\partial[\chi_n]=[e_P-d_ne_{\mathrm{vac}}]=\alpha_L.
\]

Surjectivity of the actual mode products onto \(K_n\) expresses \(\chi_n\) as a finite sum \(\sum_s p_s\otimes\mu_{m_s}(x_s,y_s)\). If, and only if, the midpoint pairing condition \(\nu B(A_n,L_n)\subseteq S\) holds, self-duality of \(L_n\) gives the actual third leg \(r_\nu(p)=\nu p+A_n\in H_n\). Then

\[
\sum_s\beta_{m_s}(x_s,y_s,r_\nu p_s)
=\ell_\nu(\alpha_L)=\nu d_n\pmod S.
\]

This is a comparison with the existing linking functional, with coefficient one. It uses coevaluation only for the free lattice \(P\). For \(\nu=n/12\), the midpoint premise can be stronger than the original-row premise and is not inferred from it. The fractional leg has an actual torsion-vacuum carrier

\[
0\longrightarrow L/A\longrightarrow(\nu A+L)/A
\longrightarrow A/(A\cap\nu^{-1}L)\longrightarrow0.
\]

Its vacuum \(\nu\mathbf1+A\) creates that leg. Under the stated fractional and nonzero critical-grade hypotheses, this module extension is nonsplit. No comparison compatible with the Connes operator or holomorphic vanishing of its contracted linking is yet supplied.

The [actual plumbing construction](../work/relative-sewing-insertion.md) also repairs the earlier static Ward defect. For a mode of energy shift \(s\), its evaluation-oriented node relation is

\[
q^{(-s)_+}a_m u\otimes\phi
-q^{s_+}u\otimes a_m^t\phi.
\]

It is the typed dual of the regular current relation on \(zw=q\), with all Möbius corrections retained. The integral operator \(\nabla_q=q\partial_q+L_0\otimes1\) preserves these relations and descends through evaluation to \(q\partial_q\). Consequently

\[
\mathcal I_n
=\operatorname{CT}_q\circ\tau_q\circ(\nabla_q+n)\circ q^{-n}
\]

is a genuine corrected local Ward insertion with critical value \(nd_n\). There is also a forward global sewing map for a specified compatible regular-current model, obtained by inserting the integral propagator. Invertibility of that map is not inferred.

Two proper-family global lifts are now constructed. On the stable four-point family obtained by blowing up the sections \(0,q,1,\infty\), the [global Ward operator](../work/global-ward-euler-lift.md) is

\[
\nabla_{\mathrm{st}}=D_q+H_0+H_q+T_q,
\qquad D_q\mathsf S=\mathsf S\nabla_{\mathrm{st}}.
\]

The translation term corrects the moving mark, and the grading terms correct its stable coordinates. Its integral formal transport supplies \(\binom{\nabla_{\mathrm{st}}}{r}\) on the Ward relation quotient. Divided sewing identities after a torsion-free scalar evaluation follow; no cancellation of \(r!\) in an arbitrary torsion quotient is assumed.

On the proper one-pointed Tate curve, the [second global construction](../work/tate-global-euler-lift.md) uses the integral quasiperiodic function

\[
Z(z,Q)=\frac z{z-1}
-\sum_{s\ge1}\frac{Q^s}{1-Q^s}(z^s-z^{-s}),
\qquad Z(Qz,Q)=Z(z,Q)-1.
\]

The lift \(D_Q-Zz\partial_z\) is deck-compatible and regular at the node \(zw=Q\). All state-coordinate terms, including the nonprimary Virasoro central term, preserve the global regular-current lattice. With \(u=z-1\),

\[
\nabla_{\mathrm{Tate}}
=D_Q+\operatorname{Res}_{u=0}(1+u)Z(1+u,Q)Y(\omega,u)\,du,
\qquad \nabla_{\mathrm{Tate}}\mathbf1=\omega.
\]

An explicit global current on the normalization sphere proves \(D_Q\mathsf S=\mathsf S\nabla_{\mathrm{Tate}}\) in the comparison Ward quotient itself. Its canonical integral scalar block sends the vacuum to \(\sum_h d_hQ^h\) and the conformal insertion to \(\sum_hh\,d_hQ^h\). This supplies the global first-order construction; the following continuation constructs specific divided operators, while cyclic norm cancellation remains separate.

The [restricted-curvature theorem](../work/tate-restricted-curvature.md) adds an integral relation on this entire quotient. The full coordinate distributions give a restricted Witt action modulo \(pR\), for \(p=2,3\). The field \(v^p-v\) is a global relative logarithmic vector field; its coefficient lifts through the affine Tate Weierstrass ring to an original integral Virasoro current. Hence

\[
(\nabla_{\mathrm{Tate}}^p-\nabla_{\mathrm{Tate}})\widehat E
\subseteq I_R+p\widehat E.
\]

This is modulo the rational prime even for ramified DVRs. It does not assume flat coinvariants or replace the integral relation module by all new characteristic-\(p\) currents. Consequently \(\binom{3\nabla}{3}=\nabla\) modulo three and \(\binom{4\nabla}{4}=\nabla\) modulo four on the global Ward quotient. The dyadic equality uses the actual curvature relation, rather than only integer grade eigenvalues.

The proof also constructs a corrected integral operator
\(\mathcal R_p=(\nabla^p-\nabla+\rho(J_H))/p\) on the ambient state module. Its reduction to coinvariants is independent of the current lift. Its failure to preserve the relation module is the canonical map

\[
\alpha_p:I_R\longrightarrow\mathcal H_R[p],
\qquad i\longmapsto[\mathcal R_pi],
\quad \mathcal H_R=\widehat E/I_R.
\]

The [global-current continuation](../work/ward-linking-comparison.md) proves \(\alpha_2=\alpha_3=0\). The raw density-current bundle has a restricted coordinate action modulo \(p\), including its nonprimary terms. The geometric adjoint lift \(G_H\) gives an integral current operator \(\mathcal T_p=(K^p-K+G_H)/p\). On the original Ward presentation \(d[J;w]=\rho(J)w\),

\[
\begin{aligned}
\mathcal R_{p,1}[J;w]
={}&[\mathcal T_pJ;w]+[J;\mathcal R_pw]\\
&+\sum_{j=1}^{p-1}\frac{\binom pj}{p}[K^jJ;\nabla^{p-j}w],
\qquad d\mathcal R_{p,1}=\mathcal R_p d.
\end{aligned}
\]

Division occurs in the torsion-free raw current bundle, and node regularity proves the actual global lift. Thus it does not assume a saturated relation module. The descended operator also commutes with \(\nabla\). This constructs the second divided operator at two and third binomial operator at three, but not the fourth binomial operator at two.

The same note supplies an actual periodized current for the selected first smoothing relation:

\[
\mathcal P_n(z,Q)
=\sum_{\ell\in\mathbb Z}\frac{(Q^\ell z)^{n+1}}{(Q^\ell z-1)^{2n+1}},
\qquad J_n(u)=\mathcal P_n(z,Q)z^{n-1}u\,dz.
\]

Its explicit integral node expansion proves global regularity away from the retained external mark. Summing against cleared dual rows gives a genuine current primitive \(z_\lambda\), whose state boundary has the form

\[
dz_\lambda=S_\lambda-Q^n\lambda d_n\mathbf1
-Q^nG_{n,\lambda}^++O(Q^{n+1}).
\]

The positive-weight correction and every higher term are retained. The unscaled selected two-term chain map naturally lands in the \(N=M^\#\) presentation. Its exact obstruction to landing in the physical \(M\)-presentation is \(\eta_n=(dz_\lambda/\lambda)\bmod M[[Q]]\). If this vanishes, the relative dual chain gives an actual \(\lambda\)-torsion Ward class; its vanishing is not proved. The new divided operator acts on the cleared primitive by the displayed chain lift, but its local scalar is \((n^p-n)/p\), not \(n/12\). Globally the \(Q^n\) vacuum endpoint also contributes conformal-state terms because \(\nabla\mathbf1=\omega\). Consequently the now-zero \(\alpha_p\) does not cancel the separate colored-row linking value.

## Integral cyclic collision

The [cyclic collision map](../work/cyclic-collision-complex.md) retains the complete OPE at orders three and four. Triangle positions \((0,x,y)\) and parallelogram positions \((0,x,x+y,y)\), combined with divided translation, give exact cyclic actions and maps of the full two-periodic Tate complexes. The coefficient rings invert only pairwise coordinate differences, including \(x\pm y\) in the order-four case; they do not invert three or two. The divided Euler operators retain the original diagonal weight because

\[
\binom{3h}{3}\equiv h\pmod3,
\qquad
\binom{4h}{4}\equiv h\pmod4.
\]

The [OPE differential analysis](../work/tate-ope-differential.md) gives an exact contraction after adjoining a moving origin \(t\). The elements

\[
u_3=\frac{t^2}{xy},\qquad
u_4=-\frac{t^3}{xy(x+y)}
\]

have cyclic norm one, by polynomial interpolation on their respective orbits. They give an explicit contraction for every semilinear collision module, including its homogeneous parts. This is a genuine integral cancellation using an OPE-compatible cyclic action.

It does not yet prove Lin–Pei: those homogeneous spaces have infinite rank, and evaluation at \(t=0\) is not equivariant. No finite trace with value \(n\dim V_n\) has been transported through the contraction.

The retained obstruction is explicit. If \(\mathscr M_r\) is the fixed-origin target, the quotient \(\mathscr M_r[t]/\mathscr M_r\) has Tate cohomology equal to that of \(\mathscr M_r\), shifted by one. For an invariant OPE image \(m\), the relative norm cycle \(\overline{u_rm}\) maps back to \([m]\) under the connecting map. The [finite pushforward](../work/collision-residue-pushforward.md) now replaces the polynomial origin variable by \(H^1(\mathbb P^1,\mathcal O(-D_r))\), of rank \(r-1\) over the shape ring, preserving that Tate class exactly. The output weights and shape variables still require a finite comparison over the DVR.

The [next collision calculation](../work/collision-finite-trace.md) proves a stronger order-four limitation. On every ordinary open four-point configuration, the cross ratio satisfies \(q+gq=1\), hence \(N_4q=2\). An explicit natural chain homotopy therefore kills multiplication by two on the entire semilinear Tate complex, including all nonvacuum and relative-origin terms. Any additive derived pushforward that remains in this open theory has the same limitation. An independently proved parity statement or a nonlinear quadratic refinement is not excluded.

Retaining the collision divisor repairs this particular loss of arithmetic information. On the shape line with \(\lambda=y/x\), keep \(D=(\lambda^2-1)\), with \(g\lambda=-1/\lambda\). Its finite rank-two residue module has basis

\[
\alpha=\left[\frac{d\lambda}{1-\lambda^2}\right],
\qquad
\beta=\left[\frac{\lambda\,d\lambda}{1-\lambda^2}\right],
\qquad g\alpha=-\alpha,\quad g\beta=\beta.
\]

Its degree-zero \(C_4\)-Tate group is \(R/4R\), generated by \(\beta\), and the integral total residue sends \(\beta\) to \(-1\). Thus a concrete finite target retaining the full factor four exists.

The [nondegenerate trace construction](../work/nondegenerate-collision-trace.md) now supplies its exact coefficient from actual OPE data. Let \(M\) be an available integral model and \(N=M^\vee\) its invariant-form dual. The inherited corrected full-grade Casimir is \(\kappa_n=(\dim V_n/12)\omega\in N_2\), with \(B(\kappa_n,\omega)=n\dim V_n\). Translation acts trivially on the finite coefficient quotient \(C=N_2/TN_1\), and

\[
[\bar\kappa_n\otimes\beta]
\in\widehat H^0(C_4,C\otimes_RP)
\]

evaluates to \(n\dim V_n\bmod4R\). This is an integral external product of an actual corrected local OPE residue and the boundary generator. Its identification with a global sewing class, and its vanishing, remain unproved.

The [dual-module analysis](../work/nondegenerate-trace-dual.md) obtains one trace factor, rather than a squared dimension, through canonical \(M_h\otimes N_h\) coevaluation. It also isolates the crossing issue: the opposite same-color collisions involve both the Gram matrix and its inverse. The dual is an integral module, and is closed as a vertex algebra only when \(M=N\). The weighted coevaluation lifts to two ordinary state lattices exactly when \(h(N_h/M_h)=0\). Generic nondegeneracy and the integral scalar trace do not establish this tensor condition.

The global logarithmic extension is now explicit. With \(e=d\lambda/\lambda\), its invariant generator is \(\eta=e+2\beta\), its norm image is \(2R\eta\), and restriction sends \(\eta\) to \(2\beta\). Hence a scalar boundary \(m\beta\) has an invariant integral global lift exactly when \(2\mid m\); that lift is a norm exactly when \(4\mid m\). At three, the action \(\lambda\mapsto1/(1-\lambda)\) has a corresponding fixed-point divisor \(\lambda^2-\lambda+1=0\): an invariant logarithmic lift of its primitive residue exists exactly when \(3\mid m\), and can then be chosen to be a norm. This latter divisor lies inside the open configuration, rather than at an OPE collision.

The [global collision continuation](../work/global-collision-descent.md) supplies two actual global comparisons. First, an explicitly defined integral two-point regular-current Ward quotient with the canonical dual has balance-zero part exactly \(R\). Canonical coevaluation maps to \(d_n\) and its energy-weighted version to \(nd_n\); possible positive-weight torsion does not affect this normalization. Second, both boundary generators are genuine [graph–diagonal Lefschetz kernels](../work/lefschetz-boundary-kernel.md), whose residue is the vacuum trace \(1\). Their primitive Tate classes are nonzero. Thus the kernel's geometric origin is established, but equivariant rank-one blocks do not force the required extension or norm.

The missing insertion map is also explicit. For \(a\in M_n\) and \(\phi\in M_n^*\) with \(\phi(a)=1\), the single Ward relation \(a\otimes\phi-\mathbf1\otimes\varepsilon\) is zero in the two-point quotient. Applying \(L_0P_n\) to the first factor sends it to \(n\) times the free vacuum class. Consequently that critical energy operator does not induce an endomorphism of the vacuum line. Adding higher chain terms cannot fix a chain map whose degree-zero operator is kept unchanged. An actual smoothing or derived insertion must replace this operation while retaining the selected trace.

The [smoothing kernel construction](../work/smoothing-kernel-descent.md) supplies invariant total logarithmic lifts. An explicit threefold plumbing germ, after an integral shape-unit change, has \(gq=(\lambda-1)q\); then \(\Omega_3=\beta_3+d\log q\) is invariant. An explicit fourfold germ has \(gq=\lambda q\), including \(g^2q=-q\); then \(\Omega_4=\beta_4-d\log q\) is invariant. Their horizontal principal parts remain primitive.

The [global plumbing comparison](../work/global-plumbing-comparison.md) now realizes both characters by blowing up explicit cyclic deformation planes of the actual \(K_4\) stable curve. The fourfold character belongs to its tautological radial line. It cannot occur on the original four-point collision normal, where the double rotation acts as \(+1\) under every unit change of smoothing coordinate. The selected shape divisor in the new family is a fixed-direction divisor, not an additional physical node.

The active-cycle normalization has Tate parameter exactly \(Q=\prod_i t_i=u_r(\lambda)q^r\), with \(u_3=-\lambda(\lambda-1)\) and \(u_4=\lambda^2\). This follows from its explicit affine annular monodromy; the positions of the retained spoke or diagonal marks are also determined. Consequently its ordinary radial Euler derivative multiplies grade \(h\) by \(rh\). The integral scalar operator \(\binom{D_q}{r}\) instead gives \(\binom{rh}{r}\equiv h\pmod r\), retaining the critical residue for \(r=3,4\).

The [finite global transport](../work/cyclic-global-transport.md), with its [marked-coordinate calculation](../work/marked-radial-connection.md), now realizes this selected derivative on the actual semistable marked-family Ward quotient. The arithmetic lemma \(\binom{j+p^aX}{k}\in\mathbb Z_{(p)}[X]\) for \(k<p^{a+1}\) makes the ramified genus transport integral through the required order. A separate exact translation-and-scaling operator moves every retained mark. Their connections commute, so their composition is the finite jet of the actual radial connection, including its necessary translation terms. Its selected vacuum scalar is precisely \(\binom{rn}{r}d_n\).

There is also an integral global-current proof that every positive divided coefficient of a simultaneous multiplicative translation vanishes on a tensor with one active vacuum-module state and vacuum at the other retained marks. Changing the distinguished Tate identity changes the genus connection by an actual integral global Ward current. The ramified polynomial transport and the divided-current identity therefore prove cyclic invariance of the selected vacuum-source output, including its mark motion and deck resets. General colored-input cyclic equivariance and the primitive norm comparison are stronger statements and are not inferred from this sector calculation.

This removes the obstruction to invariant extension in the enlarged total space, but moves the remaining arithmetic into its smoothing residue. Direct finite norm calculations give \([\Omega_3]\) exact order three and \([\Omega_4]\) exact order four. The residue at \(q=0\) is respectively \(1\) and \(-1\), and sends every norm to a multiple of the group order. Applying the corrected insertion above gives \(nd_n[\Omega_i]\). Its norm cancellation still requires precisely the desired prime divisibility. Thus the earlier horizontal extension criterion is not a universal obstruction once the smoothing direction is retained; the new invariant lift has a separately identified norm obstruction.

The [translation Cartier quotient](../work/translation-cartier.md) supplies another actual operation in characteristic \(p\): \(\ker T/T^{p-1}V\) is a vertex algebra after reindexing its modes by \(m\mapsto p(m+1)-1\). At two, singular OPE terms correct the naive normal square; for example \(\omega_{-1}\omega+D^{(2)}\omega\) is translation-closed. This retains information erased by a commutative \(C_2\)-quotient, but supplies neither a critical-rank identification nor the required vanishing.

The [actual origin comparison](../work/global-norm-comparison.md), with its [Ward implementation](../work/origin-ward-transport.md), now transports the moving-origin scalar construction to an additional point \(a\) of the retained Tate curve. Put \(Z_i=Z(a/p_i,Q)\). The cyclic list

\[
f_i=Z_{i+1}-Z_i\ (i<r),\qquad
f_r=Z_1+1-Z_r
\]

consists of integral elliptic functions with simple retained-mark poles and \(N_rf_1=\sum_i f_i=1\). They remain regular at every node and across the fixed shape divisor. The [finite polynomial origin model](../work/origin-boundary-extension.md) alone has dyadic norm cokernel \(R/2R\); these additional elliptic functions supply the missing trace-one element outside it.

Actual vacuum insertion carries \(f_1m\) into the marked Ward presentation after the selected jet \(m\) has been formed. Proper origin forgetting is governed by the explicit sequence

\[
0\longrightarrow A\longrightarrow A[C_r]
\xrightarrow{g-1}A[C_r]\longrightarrow H^1(C,\mathcal O_C)
\longrightarrow0.
\]

The principal part of \(f_1m\) is \((\eta_2-\eta_1)m\); its two-step connecting image is \(\pm m\). Critical extraction therefore returns \(\pm\binom{rn}{r}d_n\equiv\pm nd_n\pmod r\), retaining the full modulus four. Finite Hasse pole enlargements add contractible principal-part rows and preserve this genus-one term. Thus the actual norm comparison is now constructed, but a further integral Ward or derived sewing differential is needed to cancel its image.

## Quadratic four-leg refinement

The [quadratic construction](../work/quadratic-tate-refinement.md) supplies additional structure beyond the additive open Tate theory. For \(D=\operatorname{rank}M_n\), the endomorphism module \(E=\operatorname{End}_R(M_n)\) has its canonical perfect trace pairing regardless of whether the VOA pairing is perfect. The function

\[
q_n([X])=\frac n4\operatorname{Tr}(X^2)\pmod R,
\qquad [X]\in E/2E,
\]

is independent of lifts and basis, with polarization \(n\operatorname{Tr}(XY)/2\), and \(q_n([I])=nD/4\). A genuinely alternating four-leg carrier is induced from the swap action of \(C_2\) on \(E\otimes E\). Its \(C_4\)-Tate diagonal is canonically the endomorphism module of the Frobenius-twisted reduction of \(M_n\); the canonical coevaluations select its identity. The trace-square quadratic refinement therefore recovers the full quarter-phase on this finite class. The Euler factor weights the quadratic form: multiplying the Tate class first would instead give \(n^2D/4\), losing the needed value at even parameters. Naively dividing an invariant bilinear form on the original carrier fails on norms, so this correction is substantive.

Over \(\mathbb Z_2\), the trace quadratic form decomposes into \(D\) rank-one forms and hyperbolic off-diagonal pairs. The Gauss phase of \(2n\) copies is exactly \(\exp(2\pi i nD/4)\). Requiring the single form itself to be metabolic would impose a false stronger condition. Over the general supplied DVR, the intrinsic value in its fraction field modulo the ring is retained without assuming an unramified scalar-trace normalization. What is still missing is quadratic descent through the actual OPE sewing relations and a holomorphic reason for the distinguished value to vanish.

The [open refinement](../work/open-quadratic-trace.md) also gives a canonical version on the horizontal endomorphism target over the shape ring. If \(A=S^{C_4}\), its norm image is \(2A\), and \(n\operatorname{Tr}(X^2)/4\bmod A\) is a well-defined quadratic function on its Tate group. Constants \(R/4R\hookrightarrow A/4A\) inject, so the identity retains the exact divisibility obstruction without selecting a scalar functional on shapes. Such a functional is additional data for general nonconstant classes. The shape module is not finite over \(R\), and no map identifying an actual full OPE class with its marked identity has yet been constructed.

The [actual quadratic OPE comparison](../work/quadratic-ope-descent.md) now pulls this form back through the critical higher-Zhu action:

\[
Q_n([a])=\frac n4\operatorname{Tr}(o_n(a)^2)
=\frac n4t_n(a*_n a).
\]

It is well-defined on the enlarged presentation modulo two, even without its abstract associativity, because the physical zero modes satisfy the product identity. Its vacuum maps to the raw identity. Ordinary Zhu holomorphy does not kill this higher-grade action. For a boundary whose operator image is \(C\), the full defect is \(n\operatorname{Tr}(C^2)/4+n\operatorname{Tr}(XC)/2\). On the full matrix algebra, the quadratic form descends through the additive commutator quotient exactly when \(n\) is even. For odd \(n\), that quotient loses the \(D\equiv2\pmod4\) value. This full-matrix statement is not silently imposed on the smaller integral OPE image order.

There is a richer cyclic target available on the same actual operator image. The length-two Witt characteristic class \(\chi_2(X)=(\operatorname{Tr}X,-c_2(X))\bmod2\) maps to \(\operatorname{Tr}(X^2)\bmod4\) under the canonical map \((a,b)\mapsto\widetilde a^2+2\widetilde b\). It retains the second coordinate \(-\binom D2\) of the identity, recovering \(D\bmod4\), and respects direct sums and \(AB\leftrightarrow BA\). These formulas hold for the supplied ramified DVRs as well. This supplies a concrete characteristic class preserving the missing information, but no OPE relation forcing its selected value to vanish.

The [characteristic OPE relation](../work/characteristic-ope-relation.md) makes its change of cut explicit. For an actual state \(\sum_iS_N(u_i,v_i)\), write its critical operator as \(UF\), with \(F(w)=(B(v_i,w))_i\). Then \(\det(1-zUF)=\det(1-zFU)\) integrally. The reversed matrix is the matrix of vacuum contractions, and its second characteristic coefficient retains all terms \(B(v_i,u_j)B(v_j,u_i)\). A single energy insertion has the exact defect \(N\operatorname{Tr}((FU)^2)\); moving to vacuum does not erase it.

When the pairing-value ideal is \(R\), this relation has an actual relative endomorphism \(K\)-theory lift in the full state order. A rank-one idempotent makes \(T_N\) a stratifying ideal in \(B_N\), with a split perfect-category sequence whose quotient is \(B_N/T_N\). Right multiplication provides the compatible endomorphisms; an arbitrary physical operator is not assumed to be a module endomorphism. The raw identity triangle has critical Morita image of rank \(d_N\) and characteristic series \((1-z)^{-d_N}\). The remaining map to \(B_{N-1}\) has exactly the torsion kernel identified above. Ordinary patching boundaries and the perfect-complex characteristic of this torsion do not cancel the critical carry. The unit-ideal premise is conditional, and the energy factor still acts externally on the raw identity class.

A translation-invariant half-adjoint map \(w\mapsto(o_n(w)+o_n(w)^\dagger)/2\) gives a different comparison on weight two. Its integral-operator, quarter-value, and mod-two descent obstructions are calculated separately. It cannot also kill the divided Zhu relation \(T^{(2)}\omega-3\omega\) while retaining the conformal identity image. The sign twist of the four-input coefficient degree is removable by an explicit quadratic Tate isometry; nevertheless reflection forces the identical-input diagonal OPE to have only odd shape powers, so it cannot represent the constant identity class by this map. Alternating dual labels and coherent coordinate homotopies remain possible. Their comparison must retain the discriminant and Frobenius base change; canonical evaluation duality does not supply a self-dual sewing lattice.

## Three-primary comparison

At three, the [actual quasiprimary projection](../work/primary-sewing-relation.md) \(p(w)=w-\tfrac12TL_1w\) is integral on weight two. Its cubic trace differs from \(\operatorname{Tr}(o_n(w)^3)\) by a multiple of three. Hence it defines an additive Frobenius-semilinear phase on \(M_2/(TM_1+3M_2)\), with

\[
\theta(\omega)=\frac13\operatorname{Tr}(o_n(p(\omega))^3)
=\frac{n^3d_n}{3}
=\frac{nd_n}{3}\pmod R.
\]

The actual crossed three-cycle contractions occur with coefficient three, so they vanish in this phase only after the OPE calculation. No division by \(n\) is needed. A relation annihilating this phase is still missing.

The same note identifies an infinitesimal geometric detector. The outgoing coordinate action of a three-cycle has linear coefficient \(\lambda-1\). On its doubled fixed divisor in characteristic three, write \(\lambda=-1+z\), \(z^2=0\). The base action is the identity, whereas the relative grade-\(n\) determinant line has action

\[
1+nd_nz,\qquad d\log\det(g)=nd_n\,dz.
\]

Its equivariant nonvanishing trivialization would give exactly the desired congruence. Reduction to the single point loses this obstruction, and canonical coevaluation cancels the characters of two dual lines rather than trivializing the selected one.

Holomorphicity does supply a further actual OPE restriction. The dual trace Casimir \((d_n/12)\omega\) and its opposite field imply \(r d_n B(M_r,M_r)\subseteq12R\). If \(3\nmid d_n\), every Virasoro image lies in the mod-three pairing radical. Its nonzero radical quotient then has only weights divisible by three and fields in \(z^3\); after regrading it is a genuine graded vertex algebra. The characteristic-three coordinate decomposition locates the remaining critical dimensions in explicit restricted-\(\mathfrak{sl}_2\) subquotients. Generic holomorphicity has not been shown to cancel them.

The [radical continuation](../work/primary-radical-filtration.md) now supplies the previously missing conformal vector under the hypothetical failure \(3\nmid nd_n\). On the residue-field radical quotient, the actual integral state \(u=L_{-2}^3\mathbf1/3\) gives \(\nu=-[u]\) after dividing the grading by three. Its modes satisfy \(L'_{-1}=T^{(3)}\), \(L'_0\) equal to the new grading, \(L'_1=L_1^{(3)}\), and the Virasoro bracket with central-charge parameter \(8n\) in the residue field. The original form descends to a normalized nondegenerate invariant form, with \(B(\nu,\nu)=n\). This is a genuine conformal residue algebra. Neither its cofiniteness nor its holomorphicity follows from the generic VOA.

The same note gives exact OPE identities between the pairing layers \(G_s\). Their critical ranks sum to \(d_n\), while their canonical trace Casimirs satisfy \(\sum_s c_s=\bar\kappa_n\) in the dual weight-two space. Higher tails cancel to lower pairing depth. However, the conformal line splits integrally and has exact depth \(e=v_\pi(3)\); every layer of rank \(d_s\) retains conformal contribution \((d_s/12)\omega\) at that depth. Thus vanishing of a leading-layer Casimir does not imply divisibility of its rank. The new conformal residue algebra also has zero old critical grade when \(3\nmid n\), so it cannot replace the layers carrying that rank.

The universal threefold permutation orbifold gives no additional congruence here. Its integral-weight lift is already trivial on the critical space; the ground-fixing lift retains determinant \(\zeta^{nd_n}\). Transposition and contragredience pair opposite characters and do not trivialize one sector's determinant.

## Model choice and finite relation

The [new model construction](../work/frobenius-holomorphic-descent.md) shows why existence of that conformal residue algebra cannot itself contradict generic strong rationality. Let \(Z\subseteq M\) be the vertex and full-coordinate closure of the vacuum. For every \(s\ge1\),

\[
M[s]=Z+3^sM
\]

is an admissible integral coordinate model of the same generic VOA. Its nondegenerate residue quotient is canonically that of \(Z\). At three, mode closure forces \(Z_2=R\omega\), including over ramified DVRs, so \(\omega/3\in M[s]^\#\). Every ordinary Virasoro mode consequently vanishes in the residue quotient independently of \(d_n\). For \(3\nmid n\), the charge-\(8n\) conformal residue algebra therefore occurs for every target after this model choice. The nonvacuum information remains in the discarded radical and its extensions.

There is a finite sufficient alternative. For any selected model, let \(C^{(-2)}(M)\) be the span of the literal products \(a_{-2}b\), and let

\[
D_9:\bigoplus_{r=1}^{8}M_r\otimes_RM_{8-r}\longrightarrow M_9,
\qquad a\otimes b\longmapsto a_{-2}b.
\]

If an admissible model satisfies \(T^{(3)}(L_{-2}^3\mathbf1/3)\in\operatorname{im}D_9\), then \(3\mid nd_n\). Under the contrary hypothesis, that state generates a split \(R/3R\) in the cokernel; further divided translates give such summands in every degree \(27t+9\). The constructed models \(M[s]\) exhibit the same obstruction independently of \(d_n\), so this condition requires a controlled choice of model. The modular \(C_2\) span using all modes \(a_{-j}b\), \(j\ge2\), is larger and already contains the obstructing state; its cofiniteness would not prove this particular relation.

The full genus-zero central coordinate scalar has a coherent integral cubic root, \(\mu_{24n}=(\mu_{8n})^3\), by the accepted vacuum calibration. Thus its first jet on the doubled ternary fixed divisor is zero and cannot cancel \(1+nd_nz\). Single current insertions do extend the established high-depth Casimir cancellation, but a specified finite residual map on the remaining critical mode order is still uncomputed.

The [dyadic continuation](../work/dyadic-radical-descent.md) gives a second structural degeneration. If \(d_n\) is odd, the Casimir implies \(L_mM\subseteq M\cap4M^\#\). The coordinate state \((L_{-2}^2-L_{-4})\mathbf1/2\) also vanishes in the nondegenerate residue quotient. Its first mode forces \(T^{(2)}=0\); together with the Hasse identities this restricts the quotient to old weights divisible by four and fields in \(z^4\). Dividing the grading by four gives a Hasse-Möbius vertex algebra with nondegenerate form. No conformal vector is asserted for this deflation.

The actual weight-eight coordinate coefficient

\[
v_4=\left(\frac{L_{-2}^4}{24}
-\frac{L_{-4}L_{-2}^2}{4}
+\frac{L_{-4}^2}{8}-\frac{L_{-8}}4\right)\mathbf1
\]

is integral and has norm \(3n(4n+1)(6n+7)(12n+1)\equiv n\pmod2\). Its positive divided adjoints vanish in the quotient. For odd \(n\), the states \(a_t=T^{(16t)}v_4\), with positive odd \(t\), therefore have unit norms and nonzero classes in \(M/C^{(-2)}(M)\), with

\[
16R\subseteq\operatorname{Ann}_R[a_t]\subseteq4R.
\]

Each corresponding grade surjects onto \(R/4R\), but no splitting or exact annihilator is claimed. This rules out a finite fixed-mode quotient under odd \(n,d_n\). No such finiteness follows from the generic hypotheses; even a parity conclusion for odd \(n\) would leave the case \(d_n\equiv2\pmod4\). The even-\(n\) dyadic case also remains unresolved.

## Corrected torsion-vacuum comparison

The [fractional-leg construction](../work/fractional-leg-descent.md) removes the midpoint premise from the selected chain itself. Under only \(\nu A_n\subseteq U_n\), put

\[
C_\nu=L\cap\nu^{-1}U,\qquad
\mathcal Q_\nu=U/C_\nu,\qquad
\mathcal E_\nu=(\nu A+L)/A.
\]

These are actual coordinate-stable \(A\)-modules, and the invariant form gives perfect finite linking pairings in every grade. The correction \(L_n/C_{\nu,n}\) is dual to the image of \(\delta_\nu:A_n\to U_n/L_n\), \(p\mapsto\nu p+L_n\). The lattice \(C_{\nu,n}\) is the largest row enlargement within \(L_n\) that preserves the original fractional cochain. The canonical tensor \(\sum_i p_i\otimes(p^i+C_{\nu,n})\) therefore carries the same linking as the original-row class.

An actual product presentation records all the correction relations. It uses free sums of \(L_a\otimes L_b\) mapping by the original modes to \(U_n\); its full preimage of \(L_n\) supplies the relation module. Pairing two lifted presentations gives two cubic terms and the quartic term \(B(u_mv,x_ry)\bmod S\). Their changes cancel on every relation. Thus the original selected value is recovered from actual OPE coefficients without assuming that the fractional third leg lands in \(L_n/A_n\). The quartic term cannot generally be discarded.

The [torsion-vacuum Ward construction](../work/torsion-vacuum-ward.md) sends this tensor to an actual global current chain. Its full selected boundary, modulo \(Q^{n+1}\), is

\[
\eta_\nu=\overline{\widetilde S_n}
-Q^n\left(d_n[\mathbf1]+\overline{\widetilde G_n^+}\right),
\]

with state weights at most \(4n\). The vacuum output is \(-d_n[\mathbf1]\in S/dS\), where \(d\) is the denominator of \(\nu\); pairing with \(v_\nu=\nu\mathbf1+A\) gives exactly \(-\nu d_n\bmod S\). The actual adjoint-current coefficient is

\[
[Q^n]\rho(J_n(p))^\dagger v_\nu
=\nu(-1)^{n-1}e^{-T}e^{-L_1}p.
\]

Only finitely many of these divided-coordinate terms pair with the selected carrier. Under the stronger midpoint premise, the appropriate ideal-current action gives a genuine invariants connecting class and an exact finite criterion for extending the vacuum functional across the Ward boundary. Even if an invariant lift \(v_\nu-h(Q)\) exists, it leaves the explicit nonvacuum relation

\[
B(\overline{\widetilde S_n},h_n)
-B(\overline{\widetilde G_n^+},h_0)
=-\nu d_n\pmod S.
\]

Thus invariance alone does not annihilate the selected value. The midpoint-only sequence cannot be used unchanged under the weaker premise.

The [original-row invariant construction](../work/original-row-invariant.md) supplies the required replacement. Put \(I=A\cap\nu^{-1}U\), \(D=A\cap\nu^{-1}L\), and

\[
H_I=(\nu I+L)/A=((\nu A+L)\cap U)/A.
\]

The actual sequence \(0\to H_I\to\mathcal E_\nu\to A/I\to0\) is linking-dual to \(0\to A/I\to\mathcal Q_\nu\to\mathcal Q_\nu/(A/I)\to0\). Its added correction over \(L/A\) is \(I/D\), uniformly killed by the denominator of \(\nu\). Currents labelled in \(I\) annihilate the quotient. Under the original premise \(A_n\subseteq I_n\), all selected currents therefore define a genuine invariants connecting class \(\beta_I\) with coefficients in \(H_I\). Moreover \((A/I)_n=0\), so the finite selected complexes have the same degree-one carrier and an exact connecting criterion: the vacuum functional must annihilate the intersection of the vacuum-generated submodule with the actual boundary image. The displayed nonvacuum equation remains, now with \(h_r\in H_I\). The criterion is not a universal vanishing assertion: the ordinary dyadic obstruction below now makes the full class nonzero in the odd-weight conformal-line branch. The smaller critical selected pairing remains separate.

There is also a sharp scalar extension criterion. If \(\Delta_n\) generates \(\operatorname{Ann}(U_n/L_n)\), the original linking trace extends to the midpoint order after an integral coboundary correction exactly when \(\Delta_n\nu d_n\in S\). Extension to the full dual order would require \(\nu d_n\in S\) itself. This describes the remaining relation; it does not supply the desired vanishing.

The [normalized trace construction](../work/normalized-trace-descent.md) supplies a canonical generic solution of the adjoint Ward equation. Define \(B(a,t_r)=\operatorname{Tr}_{V_r}o(a)\), let \(f(Q)=\sum_r d_rQ^r\), and put \(\psi=t/f\). Actual integral mode action gives \(\psi\in\widehat U[[Q]]\), with vacuum component one. The invariant \(\nu\psi+A\) belongs to the larger actual module \(\nu U/A\). Its obstruction to landing in \(\mathcal E_\nu\) is exactly

\[
\xi_\nu=\psi\bmod(A+\nu^{-1}L).
\]

On the branch \(V_2=F\omega\), for \(\nu=n/12\) and \(n\) a unit at the relevant prime, its weight-two component is \((D\log f)\omega/(12n)\bmod S\omega\). Since \(V_1=0\) and \(d_2=1\), the coefficient of \(Q^2\) is \(\omega/(6n)\bmod S\omega\), with exact annihilator \(3S\) above three and \(2S\) above two for odd \(n\). Any scalar renormalization preserving the torsion-vacuum value changes this coefficient by a unit, so cannot remove it. The accepted conformal-line target makes the three-primary obstruction an actual failure of the proposed universal descent premise. It does not exclude corrections intrinsic to the torsion module. Even when the canonical correction descends, its nonvacuum pairing is exactly \(-\nu d_n\), not an established zero.

The [first stress-current restriction](../work/torsion-stress-restriction.md) now gives an explicit intrinsic correction. For \(J_2(\omega)\) on \(\omega/(12n)\), modulo \(Q^3\), the boundary is \(S_2-Q^2G_2\), with \(S_2\) in weights four through eight and \(G_2=\mathbf1+(2\omega-T\omega)/(12n)\). The constant sewing correction \(h=\nu\omega\in H_I\) pairs to zero with \(S_2\) and to \(2\nu\) with \(G_2\), so this finite connecting class is killed by two. Above three, \(h/2\) solves the entire restriction. Thus the canonical trace obstruction does not force even this low-current connecting class to be nonzero. Above two this restriction only gives a two-torsion bound; the later weight-four calculation excludes the full ordinary quarter-invariant on the odd-weight conformal-line branch. Simultaneous three-primary invariance and the smaller selected critical correction remain open.

The [simultaneous Virasoro system](../work/virasoro-torsion-correction.md) makes that remaining compatibility explicit above three. Its nodal generators are \(L_0+L_1\) and \(L_{k+1}+k(-1)^kL_2+(k-1)(-1)^kL_1\), \(k\ge2\); the Tate basis \(1,x^a,x^ay\) supplies an all-pole, all-sewing-order recursion. The isolated correction fails these additional equations. An apparent restricted-center incompatibility in the ordinary PBW vacuum module disappears in the accepted coordinate hull, which already contains \(L_{-2}^3/6\) and the corresponding full restricted relations modulo three. A proposed auxiliary Verma trace instead fails the required lattice descent at sewing degree one. These calculations leave the actual simultaneous correction problem open, with neither a valid finite obstruction nor an existence theorem.

The [Frobenius conformal quotient](../work/saturated-virasoro-invariant.md) now identifies what survives in that saturated system. On the conformal-line branch above three, \(I/3A\) is exactly the pairing radical of \(A/3A\). The quotient \(N=A/I\) has ordinary Virasoro and translation action zero, weights in \(3\mathbb Z\), and field powers in \(z^3\). Reindexing by \(t=z^3\) gives an actual vertex algebra. Its full positive and negative coordinate actions descend through relative Frobenius; the calibrated central scalar obeys \(\mu_{24n}=\mu_{8n}^3\).

Consequently the state

\[
w=L_{-2}^3\mathbf1/6,\qquad
B(w,w)=32n(3n+1)(3n+2)\equiv n\pmod3
\]

survives and is the reindexed conformal vector of central charge \(8n\). Descended field covariance identifies \(w_{3j+5}=D_j\) on every state, where \(D_j\) are the new Virasoro generators; the result is stronger than a self-OPE calculation. No rationality, holomorphy, freeness, or characteristic-zero lift of this quotient is inferred. Its nontrivial conformal structure still does not give an invariant section of \(A/3A\to A/I\), and the larger \(H_I\)-valued lifting problem remains.

The same actual state gives a [sharp auxiliary-block test](../work/heisenberg-frobenius-obstruction.md). The rank-\(24n\) Heisenberg trace passes the first ordinary stress weights, but its divided cubic expectation satisfies \(F_H(w)\equiv2nS_1^3\pmod3\). The coefficient of \(Q^3\) in \(\nu F_H(w)\) has exact denominator three. Its proposed correction therefore fails to belong even to \(U/A\), including after every scalar renormalization preserving the torsion vacuum. This excludes that characteristic-zero block, not intrinsic torsion corrections.

The [successor Ward calculation](../work/frobenius-ward-lift.md) identifies the full canonical divided operator, beyond its nodal value:

\[
C_3\big|_{N[[Q^3]]}=\nabla_{\widetilde N,\mathrm{Tate}},
\qquad q'=Q^3.
\]

Full field covariance reduces the possible discrepancy to a scalar, and an integral divisor-sum calculation proves that scalar zero. Global Cartier transport identifies actual outgoing-current actions, with residue normalization \(\mathsf C(dz/z)=dz'/z'\), also over the possibly nonreduced coefficient ring and without grade freeness. This is an operator comparison; it does not identify every raw current presentation or supply an invariant section.

Two stronger lifting requirements are now excluded. A local Virasoro-equivariant lift of the prescribed quotient vacuum retains the weight-two obstruction \(\nu\omega\). A lift horizontal for the canonical successor connection retains

\[
[q'^2](\nabla'^\vee\mathbf1)_{\mathrm{wt}\,2}=2\bar w,
\qquad B(2\bar w,\bar w)=2n\ne0.
\]

The full \(H_I\)-valued correction cannot change this quotient obstruction. Ordinary invariance under global Ward currents is weaker and remains open; this calculation does not prove its connecting class \(\beta_I\) nonzero. A possible global invariant must be allowed a nonzero successor derivative.

The [formal translation argument](../work/global-translation-normalization.md) now constrains that weaker problem itself. The diagonalizable group scheme \(\mu_{3^r}\) acts through

\[
U_\lambda=\lambda^{L_0}\sum_{j\ge0}(\lambda-1)^jL_1^{(j)}
\]

and normalizes the full global \(I\)-current system. Its exact character-zero projector uses no division by three. It fixes the torsion vacuum and kills every correction with finite positive conformal support below \(3^r\). If all of \(h_0,h_1,h_2\) had finite support, averaging would make the uncorrected vacuum invariant modulo \(Q^3\), contradicting the nonzero stress coefficient \(-\nu\omega\). Thus every ordinary global invariant must have unbounded conformal support in at least one of its first three sewing coefficients, even with the full \(H_I\) allowed. Completed corrections evade this finite-support argument through a higher-weight tail; the following theorem constructs translation-invariant tails, while their full Ward compatibility remains open.

The [completed translation theorem](../work/completed-translation-invariant.md) now resolves the tail problem for this normalization. Linear compactness allows any global Ward solution, if one exists, to be chosen invariant under all translation distributions. Such positive-weight corrections are exactly the inverse limit of \(H_{I,3^r}\) with transitions

\[
\phi_{s,r}=c(3^s,3^r)^{-1}L_1^{(3^s-3^r)},\qquad
c(m,b)=(-1)^{m-b}\binom{m-1}{b-1}.
\]

Every displayed normalizing coefficient is a unit above three. Finite pairings identify dually with a direct limit of actual divided-translation maps; they vanish on all translation invariants exactly when the transported class eventually vanishes. These invariant tails actually exist. For \(P=3^r\), \(m=(P-1)/2\), the integral negative-flow state \(x_P=T(L_{-2}^m\mathbf1/m!)\in I_P\) satisfies

\[
L_1^{(P-2)}x_P=2^{m-1}(m+1)^2\omega,
\]

with unit coefficient. Consequently translation-invariant corrections already surject onto the entire conformal line \(H_{I,2}\). Dually, \(\omega/(12n)\) survives the direct limit with exact annihilator \(3R\), and the actual first-stress endpoint attains the full order-three pairing. Translation normalization therefore does not provide the selected cancellation. The remaining task is the full global Ward system inside this explicit inverse limit, together with its transported critical endpoints.

The [full translation-relation calculation](../work/global-ward-translation-relation.md) now gives an exact finite-certificate formulation of the three-primary Ward problem. At a fixed sewing cutoff, send each finite actual current/input chain to its complete positive endpoint in the divided-translation direct limit \(D(W_\nu)\), and let \(\gamma\) be its prescribed vacuum linking value. A completed Ward lift exists exactly when

\[
\gamma|_{\ker d_{\mathrm{tr}}}=0.
\]

Injectivity of \(F/R\) proves sufficiency, and the completed translation theorem proves necessity. Failure is witnessed by one finite actual chain whose positive endpoint becomes zero at some finite grade \(3^r\), while its vacuum value remains nonzero. This is an exact test for completed solvability, not a conformal-support truncation. Individual currents need not act on the direct limit; the construction transports the full current/input relation map.

The first stress equation has also been reduced by actual elliptic identities and the third divided translation. Its sewing-degree-two relation retains \(\langle C,h_2\rangle-4\langle\omega/(12n),h_0\rangle=-\nu\), with \(C\) an explicit finite global-current output. The inhomogeneous \(h_2\)-term cannot be discarded using a homogeneous nodal equation for \(h_0\). A weight-four derivative-stress test has nonintegral vacuum value, but its nonvacuum endpoint is the surviving class \(40[\omega/3]\). It is therefore not a certificate. Full three-primary Ward solvability and the critical endpoint cancellation remain unresolved.

The [stress-tail construction](../work/ternary-stress-tail-repair.md) now solves the first selected stress relation while imposing every formal translation distribution. For \(K=\nu I/A\), actual negative-flow states at all grades \(3^r\) detect the constant endpoint \(S_2\) with exact order three in the dual direct limit. Linking duality supplies \(k_2\in\widehat K\) with \(\langle S_2,k_2\rangle=-\nu\), and

\[
h(Q)=Q^2k_2\pmod{Q^3}
\]

solves that current/input relation with \(h_0=h_1=0\). The correction necessarily has infinite conformal support. An analogous construction repairs the selected \(T\omega\) relation through sewing degree three. Exact Cartier recurrences, derived from finite stress-kernel jets, prove persistence at every sufficiently large tower stage rather than extrapolating sampled grades. They also rule out the single derivative and divided-square certificate candidates: the former retains its constant endpoint despite a zero smoothing endpoint, and the latter retains a nonzero smoothing endpoint. Simultaneous compatibility with every current and input is still unproved.

The [nodal normalizer calculation](../work/ternary-nodal-normalizer.md) proves the actual integral relation \(X^3-X=3Z\) on nodal Ward coinvariants, with \(Z\) the nodal specialization of the divided Tate operator. Its primal vacuum output retains twice the successor conformal vector, whereas its adjoint kills the torsion vacuum at the node. Ordinary Ward invariance supplies no extra equation \(Z^\dagger s=0\). Thus the restricted relation does not turn these completed repairs into a full solution or a new inconsistency.

## Nonvacuum origin and node defect

The [origin sewing comparison](../work/origin-nonvacuum-sewing.md), with its [current differential](../work/origin-current-differential.md) and [relative chain](../work/origin-relative-chain.md), connects these modules to the proper-origin obstruction. Set \(I_\nu=A\cap\nu^{-1}U\). The vacuum-generated submodule of \(\mathcal Q_\nu\) is \(V_\nu=A/I_\nu\), and currents labelled in \(I_\nu\) annihilate it. Vacuum projection of their action on \(\mathcal Q_\nu/V_\nu\) is consequently a well-defined relative current cochain. Its value on the selected periodized chain is \(-Q^nd_n\), while the nonvacuum closure term remains. A residue chain map sends the old proper-origin \(H^1(\mathcal O_C)\) endpoint to a degree-zero state with coefficient one.

On the smooth-origin open, integral interpolation of the actual adjoint annihilator jets gives a current boundary \(B(w,p)[\mathbf1]\). Summing canonical dual pairs produces \(d_n[\mathbf1]\). This uses \(V_\nu\)-vacua at the retained marks, so all other ideal-current actions vanish. At a collision, however, this vacuum propagation would require the quotient \(\mathcal Q_\nu/(I_\nu\cdot\mathcal Q_\nu)\), which deletes the very torsion vacuum being evaluated. The explicit ordinary dual Cauchy current retains both endpoints before this quotient.

The proper-node defect is finite and has an exact arithmetic evaluation. Stabilization introduces a rational bubble containing the origin and two nodes, with no old retained mark. The old pole line bundle has degree zero on this component. For a label of weight \(h\) acting on a weight-\(n\) row, the missing annihilator jet lies in

\[
\mathcal K_{n,h}
=\frac{S[v]/v^{n+h}}{S(1+v)^{h-1}}.
\]

The required class \(v^{n+h-1}\) has unit highest coefficient. Vacuum projection of the actual residue \(\operatorname{Res} f(v)Y(a,v)w\,dv\) factors through this quotient. The signed adjoint sum and canonical coevaluation send the defect to \(d_n[\mathbf1]\), then to \(\nu d_n\bmod S\). Increasing the old pole bound does not change the bubble restriction.

The [two-smoothing continuation](../work/bubble-current-descent.md), with its [local algebra](../work/node-jet-algebra.md), extends this defect over \(B=S[[a,b]]\). Put \(D=n+h-1\). The old node \(XY=ab\) maps to the origin jets by \(X=a(1+v)\), \(Y=b/(1+v)\). Up to the invertible current frame, its cokernel is

\[
Q_D=\frac{B[v]/v^{D+1}}{\langle1,a^j(1+v)^j,b^j(1+v)^{-j}:j\ge1\rangle_B}.
\]

It is finite free of rank \(\binom{D+2}{3}\) over \(S\), and both the full module and its selected highest jet have exact annihilator \((a,b)^D\). An explicit length-two free resolution shows that, modulo the denominator \(d\) of \(\nu\), its scalar dual into \(B/dB\) is zero in degrees zero and one and is \(\operatorname{Hom}_{S/d}(Q_D/d,S/d)\) in degree two. The functional selecting the closed-node highest jet has value one and a normalized double-residue representative. Actual coevaluation still sends it to \(\nu d_n\).

An integral polynomial bubble current now provides the corresponding two-node field relation. Its two terms are typed maps from the vertex order \(A\) into its dual \(U\), and their signed sum is \(d_n\) times the inclusion. On vacuum input, one node term vanishes and the other retains \(d_n[\mathbf1]\). Thus the missing comparison is a derived sewing map controlling this nonvacuum endpoint and its degree-two scalar dual; the coefficient resolution and field identity alone do not cancel it.

The [derived node map](../work/derived-node-comparison.md) now takes the finite jet presentation through degree one into an actual regular-current Chevalley complex. Tensoring it with the two-smoothing Čech complex gives a strict bicomplex map. The obstruction to its degree-two extension is represented by the explicit regular current cycles

\[
\tau_s=[P_\alpha(a^{D-s}b^{s+1}x^{h-s-2}(x-1)^{D+1});\mathscr R_w(1)],
\qquad 0\le s<D.
\]

Here \(P_\alpha\) denotes the Laurent-coefficient mode sum and \(\mathscr R_w\) the actual right module field. [Regular Virasoro homotopies](../work/taylor-tail-current.md) give primitives for \(2(h-s-1)\tau_s\). At three all indices with \(s\not\equiv h-1\pmod3\) are filled. At two an odd coefficient gives order dividing two, not a primitive. The residue index \(s=h-1\) remains. Opposite Euler transport retains all nonprimary terms and preserves resonance; its canonical sum telescopes rather than yielding divisibility.

The canonical resonant cycle has two equal, explicitly normalized node endpoints. Their vacuum evaluations are \(a^n\Lambda_n(b)\), where

\[
\Lambda_n(b)=\sum_{\ell=0}^{n-1}b^{n-\ell}(b-1)^\ell
\operatorname{Tr}_{A_n}(T^{(\ell)}L_1^{(\ell)}),
\qquad \Lambda_n(1)=d_n.
\]

The last equality is a finite polynomial identity. The actual scalar Ward correction is still required: filling the remaining resolution cycles alone would not make the vacuum evaluation a cocycle.

The [resonant Ward comparison](../work/resonant-ward-comparison.md), with its [Möbius calculation](../work/mobius-residue-comparison.md), now connects the residue construction to the original-row cocycle by actual finite chains. Multiplying the \(k\)-th descendant current by \(b^k\) makes both node endpoints exactly \(Q^nd_n\), where \(Q=ab\). The coordinate \(z=x/(x-1)\) sends the resulting vector-valued current to

\[
Q^n\left(\frac pz-\frac p{z-1}\right)dz.
\]

The first term is the first periodized coefficient; the second is the pole at the exchanged node. Anchoring the typed right field at the vacuum retains its exact input-creation defect. Truncating the input through weight \(3n-1\) and reflecting the coordinate produces a finite node chain \(\widehat\Theta_n\) with

\[
d\widehat\Theta_n=Q^n(\widetilde G_n+\mathcal N_n),
\qquad
d(z_n+\widehat\Theta_n)=\widetilde S_n+Q^n\mathcal N_n,
\qquad
\mathcal N_n\in U_{n+1,\ldots,4n-1}.
\]

These identities hold in a common actual mode complex, modulo \(Q^{n+1}\). Its connecting cocycle restricts to \(\beta_I\) on the original global currents and evaluates the two chains with opposite values \(\pm Q^n\nu d_n\). The coordinate exchange changes the paired nodes, so an integral map into the original global sewing complex remains to be constructed. The tail also lies within the allowed selected correction range: even a common invariant correction would leave \(B(\widetilde S_n,h_n)+B(\mathcal N_n,h_0)=0\), with no established vanishing of the second term. This is a finite chain comparison, not the desired scalar cancellation.

The [global channel lift](../work/channel-sewing-map.md), using an explicit [two-mark interpolant](../work/two-mark-current-lift.md), now places the entire finite node action in a genuine global Tate Ward complex. A scalar one-mark lift with only its simple pole fails the residue theorem. An auxiliary mark \(t\), with a genuine \(A\)-vacuum, supplies an integral lift using only \(t\), \(t-1\) and Hasse derivatives. The exact boundary is

\[
d\Gamma_n
=Q^n\iota(\widetilde G_n+\mathcal N_n)+Q^n\mathfrak K_n,
\]

where \(\iota\) is the genuine vacuum-insertion chain map and \(\mathfrak K_n\in U_{\le3n-1}\otimes I_{\le5n-1}\) is an explicit auxiliary creation tensor. Its relative-cone boundary and actual module fusion are both constructed. Fusion gives

\[
\operatorname{pr}_0\mathsf F_t(\mathfrak K_n)=-d_n\mathbf1,
\]

so the compensator retains exactly \(-\nu d_n\) under the prescribed linking. Tensorwise vacuum projection kills its positive auxiliary weight, but gives a different functional.

The [integral forgetting theorem](../work/vacuum-forgetting-linking.md), with its [collision chain map](../work/collision-expansion-map.md), now settles ordinary propagation and selected functional compatibility. For the \(I\)-labelled currents, the auxiliary module is \(A_I^\circ=R\mathbf1+I\), which contains every selected creation state. The actual Cauchy current gives

\[
P_t(u\otimes a)=-X_{a,t}u,\qquad P_t(u\otimes\mathbf1)=u.
\]

Vacuum insertion and \(P_t\) are inverse on ordinary coinvariants over the separated-mark ring. Formal collision is an actual chain map into the Laurent completion and proves injectivity on current homology; a higher separated-mark inverse is not inferred. The inverse vanishes on \((A/I)\otimes I\), so an old invariant correction propagates with positive-auxiliary component \(X_{a,t}^\dagger(v_\nu-h)\in H_I\). This closes the selected ordinary linking compatibility.

The compensator is retained explicitly. Its forgotten state \(\mathcal B_n=P_t^{(0)}(\mathfrak K_n)\) has weights at most \(8n-2\) and vacuum \(-d_n\). The global chain gives the old Ward relation

\[
Q^n[\widetilde G_n+\mathcal N_n+\mathcal B_n]=0.
\]

Its vacuum terms cancel, leaving a nonvacuum relation. The propagated compensator value is exactly \(-\nu d_n-B(\mathcal B_n^+,h_0)\); invariance supplies \(B(\widetilde G_n^++\mathcal N_n+\mathcal B_n^+,h_0)=0\). Forgetting therefore reproduces the original arithmetic equation. It neither kills the selected scalar nor supplies the invariant correction, and requires its components through weight \(8n-2\), beyond the earlier finite cutoff. Holomorphic input constraining that pairing, or higher derived information, remains missing.

The [first relative calculation](../work/derived-vacuum-relative-class.md) now retains the higher information explicitly. Let \(C_\bullet,D_\bullet\) be the old and two-mark current complexes, and let \(h:D_0\to D_1\) be the integral Cauchy homotopy with \(dh=1-\iota P\). There is an exact presentation

\[
H_1\operatorname{Cone}(\iota)
=D_1/(hD_0+dD_2+\iota C_1).
\]

The [induced vacuum kernel](../work/induced-vacuum-kernel.md) gives an actual state-product target. For \(N=U(\mathfrak g_2)\otimes_{U(\mathfrak g_1)}S\to A_I^\circ\), let \(K\) be the kernel. An explicit coefficient splitting \(\sigma(a)\) gives generators \(J\sigma(a)-\sigma(Ja)\). The exact comparison triangle yields an unconditional surjection

\[
H_1\operatorname{Cone}(\iota)
\twoheadrightarrow (M\otimes K)_{\mathfrak g_2},
\]

without assuming integral PBW or a higher Shapiro isomorphism. The remaining comparison defect is retained.

The [Cauchy curvature calculation](../work/cauchy-product-curvature.md) identifies the selected \(\Gamma_n\) residual entirely with explicit unary divided-translation-null currents. It is zero in the paired-operator presentation; a labelled presentation still retains those known unary classes. Antisymmetric product classes add a scalar current with opposite actions at the two marks, but its coefficient lies in \(I_0\) and \(\nu I_0\subseteq R\), so its selected linking is zero. More generally the augmentation \(\alpha:K\to I_0\) is invisible to that linking. Thus this selected cycle does not supply a new binary cancellation. The following construction now supplies genuine symmetric and cyclic state data, while retaining the native comparison defect.

The [symmetric detector](../work/symmetric-cyclic-sewing.md), derived in [the conformal calculation](../work/symmetric-conformal-detector.md), uses the enveloping coalgebra to send an actual product relation to

\[
\Theta_K(r_{b,a})=b\otimes a+a\otimes b+c_0\mathbf1\otimes\mathbf1.
\]

For the conformal coevaluation its first-product contraction is exactly

\[
s\bigl(2nd_n-2(n-1)d_{n-1}+(n-2)d_{n-2}\bigr),
\qquad s\omega\in I.
\]

The associated torsion functional is well-defined before current coinvariants, but has a computed Ward defect. No invariant class or arithmetic cancellation follows from this scalar alone. In contrast, the [cotangent construction](../work/cotangent-cyclic-tensor.md) gives the actual square-zero vertex algebra \(W=A\oplus\epsilon U\), its perfect hyperbolic pairing, and an integral cyclic three-input tensor \(\mathcal C\). The three placements of its single dual input form a free cyclic color orbit, so cyclic normalization requires no division by three. The ordered selected tensor has value \(\mathcal C(\sum_i\omega\otimes p_i\otimes\epsilon w_i)=nd_n\).

The normalization retains a sharp arithmetic limitation: \(\xi\mathcal C\) is integral on the entire allowed domain with one dual input and one \(I\)-input exactly when \(\xi I\subseteq A\). The available \(\nu I\subseteq U\) is weaker. A torsion-valued version exists, but normalizing the conformal tensor to \(nd_n/12\) requires \(\mathcal C/12\); its descent is automatic from the existing denominator condition only when \(n\) is locally invertible. The even dyadic case retains an extra condition. An explicit integral local chiral residue homotopy compares the ordered product with its collision state, but preserves the selected value in that state. The [conformal product pairing](../work/conformal-product-pairing.md) further shows that the correct nodal coordinate transport removes the Ward defect while annihilating every product-kernel relation. The following global comparison addresses the main-point faces; native cyclic sewing and the Shapiro defect remain separate.

The [global cotangent comparison](../work/global-cotangent-comparison.md) now replaces that broad denominator requirement on the selected carrier. The conformal vector is primitive in every integral graded vertex lattice: if \(\omega/g\) belonged to the lattice, its zero mode would force \(g\) to divide every nonzero grade, including two and three. Therefore the actual selected cyclic orbit embeds after reducing its dual input, and its \(\mathcal C/12\) value is well-defined from \(\nu C\subseteq U\), including even \(n\). Off-grade collision faces still need a separate condition.

That condition is computed in [the selected correction construction](../work/selected-collision-correction.md). Put \(P=A_n\otimes(U_n/C_n)\), let \(e\) be its canonical coevaluation, and set \(\beta(a\otimes\bar u)=\nu B(u,a)\bmod R\). In the original marked coordinates the actual nodal collision face has finite components

\[
F^{\rm act}=(L_{-2},T,n,L_1,\ldots,L_n)\otimes1.
\]

A state-dependent \(H_I\)-valued correction with zero value on \(e\) makes \(\beta\) descend exactly when

\[
\operatorname{Ann}(F^{\rm act}(e))\,\nu d_n\subseteq R.
\]

The annihilator is computed by the actual descendant lattice

\[
L_2U_{n+2}+L_1U_{n+1}+nU_n+
\sum_{j=1}^nL_{-j}U_{n-j}\subseteq U_n.
\]

For locally invertible \(n\), the face is injective on the selected carrier and no correction is required. For \(v_2(n)=1\), the remaining kernel is the two-torsion killed by \(L_{-2},T,L_1,\ldots,L_n\); the image tensor loses at most a factor of two in its order, expressed by an ideal quotient valid over ramified DVRs. This is a finite selected cyclic cochain, not a global Ward invariant.

There is also an actual higher global relation. The [elliptic product kernel](../work/elliptic-product-kernel.md)

\[
F_t(z,w)=\bigl(Z(z/w)-Z(z)+Z(w)-Z(t)\bigr)
\bigl(Z(w/t)-Z(w)\bigr)
\]

is elliptic in both variables and has explicit integral node representatives. Its diagonal OPE face and both main-point faces give [a global cone homotopy](../work/global-product-cone-homotopy.md)

\[
\partial(\mathcal T_{b,a}(u),-\Omega_{b,a}(u))
=\kappa_{b,a}(u)-\sigma(c_0,u),
\]

where \(\Omega\) is an explicit old-current chain and \(\sigma\) is the retained scalar-current cycle. On the selected conformal coevaluation its coefficient is \((\lambda f_{2,n+1}/d)T^{(n-2)}\omega\bmod C\), with \(\lambda\omega\in I\) and denominator \(d\) of \(\nu\). The label \(d\mathbf1\) cannot be divided out of the allowed current lattice. Integral [Fay identities](../work/tate-cyclic-kernel.md) compare exchanged kernels and retain all old-mark poles; their orientation gives an antisymmetric relation and does not annul the symmetric class. The displayed collision enlargement is not identified with the full native derived object. This binary comparison leaves its scalar endpoint; the following colored construction contracts it in a specified enlargement. The original Shapiro defect and normalized native cochain comparison remain separate.

The scalar endpoint is now contracted in a further explicit [colored global collision enlargement](../work/global-unit-cyclic-period.md). In the actual cotangent algebra, allow the unique dual color to move into an integrated field, retaining labels \(I\oplus\epsilon U\) and the quotient main module \(A\oplus\epsilon(U/C)\). The integral elliptic kernel

\[
H_t(w)\bigl(Z(z/w)-Z(z/t)+Z(w)-Z(t)\bigr)
\]

with labels \((d\mathbf1,\epsilon v)\) gives a relative primitive of \([D_{d\mathbf1};\epsilon\bar v\otimes\mathbf1]\). Its complete old correction is \(-[d\mathbf1\,dz/z;\epsilon(T+\operatorname{wt}v)\bar v]\), whose ordinary zero-mode trace is zero. All marked and collision faces are explicit. Changing an integral lift by \(c\in C\) changes the primitive by a specified closed degree-two colored chain. This construction uses neither \(D_{\mathbf1}\) nor division by \(d\). In contrast, [scalar-current saturation](../work/scalar-current-saturation.md) kills the same torsion endpoint through a noninjective chain map and retains a degree-two mapping-cone class; the two comparisons are distinct.

The [global face functional](../work/global-face-correction-period.md) also makes the normalization problem explicit. With \(\tau_J(a)=d^{-1}\operatorname{pr}_0(Y_Ja)\), the actual \(H_I\)-valued cochain \(\Psi_h([J;u\otimes a])=\tau_J(a)B(u,h)\) respects every binary product face and all old-current corrections. It can retain the selected value \(\mu=\lambda nd_n/12\) exactly when the annihilator of \((\lambda/d)T^{(n-2)}\omega\bmod C\) annihilates \(\mu\); that annihilator has an explicit lattice formula. Its remaining Chevalley defect is \(\tau_J(a)B(X_Ku,h)-\tau_K(a)B(X_Ju,h)\). Evaluation on the new colored boundary is precisely \(\mu\). Thus the missing step is a normalized closed comparison, even though the endpoint primitive itself is now known. This construction does not assume the full quarter-level invariant ruled out below.

Ordinary cotangent sphere integrality does not supply that comparison. When \(d/12\) is integral, the sphere evaluator divided by twelve is integral on the new primitive's state domain, but it gives zero on \((d\mathbf1,\epsilon v,\mathbf1)\) for positive \(v\); it does not assign the selected value to the relative scalar-current class. The proposed \(\Psi_h\) divides the scalar output by \(d\), and its exact defect remains. Identifying the original selected three-input tensor with a closed relative cyclic cochain is the substantive unresolved map.

There are two additional actual relations. Finite global interpolation and the allowed unit-product homotopy show that \(\lambda n\) times the endpoint is a boundary already in the original-label collision enlargement; this contracts it when \(\lambda n\) is a unit, but adds no cancellation in the critical even dyadic case. The [moving-mark calculation](../work/moving-mark-transgression.md) constructs a parameter primitive exactly under \(\lambda T^{(n-2)}\omega\in d(n+1)U_n+dC_n\), while its collision residue retains the selected period. The [ternary kernel](../work/ternary-collision-kernel.md) gives a genuine degree-three relation with all adjacent, nonadjacent and main faces. Its conformal central coefficient relative to \(d\mathbf1\) is \(12n\lambda\eta/d\), alongside the retained \(T\omega\) and \(2\omega\) faces. Native cyclic identification, the original Shapiro defect and compatibility of the normalized pairing with these periods remain open.

## Normalized torsion cyclic comparison

The [mixed endpoint calculation](../work/mixed-cyclic-endpoint-period.md) distinguishes ordinary closure from total cyclic closure. An actual colored identity \(bP=\sigma\) forces every ordinary degree-one cocycle to vanish on \(\sigma\). If a genuine mixed enhancement exists, however,

\[
(b+uB)P=\sigma+uBP,\qquad
\phi_0(\sigma)=-\phi_1(BP).
\]

A higher cyclic component can retain the leading period by pairing with \(BP\). The bare \(\sigma\) need not itself be a total cycle, and the canonical total boundary still has zero total period. No Connes operator on this native colored primitive has yet been constructed. Thus the ordinary boundary argument is not a general prohibition on cyclic corrections.

The [scalar cyclic comparison](../work/scalar-cyclic-comparison.md), with its [integral normalization](../work/colored-cyclic-normalization.md), supplies a genuine scalar mixed complex. On the nodal normalization put \(S=R[t,t^{-1},(t-1)^{-1}]\), \(g=(z-t)/(z-1)\), and \(\mathcal B=S[g,g^{-1}]\). The actual logarithmic current \(d_z\log g\) has a normalized negative cyclic tower with coefficients \((-1)^j j!\), an explicit integral filling at the two node branches \(g=t,1\), and residue one. This is a homotopy pullback of the normalization diagram, without assuming cyclic excision for the singular ring. Over the absolute base \(R\), a linear branch correction instead has first Connes class \(-dg\wedge dt/(t(t-1))\); free characteristic-zero coefficients retain a branch residue obstruction.

Constant torsion changes that conclusion. The [torsion node construction](../work/torsion-cyclic-node-lift.md) uses \(e=(g-1)/(t-1)\). For \(mv=0\),

\[
\xi_1(v)=\left(g^{-1}|g-\frac{e^m}{t}|t\right)\otimes v
\]

has both branch chains identically zero and first Connes class zero. The strict kernel of the two separate branch maps has Hochschild homology \(\Omega^2_{\mathcal B/R}\otimes M_0\) in degree two and zero in every higher degree. Actual recursive bar primitives therefore produce a completed negative cyclic lift \(\Xi^-(v)\), with zero branch chains in every component and residue \(v\). A universal choice over \(R/mR\) makes the construction linear and natural in constant \(m\)-torsion coefficients. In particular it includes quarter torsion. This proves a chain lift, not merely existence of a closed differential form.

For prime torsion there is also a closed Tate differential, with \(Q\) fixed:

\[
\alpha_{\rm Tate}(v)=
\bigl(d\log G+(Z^p-1)d\log t\bigr)\otimes v,
\qquad pv=0.
\]

The identities \(G(Qz)=tG(z)\), \(Z(Qz)=Z(z)-1\) prove deck invariance, and its node specialization is the preceding Frobenius form. A Tate bar lift with coherent deck homotopies remains missing. A derivative-zero rational correction depending only on \(Z\) cannot have translation increment of order greater than \(p\), so this particular ansatz does not extend to a quarter-valued increment. More general corrections are not excluded. The selected VOA coefficient also varies with \(t,Q\); multiplying an absolute cyclic cycle by that scalar is not automatically a chain operation. Its coefficient connection and normalized linking factor must be transported together.

The retained scalar label still matters after this full cyclic construction. With the free label lattice \(dS\), its chosen generator \(\mathbf d\), and the residue-one relative cycle \(\gamma\), the cycle \(\mathbf d\otimes\gamma\otimes v\) has residue \(v\). Its map to the ambient unit lattice is identically zero when \(dv=0\). The comparison cone consequently contains a nonzero degree-two class, and the residue followed by any allowed coefficient functional gives a closed degree-two pairing retaining its selected value. Higher cyclic terms cannot make a nonzero functional factor through a map killing that entire cycle.

There is a separate actual collision cofiber. The [normalized cofiber](../work/normalized-cyclic-cofiber.md) preserves the selected coevaluation value \(\mu=\lambda nd_n/12\), when the stated linking criterion holds, while allowing \(H_I\)-corrections on the rest of the carrier. Preserving the original three-input functional pointwise would be stronger and can fail even when \(\mu=0\). The [lift-period calculation](../work/lift-period-extension.md) identifies the remaining strict and derived lift obstructions in \(\operatorname{Ext}^1(T,Z_2)\) and \(\operatorname{Ext}^1(T,H_2)\). Its degree-two cone map retains \(\mu\) independently of lift choices.

Finally, the [complete ternary rotation](../work/colored-ternary-unit-rotation.md) gives

\[
\partial R=dP_q(v)-Z_{q,d}(v)+O_{q,d}(v).
\]

The old collision term \(O\) must be explicitly adjoined to the source; it is not automatically an old Chevalley chain. The resulting relative two-unit class equals the lift period, and becomes a boundary in the model quotienting every dual color by \(C\). All unit-removing faces cancel only after retaining the auxiliary product term. This is actual higher collision data, but it is not yet an identification with \(BP\). A native mixed comparison and an arithmetic cancellation of the retained cone period remain unresolved.

## Critical channel beyond the fixed-mode criterion

The [nonvacuum relation calculation](../work/nonvacuum-relation-descent.md) first makes the degree-nine criterion a finite connecting-map problem. With \(P=M\cap\operatorname{Vir}_K\), the exact sequence of two-term \((-2)\)-mode complexes gives a connecting map whose image contains the split class \([T^{(3)}(L_{-2}^3\mathbf1/3)]\) precisely when that state becomes a boundary in \(M\). But on the branch \(V_2=K\omega\), \(3\nmid n\), every admissible model has \(M_2=R\omega\), and the state has unit norm while every \((-2)\)-product pairs into \(3R\). It can never be such a boundary. The already accepted nonempty target branch therefore excludes a universal existence theorem for this proposed good model.

The same branch admits a different, actual construction. The corrected bilinear Casimir and right OPE operation satisfy

\[
K_n(v,w)=\frac{B(v,w)}{12}\omega,
\qquad \mathsf R_u(y)=\frac1n y_1u,
\qquad
\mathsf R_uK_n(v,-)=\frac1{12}uB(v,-).
\]

Both operations are integral combinations of actual fields and supplied coordinate distributions, and their composition annihilates every preceding grade. They realize the enlarged rank-one ideal \(\mathcal T_n/12\) in the coordinate-mode order, lowering its pairing depth by exactly \(v_\pi(3)\). Repetition stays in that ideal and does not produce further division by twelve.

An explicit generalized Zhu composition through grade two gives a partial ordinary-state realization. With \(p_x=x_1\omega\), its critical action is

\[
\frac{p_xB(p_y,-)}{12n},
\]

and its action on every old grade is zero. For Virasoro-primary \(x,y\), this is \(n xB(y,-)/12\). This particular map kills \(T^2V_{n-2}\), and on a first derivative of a primary it has coefficient \(2-n\), potentially nonunit at three.

The [full descendant construction](../work/descendant-channel-descent.md) removes that limitation at three. Ordinary Virasoro words \(W_l\), with coefficients in \(\mathbb Z[1/2]\), satisfy \(W_l\omega=T^{(l)}\omega\). For arbitrary \(u\in M_n\), the finite ordinary mode word

\[
A_u=\frac1n\sum_{l=0}^n(-1)^l\binom{n+2}{l+2}u_{l+1}W_l\frac{L_0}{2}
\]

has \(A_u\omega=u\) and \(A_u\mathbf1=0\). Hence \(A_uA_v^\dagger\) acts as \(uB(v,-)/(12n)\) on the critical grade and vanishes on every preceding grade. The accepted native comparison at three supplies actual state representatives, so \(\widetilde{\mathcal T}_n=\mathcal T_n/12\subseteq I_n\) in the ordinary state order. No residue-two extension of that comparison is made.

This forces an injection of \((R/3R)^{d_n^2}\) into the presentation-torsion transition cokernel. If \(B(M_n,M_n)=gR\), its normalized trace \(\ell_g([X])=\operatorname{Tr}(X)/g\bmod R\) has image \((12n)^{-1}R/R\) on the forced block, and is necessarily nonzero. A relation killing the specific scalar value \(nd_n/12\) is still missing; vanishing of the entire trace extension cannot be the needed theorem. On this branch the earlier higher-depth insertion obstruction already has zero target, and passage to the smaller normalized discriminant loses the relevant order-three trace.

At two, [quartic vacuum model](../work/quartic-vacuum-model.md) provides the corresponding scope correction. The pure vacuum coordinate lattice has \(Z_2=R\omega\): the zero mode of \(a\omega\) on its nonzero grades two and three forces both \(2a\) and \(3a\) to be integral. Thus every target admits \(Z+4^sM\), with \(\omega/4\) in its dual and the previously constructed fourth-power quotient, independently of \(d_n\). All second coordinate coefficients \((L_m^2+(m+1)L_{2m})/2\) are zero on its residue quotient by an integral normal-ordering comparison with the modes of \(u_2\). For odd \(n\), these allowed models exhibit the unit-norm \(v_4\) and infinite fixed-mode torsion regardless of divisibility. The following construction now proves conformality on that residue quotient.

The [quartic Frobenius theorem](../work/quartic-frobenius-conformal.md) descends the full coordinate action through relative Frobenius squared. The [integral scalar root](../work/quartic-scalar-root.md) is calibrated on the charge-zero oscillator sector of the even self-dual hyperbolic lattice of rank \(6n\); the integral coordinate theorem permits indefinite lattices. It supplies exact normalized identities \(\mu_{24n}=\mu_{6n}^4\) and \(C_{24n}=C_{6n}^4\), including the half-central parameter \(3n\). No auxiliary positive-energy holomorphic lattice VOA is assumed.

For the characteristic-two quotient \(Q=A/(A\cap\pi U)\), reindexed by \(t=z^4\), full negative-coordinate covariance proves

\[
\widetilde Y(\bar v_4,t)=\sum_jD_jt^{-j-2},
\qquad (v_4)_{4j+7}=D_j,
\qquad [D_2,D_{-2}]=nI.
\]

This is an all-state field identity, with \(D_{-1}=T^{(4)}\) and \(D_0=\binom{L_0}{4}\), not only a norm or self-OPE test. The original conformal-line quotient \(N_4=A/(A\cap4U)\) is instead of characteristic four; its second coordinate coefficients can land in a nonzero intervening two-torsion layer. For odd \(n\), the unit norm

\[
B(v_4,v_4)=3n(4n+1)(6n+7)(12n+1)
\]

splits an actual \(R/4R\) summand in its weight-eight part, and the selected linking on that state has exact order four. The residue conformal theorem alone does not identify the characteristic-four coordinate action or cancel the quarter-valued obstruction. These residue models exist for every target independently of the desired congruence.

The [characteristic-four construction](../work/dyadic-square-deformation.md) now supplies that action. The quotient \(\mathcal N_4=A/I_4\) descends through the square coordinate, despite the integral carries of square substitution: the ordinary derivatives vanish and twice the descended derivatives vanish. The new conformal vector is \(u_2\), with central parameter \(12n\) and half-central parameter \(6n\). Writing \(D_m=Q_{m,2}\) and \(\Gamma_m=Q_{m,4}\), the actual coordinate action gives

\[
2\Gamma_m=D_m^2+(m+1)D_{2m},\qquad
2[v_4]=D_{-2}[u_2]-T^{(4)}[u_2].
\]

For odd \(n\), \(B(u_2,u_2)=18n(4n+1)\), so \([u_2]\) detects a nonzero second layer. Put \(K_4=\nu I_4/A\), \(K_2=2\nu I_2/A\), and \(J=I_2/(I_4+2A)\). There is an exact sequence

\[
0\longrightarrow K_2\longrightarrow K_4
\xrightarrow{2}K_2\longrightarrow J\longrightarrow0.
\]

The pairing \(B/2\bmod2\) on \(J\) is perfect, and the line of \(u_2\) has unit norm. Thus the half-correction \(2\nu u_2+A\) has no quarter lift; this obstruction still injects into the cokernel after adjoining the full midpoint corrections. The two-stage invariant-lifting criterion and a Gram identity coupling this layer to \(A/I_2\) are explicit. They do not prove the selected quarter-phase zero.

The [selected dyadic calculation](../work/dyadic-selected-lifting.md) now includes the entire completed midpoint module. With \(H=L/A\), the full doubling cokernel \(C\) fits into

\[
0\longrightarrow J\longrightarrow C\longrightarrow
H/(2H+H[2])\longrightarrow0.
\]

The selected doubled forcing has zero image in both stages; a nonzero obstruction can occur for its half-primitive. If the half-equation and its divisibility obstruction are solved, the remaining \(K_2\)-valued cocycle has an actual finite binary row matrix. Its trace is exactly the residual \(\nu d_n+F_n(h_4)\), including the original nonvacuum pairing. It is not automatically invariant under changes of primitive.

An unconditional calculation retains the entire quarter-phase in a concrete integral operator. For \(X=Q_{-2,2}\), \(Y=Q_{2,2}\), put

\[
\mathcal K=\frac{[Y,X]-4Q_{0,2}-6nI}{2}.
\]

An explicit ordinary-mode formula proves integrality before any torsion quotient is taken. At odd critical weight \(n\),

\[
\nu\operatorname{Tr}_{A_n}\mathcal K=-\nu d_n\pmod R.
\]

Thus omitting this defect from the descended conformal commutator would omit the desired phase itself. The same note identifies the full second divided Tate operator with the square-conformal Tate connection on even sewing powers and its negative on odd powers. Its prescribed dual eigenlift is obstructed at sewing degree four by \(T^{(8)}u_2\), whose norm is \(2n\bmod4R\); this lies inside the selected bounds for odd \(n\ge5\). The obstruction survives all completed \(H_I\) corrections but concerns a stronger condition than ordinary global Ward invariance.

There is now an [ordinary Ward obstruction](../work/ordinary-dyadic-ward-obstruction.md), independent of the stronger eigenlift condition. Put \(a=u_2\), \(p=2a\in I_4\), and \(w=a/2\in U_4\). The actual opposite-coordinate input satisfies \(2\iota_4(w)=e^{L_1}a\in A\), so the full allowed-current boundary is integral:

\[
\rho(J_4(2a))\iota_4(a/2)
=\rho(J_4(a))e^{L_1}a\in A[[Q]].
\]

Every completed \(H_4\)-correction, even every completed correction in \(U/A\), pairs trivially with this boundary modulo \(R\). Its prescribed vacuum pairing at \(Q^4\), however, is

\[
-\nu B(a,a)=-\frac{3n^2(4n+1)}2\ne0\pmod R.
\]

Therefore \(\beta_{I_4}\ne0\): no full ordinary quarter-level Ward lift exists on the odd-\(n\) conformal-line branch. The witness uses conformal weights at most sixteen and sewing degree four; it lies inside the original critical bounds for odd \(n\ge5\). For \(n=1,3\) it still obstructs the full formal lift, but this witness is outside that critical sewing cutoff. In the doubling sequence it is the quarter-source on \(J_4(2u_2)\) that detects the middle class; this does not contradict the earlier vanishing of the doubled source in the cokernel.

The same argument gives a general necessary condition. For \(\nu=u\pi^{-e}\) and \(I_k=A\cap\pi^kU\), full Ward existence requires \(B((I_{e-s})_h,(I_s)_h)\subseteq\pi^eR\) for every included positive grade and \(0<s<e\). In Smith bases this is equivalent to the absence of Gram elementary-divisor valuations strictly between zero and \(e\), or to freeness of \((A/I_e)_h\) over \(R/\pi^eR\). It is a necessary condition only. The \(u_2\) line supplies the forbidden intermediate value at four; denominator valuation one has no such intermediate layer. This rules out the full invariant-lift route in the stated branch without deciding the critical rank-dependent Lin–Pei phase. A selected or relative cyclic construction must avoid that impossible premise.

The [selected characteristic calculation](../work/selected-relative-characteristic.md) gives an actual operator with zero vacuum action that retains the critical information. Subtract the scalar \(k_0=18n(2n-1)\) and put \(\mathcal K^\circ=\mathcal K-k_0I\). It sends \(A\) into \(I_4\), but an integral rectangular determinant recursion proves

\[
\det(1-t\mathcal K_h^\circ)\equiv
\begin{cases}
1&h\text{ even},\\
(1-t)^{d_h}&h\text{ odd}
\end{cases}
\pmod4.
\]

On the original critical free module \(P=A_n\), the first and second exterior traces of \(\mathcal K^\circ\bmod2\) are therefore \(d_n\bmod2\) and \(\binom{d_n}{2}\bmod2\). They recover both binary digits of \(d_n\bmod4\), and hence the entire quarter-phase, without an even-rank premise. The operator is invertible on \(P/4P\) although it vanishes on \(A/I_4\); that quotient loses the selected carrier. An additive commutator relation would also lose the second characteristic bit. The remaining target is a relation preserving these characteristic operations. Moreover the intermediate discriminant layer is already zero in critical weight, so the rank-independent weight-four Ward witness cannot be moved wholly into that grade by replacing its two lattice vectors.

There is now a positive [dyadic state construction](../work/dyadic-state-channel.md#quadratic-and-quartic-conformal-translation) from those coordinate states. Ordinary mode words with odd denominators send \(\omega\) to \(T^{(l)}\omega\) for every \(0\le l\le7\); an actual degree-zero word fixes \(\omega\) and kills the vacuum. For odd \(n\), they yield an operator \(A_u^{[7]}\) sending \(\omega\) to

\[
C_7u=\frac1n\sum_{j=0}^7(-1)^jT^{(j)}(u_{j+1}\omega).
\]

Its adjoint composition has critical action \(C_7uB(C_7v,-)/(12n)\) and vanishes on every earlier grade. The integral compression gives an actual state representative at two, retaining the full quarter normalization. The coverage is exact: \(M_n=C_7M_n+\sum_{j\ge8}T^{(j)}M_{n-j}\), without asserting an integral direct sum. On the first eight translates of a Virasoro primary, \(C_7\) is the identity; on its eighth translate it has the stated multiple-eight coefficient, and it kills later translates. This cutoff is removed by the following construction.

The [full dyadic channel](../work/full-dyadic-channel.md) uses a rational coordinate with one vacuum pole to construct, for every \(l\), a finite integral ordinary mode word \(W_l\) satisfying \(W_l\omega=T^{(l)}\omega\). Its genus-zero covariance has scalar one, and its exact central correction is absorbed by \(12nM\subseteq U_{\rm mode}(M)\omega\). The formula only uses finite parameter and output-grade coefficients; it does not assert equality with the divided translation operator on every state. This part holds before the conformal-line assumption.

On \(V_2=K\omega\), the finite skew-symmetry sum gives an ordinary word \(B_u\) with \(B_u\omega=nu\) and \(B_u\mathbf1=0\), without dividing by \(n\). Its adjoint has \(B_v^\dagger z=B(v,z)\omega/12\). Physical state compression therefore gives

\[
\boxed{\frac n{12}\mathcal T_n\subseteq I_n}
\]

for every \(n\), with zero action on all preceding grades. At a relevant prime put \(\eta=12/n\in R\). The forced transition block is \((R/\eta R)^{d_n^2}\), and its normalized trace has image \(\eta^{-1}R/R\): the full order four for odd \(n\), order two for \(n\equiv2\pmod4\), and order three for \(3\nmid n\). Thus whole-extension trace vanishing is impossible at both primes. Passing to the smaller discriminant \(\eta P^\#/P\) erases the entire required trace value. The channel alone did not settle the selected scalar's membership; the following construction now does.

The [integral critical projector](../work/selected-scalar-channel.md) is universal, with no conformal-line assumption. A rational coordinate with one vacuum pole has incoming jet \((1+t)z\) and outgoing identity jet to any chosen finite order. Its integral vacuum state \(Z_N(t)\) satisfies

\[
o([t^k]Z_N)|_{M_m}=\binom mk I
\qquad(0\le m\le N).
\]

Thus \(E_N=[t^N]Z_N\) realizes the critical identity and vanishes on preceding grades. Integer binomial inversion gives every separate grade projector. Consequently the actual physical state orders split as

\[
B_N\cong\prod_{m=0}^N C_m,
\]

where \(C_m\) is the single-grade image order. Restriction drops the last factor; the vacuum augmentation is projective over this physical order. This does not assert full matrix saturation, native presentation associativity at two, or vanishing of derived chiral sewing. The earlier obstruction for the smaller pairing suborder remains valid.

Let \(\delta_nR=\operatorname{Ann}(P^\#/P)\). The projector's transition class \(\epsilon_n\) is the identity of \(I_n/\mathcal T_n\), with exact annihilator \(\delta_nR\). Whenever \(g/\eta\in R\), in particular on the full conformal-line branch, the selected class is now canonically realized:

\[
\sigma_n=(g/\eta)\epsilon_n,
\qquad
\operatorname{Ann}\sigma_n=(\eta\delta_n/g)R,
\qquad
\ell_g(\sigma_n)=\frac{n d_n}{12}\pmod R.
\]

An explicit old-level state product lifts the projector's idempotent relation. Both terms retain the same critical trace, so their difference does not prove its vanishing. Scalar existence, finite energy splitting and ordinary state realization are settled; the remaining arithmetic task is the selected equality \(\ell_g(\sigma_n)=0\).

The [full field localization](../work/projector-holomorphic-relation.md) now makes the remaining circle ambiguity explicit. Projectors constructed through one common cutoff control every field block within that cutoff. Ordinary star products therefore isolate the single conformal channel \(2\to n\) and its adjoint \(n\to2\). On the conformal-line branch with \(n\ge3\), the literal enlarged circle

\[
\mathcal B_{u,v}=C_{0,n-3}(A_u,A_v^\sharp)
\]

has critical action \((n/12)uB(v,-)\) and zero action on every old grade. Its normalized trace, for \(B(v,u)=g\), is exactly \(1/\eta\), with annihilator \(\eta R\). Thus the full order-three, order-four, or even-\(n\) order-two ambiguity already occurs among actual integral circle boundaries after old-grade leakage has been removed. This construction does not cover \(n=2\), whose conformal channel has zero energy shift.

An explicit integral elliptic periodization of each generalized circle transports that value to the single grade-two commutator trace \(-(n/12)B(v,u)\). The canonical Ward correction carries the entire opposite phase. Localizing a holomorphic primitive by the actual projector removes its old-grade traces but preserves its critical boundary-trace ideal exactly. Moreover, the selected state \(rE_n\), \(r=g/\eta\), cannot lie in \(O_{n-1}^{\mathrm{pres}}+gM\): its critical matrix modulo \(g\) has exact annihilator \(\eta R\), even when its trace vanishes. A successful relation must act at the cyclic or trace level and distinguish the selected scalar from these genuine boundary changes.

## An actual OPE limitation

The [square-zero construction](../work/square-zero-ope-model.md) strengthens the earlier analytic witness. For every \(n\), the positive Virasoro direct sum realizing \(j^n+1\) is the underlying graded space of an actual split conformal vertex algebra

\[
B=L(24n,0)\ltimes M,
\qquad Y(M,z)M=0.
\]

It has full vertex-algebra identities, finite nonnegative integer grades, a unique vacuum, algebraic vacuum cyclicity, and local mode-closed integral models with divided translations at two and three. Its character is \(j^n+1\), so its selected phase is \(n/12\bmod\mathbb Z\). The generic cyclic OPE and Cartier identities apply to it; their existence cannot by itself force that phase to vanish.

This is outside the target class: \(M\) is a nonzero proper ideal and lies in the radical of every invariant pairing; the Virasoro quotient prevents \(C_2\)-cofiniteness; a nonsplit regular-module sequence prevents rationality; and infinitely many quotient modules prevent holomorphy. Thus the construction does not disprove Lin–Pei. It identifies a necessary use of the target hypotheses in any proposed trace comparison, such as nondegenerate sewing and holomorphic finiteness. Quotienting the normalized invariant form's radical returns the Virasoro algebra and discards the modular character.

## Critical ghost comparison

The [critical auxiliary construction](../work/critical-ghost-reduction.md) gives an actual nilpotent bosonic BRST complex for every \(n\): tensor \(V\) with a rank-two Lorentzian Heisenberg theory and \(12(n-1)\) fermionic \(bc\) systems of weights \((1,0)\), making matter central charge \(26\). The relative Euler trace at momentum weight \(1-n\) is \([q^n]D_V(q)A(q)\), where \(A\) is the auxiliary supercharacter.

The natural selections do not preserve the desired coefficient. Zero-mode saturation fails to commute with BRST; every chain-map insertion built only from those zero modes has zero supertrace. Neutral charge selection gives \(A=\phi^{-12(n-1)}\) and has radical vacuum under every Virasoro-invariant form. The small symplectic-fermion algebra has a nondegenerate form, but gives normalized character \(\chi_V\Delta^{n-1}\), changing both the coefficient and modular weight.

There is nevertheless an exact finite-coefficient construction. Integral weighted charge projectors give a BRST chain map with \(A(q)=1+O(q^{n+1})\), so its Euler trace is \(d_n\); its selfadjoint pairing completion gives \(2d_n\). These are virtual Lefschetz insertions, and no arithmetic theorem specific to them is available. In the same complex, an explicit selfadjoint integral projector has exactly two mass-shell cohomology states and superdimension \(2(-1)^n\). Thus criticality, pairing and integrality alone cannot force a universal \(24\mid n\,\mathrm{index}\). The factor of two is potentially sufficient for the target if the additional insertion-specific theorem can be supplied.

Finally, a nonzero-central-charge auxiliary complex cannot retract to nonzero cohomology concentrated in weight zero through a Virasoro-equivariant differential: the relation \([L_2,L_{-2}]=4L_0+c/2\) would make its cohomology vanish. A coupled reduction or an additional global arithmetic structure lies outside this obstruction and remains open.

The [finite symmetry construction](../work/ghost-symmetry-extraction.md) now realizes the selected insertion through genuine ghost automorphisms. For \(n\ge2\), set \(k=12(n-1)\). The determinant-one subgroup \(H_5\subset(\mathbb Z/5)^k\) preserves the bilinear pairing and commutes with BRST. Centered charge representatives

\[
\rho_j=(2^j,1^{k/2-2j},0^{k/2+j}),\qquad 0\le j\le n,
\]

and an integral triangular change of coefficients give a weighted group-algebra insertion over \(\mathbb Z[1/5,\zeta_5]\) with auxiliary trace \(1+O(q^{n+1})\). It extracts \(d_n\), and its selfadjoint completion extracts \(2d_n\), without denominators at two or three. Thus finite Fourier realization and preservation of the pairing are achieved. The same algebra contains an actual selfadjoint projector whose mass-shell cohomology has exactly two even states, so these properties do not supply the missing divisibility theorem.

All twisted sectors have explicit theta-function traces. The product cancels the gravitational multiplier but retains the quadratic charge anomaly; a determinant-one twist already has a nontrivial \(T^5\) phase. The normalized selected auxiliary trace begins \(q^{n-1}(1+O(q^{n+1}))\), so its nonzero holomorphic function cannot be a full weight-zero scalar modular function. The full vector of twisted traces factors as \(\chi_V\) times universal ghost theta data and still admits the formal replacement \(\chi_V\mapsto\chi_V+1\), including cyclotomic integrality. Hence this modular vector adds no character-level arithmetic constraint. Moreover, the fixed-point weight-zero algebra is \(\mathbb C[\vartheta]/(\vartheta^2)\), with isotropic vacuum, and the tuned insertion kills the actual vacuum. An insertion-specific use of holomorphic VOA products or sewing remains necessary.

## Denominator boundary

The [Borcherds-product analysis](../work/borcherds-character-phase.md) gives another exact form of the same phase: Lin–Pei holds precisely when \(\Psi_{Z_V}^{2n}\) has trivial character on \(SL_2(\mathbb Z)\times SL_2(\mathbb Z)\). Existence of the automorphic product allows a nontrivial character.

A direct higher-pole Monster-Lie construction is impossible with the proposed full hyperbolic root multiplicities. For \(n>1\), the polar coefficient one forces positive-norm roots \((1,-n)\) and \((n,-1)\), whose coroot pairing is \(n+1/n\), not an integer. No symmetrizable Borcherds–Kac–Moody algebra has that full root assignment and standard hyperbolic form. The actual background-charge BRST construction avoids the central-charge mismatch but retains a critical sector with no opposite momentum sector; no fixed cohomology-class insertion repairs the centered grading. These are restrictions on proposed universal constructions, not counterexamples to the target.

There is also a sharp [all-genus denominator obstruction](../work/factorization-denominator-growth.md). Separating factorization repeats any nonintegral normalized genus-\(h\) coefficient \(a\) as \(a^r\) on a labelled genus-\(rh\) boundary. If \(v(a)=-s<0\), a denominator bound for these charts must be at least \(rs\). The already accepted charge-216 target has one normalized genus-two coefficient \(729/2\); the same VOA consequently has boundary coefficients \((729/2)^r\) in genus \(2r\). This excludes a uniform or sublinear denominator bound on those expansions, even after ramification. It neither contradicts its Lin–Pei divisibility nor obstructs the integral module propagator. A claim about integral global Hodge sections additionally requires integral chart and frame data; none are inferred merely from complex factorization.

## Native comparison and simultaneous relation

The [native unit-path comparison](../work/native-cyclic-lift-period.md) realizes the normalized Hochschild chains of \(R[e]/(e^2-de)\), with its actual coefficient module, inside the global scalar OPE path sector in every degree. If \(S_d\) inserts the allowed scalar current, then \(bS_d+S_db=d\) in positive degree, but \(S_d^2T_1=T_3\ne0\), detected by an integral residue of one. Thus this insertion is not a Connes operator. On the actual colored primitive its first mixed-identity defect is exactly the retained lift-period. An explicit homotopy on the source resolution identifies that period with the degree-two unit-path class in the selected cofiber. The full native mixed structure and its normalization-preserving arithmetic cancellation remain open.

The [current coefficient bar](../work/current-coefficient-cyclic-bar.md) separately gives an honest relative mixed complex using the actual current action, with maps through degree two. Extending it to the colored OPE primitive is the concrete equation \(bp=z_\sigma+f\Phi_1\Omega\); its relative obstruction is retained. The small scalar/dual-current diagram detects an absolute logarithmic class, without proving that it survives all other currents. The [native face test](../work/native-cyclic-face-test.md) and [Cauchy calculation](../work/cauchy-unit-path-comparison.md) record nonzero root transport, normal-product associator, and deck defects that a full comparison must address.

The [actual prime-power Tate lift](../work/tate-prime-power-cyclic-lift.md) now supplies normalized scalar negative cyclic chains, deck homotopies and residue one at every order \(p^a\). The key new function is \(Z(z^{p^a},Q^{p^a})\): its differential vanishes modulo \(p^a\), and its deck change is minus one. Nilpotent inversion shows that its apparent additional torsion poles require no new marked localization. An integral one-variable bar lift and a convergent theta series produce the full chains. At order four an explicit elliptic square correction makes the node homotopic, in the strict two-branch kernel, to the previously prescribed \(e^4\) interpolation. Thus the scalar quarter-torsion deck problem is solved. The [free three-variable obstruction](../work/prime-power-deck-obstruction.md) remains valid in its stated scope; the actual theta relation supplies precisely the extra datum absent there.

The [native mark connection](../work/native-mark-connection.md) separates this success from the moving endpoint. For the single coefficient \(f_{2,n+1}v_0\), its exact horizontality condition is \(2v_0=nv_0=0\). A nonzero quarter-order coefficient therefore fails for every \(n\), independently of the scalar deck construction. The prescribed inverse dual factor instead gives the literal horizontal tensor \(fv_0\otimes f^{-1}h_0=v_0\otimes h_0\), under the original linking-existence premise. This keeps the selected value with the native tensor connection, but requires a comparison retaining both coefficient factors.

The new [current-bar retraction](../work/current-bar-retraction.md) proves that the existing one-coefficient square-zero completion cannot supply that attachment automatically. It retracts integrally onto the actual module bar, and the prescribed filling exists exactly when

\[
\xi_v=-m_v[c]+m_{(T+k)v}[e]
\]

is a boundary there. More sharply, its image \(J\xi_v\) has a negative cyclic lift if and only if \([\xi_v]=0\), and every such lift is exact. An Euler–Cartan identity detects the obstruction already in the first Connes equation. Treating a paired coefficient as one square-zero ideal entry leaves this obstruction in place; keeping separate square-zero colors leaves independent counting derivations. The successful theta construction uses external coefficients, so it does not contradict the theorem. The new coupled construction below removes that Euler hypothesis while retaining a separate higher source obstruction.

The [source-relative transgression](../work/current-cyclic-transgression.md) now identifies the first cyclic layer of that actual current complex. There is a strict mixed retract onto \(\mathbb F(\mathcal B)=\mathcal B\oplus\eta\mathcal B\), where \(B(p)=\eta p\). Every module-bar cycle \(\xi\) gives the actual cycle \(BJ\xi\), with \(uBJ\xi=D(J\xi)\). The free-mixed source cone has an explicit contraction for multiplication by \(u\), including the cross term needed for its source map. Its entire homology is therefore killed by \(u\). The original degree-two cofiber period has first Connes obstruction equal to its nonzero shifted source class; its transgression instead lies in degree three. An \(R[[u]]\)-linear map from this layer cannot preserve a nonzero full scalar Tate residue, because the latter maps to a power series module on which \(u\) is injective. A scalar target relative to \(u\), with a specified source and degree shift, is not excluded.

The [actual coupled linking order](../work/linking-order-cyclic.md) uses the critical row \(P=A_n\), its unsaturated pairing rows \(Q=B(P,-)\), and physical order \(C_n\):

\[
\mathcal L=\begin{pmatrix}R&Q\\P&C_n\end{pmatrix}.
\]

Its off-diagonal products are actual creation–annihilation operations. The vacuum-relative cocenter is exactly \(C_n/([C_n,C_n]+PQ)\), retaining the discriminant; its critical identity has ordinary trace \(d_n\), not \(d_n^2\). The nonzero evaluator products exclude the independent coefficient-counting derivation. The critical identity is a genuine negative cyclic zero-cycle, whose normalized relative trace retains \(n d_n/12\bmod R\) under the original selected integrality premise. This constructs a coupled carrier without asserting that its value vanishes.

The [native attachment calculation](../work/native-linking-attachment.md) goes further. If \(\delta R=\operatorname{Ann}(P^*/Q)\), choose a basis \(p_i\) and the actual rows \(q_i=\delta p^i\). The actual normalized chains

\[
c_0=\sum_i p_i[q_i],\qquad
c_1=\sum_{i,j}p_i[q_i|p_j|q_j]
\]

satisfy, relative to the vacuum,

\[
\boxed{(b+uB)(\delta c_0-u c_1)=\delta^2 1_P\pmod{u^2}.}
\]

Thus the free resolution of \(R/\delta^2\) maps concretely into the first cyclic truncation. The small rank-one linking source has exactly that degree-zero group. Its full relation is governed by the integral coefficients \((-1)^j j!r/\delta^{j+1}\); when \(\delta=p^a\), the full negative cyclic identity has infinite scalar order. Already at the first higher truncation the original \(R/\delta\) source fails. Matching an \(R/m^2\) generator to \(r1_P\) has exact small-source condition \(\delta^2\mid m^2r\). Additional physical morphisms may lower the order in the actual target, so the small-source obstruction is not asserted there without the comparison.

A strict map from the native torsion coefficient to these integral bars is zero; its free resolution and relation homotopy are required. Nor can all currents be represented by naive compression to vacuum and critical grade: for \(n\ge2\), compressed \(L_1,L_{-1}\) are zero while the compressed bracket is \(2n1_P\). The omitted intermediate channels, prescribed old-current source, torsion evaluator and original degree-two normalization must all enter the remaining derived attachment. Existence of the displayed finite source does not identify an arithmetic coefficient lift with a cyclic-parameter truncation.

The [selected Tate Bockstein](../work/selected-tate-bockstein.md) now makes the arithmetic coefficient condition exact. Put \(m=p^a\), and write the selected phase as \(\mu=r/p^a\bmod R\). The prescribed nodal one-form is \(r(d\log g-e^{p^a}d\log t)\). For \(a<b\le2a\), it lifts to a closed form, or to a compatible normalized nodal negative cyclic class, over \(R/p^bR\) if and only if

\[
\boxed{r\in p^{b-a}R/p^aR
\quad\Longleftrightarrow\quad p^{2a-b}\mu=0.}
\]

At orders two, three and four, the same criterion is sufficient and necessary for the specified actual Tate cycle with its deck homotopy and exact node. At the full step to \(R/m^2R\), the Bockstein begins with \(-u e^{m-1}de\wedge d\log t\); a Laurent residue followed by a polynomial coefficient extracts \(-r\). The calculation uses the integral Hochschild–Koszul identification, retaining the dyadic factor. Thus the full squared-order lift requires \(\mu=0\); the quarter-order lift only to \(R/8R\) requires \(2\mu=0\). Separately existing unit-residue cycles at larger orders need not reduce to the prescribed class.

The actual unit-path chains and source resolution give a finite ordinary comparison diagram with \(H_2=R/m^2R\), generated by the selected cofiber period \(\Gamma\), and \([Z]=-m[\Gamma]\) for the retained unit-path class. It has an explicit comparison span to any scalar cycle over \(R/m^2R\), with the linking functional preserved up to a specified homotopy. That span does not ensure reduction to the prescribed scalar node: its missing compatibility is exactly the Bockstein condition above. A finite cyclic or relative target can instead keep the nonzero Bockstein as an additional differential component. Such a comparison must identify that component with the actual evaluator, old-source or collision term and carry its detector; merely allowing the component does not annul the phase.

The [first Connes square](../work/connes-bockstein-square.md) distinguishes the two operations precisely. For the coupled source \(bc_0=\delta a_0\), \(Bc_0=a_1\), a first-jet map \(F_0+uF_1\) with \(A_0=F_0(a_0)\), \(C_1=F_0(c_0)\), \(H_2=F_0(a_1)\) and \(BA_0=0\) fills its first square exactly when

\[
\boxed{[H_2-BC_1]\in\delta HH_2.}
\]

The scalar detector kills primary Connes images but takes the arithmetic two-form to \(-1\). Consequently, when \(m\mid\delta\), an integral first-jet map cannot send \(a_1\) to a nonzero selected multiple of that two-form. A relative target can supply an old degree-two source entry carrying the same detector. Its existence transfers the obstruction into the source; the detector then cannot descend as a cochain vanishing on that source.

The [arithmetic connecting construction](../work/arithmetic-cyclic-connecting-map.md) supplies a different, genuine map. Choose an integral componentwise lift \(\widetilde X\) of the prescribed scalar Tate cycle modulo \(m\), including its deck homotopy, and put

\[
U_m=\frac{D\widetilde X}{m},\qquad
DU_m=0,\qquad mU_m=D\widetilde X.
\]

These are integral chain identities. If \(m\mid\delta q\), the complete coupled source maps by

\[
\boxed{
a_0\longmapsto qU_m,\qquad
c_0\longmapsto\frac{\delta q}{m}\widetilde X,
\qquad a_j,c_j\longmapsto0\quad(j\ge1).
}
\]

The identity maps to the arithmetic connecting class, while its first Connes generator maps to zero. Explicit homotopies make this map independent of the integral lift. For a general lift, its nodal component begins with \(uY_m\), while its full deck component need not be divisible by \(u\). The explicit normalization below supplies a lift with that stronger divisibility and retains the prescribed nodal data. On a specified subcomplex of the first cyclic truncation, the secondary trace \(-m^{-1}u^{-1}\Lambda\) gives \(q/m\bmod R\); no periodic inversion of \(u\) is used.

The original degree-two free resolution maps through this coupled source by \(\Gamma\mapsto r a_0[2]\) when \(\delta^2\mid m^2r\). Its composite is explicitly \(\Gamma\mapsto rqU_m[2]\), with relation homotopy \(mrq\widetilde X[2]\). Write \(\nu=\epsilon_n/m\) and retain the actual pairing ideal \(gR\), so \(r=g\nu\). The full integral and normalization conditions are

\[
\boxed{m\mid\delta q,\qquad
\delta^2\mid m^2r,\qquad
rq\equiv\epsilon_n d_n\pmod{mR}.}
\]

When \(m\mid g\mid\delta\), the middle condition forces all three valuations to agree; on that branch the other two conditions admit a solution. This constructs a selected comparison span with the correct degree and trace. It does not prove that every target has those pairing valuations, extend the span to every old source chain, or annul the resulting arithmetic class.

The [global old-node construction](../work/old-node-cyclic-bockstein.md) now supplies the scalar old degree-two component through the first cyclic jet. The actual old nodal algebra is

\[
\mathcal O=R[x,y]/(y^2-xy-x^3),
\qquad x=e^2-e,\quad y=e^3-e^2.
\]

Explicit closed integral forms \(\overline\omega_{m-1}\) on \(\mathcal O\) normalize to \(e^{m-1}de\). A torsion differential with zero normalization image supplies the correction required for closedness on the singular node. Normalized bars then give an actual negative cyclic cycle modulo \(u^2\), whose product with \(-\chi(t)\) normalizes to \(-e^{m-1}de\wedge d\log t\) and has strict zero branch values. A strict-branch homotopy compares it to the selected nodal Bockstein. Global Tate coordinates deform this to an old first cyclic jet. Matching that deformation to the prescribed scalar Tate class requires the following sewing correction.

The [deck-layer construction](../work/tate-deck-bockstein-layer.md) supplies the correction explicitly for \(m=2,3,4\). A one-sided integral theta series changes the lift by a multiple of \(m\), preserving its prescribed node, and makes its scalar deck increment exactly \(-1\). Its full integral bars give

\[
Z_m=\frac{D\widetilde F_m}{mu},
\qquad
K_m=\frac{(T-1)\widetilde F_m+1+D\widetilde P_m}{mu},
\qquad
DZ_m=0,\quad (T-1)Z_m=DK_m.
\]

Both divisions are genuine coefficient divisions in the flat chain modules. The full arithmetic connecting cycle is then \(U_m=u(Z_m,K_m)\star\chi(t)\), with no leftover constant cyclic deck layer.

The [global old comparison](../work/global-old-tate-first-jet.md) identifies its leading form on the actual smoothing

\[
A=R[[Q]][x,y]/(y^2-xy-x^3-a_4x-a_6).
\]

It is the global integral form \(\beta_m=m^{-1}df_m^\sharp\), specializing to \(-\overline\omega_{m-1}\). This differs from the earlier fixed-polynomial deformation: at three the first discrepancy normalizes to \(Q(2e^2-e+1)de\pmod3\). That correction is required by the prescribed Tate cycle.

The [full global continuation](../work/global-old-tate-continuation.md) now closes every higher scalar cyclic equation. The explicit diagonal Tate resolution gives \(HH_{2r}(A/R[[Q]])\cong R\) and \(HH_{2r+1}=0\) for \(r\ge1\). Completion at \((Q,x,y)\) induces an isomorphism on each even group. The full cycle \((Z_m,K_m)\) extends to the actual semistable node chart \(ab=Q\), so the next global obstruction \([Bc_{2r+1}]\) becomes a boundary there and hence is already zero globally. Odd Hochschild vanishing extends the local comparison at each step. The compatible recursion yields a full global cycle \(\mathcal Z_m^-\) and every specified deck homotopy, while retaining the earlier jet. Its logarithmic product \(\mathcal Y_m^-=\mathcal Z_m^-\star\chi(t)\) satisfies

\[
i(u\mathcal Y_m^-)-U_m=D_{\rm deck}V_m,
\qquad
m\,i(u\mathcal Y_m^-)
=D_{\rm deck}(\widetilde X_m+mV_m).
\]

Thus the adjusted primitive has exactly the same reduction modulo \(m\) as the prescribed \(\widetilde X_m\). This is a full chain construction, using the completed finite-free diagonal resolution to detect obstructions; it is not an assumption of general negative cyclic descent.

The [absolute parameter construction](../work/absolute-marked-parameter.md) also supplies the required scalar parameter operation. On the actual coefficient module its connection is \(\nabla_t=\partial_t+t^{-1}(T+L_0)_{\rm aux}\). The current covariance identity extends it to a derivation of the square-zero current extension, commuting with both bar operators. The two-term parameter envelope has differential

\[
D_{\rm abs}(c+dt\,q)
=Dc+dt\,(u\nabla_t c-Dq).
\]

Its connecting map is \(u\nabla_t\). An integral bar contraction and shuffle operation identify multiplication by \(\chi(t)\) with the absolute logarithmic operation on the old horizontal subalgebra. For a future native collision Connes operator, its commutator with this connection still needs the corresponding chain homotopy. These constructions supply the full scalar old source; the state-labelled old-current map, color differential and root compatibility remain separate.

The [finite-mode construction](../work/finite-mode-curvature.md) supplies the corresponding physical omitted channels. For any finite current horizon, adjoin contractions \(\partial h_s=1_s\) of omitted grade objects. The words \(F_k(a_1,\ldots,a_k)=Ea_1h\cdots h a_kE\) give integral composition homotopies in every length, including the exact first Hochschild correction. On the branch \(V_2=K\omega\), \(n\ge3\), write \(\nu=\kappa/m\) with \(\kappa\) a unit. Actual conformal creation and annihilation arrows \(a,b\) satisfy \(ab=m^{-1}uB(v,-)\) and \(ba=(\gamma/m)1_{A_2}\), for a minimal pair with \(B(v,u)=\gamma\). The integral gauge

\[
\mathcal G=(1+te^m a)(1+t^{-1}b)
\]

has flat ambient connection but compressed critical curvature with normalized trace

\[
\frac1\gamma\operatorname{Tr}F_P
=e^{m-1}de\wedge d\log t.
\]

The reference grade has the opposite curvature. The branch transition is the actual creation operator \(1+ta\), and the integral reference cycle \((ba)\chi(g)\) supplies normalized logarithm \(m^{-1}d\log g\). Subtracting the critical connection gives a strict branch-zero rational form \(\mathcal T_m\) with

\[
d\mathcal T_m=-e^{m-1}de\wedge d\log t,
\qquad
\mathcal T_m\bmod\Omega^1
=\frac1m(d\log g-e^m d\log t)\bmod\Omega^1.
\]

Thus actual mode products realize the prescribed divided nodal curvature. The [derived-grade trace criterion](../work/derived-grade-trace.md) shows why contracting the reference grade does not cancel the selected phase: a trace descends exactly when it kills the returning-channel ideal, whose actual conformal return detects the full normalized obstruction. Multiplication by \(\kappa d_n\) gives the desired scalar value, but uncolored canonical coevaluation carries the factor \(\delta/\gamma\). The following actual colored construction removes that loss without asserting a native cancellation.

On the same conformal-line branch, the [canonical mode calculation](../work/canonical-mode-coevaluation.md) uses the actual cotangent color \(U=A^\#\), so \(U_n=P^*\) for \(P=A_n\). Dual-colored creation and annihilation give

\[
\sum_i B_{p_i}^{U}\widehat B_{p^i}^{\dagger}
=\nu\epsilon\,\iota_P,
\qquad
\sum_i\widehat B_{p^i}^{\dagger}B_{p_i}(\omega)
=n^2d_n\epsilon\omega^\vee,
\quad \omega^\vee=\omega/(12n).
\]

These are actual mode identities, with one factor \(d_n\) and no Gram denominator. The reference path module has generator \(e_{\rm ref}\) representing \(n^2\) times the map \(\omega\mapsto\epsilon\omega^\vee\); its selected coefficient is \(r_{\rm can}=\lambda d_n e_{\rm ref}\), with \(\tau_{\rm ref}(e_{\rm ref})=\nu\) and \(\tau_{\rm ref}(r_{\rm can})=\mu=\lambda\nu d_n\). This coefficient trace is external; the ordinary cotangent operator trace is zero.

The [colored connecting map](../work/colored-coefficient-connecting-map.md) constructs an all-degree mixed trace from the physical colored critical operator bar, using its actual bimodule \(\nu\operatorname{End}_R(P)\). It commutes with faces, cyclic rotation and degeneracies and sends canonical coevaluation to \(d_n e_{\rm ref}\). The original free degree-two resolution of \(R/m^2R\) maps into the full scalar coefficient target by

\[
s_2\longmapsto r_{\rm can}\otimes U_m[2],
\qquad
s_3\longmapsto m r_{\rm can}\otimes\widetilde X_m[2].
\]

The specified nullhomotopy of \(-m\Gamma\) is \(-r_{\rm can}\otimes\widetilde X_m[2]\), so its reduction retains the original nodal and deck cycle. The secondary trace is exactly \(\mu\). The uncolored isogeny inequalities above do not apply to this different coefficient target.

There is an exact obstruction to lifting this attachment back through the color. For the nodal scalar ring \(S\), the component with one color in \(S[y]/(y^2)\) has the same Hochschild complex as polynomial weight one in \(S[y]\). Euler contraction gives

\[
H_0\bigl(CC^-(S[y]/(y^2))^{(1)}/u^2\bigr)
\cong\Omega^2_{S/R},
\]

which is torsion free. The actual mixed trace factors through this free one-color reference bar before externalizing \(y\). Consequently a compatible lift of the selected torsion source into that physical colored operator bar would force \(\mu=0\). Scalar deck descent and canonical coefficient normalization alone do not produce it. The actual quotient color changes this calculation, as follows.

The [horizontal old-current construction](../work/horizontal-old-current-primitive.md) first resolves a concrete state-labelled comparison. For an integral dual lift \(v\in U_k\), the allowed old current

\[
O_v=z^k Z'(z,Q)\epsilon v\,dz
\]

has main vacuum action \(-(T+k)\bar v\), zero auxiliary vacuum action and its prescribed old-node behavior. With the central old scalar current \(E_d\), the actual chain \(C_0(v)=-[E_d,O_v;\mathbf1\otimes\mathbf1]\) satisfies

\[
bC_0(v)=-i\Omega(v),\qquad \nabla_t C_0(v)=0
\quad(v\text{ constant}).
\]

It converts the old-face filling problem to the absolute endpoint problem while retaining the difference as an old relative class. Integral Hasse derivatives of \(Z\) similarly provide horizontal two-current primitives for every divided-translation relation. Their full mixed homotopies exist on the integral lift source. Extending them over the actual torsion resolution \(C\to U\) still requires explicit degree-three fillers \(br(c)=p_0(c)\) for the retained lift cycles.

The [old collision transgression](../work/old-collision-lift-transgression.md) supplies an actual horizontal three-field chain \(R(c)\) with

\[
bR(c)=dC_0(c)\qquad(c\in C).
\]

Its full old scalar path has differential \(d\) in positive even degrees and zero in odd degrees; adjoining one dual current gives an explicit mapping cone for \(T+L_0\). The integral lift period remains present, so this proves the denominator-scaled lift homotopy, not the unscaled filler. The scalar state-product diagonals of these kernels still require comparison with ordinary bar products.

The [colored current action cone](../work/colored-current-action-cone.md) gives a separate integral contraction of the actual one-color current module bar onto the cone of the dual-current action. Its finite perturbation construction requires no PBW-flatness hypothesis and retains integrated \(\epsilon C\), auxiliary \(\epsilon U\), and the old source. A lift-change cycle retracts to \((0,\zeta_c)\); its filler exists exactly when

\[
\beta y=-\zeta_c,\qquad \beta x=-\mu_{\mathrm{act}}y,
\]

where \(\beta\) is the ordinary module-bar differential and \(\mu_{\mathrm{act}}\) the actual dual action. These are two successive homology obstructions. The absolute endpoint instead retracts to \((\xi_\sigma,0)\), and is a boundary exactly when \([\xi_\sigma]\) lies in the image of \((\mu_{\mathrm{act}})_*\) on \(H_1\). These criteria and the explicit filler-lifting algorithm are actual; their universal vanishing is not proved.

The [divided-translation endpoint construction](../work/divided-translation-endpoint-filler.md) supplies actual global old currents whose vacuum action is

\[
T^{[r]}v-\binom{-\mathrm{wt}(v)}r v.
\]

Their module-bar chains fill the corresponding scalar Cauchy endpoints. For the selected state \(w=\lambda\omega/d\in U_2\), with \(dw\in C\), the absolute endpoint reduces to \((-1)^{n-2}(n-1)f\sigma_w\). Its displayed cyclic coefficient has annihilator \(((d):(n-1))\), and \(d\mid(n-1)\) gives an actual unscaled ordinary-bar endpoint filler. Subtracting the old-face primitive preserves the original relative source. The torsion-resolution period \(-dp_\sigma\) remains and retracts to an explicit divided-current action cycle; its second action-cone filling is still needed. No premise that the whole \(V_2\) is the conformal line is used.

The [full Tate stress reduction](../work/full-tate-stress-lift-reduction.md) gives a further actual geometric relation. Integral functions \(P,V\) satisfy \(DP=-P-2V\) and \(DV=V-3P^2+AP+B\); their Wronskian identity isolates \(-c_4P\), where \(c_4=1-48a_4\) is a formal unit. Applied to the actual label \(c=m\omega/\kappa\in C\), this expresses the selected stress cycle using scalar periods, scalar and translation-null current labels, and one specified nonvacuum coefficient action. A nodal integral combination cancels the scalar period, but retains its scalar derivative, raw translation-null label and nonvacuum term. Vanishing zero-mode action alone does not erase any of these raw current labels. The calculation reduces the universal filler problem without solving it.

The [global unary construction](../work/global-unary-stress-filler.md) now supplies genuine integral geometric chains filling both null terms. In the ordinary Spencer complex, the actual global zero-form \(\mathsf u_v(h)=\epsilon v z^{\mathrm{wt}(v)}h\) has differential \(J_{\epsilon Tv}(h)+J_{\epsilon v}((D+\mathrm{wt}(v))h)\). These primitives extend through the full node and deck comparison. With \(e=E_d\), their ordered external products satisfy

\[
d\bigl(-\mathfrak v[e|u]-\mathfrak v[u|e]\bigr)
=A_2(\mathfrak v;e,\nabla u).
\]

The actual scalar and state primitives therefore remove the two displayed null terms without declaring their labels zero. After the integral nodal scalar-period cancellation, the remaining boundary is

\[
-\lambda q_0(c)+210\lambda
A_2\!\left(i_1((T+2)\omega);E_d,
J_{\epsilon c}\!\left(Px(6x^2-5)\right)\right).
\]

The fixed-root coefficient is not an integrated-field unary boundary. The [nonvacuum detector](../work/nonvacuum-stress-transfer-obstruction.md), \(\Pi(k_g\otimes T^{(r)}\omega)=k_{\binom{D-2}{r}g}\), is integral on all actual finite divided translates and kills every diagonal holomorphic-stress action. On the full-Tate coefficient remainder it gives \(k_{DV}\ne0\), witnessed by its action on the retained auxiliary \(\epsilon U\). Thus that sector cannot furnish a filler, even for the actual scalar multiple \(30\lambda\). Pole-current actions, other coefficient states and native collision relations remain available.

The [old unary source calculation](../work/old-unary-source-period.md) retains the primitive kernel. It is \(\mathcal S\epsilon\mathbf1\) for \(U\) and \(d\mathcal S\epsilon\mathbf1\) for \(C\). Constant-term normalization gives an integral right inverse on the actual connection image, strictly compatible with \(C\hookrightarrow U\). The unary source cone retains a scalar \(\mathcal S/d\mathcal S\) in degree two after the integrated-field shift. This normalization is not pole-stress equivariant: its defect is \(-am\Lambda(f,h)\epsilon\mathbf1\), with

\[
\Lambda(P,V)=\sum_{k\ge1}\frac{k^4(k^2-1)}6
\frac{Q^k}{(1-Q^k)^2}=8Q^2+108Q^3+656Q^4+\cdots.
\]

At three this can survive on the original scalar torsion source; for this particular pair its coefficients are divisible by four at two. The unary chains preserve the old period and free root resolution, but no ordinary-current-bar or native cyclic comparison for them has been constructed.

The [full Tate coefficient action](../work/full-tate-coefficient-action.md) computes every marked output of the actual \(P\)- and \(V\)-stress currents through quadratic conformal states. Their vacuum returns on \(K_0\omega=(T+2)\omega\) are \(8\lambda\kappa H_4\) and \(-4\lambda\kappa H_4\), where \(H_4=Q^2(1+O(Q))\). Their indicated linear combination cancels that return, but retains nonvacuum outputs. More generally, the [old pole theorem](../work/old-pole-vacuum-return.md) proves that every allowed old stress current preserves positive-weight coefficients modulo \(Q^2\), in every state weight. The full old function algebra gives this uniform bound, rather than a bounded pole search. The kernel \(PV\) attains the exact vacuum-return ideals \(\lambda\kappa Q^2S[[Q]]\) on \(\omega\) and \(2\lambda\kappa Q^2S[[Q]]\) on \(K_0\omega\). Its actual three-current boundary retains all positive coefficient outputs, the geometric bracket and the raw unary term. These relations do not permit division by \(Q^2\) or fill the unscaled coefficient cycle.

The [nodal old-period theorem](../work/nodal-old-scalar-period.md) supplies a separate all-current detector. For every actual \(I\)-label of weight \(k\), nodal regularity bounds its main modes by \(k-1\), so no positive coefficient can return the vacuum. Vacuum projection to \(S/dS\), followed by the scalar node-residue character normalized on the allowed generator \(E_d\), is therefore a closed module-bar functional. It takes \([E_d;\epsilon\bar{\mathbf1}]\) to one and kills ordinary unary images. This old class has exact annihilator \(dS\) at the node and \(dR\) among constant scalars before specialization. No \(Q\)-torsionfreeness or extension of the detector through arbitrary old collision chains is asserted.

The [old collision-period theorem](../work/nodal-old-collision-period.md), with its [vacuum residue calculation](../work/nodal-collision-vacuum-residue.md), extends that detector over every specified degree-two old residue-collision generator with ordinary \(I\)-labels. Marked contractions need only be bounded on both node branches; they need not descend to a single old global current. For two positive labels, the fused scalar residue vanishes by an integral binomial identity for arbitrary admissible pole order. Ordinary unary faces, the free coefficient resolution and paired full sewing faces remain. The constant annihilator is still exactly \(dR\), and the relative root cycle remains nonzero in this enlarged old-source scope. This is not an identification with the complete derived chiral pushforward and does not prove \(Q\)-torsionfreeness.

The [full-mode calculation](../work/old-mode-transgression.md) independently gives \(J((T+k)v)=[L_0,J(v)]\) and the labelled bar primitive \(J(v)[E_d|L_0]-J(v)[L_0|E_d]\). It has no omitted-grade correction at the finite horizon and vanishes after critical compression. It therefore does not generate the canonical two-path return. A coefficient vacuum cannot be replaced by the operator identity without matching the actual creation action.

The [physical colored resolution](../work/physical-colored-source-resolution.md) supplies a new actual map before that compression:

\[
P\otimes[C_n\longrightarrow U_n]\longrightarrow
[C_2\longrightarrow U_2],
\qquad p\otimes w\longmapsto\nu B(w,p)\omega.
\]

On the local-unit branch, the grade-two lattice is \(C_2=R\omega\); the physical reference state \(y=\nu\omega\) has exact order \(m\) in \(U_2/C_2\). Its free state resolution is \(Rh\xrightarrow{\,my\,}Ry\). In the internal-color differential graded reference algebra, the terms \(Dy=uBy\), \(Dh=my+uBh\) are retained. Since the full deck cycle is \(U_m=uY_m^{\rm full}\), the actual first-jet chains

\[
z_r=r\,y\star U_m,\qquad
w_r=r\,h\star U_m,\qquad r=\lambda d_n
\]

obey \(Dz_r=0\), \(Dw_r=mz_r\pmod{u^2}\). An explicit free resolution of all eight cells in the finite collision diagram then maps to this bar, preserving its displayed relations and period \(\mu\). This is a finite diagram map; it is not yet induced by a functor on every actual current and collision.

Its relation homotopy has a precise remaining defect. The prescribed scalar Tor chain would use \(r y\star\widetilde X\), whose differential is

\[
mz_r+r uBy\star\widetilde X.
\]

After quotienting the color and restricting to the node, every possible first Connes correction has class

\[
dy\wedge(r x_m-df),
\qquad
x_m=d\log g-e^m d\log t.
\]

Its vertical logarithmic residue at \(g=0\) is \(r\,dy\), so it cannot vanish when \(\mu\ne0\). The actual torsion reference therefore removes the earlier torsion-free obstruction but retains a new, explicit obstruction to the prescribed Tor comparison. At the relevant even dyadic weight, the reference path already lies in \(C_2\); it cannot carry a nonzero selected trace after this quotient. The full root kernel is retained on the actual cone of multiplication by \(d\) on \([C\to U]\). Additional physical relations must supply the necessary boundary without changing these connecting data.

The [canonical return homotopy](../work/canonical-colored-return-homotopy.md) now gives an actual operator-bar relation \(bq=s-r_H\) between the selected critical return and its conformal reference. Its shuffle–Connes homotopy transports the logarithmic color class. On the relevant even dyadic branch the reference has zero quotient action, so that image has an actual filler in the quotient-color mode bar. A faithful operator resolution retains a coefficient chain \(h_H\) with \(\partial h_H=r_H\); for \(k=q+h_H\),

\[
dk=s,\qquad
D(k\star\widetilde X)
=s\star\widetilde X+uBk\star\widetilde X-mk\star U_m.
\]

The full scalar deck and Tor terms are retained. The normalization cost is exactly \(\tau(r_H)=\mu\): extending the prescribed closed trace across this coefficient relation would already require \(\mu=0\). The existence of the operator filler therefore does not establish the needed trace extension, nor identify free integrated color with quotient coefficient color.

The [lattice word-trace calculation](../work/lattice-word-trace.md) makes this distinction explicit. Modulo integral scalars, a trace descends through discarded \(C\)-label words only if each such returning word has integral trace; an actual even dyadic conformal word violates this condition. On the faithful critical operator quotient, the prescribed trace on \(\nu\operatorname{End}(P)\) descends exactly when \(C_n=P\). Whenever a chosen larger quotient does admit the cyclic coefficient trace, the Hochschild cocycle

\[
\operatorname{Res}\tau\bigl(a_0\,\delta_{\mathrm{color}}a_1\,
\partial_g a_2\bigr)
\]

still evaluates the logarithmic color class to \(\mu\). Additional operator relations cannot discard that period while preserving this trace. A native comparison must retain the fused OPE face, free color and relative source data.

The [native face cochain](../work/native-face-relative-period.md) now represents the original degree-two period directly on the actual relative current complex. Its coefficient functional uses the vacuum part of the actual current action paired against the chosen state; its coboundary retains the ordinary product defect, mixed dual action and fused face. Correcting the old-source functional gives a closed relative cochain cohomologous to the original source detector, with value \(\mu\) on \(\Gamma\). The construction retains free integrated \(C\)-lift chains and the full deck and root Tor data. Normalizing it on the selected conformal line does not remove its correction on other states or prove \(\mu=0\).

The separate [state-action counterterm](../work/relative-state-counterterm.md) has a precise limitation. The actual action determines \(\phi_1=-\phi_0be\), giving a finite cyclic cocycle, but the full cocycle is explicitly exact. Its leading value \(\mu\) is cancelled by the higher boundary value \(-\mu\). Thus this counterterm is not a replacement for the nonzero degree-two relative detector. The relative representative and the cyclic correction solve different parts of the comparison; combining them into the required native cyclic map remains open.

The [prescribed relative Connes theorem](../work/prescribed-relative-connes-class.md) identifies the additional datum. Let \(\rho\) retract the native Hochschild complex onto the actual module bar, with Hopf section \(J\), and let \(p\) be the prescribed native primitive of the original source. Its component \(\eta=p-J\rho p\) is a cycle in \(\ker\rho\). A source-compatible first cyclic extension must retain

\[
Z=-a\Gamma=[a\eta].
\]

Ordinary fillers lying in the Hopf section have \(\eta=0\), so they cannot supply a nonzero prescribed connecting class. This does not prove that every native kernel component vanishes.

The [source-lift calculation](../work/source-lift-connes-obstruction.md) separates two exact obstructions to nullhomotoping the actual module-bar source map: its endpoint class, then a free-\(C\)-lift class in \(\operatorname{Ext}^1(T,H_2\mathcal B)\), represented on Smith factors by \([a_i h_i]\bmod a_iH_2\mathcal B\). An explicit actual action cochain on the resulting cyclic source extension evaluates the first Connes obstruction to \(\mu\); on a three-bar its physical value is \(\tau_x(a)B(X_yu,h)\). This records the fused action defect and prescribed normalization. The construction does not supply the missing native \(\eta\), or prove the original period zero.

The [integrated-tail theorem](../work/integrated-tail-kernel-class.md) identifies all parts of that kernel. Let \(\mathcal D=C_\bullet(\mathsf A,\mathsf M\otimes\mathsf A)\) be the coefficient-root bar, \(\mathcal B\) the current module bar, and \(\mathcal K=\ker(\pi:\mathcal D\to\mathcal B)\). Literal integral Euler identities give \(1-ir-Bire=bE+Eb\), hence

\[
H_2(\ker\rho)\cong
H_2(\mathcal K)\oplus H_1(\mathcal B)\oplus H_1(\mathcal K).
\]

The two coefficient-tail summands are additional to the familiar \(BJ\) summand. The actual old logarithmic dual current gives a cycle
\(\eta_{\log}=B((\mathfrak v\otimes K_{\mathbf1})[E_d])\)
in the last summand, with \(\rho\eta_{\log}=\rho e\eta_{\log}=0\). Its \(d\)-multiple retains the free integrated label \(K_{d\mathbf1}\). The new full nodal detector below proves survival under all allowed ordinary and dual current-bar relations. By contrast, an actual color-transfer boundary kills the relevant denominator multiple of the simpler auxiliary-coefficient tail candidates.

The [native root calculation](../work/native-root-scalar-lift.md) constructs an actual geometric counterpart:

\[
\mathcal R_1=(Q(\mathbf1),-[E_d;\epsilon\bar{\mathbf1}]),
\qquad d\mathcal R_1=(Q(d\mathbf1),0).
\]

The preceding old detector proves \(\mathcal R_1\ne0\) in the cone with the specified ordinary old source. Its free-label multiple is not declared zero. Mapping the scalar unary Moore generator to this cycle requires an actual degree-three filler of \(Q(d\mathbf1)\); matching scalar values does not supply it. The marked derivative is also exact: \(D_tL_t=P(t)-P(x/t)\), so \(D_t\mathcal R_1\) is an actual external product of ordinary currents. A compatible native comparison would make its retraction-kernel component horizontal. Neither this compatibility nor the shared free-label relation identifies \(\mathcal R_1\) with \(\eta_{\log}\), and the original \(\Gamma,Z\) still have to be preserved.

There is now an actual obstruction to that particular target. The [two-mark sphere functionals](../work/nodal-two-mark-coefficient-functional.md) retain the auxiliary transport \(t^{L_0}\):

\[
\Phi_1(a\otimes b)=
\operatorname{vac}_{\epsilon\mathbf1}
Y_W(a,1-t)t^{L_0}b\pmod d,
\qquad
\Phi_0(a\otimes b)=
\operatorname{vac}_{\mathbf1}
Y_W(a,1-t)t^{L_0}b.
\]

They satisfy the Ward identity for every allowed new nodal ordinary and dual current. Together with the actual scalar node characters, \(\Phi_1\) detects the old scalar cycle even in the full new current module bar. The [root comparison obstruction](../work/root-collision-bar-obstruction.md) follows: an absolute image of \(Q(\mathbf1)\) preserving its prescribed current boundary would fill this nonzero class after the actual retraction. Such a map cannot exist, even after a chain-homotopic change of the current comparison. A full sewing comparison regular at the node is excluded by specialization. An arbitrary total relative-cone assignment can evade the condition by using shifted old cells, but does not compute the geometric collision or preserve its origin.

The color-zero functional simultaneously extends the logarithmic-tail detector to the full nodal current bar and its old-relative quotient. Its values on \(\eta_{\log}\) and \(d\eta_{\log}\) are \(k\) and \(dk\) in the torsionfree ring \(S_0[e,k]\). Thus this tail has infinite \(R\)-order and cannot alone carry a class satisfying the prescribed finite torsion relation \(Z=[a\eta]\). Other actual components would have to cancel its free detected value. Positive sewing multiples are invisible to this nodal test and remain open. A viable comparison must retain additional fused multiplication in its target, or justify a restricted positive-sewing source with all original free-lift and connecting relations.

The [root unit homotopy](../work/root-unit-collision-homotopy.md) now supplies an actual degree-three relation in a specified enlarged old-relative collision diagram. For scalar labels \(q\mathbf1,d\mathbf1\) and free dual label \(\epsilon v\), the genuine three-field kernel \(K(x,y)L(y,z)\) has all faces

\[
b\mathscr R_{q,d}(v)=dQ_q(v)-iT^{\mathrm{old}}_{q,d}(v),
\qquad b_OT^{\mathrm{old}}_{q,d}(v)=dE_q(\bar v).
\]

Thus, with \(\partial(y,o)=(by+io,-b_Oo)\),

\[
\partial\bigl(\mathscr R_{q,d}(v),+T^{\mathrm{old}}_{q,d}(v)\bigr)
=d\bigl(Q_q(v),-E_q(\bar v)\bigr).
\]

For \(q=d,v=\mathbf1\), this fills the free scalar multiple \(Q_d(d\mathbf1)\). The old two-field collision is an explicit source generator; it is not an ordinary antisymmetrized current bar. The old period still detects the root class, whose constant annihilator in this enlarged diagram is exactly \(dR\). This does not establish order \(d^2\) for the original native class before enlargement.

The [scalar state-bar calculation](../work/scalar-state-bar-period.md) gives a finite target retaining genuine multiplication. Its augmented actual scalar ideal has

\[
e^2=de,\qquad ev=ve=dv,\qquad v^2=0,
\]

and the closed-loop coefficient bar satisfies \(b(n[v|e])=m[e]\) and \(b(n[v|e|e])=m[e|e]-dn[v|e]\). With the unchanged ordinary scalar source its relative degree-two homology is \((R/d^2)[\Gamma]\oplus(R/d)[L]\), with explicit detectors. Including the old fused two-cycle \(m[e|e]\) kills \(d\Gamma\) and leaves \((R/d)[\Gamma]\oplus(R/d)[L]\). These exact orders belong to that model, not automatically the native complex. In its genuine square-zero cyclic completion, the first Connes obstruction retracts to the still nonzero \(\Gamma\). Open paths, closed loops and marked derivative faces remain distinct. The new scalar filler therefore cannot be used while assuming that the original nonzero class represented by its killed multiple was preserved.

The [selected-lift comparison](../work/selected-lift-source-change.md) now computes the original free-lift path itself. With the original endpoint map \(r\), a genuine three-field identity gives the following formulas, the second when \(dv\in C\):

\[
d\widehat P(v)-T_2(v)+d\Xi(v)=\partial R_P'(v),
\qquad [P(dv)]=[T_2(v)-C_0(dv)].
\]

The actual endpoint map preserves the original free relation lattice. Adjoining the displayed old collision kills its correction cycle, but the original selected relation maps to \(T_2\), which is not automatically zero. Thus the earlier \(Q\)-root filler cannot be substituted for the prescribed \(P\)-lift. All main free coefficients, auxiliary colors and marked kernel derivatives remain in this identity. When \(dt\) belongs to the original free relation lattice, the corresponding geometric root has a \(d^2\) upper annihilator, without a general exact native-order assertion.

The [scalar source-change fiber](../work/scalar-source-change-fiber.md) supplies an explicit deformation retract preserving the ordinary old source. If \(S\) is the cofiber of the ordinary-to-fused old map, the corrected target is the fiber of the fused relative target's connecting map to \(S[1]\). In the actual scalar model its first surviving relation is

\[
d\widehat\Gamma-\partial H_3=(0,\tau_2),
\qquad \partial c=du-z,
\]

where \(z\) maps to the original nonzero relation \(Z\). The apparent Moore relation \(du=0\) would discard this term. The correction has explicit genuine mixed-complex maps; it is not yet a full non-scalar geometric or connection-compatible comparison.

The [cyclic connection transfer](../work/cyclic-connection-transfer.md) removes a separate formal uncertainty. Given an actual integral contraction \((i,p,h)\) from the current bar to a state-labelled collision complex, its full cyclic differential has coefficients \(B_r=(-1)^{r-1}pB(hB)^{r-1}i\). Explicit integral connection homotopies and absolute-parameter comparison maps follow in every cyclic order. The contraction and its source-compatible connection homotopy remain substantive inputs; the preceding obstruction excludes the prescribed full root source in the current-coefficient target. In particular the absolute Cartan cap cannot be applied to relative marked-parameter bars: \(1|t=0\) there, whereas its cap would be \(1\). These formulas cannot bypass the color residue or replace the missing native state-product map.

The [root transport correction](../work/root-transport-resolution.md) separately makes the four-point scalar kernel elliptic in every marked point, with its explicitly changed old-current face. Direct rotation of the allowed state labels still has discrepancy \(dU/d^2U\cong U/dU\); passing to torsion coefficients retains the corresponding Tor kernel. Scalar ellipticity therefore does not provide the missing integral root operation or erase the old source.

At two, the [selected exterior comparison](../work/selected-exterior-comparison.md) transfers the relative perfect endomorphism through the actual critical row module, retaining rank \(d_n\), without a Gram-unit premise. A finite integral mode filter gives a swap-invariant tensor-square state whose trace on the actual alternating module is \(c_2(\mathcal K^\circ_n)\). Its perfect dual is an invariant-tensor quotient; choosing alternating dual states instead would introduce a factor two. The actual quotient OPE and collision relation preserve the second bit. They transport it without annihilating it. Nulling the full relative endomorphism class is impossible even modulo two; only its selected length-two characteristic data are a viable cancellation target.

The [actual circle ambiguity](../work/selected-circle-characteristic-ambiguity.md) now determines when trace-preserving localized circle boundaries can change that second bit on the odd-\(n\), \(n\ge3\), conformal-line branch. Over an unramified dyadic DVR, invariance is equivalent to residual rank at most one for the normalized pairing \((n/12)B\). Rank at least two gives a literal rank-two idempotent circle boundary preserving the first bit and changing the second by one. The exact correction has polarization \(\operatorname{Tr}(CD)\); a selected chain must retain this quadratic term.

In the even-rank branch, the [canonical Arf reduction](../work/selected-arf-plane.md) removes the trace-zero diagonal from the doubled finite endomorphism carrier and leaves the marked plane

\[
q(t,s)=2\nu\bigl(t^2+st+(d_n/2)s^2\bigr),
\qquad q(0,1)=\nu d_n\pmod R.
\]

Its binary Arf invariant is the missing second bit. When \(d_n\equiv2\pmod4\), adjoining a third root of unity makes the plane metabolic while preserving its nonzero marked value; Frobenius exchanges its two isotropic lines. Thus unrestricted scalar-extension-compatible metabolicity cannot prove the desired vanishing. The reduction is a finite carrier construction and has not been promoted to the full native sewing complex.

The [adjoint chain construction](../work/adjoint-arf-chain.md) realizes this reduction in a strict Chevalley complex for the actual critical commutator action. Its mark is a split surviving class. Extending to actual creation and annihilation arrows introduces the precise crossed term \(rXc\), and on circle operators its polarization is \(\operatorname{Tr}(CD)\). Thus adjoint equivariance alone does not make the marked reduction compatible with the full native product.

There is nevertheless a concrete [trace reflection](../work/selected-reflection-obstruction.md), \(F(X)=X+\operatorname{Tr}(X)I\), which for \(d_n\equiv2\pmod4\) preserves the selected quadratic value and both bits, fixes the selected operator, and induces the required plane involution exchanging the Frobenius-conjugate isotropic lines. Its multiplicative defect on traceless inputs is exactly \(\operatorname{Tr}(XY)I\). Under the stated normalized-pairing rank hypothesis, actual circle operators realize this defect as the critical identity. Therefore higher homotopies cannot turn this reflection into an algebra map on the unchanged physical zeroth algebra. A relative native construction would have to retain that central correction while preserving the mark; merely making the unit a boundary in a unital differential algebra would collapse the whole algebra.

The [determinant twist](../work/determinant-twist-relative-order.md) gives such a physical relative construction without killing the central defect. Actual filtered tensor states act on \(P\otimes\det P\) by \(X+\operatorname{Tr}(X)I\); this sector has rank \(d_n\) and grade \((d_n+1)n\). The defect is a genuine second operator corner. Actual determinant states couple the two corners with return scalar \(h=d_n!\det B_P\), and their energy-weighted traces retain the selected marked phase. Replacing that return by a unit while preserving these traces requires the missing divisibility; the return cannot simply be normalized away.

The [selected quadratic bar extension](../work/selected-quadratic-bar-extension.md) separately puts the crossed and diagonal terms in one explicit label complex. On the actual trace-even operator labels modulo two, the additive cocycle

\[
c(X,Y)=\sum_{i<j}(x_{ii}y_{jj}+x_{ij}y_{ji})
\]

has diagonal \(c_2(X)\) and commutator \(\operatorname{Tr}(XY)\) on the trace-zero subspace. Its \(2\nu\)-weighted extension evaluates the marked cycle \([I|I]\) to \(\nu d_n\). The restriction to that order-two mark is precisely \((d_n/2)\) times the Bockstein for the half-to-quarter coefficient extension. Allowing quarter-valued primitives kills this restriction but retains any nonzero global crossed commutator. This is an additive bar construction, not a Lie two-cocycle or a full native collision map. Its comparison with the determinant-coupled physical source remains open.

The [physical determinant-jet calculation](../work/physical-determinant-jet.md) now realizes the quadratic extension on an actual rank-two circle channel. For traceless matrices \(X=\begin{psmallmatrix}a&b\\c&a\end{psmallmatrix}\), \(Z=\begin{psmallmatrix}d&f\\g&d\end{psmallmatrix}\) modulo two, the noncyclic evaluator \(\lambda(W)=\operatorname{Tr}(e_{11}W)\) pushes the unit-jet cocycle \(XZ\) to

\[
\lambda(XZ)=ad+bg,\qquad
\lambda(X^2)=c_2(X).
\]

Its marked rank-two identity has the required order-four lift. Ordinary trace instead gives a split extension, and determinant-one normalization absorbs the selected phase into the second unit jet. There is no single linear evaluator producing the required quadratic diagonal on every actual channel when three orthogonal rank-one idempotents are available: their pair sums \(f_{12},f_{23},f_{31}\) add to zero, while each would require evaluator value one. This is a concrete coherence obstruction to that gluing prescription, not a prohibition on every higher native construction.

The [evaluator Steinberg calculation](../work/determinant-evaluator-steinberg.md) retains the actual determinant return \(h=d_n!\det B_P\) in the physical two-corner order. Its Gauss relations use \(1+hab\) and \(1+hba\); the energy-weighted logarithmic diagonal is

\[
-\nu d_n\sum_{j\ge1}\frac{(-1)^{j+1}h^j}{j}
\operatorname{Tr}((ab)^j).
\]

Every coefficient is integral in the stated dyadic scope. The conductor prevents these cross-arrow words from producing the desired central sign modulo \(h\), and stable elementary commutators retain the same factor \(h\). The displayed commuting dual-number self-symbol vanishes in relative \(K_2\), while a uniform divided-return regulator contradicts a zero Dennis–Stein symbol on an actual trace-one channel. These statements exclude those particular repairs; they do not prove general relative \(K_2\)-vanishing.

The [physical Clifford construction](../work/physical-clifford-channel-coherence.md) now solves a nontrivial part of that coherence problem. On an actual unimodular normalized-pairing block of rank \(r\), integral conformal creation and annihilation words satisfy \(c_i^2=a_i^2=0\), \(a_ic_i+c_ia_i=1\). On their actual tensor sector,

\[
\Gamma_i=\left(\prod_{j<i}(1-2c_ja_j)\right)(c_i+a_i)
\]

obey the Clifford relations. Even binary diagonal labels then realize the quadratic cocycle by actual operator products. Their rank-two edge lifts form the quaternion triangle with coherent four-channel and higher products. For even \(r\), the volume lift has square \((-I)^{r/2}\), retaining the selected value \(\nu r\). The auxiliary sector has rank \(2^r\), and its energy-changing volume operator is not substituted for an index on the original critical grade.

The [permutation construction](../work/marked-permutation-coherence.md) gives balanced physical occupation swaps and a strict symmetric-group action. Its inversion cochains preserve that marked square; odd permutations change the chosen volume lift by the central sign. For a full even block of rank at least six, no coherent additive change makes that chosen lift fixed under every permutation. This orientation obstruction persists even when the selected square is trivial, so it is stronger than the required arithmetic condition. A separate actual determinant return through the conformal reference has coefficient one, but its energy-weighted commutator is \(r(n-2)/12\equiv\nu r\pmod R\). The original nonunit vacuum evaluator remains unchanged. Binary diagonal coherence is therefore physically realized; extension to the full native state and collision source remains necessary.

The [exterior energy transgression](../work/exterior-energy-transgression.md) extends the actual calculation to arbitrary state matrices on a unimodular normalized critical block. Ordered row channels give a bar chain with

\[
b\mathscr H_2(X)=\bigwedge\nolimits^2X-c_2(X)e_{\omega\otimes\omega},
\qquad
\tau_H(b\mathscr H_2(X))=2\nu c_2(X),
\]

and crossed term \(2\nu\operatorname{Tr}(XY)\). The actual singular OPE supplies the fused face, and torus cyclicity retains the energy factor \(q^{2n-4}\). The original vacuum return contributes \((12n)^2\), which loses the selected phase; a nonunimodular channel similarly retains its conductor. These are actual state and collision identities, with no assertion that the energy-weighted trace is closed on their boundaries.

The [full matrix Fock construction](../work/physical-fullmatrix-fock-root.md) also realizes the entire binary matrix cocycle, and every finite \(\mathbb F_2\)-coefficient subspace, by physical Clifford and Pauli words under the stated channel hypothesis. A fixed-energy tensor encoding is available. An actual four-root word gives \(\operatorname{diag}(1+t,(1+t)^{-1})\), cancelling the determinant second jet but retaining the quadratic bar square. Thus neither root transport nor the added auxiliary carrier supplies selected-phase cancellation; the original vacuum evaluator and native comparison remain substantive.

The [torus stress counterterm](../work/torus-stress-counterterm.md) constructs the missing fused stress-return state in this channel. With energy difference \(\Delta=2n-4\) and conductor \(\beta\), the actual torus boundary is \(\beta(\bigwedge^2X-q^\Delta c_2(X)e_L)\). Differentiating its trace requires the counterterm \(-q^\Delta W_X\), where \(W_X=\Delta\beta c_2(X)e_L\) is an actual integral state. The two energy-trace contributions cancel exactly, with full crossed polarization \(\operatorname{Tr}X\operatorname{Tr}Y-\operatorname{Tr}(XY)\). Conjugating the categorical cyclic bar by \(q^H\) also supplies a compatible connection \(D+H\) on the energy-shifted integral path lattice. This is not yet a comparison with the original unshifted old-current source, and the original vacuum return still carries \(\kappa^2\).

The [Euler Bockstein calculation](../work/old-return-euler-bockstein.md) identifies the arithmetic cost of the cancellation. If \(T_2=(\frac12R)/R\), \(T_4=(\frac14R)/R\), and \(r_X\) is the conductor-weighted quadratic coefficient, the required old primitive is

\[
\gamma=\frac{r_Xq^{2n}}{12}\in T_4[[q]],
\qquad D\gamma=2\nu r_Xq^{2n}\,d\log q.
\]

For odd \(n\), its derivative is a nonzero Euler cohomology class over \(T_2\) exactly when \(r_X\notin2R\). The quarter-valued primitive kills it, whereas half-valued coefficients retain the selected obstruction. The exact old connection condition \(rDf\in4R[[q]]\), applied to the required shift \(f=q^\Delta\), holds precisely when that phase is already zero. A period-preserving map from the original \(\Gamma\) to this quarter-valued coefficient has even coefficient and kills its prescribed connecting class. Equality of torsion orders therefore does not identify the original degree-two source with this new degree-zero primitive.

The [original-row placement](../work/quadratic-old-source-placement.md) now realizes the quarter primitive before changing the source. On the stated odd-\(n\) conformal-line branch, an explicit quadratic tensor \(t_X\in P\otimes U_n\) has actual return \(c_2(X)\omega/12\). If \(\mu\) is the pairing conductor, the literal lift \(4\mu t_X\in P\otimes P\subseteq P\otimes C_n\) is retained; it is not substituted for an unproved relation \(4t_X\) when \(\mu\) is a nonunit. On a full unimodular block, the selected remainder \(s=t_0-2nt_T\) has exact order four and retains its nonzero root Tor class, even when its selected scalar period vanishes. The original vacuum return still contains \(\kappa^2\).

On the stated unimodular branch, the [graded quarter extension](../work/graded-quarter-return-extension.md) puts the primitive one degree higher using the literal subcomplex \(Rc_X\hookrightarrow Rt_X\), \(c_X=4t_X\), of the original row resolution:

\[
E_2=Rt_X[[q]]\eta,\quad
E_3=Rt_X[[q]]\oplus Rc_X[[q]]\eta,\quad
E_4=Rc_X[[q]],
\qquad
d(v,c\eta)=(Dv+ic)\eta,\quad d(c)=(ic,-Dc\,\eta).
\]

An explicit homotopy on all eight original free cells produces a graph extension with a chain section back to the source. It preserves \(\Gamma\), its period and \(Z=-4\Gamma\), including the lifted \(C\)-face. The graph complex is split, so this construction itself makes no arithmetic cancellation. An actual native attachment still needs the prescribed \(h_2\), the kernel component above, and both parameter-connection faces with their mixed square.

The [pole-source transgression](../work/pole-quarter-source-transgression.md) now realizes the quarter primitive by actual old multiplication. On the odd-\(n\) conformal-line branch, \(n^{-2}L_2\) identifies the conformal and scalar coefficient resolutions while preserving their original periods. The integral old kernels \(F_r=\binom Dr Z\) satisfy

\[
\Lambda(F_2,F_4)=-5Q^2-180Q^3-2010Q^4+\cdots
=Q^2\vartheta(Q),\qquad \vartheta(0)=-5.
\]

For the actual returned state \(v_X=c_2(X)\omega/12\), an explicit CE–Spencer cycle, including its full unary face, is homologous to \(c_2(X)\Lambda(F_2,F_4)\epsilon\mathbf1/n\). Multiplication by the integral series \(Q^{2n-2}\vartheta^{-1}\) gives exactly the period \(c_2(X)Q^{2n}/12\), without inverting \(Q\). This is an actual graded source input. Its scalar Moore class has a four-relation and therefore cannot alone supply an \(\eta\) with \(4\eta=Z\ne0\). The original zero-period remainder \(s_T\), its nonzero Tor class and the conductor-sensitive row relation remain necessary.

The [Cauchy row transfer](../work/cauchy-quadratic-row-transfer.md) retains those row inputs. For the actual lift \(c_X^\mu=\frac13\sum_i v_i(X)\otimes w_i\), ordinary creation moves each \(v_i\) to the auxiliary mark and gives \(q_X^\mu=\beta\mathcal T_X^\mu+\mathcal R_X^\mu\). The residual retains every fused state \(\frac13\sum_i(v_i)_jw_i\), \(0\le j\le2n-1\), and the free auxiliary dual action. Its action-cone image is \((0,r_X^\mu[e])\), with exact remaining equations

\[
\beta y=-r_X^\mu[e],\qquad
\beta x=-\mu_{\rm act}y.
\]

The opposite-coordinate vacuum contraction is \(4\mu c_2(X)/n\), with all divided \(L_1\)-corrections retained. It is not a unit vacuum comparison, and the original tensor return still contains \(\kappa^2\). Neither this residual nor the required native source \(h_2\) has been filled.

The [nodal residual factor](../work/nodal-cauchy-residual-factor.md) makes this test exact in one lower degree. The actual ordinary node-residue character splits \(\mathfrak l=S_0e\oplus\mathfrak h\), with \(e\) central and acting by zero. An integral bar contraction then reduces the two filling equations precisely to

\[
\beta p=-r_X^\mu,\qquad
\beta q=-\mu_{\rm act}p
\]

over \(U(\mathfrak h)\). The first condition is actual diagonal-coinvariant vanishing; the second is a homology class modulo the image of coefficient one-cycles. Extra ordinary bar length cannot bypass either. The [free coefficient exchange](../work/free-coefficient-cauchy-exchange.md) constructs a closed lift before reducing the main color modulo \(C\), and fills its free \(C\)-valued action using actual old partner currents. A dual Cauchy exchange transfers the whole fused bracket to marked terms, with an explicit auxiliary correction \(w_X\); its equivalent equations are \(\beta p'=-r'_X\), \(\beta q'=w_X-\mu_{\rm act}p'\). The filled free return alone therefore cannot be used as a nonzero connecting detector.

Over full sewing the same Laurent projection fails to be a Lie character: the actual old stress commutator has scalar coefficient \(\Omega(Q)=Q^2\upsilon(Q)\), with \(\upsilon\) a dyadic unit. Its exact bar relation is

\[
\Omega(Q)r[e]=-
\beta A_2(r;a,b)+S_{a,b}(r),\qquad
\beta S_{a,b}(r)=\mu_{\rm act}S_{a,b}(r)=0.
\]

Every fused and marked coefficient return remains in \(S_{a,b}(r)\). This gives a relation on \(Q^{2n}r[e]\) without a negative sewing power, but supplies no filler of the returning cycle. Parameter derivatives of the multiplying unit and of the chains still belong to the native connection problem. These constructions preserve the original \(4\mu t_X\), \(s_T\), and root Tor; the nodal ordinary reduction does not repair the separate root-collision comparison obstruction.

The [full nodal three-point detector](../work/nodal-three-point-residual-period.md) now settles the first ordinary equation for a concrete actual row. Its cotangent vacuum matrix element retains the auxiliary coordinate transport, every fused bracket term, and the equality of primitive values at the node branches. It descends through the complete ordinary Ward and unary relations. For a literal row \(c=\sum a_j\otimes b_j\), its value is

\[
\left[-F_{\mathrm{top}}(c)\frac{z^n}{(z-1)^{2n+2}}\,dz\right],
\qquad F_{\mathrm{top}}(c)\mathbf1=\sum(b_j)_{2n-1}a_j.
\]

Its rational primitive has endpoint difference \((-1)^nF_{\mathrm{top}}(c)/\mathsf B_n\), where \(\mathsf B_n=(2n+1)!/(n!)^2\). Hence a nonzero raw top coefficient obstructs an ordinary primitive even over the fraction field. Forgetting the node condition instead gives exact integral primitive criterion \(F_{\mathrm{top}}(c)\in\mathsf B_nR\), with \(v_2(\mathsf B_n)=s_2(n)\).

The [actual row calculation](../work/quadratic-row-nodal-detector.md) retains the full Möbius correction

\[
G_n=(-1)^n\sum_{r\ge0}T^{(r)}L_1^{(r)},\qquad
F_{\mathrm{top}}(c_X^\mu)=\frac{4\mu}{n}\operatorname{Tr}(G_nQ(X)).
\]

On the quasiprimary weight-\(h\) string its eigenvalue is \((-1)^n\binom{2n-1}{n-h}\), so \(\operatorname{Tr}G_n\ne0\). The actual coevaluation row \(c_{\mathrm{coev}}=(4\mu/n)t_0\) therefore has no first ordinary primitive. On the full normalized-unimodular channel, \(nc_{\mathrm{coev}}=2nc_T+4s_T\); consequently the prescribed rows \(c_T\) and \(4s_T\) cannot both have those primitives. The following ordered calculation determines the individual values and a representative detecting both. This remains an obstruction to the ordinary-current filling family, not a Lin–Pei counterexample.

The [ordered-period theorem](../work/selected-row-ordered-period.md) keeps the actual quadratic row \(Q_<\) and gives, for \(F_<=\operatorname{Tr}(G_nQ_<)\), \(g=\operatorname{Tr}G_n\), and \(\mathsf B_n=(2n+1)!/(n!)^2\),

\[
\Pi(4\mu t_T)=\frac{(-1)^n4\mu}{n\mathsf B_n}F_<,
\qquad
\Pi(4\mu s_T)=\frac{(-1)^n4\mu}{\mathsf B_n}(g-2F_<).
\]

Reversing the same integral basis gives \(F_<+F_>=W\). A terminating [Virasoro trace recursion](../work/selected-mobius-weighted-trace.md) computes the canonical \(W\) from the character, and a finite positive Virasoro Gram construction, without VOA unitarity, proves \(-W\ge(27n^2+6n)^2(d_n-1)(-g)>-g\) when \(d_n\ge2\). Therefore either the given order or its reversal has both individual periods nonzero. The originally fixed values retain their ordered matrix data. The source difference \(\delta=t_T^>-t_T^<\) has zero canonical conformal return but can have a nonzero actual native endpoint \(r(\delta)=n^{-1}(Q_>-Q_<)^*\xi_0\), with \(\xi_0=r(t_0)\). Its Tor and opposite remainder change are retained.

The [elliptic stress relation](../work/elliptic-stress-discriminant-relation.md) gives a different positive-sewing input. A finite actual product syzygy cancels the entire stress current and the second scalar period. Its complete scalar primitive is a polynomial over \(\mathbb Z[1/15]\), and the raw identity is

\[
\sum_i c_i[a_i,b_i]_{\mathrm{raw}}
=\nabla\mathscr U+\Theta E_d,
\qquad \Theta=-4(\lambda^2\kappa/d)\Delta^2,
\qquad \Delta=Q\times\text{a unit}.
\]

This particular primitive retains the factor four; the ordered-cover refinement below has a different integral primitive and an additional descent problem. The [coefficient-return calculation](../work/discriminant-coefficient-return.md) retains the actual free main creation terms and gives, for the free integrated tail,

\[
\Theta\eta_{\log}=bW+\mathcal T,
\qquad \mathcal T=-BiR,
\]

with the full explicit creation return \(R\). On the odd dyadic branch \(d\) has valuation two, so the main torsion coefficient already kills \(\Theta\); this supplies no unscaled \(Q^2\) filler. The free integrated return and the root degree-two cycle still retain their lift-period and parameter faces. No negative sewing power is used.

The [scalar unary criterion](../work/scalar-unary-cartier-criterion.md) makes that conductor problem exact. On the global old Tate algebra, \(D^p=D\) modulo \(p=2,3\), so \(f\) has a scalar primitive modulo \(p\) iff \((1-D^{p-1})f=0\). Modulo four, putting \(E=1-D^2\) and \(N=(D-D^3)/2\), the criterion is \(Ef\in2A\) and \(\overline{Ef/2}\in\operatorname{im}\overline N\). It excludes a specified unit-period candidate repaired by the stated raw product-syzygy span. Saturated syzygies and other product cycles remain outside that obstruction; no universal conductor-four lower bound or full \(Q\)-torsionfreeness follows.

The [ordered unit relation](../work/ordered-stress-unit-relation.md) now uses explicit integral diagonal and symmetric corrections to give

\[
\mathscr O(\Psi)=\nabla\mathscr U+\rho\Delta^2E_d,
\qquad \rho=\lambda^2\kappa/d,
\]

with an integral scalar primitive over \(\mathbb Z[1/105]\). The [ordered conductor theorem](../work/ordered-stress-conductor-ideal.md) proves that the entire ordered scalar constant ideal is exactly \((\Delta^2)=(Q^2)\): every allowed pair has scalar Laurent constant in \(Q^2S\), and the displayed relation attains the generator. The full product-family Cartier quotient modulo two is also exactly \(\bar S/(\Delta^2)\).

This does not yet descend to the accepted signed-permutation source. A symmetric ordered cell used in the repair becomes zero there, while its scalar face has a nonzero unary class of exact order two when \(\rho\) is a unit. The doubled diagonal likewise has a nonzero modulo-four unary defect. Strict alternation alone must not silently erase the retained labelled scalar translation term. The ordered result and its descent obstruction are both part of the conclusion; neither an unscaled native unit filler nor division by \(Q\) follows.

There is nevertheless an honest [positive-sewing current-bar filler](../work/strict-current-positive-sewing-filler.md) in the **standard strict current quotient** where the ordinary unary images have already been imposed as zero. On the unit-label dyadic branch, a finite actual two-chain satisfies

\[
\beta F_Q(m)=Q^2m[E_d],
\qquad m=\epsilon\bar{\mathbf1}\otimes\mathbf1.
\]

In a compatible labelled presentation retaining scalar unary currents, its boundary instead has the additional explicit term \(\alpha m[J_{\lambda^2\kappa\mathbf1}(DG)]\). The free main coefficient lift retains \(\beta F_Q(\widetilde m)=Q^2\widetilde m[E_d]-\alpha R_C\), and the free integrated tail retains \(Q^2\eta_{\log}=bW-\alpha BiR_n\). The main-coefficient cone fills the first relation with \(R_C\) included. Its chosen old-relative root image is a boundary, so this construction does not preserve the original nonzero native period by itself, and it does not fill \(Q^2T_2\). The signed-source and marked-kernel defects remain separate from the valid strict-quotient filler.

At three, the [simultaneous Virasoro relation](../work/simultaneous-virasoro-relation.md) proves that translation and the two currents \(R_x,R_{x^2}\), acting on all inputs, generate every global stress boundary integrally. The resulting Ward equations are explicit through \(Q^3\); through \(Q^2\), existence is equivalent to a specified vacuum functional vanishing on the kernel of a six-input map. The [common stress-flow calculation](../work/common-stress-flow-defect.md) constructs two actual completed corrections but excludes their entire span under the prescribed zero constant and linear terms. One fails the \(y\)-relation and the revised one fails \(x^4y\). This does not prove incompatibility of the full completed \(H_I\) system.

The [auxiliary Cartier trace](../work/ternary-trace-cartier-support.md) supplies an all-state advance: on the actual integral rank-\(24n\) Heisenberg tensor cube, every invariant normalized trace reduces to the rank-\(8n\) Tate-quotient trace with \(Q\mapsto Q^3\). All positive states of its coordinate-generated Virasoro algebra pass the low-sewing integrality test through \(Q^2\); the divided cubic gives the known first obstruction at \(Q^3\). The [projection and glue calculation](../work/stress-projection-glue.md) identifies exactly what transfer to the target needs. If \(\pi\) is the rational vacuum Virasoro projection, the allowed projected carrier is \(\pi U/\pi(A+C)\). The auxiliary correction is in the actual \(H_I\) through \(Q^2\) exactly when its explicit finite characters on \(\pi(A+C)/\mathcal B_c\) vanish, where \(\mathcal B_c\) is the coordinate-generated Virasoro lattice. In that event it solves every actual stress input.

The [new norm obstruction](../work/stress-block-norm-obstruction.md) proves this character vanishing false for the specified block whenever \(n\equiv2\pmod9\), in every admissible model. If \(h=\nu(1-\psi_H)\), \(\nu=n/12\), and \(\psi_{H,1,8}\) is its first sewing coefficient at conformal grade eight, the exact Virasoro Gram calculation gives

\[
v_3 B(\psi_{H,1,8},\psi_{H,1,8})
=1-v_3(40n+1).
\]

For \(3\nmid n\), membership of \(h\) in any allowed \(H_I\) requires \(3h_{1,8}\) to belong to the self-dual midpoint lattice and hence have integral norm. Since \(3\nu\) is a unit, the displayed valuation is negative exactly on \(n\equiv2\pmod9\), contradicting that requirement. Self-duality supplies an actual detector in \(3\pi L_8\), proving \(\gamma_{H,1,8}\ne0\); an integral scalar renormalization preserving the prescribed vacuum value cannot repair it. The [symbolic certificate](../work/stress-block-norm-obstruction.py) computes the exact Gram matrix and norm. This is an obstruction to the selected auxiliary block, not a proof that the full six-input correction system is inconsistent.

The [midpoint return theorem](../work/midpoint-stress-return.md) also limits a proposed lattice remedy. Every uniformly bounded bilinear isometry commuting with Virasoro and fixing the vacuum produces an admissible midpoint change but preserves each vacuum-projected product \(\pi(u_m v)\), hence \(\pi U\) and \(A\cap\mathcal W\). The full projected correction carrier is not asserted invariant. Its splitting glue is the discriminant of the vacuum-summand lattice, and even a split midpoint retains returns of complementary primary products to the conformal vector. Reciprocal rescaling cannot suppress those returns. Different stress blocks or components outside the vacuum summand remain available; universal stress syzygies alone have zero source and do not decide the full system.

The [general stress two-jet formula](../work/stress-trace-two-jet.md) makes the alternative trace freedom explicit on every stress input. If \(\mathcal P_h\) is the highest-weight zero-mode polynomial, \(\mathcal F_1\) its first descendant trace and \(\mathcal E\) the vacuum grade-two trace, a mixture of separately normalized blocks has, on positive states,

\[
\varphi_1=R\mathcal P_1,
\qquad
\varphi_2=\mathcal E+(\overline D-1)\mathcal P_2
+R(\mathcal F_1-\mathcal P_2)-S_2\mathcal P_1.
\]

Here the second moment \(S_2\) is independent of \(R^2\). Every individual integral normalized trace still fails on \(n\equiv2\pmod9\), but the [moment construction](../work/stress-trace-moment-obstruction.md) supplies a virtual mixture

\[
R=\overline D=0,\qquad S_2=-615/14,
\qquad
\varphi_2=\mathcal E-\mathcal P_2+
\frac{615}{14}(\mathcal P_1-\mathcal P_0).
\]

Its representing vectors belong to the actual \(I\) through state weight eight for every \(3\nmid n\). Hence \(h_0=h_1=0\), \(h_2=-\nu\psi_2\) gives an actual correction in \(H_I\) at those weights and solves the full six-input \(M_2\) equations for inputs of weight at most three. The [exact moment certificate](../work/stress-trace-moment-certificate.py) proves this bounded assertion, including the divided weight-eight coordinate vector. It is a positive finite correction, without an all-weight completion claim.

The [pole theorem](../work/stress-pole-cancellation.md) gives the uniform limitation. At the first vacuum singularity

\[
c_s=13-2s-18/s,\qquad b_s=2(s-1),
\qquad s\equiv5\text{ or }8\pmod9,
\]

the Gram determinant has a simple zero and \(c_s/24\in\mathbb Z_3^\times\). A nonzero value of a proposed functional on its singular vector produces a simple inverse-Gram norm pole and violates the necessary midpoint norm integrality for positive integers \(n\) sufficiently close to that center. The singular Zhu polynomial \(P_s\) has \(P_s(1)\ne0\) and

\[
\frac{P_s(2)}{P_s(1)}
=\frac23s^2-8s\log s+O(s).
\]

Thus a fixed rational triple \(R(c),\overline D(c),S_2(c)\) satisfying all those norm conditions would first require \(R=0\), then \(\overline D=1\) and \(S_2=0\): the nonrational ratio above prevents every other rational pole cancellation. The surviving coefficient \(\mathcal E\) has grade-two norm \(1/(3n)\), again nonintegral. No fixed rational trace-moment recipe can therefore provide a uniform all-weight correction through \(Q^2\).

For the bounded repair, the [next-pole certificate](../work/stress-pole-certificate.py) detects the singularity \(c=-21/4\) in weight fourteen. Its nonzero norm residue has valuation four, giving

\[
v_3B(\psi_{2,14},\psi_{2,14})
=3-v_3(32n+7)<0
\]

for positive integers sufficiently \(3\)-adically close to \(-7/32\). No sharp congruence depth is asserted. The bounded repair and this obstruction are compatible. Arbitrary nodal functionals on \(F[x]\), moment choices depending arithmetically on \(n\), and components outside the vacuum Virasoro summand remain available; the full stress system is not proved inconsistent.

The [finite-support theorem](../work/finite-nodal-support-obstruction.md) extends the rational-moment obstruction to every fixed finite set of nonnegative integer evaluation weights. For each positive integer \(h\), the exact singular-vector ratio has an expansion

\[
\frac{P_s(h)}{P_s(1)}
=C_hs^{2h-2}\exp\!\bigl(-\varepsilon_h(s)\log s\bigr)A_h(1/s),
\qquad
\varepsilon_h(s)=\frac{6h(h-1)}s+O(s^{-2}),
\quad A_h(0)=1.
\]

In a rational relation among distinct fixed \(h\), the highest logarithmic coefficient at each inverse power of \(s\) gives a Vandermonde system in the distinct numbers \(6h(h-1)\). Every coefficient must vanish. Thus no fixed finite nonnegative-integer evaluation support with coefficients rational in \(c\) yields a universal all-weight correction through \(Q^2\). A moving \(3\)-adic root \(h_0(c)\equiv0\pmod3\) of \(16h^2+2(c-5)h+c=0\) cancels this entire selected first-singular family, showing why the fixed-support hypothesis matters. Its corresponding candidate nevertheless fails on the actual integral divided state \(L_{-2}^3\mathbf1/6\).

The [continuous-recipe theorem](../work/continuous-stress-moment-obstruction.md) strengthens the earlier three-moment limitation beyond rational functions. No continuous \(3\)-adic functions \(R(c),\overline D(c),S_2(c)\) on \(24\mathbb Z_3^\times\) satisfy the uniform all-weight norm tests. Its new arithmetic input is exact discontinuity of \(\mathcal R_s=P_s(2)/P_s(1)\) on the dense singular centers. The numerator in each product factor has a unique root \(\rho(s)\in3\mathbb Z_3\), with

\[
v_3(\mathcal R_s)=
\sum_{j\ge1}\#\{1\le t<s:t\equiv\rho(s)\pmod{3^j}\}
-v_3(s!).
\]

For \(s_k=s+2\cdot3^k\), the root moves only modulo \(3^{k+1}\). The low digit counts cancel, and infinitely many higher digits force \(v_3(\mathcal R_{s_k})\ge v_3(\mathcal R_s)+1\), although \(c_{s_k}\to c_s\). The needed infinitude follows because \(\rho(s)\) is quadratic irrational and cannot have an eventually constant tail of digit two; no normality assumption is used. Continuous pole cancellation would again force \(R=0,\overline D=1,S_2=0\), leaving the nonintegral norm of \(\mathcal E\). Arbitrary target choices and the larger measure space are not excluded.

The larger nodal freedom now has an exact [functional-extension criterion](../work/nodal-functional-extension.md). Let \(S\) be the standing DVR above three, \(F\) its fraction field, \(\pi\) the rational vacuum Virasoro projection, and

\[
\mathcal K=\pi(A+C)_{>0},\qquad
P:\mathcal W_{>0}\to xF[x],
\qquad
D=\mathcal F-P-P(1).
\]

Here \(P\) is the highest-weight Zhu polynomial, \(\mathcal F\) its first-descendant trace, and \(\mathcal E\) the vacuum level-two trace. Arbitrary polynomial characters with \(h_0=0\) yield an actual completed \(H_I\)-correction through \(Q^2\) if and only if

\[
\boxed{
\nu\mathcal E(v)\in S
\quad\text{whenever }v\in\mathcal K,\quad
P(v)=0,\quad D(v)\in P(\mathcal K).
}
\]

Injectivity of \(F/S\) constructs the two characters from precisely this condition. Every failure has a finite actual witness, so feasibility on every finite actual conformal range suffices for a completed correction. Compatible \(F\)-valued moment lifts are unnecessary: completed moments still give representatives in the original finite rational grades by linking duality. Necessity is for the stated polynomial-character ansatz; integral nodal torsion, complementary-state corrections and nonzero constant terms remain outside that claim.

The [Mahler-measure construction](../work/nodal-mahler-measure.md) makes those characters concrete. The actual divided-coordinate states

\[
w_m=L_{-2}^m\mathbf1/m!,
\qquad
P(w_m)=(-2)^m\binom{-x/2}{m}
\]

span the entire polynomial order \(\mathscr D\) integer-valued on \(\mathbb Z_3\), and supply an actual section \(\sigma:\mathscr D\to A\). The descendant operator \(D\sigma\) preserves this order and extends with norm at most one to continuous functions on \(\mathbb Z_3\). Its source \(\nu(\mathcal E-\mathcal P_2)\sigma\) is an explicit integral combination of four point evaluations. Hence every descending character pair is represented by two mass-zero bounded integral measures \(\eta_1,\eta_2\). With \(\beta=\nu(\mathcal E-\mathcal P_2)\bmod S\), the exact actual-lattice equations are

\[
\boxed{
\eta_1(Pk)=0\pmod S,\qquad
\eta_1(Dk)+\eta_2(Pk)=\beta(k)
\quad(k\in\mathcal K).
}
\]

They already hold on every state in \(\sigma(\mathscr D_+)\). The unresolved inputs are the rest of the actual projected lattice, including complementary-state glue. A finite derivative-evaluation formula at integral \(3\)-adic points is bounded only when all its positive derivative terms vanish, so that prescription cannot replace the larger measure space. Neither the universal kernel integrality condition nor a general solution of these measure equations is yet proved.

The [actual bottom-trace theorem](../work/nodal-bottom-trace.md) now controls the source on the whole projected lattice, on the conformal-line branch above three. Its zero-mode expression

\[
\mathcal E(a)=\frac1{12n}B((-1)^bL_{2-b}\omega,a)
\quad(a\in V_b)
\]

factors through \(\pi\) and is integral on \(\pi(A+C)\). Thus \(\nu\mathcal E\bmod S\) has exact order three. The actual modules \(U/A\), \(I/3A\) and \(C/3A\) have the same grade-two bottom character \(\tau_2(a)=\mathcal E(\pi a)\bmod3\).

There is an exact field-level product identity. Write \(s(a)\) for its conformal coefficient in weight two and zero in higher weight, and \(r(a)\) for the vacuum coefficient of \(a_{\mathrm{wt}(a)+1}\omega\). Then

\[
\begin{aligned}
\mathcal E(a*b)&=\mathcal E(a)\mathcal E(b)+s(a)r(b)+s(b)r(a),\\
\mathcal E(a\circ b)&=2s(a)r(b)-2s(b)r(a).
\end{aligned}
\]

Every binary complementary return has exactly zero source, since all three scalar functionals vanish on \(\mathcal W^\perp\). On actual mixed \(A\)–\(C\) products, \(r\) is divisible by three and \(s\) is integral, giving multiplicativity and circle vanishing modulo three. The source also vanishes on every integral nodal stress boundary in \(\mathcal K\). Projection retains the scalar values, but it need not retain membership of products in the actual lattice. Saturation of this integral relation span inside the required \(P,D\)-kernel remains unproved. Generic holomorphic Zhu collapse cannot be used instead: the actual bottom character still detects \(\tau_2(\omega)=2\pmod3\).

The [full nodal character construction](../work/full-nodal-character-lift.md) removes the imposed zero constant correction. Let \(T_j(a)(x)\) be the level-\(j\) zero-mode trace in the universal Verma module of highest weight \(x\), and let \(f(Q)=\prod_{r\ge1}(1-Q^r)^{-1}\). The polynomial-valued normalized trace

\[
\mathcal L(a;x,Q)
=f(Q)^{-1}\sum_{j\ge0}T_j(a)(x)Q^j
-\left.f(Q)^{-1}\sum_{j\ge0}T_j(a)(x)Q^j\right|_{x=0}
=\sum_{j\ge0}L_j(a)Q^j
\]

annihilates every actual rational stress relation and divided translation. With \(\rho=\nu(\Psi_{\mathrm{vac}}-\mathcal P_0)\), every rational normalized correction has the unique form

\[
\ell_j=\sum_{i=0}^j\lambda_iL_{j-i}-\rho_j,
\qquad \lambda_i:xF[x]\longrightarrow F.
\]

This is a classification on the rational vacuum Virasoro summand, not of all torsion-valued corrections on the integral carrier. In the first three coefficients, \(L_0=P\) on positive states, \(L_1=D\), and

\[
G=L_2=(T_2-T_1-P)-\left.(T_2-T_1-P)\right|_{x=0}.
\]

Put \(M=P(\mathcal K)\), \(\alpha=\nu\mathcal E\bmod S\), and retain all actual lattice inputs in

\[
\boxed{
\mathcal K_2=
\{v\in\mathcal K:Pv=0,\quad
\exists w\in\mathcal K,\ Pw=-Dv,\ Gv+Dw\in M\}.
}
\]

There exist characters \(\chi_i:xF[x]\to F/S\) for which

\[
\ell_0=\chi_0P,\qquad
\ell_1=\chi_0D+\chi_1P,\qquad
\ell_2=\chi_0G+\chi_1D+\chi_2P-\alpha
\]

all descend to the actual projected linking carrier if and only if

\[
\boxed{\nu\mathcal E(\mathcal K_2)\subseteq S.}
\]

This follows by extending a character on the image of the single triangular map \((k_0,k_1,k_2)\mapsto(Pk_0+Dk_1+Gk_2,Pk_1+Dk_2,Pk_2)\), using injectivity of \(F/S\) over the DVR. The secondary map \(v\mapsto[Gv+Dw]\) on the previous kernel \(\mathcal K_1\), with values in \(xF[x]/(M+D\mathcal K_0)\), has kernel exactly \(\mathcal K_2\). On such \(v,w\), its representative is \(T_2(v)+T_1(w)-\mathcal E(v)\). The constant correction therefore enlarges the allowed family, and failure of the old two-character criterion does not exclude this one.

At every higher sewing order the same triangular map has entries \(L_{j-i}\), and its source is \(\sum_j\rho_j(k_j)\). Vanishing of that source on its actual kernel is exactly the finite-order descent criterion. If all these finite-order tests hold, one character extension on the direct-sum map supplies a compatible full formal correction. This uses a common polynomial target and an injective coefficient module, not a general compactness assertion about unrelated truncated Ward solutions.

The [full Mahler theorem](../work/full-nodal-mahler-measure.md) computes \(G\sigma\) on every divided-coordinate state as an explicit seven-term shift operator with integral coefficients and norm at most one on \(C(\mathbb Z_3,\widehat S)\). Its [symbolic certificate](../work/full-nodal-mahler-certificate.py) verifies the differential identities and initial conditions for all weights. Hence every descending triple is represented by three mass-zero bounded integral measures:

\[
\ell_0=\eta_0P,\qquad
\ell_1=\eta_0D+\eta_1P,\qquad
\ell_2=\eta_0G+\eta_1D+\eta_2P-\nu(\mathcal E-\mathcal P_2).
\]

No extra boundedness hypothesis on \(G\) remains. The actual secondary witness below now disproves the source condition on \(\mathcal K_2\) whenever the standing exceptional exponent \(r\) is positive.

The [all-order Verma integrality theorem](../work/all-order-verma-integrality.md) extends the analytic control to every sewing order and every prime:

\[
T_j(\mathcal B_c)\subseteq\operatorname{Bin}_S(x),
\qquad
L_j(\mathcal B_c)\subseteq\operatorname{Bin}_S^0(x)
\quad(j\ge0).
\]

The proof uses saturated integral descendant lattices of actual lattice primary states at every positive integral highest weight, together with the exact vacuum quotient at highest weight zero. Finite differences give the binomial order; no finite sewing extrapolation is used. On the coordinate section \(P(q_m)=\binom xm\), every \(L_j\) extends with norm at most one to \(C(\mathbb Z_p,\widehat S)\), uniformly in \(j\). This section differs from the earlier divided-\(L_{-2}\) section, so its shift formulas are not interchanged with those formulas. The theorem concerns coordinate states, not all projected labels in \(\mathcal K\). The [finite certificate](../work/finite-secondary-kernel.py) independently computes the first three trace polynomials from actual modes in the universal PBW calculation through weight eight; it is only a finite check of those formulas.

The [nodal top-lift calculation](../work/nodal-top-lift-ceiling.md) proves that the actual normalizers \(X,Z\) both act by two on the bottom trace modulo three. Every polynomial relation in the actual cyclic \(S\langle X,Z\rangle\)-orbit of a seed with nonzero Zhu polynomial consequently has zero source; coordinate-generated inputs with \(P=D=0\) also have zero source in every weight. These results do not cover the full secondary kernel. An actual quotient of \(I/3^rA\) or \(C/3^rA\) with zero grade zero must kill \(3A/3^rA\), so the same bottom-module construction cannot thicken the conformal character to order nine. The explicit circle value with valuation one is not a saturation counterexample because its state is not divisible by three.

The [divided higher-Zhu construction](../work/divided-higher-zhu-source.md) supplies a family of actual secondary-kernel triples. For homogeneous \(a\in A\cap\mathcal W\) of weight \(p\) and \(b\in\mathcal K\), the coefficientwise integral state

\[
\Delta_2(a,b)=\frac{a*_2b-a*_1b}{3}
=\operatorname{Res}_z(1+z)^{p+1}(z+2)z^{-5}Y(a,z)b
\]

has \(P\Delta_2=D\Delta_2=0\), and a specified actual compensator \(J_+\) satisfies \(G\Delta_2=PJ_+\). Its source is \(\mathcal E(\Delta_2)=s(a)r(b)+s(b)r(a)\in3S\). For homogeneous rational input \(u\), the stress-label output \(\Delta_2(\omega,u)\) has zero source whenever it is actual, with no bound on the division depth. The [homogeneous saturation theorem](../work/nodal-homogeneous-saturation.md) further treats arbitrarily divided homogeneous stress-generator columns with their actual canonical compensators. Its key conclusion is that actual positive output of the homogeneous vacuum-return operator already forces its vacuum coefficient into \(3S\). Mixed-weight cancellation and other compensator choices remain outside this theorem.

The same saturation note proves that any actual mode path from \(\omega\) to \(\omega\), with labels in \(A\) or one label in \(C\), has source in \(3S\) when it crosses the vacuum. It also strengthens the coordinate exclusion: every pair \(v,w\in\mathcal B_c\) with \(Pv=0\), \(Pw=-Dv\) has \(\mathcal E(v)\in3S\), with no condition on the final compensator. This follows from the actual Cartier trace coefficients, not just from universal Verma identities.

The [mixed circle-row theorem](../work/mixed-circle-row-saturation.md) removes the homogeneous-input restriction for several actual families. An integral actual row \(J\) satisfies \(J(Au)=2\mathcal E(Au)\), \(J(Bu)=0\), and \(J(\mathcal K)\subseteq3S\). Hence every actual \(Au\), with arbitrary rational mixed input and division depth, has zero source modulo three. The same holds for the specified shared-input pencils \(A+\lambda B\), and for \(aA+bB+hH\) when the translation coefficient \(h\) is a unit. For independent mixed inputs \(Au+Bz\), the first summand's source is controlled and the remaining issue is the \(Bz\) contribution. An independent translation column is outside the shared-input theorem.

Positive-output completion alone cannot settle that issue. The [mixed stress calculation](../work/mixed-stress-completion.md) and its [certificate](../work/mixed-stress-completion.py) construct a finite rational \(q\) with \(P_2q=w_3-\lambda\mathbf1\), where \(w_3=L_{-2}^3\mathbf1/6\) is actual and \(\lambda\) is a three-adic unit. However, \(Bq\) has a weight-four actual-trace obstruction of valuation \(-1\), so it is not a projected actual state in any allowed target. Adding an \(A\)-column cannot repair this candidate while retaining an actual first compensator. The residual \(B-A/2\) vector field has a nonzero Frobenius direction invisible to ordinary \(L_1\)-commutators modulo three. No full secondary-kernel counterexample follows.

The [mixed translation theorem](../work/mixed-translation-obstruction.md), with its [symbolic certificate](../work/mixed-translation-trace.py), excludes every finite rational translation repair of this candidate. Actual compressed vacuum traces in physical grades two through seven are integral on \(\mathcal K\) for all input weights and kill all rational divided-translation relations exactly. The candidate \(v_0=Bq\) has integral traces in grades three through six but a unit-over-three trace in grade seven. Also \(3v_0\in I\), so \(v_0\) belongs to the actual dual lattice and defines an exact order-three class modulo the projected actual lattice and all rational translation relations. The grade-seven detector is new information beyond the earlier weight-four functional. Simultaneous independent \(A\)- and translation repairs remain open.

The [divided Möbius theorem](../work/divided-mobius-source.md) detects the missing Frobenius direction on the actual full projected quotient
\(\mathcal M=\mathcal W/(S\mathbf1\oplus\mathcal K)\).
The integral coordinate \(g(u)=u+u^2/2\) conjugates \(P_2\) to \(4L_1\), so every
\(\mathsf D_r=P_2^r/(4^r r!)\) is an actual divided operator on \(\mathcal M\). In particular

\[
\beta_3:\ker\mathsf D_1\longrightarrow
\mathcal M[3]\cap\ker\mathsf D_1,\qquad
\beta_3(m)=\mathsf D_3m
\]

is nonzero: in the conjugated coordinate, \(L_{-5}\mathbf1/3\) is killed by \(L_1\) in the quotient, while \(L_1^{[3]}\) sends it to \(20\omega/3\). The third divided field action also detects \(B-A/2\), although its first two actions vanish modulo three. For an actual transformed generator \(X\) and a class with \(L_1m=Xm=0\), the resulting equation is \(X_3m=-X\beta_3(m)\). It couples two quotient classes; it does not force either side to vanish or produce a full secondary triple.

The [divided triangular source calculation](../work/divided-triangular-source.md) identifies the domain issue before applying that obstruction. It parametrizes all rational secondary triples by the three actual stress columns and their retained higher tails. An explicit zero-output syzygy has every input in the actual dual lattice, but its residual \(q=2a_0+b_0\) satisfies \(P_2q\notin S\mathbf1\oplus\mathcal K\). Thus actual outputs alone do not put a chosen residual into \(\ker\mathsf D_1\). The third divided convolution includes the whole higher-column tail; its transformed field has leading term \(L_6\) with unit coefficient, and cannot be discarded.

The [residual gauge theorem](../work/residual-gauge-quotient.md) gives the exact available repair. The explicit zero-output gauge changes \(q\) by \((4-H^2)z/3\), where \(H=T+L_0\), and

\[
P_2(4-H^2)\mathcal W=H\mathcal W.
\]

After the actual coordinate conjugation \(\mathscr C\), let \(h=T+2L_0\) and let \(\Psi\) project onto rational positive quasiprimary chains along \(h\mathcal W\). It has the exact divided-chain values
\(\Psi(T^{[j]}a_d)=(-2)^j\binom{d+j-1}{j}a_d\).
With \(\Lambda=\Psi(\mathcal K)\), the class
\(\Gamma(q)=[\Psi(\mathscr CP_2q)]\in\mathcal P/\Lambda\)
vanishes exactly when this finite rational gauge can make \(P_2q\) actual while preserving all outputs. The criterion uses the actual projected lattice; integral input membership requires an additional stated inverse-operator condition.

The source survives this ordinary-gauge test. The vacuum functional \(\sigma(\Psi x)=\operatorname{pr}_0\mathscr C^{-1}x\) has \(\sigma\Lambda=S\). Put \(\mathcal P_{\rm int}=\sigma^{-1}(S)\) and \(\Lambda_3=\{\lambda\in\Lambda:\sigma\lambda\in3S\}\). Then

\[
0\longrightarrow S/3S
\longrightarrow\mathcal P_{\rm int}/\Lambda_3
\longrightarrow\mathcal P_{\rm int}/\Lambda
\longrightarrow0.
\]

For an actual triangular triple, its middle class retains exactly \(-\nu\sigma\bmod S\). The third output constrains the right-hand class by its complete higher tail, but has not been shown to annul the middle source class. Rational invertibility, ordinary invariance and the desired source congruence are therefore distinct conditions.

The [low-grade vacuum lattice theorem](../work/low-grade-vacuum-lattice.md), with its [symbolic certificate](../work/low-grade-vacuum-lattice.py), determines the actual projection on the branch \(3\nmid n\):

\[
\mathcal K_m=\pi(A+C)_m=(\mathcal B_c)_m
\qquad(1\le m\le7).
\]

At weights two through five and seven the separate projections are the ordinary vacuum PBW lattice. At weight six, \(\pi A_6\) additionally contains \(w_3=L_{-2}^3\mathbf1/6\), whose norm is a unit, while \(\pi C_6\) remains the ordinary PBW lattice. These equalities use actual adjoint-mode row bounds and scaled Gram units, not a choice of a split vacuum model. In particular, a nonzero-source secondary-kernel witness cannot have both \(v,w\) supported through weight seven, regardless of its final compensator.

At weight eight let \(\Lambda_8\) be the displayed PBW lattice with \(L_{-2}^4\mathbf1\) replaced by its divided fourth power. Its scaled Gram form splits into a unit block and one line:

\[
\Lambda_8=\Lambda_8^0\perp Sz,\qquad
B(z,z)=\kappa(40n+1)u_8,\quad u_8\in S^\times.
\]

Every possible projected enlargement is then

\[
\mathcal K_8=\Lambda_8^0\perp\varpi^{-r}Sz,\qquad
\max\!\left(0,\left\lceil\frac{t-e}{2}\right\rceil\right)\le r\le t,
\quad t=v_\varpi(40n+1),\ e=v_\varpi(3).
\]

Thus \(n\equiv1\pmod3\) gives no enlargement of \(\Lambda_8\), while \(n\equiv2\pmod9\) forces one. The [weight-eight coordinate theorem](../work/weight-eight-coordinate-glue.md) now proves \((\mathcal B_c)_8=\Lambda_8\), including at resonance. Integral Gauss factorization and covariance identify the full coordinate vacuum algebra with its negative-coordinate orbit; a triangular integral flow chart then determines that orbit through weight eight. Consequently \(\mathcal K_8/(\mathcal B_c)_8\cong S/\varpi^rS\).

The same theorem and its [symbolic certificate](../work/weight-eight-coordinate-glue.py) compute the exceptional state: \(\mathcal E(z)=0\), \(P_z(1)\in S^\times\), and \(D_z(1)=27P_z(1)\). Applying these values to \(Pv=0\), \(Pw=-Dv\) forces both exceptional coefficients integral whenever \(v,w\) are supported through eight. Thus

\[
\boxed{\text{every such actual pair has }\mathcal E(v)\in3S,
\text{ with no restriction on the final compensator}.}
\]

Ordinary Virasoro transport of the exceptional line preserves source divisibility, and negative-coordinate transport has source exactly zero. Positive divided transport has a separate nontrivial return and is not covered by that propagation statement.

The [coordinate distribution theorem](../work/cubic-coordinate-distribution.md), with its [symbolic certificate](../work/cubic-coordinate-distribution.py), extends the integral flow chart to an ordered basis in every weight. For the plain coordinate family \(z\mapsto z+s z^{1-m}\), its coefficient distributions \(Q_{m,r}\) have distinct divided-PBW leading terms. Ordered products with \(m\ge2\) give the full coordinate vacuum basis. The cubic correction is essential: \((L_{-m}^3-\epsilon_mL_{-3m})/3\) is actual, where \(\epsilon_m=1\) if \(3\mid m\) and zero otherwise. In particular the weight-nine coordinate basis uses \((L_{-3}^3+2L_{-9})\mathbf1/6\), not the isolated divided cube.

The [projected translation theorem](../work/projected-translation-glue.md) then gives

\[
\mathcal K_9=M_9\perp Sv_9\perp\varpi^{-r}S\,Tz,
\qquad
T:\mathcal K_8/(\mathcal B_c)_8
\xrightarrow{\sim}\mathcal K_9/(\mathcal B_c)_9,
\]

where \(v_9=(L_{-3}^3+2L_{-9})\mathbf1/6\), \(M_9\) is the explicit rank-six coordinate block, and \(r\) is the same actual exponent as in grade eight. For \(z_j=T^{[j]}z\), the binomial coefficient \(\binom{15+j}{j}\) bounds both coordinate and projected line exponents; when it is a three-adic unit, it fixes the projected exponent exactly. This occurs for \(j\bmod27\in\{0,1,2,9,10,11\}\), giving exact information in infinitely many grades.

Let \(\mathscr R_{\mathcal K}\) be the span of actual divided-translation relations
\(T^{[j]}b-(-1)^j\binom{\mathrm{wt}(b)+j-1}{j}b\).
Every Verma trace and \(\mathcal E\) kills this span exactly. Noncoordinate translation classes already occur in the secondary kernel when \(r>0\), but have zero source. For every actual \(v,w\) supported through weight nine, the equations \(Pv=0\) and \(Pw=-Dv\) reduce them modulo these actual relations to coordinate states. Therefore

\[
\boxed{\mathcal E(v)\in3S
\quad\text{for every such pair, with unrestricted final compensator}.}
\]

This bound requires at least one first state of weight ten or above. The remaining exact formulation uses
\(\overline Q=\mathcal K/(\mathcal B_c+\mathscr R_{\mathcal K})\)
and the image \(\mathcal J_2\subseteq\overline Q^2\) of actual triples satisfying all three secondary equations. The source descends to \(\beta:\mathcal J_2\to F/S\), \(\beta([v],[w])=\nu\mathcal E(v)\bmod S\); the desired condition is precisely \(\beta=0\). The actual final compensator remains part of \(\mathcal J_2\), and polynomial trace data alone do not determine that image.

The [weight-ten lattice calculation](../work/weight-ten-coordinate-glue.md), with its [certificate](../work/weight-ten-coordinate-glue.py), advances that boundary. The coordinate lattice splits into a scaled-unimodular ordinary block and the two descendants \(d=L_{-2}z\), \(t_0=T^{[2]}z-\text{an integral correction}\). The actual projection is

\[
\mathcal K_{10}=M_{10}\perp
\varpi^{-r}(Sd\oplus St_0),\qquad
\mathcal K_{10}/(\mathcal B_c)_{10}
\cong(S/\varpi^rS)^2.
\]

Both exponents are the actual weight-eight exponent. The nonzero \(L_2z\) return is included in the Gram matrix. The [divided descendant theorem](../work/divided-descendant-glue.md) then uses the unit determinant of evaluations at highest weights one and five to detect the entire projection modulo coordinate and actual translation states through ten. Every actual pair supported through ten satisfying \(Pv=0\), \(Pw=-Dv\) has \(\mathcal E(v)\in3S\), with unrestricted final compensator.

There is also an all-weight relation: \(h=L_{-2}^2z/3\) is an actual primitive coordinate state, proved by an explicit sixteen-term expansion and its [certificate](../work/divided-descendant-glue.py). For \(y=z/\varpi^r\), let \(\mathcal N\) be its full coordinate submodule modulo \(\mathcal B_c\), and \(\mathcal N_2\) that generated by \(L_{-2}^2y\). The exact depth drop and lowering identity give

\[
3\mathcal N\subseteq\mathcal N_2\subseteq\mathcal N,
\qquad
\varpi^{\max(r-v_\varpi(3),0)}\mathcal N_2=0,
\qquad 3(\mathcal N/\mathcal N_2)=0.
\]

Every divided descendant \(L_{-2}^{[3j+2]}z/3\) is coordinate. The remaining divided layers now supply a full [actual secondary witness](../work/actual-divided-kernel-witness.md), with its [final compensator](../work/divided-string-final-filler.md). Put \(\mathsf F_j=L_{-2}^j/j!\), \(u=(\mathsf F_6+\mathsf F_3)z\), \(q=\mathsf F_4z\), and \(a_6=\mathsf F_6z\). The coefficientwise identity

\[
Gu+Dq-Pa_6\in3\operatorname{Bin}_S^0
\]

gives, after the explicit actual coordinate-section corrections, finite states \(v,w,k\in\mathcal K\) with

\[
Pv=0,\qquad Pw+Dv=0,\qquad Pk+Dw+Gv=0.
\]

For every \(0<s\le\min(r,e)\), their source is

\[
\nu\mathcal E(v)=-\frac{2n^2J}{R\varpi^s}\pmod S,
\qquad R,J\in S^\times,
\qquad\operatorname{Ann}_S[\nu\mathcal E(v)]=\varpi^sS.
\]

The two [source](../work/actual-divided-kernel-witness.py) and [filler](../work/divided-string-final-filler.py) certificates verify the stated exact identities. Therefore, on the standing conformal-line branch, \(r>0\) excludes the **full three-character polynomial stress correction**, including arbitrary completed moments and a nonzero constant term. The weight-eight bound forces \(r>0\) when \(n\equiv2\pmod9\). This is not a counterexample to Lin–Pei, nor a classification of all integral torsion or nonvacuum corrections. The [new nodal syzygy](../work/original-nodal-syzygy.md) now supplies all original \(U\)-inputs and strengthens the projected exclusion; unprojected relation-lattice membership remains the separate complementary condition described below.

The [actual translation-source theorem](../work/actual-translation-source-conductor.md) isolates that remaining distinction. For an actual projected first output \(v=\mathsf A a+\mathsf B b+Ht\in\mathcal K\), with \(t\in\mathcal U=\pi U\), its source equals \(\nu\mathcal E(\mathsf B b)\); the \(\mathsf A\)-plus-actual-translation family has zero source. The source factors through

\[
\mathcal R_B=\mathcal U/(\overline{\mathcal K}+D_2\mathcal U),
\qquad D_2=P_2^2/(4^2\,2!),
\]

since the vacuum row of \(P_2D_2\) is divisible by three. This source factorization is not asserted for the stronger residual gauge class. Rational elimination of the \(\mathsf B\)-column uses

\[
t_*=t+(H\mathsf A-2\mathsf A H)b/6,
\qquad
\nu\mathcal E(v)=-\frac n8\,[r(Rt_*)]\pmod S.
\]

Here \(R=L_0+\Pi_3-2\Pi_2\), and the vacuum row is \(r(x)=(-1)^{\mathrm{wt}(x)}\operatorname{pr}_0L_{\mathrm{wt}(x)}x\) on positive homogeneous states, extended linearly. Its exact source annihilator is the denominator of this row. In particular nonzero source forces \(t_*\notin\mathcal U\); it does not exclude an actual original presentation retaining the \(\mathsf B\)-column. All higher tails and the actual gauge denominators remain in that presentation.

The [original triangular-lift theorem](../work/original-triangular-lift.md) makes the unprojected obstruction an explicit connecting class in the complementary cokernel. The literal target is \((v,w,k-\mathcal E(v)\mathbf1)\), and its three states lie in \(U\cap\mathcal W\). If \(y=z/\varpi^s\) and \(c\in C_8\) is a lift of its projection, put \(\delta=c-y\in U\cap\mathcal W^\perp\). The complementary correction has representative

\[
\bigl((\mathsf F_6+\mathsf F_3)\delta,\mathsf F_4\delta,-\mathsf F_6\delta\bigr).
\]

It lies in one coordinate cyclic module killed by \(\varpi^s\); the original source has that same annihilator. The [complementary projector theorem](../work/complement-lattice-projector.md) supplies exact pairing membership tests and a finite-grade projector using normalized vacuum Gram matrices. Its generic weight-eight denominator already kills the source, so clearing that denominator does not preserve a nonzero witness.

There is an explicit [actual source seed](../work/actual-source-seed-preimage.md):

\[
b_{\rm src}=-\frac{\mathcal E(v)}{4\kappa}T\omega\in U\cap\mathcal W,
\qquad b_0=b_{\rm src},\quad a_1=-4b_{\rm src}.
\]

Its full output is \((\mathsf B b_{\rm src},-4\mathsf A b_{\rm src},-\mathcal E(v)\mathbf1)\), with exactly the required source. Subtraction leaves a positive zero-source target, but the first two seed outputs are not relation states. A terminating [PBW preimage](../work/nodal-pbw-preimage.md), with its [finite certificate](../work/nodal-pbw-preimage.py), constructs the first-output presentation with input support through weights \(17,15,19\). Its actual coordinate numerators pair with the divided cubic as \((-n,n,0)\) modulo three. The joint input conductor is exactly \(\varpi^s\), and the invariant \(6a_0+(H^2-1)b_0\) excludes its entire stated second-generator gauge orbit from making both first inputs actual. This obstruction survives source-seed subtraction. The [new syzygy](../work/original-nodal-syzygy.md) lies outside that orbit and repairs all three simultaneous preimages. Complementary cancellation remains open.

The [vacuum–Verma compression](../work/vacuum-verma-compression.md) makes the remaining trace issue explicit. The actual compressed traces \(R_j(a)=\operatorname{Tr}_{\mathcal W_{2+j}}o(a)\), \(j=0,1,2\), are integral on all of \(\mathcal K\), in every label weight. Their comparison with the highest-weight-two Verma traces uses two unit Gram matrices differing by the central entry. For an actual secondary triple \(Pv=0\), \(Pw=-Dv\), \(Pk=-Gv-Dw\), write \(\delta_j=R_j-T_j(2)\). Then

\[
\mathcal E(v)=R_2(v)+R_1(w)+R_0(k)
-\bigl(\delta_2(v)+\delta_1(w)+\delta_0(k)\bigr).
\]

The bracketed combination is integral. Universal source cancellation would require it to equal \(R_2(v)+R_1(w)+R_0(k)\) modulo \(3S\), and the preceding actual witness now proves that equality false when \(r>0\). Although the returning-vacuum part has a factor three, the inverse-Gram correction also contains the Verma polynomial evaluated on the fractional projected state. That term cannot be discarded merely because its matrix coefficient contains \(\kappa\). The remaining ternary question concerns the original actual simultaneous image and corrections beyond this polynomial-character family.

## Original input and model refinement

### Original simultaneous input

The [new nodal syzygy](../work/original-nodal-syzygy.md), with its [finite certificate](../work/original-nodal-syzygy.py), closes the original integral input gap for the accepted ternary divided-string witness. The result uses the standing conformal-line branch with actual glue exponent \(r>0\), and \(0<s\le\min(r,v_\varpi(3))\). The new zero-output syzygy \(S\) comes from a second commutator presentation of \(C_7\), and differs from the previously excluded second-generator gauge \(G\). On the actual ideal quotient \(A/I\), \(I=A\cap3U\), they satisfy

\[
S(a)\equiv(a,-a,0),\qquad G(a)\equiv(a,0,0)\pmod{I^3}.
\]

They repair all three successive canonical preimages. Every one of the nine numerator inputs belongs to \(I\); division by the original \(R\varpi^s\) therefore gives literal inputs in \(U\cap\mathcal W\). Their support bounds are \((17,15,19)\), \((14,12,16)\), and \((17,15,19)\). The complete outputs and source are

\[
\mathbf y=(v,w,k-\mathcal E(v)\mathbf1),\qquad
\varepsilon_2=-\alpha(v)\ne0,
\qquad \operatorname{Ann}_S\varepsilon_2=\varpi^sS.
\]

All higher triangular tails are retained. More generally, the two syzygies repair arbitrary current numerators in \(A\); the remaining translation numerator is handled by the actual identity \(HJ_d(u)=3R_{d,3}(u)\). The finite witness needs only ordinary translation fillers, whose inputs are already actual.

This strengthens the projected exclusion substantially. For

\[
\mathscr T_\pi=
\pi U/\bigl(\pi(A+C)+\partial_{\pi U}\mathscr D(\pi U)\bigr),
\]

there are no three arbitrary \(S\)-linear functionals \(\mathscr T_\pi\to F/S\) satisfying the complete projected stress equations through order two on every actual input. The obstruction already lies in the literal domain \((U\cap\mathcal W)^6\). No polynomial-character or bounded-moment premise is used in this exclusion.

The original unprojected output condition remains different. If \(c\in C_8\) lifts \(z/\varpi^s\) and \(\delta=c-z/\varpi^s\in U\cap\mathcal W^\perp\), the sole remaining connecting class is now exactly

\[
\mathfrak o=-\left[
\bigl((\mathsf F_6+\mathsf F_3)\delta,
\mathsf F_4\delta,-\mathsf F_6\delta\bigr)
\right]\in\operatorname{coker}\mathfrak F_Z,
\qquad \varpi^s\mathfrak o=0.
\]

There are no unknown complementary input-lift terms. A full original correction must evaluate this class to \(-\alpha(v)\), forcing its exact annihilator to be \(\varpi^sS\). A smaller annihilator would instead give an original nonzero-source certificate. For an already fixed model, neither alternative is proved. The [selected-model construction](../work/split-vacuum-model-obstruction.md) below makes this class literally zero while retaining full source order, after a different allowed model choice.

The underlying complementary state quotient now has the additional exact relations \(\mathsf F_{3j+2}\delta=0\). Its next divided layer survives: \(L_2^{[3]}\mathsf F_3\delta=u\delta\), with \(u=32(n+3)(3n+10)(3n+8)\) a unit. Thus \(\tau=\mathsf F_3\delta\) has the same annihilator as \(\delta\), and the remaining three-component representative is \(((1+\mathsf F_3/20)\tau,L_{-2}\tau/4,-\mathsf F_3\tau/20)\). These state-module relations do not determine its image in the further complementary cokernel.

### Signed distribution descent

The [minimal signed descent](../work/minimal-signed-stress-descent.md) classifies the full scalar permutation defect. Let \(A\) be the actual old Tate algebra, \(D=z\partial_z\), \(\delta_2=\binom D2\), and \(L=\binom{D+1}{3}\). An explicit integral symmetric function \(P(f,g)\) gives

\[
(Lf)g+f(Lg)
=\delta_2\bigl(fg-(Df)(Dg)\bigr)+DP(f,g).
\]

Thus the entire defect image in \(A/DA\) is exactly \(\operatorname{im}\delta_2\), killed by two. This includes the secondary doubled-diagonal contribution modulo four. The actual distribution algebra

\[
\mathscr D_2=S[\mathsf d,\mathsf h]/
(\mathsf d^2-\mathsf d-2\mathsf h),
\qquad (\mathsf d,\mathsf h)\mapsto(D,\delta_2),
\]

supplies integral unary homotopies compatible with the full two-field periodic permutation resolution. The scalar current quotient becomes \(A/(DA+\delta_2A)\); its Laurent constant term still preserves the constant current period.

The ordinary unary lift changes, however. On the actual constant direct summand its comparison is \(e_{\mathsf d}\mapsto-2e_{\mathsf h}\). The comparison cone has \(H_1=S/2S\), represented by an actual chain \(u\) with \(\partial k=-2u\). Modulo four it also has \(H_2=S/2S\), represented by \(2k\). This gives a concrete repair and its exact source cost. It does not identify the enlarged carrier with the original native source, fill the original free relation, or replace the original root Tor with the new comparison Tor.

The [non-scalar transport](../work/second-distribution-current-transport.md) extends this actual carrier to state sections. For \(K_0=T+L_0\), \(N=D+K_0\), its integral second action is

\[
H_N=\delta_2+DK_0+T^{[2]}+TL_0+\binom{L_0}{2},
\qquad 2H_N=N^2-N.
\]

The Hopf coproduct retains the mixed first-derivative term, actual singular-mode fusion retains its weight correction, and a literal Hasse derivative identity proves zero marked residue without canceling two on a torsion module. Node inversion uses the antipode \(\mathsf h\mapsto\mathsf h+\mathsf d\). The actual marked connection commutes with both unary actions. The constant comparison class glues with an explicit boundary correction, and its nonzero modulo-four Tor representative is fixed on chains.

Kernel insertion has the full return

\[
[H_N,m_F]=m_{\delta_2F}+m_{DF}N.
\]

For the actual old function \(F=X^4\), one has \(DF=0\pmod4\) but \(\delta_2F=2X^4\), whose class has exact order two in \(A/(DA+4A)\). Thus ordinary unary compatibility of a multiplier does not imply compatibility with the repair. These formulas construct the non-scalar unary and marked part of the comparison. The [finite collision attachment](../work/second-distribution-collision-attachment.md) below extends it through the specified three-input diagram; higher collision, cyclic and full native-root comparison remain additional.

### Finite reconstruction from a bottom bound

The [bounded-bottom theorem](../work/bounded-bottom-overorder.md) weakens the model hypothesis. Suppose the specified subquotient-closed category of nonnegative, absolutely graded, coordinate-compatible residual \(H\)-modules has every nonzero bottom in degrees at most \(b\). Then every compatible integral lattice is generated by its block through \(b\). In particular

\[
\operatorname{Ann}_R(H^\#/H)
=\operatorname{Ann}_R(H^\#_{\le b}/H_{\le b})
=\pi^\delta R.
\]

This yields the previous exact conductor and critical-state bounds without a cofinite conformal base. A finite span of the coordinate states \(E_m\) in the **linear** level-zero presentation is already a sufficient source of the bottom bound. Neither that finite span nor the bottom bound is supplied for every target.

Put \(d=\operatorname{rank}H^\#_{\le b}\). At most \(d^2\) actual returning mode/coordinate paths generate the finite return algebra, and at most \(d^3\) actual returned-product maps generate the finite product table. Their stable blocks \(H_{\le b}\subseteq E\subseteq H^\#_{\le b}\) reconstruct all compatible intermediate lattices. Product closure under the table is equivalent to being an actual normalized coordinate-stable vertex overorder. Every strict chain has length at most \(\operatorname{length}_R(H^\#_{\le b}/H_{\le b})\).

The tables retain paths through arbitrarily high intermediate weights. Their finite cardinality is not an effective weight cutoff or a certificate that a temporarily stable enumeration is complete.

With certified tables supplied, the [overorder saturation construction](../work/coordinate-digit-overorder.md) gives the least overorder containing a proposed \(x/\pi\), or rejects it by an actual returned product outside the dual lattice. It terminates within the finite block-length bound. But the obvious canonical digit enlargement is impossible at three. For the actual coordinate-flow state \(v_m=L_{-2}^m\mathbf1/m!\),

\[
B(v_m,v_m)=4^m\binom{3n+m-1}{m},
\qquad
B(v_{3^r},v_{3^r})\in R^\times
\quad(3^r>3n-1).
\]

Consequently \(v_{3^r}/\pi\notin H^\#\) at every such height, independent of whether its full \(C_2\)-class survives. Its line is an integral orthogonal summand in every normalized overorder. Alternate representatives modulo \(C_2\) and new mixed product witnesses remain available; maximality has not been shown to imply cofiniteness.

### Charged primary contribution

The [charged primary theorem](../work/charged-primary-two-trace.md), with its [symbolic coefficient certificate](../work/charged-primary-two-trace.py), evaluates the derivative row generated by all seed weight-two primaries. Put \(P=\ker L_1\cap\ker L_2\subset V_2\), \(d=\dim P\), \(D=\dim V_n\), and use its actual coevaluation to define

\[
W=\sum_i(a_i)_1a^i,\qquad Z_P=\sum_i o(a_i)o(a^i).
\]

The complete derivative contraction has explicit rational coefficients \(a_N,b_N\), and gives

\[
\operatorname{Tr}_{V_n}\Omega_P
=\left(2+\frac{a_N}{3}\right)dD
+\frac{2b_N}{m^3}\operatorname{Tr}_{V_n}Z_P.
\]

The calculation retains the descendant cross terms and the central return in the permutation-coordinate action. Modularity makes every \(o(a_i)\) traceless on \(V_n\). With an actual zero-mode-stable lattice and primary pairing conductor \(\delta_P\), symmetric matrix trace parity proves

\[
\boxed{\pi^{\delta_P}n\operatorname{Tr}_{V_n}\Omega_P\in2R
\quad(p=2).}
\]

At three, choose the allowed prime \(m\) with \(nm\equiv1\pmod9\) when \(3\nmid n\). The derivative Gram factors become units, and an ordinary OPE lattice gives \(\pi^{\delta_P}n\operatorname{Tr}\Omega_P\in R\). The primary conductor itself is not removed.

These rows are orthogonal to the previously evaluated total stress and current rows. Hence the actual decomposition is

\[
\Omega_{m,n}=\delta_N I+\Omega_{\mathrm{cur}}+
\Omega_P+\Omega_{\mathrm{rest}},
\qquad \delta_N\in\tfrac14+2\mathbb Z_{(2)}.
\]

The new bound removes a specified nonvacuum row from the uncontrolled complement under the stated conductor conditions. It leaves the stress/complement trace cancellation, the full affine sector and the other primary descendants unresolved.

## Selected model and complete charged reduction

### Literal original stress obstruction

The [split vacuum model theorem](../work/split-vacuum-model-obstruction.md) closes the complementary output gap for a selected model of **every** target with \(n\equiv2\pmod3\). Let \(M\) be a supplied fully coordinate-stable normalized vertex order, \(\mathcal B_c\) its actual coordinate vacuum algebra, and \(p\) the rational vacuum-Virasoro projection. For sufficiently large finite \(a\), the actual order

\[
A^{(a)}=\mathcal B_c+\pi_R^aM
\]

has \(p(A^{(a)}_h)=(\mathcal B_c)_h\) in the two specified grades \(h=2,8\). It remains mode closed, fully coordinate stable, full rank in every grade, and normalized with integral pairing. These two projections are literal lattice splittings; no global integral vacuum projection is asserted.

After the canonical quadratic ramification, write \(e=v_\varpi(3)\), \(t=v_\varpi(40n+1)\). The weight-eight vacuum lattice is the accepted orthogonal sum \(\Lambda_8^0\perp Sz\). Sums and intersections preserve its split from the ambient complement, so the canonical midpoint and relation row have

\[
C_8\cap\mathcal W_8
=\Lambda_8^0\perp\varpi^{-r}Sz,
\qquad r=\min\{t,(e+t)/2\}.
\]

For \(n\equiv2\pmod3\), \(t\ge e\), hence \(r\ge e\). The relation lift is literally \(y=z/\varpi^e\in C_8\cap\mathcal W_8\). Thus

\[
\delta=0,\qquad \mathfrak o=0.
\]

The grade-two splitting gives \(B(\omega,A_2)=12nS\subset3S\), so \(\omega\in I=A\cap3U\) and all ordinary Virasoro images lie in \(I\). These are the actual radical premises needed for the nine-input syzygy. The argument therefore requires no conformal-line hypothesis on \(V_2\). Its original source has

\[
e_2=\frac{2n^2J_z}{R_z\varpi^e}\bmod S\ne0,
\qquad \operatorname{Ann}_S(e_2)=3S.
\]

The three literal outputs lie in \(A+C\), and the only auxiliary fillers used are \(Ht_i\) with actual \(t_i\in U\). Ordinary stress Ward equations already require each coefficient functional to kill \(H=T+L_0\). Pairing the three outputs with \((\ell_2,\ell_1,\ell_0)\) telescopes to \(e_2\), while their relation membership makes the same value zero. This excludes even an ordinary stress Ward lift through \(Q^2\), without imposing the additional divided-translation normalization.

The quantifier is existence of the constructed obstructed model for each such target. It does not obstruct every compatible model, decide the complementary class of a previously fixed model, or give a counterexample to Lin–Pei divisibility. A proof depending on a different model selection would need to establish that selection and its required properties.

### Actual collision attachment

The [independent collision construction](../work/second-distribution-collision-attachment.md) supplies the missing finite attachment of the non-scalar unary repair. For an ordered collision integrating the first field into the second, the actual integral residue satisfies

\[
\mathcal R N_1=\mathcal R H_1=0,\qquad
\mathcal R N_2=N_{\mathrm{out}}\mathcal R,\qquad
\mathcal R H_2=H_{\mathrm{out}}\mathcal R.
\]

Thus its map on independent distribution algebras is \(\mathscr D_2\otimes\mathscr D_2\xrightarrow{\varepsilon\otimes1}\mathscr D_2\). The Hasse residue identity establishes this before reduction, without canceling two on torsion coefficients. Its tensor bar map retains every fused state, scalar vacuum return and kernel derivative. All paths through the existing three-input residue diagram induce the same algebra map, so its actual collision identity lifts to an integral higher cell.

For an arbitrary, possibly nonhorizontal section \(a\), the ordinary-to-second-distribution comparison cone has the literal chains

\[
\begin{aligned}
\mathsf u_i(a)&=(a[\mathsf h_i],-H_i a),\\
\mathsf k_i(a)&=(a[\mathsf d_i|\mathsf d_i],
((1-N_i)a)[\mathsf d_i]),\\
\partial_{\mathrm u}\mathsf u_i(a)&=0,\qquad
\partial_{\mathrm u}\mathsf k_i(a)=-2\mathsf u_i(a).
\end{aligned}
\]

Collisions augmenting field \(i\) kill both components by the actual residue identity. Collisions retaining it transport both chains to that output field. This keeps the nonconstant root-kernel returns, rather than treating those kernels as horizontal.

Apply this to the full scalar root relation \(b_{\mathrm{col}}\mathscr R=d\mathcal Q-iT_{\mathrm{old}}\), with \(d\in2R\). Mark its original integrated free dual field. The old face removes that field, hence augments its distribution factor, while the original relation itself retains \(T_{\mathrm{old}}\). In the resulting total comparison cone,

\[
\Omega=\mathsf u_3(\mathscr R)+\frac d2\mathsf k_2(\mathcal Q),
\qquad
\partial\Omega=0,\qquad
\partial\mathsf k_3(\mathscr R)=2\Omega.
\]

In the specified attachment through three fields, an actual iterated residue and remaining Laurent constant term evaluate the root kernel to one at every sewing order. Combined with the augmentation derivation detecting \(\mathsf h_3\) modulo two, this gives

\[
\Phi(\Omega)=1\bmod2,\qquad
\operatorname{Ann}_S[\Omega]=2S,\qquad
\Phi(Q^a\Omega)=Q^a\bmod2.
\]

This functional has not been extended across arbitrary four-field collision chains. Actual state fusion can transfer a unary marker from an ordinary allowed field into a dual-valued product, so a projection onto permanently dual-colored markers is not a global chain map. Higher collision and cyclic faces must address the displayed finite period. The original source correction fiber still has \(\partial c=du-z\), with its retained nonzero \(z\) in the stated scalar model. The original root class, original root Tor and unary-comparison Tor remain.

### Eventual primary support and actual lattice

The [eventual-primary theorem](../work/eventual-primary-virasoro-lattice.md) proves a new constraint for every target, with no VOA unitarity premise. Let \(b_h\) be the dimension of its Virasoro-primary space of weight \(h\). The accepted Virasoro decomposition gives

\[
\sum_{h\ge1}b_hq^h
=q^n\phi(q)P(j(q))-(1-q),
\qquad \phi(q)=\prod_{r\ge1}(1-q^r).
\]

The monic top term is \(E_4^{3n}/\phi^{24n-1}\). A direct colored-partition estimate shows that its coefficients have strictly larger exponential rate than every lower \(j\)-power. Consequently

\[
b_h>0\quad\text{for every sufficiently large integer }h,
\qquad
\log b_h=\pi\sqrt{\frac{2(24n-1)h}{3}}+o(\sqrt h).
\]

For any actual graded vertex lattice \(A\), put \(J_A=A\cap\mathcal W\). The ordinary Virasoro Zhu polynomial \(P_a(X)\) of \(a\in J_A\) acts on each nonzero primary space of weight \(h\) as \(P_a(h)\). Its zero mode preserves the entire finite lattice \(A_h\), so its characteristic polynomial makes \(P_a(h)\in R\). No integral primary projector is needed. Newton interpolation on a sufficiently long consecutive interval gives

\[
P(J_A)\subseteq\operatorname{Bin}_R(X)
=\bigoplus_{j\ge0}R\binom Xj,
\]

with equality when \(A\) contains the actual coordinate vacuum hull.

For weight \(2m\), the leading PBW functional \(\lambda_m=m![L_{-2}^m\mathbf1]\) is therefore integral on \((J_A)_{2m}\). It kills \(C_2(\mathcal W)_{2m}\) and takes the signed coordinate state \(q_m\) to \(1\). When \(A\) contains the coordinate hull, the resulting algebra map splits the coordinate divided-power algebra:

\[
\Gamma_R(x)\hookrightarrow J_A/C_2(J_A)
\twoheadrightarrow\Gamma_R(x).
\]

In particular, at every residue prime and every index,

\[
\frac{q_m+c}{\pi}\notin A
\qquad
\bigl(c\in C_2(\mathcal W)_{2m}\text{ rational}\bigr).
\]

This excludes all Virasoro-only representative changes, even ones canceling a norm. It concerns the actual intersection, not a dual or projected lattice. Mixed nonconformal products can have a vacuum-Virasoro output outside \(C_2(\mathcal W)\), so no corresponding assertion about \(A/C_2(A)\) follows. Such products remain the necessary input for improving the full quotient. Eventual Virasoro primaries are also not automatically bottom vectors for the full residual mode algebra.

### Entire charged operator

The [Möbius row theorem](../work/charged-mobius-row-contraction.md), with its [exact coefficient certificate](../work/charged-mobius-row-contraction.py), now reduces every row of the charged operator. Put \(Q_h=\ker L_1\cap B_h\), let \(\mathsf C_h=(1\otimes r)\operatorname{coev}(Q_h)=\sum a\otimes b\), and define

\[
t_h(s)=\binom{s+h-1}{2h-1},\qquad
r_h=\operatorname{Tr}_{Q_h}r,\qquad
W_{h,\ell}=\sum a_\ell b,\qquad
Z_h=\sum o(a)o(b).
\]

The actual characteristic-zero orthogonal decomposition is \(B_s=\bigoplus_{h=1}^sT^{[s-h]}Q_h\). A divided \(\mathfrak{sl}_2\) commutation identity gives explicit **integer** coefficients \(w_{h,j}(N)\), \(A_{h,\ell}(N)\), with full row actions

\[
\begin{aligned}
\mathsf K_h
&=r_hI+\frac{(-1)^h}{t_h(N)}
\left(w_{h,0}(N)Z_h+
\sum_{\ell=0}^{2h-2}A_{h,\ell}(N)o(W_{h,\ell})\right),
\qquad h\le N,\\
\mathsf D_h
&=\frac{(-1)^h\binom{2N-1}{h-1}^2}{t_h(2N)}Z_h,
\qquad h\le2N.
\end{aligned}
\]

Thus the complete selected defect is

\[
\frac{E_0}{m}
=\operatorname{Tr}_{\mathcal M_N}
J\left(\sum_{h=1}^N\mathsf K_h-
\sum_{h=1}^{2N}\mathsf D_h\right).
\]

The first contraction's pure vacuum OPE return sums to the integer \(D\sum_{h\le N}r_h=D\operatorname{Tr}_{B_N}r\). Every nonvacuum return and the full second contraction remain. This is an expression for the entire earlier complement, with its actual multiplication data retained.

The coefficient certificate passed 42 exact comparisons against a separate rational quasiprimary-descendant decomposition and recovered the two known low rows. The all-weight proof is the divided commutation identity. No separate coordinate factorial denominator remains in the coefficients, but the actual quasiprimary coevaluations, their integral projection conductors, and the displayed derivative Gram factors remain. The formula alone does not cancel the stress quarter-residue or prove the selected trace congruence.

## Finite return and charged symmetry

### Maximal order and nonlinear return

The [maximal-overorder theorem](../work/maximal-coordinate-overorder.md) constructs a maximal normalized fully coordinate-stable overorder of any supplied actual order \(A\), without assuming a residual bottom bound. Every such overorder lies in the graded pairing dual \(A^\#\); the finite length of each grade permits successive maximalization. Adjoining a finite rational seed has an exact alternative: its actual mode and coordinate closure is a normalized overorder, or a finite expression returns a vacuum scalar of negative valuation and the closure is all of \(V_F\). At a maximal order every missing dual seed has such a failure certificate. Its first failed product must be nonlinear in the new seed, since old-state paths preserve the dual module.

The [return-degree theorem](../work/maximal-return-compactness.md) makes the missing uniformity quantitative. Put \(U=A^\#\) and \(J_e=A\cap\pi^eU\). This is an actual coordinate-stable two-sided \(A\)-ideal. If \(a\in J_e\), \(y=\pi^{-s}a\in U\), and a vacuum tree uses the seed \(y\) exactly \(r\) times, then

\[
P(y)\in\pi^{e-sr}R.
\]

For a primitive Smith vector of dual exponent \(e\), the one-step seed \(a/\pi\) therefore needs more than \(e\) occurrences in every failed return. Consequently a global bound \(D\) on this degree gives

\[
\boxed{\pi^{D-1}A^\#\subseteq A.}
\]

Over a finite-residue DVR, every fixed finite block has a finite table of actual nonlinear returns detecting every missing seed in that block. Finite residue-digit Newton interpolation gives the table without completing the DVR. At a maximal order, the accepted absolute-bottom hypothesis first sends every missing seed into one bounded block by an old linear path; composing with its finite table supplies a global degree bound. Thus

\[
\text{residual absolute-bottom bound}
\Longrightarrow\text{uniform nonlinear return degree}
\Longrightarrow\text{uniform pairing conductor},
\]

where the first implication uses maximality and finite residue field. Neither converse is asserted. For actual overorders \(A\subseteq B\), the canonical interpolation

\[
C_t=\sum_{r\ge0}\pi^{-\lfloor tr\rfloor}(A\cap\pi^rB),
\qquad 0\le t\le1,
\]

is again a normalized coordinate order. Its Smith exponents are \(\lfloor td_{hi}\rfloor\). Hence an unbounded-conductor extension has proper intermediate extensions agreeing with \(A\) through any prescribed finite weight. Finite-block observations alone cannot rule out that alternative, and finite detection of overorders is vacuous at a maximal order; the dual need not itself be an overorder.

The [dual-product theorem](../work/dual-product-return-collapse.md) gives another exact reduction. Set

\[
\mathcal P=\operatorname{span}_R\{u_m v:u,v\in U\},\qquad
\mathfrak i=\operatorname{span}_R B(U,U).
\]

Actual adjoint and commutator identities imply \(\mathcal P_0=\mathfrak i\mathbf1\) and make \(\mathcal P\) an \(A\)-module. Either \(\mathfrak i=\pi^{-\delta}R\), with the optimal conductor \(\pi^\delta U\subseteq A\) and \(U\subseteq\mathcal P\subseteq\pi^{-\delta}U\), or already

\[
\mathfrak i=F,\qquad \mathcal P=V_F.
\]

Thus finiteness of this single bilinear span in any one nonzero output grade is equivalent to a uniform dual conductor. For fixed \(a,b\in A_d\) with \(\mu=B(a,b)\ne0\), the one scalar return module \(\mathfrak j_b=\operatorname{span}_R B(b,\mathcal P_d)\) satisfies \(\mu\mathfrak i\subseteq\mathfrak j_b\subseteq\mathfrak i\). At three, a fixed coordinate state \(L_{-2}^{3^r}\mathbf1/(3^r)!\), with \(3^r>3n-1\), has unit norm and gives \(\mathfrak j_b=\mathfrak i\). Its output grade is fixed, but its two dual input weights remain unrestricted. No finite spanning certificate for that channel is supplied universally.

### Formal coordinate bottom criterion

The [formal-coordinate theorem](../work/formal-coordinate-bottom-certificate.md) supplies a precise sufficient identity for the stronger bottom bound. Use the actual linear level-zero presentation \(Q_A=A/O^{\mathrm{pres}}_0(A)\), without assuming native associativity at two. The actual state product \(*\) satisfies \(o(a*b)=o(a)o(b)\) on every lowest space by the integral iterate formula. The fixed coordinate series

\[
Z(t)=\sum_{m\ge0}E_mt^m
\]

acts on a bottom of absolute grade \(h\) as \((1+t)^hI\). Define its powers by a fixed bracketing of actual state products. If a polynomial

\[
F(t,Y)=\sum_j f_j(t)Y^j\in R[t,Y],\qquad \overline F\ne0,
\]

has the **whole-state, whole-series** relation

\[
F(t,Z(t))\in O^{\mathrm{pres}}_0(A)[[t]]+\pi A[[t]],
\]

then every residual bottom satisfies \(\overline F(t,(1+t)^h)=0\). Distinct \(h\)'s give distinct elements of \(k(t)\), and comparison of highest polynomial degrees gives

\[
\boxed{\#\{h\}\le\deg_Y\overline F,\qquad
h\le\max_j\deg_t\overline f_j.}
\]

A finite table \(Z*W_i=\sum_jP_{ij}(t)W_j\) modulo the same actual relations, with \(W_1=\mathbf1\), gives the sharper bound \(h\le\max_{ij}\deg_t\overline P_{ij}\). To be a finite certificate, its formal state families and witnesses must have finite uniform formulas; finitely many checked coefficients are insufficient. Indeed any finite scalar binomial tests compatible with the vacuum also allow all sufficiently highly divisible weights \(p^s q\). Generic holomorphy only gives separately cleared relations for individual coefficients and does not yield the required primitive formal identity.

### Mixed product and ternary residue

The [mixed-primary calculation](../work/mixed-primary-coordinate-boundary.md), with its [new coefficient certificate](../work/mixed-primary-coordinate-boundary.py), exhibits an actual \(C_2\)-state \(a_{-5}b\) from unit-paired weight-one primaries whose rational vacuum-Virasoro projection has a unit leading coordinate coefficient at three when \(3\nmid n\), but belongs to no actual vertex lattice. Its exact projected Zhu denominator ideal is \(3nR\) at three and \(8nR\) at two. Thus even a favorable projected coefficient is not a literal full mixed relation. An integral tensor vacuum retraction preserves the full \(C_2\) and linear level-zero quotients; tensoring the actual bad coordinate hull with a good lattice model retains the infinite coordinate span despite unit-paired nonconformal primary support in every positive weight. This is a boundary for that method premise, not a divisibility-family test or a counterexample to the target.

There is also a positive [full-state current-return theorem](../work/current-coordinate-vacuum-return.md), with its [PBW certificate](../work/current-coordinate-vacuum-return.py). For an actual weight-one primary \(a\), integral coordinate covariance and a division-free Faber recurrence prove an entire series identity whose first coefficient is

\[
a_mq_j=0\quad(j<m),\qquad
\boxed{a_mq_m=(-1)^{m+1}T^{[m-1]}a\quad(m\ge1).}
\]

If fixed current primaries \(a,b,c\) have \(a_1(b_0c)=C\mathbf1\), it follows that

\[
\boxed{c_1b_{m-1}a_mq_m=(-1)^mC\mathbf1.}
\]

When \(C\) is a unit, every \(q_m\) is a cyclic generator of the actual adjoint module, including after reduction; its surviving class cannot be a new positive bottom in an adjoint quotient. The return also excludes \(q_m/\pi\) from the dual. These are therefore not the missing dual seeds whose failure requires a nonlinear return. Only three fixed current labels are used, but the mode indices grow with \(m\).

For two fixed primary inputs of weight \(h\), in contrast, the exact entire two-point coordinate kernel has zero coefficient modulo \(p\) at every pure digit \(p^e>2h-1\); the cancellation persists through arbitrary divided translations of those two inputs. Three unit-coupled currents give actual unit mixed rows at every index, so that two-insertion limitation does not extend to arbitrary words in finitely many labels.

The same tensor construction can simultaneously have the unit current triple and an infinite full coordinate span. Its integral vacuum retraction rules out any nonzero primitive formal polynomial relation of the preceding subsection. Thus adjoint cyclicity and the uniform three-mode return do not supply that formal relation, a bottom bound for arbitrary residual modules, or a good model. Targets with \(V_1=0\) are outside the unit-current premise.

The [ternary residual theorem](../work/residual-restricted-virasoro.md) identifies additional actual structure in the charge-\(8n\) deflated algebra \(\mathcal W\). On its whole state space the new Virasoro modes satisfy

\[
\ell_j^3=\delta_{3\mid j}\ell_{3j}.
\]

The key operator identity is \(\ell_{-2}=F_3\) and \(F_3^3=1680F_9=0\), using the supplied divided negative flow before reduction. The modular Virasoro field identity then gives every mode. With

\[
e_m=\ell_{3m+1},\qquad f_m=2\ell_{3m-1},\qquad h_m=\ell_{3m},
\]

these are affine \(\mathfrak{sl}_2\) operators at the **nonzero** level \(2n\), with actual degree shifts \(-(3m+1),-(3m-1),-3m\). Hasse translation combines the horizontal action with the loop substitution \(t\mapsto t-s^3\), so its divided information exceeds the ordinary Lie brackets.

For \(m>0\), \(3\nmid m\), the genuine Weyl pair \(X_m=h_{-m}\), \(D_m=(nm)^{-1}h_m\) gives the positive integer dimension factorization

\[
\operatorname{ch}_{\mathbb Z}\mathcal W(q)
=\prod_{m>0,\,3\nmid m}(1+q^{3m}+q^{6m})
\operatorname{ch}_{\mathbb Z}K(q).
\]

Nevertheless \(X_m\mathbf1\in C_2(\mathcal W)\) and \(D_mX_m\mathbf1=\mathbf1\), so the Weyl trace cannot descend to that quotient. Only the subalgebra generated by the deflated conformal vector has proved finite ordinary \(C_2\) and Zhu quotients, respectively quotients of \(k[x]/(x^3)\) and \(k[x]/(x^3-x)\). Neither equality with \(\mathcal W\) nor finite generation under that subalgebra or its coordinate enlargement follows. Moreover the higher pairing layers carrying \(\dim V_n\) do not factor through the form-radical quotient: the old radical conformal vector still acts there by the unit \(n\). The restricted structure therefore supplies no critical-rank congruence by itself.

### Charged symmetry and unsplit comparison

The [charged symmetry theorem](../work/charged-trace-symmetry.md) restricts every quadratic quasiprimary scalar exactly to

\[
E_h=Q_h^{s,k},\qquad s=\text{factor interchange},\quad
k=r_0\otimes r_0.
\]

Twisted cyclicity gives this restriction over the fraction field. With the actual reflected coevaluation conductor \(\delta_{E,h}\) retained, integral norm-tensor identities prove

\[
\boxed{\pi^{\delta_{E,h}}z_h\in4R\quad(h\text{ odd}).}
\]

For \(h=2r\), its residue modulo four is a quadratic contraction on the canonical diagonal quotient

\[
(\Lambda\otimes\Lambda)_{2r}^{s}/(1+s)(\Lambda\otimes\Lambda)_{2r}
\cong F^*(\Lambda_r/2\Lambda_r).
\]

It is computed by one-point traces, squared two-point traces and the second characteristic coefficient \(e_2\) of the actual zero-mode matrices; Newton's formula gives \(\operatorname{Tr}X^4\equiv(\operatorname{Tr}X)^4+2e_2(X)^2\pmod4\). Full positive coordinate stability makes the occurring diagonal classes reflection fixed and annihilated by every positive divided \(L_1\) operator after Frobenius pullback. This does not identify them with reductions of liftable quasiprimary states. The weight-two quadratic row is even after its conductor, and is divisible by four if \(V_1=0\). An actual stress-square line survives in \(E_4\), with quadratic contribution \((nm)^2\dim V_n/144\).

These gains are not free integral projections: \(\delta_{E,h}\le\delta_{Q,h}+v_\pi(4)\), which can spend the entire apparent factor of four. Singular OPE returns and derivative Gram factors remain. The separate [unsplit return comparison](../work/charged-unsplit-return-comparison.md) recombines all rows at the original base grades before charging those individual factors. Write

\[
R_s=G_s^{-1}A_s,\qquad s=N,2N,
\]

for the actual endomorphism-valued return matrices, with original Gram matrices \(G_s\) and integral full mode kernels \(A_s\). Then

\[
\mathcal O=\operatorname{ptr}_N R_N-\operatorname{ptr}_{2N}R_{2N}.
\]

Only the original grade discriminants remain in this expression. The integral divided-translation map \(D=T^{[N]}:L_N\to L_{2N}\) has the exact relative criterion

\[
R_N-HD\in\pi^a\operatorname{End}_R(L_N)\otimes\mathcal A,
\qquad
R_{2N}-DH\in\pi^a\operatorname{End}_R(L_{2N})\otimes\mathcal A,
\]

where \(H\) may be rational and \(\mathcal A=\operatorname{End}_R(\mathcal M_N)\). Partial-trace cyclicity cancels its poles and gives \(\mathcal O\in\pi^a\mathcal A\). An explicit Smith-matrix test decides this sufficient finite condition; its paired diagonal equations incur no cost from the nonprimitive translation image. The weaker selected-scalar version and an enlargement by actual nonconformal maps are also available. No universal matching return \(H\) has been constructed.

### Harmonic cover and matrix trace

The [cyclic-cover selection rule](../work/charged-cover-stabilizer.md) is

\[
\sum_i b_i(s_i-n)\equiv0\pmod m,
\]

with branch cotangent weights \(b_i\). Every critical charge-zero input \(s_i\equiv n\) passes this rule, at all allowed descendant grades. The unmarked three-charge section vanishes for the chosen auxiliary primes, but the critical marked cotangent factors cancel its Hodge character. For the four-charge hyperelliptic cover, the [complete stabilizer calculation](../work/charged-harmonic-contraction.md) excludes any lifted order-three automorphism; the unique additional modulus for this fixed charge assignment is \(t=1/2\), where an actual order-four symmetry occurs.

Its rational four-point kernel, including a matrix partial contraction, has an anti-invariant numerator

\[
p(t)=(2t-1)\mathbf Q(t(1-t)),\qquad
\deg\mathbf Q\le\left\lfloor\frac{3h-1}{2}\right\rfloor,
\qquad h=nm.
\]

This coefficient change preserves the exact finite conductor over a DVR. Catalan extraction gives

\[
\mathcal C_{2h}=\mathcal V_{2h}
+\sum_k\operatorname{Cat}_{2h-k-1}\mathbf Q_k,
\qquad \mathbf Q_0=(\dim V_n-1)I.
\]

Here \(\mathcal V_{2h}\) is a retained actual Casimir zero-mode return. After the actual matrix conductor, only \(\mathbf Q_{2h-2^b}\) and \(\mathbf Q_{2h-2^{b+1}}\) contribute modulo two, where \(2^b<h<2^{b+1}\). Neither is the vacuum coefficient. A mode-closed charged lattice supplies the upper bound \(2\delta_{\mathrm{top}}\) for this matrix conductor; it does not make it zero.

The [contraction bridge](../work/charged-cover-contraction-bridge.md) now relates these matrices to the **original** two-block trace, with physical reflection, both top coevaluations and every positive charged intermediate level retained. For \(N=2h\),

\[
\boxed{
\frac{G_{\mathrm{sh}}}{m}
=\sum_{r+s=2N}\operatorname{Tr}(\mathcal C_r\mathcal R_s),
\qquad
\frac{F_0}{m}
=\sum_{\substack{a+b=N\\i+j=N}}
\operatorname{Tr}(\mathcal C_{a,i}\mathcal R_{b,j}).}
\]

Thus \(E_0/m\) is the difference of the \(x^Ny^N\) and \(x^{2N}y^0\) coefficients in one actual matrix convolution. The harmonic identity replaces its central second-contraction summand only. If \(\mathfrak T\) retains the full first contraction, every noncentral second term and \(\mathcal V_N\mathcal R_N\), then the exact dyadic reduction after a joint scalar conductor is

\[
\pi^\delta E_0/m
\equiv\pi^\delta\mathfrak T
-\pi^\delta\operatorname{Tr}
\bigl((\mathbf Q_{N-2^b}+\mathbf Q_{N-2^{b+1}})\mathcal R_N\bigr)
\pmod{2R}.
\]

No vanishing of this retained expression, or automatic gain modulo four, has been proved. Scalar harmonic traces alone cannot replace the matrix pairings in this equation.

The [integral harmonic model](../work/charged-harmonic-model.md) independently gives the exact node \(v_+v_-=\lambda\), \(\lambda^m=2\), and an integral Hodge basis preserving the order-four action. Its specified four-point frame comparison is \(F_{\mathrm{st}}=\lambda^n2^{3nm}F_{\mathrm{old}}\). The internal seed channel begins at grade \(n\), with subsequent grades \(n+km\), so it is not a vacuum channel. This explicit coordinate and Hodge comparison supplies no unproved integrality of a conformal block or its inverse pairing.

### Pointed marker correction and cyclic root

The [four-field transfer](../work/four-field-marker-transfer.md) supplies an actual failure of the scalar detector's zero extension. On its stated conformal-line branch, the free dual stress label \(\epsilon\omega/(12n)\) and an ordinary stress field fuse to a scalar dual return and positive-weight dual returns. A marker on the retained ordinary field moves to that fused output. The scalar-only functional evaluates this full boundary to a unit modulo two, already at the node:

\[
\overline{\zeta(t,0)}=\frac{t^2}{(t-1)^4}.
\]

The [full-state correction](../work/full-state-marker-correction.md) gives a positive construction on a specified **finite** attachment. Its earlier arbitrary-kernel assertion was too broad: the batch-40 [spectator-diagonal countertest](../work/root-inclusive-state-correlation.md#the-spectator-diagonal-countertest) supplies an omitted unit residue. The corrected carrier contains the displayed root diagram and the particular conformal parent \(\mathcal A\), with its last-field marker, their literal faces, distinguished-field unary operations and the original coefficient resolution. It does not contain arbitrary marked or coefficient-state replacements or arbitrary four-field kernels. At \(Q=0\), the actual correlation

\[
\Theta(c;m,a;z)
=\operatorname{pr}_{\epsilon M_0}
Y(t^{L_0}a,t-1)Y(z^{L_0}c,z-1)m
\]

defines the coefficient part of a pointed unary-comparison cochain after reduction \(R/dR\to R/2R\). It factors through the actual main quotient while retaining its free resolution and the separate free integrated and auxiliary labels. Ward residue calculus includes the literal marked, collision and paired node faces. The free auxiliary stress coefficient supplies exactly the value missing from the zero extension. Consequently

\[
\boxed{\operatorname{Ann}_{R_t}[\Omega|_{Q=0}]=2R_t}
\]

in this **corrected finite pointed ordinary-unary carrier**. This is not an additional cone on the original root old-source inclusion, and the cochain is not asserted to vanish on that entire old source. It does not detect positive sewing powers in the enlarged attachment. An explicit unary homotopy also replaces the positive-weight fused remainder by its actual Witt coefficient while retaining its collision and ordinary-source terms. The original broader annihilator claim is withdrawn; only this restricted conclusion and the separately specified finite extension below are retained.

On the same four-field section with the marker placed on the earlier dual input, the corrected formula instead evaluates its boundary to \(-t^2/(t-1)^4\) modulo two. That orientation is outside the proved pointing. Thus neither assigning this correlation to every moving marker nor forgetting the marker position gives a full extension.

The [cyclic distribution construction](../work/cyclic-marker-transfer-attachment.md) identifies the missing root data. A separate coefficient-root factor makes cyclic permutation an actual map on the distribution algebra. In the explicitly specified total-augmentation fibre, root elimination gives

\[
\mathsf d_0=-\sum_i\mathsf d_i,\qquad
\mathsf h_0=\sum_i\mathsf h_i+
\sum_i\mathsf d_i+\sum_{i<j}\mathsf d_i\mathsf d_j.
\]

The induced root rotation has literal ordinary-source homotopies

\[
\tau\mathsf u_r=\sum_i\mathsf u_i+\partial\mathsf t_r,
\qquad
\tau\mathsf k_r=\sum_i\mathsf k_i-2\mathsf t_r+\partial\mathsf s_r,
\]

so modulo four the Tor transport retains \(\partial(2\mathsf s_r)\). This fibre is an algebraic carrier, not an assumption that the actual coefficient module's total action vanishes. At three moving fields the cyclically invariant relative augmentation direction is \(\chi_1+\chi_2+\chi_3\); it still gives the same unit on the four-field boundary. At four moving fields such an invariant direction is zero. These facts concern the unary distribution direction, not full native cyclic homology.

The Hopf coproduct supplies the two marker terms required for a constant unit insertion, but the actual geometric insertion kernel has nonzero first and second distribution returns. Its root and auxiliary-coordinate derivatives compensate the scalar kernel derivative only after they are retained. There are also two state-domain requirements: the original ordinary moving lattice lacks a unit when \(I_0=dR\mathbf1\), and moving a main coefficient \(U/C\) into a free integrated position must transport the entire resolution \(C\to U\). Otherwise the proposed image of the root Tor cycle has boundary \(-dv\). The position comparison is \(\operatorname{Cone}(U\hookrightarrow(C\to U))\simeq C[1]\), which must remain with the original relation \(\partial c=du-z\). No full native Connes operator, global detector, or original-source primitive has been obtained.

### Finite positive-conjugation criterion

The [finite conjugation theorem](../work/finite-conjugation-positivity.md) returns to the full nonunitary scope. For a fixed finitely generated target, actual multiplicative antilinear involutions form the real zero set of finitely many literal OPE polynomial equations on a finite generating block. Their invariant Hermitian forms are nondegenerate in every grade, so grade signatures are constant on each of the finitely many connected components. There is therefore a VOA-specific finite cutoff \(N_V\) such that positivity through that cutoff is equivalent to positivity everywhere.

This is non-effective and does not prove existence of a real point or a positive component. Continuous deformation within the solution set, and conjugation by a VOA automorphism, cannot change any grade signature. A selected sufficient criterion tests asymptotic positive semidefiniteness of creation-mode Gram matrices for the finitely many quasiprimary spaces through \(N_V\); their leading matrices are the actual vacuum OPE pairings. For an ordinary holomorphic module the lower terms vanish exactly, so induction reproduces the unknown vacuum pairing. A twisted version retains genuine additional ground-state returns but requires its own compatible pairing and positivity. No universal positive construction or universal arithmetic conclusion is inferred.

## Maximal model boundary and charged return

The fortieth batch retains the original universal target while resolving several proposed intermediate implications. The maximal-model result below is an actual counterexample to those implications, inside an eligible VOA that also has good integral models. The coordinate and charged results supply positive relation-level operations. None makes the missing model selection, arithmetic cancellation or positivity premise automatic.

### Actual maximal countermodel

Fix \(R=\mathbb Z_{(p)}\), \(p=2\) or \(3\), and the standard self-dual coordinate order \(L=\bigoplus_\gamma L_\gamma\) in the actual holomorphic lattice VOA \(V_{E_8^{\oplus3}}\). For a primitive integral charge functional \(\ell\), put \(\lambda(\gamma)=\sqrt2\ell(\gamma)\). The [irrational-charge construction](../work/irrational-charge-maximal-order.md) proves that

\[
\boxed{
A_\lambda=\bigoplus_\gamma
\pi^{\lceil\lambda(\gamma)\rceil}L_\gamma,
\qquad
A_\lambda^\#=\bigoplus_\gamma
\pi^{\lfloor\lambda(\gamma)\rfloor}L_\gamma,
\qquad
\pi A_\lambda^\#\subseteq A_\lambda
}
\]

is a normalized fully coordinate-stable **maximal** vertex order with exact pairing conductor one. The irrational number chooses ordinary integer exponents; it is not a VOA coefficient. Maximality allows arbitrary proposed charge mixing. Actual integral neutral modes make the residual Fock sectors simple and pairwise nonisomorphic, forcing any overorder to include a pure missing exponential. Repeated actual leading products then give a negative-valuation vacuum return.

The minimum number of occurrences of such a seed in any failed return tree is exactly

\[
\boxed{
\nu_{A_\lambda}
\bigl(\pi^{\lfloor\lambda(\gamma)\rfloor}e^\gamma\bigr)
=\left\lceil\frac1{\{\lambda(\gamma)\}}\right\rceil,
\qquad \ell(\gamma)\ne0.
}
\]

The upper bound uses the actual old state of charge \(-r\gamma\); charge conservation and the ceiling inequality prove the matching lower bound for every mode tree, including arbitrary old inputs and coordinate operations. The fractional parts approach zero in this one fixed DVR and VOA, so these exact degrees are unbounded. Ceiling deficits also show that no finite set vertex-generates \(A_\lambda\), even with all supplied coordinates. Its full reduced negative-product quotient is infinite-dimensional.

The [residual filtration](../work/irrational-charge-residual-bottom.md) is in the exact category used by the earlier bottom theorem. Filtering \(A_\lambda^\#/A_\lambda\) by the fractional charge gives actual subquotients \(G_r\) with, for a root-coordinate choice,

\[
\boxed{
\operatorname{bot}G_r=\left\lceil\frac{r^2}{4}\right\rceil
\quad(r\ne0),\qquad
\dim_k\bigl((A_\lambda/C_2(A_\lambda))\otimes k\bigr)=\infty.
}
\]

All actual state modes and coordinates preserve that filtration. These absolute bottoms are unbounded, not shifted copies of a bounded family. The coordinate digit classes give an infinite actual level-zero span. With the new coordinate action below, its closed spectrum contains \(1+p\mathbb Z_p\) at **both** primes. Thus this maximal model admits no primitive whole-series coordinate relation of the earlier certificate type.

The same target has the standard good maximal order \(L\), and both orders can contain the same permitted finite-seed coordinate hull. The [rational approximation](../work/rational-charge-model-approximation.md) strengthens the comparison: for every finite weight cutoff, a rational slope \(a/q\), \(p\nmid q\), gives a cofinite maximal order \(A_{a/q}\) agreeing with \(A_\lambda\) through that cutoff and above the same prescribed seed hull. Its positive proof is an actual finite integral sum of lattice-coset modules over a character-rescaled sublattice order. Nevertheless its required bottom bound can be at least \(\lceil(q-1)^2/16\rceil\). These good models can all have the same pairing conductor one.

The rootless Leech specialization also fits the earlier successive grade-index maximizing existence construction: its weight-one block is already self-dual, so selecting the entire bad maximal order at the first stage is allowed and freezes subsequent overorders. This addresses that construction's unrestricted choices, not every possible additional selection rule. The new result therefore rules out deriving finite generation, a residual bottom bound or bounded return degree from arbitrary maximality, bounded pairing conductor and finite-block data. It does not refute existence of a suitable good model for every target, and it is not a Lin–Pei counterexample.

### Full coordinate action and finite spectrum

Let \(Q_A=A/O^{\mathrm{pres}}_0(A)\) be the actual linear generalized-circle presentation. The [coordinate-stabilizer theorem](../work/coordinate-stabilizer-zhu.md) proves, coefficientwise over integral nilpotent parameter rings, that every negative coordinate fixing \(-1\) satisfies

\[
\boxed{
U(g)O^{\mathrm{pres}}_0(A)=O^{\mathrm{pres}}_0(A),\qquad
[U(g)a]=[U(g)\mathbf1*a]=[a*U(g)\mathbf1].
}
\]

The proof transforms each actual circle into a finite sum of actual circles. Explicit integral commutator identities also make the relation space a two-sided ideal for the bilinear state product. Fixed-point coordinate operators commute with every left state multiplier. Their universal binomial relations hold on the vacuum and hence on every class \([a]=L_a[\mathbf1]\). Consequently the coordinate image acts faithfully on the entire linear presentation at two and three, without full native target associativity.

For \(f_t(z)=z+t(z^{-1}+z^{-2})\), put \(Z(t)=U(f_t)\mathbf1=\sum_mE_mt^m\). Its actual reduced coordinate image has the description

\[
C_p\cong\operatorname{LC}(S_A,k),
\qquad S_A\subseteq\mathbb Z_p\text{ closed},
\qquad 0\in S_A,
\qquad Z(t)|_\lambda=(1+t)^\lambda.
\]

This is the image inside \(Q_A/\pi Q_A\), not an assumed reduction of a saturated integral image. On the selected hull for which a finite binomial-module span was already supplied, that span is now a genuine module statement at two as well as three.

The [formal spectrum theorem](../work/formal-coordinate-spectrum.md) gives exact existence criteria:

* A primitive coefficientwise relation \(F(t,Z(t))\in O^{\mathrm{pres}}_0(A)[[t]]+\pi A[[t]]\), with \(\overline F\ne0\), exists if and only if \(S_A\) is finite and rational.
* A finite **polynomial** matrix closure containing the literal vacuum exists if and only if those rational spectral points are nonnegative.
* Allowing parameter denominators that are units at zero, in particular powers of \(1+t\), removes the nonnegativity restriction. Clearing them costs no power of \(\pi\).

For \(\lambda=a/b\) in lowest terms, its scalar relation is \(Y^b-(1+t)^a\), with the parameter denominator cleared when \(a<0\). The product over the spectrum generates the whole polynomial relation ideal. The minimal matrix size is \(\sum_\lambda b_\lambda\); in the polynomial case the optimal maximal entry degree is \(\max_\lambda\lceil\lambda\rceil\). For a rational matrix, let \(\rho\) be the maximum directed-cycle mean of the entry degrees at infinity. Every actual integer bottom then obeys

\[
\boxed{h\le\lfloor\rho\rfloor.}
\]

The bound is invariant under integral formal-unit rescaling of the state families. It follows by comparing the degrees at infinity in the characteristic polynomial, with the full state multiplier acting on the actual presentation. A finite effective certificate still needs uniform actual circle witnesses for its coefficientwise relations; separate witnesses at every coefficient do not supply that finite data.

The [primary companion](../work/primary-coordinate-zhu-return.md) retains arbitrary primary weight and \(V_1=0\). For a homogeneous state \(v\) of weight \(r\), an arbitrary negative coordinate has the actual first-jet formula

\[
[U(g)v]=(-g(-1))^{-r}
[Q(1-g'(-1))*v],
\qquad Q(s)=U(z+s/z)\mathbf1.
\]

For an actual primary \(a\) of weight \(h\), its full field image is

\[
[Y(a,z)U(g)\mathbf1]
=\left(\frac{g'(z)}{g(z)-g(-1)}\right)^h
[U(g)\mathbf1*a].
\]

The accompanying leading mode return is division-free:
\(a_{j+h-1}q_j=(-1)^{j+h}T^{[j-h]}a\) for \(j\ge h\). These are full-state identities. The primary-first circle kernels vanish by their Laurent shape and impose no additional relation on the vacuum series. Actual mixed products and a suitable model selection remain necessary; the maximal counterexample proves that the required finite spectrum cannot hold for every maximal order.

### Finite detection and projection cost

The [finite operator theorem](../work/finite-seed-operator-detection.md) gives a useful bounded calculation once an actual finite block and operator family are supplied. For full lattices \(L\subseteq N\), let \(\ell=\operatorname{length}_R(N/L)\), and iterate \(M_{r+1}=M_r+\sum_iT_iM_r\) from \(M_0=L\). Either all iterates stay inside \(N\), or the first escape occurs within \(\ell+1\) steps. Applied to one-seed operators on a vertex-order block, the escaping word and an actual old-label annihilator give a negative-valuation vacuum return with that many seed occurrences. A nonintegral zero-mode eigenvalue forces escape without choosing an integral primary eigenbasis.

This supplies a uniform finite test for all Virasoro-only corrections of a coordinate state at a fixed index, using a finite interval of actual primary support. It does not compress arbitrary mode trees into that block. In the inherited actual conformal-line target, ramification gives the sharp stress-seed degree

\[
\nu_A(\omega/\pi^s)
=\left\lfloor\frac{v_\pi(3)}s\right\rfloor+1.
\]

Thus generic rational finiteness data cannot omit integral valuation data. The fixed-DVR irrational order above gives a separate obstruction even when the pairing conductor is already bounded.

The [quasiprimary return calculation](../work/quasiprimary-return-conductor.md) excludes a different proposed compression. In one fixed standard maximal self-dual lattice model, a specified weight-\(p^s\) projected state has exact denominator ideal \(p^{s-1}R\), although the original pairing conductor is zero. An actual projected scalar return has a first-order recurrence with integral polynomial coefficients and an initial value integral at three, yet

\[
v_3(f_{3^r})=-r.
\]

Its complementary full-state component has the opposite return; their unsplit sum is zero. The actual anchor identity transports this cancellation to the fixed weight-six dual-product channel, whose original conductor is zero. The projected inputs lie outside the original dual lattice. Neither rational row decomposition nor a holonomic recurrence therefore bounds the original channel without retaining all projection costs and cancellations.

### Charged reflection and complete contraction

Retain \(h=nm\), \(N=2h\), the neutral algebra \(U=(V^{\otimes m})^{C_m}\), the opposite charged modules and their fixed top \(H\cong V_n\). The [reflection-lift theorem](../work/charged-reflection-lift.md) constructs an actual VOA lift of the physical neutral reflection after a finite scalar extension. Every such lift is involutive because its square is a grading character equal to its own inverse and \(m\) is odd. The original intertwiner therefore gives a symmetric nondegenerate bilinear form \(B(u,fv)\) on the top. This is not a Hermitian positivity assertion; preserving a previously chosen lattice remains a separate premise.

The [positive-level theorem](../work/charged-positive-level-reciprocity.md) rewrites every original matrix entry as an ordinary or reflected trace of two actual charged modes on \(U_a\). Their mode commutator gives an exact reciprocal identity in the charged level, retaining all singular OPE states. The resulting palindromic polynomial has an integral basis with coefficients \(A^\epsilon_{a,k}\), where \(\epsilon=0,1\) retains the physical reflection. The complete contractions become

\[
\boxed{
\frac{F_0}{m}
=\sum_{\substack{a+b=N\\0\le k\le a,\ 0\le l\le b\\k+l<N}}
\binom{2N-k-l-1}{k+l}
\operatorname{Tr}_H(A^0_{a,k}A^1_{b,l}),
\qquad
\frac{G_{\mathrm{sh}}}{m}
=\sum_{a+b=2N}\operatorname{Tr}_H(A^0_{a,a}A^1_{b,b}).
}
\]

Every surviving first-contraction term contains a singular opposite-charge return: two regular indices would have \(k,l\ge h\), contrary to \(k+l<N\). Its scalar binomial weights form a Fibonacci polynomial; modulo two, only \(k+l\) divisible by \(2^{v_2(N)+1}\) can survive. This sparsity retains actual matrix products. It does not identify the two different total neutral grades in the displayed formula.

On a supplied actual dihedrally stable charged model, let \(\delta_{\rm top}(m)\) be the largest inverse Smith exponent of the paired opposite top lattices. Each matrix entry contains one top basis state and one top dual, so its two-mode trace gives

\[
\boxed{
\pi^{\delta_{\rm top}(m)}\mathcal C_{a,i},\quad
\pi^{\delta_{\rm top}(m)}\mathcal R_{a,i}
\in\operatorname{End}_R(L_+)
\quad\text{for all }a,i,
\qquad
\pi^{2\delta_{\rm top}(m)}E_0/m\in R.
}
\]

Thus arbitrarily high neutral inverse Gram matrices introduce no additional cost in these complete contractions. A fixed model exists for each \(m\) by the accepted model construction and finite intersection. The theorem is uniform in the two grading indices; it does not bound \(\delta_{\rm top}(m)\) as \(m\) varies. The proof actually requires only neutral creation and opposite-charge annihilation in three sectors, not the products of two states of the same charge.

The [reflected crossing theorem](../work/charged-reflected-crossing.md) separately reaches the original reflected central factor. Its matrix function satisfies \(\mathcal R(t)=t^{-2h}\mathcal R(1/t)\). In the invariant coordinate \(w=(1-t)^2/t\), it has the finite form \(t^h\mathcal R(t)=\sum_{j=-\lfloor h/2\rfloor}^{h}\mathcal B_jw^j\), with \(\mathcal B_h=I_H\). Therefore

\[
\boxed{
\mathcal R_{2h}
=I_H+\sum_{r=1}^{\lfloor h/2\rfloor}
\binom{h+r-1}{2r-1}\mathcal B_{-r}.
}
\]

These are actual singular same-charge return matrices. The coordinate change preserves the exact finite coefficient conductor, without division by two. Modulo two, the coefficient is odd precisely when \((2r-1)\mathbin{\&}(h-r)=0\); every surviving index has \(v_2(r)=v_2(n)\), with further binary restrictions retained. This replaces the original central reflected factor, while every noncentral term and the first contraction remain.

### Uniform top and selected discriminant return

The [permutation-top construction](../work/permutation-top-lattice.md) supplies a positive case of auxiliary-prime uniformity. A self-dual fully coordinate-stable seed order \(S\subset V\) gives the canonical twisted lattice \(M^+_{h+i}=S_{n+mi}\), with fixed top \(S_n\), and its literal contragredient dual \(M^-\). The neutral lattice \(U_R=(S^{\otimes m})^{C_m}\) is self-dual because the cyclic average is an integral self-adjoint idempotent. Actual skew symmetry gives integral creation; actual adjointness and neutral self-duality give integral annihilation. Hence all original \(\mathcal C_{a,i},\mathcal R_{a,i}\) are integral on \(S_n\) for every \(m\). No full magnetic vertex order is needed for this three-sector conclusion. Integral divided negative coordinates are a retained premise, not a consequence of the tame positive coordinate alone.

For a nonperfect seed, the annihilation argument instead lands in

\[
U_R^\#=((S^\#)^{\otimes m})^{C_m}.
\]

The exact missing map is

\[
\boxed{
\varepsilon^{(m)}_{a,i}(v,u):
(U_R)_a\xrightarrow{u_s}M^+_{h+i}
\xrightarrow{v_r}(U_R^\#)_a
\longrightarrow(U_R^\#/U_R)_a,
}
\]

with the original mode indices and literal dual top states. A common annihilator of its selected images controls the matrices. If a seed dual state has exact denominator \(d\) in grade \(j\), its invariant tensor power has exact neutral denominator \(md\) in grade \(mj\). This can already be in the finite range of the original trace. The selected images have not been proved to meet those directions, so ambient linear growth is not a lower bound on their required conductor. Uniformity must control the selected return or its trace cancellation, rather than the entire tensor dual.

A full extension with a prescribed embedded top \(L\) has an additional finite test. The coefficients of the actual \(m\)-top vacuum function, after clearing its collision poles, generate a fractional ideal \(\mathfrak p_m(L)\). Every normalized full vertex order containing \(L\) requires \(\mathfrak p_m(L)\subseteq R\). Rescaling \(L\) by \(\pi^s\) changes the valuation by \(ms\); rescaling intermediate sectors cannot change this necessary condition. The associated seed cover has genus \((m-1)(m-2)/2\). No negative valuation is asserted. Existing integral orbifold gluing theorems require an already supplied compatible orbifold form and do not establish the missing construction from the seed alone.

### Relative Frobenius class

The [relative Frobenius theorem](../work/charged-relative-frobenius.md) works before every quasiprimary projection. Write \(\mathcal D=\mathcal C-\mathcal R\) for the full matrix series and \(\mathfrak e_N=[x^Ny^N]-[x^{2N}y^0]\). With

\[
\tau_{\rm rel}
=\operatorname{Tr}_H\mathcal R_{h,h}
-\operatorname{Tr}_H\mathcal R_{N,0},
\qquad
\Xi=\mathfrak e_N\operatorname{Tr}_H(\mathcal D\mathcal R),
\]

pairing the two orders of each convolution term gives the exact identity

\[
\boxed{E_0/m=\tau_{\rm rel}^2+\Xi+2\Omega.}
\]

The recorded \(\Omega\) includes all off-diagonal pairs, both second elementary symmetric polynomials and the remaining relative trace product. Under the stated finite integral mode-word premise, a common original tensor-product coevaluation conductor \(\delta\) clears every displayed term. In particular,

\[
\pi^\delta E_0/m
\equiv\pi^\delta(\tau_{\rm rel}^2+\Xi)\pmod{2R}.
\]

No quasiprimary or invariant-projector cost is added. The sharper fixed-top bound can also be used when it supplies the needed integral matrix products.

Let \(\Gamma_a\) be the original coevaluation of a reflection-stable neutral lattice \(\Lambda_a\), with exact conductor \(\delta_a\), and put \(I=1-r_0\). The cleared symmetric tensor

\[
\eta_a=\pi^{\delta_a}(1\otimes I)\Gamma_a
\]

has the actual class

\[
\boxed{
\mathfrak w_a\in
\frac{(\Lambda_a\otimes\Lambda_a)^{\rm swap}}
{(1+\rm swap)(\Lambda_a\otimes\Lambda_a)}
\cong F^*(\Lambda_a/2\Lambda_a).
}
\]

The same \(\mathfrak w_a\) controls the reflection contribution in both original grades, evaluated by their different actual mode kernels. Integral norm preimages \(\eta_a=(1+\rm swap)\theta_a\) make that contribution literally twice an integral scalar. The square and the explicit secondary residue then give the separate tests for factors two and four. A perfect source form alone does not force this class to vanish. Cancellation of the weighted class evaluations is weaker than individual vanishing and remains a possible route.

There is also an original-lattice quotient statement. For the actual divided translation \(D=T^{[N]}:L_N\to L_{2N}\), its zero-mode coefficient is \(\binom{2N-1}{N}\), which is even because the actual odd auxiliary prime divides \(N\). Polarization shows that the full second quadratic kernel modulo four factors through \(L_{2N}/D(L_N)\), without saturation or a projector. The first kernel has not been identified with this relative representative. The actual stress-square term remains, including the cancellation between the square and \(e_2\) terms; parity alone cannot discard it.

### Actual higher pairing layer

Under hypothetical ternary failure, the actual pairing layers retain
\(D=\dim V_n=\sum_{s\ge v_\pi(3)}\dim_k(G_s)_n\). The [divided-curvature construction](../work/layer-divided-curvature.md) now acts on these layers themselves. The operators \(B_\pm=L_{\pm2}^3/3\) are integral before reduction and preserve the pairing filtration. The root-two Casimir projector \(P_2\) gives a secondary restricted action whose Cartan is

\[
\binom{-L_0}{3}-n
+\epsilon_1(1-P_2)+\epsilon_2P_2.
\]

The correction retains the ordinary radical action. A finite stable radical filtration of the restricted root algebra gives full divided actions on its highest multiplicities. Both length-two regular and length-three Steinberg strings occur in the exact critical-rank reconstruction, at neighboring secondary grades. None is removed by replacing the layers with the form-radical quotient.

The [Möbius construction](../work/layer-mobius-euler.md) uses the separate root-one projector \(P_1\). It gives an actual finite filtered Euler carrier of the full critical rank, with the surviving boundary retained. Both its Steinberg and regular boundary terms have full divided Möbius deflations; their new weights are respectively integers and half-integers. The regular block retains a square-zero Casimir. The Euler carrier is not acyclic at its last term.

The [root interface](../work/pairing-layer-root-interface.md) proves that these two decompositions cannot simply be identified. On the actual depth-\(e\) layer, with \(v=L_{-2}^2\mathbf1\),

\[
\boxed{
P_1\bar\omega=\bar\omega,\quad
P_1\bar v=0,\quad
L_{-2}\bar\omega=\bar v,\quad
L_2\bar v=2\bar\omega,\quad
P_2\bar\omega=0.
}
\]

An ordinary root-two mode therefore passes through the root-one regular complement and returns by a unit. For old grade \(h=3a+r\), \(r=1,2\), compressing the secondary commutator to \(S_h=(P_1G_s)_h\) gives the exact finite trace identity

\[
u_s(h+6)-u_s(h)+v_s^+(h)-v_s^-(h)
=(n+a+\delta_{r,2})\dim S_h
+r\operatorname{Tr}_{G_{s,h}}(P_1P_2).
\]

Here \(u_s\) retains intermediate Steinberg states and \(v_s^\pm\) retain intermediate regular states. The ordinary witness does not evaluate these divided return traces. The outgoing grade \(h+6\) term is not zero by trace cyclicity. Lonergan's distribution splitting is non-toral, and the separate characteristic-zero affine/Virasoro character correspondence supplies no integral transport of these pairing layers. A common grading-compatible full action or an actual cancellation of these retained returns remains missing.

### Root and spectator correction

The [new root-state calculation](../work/root-inclusive-state-correlation.md) supplies a correction to the prior record, not merely a further condition. For the actual parent

\[
\mathcal A_*=(e,e,\epsilon u_\omega,\omega;
H(y)L(y,w)H(w)Y(z)),
\]

the unmarked active variable has a spectator diagonal omitted by the former Ward argument. Both the old one-mark formula and its first marked-contour extension give boundary value \(-\eta(t)\), where

\[
\eta(t)=\frac{t^2(9t^3+39t^2+29t+3)}{(t-1)^7}
\equiv\frac{t^2}{(t-1)^4}\pmod2.
\]

This is a unit. The previous arbitrary-kernel closure theorem and its broad annihilator consequence are withdrawn in [their original note](../work/full-state-marker-correction.md) and in the preceding integrated section. The smaller finite pointed carrier retains its proved order-two result.

The replacement keeps the actual coefficient-state correlation \(\Theta\) and sums both marked contours in two variables:

\[
\Lambda_\partial(F;c;m,a)
=\operatorname{CT}_x
(\operatorname{Res}_{y=1}+\operatorname{Res}_{y=t})
(\operatorname{Res}_{z=1}+\operatorname{Res}_{z=t})
F\Theta(c;m,a;z)\,\frac{dz}{z}\frac{dy}{y}.
\]

With the specified iterated expansion and moving-unary augmentation \(\chi_\Sigma\), the cochain \(\Psi(a[\xi])=\Lambda_\partial(a)\chi_\Sigma(\xi)\) preserves \(\Psi(\Omega)=1\) and kills both marker orientations of the listed parents \(\mathcal A,\mathcal A_*,\mathcal B_k\). Their literal faces, moving-unary orbits and stated coefficient-position/source terms form the explicit finite carrier on which

\[
\boxed{\operatorname{Ann}_{R_t}[\Omega]=2R_t.}
\]

The new cochain changes other old scalar and pointed values. The countertest excludes the former formula and any strict extension of all its values; it does not exclude every \(\Omega\)-normalized cochain or an extension of the now-restricted smaller carrier.

The [native source attachment](../work/native-root-source-attachment.md) realizes coefficient-position transport by actual Cauchy currents with path resolution

\[
C\oplus U_{\rm path}\longrightarrow
U_{\rm main}\oplus U_{\rm aux},
\qquad(c,u)\longmapsto(\iota c-u,u).
\]

It retains the source correction for \(C\)-labels, the ordinary unit-position defect, and the full three-state fused return of \(\mathcal B_k\). The original \(\partial c=du-z\), root Tor class and unary-comparison Tor class remain. No total-distribution direction is quotiented away. Independent coefficient-root unary bars, native cyclic rotation, arbitrary kernels, non-scalar spectators, the original-root relative normalization and full forward sewing remain separate unproved extensions. Exact order in this finite nodal carrier does not establish the selected arithmetic vanishing.

### Conditional positive character

The [reflection-positive character theorem](../work/reflection-positive-character-realization.md) supplies a different sufficient route. Augment the actual OPE tensors by finite lifting tensors for strong-generation identities, full \(C_2\) nilpotence and Zhu relations. If their invariant contraction functional is nonnegative on every Reynolds-averaged real square, real invariant theory supplies compatible positive tensor realizations. Compactness across the graded blocks gives a unitary VOA with the same graded dimensions. The finite lifting tensors preserve the required generation and quotient identities through this reconstruction; the cited rationality theorem then gives a strongly rational holomorphic realization with the original character.

This conclusion concerns a same-character VOA, without claiming an isomorphism to the original one or a closed original complex orbit. Its positivity assumption includes the auxiliary lifting tensors and is a strong unproved premise. Bilinear reflected crossing gives neither that positivity nor a real descent solution. The finite conjugation cutoff and signature-preserving deformations do not supply it. Any application to the existing net-transfer route retains that route's additional hypotheses; no universal arithmetic conclusion follows yet.

## Selected return and model selection

The forty-first batch gives a common actual state expression for the complete charged defect, explicit seed formulas for its selected returns, and an attained global model selector. It also constructs an independent coefficient-root action and an annular root period, computes complementary returns on the higher pairing layers, and sharpens the finite coordinate, positive and analytic alternatives. These are author derivations with their stated premises. The universal divisibility assertion is not proved.

### Selected seed return

Keep \(h=nm\), \(N=2h\), and the prescribed nonperfect coordinate-stable seed \(S\), with charged top \(S_n\). The [root-operator formula](../work/permutation-return-root-operator.md) makes every selected numerator a finite word in actual seed modes at the \(m\)-th roots, including all coordinate operations and divided twisted translations. If \(G\) is the original neutral Gram matrix and \(F(v,u)\) is this integral numerator, then

\[
\boxed{
K_{a,i}(v,u)=(-1)^hG^{-1}F(v,u),\qquad
(-1)^h\operatorname{Tr}(r_0^\epsilon v_pu_q)
=\operatorname{Tr}(R^\epsilon G^{-1}F(v,u)).
}
\]

Image integrality asks that every column lie in the neutral Gram-image lattice. The trace asks for one contraction and may cancel poles that remain in the image. The explicit finite calculation uses seed weights at most

\[
H_{a,i,m}=n+m(n+a)+m^2i.
\]

Root differences and the specified coordinate operations introduce no further arithmetic denominator. The cutoff grows with the selected indices; it is not a uniform reduction to the external top.

The [seed-transfer theorem](../work/charged-seed-transfer.md) further expresses every original matrix \(M^0_{a,i}=\mathcal C_{a,i}\), \(M^1_{a,i}=\mathcal R_{a,i}\) as

\[
M^\epsilon_{a,i}
=[z^a x^{mi}](1-x^m)^{-N}\mathcal F_m^\epsilon(z,x).
\]

Here \(\mathcal F_m^\epsilon\) is the displayed rational \(m\)-fold seed sewing expression with the original seed coevaluations; reflection changes the pairing of cover positions. Cyclic averaging is exactly the selection of powers divisible by \(m\). The two relative returns are now the extractions \([z^h x^{mh}]-[z^N x^0]\) of the same reflected expression. All internal seed grades remain. The actual countertest

\[
\boxed{P_nL_mL_{-m}P_n=2nm^3P_n}
\]

passes through seed weight \(n+m\) and is lost if a top projector is inserted between the two modes. Thus the expression is not a power of an already bounded finite matrix on \(S_n\).

There is a genuine uniform selected result in [low neutral weight](../work/charged-low-neutral-return.md). At neutral weight one, every charged level factors through two fixed current moment maps on \(S_1\) and \(S_n\); their common image conductor is exact and independent of \(m\). After tracing the neutral space, the entire family is

\[
\boxed{
\mathcal C_{1,i}=\mathcal R_{1,i}
=(\dim V_1)\binom{2h+i-2}{i-1}I
-\frac1m\binom{2h+i-3}{i}\mathsf K_1,
\quad
\mathsf K_1=\sum_\alpha(e_\alpha)_0(e^\alpha)_0|_{V_n}.
}
\]

The first binomial is zero at \(i=0\). The exact matrix conductor is that of the fixed \(\mathsf K_1\), and the scalar trace conductor may be smaller again. Neutral weight two at level zero also has a finite formula using only seed grades at most \(n\), with an \(m\)-independent bound. These results do not control all neutral weights proportional to \(m\).

### Actual necklace class

The [cyclic tensor calculation](../work/cyclic-tensor-frobenius.md) and [necklace conductor theorem](../work/charged-necklace-conductor.md) compute the specified neutral lattice itself. In a homogeneous Smith basis, let \(D_O\) be the sum of seed dual-lattice exponents around a necklace \(O\). Then

\[
\boxed{
\delta_{U,a}=\max_{a_O=a}D_O,
\qquad
\delta_{\mathrm{ref},a}
=\max_{\substack{a_O=a\\r_0O\ne O}}D_O.
}
\]

Only chiral necklaces contribute to the reflected discriminant. At its exact conductor the cleared tensor has an integral decomposition

\[
\eta_a=(1+\mathrm{swap})\Theta_a
 +(1+r_0\otimes r_0)\mathsf D_a.
\]

There is no division by two. The remaining Frobenius class is a physical-reflection norm, which need not vanish in the swap-norm quotient. The explicit fixed-slot formula uses the larger ordinary conductor, so its termwise parity cancellation cannot be moved to a smaller normalization without additional divisibility. All ramified layers modulo \(2R\) are retained.

For every nonperfect seed, actual chiral states give reflected ambient exponents growing linearly in \(m\), already within \(a\le2nm\). This rules out a uniform ambient-reflection bound. It does not show that the selected charged map reaches those states. At weight two, the reflected tensor is exactly the exterior-current coevaluation; its conductor is the sum of the two largest current Smith exponents. The uninserted selected scalar gains a factor of two at that conductor. An additional matrix in the full convolution prevents using this scalar gain without further work.

The [marked relative trace](../work/permutation-relative-trace.md) computes the actual chiral-pair evaluator as

\[
\kappa_{a,i}(w;B)
=(-1)^h\operatorname{Tr}_{U_a}
\bigl(P_w[r_0,\mathcal T_{a,i}(B)]\bigr).
\]

Its singular commutator has no output of weights zero, one or two; if \(V_1=0\), it begins at weight five. The entire first marked convolution has the integer coefficients

\[
L_N(d)=\binom{2N-d-1}{d+1}+\binom{2N-d-2}{d}.
\]

Modulo two, only \(d+1\) divisible by \(2^{v_2(N)+1}\) can survive. The regular partner and the second endpoint remain in the exact formula. The common necklace class is therefore connected to actual mode commutators, but its two evaluations have not been proved to cancel. Its original tensor clearing and the possibly smaller selected operator clearing remain distinct.

### Complete physical-grade comparison

The [cross-grade identity](../work/charged-cross-grade-singular-return.md) keeps charged level \(i\) fixed and compares neutral grades \(a\) and \(N+2i-a\) through actual same-charge singular returns. Its unreflected companion retains a charge-two regular loop. In the complete shifted contraction, the two regular remainders have incompatible weight supports and their product vanishes. Thus every term of both original contractions now contains an actual singular OPE return. The charge-two top loop and every noncentral term remain; integer finite differences recover the new matrices at the existing kernel conductor.

The [single-grade theorem](../work/charged-single-grade-return.md) supplies a separate exact improvement to the relative square. With \(D=\dim V_n\), write

\[
\tau_{\mathrm{rel}}=q+V,
\qquad
V=D(\alpha_h-1),\qquad
\alpha_h=\operatorname{Tr}_{U_h}r_0.
\]

The actual reflection character gives \(\alpha_h\equiv D\pmod2\), so \(V\) is even without assuming divisibility of \(D\). The scalar \(q\) is the trace of an explicit operator \(T_{\mathrm{sel}}\) on \(U_h\oplus P^-_h\), using the actual paths through \(P^+_N\) and \(U_N\). If these three-sector maps give conductor \(d\), then the original complete defect satisfies

\[
\boxed{
\pi^{2d}\frac{E_0}{m}
\equiv\pi^{2d}\left(
\operatorname{Tr}(T_{\mathrm{sel}}^2)+\Xi
+2\Omega+2e_2(T_{\mathrm{sel}})
\right)\pmod{4R}.
}
\]

Thus the vacuum part of the relative square disappears modulo four at the same conductor. Bounding only the neutral composite kernels does not establish the second selected block. A full magnetic model gives a fused-state version of the same square; replacing it by the selected operator also requires moving its elementary-symmetric correction.

The [charge-averaged state theorem](../work/charged-average-state-return.md) compares the **complete** original contractions directly. Let \(B=U\otimes U\), \(\mathcal M=P^+\otimes P^-\), \(r=1\otimes\sigma\), and choose the original top bases \(x_I,y^I\). The actual finite states

\[
Z_0=\sum_{I,\ell}\binom{2N-1}{\ell}(Jx_I)_\ell y^I,
\qquad
Z_2=\sum_{I,\ell}\binom{2N-1}{\ell}(rJx_I)_\ell y^I
\]

have charges \((0,0)\) and \((0,2)\). Moving the second trace to physical grade \(N\), resolving the selector into genuine automorphisms, and applying the mode commutator gives

\[
\boxed{
\frac{E_0}{m}
=\operatorname{Tr}_{B_N}(r\,o(Z_0))
-\operatorname{Tr}_{\mathcal M_N}(r\,o(Z_2)).
}
\]

All reversed rank-one terms cancel in the exact odd charge average \(m^{-1}\sum_j\zeta_m^{-2j}=0\). The first state has vacuum component \(D\mathbf1\); the second has only positive weights. Their remaining neutral and same-charge zero-mode traces are the new direct comparison target. State integrality on the full grade uses a full actual magnetic model at the existing top conductor; it is not inferred from the weaker selected three-sector premise.

The [dihedral calculation](../work/charged-dihedral-character.md) identifies the boundary of an alternative symmetry argument. The magnetic and physical dihedral fixed algebras are literally equal:

\[
A_m^{\langle\gamma,\sigma\rangle}
=(V^{\otimes m})^{D_m}.
\]

The analogous equality holds for the two-factor wreath action. For the actual order-four automorphism \(Q=(\sigma\otimes1)\mathrm{swap}\), all fifteen nontrivial cyclic twisted-twining functions equal those of its physical permutation counterpart. Their orbifold-character difference is \((F^2-f^{2m})/4\), which is automatically integral since \(F-f^m\) is even. This supplies no new divisor. The state \(Z_2\) above is the actual \(Q\)-transformed Casimir insertion, and its trace is additional OPE data beyond these vacuum characters.

### Global model and finite normalization

The [global selector](../work/global-grade-index-selector.md) is stronger than choosing an entire maximal order at an early grade. Over a finite-residue DVR, the actual normalized coordinate orders above one fixed hull form a compact product of finite lattice intervals. Retaining every competitor with the chosen numerical index prefix gives an attained lexicographically greatest full profile. This selector excludes the earlier irrational charge models by an actual competitor whose indices are never smaller and are strictly larger in a later grade.

There is also an exact conductor minimax theorem:

\[
\boxed{
\min_A\sup_h\delta_h(A)
=\sup_b\min_A\max_{h\le b}\delta_h(A).
}
\]

The minima range over full actual orders, not internally truncated tables. If the right side is finite, an actual maximal order attains it. Completion preserves the entire normalized-overorder poset, without a finite-residue assumption. No universal bound on this minimum or cofiniteness of the global selector is proved.

The [neutral classification](../work/neutral-fock-order-classification.md) provides a genuine multiplication mechanism in an actual lattice VOA. Containment of the full standard neutral Fock order forces every finite-grade lattice to split by charge, through exact finite integral mode projectors. Every compatible order is then

\[
A_f=\bigoplus_{\gamma\in\Lambda}\pi^{f(\gamma)}L_\gamma,
\qquad f(0)=0,\qquad f\text{ subadditive}.
\]

The [charge envelope](../work/charge-envelope-normalization.md) produces an additive real functional \(\lambda\le f\), hence an actual containing rounded order with conductor at most one over the standard self-dual base. Its unprojected pairing ideal is exactly \(R\) or \(\pi^{-1}R\). The [finite neutral-seed theorem](../work/finite-neutral-seed-normalization.md) extends the construction to arbitrary finite states above the supplied full neutral order: actual charge extraction reduces the problem to a finite rational linear program. A successful certificate constructs an all-height containing order and a self-dual order after the specified finite ramification; failure gives an actual negative-valuation vacuum return. This does not supply the full neutral premise for a general target.

Global selection plus that neutral premise forces a rational additive charge functional, but rationality alone is insufficient. The [wild rational theorem](../work/wild-rational-charge-order.md) proves the exact dichotomy

\[
\boxed{A_{a/q}/C_2(A_{a/q})\text{ is finite over }R
\iff p\nmid q\quad(\gcd(a,q)=1).}
\]

When \(p\mid q\), the full special-fiber quotient surjects onto the infinite divided-power algebra \(\Gamma_k(x)\). Finite paired exponential seeds can pin this wild functional. Among all competitors retaining the full neutral lattice, the resulting bad model is the largest and the unique global index optimum. This is not yet a counterexample to the unrestricted selector: finite seeds have not been proved to force that neutral containment, or a replacement with no index loss. Neither rationality nor conductor one can replace the needed actual multiplication argument.

### Finite mixed coordinate realization

The [finite-envelope theorem](../work/finite-mixed-zhu-envelope.md) applies to the selected hull with its supplied finite span over the actual coordinate image. Every finite collection of actual state classes lies in a finite integral module containing the vacuum and closed under the descended Zhu state product. The proof uses its central coordinate bilinearity, not an assumed associative product on the whole presentation. If a finite circle witness gives \(p^{r_j}b_j=0\), the universal integral binomial identity supplies the monic relation

\[
\boxed{(b_j^p-b_j)^{r_j+1}=0.}
\]

Finite mixed-product coefficients therefore give a finite state table with literal full-circle witnesses. A supplied finite rational or finite free algebraic scalar realization of the coordinate series \(Z(t)\) then constructs a rational-parameter matrix closure and its uniform witnesses explicitly. The static envelope alone is insufficient: the existing infinite-spectrum countermodel has such an envelope for every finite label set.

The [mixed-field reduction](../work/mixed-field-coordinate-certificate.md) gives the actual Laurent identity

\[
(1+z)^hY(a,z)b
=\sum_{j=0}^{h+k}z^{-j}A_j(a,b)
+\sum_{q\ge0}z^{q+1}\mathsf C_q(a,b),
\]

where every \(\mathsf C_q\) is a defining generalized circle and every finite output \(A_j\) is retained. Thus a finite unit-normalized realization of \(Z(t)\), or of \(Q(\kappa s^2)\) with \(\kappa\) a unit, by actual mixed fields gives the required matrix certificate. Multiplying a polynomial relation by its value at \(-s\) transfers the square parameter without dividing by two. No nonconformal state is projected away. A conductor multiple with zero reduction cannot replace the unit realization; charged fields additionally require an actual return of their circle remainders to the original relation module. For a single exact primary collision, the weight-two coefficient forces \(\kappa=-h/(12n)\), making that arithmetic normalization an explicit test.

There is an independent arithmetic mechanism in [the divided-weight theorem](../work/finite-divided-weight-rationality.md). A finite-dimensional module for the full integral divided \(\mathfrak{sl}_2\) algebra has ordinary integer Cartan parameters, even in residue characteristics two and three. At a highest parameter \(\eta\), the actual identity

\[
E^{[r]}F^{[r]}v=\binom Hr v
\]

and the finite weight set force the binomial series of \(\eta\) to be a polynomial. A jointly faithful finite family of actual coordinate modules, with a specified match of **all** Cartan distributions, therefore forces rational coordinate spectrum. Supplied divided-operator cutoffs give effective bounds. Ordinary Cartan equality, ordinary nilpotence and finite dimension alone do not supply those cutoffs or the match. The original positive Möbius operations do not automatically descend to the linear Zhu presentation. Constructing either the unit mixed realization or this faithful divided detecting family remains the universal model task.

### Higher-layer mixed return

The [divided-return calculation](../work/divided-regular-return.md) and [mixed-return theorem](../work/pairing-layer-mixed-return.md) now evaluate both complementary channels on the first-root Steinberg space \(S_h\), for \(h\equiv2\pmod3\). With \(P\) its projector and \(Q=1-P\),

\[
\boxed{
QB_-P=TL_{-5}P,\qquad
PB_+QB_-P=P-PL_{-5}L_5P.
}
\]

The opposite return is an explicit ordinary mode product through grade \(h-7\), retaining the regular square-zero Casimir. If \(h=3a+2\), the former trace interface becomes

\[
u_s(h+6)-u_s(h)
=(n+a)\dim S_h+2\operatorname{Tr}(PP_2)
+\operatorname{Tr}N_{5,h}+\operatorname{Tr}N_{7,h}.
\]

Both \(N_{5,h}\) and \(N_{7,h}\) pass through strictly lower grades. The outgoing return remains. For a general weight-two state insertion, the corresponding state-valued identity retains an explicit covariance term \(\Gamma_{s,h}\) and the compressed insertion \(PP_2P\). Its full holomorphic endpoint is still

\[
\sum_s\mathcal C_{s,n}(I)=\bar\kappa_n,
\qquad
D=\sum_{s\ge v_\pi(3)}\dim(G_s)_n.
\]

The [finite mode-transfer theorem](../work/layer-mode-transfer.md) constructs chain repairs with explicit block-exchange and last-edge corrections. It also proves that every original weight-two zero-mode trace reverses sign along each invertible regular or Steinberg translation edge. The resulting signed reconstruction retains the full original Casimir; it does not make it zero. A finite carrier for bounded path length is not closure under every outgoing state product.

Under \(V_1=0\), the entire old-weight-two space in each higher layer has orthogonal embeddings \(i_R,i_S\) into weight eight, satisfying

\[
i_R^\dagger i_R=I,\qquad i_S^\dagger i_S=nI,
\qquad
\begin{pmatrix}i_R^\dagger\\i_S^\dagger\end{pmatrix}
o_8(a)\begin{pmatrix}i_R&i_S\end{pmatrix}
=\begin{pmatrix}o_2(a)&0\\0&n\,o_2(a)\end{pmatrix}.
\]

Each normalized image coevaluation reproduces the complete weight-two OPE Casimir. At \(n=2\), their combined return vanishes by \(1+2=0\), while each image retains \(\bar\kappa_2\). This is a balanced cancellation, not critical-trace vanishing. Old weight two is critical only when \(n=2\); no arbitrary-\(n\) rank conclusion is inferred from it.

### Root annular period and relative unit

The [coefficient-root theorem](../work/coefficient-root-unary-extension.md) constructs the actual independent operators

\[
N_0=D_\rho+(T+L_0)_{\mathrm{main}},
\qquad
H_0=\delta_{2,\rho}+D_\rho(T+L_0)_{\mathrm{main}}
+(T^{[2]}+TL_0+\tbinom{L_0}{2})_{\mathrm{main}}.
\]

They preserve the main coefficient resolution and intertwine actual marked absorption. Cauchy paths give the explicit source correction \(S_x=R_x\mathsf H-\mathsf H Q_x\) and a one-bar chain map on the stated coefficient-path diagram. Its first non-scalar collision has a computed, nonzero fused return, which is retained. Independent root and moving bars are therefore actual operations on the specified family carrier.

Evaluation at \(\rho=1\) fails on the additional parent \(\rho\mathscr R\). A different actual period repairs that failure on the precise rational extension

\[
B=R_t[\rho^{\pm1},(t-\rho)^{-1}],\qquad
\Psi_{\mathrm{ann}}=\operatorname{CT}_\rho\Lambda_\rho\,\chi.
\]

The constant term is taken after the original ordered moving residues, using the integral expansion \((t-\rho)^{-1}=t^{-1}\sum_{j\ge0}(\rho/t)^j\). It kills both root Hasse derivatives, retains the full source product rule, and gives

\[
\boxed{\Psi_{\mathrm{ann}}(\Omega)=1,\qquad
\operatorname{Ann}_{R_t}[\Omega]=2R_t.}
\]

This is an \(R_t\)-linear conclusion on the stated rational family carrier. Arbitrary formal germs and additional geometric root-node, cyclic or sewing faces are not included. The root period of \(\Omega\) has residues \(+1\) and \(-1\) at the two root branches, so compatibility with a future paired-root-node relation is not automatic.

The [derived unit comparison](../work/derived-native-unit-position.md) uses the actual ambient scalar state \((d/2)\mathbf1\), which lies outside the native moving scalar lattice \(dR\mathbf1\). Its literal chain \(W\) satisfies \(\partial W=i\Omega\). The connecting cycle

\[
\boxed{\Xi_{\mathrm{unit}}=(W,-\Omega),\qquad
\operatorname{Ann}_{R_t}[\Xi_{\mathrm{unit}}]=2R_t}
\]

retains exactly what this unit enlargement kills, including on the annular carrier. Across an identical original old source, the double cone retracts by \((a,p,n,q)\mapsto(a,n+fp)\) to this unit cone. The source must actually map into the proved native carrier. This proves a relative comparison, not survival in the absolute unrestricted old-source cone. Free integrated and auxiliary \(U\), both Tor layers, total distribution and \(\partial c=du-z\) remain throughout.

### Positive coupon and nonunitary completion

The [coupon-selection theorem](../work/positive-coupon-selection.md) shows why valid auxiliary lifting tensors cannot be assigned positivity indiscriminately. Duplicating an actual word source allows lifts with a negative quadratic contraction even for an already unitary target. The positive repair is explicit: real equivariant rational coupons with nonzero invariant denominators inherit reflection positivity from the original OPE tensors.

For an actual finite evaluation \(A\) and required image \(F\), put \(M=AA^t\). Its bilinear spectral inverse \(D_M\) selects \(R=A^tD_MF\), with exact lifting defect

\[
F-AR=(1-P_*)F.
\]

Thus the finite identity \(P_*F=F\) removes the separate coupon-positivity premise when the original functional is positive. Surjectivity of \(A\) does not imply this identity over the complex bilinear form. Neither it nor positivity of the original OPE functional is proved universally.

The [nonunitary analytic construction](../work/nonunitary-nuclear-index.md) supplies an actual complete nuclear locally convex state space carrying the continuous smeared fields. Its proof uses the vacuum-word quotient of uncompleted projective tensor powers and then completes; it requires no positive invariant form. This is stronger than merely postulating a nonunitary state completion.

The trace/index comparison is still additional. A concrete bilinear-compatible Hilbert completion has trace-class annuli but makes the actual translation field unbounded after every positive-width annulus; it even excludes an explicit state of the Wightman domain. This shows failure of an automatic comparison, not failure of every possible completion. The selected Fredholm determinant has a critical zero whose twelfth-root monodromy is the original eta defect. Its OPE-compatible trivialization or root remains unconstructed. Existing scalar all-genus sewing, nuclearity of the state space and an ordinary Fredholm representative do not separately cancel that integral class.

## Inserted return and actual source

The forty-second batch connects the complete charged convolution, its Ward endpoint, and an actual inserted modular representation. It also cancels the complete ternary covariance source, constructs a noncofinite unrestricted global model optimum, and supplies actual nuclear word-source returns with integral determinant coefficients. The new results use the original field operations and retain their stated lattice premises. They do not establish the universal divisibility assertion.

### Complete charged norm

The [exterior return](../work/charged-exterior-norm-return.md) uses the actual one-dual mode operator on \(H\otimes\bigoplus_aU_a\), where \(H=P^+_h\), \(h=nm\), and \(N=2h\):

\[
(K_{a,i})_{jk}=(-1)^h(v^j)_{N-a+i-1}(u_k)_{a-i-1},
\qquad
\mathcal C=\operatorname{Tr}_{U}K,
\quad
\mathcal R=\operatorname{Tr}_{U}(rK).
\]

Its path is \(U_a\to P^+_{h+i}\to U_a\). No neutral inverse Gram matrix occurs. An integral partial interchange on the exterior quotient gives a mixed partial-trace identity for the entire polynomial \(K(x,y)\), including both original coefficient extractions. On the canonical necklace lattice, let \(f\) select reflection-fixed necklaces and \(e\) select one member of each exchanged pair. The integral operator

\[
\mathcal B_r=\mathfrak d(re)+\mathfrak d(f)\mathfrak d(e)+\bigwedge^2f
\]

satisfies

\[
\boxed{\mathfrak d(r)=\mathcal B_r+(\wedge^2r)\mathcal B_r(\wedge^2r).}
\]

These are basis projections, without a half-projector or an orthogonality premise. Applying this norm identity to the complete extraction proves

\[
\boxed{\frac{E_0}{m}=\mathcal P+\mathcal O+2\Psi.}
\]

Here \(\mathcal P\) is the actual neutral partial-trace square, retaining every pair \(i+(N-i)=N\); \(\Psi\) is the exterior norm return; and \(\mathcal O\) evaluates the full difference \(\wedge^2(rKr)-\wedge^2K\). Its linear and quadratic reflection-commutator terms both remain. This is a formula for the original mixed convolution, not only its central term.

The [marked-square comparison](../work/charged-marked-square-return.md) constructs one operator whose two partial traces are \(\mathcal R_{h,h}-\mathcal R_{N,0}\) and \(T_{\rm sel}+J_{\rm vac}\). It retains both physical paths \(U_h\to P^+_N\to U_h\) and \(P^-_h\to U_N\to P^-_h\). An unmarked quadratic comparison has an exterior factor two; its marked version has an exterior derivation, which need not be even. The second endpoint mark stays on the intermediate \(U_N\) and has a literal charged-top return. Its transposed form reverses the product order rather than commuting the factors.

The complete secondary matching is

\[
\boxed{
\mathcal Q_{\rm sel}+\Xi+V^2+2\mathcal B_{\rm rel}
=\mathcal P+\mathcal O+2\Psi,
\qquad
\mathcal B_{\rm rel}=\Omega+e_2(T_{\rm sel})+Vq,
}
\]

with \(V\in2\mathbb Z\), \(q=\operatorname{Tr}T_{\rm sel}\). Thus changing the quadratic trace also changes its accompanying elementary-symmetric term.

There is a second complete operator construction in [the relative norm return](../work/charged-relative-norm-return.md). The primitive lattice \(A_a=(1-r)(U_R)_a\) has integral inclusion and quotient maps satisfying \(1-r=\iota(2\alpha-\beta)\), \(\alpha\iota=1\), and \(\beta\iota=0\). Hence

\[
\Xi=(-1)^h\bigl(2\operatorname{Tr}\mathsf A^{\rm rel}
-\operatorname{Tr}\mathsf C^{\rm rel}\bigr).
\]

The quotient return \(\mathsf C^{\rm rel}\) includes both complete extractions. Its operator reciprocity gives the same odd palindromic and Lucas reduction as the earlier marked scalar, with its second endpoint retained. Under the literal selected mode premise, put

\[
\mathsf M_c=(cT_{\rm sel})^2\oplus
\bigl(-(-1)^hc^2\mathsf C^{\rm rel}\bigr),
\qquad
\mathsf S_c=c^2\Omega+e_2(cT_{\rm sel})
+(-1)^h\operatorname{Tr}(c^2\mathsf A^{\rm rel}).
\]

Both are integral, and

\[
\boxed{c^2E_0/m\equiv\operatorname{Tr}\mathsf M_c+2\mathsf S_c\pmod{4R}.}
\]

These constructions obtain their normalization directly from actual maps on the specified canonical necklace lattice. They never divide the original Gram-cleared Tate class. A bound only on the traced \(\mathcal C,\mathcal R\) matrices is weaker; an unrelated full magnetic model requires a lattice comparison before its conductor can be used here. Neither the parity of the combined trace nor a uniform selected conductor is proved.

### Integral Casimir and Ward endpoint

The [integral Casimir normal form](../work/charged-integral-casimir-normal-form.md) follows from skew symmetry of the full original top coevaluation. For \(w=z^2/(1+z)\), the neutral and two same-charge selector series have the integral decomposition

\[
H_J(z)=\mathcal J(w),\qquad
H_+(z)=\mathcal A(w)+z\mathcal B(w),\qquad
H_-(z)=\mathcal A(w)+(w-z)\mathcal B(w).
\]

The coefficient change \(R[[z]]=R[[w]]\oplus zR[[w]]\) and its inverse use no division by two. Writing their coefficients as \(j_a,a_a,b_a\), the full defect is

\[
\boxed{
\frac{E_0}{m}
=\sum_{a=0}^{N-1}\binom{2N-a-1}{a}(j_a-a_a)
-\sum_{a=0}^{N-1}\binom{2N-a-1}{a+1}b_a.
}
\]

The first coefficient family has the established Fibonacci parity sparsity. The second has upper coefficient one. Its endpoint cannot therefore be discarded by the neutral parity argument.

The [finite Ward calculation](../work/charged-zero-mode-ward-return.md) identifies that endpoint exactly:

\[
\boxed{
b_{N-1}=S_0-S_2
=\sum_{b=0}^{N}\operatorname{Tr}\bigl(\mathsf P(b)\mathcal R_{N-b}\bigr)
-\sum_{b=0}^{h-1}\operatorname{Tr}\bigl(\mathcal T_b\mathsf Q(b)\bigr).
}
\]

Here \(\mathcal C_b=\mathsf P(b)+\mathcal T_b\) and \(\mathsf Q(b)=\mathcal R_b-\mathcal R_{N-b}\) are the actual singular-return identities. The threshold term cancels because \(\mathsf Q(h)=0\). The surviving charge-two returns pass through weights strictly greater than \(h\). This cancellation removes neither \(\mathcal T_h\) from the full defect nor the other charge-two returns. Integer finite-difference recovery shows that a common neutral-composite conductor \(\delta\) already gives \(\pi^{2\delta}b_{N-1}\in R\), without asserting integral charge-two state action.

Specializing the exterior norm to the Ward extraction connects the two presentations:

\[
\boxed{
b_{N-1}=P_W+2\Psi_W+\operatorname{Ob}_W
-\sum_{b=0}^{h}\operatorname{Tr}(\mathcal T_b\mathcal R_b).
}
\]

Thus the selector-odd endpoint includes a physical square, the secondary norm term, the exterior reflection boundary and a same-charge return. It is not just the exterior boundary. This equality uses the actual selected mode carrier; its stronger map premise remains distinct from the scalar conductor statement above.

The [four-top crossing](../work/charged-four-top-crossing.md) supplies a genuine mixed-channel identity. For the degree-preserving product \(a\star b=a_{h-1}b\), with \(a,d\in P^+_h\) and \(b,c\in P^-_h\),

\[
\boxed{
B((a\star b)\star c,d)
=(-1)^hB(b\star c,a\star d)
+\sum_{j=0}^{h-1}(-1)^j\binom{h-1}{j}B(a_jc,b_jd).
}
\]

All neutral correction weights \(h,\ldots,2h-1\) remain. Its original coevaluation contraction identifies the lowest same-charge Casimir state as \(c_{Q,h}=(-1)^h\mathbf1\otimes\kappa_+\). It vanishes as a state for odd \(h\). Under the full magnetic model, its literal vacuum contraction saves one charged-top dual cost: \(c\,B(\kappa_-,\kappa_+)\) is integral, though the separate neutral terms are only known at \(c^2\). This local improvement does not reduce the normalization of the complete defect or remove the Ward endpoint.

### Actual inserted modular carrier

The [inserted modular transform](../work/charged-inserted-modular-transform.md) proves

\[
\boxed{
\Phi_{b,Q}(\tau;t)
=\operatorname{Tr}_{M_b\otimes A^R}
o\bigl(\mathcal C_Q(t)+r\mathcal C_Q(t)\bigr)q^{L_0-N}.
}
\]

This is an ordinary module one-point function of an actual invariant state. The nonzero magnetic charges make its untwined trace vanish and cancel the two halves in the trace calculation. The state itself is an integral sum. Thus the original selected trace and its conductor transfer without dividing by two. The common dihedral fixed-algebra projection would kill this insertion and cannot replace the new carrier.

Its Zhu-homogeneous components lie in an explicit \(3m^2\)-dimensional modular representation. The reflection factor acts on \((x,y,z)\) and becomes the three-coordinate permutation action on \((2x,y+z,y-z)\). Over a dyadic DVR, the original trace lattice and its stable enlargement are

\[
L_0=\{(A,B,C):A\in2R,\ B-C\in2R\}
\subset
D=\{(A,B,C):A+B+C\in2R\},
\]

with \(D/L_0\cong R/2R\) and \(R^3/D\cong R/2R\). The stable sublattice inside \(L_0\) is \(2R^3\). The first cyclic-module matrices are integral at two and three. These matrix statements do not supply the actual twisted-module lattices or a joint Fourier-coefficient conductor for \(y,z\).

The Ward endpoint is the original component

\[
\boxed{b_{N-1}=[q^0]\Phi_{1,Q}(\tau;0),}
\]

of odd Zhu weight \(2N-1\), in the first cyclic factor's charge-conjugation anti-invariant part. The selector difference has coefficient \(2b_{N-1}\). Its nonzero Fourier-transform coefficients \(\zeta_m^{-d}-\zeta_m^d\) are units at two and three, so no extra factor is available from a sine notation. The general parameter transforms as \(t\mapsto t/\tau\); specializing at \(t=N\) is not a homogeneous modular form. Integer-valued binomial dependence also cannot be replaced by integral monomial coefficients without retaining factorial costs. No vanishing of this inserted component is yet established.

### All-grade source cycle

The [graded-return ladder](../work/charged-graded-return-ladder.md) uses actual grade-shifted trace cyclicity. Its complete source equations are

\[
F_c=Z_{0,c}+t^NH_{c+1},\qquad
H_c=Z_{2,c}+t^NF_{c+1}.
\]

For odd \(m\), these form one \(2m\)-cycle. With \(J_j\) its alternating neutral and same-charge inserted sources,

\[
\boxed{
\mathscr E(t)=F_0(t)-H_1(t)
=\frac{\sum_{j=0}^{2m-1}t^{jN}(J_j-J_{j+1})}{1-t^{2mN}},
\qquad E_0/m=[t^N]\mathscr E(t).
}
\]

The change between all source and return coefficients is integral and invertible on every finite horizon. It preserves a supplied common conductor on the entire orbit; it supplies neither that premise nor a congruence between the original two source coefficients. Zero-shift resonance leaves a return undetermined. All internal seed grades and the moving seed projector remain in the corresponding full seed trace.

The [stress-excursion theorem](../work/stress-excursion-carrier.md) delineates the finite-carrier option on actual seed modes. The unscaled moments of \(L_m/m+L_{-m}/m\) have Hankel determinant \(\prod_{k=0}^{r}k!(2nm)_k\ne0\), forcing dimension at least \(r+1\) through length \(2r\). Modulo \(p^s\), ordinary ladder words do have an exact rank-\(p^s\) quotient, uniform in length. Full divided excursions can return by units at arbitrarily high levels, so that quotient does not automatically carry them. Repeated actual stress coevaluations have the displayed growing termwise trace conductor. These facts constrain a termwise argument; the combined charged coefficients can still cancel those contributions.

### Charge initial replacement

For an actual free abelian charge grading and a charge-graded seed order \(H\), the [charge initial order](../work/charge-initial-order.md) replaces any competitor \(A\supseteq H\) by its leading-charge lattice inside the original state space. Addition of charges preserves every mode and every supplied coordinate distribution. The original vacuum and conformal state remain. In each conformal grade,

\[
\boxed{
\operatorname{length}(\operatorname{in}(A)_h/H_h)
=\operatorname{length}(A_h/H_h),
\qquad
\operatorname{in}(A^\#)=\operatorname{in}(A)^\#.
}
\]

The second equality uses opposite-charge orthogonality and equal lattice covolumes. Consequently every largest pairing Smith exponent can only decrease, total discriminant length stays equal, and the original unprojected ideal satisfies \(\mathfrak i(\operatorname{in}(A))\subseteq\mathfrak i(A)\). The unrestricted and charge-graded classes therefore have exactly the same achievable complete index profiles and the same finite-horizon and all-height conductor infima, also within a fixed profile. No integral charge projector or full neutral containment was assumed. A seed that mixes charges is outside this preservation statement.

For the pinned lattice examples, [finite paired-seed projection](../work/finite-paired-seed-charge-projection.md) proves the stronger assertion that every competitor already splits by charge. Frobenius-scale neutral states generated by finitely many opposite exponentials act as binomial charge digits on any prescribed finite block. Unit-resultant polynomial interpolation makes their charge projectors exact over the DVR. The resulting pure exponential costs obey \(f_B(\gamma)\ge\lceil\lambda(\gamma)\rceil\). Positive oscillator degree still requires its own argument. The [concrete oscillator test](../work/frobenius-oscillator-coordinate-obstruction.md) exhibits a candidate invisible to ordinary positive currents and ground top tests, but a supplied divided positive coordinate sends it to a state with half-integral ground eigenvalue and a finite negative-valuation vacuum return. That individual exclusion is not an oscillator classification.

### Unrestricted wild optimum

The [unrestricted wild-selector theorem](../work/unrestricted-wild-global-selector.md) resolves the remaining oscillator question for the pinned rational lattice example. It proves the exact neutral full quotient

\[
\mathcal M/\mathcal C_2(\mathcal M)
\cong\bigotimes_i\Gamma_R(x_i).
\]

The proof retains the regular contraction corrections between Fock multiplication and the actual \((-1)\)-product; their equality is asserted in the full quotient. Lower-state products in weight \(m\) have residual annihilator zero unless \(m=p^r\), when it is spanned by the current powers \(\alpha_i(-1)^m\mathbf1\). An attempted pole in that annihilator has a nonintegral zero-mode eigenvalue on an actual exponential ground, contradicting lattice stability.

For a nonzero charge \(\gamma\), the [finite-weight return](../work/finite-weight-charge-return.md) sends every primitive oscillator state back to its ground by a unit. Its explicit inverse Li transport of the full invariant-form vacuum return uses only neutral labels of weight at most the oscillator weight, strictly below the input's total weight. It therefore applies at the first differing grade without assuming full neutral containment.

Together with the finite paired charge projectors, these facts prove that every competitor \(B\ne A_\lambda\) has a first differing grade \(m\) satisfying

\[
\boxed{B_i=(A_\lambda)_i\ (i<m),\qquad B_m\subsetneq(A_\lambda)_m.}
\]

Thus \(A_\lambda\) is the unique unrestricted lexicographic optimum as an actual order, not just an attained numerical profile. This does not assert containment of every competitor in every later grade.

Take the actual lattice VOA for \(E_8^{\oplus3}\), with rational slope \(\lambda=\ell/p\), at either \(p=2\) or \(p=3\). The allowed finite starting hull has the paired exponential pins and sufficiently scaled generic generators. Its unique optimum has conductor one but its full special-fiber \(C_2\)-quotient surjects onto \(\Gamma_k(x)\), hence is infinite. A self-dual competitor above that hull would contradict the grade-index optimum through the determinant-index identity. The minimum uniform conductor is therefore one, and minimizing conductor before maximizing the profile still selects the same bad order.

This is a counterexample to universal cofiniteness from the stated selector above every allowed finite hull. It is not a counterexample to Lin–Pei divisibility or to existence of other good models of this generic lattice VOA. A positive model route must choose or normalize its starting hull with additional information, or use a different actual relation mechanism.

### Coordinate presentation and actual detector

The [finite-presentation obstruction](../work/finite-presentation-model.md) acts on the actual binomial source \(B=\operatorname{LC}(\mathbb Z_p,k)\). Every finite list of actual relation vectors in a finite binomial spanning module depends on only finitely many digits. Physical vacuum augmentation then splits off \(\operatorname{LC}(p^L\mathbb Z_p,k)\) from their quotient. A finite mixed state-product table still admits this algebra quotient. Thus every nonzero finitely presented \(B\)-module or unital \(B\)-algebra is infinite-dimensional over \(k\); a finite special coordinate quotient requires infinitely generated source relations. Flatness and finite ramification do not remove the surviving cylinder. This does not exclude finite vertex generation, whose varying modes can produce infinitely many relations, or the existing uniform whole-series certificate.

The [actual pairing-carrier calculation](../work/pairing-layer-coordinate-carrier.md) shows why ordinary zero modes on the returned weight-eight copies do not supply that certificate. A literal generalized circle has complete two-image compression

\[
\begin{pmatrix}I&I\\ I&2I\end{pmatrix},
\]

including a unit return to the retained bottom. Killing it in a compatible quotient or strict chain action loses that bottom. The coordinate state \(q_2\) likewise differs from the divided grading operator there. Conversely, the genuine old-weight-two bottom is a full-state presentation module. Transporting its action to both returned copies gives the exact coordinate series \((1+t)^2I\), distinct from their physical grade-eight action. Together with the vacuum it detects exactly \(\{0,2\}\); joint faithfulness on the full coordinate spectrum and finite divided-action closure remain open.

The [centered-primary calculation](../work/centered-primary-coordinate-obstruction.md) rules out an exact state realization of the coordinate vacuum by a finite sum of same-radius centered primary pairs, even with arbitrary scalar Laurent coefficients. Its exact Ward-operator vacuum moment is

\[
e^{-cz/8}(2-e^{-2z})^{-3c/16},
\]

which has no constant-coefficient polynomial differential equation and hence no finite eigenvector realization of that form. The calculation uses a faithful universal vacuum sector. The required congruence modulo the full circle module and the residue prime is outside this obstruction; its actual unit relation remains a viable target.

The [integral permutation-circle return](../work/permutation-circle-return.md) supplies a concrete positive relation mechanism. For a unit \(m\), let \(f_m(z)=(1+z)^{1/m}-1\), and retain the actual coordinate automorphism \(D_m=\Delta_m(1)\). The single algebraic kernel

\[
\mathcal K_m(z,t)
=\frac1{m(1+z)^{(m-1)/m}f_m(z)(f_m(z)-t)}
\]

defines an actual residue family \(\mathcal H_m(u,v;t)\) whose coordinate return is

\[
\boxed{
D_m\mathcal H_m(u,v;t)
=\sum_{q\ge0}t^q\sum_d
\mathsf C_q((D_mu)_d,D_mv)
\in O^{\mathrm{pres}}_0(A)[[t]].
}
\]

This is one uniform full-circle witness retaining every nonprimary output. At \(t=0\), an explicit complete permutation Fourier-circle combination gives exactly this kernel, using only the unit inverse of \(m\). The next concrete task is to represent the entire relevant charged remainder in that actual tensor-circle family. Charge balance or a trace Ward identity alone does not prove such membership. This is a level-zero coordinate relation; applying it directly to the higher-Zhu class carrying \(V_n\) would erase the selected block.

### Complete higher-layer covariance

The [original trace comparison](../work/layer-original-trace-comparison.md) uses the actual hypothetical-failure premise \(\omega\in F^e\), \(e=v_\pi(3)\), and the maximum-depth product bound. Since two is a unit, \(M_2\subseteq F^e\); every mode of every integral weight-two state therefore acts by zero on every lower layer \(G_s\), \(s<e\), in every grade. For any supplied integral filtration-preserving word with a weight-two insertion,

\[
\boxed{
\overline{\operatorname{Tr}_{M_h}(a_1O)}
=\sum_{s\ge e}\operatorname{Tr}_{(G_s)_h}(a_1\bar O).
}
\]

Finite filtration trace additivity proves this coefficientwise. It supplies the original-VOA comparison needed for covariance; no individual layer is assigned modularity. Uninserted dimensions retain an additional \(\ell(q^3)\), with vacuum coefficient one. Its critical coefficient is absent, so the original integer equality \(D=\sum_{s\ge e}\dim(G_s)_n\) remains.

The [joint block flux](../work/layer-joint-flux.md) computes the regular counterpart of the Steinberg interface and restores all cross-block and off-diagonal insertions. Their covariance sum is exactly the original unprojected source. The [genus-one calculation](../work/layer-genus-one-root-return.md) evaluates it integrally before reduction. With \(f_a(q)=\operatorname{Tr}_V(a_1q^{L_0})\) and \(\Theta=q\,d/dq\),

\[
\boxed{
\sum_{h\ge0}\sum_{s\ge e}
\langle\Gamma^{\rm full}_{s,h},\bar a\rangle q^h
=\frac{1-\Theta^2}{1-q^6}\,\bar f_a(q).
}
\]

Consequently the complete covariance class vanishes whenever \(h\equiv1,2\pmod3\). Neither its individual compressed terms nor the critical Casimir vanishes by this argument. Self-adjoint inserted traces kill the skew-adjoint current correction in \(a-\tfrac12TL_1a\), so this new comparison and cancellation do not require \(V_1=0\). Earlier statements about the two old-weight-two images retain their own separate hypothesis.

The full second-root insertion is now a finite original one-point functional. If \(\mathcal C_h\) denotes the entire old-grade OPE contraction, with negative indices zero, then

\[
\mathfrak P_2(h)=
\begin{cases}
\displaystyle\sum_{j\ge0}(\mathcal C_{h-6j}+\mathcal C_{h-2-6j}),&h\equiv1,\\[1mm]
\displaystyle-\sum_{j\ge0}(\mathcal C_{h-4-6j}+\mathcal C_{h-6-6j}),&h\equiv2,\\
0,&h\equiv0.
\end{cases}
\]

These are state-class identities after the complete layer sum. Only \(\mathcal C_n=\bar\kappa_n\) is the original critical Casimir. Combining the two roots gives \(\mathfrak R_1(h)=\mathfrak P_2(h)+\mathfrak P_2(h-3)\) in residue one and the corresponding \(h+3\) relation in residue two. At the critical grade the remaining full equation is

\[
\boxed{
\mathcal F(n+6)-\mathcal F(n)
+\nu\bigl(\mathfrak P_1(n)+\mathfrak P_2(n^\ast)\bigr)
=\bigl(\lfloor n/3\rfloor+2\bigr)\bar\kappa_n,
}
\]

where \(\nu=n\bmod3\), and \(n^\ast=n-3\) or \(n+3\) in residues one or two. The outgoing return \(\mathcal F\), its endpoints, and all displayed contractions remain.

The full divided return also has an explicit integer-valued differential formula in the original inserted trace and character. Its integrality holds for arbitrary integral input series, so it adds no character congruence by itself. A finite mode-word recursion handles compressed traces but does not make its rational kernels modular. The genuine modular combination remains \(Z_a-(B(\omega,a)/12)\chi\), including the uninserted correction. A formal modular pole test has a nonzero outgoing coefficient despite zero critical coefficient; it tests that implication and is not a realized VOA counterexample. The next requirement is an additional actual state-product relation on the remaining inserted data, beyond another substitution of the same Ward identities.

### Actual root-node and cyclic source

The [paired-root attachment](../work/paired-root-node-attachment.md) computes the actual scalar branch difference before taking moving residues: \((\widehat K\widehat L)_0-(\widehat K\widehat L)_\infty=-L_*\). The Cauchy function \(\alpha=t/(t-\rho)\), with branch values one and zero, repairs the mismatch by \(\widetilde K=\widehat K+\alpha\). The actual parent and its source change together:

\[
\widetilde{\mathscr R}=\widehat{\mathscr R}+\alpha\mathscr S_\rho,
\qquad
\widetilde T=T_{\rm old}+\alpha T_{\rm flat},
\qquad
b\widetilde{\mathscr R}=d\widehat{\mathcal Q}-\widetilde T.
\]

The additional unary cycle gives \(\widetilde\Omega=\Omega+\mathsf u_3(\alpha\mathscr S_\rho)\), with annular value one. It is retained as a comparison cycle, without asserting that it is a boundary. The simultaneous moving-node bubble has its computed residue one and the opposite branch sign. The full root-path source also changes by \(D_w^\dagger=D_w+\alpha K_w\), including its first and second Hasse corrections and the background product rule. The previously nonzero fused state returns remain.

The [actual cyclic face calculation](../work/native-root-cyclic-source.md) shows that re-rooting introduces an ordinary moving vacuum outside the native scalar lattice. Rotation of the old coefficient forces the free map \(w\mapsto dK_w\); descent across \(C\to U\) therefore requires

\[
\partial L_c=dK_c.
\]

An actual old-current residue detector sends \(K_v\) to one. Under the original single-pole and glued-node conditions it proves that \(d^2K_v\) has no current-only filler, including relative to the original ordinary current source. This detector is not defined on arbitrary moving-diagonal collision chains or on the prescribed ordinary-to-second-distribution comparison cone. That latter cone already has the explicit retained source lift

\[
\boxed{\partial(0,dK_c)=(dK_c,0).}
\]

The next task is compatibility of this lift with the actual root bars, cyclic faces, moving collisions and the original \(z\)-term. Its shifted source entry cannot be dropped. The ordered constant source and its zero alternating-current image also remain distinct.

The regular scalar coefficient ring is \(R_t+\alpha(\alpha-1)R_t[\alpha]\), with matching branch values. The larger punctured ring allows a typed right-field Ward parent whose input-vacuum/output-vacuum annular value is \(-1\). Its regular plumbing current, however, is \((Q^2L_{-2},-L_2)\); the unscaled punctured mode is not a regular node section. This test has not been attached to the three moving labels of the earlier degree-four carrier and is not a boundary of \(\Omega\). Both Tor layers, free labels, total distribution and \(\partial c=du-z\) remain throughout.

### Word-source density and annular return

The [word-source cap and cup](../work/word-source-cap-cup.md) proves actual finite mode-algebra density using the vacuum projector:

\[
T_uP_0T_v^t=uB(v,\cdot).
\]

For the canonical unmarked word evaluation \(A:P\to H\), however, its cap–cup density map has Gram \((AA^t)\otimes(AA^t)\). Whole-source cap–cup closure produces polynomials in \(AA^t\) with zero constant term; exterior contractions and scalar Virasoro excursions retain its generalized zero-spectral component. This does not assert that the actual Gram is singular. It shows why density alone does not select the required nondegenerate source. Actual OPE operations within source slots remain an option, together with the separate original reflection-positivity premise.

The [annular Wightman construction](../work/annular-wightman-trace.md) proves that the actual nuclear completion \(E\) supports continuous holomorphic annuli \(T_q=\sum_mq^mP_m\), with geometric finite-rank approximation on bounded sets. Fejér convergence makes its energy coordinates faithful and the extended invariant bilinear form nondegenerate. For each actual vacuum-word map \(Q_w\), \(T_qQ_w\) has an explicit nuclear expansion obtained by clearing the fixed locality denominator. Its controlling seminorm depends on the word.

There is a genuine source return. Let \(J(x)=B(x,-)\), and let \(H_\rho^{\rm op}\) be the explicit Poisson regularizer with the opposite orientation on the parameter circles. Then

\[
\boxed{
N_{w,v}=T_qQ_wH_\rho^{\rm op}Q_v'J:E\longrightarrow E
}
\]

is nuclear and has a unique cyclic trace. Its explicit \(\ell^2\) factorization gives a trace-class operator and a field-dependent Fredholm determinant. For integral labels in a supplied integral model, with no perfect-pairing premise, that determinant has the coefficientwise finite minor formula

\[
\boxed{
\det(1-zN_{w,v})
=\sum_{I\text{ finite}}(-z)^{|I|}
\rho^{\sum_{a\in I}|a|}q^{\sum_{a\in I}m(a)}
\det\bigl(B(u_b,v_a)\bigr)_{a,b\in I}.
}
\]

The displayed determinant denotes the trace-class factorization of the actual endomorphism; it is independent of a source factorization of that same operator. Its coefficients lie in \(R[[q,\rho,z]]\), and its products retain all middle OPE contractions. This is an actual integral analytic operation, not merely a determinant assigned to a character.

A separate graded annular trace ideal carries the full modes, their actual products and the finite selected projection \(P_n\). Absolute genus-one coefficient convergence gives its cyclic trace and preserves \(\operatorname{Tr}(nP_n)=n\dim V_n\). The original Chern chains map to its complex relative cyclic complex without a change of that value. Neither this complex map nor the word-source determinant produces an integral primitive or a twelfth root.

The full annulus is not a Grothendieck nuclear endomorphism on this particular Wightman topology: a complemented locally convex direct sum makes its infinite diagonal action an obstruction. This rules out a global continuous inverse cap realizing that annulus on this topology, while leaving the constructed word-source returns and graded trace ideal intact. The remaining arithmetic requirement is an actual integral comparison of the source return with the selected coevaluation, or an OPE-compatible trivialization of the original eta obstruction. Replacing the returned Gram sum by the identity would erase this requirement.

## Relative state witness and retained normalization

The forty-third batch advances the relation between actual state products and the selected trace. Its main positive result is an entire-family state decomposition, with a finite lower-grade return and a displayed higher-circle remainder. The charged, model, modular, source and analytic results distinguish the additional hypotheses needed to apply such a decomposition to the original normalized defect. None supplies a universal integral model, a universal positivity theorem or the final arithmetic cancellation.

### Entire relative state family

Let \(M\) be a supplied mode-closed coordinate order over a characteristic-zero DVR, with its actual divided translations. For homogeneous \(a\in M_A\), put

\[
C_{j,q}(a,b)=\operatorname{Res}_z
\frac{(1+z)^{A+j}}{z^{2j+q+2}}Y(a,z)b,
\qquad
\mathcal C_j(a,b;t)=\sum_{q\ge0}t^qC_{j,q}(a,b).
\]

The [relative state witness](../work/circle-relative-state-witness.md) constructs explicit integral states \(D_{n,r}(a,b),E_{n,r}(a,b)\), \(1\le r\le n\), and proves the literal identity

\[
\boxed{
\mathcal C_0(a,b;t)
=\sum_{r=1}^n
\left(
\frac{(1+t)^r-1}{t}D_{n,r}(a,b)
+\frac{(1+t)^{-r}-1}{t}E_{n,r}(a,b)
\right)
+\frac{t^{2n}}{(1+t)^n}\mathcal C_n(a,b;t).
}
\]

The quotients by \(t\) remove zero constant coefficients. Each \(D_{n,r}\) and \(E_{n,r}\) is an explicit finite integer sum of level-\(r-1\) circles. The formula is an equality before passing to a quotient; it does not infer a circle witness from equality on one module. Skew symmetry gives a finite Hasse-translation correction comparing the two state orders. All its components are retained.

On \(V_n\), their zero modes are the actual return paths

\[
o(D_{n,r})=a_{A-r-1}b_{B+r-1},
\qquad
o(E_{n,r})=b_{B-r-1}a_{A+r-1},
\]

through \(V_{n-r}\). The [finite return carrier](../work/circle-relative-return-carrier.md) proves that the \(2n\) coefficient functions above form an integer basis of
\((1+t)^{-n}\mathbb Z[t]_{<2n}\). Therefore the first \(2n\) circle coefficients, the displayed return states, and the entire family modulo the explicit higher-circle remainder have the same integral span. On the selected space the whole operator family has scalar companion polynomial \(X^n(X+1)^n\). Its operator conductor, or its trace conductor with a specified fixed mark, is exactly that of its first \(2n\) coefficients; those two notions of conductor are not identified with each other.

This construction retains all moving lower-grade projectors. For a fixed original label tensor cleared by \(c\), the whole returned family has the same clearing \(c\), independently of the permutation length. If the labels or their source conductor vary with that length, the theorem does not replace them by one fixed tensor.

### Full permutation source and endpoint

The [formal Fourier source](../work/permutation-formal-circle-source.md) supplies the all-parameter actual tensor witness for the level-zero kernel. The [higher-circle return](../work/permutation-higher-circle-return.md) extends it to the level needed to retain \(V_n\). For \(m>2n\), \(m\) a unit, and \(w=(1+z)^{1/m}\), its kernel is

\[
\mathcal K_{m,n}(z,t)
=\frac{w^{n-m+1}}
 {m(w-1)^{2n+1}(w-1-t)}.
\]

The full coordinate operator \(D_m\) returns this to \(\mathcal C_n\), with every nonprimary weight component. Each coefficient of the invariant single-slot source has an explicit finite Fourier expansion in actual level-\(n/m\) twisted circles, divided only by \(m\). Different-slot terms vanish as actual state residues because their conjugate kernels are regular. These circles annihilate every seed grade \(V_0,\ldots,V_n\) by the actual twisted-mode lowering bounds.

Applying this source construction to the preceding state identity gives a literal tensor-source decomposition into the \(2n\) single-slot returned states and the displayed higher-circle remainder. There is also a relative result for arbitrary tensor labels. For an ordinary twisted-circle series of nonzero eigenlabel \(r\), only

\[
1\le r\le n
\quad\text{or}\quad
m-n\le r<m
\]

can contribute on \(V_n\). Its full remaining action is its actual \(q=0\) return, multiplied respectively by \((1+t)^{-1}\) or by one. The two paths pass through \(V_{n-r}\) or \(V_{n-(m-r)}\). All other eigenlabels vanish at the selected level. This provides a finite correction even when an individual ordinary circle is not a higher-circle relation.

The [tensor normal form](../work/permutation-tensor-normal-form.md) supplies an integral occupied-slot reduction: Fourier inversion expresses each tensor modulo explicit twisted circles as a single-slot sum, decreasing the number of occupied slots at every step. This is a spanning algorithm with actual witnesses, not a choice-independent quotient inverse. The endpoint formula above now evaluates its circle remainders on \(V_n\).

The crucial application is still missing. A relation in the magnetic extension, or one annihilating only its charged top, is not automatically a tensor twisted-circle relation. An explicit magnetic higher-Zhu polynomial vanishes on the selected magnetic grades while acting nontrivially on lower seed deck sectors, disproving that blanket inclusion. The complete neutral and charged source difference must be matched to the actual tensor decomposition, with its original coevaluation and complementary paths. Its old \(2m\)-cycle is a scalar trace identity, not a supplied circle-preserving state endomorphism.

### Uniform certificate and bottom boundary

The [contractive circle certificate](../work/contractive-circle-certificate.md) gives a constructive way to pass from a supplied finite state recurrence to one uniform whole-series witness. The recurrence may use actual circle-preserving state operations, positive parameter shifts and substitutions \(t\mapsto t^{p^a}\). If its zero-gain directed part is acyclic, coefficientwise finite path summation solves it in the full relation module. Actual left-star and transformed-coordinate operations have explicit circle witnesses. A trace recurrence without these state maps does not satisfy the premise.

Given a primitive circle polynomial \(F(t,Z)\) whose reduction has

\[
\bar F(t,Y)=(Y-1)^rH(t,Y),
\qquad H(t,1)\ne0,
\]

the construction chooses a sufficiently small binomial vacuum cylinder and inverts the remaining factor by a coefficientwise contractive series. It obtains an actual whole-series relation for the indicated power of \(Z-1\), not a radical extraction or a linear primitive. For a fixed scalar-extended order, a coefficient functional can descend a primitive witness from a finite free extension without using a field trace. This does not descend labels from a newly enlarged order.

The [bottom-source comparison](../work/permutation-bottom-source-obstruction.md) supplies a separate limit. Full permutation coordinate transport preserves the underlying bottom character and does not create a new detector beyond the old \(\{0,2\}\) character set. In the stated \(V_1=0\) two-image carrier, an actual twisted circle returns to the seed circle \(\omega\circ T\omega\), whose selected action is a unit; hence a generic twisted-circle relation cannot be declared an ordinary circle in the invariant tensor algebra. The note's general divided-action argument also excludes a finite quotient retaining the true bottom vector and every divided rank-one action. These are boundaries for those specific carriers, not an exclusion of a different faithful quotient construction.

### Complete charged state product

The [all-weight Casimir return](../work/charged-all-weight-casimir-return.md) extends the actual same-charge Borcherds reduction through every regular coefficient. All its traced matrices are finite integer combinations of the original neutral \(C,R,T\) data. The complete same-charge generating trace has an integral rational form with only the prescribed pole at \(-1\); its two integral Möbius polynomials both have leading coefficient \(D\). The Ward coefficient is a middle coefficient, so that leading term does not determine it.

The [mixed return polynomial](../work/charged-mixed-return-polynomial.md) proves, for every integer \(t\), the full crossing

\[
P(t)=F_{N+t}-G_{N-t},
\qquad N=2h,
\]

where \(F_k\) is the actual neutral convolution and \(G_k\) retains the complete charge-two return, including regular negative-index terms. The charge gap removes \(G_{N-t}\) only in the specified high range. Since \(P\) is integer-valued of degree at most \(3h-1\), the whole endpoint \(b_{N-1}=P(0)\) is an integer combination of \(F_{3h+1},\ldots,F_{6h}\). This uses no factorial division. Its coefficients sum to one, so it supplies no automatic factor of two. The highest difference is the lowest same-charge scalar, whose local one-dual bound does not control the whole endpoint.

The [primitive state source](../work/charged-primitive-state-source.md) constructs the actual higher-Zhu states \(\theta,F,X,Y\) with

\[
o(F)=o(X)+o(Y)
\quad\text{on all magnetic grades through }h.
\]

It displays \(F-X-Y\) as explicit associator and commutator defects. Generic higher-Zhu membership does not supply an integral circle expansion, and the quartic \(Y\)-trace is not the product of two previously traced matrices. The literal three-sector state-action premise controls this combined selected return; a premise only about neutral trace matrices is weaker.

### Marked mode and secondary return

The [marked Borcherds state](../work/charged-marked-borcherds-return.md) retains the full neutral Casimir \(\Phi\) and identifies the actual physical block

\[
T_0=r\,o(\Phi)|_{U_h},
\qquad
T_0^2-rT_0^2r
=o\bigl(\{r\Phi,\Phi\}_0\bigr)|_{U_h}.
\]

The state bracket has an explicit divided-translation Ward term in its antisymmetry; its zero mode is exactly reflection odd. The primitive quotient is its undoubled \(\alpha\)-return. Reflection oddness only makes the corresponding \(\beta\)-return twice that value. The other physical path has its own full Möbius-adjoint Borcherds correction. An actual current-state calculation gives a nonzero marked endpoint commutator, so self-adjointness of a further insertion does not erase it. This is an obstruction to that erasure, not a new character-family test.

The [primitive mode cocycle](../work/charged-primitive-mode-cocycle.md) makes the transport rule exact. For any integral reflection-equivariant actual mode \(D\), define

\[
H_D=\alpha D-D_A\alpha.
\]

Then

\[
\boxed{\beta D-D_A\beta=2H_D,\qquad
H_{ED}=H_E D+E_AH_D.}
\]

Thus the primitive quotient modulo \(2R\) is an actual module, while moving a mode through a complete marked return adds the specified secondary trace. The full Borcherds covariance retains charged source states above the top; the conformal-vector identity already fails if those terms are deleted. The cocycle matches the marked physical square, including its factor of two.

On the exterior carrier a genuine mode boundary satisfies

\[
\mathcal O_Y+2\Psi_Y=0.
\]

An actual conformal necklace proves that the chosen integral norm preimage need not commute with translation. Its coefficient is a specified nonzero lattice scalar, not an asserted unit modulo two. Hence neither term of this cancellation may be transported separately and discarded. The complete selected source has not been expressed as a sum of such boundaries.

The [anti-necklace crossing](../work/charged-anti-necklace-borcherds.md) folds the entire first source grade into

\[
\Xi_2=\operatorname{Tr}(G_2B_{\rm eff})
+2(-1)^h\operatorname{Tr}\mathsf R_2,
\]

with every original positive partner and the second extraction retained. The actual vacuum Borcherds crossing for a skew-adjoint anti-necklace mode has left side \(\operatorname{Tr}((X+X^*)YB)=0\). Its vacuum term cancels the target marked square itself. The remaining null relation retains an inserted two-current trace and all positive charge-two returns; ordinary current tracelessness does not remove it.

For odd \(h\), the first higher same-charge Casimir \(\kappa_1\) satisfies the primary equations and

\[
w_2\kappa_1=2\kappa_0^+(o(w))
\]

for a primary weight-two anti-necklace state. Under the stated full magnetic lattice premise, an explicit alternating tensor gives an integral norm preimage of the weighted top product. This controls a specific combined boundary and its half-return. The target square has already canceled from that crossing, so this is not a parity proof for the complete selected operator. The original \(\Omega\), \(e_2\), all other grades and the altered secondary scalar remain.

### Exact modular lattice and its limitation

The [inserted cusp lattice](../work/charged-inserted-cusp-lattice.md) identifies the full charge-antisymmetric representation with signed permutation on primitive vectors in \((\mathbb Z/2m)^2\), of dimension \(3(m^2-1)/2\). The original Ward coefficient is the constant of a specified component \(f\), with

\[
f|_kM=G_{v_0M},
\qquad
k=4nm-1,
\qquad
v_0=(m+1,m).
\]

The stabilizer is conjugate to \(\Gamma_1(2m)\). Its cusp transport preserves the original coefficient rather than a doubled selector. Elliptic equations alone impose no extra factor on that component. At the source conductor \(\pi^\delta\), all cusp constants are integral precisely when both magnetic and electric \(X\)-traces are integral and the surviving reflection-twisted \(Y_{a,0},Y_{0,a}\) traces lie in \(2\mathcal O\). These are actual finite-energy tests at total energy \(N\). A full magnetic order does not automatically control the electric or reflection-twisted tests.

More decisively, the [Eisenstein construction](../work/charged-inserted-eisenstein-obstruction.md) gives a formal vector in this exact representation, holomorphic and integral at every cusp, even in the strongest retained reflection lattice, with

\[
[q^0]x_{1,0}=K\in\mathbb Z,
\qquad K\equiv1\pmod2,
\qquad K\equiv2\pmod3
\]

for admissible primes \(m\equiv11\pmod{12}\). This rules out deriving the missing factors from that representation and all-cusp Fourier integrality alone. It is not a VOA counterexample: realization by the prescribed Casimir and original coevaluation, all actual low-energy spectra, the full polynomial family and OPE relations, and any stronger geometric integrality remain unverified.

The [twisted-mode calculation](../work/charged-inserted-twisted-mode.md) supplies a genuine additional constraint, with the original unnormalized parity fields. Its trace identity retains the regular state \(\mathcal C_{P,-1}\), every higher singular return and the actual fractional mode grids. In the pure reflection sector its odd coefficient functions vanish identically, so the second relation contains no Ward coefficient. In other sectors there is no fractional zero mode at the missing index. Neither observation proves vanishing or integral divisibility of the Ward insertion.

### Ramified model and finite hull

The [ramified rational selector](../work/ramified-rational-charge-selector.md) revisits the actual pinned wild model using finite ramification and a new optimal order. For the original rational charge slope \(\lambda\) of denominator \(q\), over ramification index \(e\) the largest order above the same scalar-extended pins is

\[
C_e=\bigoplus_\gamma
\varpi^{\lceil e\lambda(\gamma)\rceil}L'_\gamma,
\qquad
q_e=\frac q{\gcd(q,e)}.
\]

It has finite full special-fiber \(C_2\)-quotient exactly when \(p\nmid q_e\), and is self-dual exactly when \(q\mid e\). Its inclusion cost relative to the old scalar-extended order is \(e-\lceil e/q\rceil\). Thus each pinned rational example has a finite ramified repair, despite its bad optimum over the original DVR. The repaired order intersects the original field in the old bad order; Galois stability is not an effective descent datum for this repair.

The [extension compactness analysis](../work/ramified-selector-compactness.md) proves attained normalized index and conductor selection for a fixed finite list of extension rings, hence for bounded total extension degree over a complete \(p\)-adic local field. An actual irrational hull gives unattained normalized infima over all finite extensions, but that hull is not finitely seeded: every finite part admits a finite ramified self-dual cofinite containing model. This locates the missing degree bound without supplying a counterexample to the revised finite-hull problem.

The [source bound](../work/ramified-model-source-bound.md) separates a changed order from scalar extension. For the same order, all Smith exponents and fixed source poles multiply by \(e\); their normalized values do not improve, and full \(C_2\)-base change retains the old quotient. A cofinite containing order with relative conductor \(s\) implies a uniform old high-grade \(C_2\)-torsion annihilator \(\pi^{\lceil2s/e\rceil}\). It does not make the old quotient finite or supply a unit relation.

There is an unavoidable conformal obstruction even after arbitrary finite ramification and replacement of nonconformal seeds. In the accepted actual target with \(V_2=F\omega\), every normalized model has

\[
\frac{\delta(C)}e\ge v_\pi(12n),
\qquad
\eta=\frac{\omega}{12n},
\qquad
\eta_3\eta=\frac1{12n}\mathbf1.
\]

Potential self-duality is therefore false for the full target class. Potential cofiniteness with nonzero pairing depth remains possible.

The [conformal-core hull](../work/finite-seed-conformal-core.md) gives an actual way to release unwanted finite pins. Scaling finitely many strong generators \(x_i\) by \(\pi^{N\operatorname{wt}x_i}\), while retaining \(\mathbf1,\omega\), gives full coordinate hulls \(H_N\) cofinal below every candidate model and

\[
W\subseteq H_N\subseteq W+\pi^NA,
\qquad
\bigcap_NH_N=W,
\]

where \(W\) is the conformal core. But a fixed raw coevaluation remains the same rational tensor. In a grade where \(W_F\) is proper, its conductor in \(H_N\) grows at least linearly with \(N\). Shrinking pins must therefore be combined with a new model or source comparison.

The [determinant state-rescaling test](../work/determinant-state-rescaling.md) turns a specified finite actual multiplication and relation problem into a finite union of rational polyhedra after allowing ramification. It uses ranks and maximal minors of the actual state matrices, retaining cancellations between alternative expressions. This is stronger than choosing one monomial expression for every state. Ordinary closure, positive-coordinate and supplied primitive-\(C_2\) checks can be included; full negative-coordinate stability and an all-height model remain additional requirements.

### Two-state ternary return

The [fused-state calculation](../work/layer-fused-state-commutant.md) adds actual weight-two products to the complete higher-layer trace comparison. For quasiprimary \(a,b\), put

\[
s=\tfrac12(a_1b+b_1a),
\qquad
w=\tfrac12(a_{-1}b+b_{-1}a).
\]

The actual zero modes \(o(w)\) and \(o(w)-2o(s)\) commute with the two ordinary root actions respectively. Their first divided-root corrections are retained, and a further explicit ordinary-mode combination commutes with the full second divided root. The difference from \(o(w)-2o(s)\) is a specified sum of lower returns. Both fused states have the inherited pairing depth \(e\); the depth is not \(2e\). The case \(a=b=\omega\) makes this bound sharp.

The [quadratic transfer](../work/layer-quadratic-transfer.md) keeps the two-block homotopy's multiplicativity defect and the regular correction in the two-insertion trace. For arbitrary weight-two inputs, quasiprimary projection adds the actual current term \(\tfrac14\operatorname{Tr}(j_aj_b)\); zero covariance of this term does not make its endpoint zero. The exact original critical product trace is

\[
\boxed{
\operatorname{Tr}_{V_n}o(a_1b)
=\frac{\dim V_n}{12}
\bigl(2B(a,b)-B(L_1a,L_1b)\bigr).
}
\]

The crossed quadratic tensor has stress partials \(Q_n(\omega,-)=n\kappa_n\) and \(Q_n(\omega,\omega)=n^2\dim V_n\). Neither is a rank square, and removing these partials does not make the remaining tensor zero.

The [two-state original return](../work/layer-two-state-return.md) supplies the full genus-one expression, including the regular fused trace, current correction, original low-degree \(q^3\)-term and exact integer critical rank. Its reduced covariance contains a new differential operator

\[
\mathcal A=(1-q^2)(\Theta-1)\Theta(1-q^2)^{-1}.
\]

Unlike the prior complete linear covariance, this operator does not kill the critical residue-one and residue-two coefficients in general. Its stress partial reduces to the old \(\Theta^3-\Theta\) cancellation. The actual fused commutants and critical product law are new constraints, but no additional factor of three has been deduced from their regular and outgoing terms.

### Coherent finite unary source

The [source collision](../work/source-lift-collision.md) computes the full actual two-field collapse for \((\omega,c)\), including \(\omega_{-1}c,Tc,L_0c\), every positive product and both source endpoints. For \(c=\omega\), both endpoint returns survive; the full collapsed current gives their sum. The ordinary-to-second-distribution cone lift is compatible with this boundary through the explicit retained source correction, not by deleting the ordinary source entry.

The [native source rotation](../work/native-unary-source-rotation.md) extends the same chosen lift through the first overlapping collision. With \(B_1=(d/2)k_1\) on one-field sources and \(B_2=-(d/2)k_1\) on two-field sources, its actual boundaries are

\[
\begin{aligned}
\partial B_2(V_c)&=d\,u_1V_c-B_1M_c+B_1A_c,\\
\partial B_2(W_c)&=d\,u_1W_c-B_1M_c^C+B_1A_c^C+B_2(V_c).
\end{aligned}
\]

Every collapsed nonvacuum state and the source face \((1-D_\rho)F[d_1]\) remain. The unit-bearing collision \(V_c\) lies in the ambient comparison chart; the correction itself uses the native free dual label. The retained source term repairs the scalar re-rooting equation with the same lift, and the explicit Tor comparison image keeps both entries.

These are finite, \(d\)-scaled coherence statements. They do not provide the full unscaled cyclic extension, all higher root and collision faces, or compatibility with the original selected \(z\)-term. The surviving unary representative is not asserted nonzero in every enlarged carrier. Both Tor layers, free labels, regular-node conditions and total distribution remain part of the unfinished comparison.

### Real range and analytic normalization

The [real-range criterion](../work/selected-real-range.md) weakens the earlier sufficient condition under the original reflection-positivity premise. For the actual source map \(A\), let \(M=AA^t\) and let \(P_*\) be its nonzero spectral projection. The scalar defects

\[
\varepsilon_A(F)=\operatorname{Tr}\bigl(F^t(1-P_*)F\bigr)
\]

are nonnegative on the permitted real fiber. Their vanishing on the required finite data suffices for a real lift and the same-character unitary holomorphic reconstruction; it is weaker than the complex matrix identity \(P_*F=F\). It can be expressed polynomially through the corresponding exterior minors, while the spectral normalization may be a nonunit.

For any admissible real symmetric source-slot reweighting \(ACA^t\), its real range lies in that of \(A\); the defect cannot improve. Positive definite source weights give equality. Thus the specific reweighting proposal cannot remove the range defect under that same positivity premise. The [actual OPE slot calculation](../work/source-slot-ope-channel.md) distinguishes this from operations that add new outputs: such operations can enlarge the range but may leave the \(C_2\) relation space. The example returning from \(T\omega\in C_2\) to \(\omega\) makes that issue literal. Original reflection positivity and the required scalar vanishings are still unproved universally.

The [selected annular normalization](../work/selected-annular-source-normalization.md) uses actual finite word-source maps. Independent source couplings recover every determinantal ideal of the selected Gram matrix, not only its determinant. Generic complex nondegeneracy does not make this pairing unimodular. An actual adjugate coupling gives a scalar selected return \(\kappa I\), and comparison with the identity has characteristic

\[
\chi_\xi(z)=
\left(\frac{1-\kappa z}{1-z}\right)^{\dim V_n}.
\]

For nonzero nonunit \(\kappa\), the corresponding Big Witt difference has an integral infinite inverse with coefficients

\[
B_\kappa(z)=
\sum_{m\ge0}\frac{z^m}{\prod_{i=1}^m(1-\kappa^i)},
\qquad
B_\kappa(\kappa z)=(1-z)B_\kappa(z).
\]

This inverse is not rational and cannot be supplied by a bounded finite virtual endomorphism complex. Its integral formal existence is not an actual OPE-compatible inverse. The normalized twelfth root of \(\chi_\xi^n\) is integral exactly when \(n\dim V_n/12\) is integral at the chosen prime, so scalar regularization alone retains the original obstruction.

### Actual stress handle

The [stress-handle regluing](../work/global-stress-handle-regluing.md) constructs a genuine nonseparating sewing operation from the original inverse Gram tensor. The stress-line contribution on \(V_h\) is

\[
K_h=\frac{h^2}{12n}I_{V_h},
\qquad
\operatorname{Tr}K_n=\frac{n\dim V_n}{12}.
\]

Regluing several actual blocks by permutations gives the cycle traces and hence the exterior coefficients of \(\det(1+tK_h)\). At \(h=n\), demanding integrality of this entire selected polynomial is much stronger than the first-trace target: when \(V_n\ne0\), it holds exactly when \(12\mid n\). If \(p\mid12/\gcd(12,n)\), the scalar \(K_n\) preserves no nonzero full \(p\)-adic lattice, even after finite extension.

The full weight-two handle is \(K_h+R_h\), with \(R_h\) the actual nonstress complement. Its exterior coefficients contain the explicit mixed terms and could cancel denominators. No integrality of the full handle or separate mapping-class invariance of the stress piece is asserted. The inverse-Gram source is also different from the integral paired-word source in the annular construction. A viable global comparison must control these actual complementary returns or a relative first-trace correction; full integral power operations on the isolated stress handle are unavailable.

## Actual source reconstruction and finite boundary

The forty-fourth batch develops the actual sources left by the preceding relative-state calculation. It closes several finite state-construction gaps and makes the remaining arithmetic conditions explicit. The constructions retain the original coevaluations, full nonprimary products and both selected coefficient placements. None proves the required factor of twelve.

### Literal magnetic relation and physical square

The [higher associator witness](../work/charged-higher-associator-source.md) and [wrapped commutator witness](../work/charged-higher-commutator-source.md) express the full primitive state

\[
\mathfrak S_h=F_h-X_h-Y_h
\]

as a finite integer combination of actual magnetic generalized circles, with explicit transport through the outer higher products. The coefficient of the whole source is one. All homogeneous nonprimary inputs and their charge labels remain; the associator expansion includes charge \(\pm2\) labels. A displayed top-fusion coefficient is divisible by six, but neither every coefficient nor the complete selected source acquires the desired prime factor from that observation.

There is a different state-level construction of the entire quartic term. The [four-top opposite reduction](../work/charged-four-top-opposite-reduction.md) rewrites every same-charge four-top word as a finite sum of opposite-charge products, neutral actions and divided translations on the final neutral output. It proves an actual equality \(Y_h=Y_h^{\rm opp}\), retaining exactly two original top duals. Under its explicit finite three-sector state-map premise, with charged weights through \(7h\) and neutral weights through \(10h\), the original clearing scalar \(c\) gives

\[
c^2Y_h\in L_0,
\qquad c^2(F_h-X_h-Y_h)\in L_0.
\]

No charge-two Gram inverse is introduced. The enlarged state-map range is necessary; an earlier bound on selected matrices, traces or a smaller set of raised inputs does not supply it. The integer circle expansion and the opposite-only expansion are different presentations of the same state. Integrality of the latter does not separately integralize every charged label in the former, or place a magnetic circle in the physical tensor-circle module.

The [selected physical square](../work/charged-selected-square-state.md) also has exact neutral state representatives. Finite Borcherds crossing eliminates the charged reflection labels while preserving the two original symmetric coevaluations. This keeps both physical squares, every positive-level partner, \(\Xi\), \(\Omega\), and \(e_2\). A concrete lower-grade action distinguishes the physical square from the primitive Ward square. Agreement on the selected top is therefore insufficient to replace the former by the latter in a higher-Zhu quotient.

The [reflection source](../work/charged-reflection-circle-source.md) supplies actual neutral states for every original two-mode block on the full required cutoff, with output weight at most \(10h\). Reversing a Fourier circle has the whole-series form

\[
r_0\mathcal B_r(a,b;t)
=(1+t)^{\delta_r}\mathcal B_{m-r}(r_0a,r_0b;t)+J_r(t),
\qquad \delta_r=2r/m-1.
\]

Every term of \(J_r\) is a retained nonnegative-mode OPE output. The correction need not vanish, and \(\delta_r\) is a unit at two. The complete exterior expression includes its cross terms and quadratic return. Reflection supplies no automatic extra factor of two.

The [changed-charge nonvacuum crossing](../work/charged-nonvacuum-crossing.md) gives a specified companion half rather than repeating the preceding vacuum crossing. Its exact folded return is \(\operatorname{Tr}(G_2Z)=\mathfrak K_2(Z)-\mathfrak H_2(Z)\), with a separate contraction \(\mathfrak N_2(Z)=2\mathfrak H_2(Z)\). Summing the actual current root coefficients further gives

\[
G_2=D_m+H_m+H_m^*,
\qquad
\operatorname{Tr}(G_2Z)
=\operatorname{Tr}(D_mZ)+2\operatorname{Tr}(H_mZ)
\quad(Z=Z^*).
\]

The first term contains only diagonal current-mode returns; the mixed return moves to the secondary scalar. Its original exterior-current conductor remains separate from the selected matrix conductor. Neither the explicit half nor this decomposition proves parity of the complete first trace.

### Canonical neutral numerator

The [neutral state transpose](../work/permutation-neutral-state-transpose.md) reconstructs the complete opposite-top product in the canonical order \(L=(S^{\otimes m})^{C_m}\). Contracting the prescribed top coevaluation first turns its matrix coefficient into a trace. In paired necklace Smith coordinates, the contracted state has the form

\[
P_a=(-1)^a\sum_{a_O=a}
\pi^{-D_O}\operatorname{Tr}_{V_n}\Phi_{m,a}(e_O)\,u_O.
\]

The root-action map \(\Phi_{m,a}\) is the actual finite integral seed action, including every intermediate grade. The top Gram inverse cancels inside this contraction. The output tensor dual \(\pi^{-D_O}u_O\) remains. Applying the literal orientation and occupied-slot construction gives a finite integral correction matrix; all its singular outputs enter the combined numerator before valuations are taken.

The [complete source reconstruction](../work/charged-neutral-source-reconstruction.md) applies this to the actual four-top state, rather than to a representative sharing its selected action. There is one internal neutral dual, at weights \(h\) through \(4h\), and one output neutral dual, at weights \(h\) through \(10h\). Its complete coefficients are

\[
(F_h-X_h)_{[d]}
=\sum_\Lambda
\pi^{-L_*-D_{d\Lambda}}Z_{d\Lambda}\,f_{d\Lambda},
\qquad Z_{d\Lambda}\in R.
\]

The explicit numerator subtracts the full \(X_h\) contraction from the full \(F_h\) contraction before collecting internal weights or estimating denominators. Consequently

\[
\boxed{
c^2(F_h-X_h)\in L
\iff
v_\pi(Z_{d\Lambda})\ge L_*+D_{d\Lambda}-2\delta
\text{ for all }d,\Lambda,
\quad c=\pi^\delta.
}
\]

This is an exact finite condition for the raw state in the prescribed canonical order. A weaker condition modulo full circles needs an actual additional circle witness. At its lowest weight,

\[
(F_h-X_h)_{[h]}
=\sum_i(v^i)_{h-1}(\mathcal T_hu_i),
\]

where \(\mathcal T_h\) is the original charge-two top-loop matrix, with its insertion and conductor intact. Replacing that matrix by its trace loses the state numerator. Applying the complete integral reflection/reduction matrix to the combined \(Z_{d\Lambda}\) gives an equally explicit numerator test for the returned state. No uniform gain in these valuations has been proved.

### Complete transfer and the second endpoint

The [complete transfer state](../work/charged-complete-transfer-state.md) gives a finite actual neutral-state compilation of the entire common seed transfer. The basic exterior polynomial is

\[
\mathfrak P(c,d;v)
=\operatorname{Res}_w
\frac{(1+w)^{\operatorname{wt}c}}{w(1-vw)}Y(c,w)d.
\]

Its constant coefficient is the ordinary Zhu product; its positive coefficients are actual singular OPE outputs. On each seed deck bottom \(V_s\), \(s<m\), these states realize the raising-and-returning branch as well as the zero-level action. The resulting finite states \(\mathfrak t_m,\mathfrak e_m\) retain both original placements and satisfy

\[
\tau_{\rm rel}=\operatorname{Tr}_{V_n}o_m(\mathfrak t_m),
\qquad E_0/m=\operatorname{Tr}_{V_n}o_m(\mathfrak e_m).
\]

Their products retain the actual \(V_n\) composition junction. These bottom identities do not identify the compiled state with the actual magnetic \(F_h-X_h\) above or assert equality of their fields on higher seed grades.

The vacuum components are explicit:

\[
\varepsilon_U(\mathfrak t_m)=\operatorname{Tr}_{U_h}r_0,
\qquad
\varepsilon_U(\mathfrak e_m)
=\operatorname{Tr}_{(U\otimes U)_{2h}}(1\otimes r_0)=\beta_{2h}.
\]

The selected scalar \((\dim V_n)\beta_{2h}\) is not the already even square correction \(V^2\). Its compensation remains in the positive-state trace. This ordinary vacuum calculation does not exclude the coordinate-normalized Fourier-circle source: nonfixed twisted circles and the inverse permutation coordinate can mix positive states with the vacuum.

There is also a literal circle split,

\[
(1+\xi)^{\operatorname{wt}c}Y(c,\xi)d
=\mathfrak P(c,d;\xi^{-1})+\xi\mathcal C_0(c,d;\xi).
\]

Its finite principal part may be substituted at \(\xi=(1-y)/y\). The separately expanded circle tail cannot: already \([y^0]\xi^{q+1}=(-1)^{q+1}\) for every \(q\ge0\). Thus infinitely many circle indices reach the original second endpoint. A completion and descent argument, or a finite cancellation in the complete paired source, is still required. An identity of formal series at \(\xi=0\) does not supply that argument at \(y=0\).

### Finite fractional boundary

The [fractional circle return](../work/charged-fractional-circle-return.md) evaluates every magnetic generalized circle on the whole actual twisted cutoff. For a nonzero mode phase \(\alpha\), its level-\(h\) return is a fixed set of \(2h\) fractional two-mode paths plus a finite explicit neutral singular state, uniformly in the circle index. The scalar coefficients are tame binomial series. At phase zero the entire return vanishes, recovering the ordinary higher-circle statement.

The actual lower seed decks sharpen the path range without erasing its singular state. Charge \(\pm2\) leaves at most one path, present exactly when the specified seed grade \(V_{n-3t}\), \(t=n-s\), is occupied. Charge \(\pm1\) generally leaves \(O(h)\) paths because its intermediate electric sector starts at weight one or two. The narrow physical window of the external seed decks does not give a uniformly narrow intermediate window. Fractional-mode lattice bounds remain additional data.

For the reflection correction, the [fractional tail](../work/fractional-circle-tail.md) proves an exact finite extraction. Write \(\delta=a_0/m_0\) in lowest terms, with \(p\nmid m_0\), and suppose the singular outputs vanish above index \(N\). Then

\[
\boxed{
\operatorname{span}_R\{[t^q]J(t):q\ge0\}
=\operatorname{span}_R\{[t^q]J(t):0\le q<(m_0-1)N+|a_0|\}
=\operatorname{span}_R\{a'_jb':0\le j\le N\}.
}
\]

A unit minor of the scalar binomial table gives the coefficient extractor. The statement preserves the exact conductor and applies to complete contracted tuples with their retained source rows. The same tails have a primitive contractive recurrence with scalar circle-preserving edges; its boundary consists precisely of these finite actual outputs. An actual integral lattice source has a unit vacuum among them, even though its constant correction has no vacuum component. This excludes discarding that individual whole correction, not cancellation in the original complete coevaluation sum or the Lin–Pei proposition.

### Actual inserted spectral constraint

The [electric-ground kernel](../work/charged-inserted-ground-kernel.md) adds actual spectral and OPE information to the modular carrier. The nontrivial magnetic twisted column has electric ground \(E_j\cong V_\ell\), where \(\ell=1\) if \(V_1\ne0\) and \(\ell=2\) otherwise. Consecutive spectral zeros and the actual twisted lowest-space Zhu relation determine the entire first-factor fused kernel, including all regular coefficients:

\[
A_j(z)=(1+z)^{1-\ell-j/m+\nu_{m-j}}Q_j(z),
\qquad
\deg Q_j\le2\ell+\chi_j-1\le4,
\qquad Q_j(0)=(\dim V_\ell)I.
\]

At most five actual threshold-return matrices determine it, with no new scalar prime denominator. Their contraction with the original reflection-twisted second factor gives a concrete polar coefficient of the original transformed Ward function. Its finite trace-conductor premise still includes the action on the twisted ground; the original magnetic lattice alone does not provide it.

The [fractional moment](../work/charged-inserted-fractional-moment.md) supplies the complementary complete interpolation back to the original constant \(b_{N-1}\). Subtracting the entire prescribed vacuum-character polynomial and using the actual neutral weight-one state vanishing reduces the reconstruction to \(7h-2\) samples. The regular product, sharp dyadic projector cost, half-grid cost, square-bracket conversion and actual twisted-product conductor are all retained separately. Neither this moment nor the five-matrix first factor yet controls the complete second-factor contraction at the original normalization. The preceding formal all-cusp Eisenstein vector remains an obstruction to a purely modular-lattice proof; it is not an actual VOA realization.

### Conditional full-coordinate model

The [coordinate vacuum factorization](../work/coordinate-vacuum-mode-factorization.md) identifies the full coordinate hull of an ordinary positive-coordinate-stable order \(M\). If \(W\) is the actual negative-coordinate vacuum orbit, then

\[
\boxed{N=\operatorname{Dist}(G)M=\sum_{r\ge1}M_{-r}W.}
\]

For a mode-closed candidate containing \(M\), containing \(N\) is therefore equivalent to containing \(W\). This reduces the missing coordinate closure to a specified vacuum source, but supplies no uniform bound on its infinite tail.

The [residual saturation certificate](../work/model-residual-saturation-certificate.md) gives a sufficient finite residual input. Start with an ordinary positive-coordinate-stable cofinite model whose reduction has a supplied finite composition series for all actual modes, positive coordinate operators and absolute grade projectors. The largest bottom \(b\) of its composition factors gives the finite pairing bound

\[
c=\max_{h\le b}\delta_h(M).
\]

The full coordinate hull and its dual then satisfy \(\pi^cN,\pi^cN^\#\subseteq M\); division-free mode spanning proves full \(C_2\)-cofiniteness of \(N\). No further coefficient extension is needed. The finite residual composition certificate is not derived here from characteristic-zero rationality or ordinary \(C_2\)-cofiniteness alone.

A weaker exact criterion is given by the [residual divided-product quotient](../work/residual-divided-product-quotient.md). For a supplied bounded overorder \(\pi^dH\subseteq M\), put \(I=\pi^dH/\pi^dM\). After the old negative products and all positive Hasse terms are removed, retain also the actual divided products of two new states. With the note's quotient \(Q(I)\) and divided-product span \(\Delta(I)\),

\[
H/(M+C_2(H))\simeq Q(I)/\Delta(I).
\]

If \(M/C_2(M)\) is finite, this is an exact cofiniteness criterion for \(H\). Uniform boundedness remains an input, and the original pairing and coevaluation remain unchanged.

The [uniform-tail obstruction](../work/model-uniform-tail-obstruction.md) shows why a scalar torsion bound cannot replace these inputs. An actual irrational lattice order has its full high-degree quotient killed by one fixed residue prime above a fixed cutoff, yet has no cofinite containing order after any finite extension. It is an infinitely prescribed hull; every finite subset remains repairable. Thus it does not refute the revised finite-seed model problem.

The [source Bockstein certificate](../work/ramified-source-bockstein-certificate.md) gives a constructive way to cancel a model-repair factor when additional actual relations are supplied. For a finite relation map \(d:P\to E\),

\[
\frac{\ker\bar d}{\operatorname{im}(\ker d\to\bar P)}
\simeq(\operatorname{coker}d)[\pi].
\]

If \(dw=\pi^Nh\) and the residue cycle \(\bar w\) lifts to an exact integral syzygy \(k\), then \(w_1=(w-k)/\pi\) is an actual source and \(dw_1=\pi^{N-1}h\). All old-dual, marked and secondary rows must be included in the augmented relation map before this step. The reflected-circle extraction above supplies one concrete finite uniform output carrier. Its required syzygy lifts and its identification with the complete magnetic source remain unproved. A nonunit tail relation alone supplies neither.

### Nonstress ternary multiplication

The [fused-copy coherence](../work/layer-fused-copy-coherence.md) uses the actual two orthogonal copies of the old-weight-two quasiprimary source in old weight eight. Their linear compressions retain the current correction until the final quasiprimary projection. Combining the full divided-root invariant with actual multiplication gives the nonstress Gram-return identity

\[
\boxed{
\tfrac12(\Lambda_a^\dagger\Lambda_b+\Lambda_b^\dagger\Lambda_a)
+\zeta_a^\dagger\zeta_b+\zeta_b^\dagger\zeta_a
=(n+1)(\eta_a^\dagger\eta_b+\eta_b^\dagger\eta_a).
}
\]

The targets are respectively the actual complement of both copies in grade eight, grade six, and the current space in grade one. For arbitrary inputs the explicit current-corrected \(\widehat\eta_a\) replaces \(\eta_a\). The stress line has zero symmetric contribution and can be removed from this source by the actual depth-\(e\) primary projection. No positivity or separate vanishing of these bilinear returns is inferred.

The [associator coherence](../work/layer-associator-coherence.md) supplies a genuine third-input constraint:

\[
\operatorname{Tr}_{R_k}(Z\Theta_c)=0
\]

for every retained ordinary Möbius commutant word \(Z\). Its cubic transfer still contains products of multiple \(\Theta\)'s, both switching blocks and outgoing grades. The [commutant product](../work/layer-commutant-product.md) gives the full weighted collision and exchange identities, with an explicit Jacobi correction and the intermediate current block. The state identity \(t(Px)=\varepsilon_{\rm vac}(P)t(x)\) is not an identity for \(\operatorname{Tr}(P\,o(x))\).

The perfect exact-depth source is now matched to its ordinary-primary interpretation, but not to the full original inverse Gram. Each exact-depth dual is \(\pi^e\) times the original dual in that sector; two such contractions carry \(\pi^{2e}\). Deeper sectors, the full original critical rank and the low-depth \(q^3\)-term remain. The new multiplicative constraints do not yet control the complete critical return.

### Higher root and original selected source

The [higher root coherence](../work/source-higher-root-coherence.md) extends the same chosen lift through the next actual root parent and its main \(C\)-resolution. Its nonvacuum fused face contains all mixed Hasse derivatives of the two kernels, every normal and singular state product, and a nonzero auxiliary source correction. These terms cannot be obtained by multiplying the preceding collapsed face by the new kernel.

On the standing dyadic relation branch, \(C\subset dU\subset2U\) gives the actual free half-map \(h_C:C\to U\), \(2h_C(c)=c\). It supplies unscaled primitives for the specified relation-label rotation corners and a compatible refinement of the higher lift. It is not division by two on arbitrary states or a statement that \(h_C(c)\in C\).

The [native selected rotation](../work/native-selected-source-rotation.md) treats the original \(LH\) parent with the retained source relation \(d\tau\in N\). Its native parent leaves two explicit Tor returns. The same corrected map has exact images satisfying

\[
\partial\mathcal T(c_{\rm sel})
=d\,\mathcal T(\Gamma)-\mathcal T(z),
\qquad
\mathcal T(z)=\partial\mathsf k_1V_P(c/2).
\]

The last primitive lies in the ambient moving-unit chart. Its regular-node repair changes the original selected source by the explicitly retained \(\alpha Q\) term. The original source projection still evaluates \(\mathcal T(\Gamma)\) as \(\mu\) and \(\mathcal T(z)\) as zero. Native arithmetic-correlator descent through this comparison remains unproved; even such descent plus the displayed filler would yield only \(d\mu=0\), not \(\mu=0\).

### Finite positive source and completed circle range

Under the original reflection-positivity premise, the [Möbius source completion](../work/positive-mobius-source-completion.md) adds actual output-changing mode states with explicit \(C_2\) derivative witnesses. Its finite quasiprimary projector \(\Pi\) gives an enlarged source \(B\) with

\[
\varepsilon_B(F)=\varepsilon_{\Pi A}(\Pi F)\le\varepsilon_A(F).
\]

This removes the descendant part of the range defect. Its projector denominators, primitive quasiprimary exterior defect and nonunit factor in the ordered Gram source remain. A finite Zhu normal form also has explicit vacuum-circle witnesses, but is not asserted to preserve \(C_2\) or the adjoint source.

The [circle output return](../work/source-circle-output-return.md) computes exact Möbius circle preservation and the additional star term in its adjoint return. Under positivity alone, the complete circle-source residual tends to zero as \(O(1/\log H)\). Every finite vacuum-circle residual in the displayed family remains strictly positive. Hilbert density therefore cannot replace the required finite zero. Original reflection positivity and vanishing of the remaining finite scalar defects are still missing universal inputs.

### Actual nuclear normalization

The [annular translation construction](../work/annular-translation-sewing.md) realizes the previous infinite Witt inverse by an actual integral nuclear stress-word source. It also amplifies the original selected space \(P=V_n\) directly. Put \(I_m=D^{[m]}|_P\), \(T_m=P_nL_1^{[m]}\), and \(K_m=T_mI_m\). The complete contractions are \(T_mI_l=\delta_{ml}K_m\). After an explicit rational damping clears the actual polynomial coefficients of \(K_m^{-1}\),

\[
\Phi_q(A)=\sum_{m\ge0}q^mI_mAK_m^{-1}T_m,
\qquad
\Phi_q(A)\Phi_r(B)=\Phi_{qr}(AB).
\]

These are actual nuclear word-source maps with a trace-class factor and all middle products retained. Their specified source conductor is exactly that of the original \((A\otimes1)\Omega_P\), since the level-zero coefficient is unchanged. Integral operator action and integral Fredholm coefficients do not make this inverse-Gram source integral.

The two nuclear ladder directions satisfy

\[
t[U_t(A),V_t]
=(1-t^2)\Phi_{t^2}(A)-AP_n.
\]

The selected endpoint remains, and the finite-cutoff formula has its explicit upper endpoint. Arbitrary original field insertions keep the full matrices between different translation levels. The exact mode identity \(a_kD^{[m]}=\sum_{j=0}^m\binom kjD^{[m-j]}a_{k-j}\) exhibits the additional higher-state terms. Physical energy also differs from the transported selected mark. Thus this supplies an actual infinite normalization and sewing law, without supplying a twelfth root or removing the original arithmetic source cost.

### Full-handle first trace

The [full handle coordinate transfer](../work/global-full-handle-coordinate.md) transports both the complete weight-two state space and its pairing to the cylinder coordinate. The triangular map sends \(\omega\) to \(\omega-n\mathbf1\), fixes ordinary primaries and sends \(Ta\) to \(Ta+a\). Using the transported pairing, rather than the old pairing on these new inhomogeneous states, gives the full operator identity

\[
\boxed{
C_{h,2}-C_{h,2}[\ ]-\tfrac12C_{h,1}
=\left(\frac h6-\frac n{12}\right)I.
}
\]

All primary and current inverse-Gram sources are retained. At \(h=n\), the cylinder handle is exactly the full ordinary-primary paired return. Its critical trace need not vanish. The current correction is also explicit; omitting it changes the arithmetic value.

The actual global Zhu relation for the complete cylinder handle vanishes at \(\rho=e^{2\pi i/3}\). Therefore the corrected ordinary handle satisfies

\[
\boxed{
\mathcal O_V(\rho)-\tfrac12\mathcal J_V(\rho)
=\frac n{12}P_V(0)
\equiv\frac{n\dim V_n}{12}\pmod{\mathbb Z}.
}
\]

This is a rational first-trace value with precisely the original obstruction. Its integrality at two and three is unproved. The cylinder handle itself has polar coefficient \(n/12\), so complete Fourier integrality is unavailable as an automatic stronger premise. Composing with the actual translation carrier gives

\[
(1-q)\operatorname{Tr}(\mathcal A\Phi_q(I))
=\frac{n\dim V_n}{12}
+\frac{q\dim V_n}{6(1-q)}.
\]

The damped tail can be made integral at the relevant prime, while the unchanged selected coefficient retains the target. A successful comparison must control the full original source, including its deeper primary pairing sectors, rather than infer that control from smoothing or a change of coordinate.

## Complete source and finite-seed obstruction

The forty-fifth batch starts from synchronized commit `3e3b2d6`. Its strongest model conclusion changes a proposed proof route: finite ordinary integral \(C_2\) does not force the needed residual certificate for the given model, even in the specified target category. Its strongest source conclusions are actual complete finite identities with correlated residuals and original denominators retained. Neither conclusion decides the universal proposition.

### Actual finite-seed obstruction

The [ramified finite-seed construction](../work/ramified-finite-seed-coordinate-obstruction.md) uses the actual target \(V_{E_8^3}\), its standard self-dual integral lattice \(L\), and a DVR with \(\varpi^6=3\). From finitely many ordinary \(C_2\) generators, it builds an actual strongly generated model \(M\) containing the conformal vector and the appropriately rescaled generator of each weight. This model is stable under the full divided positive-coordinate operations and Hasse translations, and its ordinary integral \(C_2\) quotient is finite.

Let \(H\) be its least full-coordinate hull. The good containing lattice has actual divided powers

\[
\eta_N=\frac{L_{-2}^N\mathbf1}{N!}\in L,
\qquad N=3^s,
\]

whose high-weight \(C_2(L)\) witnesses can be multiplied by \(N!\). The estimate \(v_\varpi(N!)=3N-3\) clears the finite strong-word rescaling and produces a coefficient-one relation \(\omega^{(-1)N}\in C_2(M)\). Together with the rescaled generator relations, this proves finiteness of \(M/C_2(M)\). In contrast, the special fiber of \(H/C_2(H)\) has the entire divided-power algebra \(\Gamma_k(x)\) as a split quotient and is infinite. The construction concerns finite original input; it supersedes the earlier obstruction that required an infinitely prescribed hull.

The [exact charge calculation](../work/ramified-charge-source-growth.md) retains the old pairing. For a root \(\alpha\) and every positive integer \(k\),

\[
M_{k^2,\pm k\alpha}=H_{k^2,\pm k\alpha}
=\varpi^kR e^{\pm k\alpha}.
\]

Thus the corresponding original dual pairing has a pole of order \(2k\), and the canonical coevaluation block has exactly that clearing cost. The raw pairing ideals of both models are the fraction field. Taking the coordinate hull does not repair this source.

The [residual construction](../work/model-residual-bottom-counterexample.md) makes the failure of the earlier certificate explicit. With the original dual lattice, set

\[
J_r=\operatorname{im}\bigl(\varpi^rH^\#\cap M\longrightarrow M/\varpi M\bigr).
\]

These are nonzero residual submodules stable under the retained operations, including Hasse translation, and

\[
\boxed{\qquad
\lceil r/2\rceil
\leq\operatorname{bottom}(J_r)
\leq\lceil r/2\rceil^2.
\qquad}
\]

The lower estimate follows from the degree rescaling and its dual; the exact charge grounds supply the upper estimate. The unbounded bottoms exclude a finite residual composition certificate. The [Ising example at seven](../work/model-ising-residual-obstruction.md) is a separate nonholomorphic auxiliary calculation in the original positive-coordinate category; it is not needed to place the main obstruction inside the target category.

A good self-dual containing lattice \(L\) still exists in the main example. The result therefore does not exclude constructing a better model, and it does not refute Lin–Pei. Boundedness of \(H/M\) also remains unresolved. The [finite ramification criterion](../work/model-ramification-degree-certificate.md) bounds the degree needed for feasible finite rescaling constraints by integer minors, but a uniform all-height certificate must apply to the same newly selected model. The [conformal orbit recurrence](../work/primitive-conformal-orbit-recurrence.md) supplies finite correction rows and an actual stable Frobenius quotient: divided \(L_{\pm2}\) operations on ordinary conformal powers alone cannot produce the missing primitive ternary digit relations. Nonconformal information is needed for that proposed repair.

### Complete physical tuple and canonical primitive source

The [paired source construction](../work/charged-paired-source-tuple.md) supplies the complete physical state tuple with its original two coevaluations. It retains both extraction placements, both physical squares, the primitive Ward state, every positive and exterior partner, the secondary scalar, and the vacuum and raised-state returns. The state range reaches \(16h\). A supplied state-map clearing \(\Gamma^2\) controls that tuple; a selected matrix clearing by itself is a weaker premise.

The [six-row comparison](../work/charged-physical-ward-comparison.md) gives the actual unimodular comparison and every canonical correction numerator. It keeps the physical marks at their original positions, with internal neutral range through \(6h\) and charged paths through \(7h\). The anchored physical square has vacuum value \(D_h^2\), while the other square and the primitive sources have their different stated vacuum values. Those rows cannot be identified merely because their selected return agrees.

The [current-boundary construction](../work/charged-diagonal-current-boundary.md) now has literal Fourier-circle labels and a current-marked primitive boundary. The first return and its secondary half cancel together with the full raised source. This does not supply an unmarked relation: the actual current insertion is not an invertible scalar. The exterior-current, mixed-source and two-dual costs remain distinct.

For the primitive contraction alone, put

\[
\mathfrak S_h=F_h-X_h-Y_h.
\]

The [contracted carrier](../work/charged-contracted-fractional-carrier.md) combines every neutral associator row before estimating it. An integer Bézout identity for the truncated binomial kernel proves a triangular cancellation, including its vacuum-right contribution. Consequently the actual state satisfies

\[
\boxed{\mathfrak S_h\in\bigoplus_{d=2h+1}^{10h}U_d.}
\]

This is state cancellation through weight \(2h\), stronger than vanishing on a selected bottom. Internal vacuum, stress and other low-weight rows remain in its construction.

The [canonical endpoint reconstruction](../work/charged-primitive-endpoint-residual.md) subtracts the entire opposite-only quartic numerator before any valuation. With internal neutral Gram depth \(L_*\), output depth \(D_{d,\Lambda}\), and the resulting complete integral numerator \(Z^{\mathrm{prim}}_{d,\Lambda}\),

\[
\mathfrak S_h
=\sum_{d=2h+1}^{10h}\sum_\Lambda
\pi^{-L_*-D_{d,\Lambda}}
Z^{\mathrm{prim}}_{d,\Lambda}f_{d,\Lambda}.
\]

For the original top clearing \(c=\pi^\delta\), the raw canonical condition remains exactly

\[
v_\pi(Z^{\mathrm{prim}}_{d,\Lambda})
\geq L_*+D_{d,\Lambda}-2\delta.
\]

Both neutral inverse-Gram factors are retained. The output gap does not prove these inequalities at the surviving weights.

A literal integer endpoint bridge now converts every single-slot physical endpoint circle to its lifted seed \(D/E\) state plus an explicit higher-circle sum. Its inverse is a unimodular scalar coefficient matrix, not an inverse state pairing. A fixed actual tensor reduction therefore gives

\[
\boxed{
\mathfrak S_h-\iota_m(b_{\mathrm{prim}})-R_{\mathrm{prim}}
=H_{\mathrm{prim}},
}
\]

where \(H_{\mathrm{prim}}\) is a specified finite physical higher-circle source and \(R_{\mathrm{prim}}\) retains every endpoint with a multiple-slot second label. All coefficients are correlated through the complete numerator. This endpoint construction uses seed operations through \(10h+2n\), an explicit enlargement from the original output range. Neither remaining term is declared a relation. The complete physical-square and secondary comparison is still needed to use this primitive identity for the actual defect.

### Full fractional return and relative prime gain

The [contracted star calculation](../work/charged-contracted-fractional-star-return.md) evaluates the entire prescribed primitive source on every genuine lower deck. Its finite scalar kernel collapses to

\[
W_h(x)=\binom{h+x}{h}\binom{h-x}{h}
\]

on the retained paths. On a deck \(V_s\), the compact exact return is

\[
o(\mathfrak S_h)
=P_s^2+P_so(Z_s)+o(Z_s)P_s-P_{X,s}-P_{Y,s}+o(R_s).
\]

Here the \(P\)'s are the complete original contracted paths, the \(Z\)'s are literal neutral singular states, and \(R_s=Z_s*_hZ_s-Z_{X,s}-Z_{Y,s}\). The expanded version retains the ordered quartic paths, a combined neutral commutator coefficient, both charged singular cross terms and their pair. Actual bottom tests remove only the displayed absent paths. All scalar coefficients lie in \(\mathbb Z[1/m]\); this supplies no automatic fractional-mode lattice bound.

For the fixed common circle shift \(Q\geq0\), the complete contracted family has three fractional branches and an essential rational Taylor return. After a scalar unit normalization it takes the form

\[
x^{-K}u_s(x)^{-1}
\bigl(C_0(x)+C_1(x)f+C_2(x)f^2+C_3(x)f^3\bigr),
\qquad f=(1+x)^{-(n-s)/m},\quad K\leq10h.
\]

The [joint extractor](../work/joint-fractional-source-carrier.md) supplies a unit-minor left inverse over \(\mathbb Z[1/m]\). The first at most \(10h(m-1)+(n-s)+1\) coefficients span exactly the whole retained coefficient module, including its rational Taylor part and any actual source augmentation. It preserves an already supplied clearing simultaneously at two and three. This is a result about the whole shifted family; its conductor need not equal the conductor of the isolated original coefficient \(Q=0\).

The [prime-power kernel](../work/charged-prime-power-product.md) gives a complementary relative gain. For an admissible prime power \(Q=p^r\) with \(h<Q\leq2h+1\), the complete higher-product kernel is its simplified kernel plus \(p\) times an integer kernel. The original complete state becomes

\[
F_h-X_h=Y_0+pY_1+p^2Y_2+p^3Y_3.
\]

This is an actual two-dual identity, and the same relative factor passes to the full canonical correction numerators. It does not bound \(Y_0\) at the required absolute valuation.

The [Higman construction](../work/charged-bottom-higman-source.md) realizes integral raised paths and actual matrix-unit states with both original duals. Its higher source is the prescribed trace source plus a literal circle part and an explicit residual. The [complete vacuum calculation](../work/charged-vacuum-complete-source.md) retains the common singular kernel for every raised input, computes exact endpoint valuations and reduces the dyadic path sum to at most one congruent path. The entire singular contribution and commutator correction survive that reduction. A surviving unit scalar and integrality of this fractional evaluation at the original clearing remain unproved.

### Complete transfer and the second endpoint

The [finite second-endpoint analysis](../work/charged-second-endpoint-boundary.md) separates the complete transfer \(\mathfrak e_m\) into its first placement, its original finite second placement and a finite first-placement circle correction. The [neutral product compiler](../work/charged-neutral-circle-product.md) now replaces every left product, right product and product of two circles in that correction by literal single physical circles. All coefficients are integers; actual state operations stay through weight \(2N-1\), with \(N=2h\), and no new coevaluation or pairing is introduced. Thus

\[
\mathfrak e_m
=\mathscr E_{\mathrm{first}}
-\sum_{a+b=2N}\mathcal B^0_{a,0}*\mathcal B^1_{b,0}
-\mathscr J_{\mathrm{first}}
\]

is an actual finite state identity with a fully compiled physical-circle term \(\mathscr J_{\mathrm{first}}\). The original finite second sum remains.

Replacing that sum by separate infinite exterior tails fails in the displayed actual weight-two stress channel: its tail increments have a nonzero polynomial boundary. The [weight-completion calculation](../work/circle-completion-return-boundary.md) likewise gives finite vacuum-circle approximants tending to a state while their retained bottom return disagrees with a continuous circle-annihilating extension. These are concrete restrictions on the proposed completion argument.

The [deck-weight comparison](../work/charged-deck-weight-comparison.md) supplies the complete energy correction in the generic Zhu algebra,

\[
\kappa_N=[\mathfrak e_m]
+\sum_{j=1}^{N}(-1)^j
\binom{4(h-\omega)}{j}[H_{N-j}],
\]

with the original second placement retained. The displayed finite correction has cost at most \(\Delta_N+v_\pi(N!)\) under its stated integral assumptions. This is not yet the full integral labelled certificate. A detector for its generating family also does not prove nonvanishing of the complete extracted defect.

### Full primary source and critical insertion

The [filtered primary lift](../work/layer-filtered-primary-lift.md) restores the complete original primary coevaluation by a finite depth telescope. Every deeper-sector tail, vacuum/stress contact and current correction is specified. Its full source identity is

\[
(\mathcal A_P\otimes1)\mathfrak c_P=\sigma_n\mathfrak c_P,
\qquad
\overline\sigma_n=\frac{2(n+1)}n.
\]

The residual scalar is a unit in the indicated ternary case \(n\equiv1\pmod3\). This does not itself make the critical insertion integral.

The [critical-source calculation](../work/layer-critical-primary-source.md) writes that insertion using the unchanged original \(\Omega_n\). Its actual map lands in the dual of the weight-two model; its blocks have coefficients \(\pi^{-s-u}\). The lift's exact factor of three meets two inverse-Gram inputs. Already for \(s=u=e\), with \(3=\varepsilon\pi^e\), the retained coefficient is \(\varepsilon\pi^{-e}\). All off-depth and deeper terms remain. The missing step is additional correlated divisibility or trace cancellation, not reconstruction of the full source.

The [product coherence](../work/layer-primary-product-coherence.md) eliminates the complete quadratic multi-correction combination together with its opposite-block passage. Return-square, Jacobi-commutator Gram and outgoing terms remain with their original costs. The [global cyclic construction](../work/global-primary-cyclic-euler-return.md) gives a finite cyclic boundary and actual \(L_2\) Euler carrier with every lower-grade trace correction. Its first-root commutator is nonzero on the actual critical translation tower, so the uncorrected carrier cannot be used as a Möbius-commutant insertion. These exact formulas leave the original first-trace integrality unresolved.

### Physical correlator and native source

The [selected-correlator calculation](../work/source-selected-correlator-descent.md) uses the full original coevaluation and actual nonvacuum states. All three old-return vacuum residues vanish. The ordered product period, however, is

\[
\mathscr A_n(t)
=\frac{\lambda}{12}
\operatorname{Tr}_{V_n}\bigl(B_t^\dagger C_GA_t\bigr).
\]

The main and fused returns give the corrected full product-boundary value

\[
\Phi(\kappa)=\mathscr A_n(t),
\qquad
\Phi(\partial G_{\mathrm{prod}})=\mathscr A_n(t).
\]

Thus the preliminary cancellation of this physical defect does not hold. The required comparison with the arithmetic normalization must have

\[
\delta(\kappa)=\mu-\mathscr A_n(t),
\qquad
\delta(\sigma)=\mu,
\qquad
(d\delta)(G_{\mathrm{prod}})=-\mathscr A_n(t).
\]

Old-return vanishing is compatible with this requirement but does not construct it. Parameter jets and the Hasse endpoint values require the actual source-bar and repair periods as well.

The [unit plumbing comparison](../work/native-unit-plumbing-comparison.md) performs the balanced regular plumbing with all positive-degree nonvacuum terms, scalar derivatives, Tor returns and the original repair cost. Under its explicit premises that \(\tau\) is primitive and \(d\tau\in N\), the specified repaired ambient cone satisfies

\[
\operatorname{Ann}_R[\Gamma_A^\dagger]=dR.
\]

This excludes an unscaled filler for that same normalized source inside that cone and its stated flat regular base changes. The half-map takes relation labels into the ambient source space and does not add a new relation there. The result neither proves \(\mu\ne0\) nor provides arithmetic-correlator descent; it identifies the additional comparison that is still needed.

### Finite Virasoro reduction and original field chain

The [Virasoro source construction](../work/positive-virasoro-source-reduction.md) uses actual PBW words, the original form and universal scalar Shapovalov matrices for \(c>1\). It constructs complementary finite projectors \(\mathsf C_N,\mathsf R_N\), with explicit \(C_2\) witnesses for every PBW direction except pure \(L_{-2}\) powers in each primary module. Every odd relative level is covered; each even relative level retains one direction per primary multiplicity. Its retained state \(\mathcal T_{r,k}q\) has class \([\omega]^k[q]\) and exact nonzero Schur-complement norm.

For an original source \(A\) and required actual output \(F\), the source extension

\[
\widehat A=[A,(I-2\mathsf C_N)A,\mathsf C_NF]
\]

has literal \(C_2\) witnesses. Under the original full OPE reflection-positivity premise,

\[
\varepsilon_{\widehat A}(F)
=\varepsilon_{\mathsf R_NA}(\mathsf R_NF),
\qquad
\Delta_{\widehat A}(F)
=2^{s_{\mathrm{ret}}}e_{s_{\mathrm{rel}}}(M_{\mathrm{rel}})
\Delta_{\mathsf R_NA}(\mathsf R_NF).
\]

This is a finite source reduction, not a new positivity theorem. All universal full and restricted Gram determinants, Schur ratios, conversion factorials and selected exterior costs remain. The [primitive stress channel](../work/source-primitive-stress-channel.md) also has actual stress and stress-square kernels, excluding strict positivity on all quasiprimary inputs; its inverse return does not preserve \(C_2\). The retained primary OPE relation and positivity problems remain.

The [original-field annular chain](../work/annular-original-field-chain.md) computes the full raised-state return of actual zero-mode words and realizes it by a typed two-object cyclic chain. Projective nuclear convergence is established for its actual maps. The outer original \(\Omega_n\) occurs exactly once, every primary-handle component is retained, and the normal-order vacuum channel is separate. This supplies a genuine chain with the original source cost, not a replacement scalar trace.

The [actual circle-topology calculation](../work/annular-circle-tail-topology.md) proves that the fixed-conductor vacuum-circle tails are unbounded in the actual Wightman completion. Damping restores convergence but changes their return by

\[
o_W(\rho^{L_0}C_0(a,\mathbf1))
=d\rho^d(1-\rho)o_W(a),\qquad d=\operatorname{wt}a.
\]

Consequently the discarded endpoint cannot be recovered by the proposed continuous limit with unchanged source data. The analytic chain still needs an arithmetic comparison for the complete original first trace.

Finally, the [reflection kernel](../work/charged-inserted-reflection-kernel.md) has an actual dyadic tail obstruction in positive ground degree, while the [pairing transpose](../work/charged-inserted-pairing-transpose.md) reduces the complete Ward contraction to at most two unknown self-adjoint matrices and an explicit diagonal moment. The Ward projector removes the leading term that forced the tail obstruction. Its remaining diagonal moment retains the original inverse-Gram factors and remains uncontrolled; neither the tail obstruction nor the two-matrix reduction settles the original coefficient.

## Continuation

The universal Lin–Pei objective remains unresolved. The complete charged tuple, grouped primitive numerator and finite endpoint residual make a source relation at the original conductor the leading concrete task. The relative prime-power improvement needs an absolute main-term estimate or a complete physical relation. The complete transfer has finished its finite first-placement witness; its retained second placement and energy correction remain the relevant alternatives. Lower-deck actions, vacuum detectors and full shifted-family conductors are kept distinct.

The actual finite-seed counterexample rules out deriving the residual certificate from finite ordinary integral \(C_2\) for an arbitrary initial model. A good containing model still exists there, leaving constructive reoptimization and weaker original-source control available. The full ternary source now exposes the precise double inverse-Gram insertion, while the global cyclic and original-field carriers retain their correction terms. Native arithmetic descent requires the displayed source-bar compensation; positivity requires actual OPE relations on the retained pure-stress primary channels or the original full positivity premise. The [research status](../work/status.md) records these next tasks and Owner's conditional quota pause. Completed unchanged results require no repeated audit.
