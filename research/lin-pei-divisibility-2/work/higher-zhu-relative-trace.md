# Native higher Zhu transition and relative trace

Research date: 2026-10-22. Status: exact integral definition comparison, a finite order quotient, and a native cyclic contraction. No universal divisibility theorem or target VOA counterexample is obtained.

The [entry](../ENTRY.md) was reread in full. The target is the full strongly rational holomorphic complex class at \(c=24n\), with no unitarity assumption. Fix a characteristic-zero DVR \(R\), its fraction field \(F\), and a graded mode-closed vertex \(R\)-model \(M\) with \(M_0=R\mathbf1\), the original conformal vector, and finite free grades of ranks \(d_m=\dim V_m\). Its complex generic fiber is the given target VOA. When negative coordinate distributions are used below, take the accepted [coordinate hull](../../lin-pei-divisibility/work/genus-zero-coordinate-hull.md).

## The integral definition matters

The earlier [integral Zhu defect](integral-zhu-defect.md) concerns the module cokernel

\[
 C^\circ_R(M)=M/O^\circ_R(M),\qquad
 O^\circ_R(M)=\operatorname{span}_R\{a\circ b\},
\]

where, for homogeneous \(a\in M_h\),

\[
 a\circ b=\operatorname{Res}_z
 \frac{(1+z)^h}{z^2}Y(a,z)b.
 \tag{1}
\]

This circle-only presentation must be distinguished from the enlarged presentation

\[
 A_N^{\mathrm{pres}}(M)=M/O_N^{\mathrm{pres}}(M)
 \tag{2}
\]

using the quotient by all relations

\[
 \begin{aligned}
 C_{N,t}(a,b)
 &=\operatorname{Res}_z
   \frac{(1+z)^{h+N}}{z^{2N+2+t}}Y(a,z)b,
 &&t\geq0,\\
 s_k(a)&=T^{(k)}a-\binom{-h}{k}a,
 &&k\geq0.
 \end{aligned}
 \tag{3}
\]

Here \(T^{(k)}a=a_{-k-1}\mathbf1\) is divided translation. [Griffin, *Modular Zhu algebra theory and Virasoro vertex algebras*, arXiv:2607.05584v3, September 29, 2026, Definition 4.1 and Proposition 4.13](https://arxiv.org/pdf/2607.05584v3) identifies this presentation with the native algebra within the source scope stated next. The product formula \(*_N\) is the integral higher Zhu product from §4.2 of that source.

**Source scope.** Despite its broad abstract, Griffin's §2.2 invokes invertibility of two when treating the ancillary bracket as a Lie algebra. We therefore use its completed-envelope identification and associativity theorem only when \(2\in R^\times\), including the prime-three DVR case. At residue two, \(A_N^{\mathrm{pres}}=M/O_N^{\mathrm{pres}}\) denotes only the explicit enlarged module presentation. Its associativity and identification with the completed native quotient are not asserted. The module comparison, base-change calculation, finite physical order, and physical pairing results below remain valid at both primes. Statements about native bimodules and their cocenters at two are conditional on the corresponding associative native construction; the abstract contraction itself is valid over any ring.

After passage to the fraction field the extra relations follow from the usual presentation, but the deductions can divide integers. [Ren, arXiv:1611.06611v1, §3 immediately before Lemma 3.1](https://arxiv.org/html/1611.06611v1#S3) explicitly enlarges the circle family in arbitrary characteristic for this reason. Neither the earlier circle-only calculation nor these cited sources establishes associativity of \(C^\circ_R(M)\) for arbitrary \(R\) with only the relations (1). The earlier proof only needs its module-cokernel structure. No failure of associativity is asserted here.

There is a natural surjection of \(R\)-modules to the enlarged presentation

\[
 C^\circ_R(M)\twoheadrightarrow A_0^{\mathrm{pres}}(M).
 \tag{4}
\]

The next calculation proves that it can have a nonzero kernel under precisely the current-free hypotheses used in the earlier defect theorem.

## An exact order-two comparison class

Assume \(M_1=0\) and \(R\) has residue characteristic two. Put

\[
 s_2(\omega)=T^{(2)}\omega-3\omega.
 \tag{5}
\]

The earlier proved statements are

\[
 \operatorname{pr}_2 O^\circ_R(M)\subseteq2M_2,
 \qquad M_2\cap F\omega=R\omega.
 \tag{6}
\]

Using only the vacuum creation identity,

\[
 \begin{aligned}
 \omega\circ\mathbf1&=T\omega+2\omega,\\
 (T\omega)\circ\mathbf1&=T^2\omega+3T\omega,
 \end{aligned}
\]

we obtain

\[
 2s_2(\omega)
 =(T\omega)\circ\mathbf1-3(\omega\circ\mathbf1).
 \tag{7}
\]

Thus \(2[s_2(\omega)]=0\) in \(C^\circ_R(M)\). Conversely, if \(r s_2(\omega)\in O^\circ_R(M)\), its weight-two component is \(-3r\omega\). Equation (6), together with \(3\in R^\times\), implies \(r\in2R\). Therefore

\[
 \boxed{\operatorname{Ann}_R([s_2(\omega)])=2R.}
 \tag{8}
\]

This class is nonzero, survives reduction modulo the maximal ideal, and is killed by (4). The comparison kernel consequently contains a canonical copy of \(R/2R\). This holds in ramified DVRs as stated: the annihilator is the ideal \(2R\).

The enlarged relation (5) has weight-two component \(-3\omega\), so the projection inclusion (6) is false for \(O_0^{\mathrm{pres}}\). One can also see this from

\[
 C_{0,1}(\omega,\mathbf1)
 =T^{(2)}\omega+2T\omega+\omega,
 \tag{9}
\]

whose weight-two component is \(\omega\). Neither observation proves that \([\omega]\) vanishes in the enlarged presentation. It proves only that the earlier circle-only obstruction cannot establish its nonvanishing there.

## What changes in a physical trace

For every homogeneous state \(a\in M_h\), every divided-translation relation has zero ordinary zero mode on every module:

\[
 o(T^{(k)}a)=\binom{-h}{k}o(a),
 \qquad o(s_k(a))=0.
 \tag{10}
\]

This follows by taking the weight-zero coefficient in the Hasse-derivative identity \(Y(T^{(k)}a,z)=\partial_z^{(k)}Y(a,z)\). It is integral and needs no division inside \(R\).

Consequently, enlarging the circle presentation by the \(s_k(a)\) alone changes its torsion without changing any physical boundary-trace ideal. Adding the generalized circles \(C_{0,t}\) can only enlarge that ideal. Thus the uncorrected divided-boundary ambiguity from [the secondary trace calculation](zhu-secondary-trace.md#the-bockstein-ambiguity) cannot improve by replacing the old relation space with the native one: a boundary with unit trace remains a boundary.

At level \(N\), the situation is different in the appropriate, familiar way. The enlarged relations \(O_N^{\mathrm{pres}}\) act by zero on \(M_m\) for \(m\leq N\), so those physical traces do descend to \(A_N^{\mathrm{pres}}\). But \([\omega]\) acts as \(N I\) on \(M_N\). A relation killing \([\omega]\) in the ordinary generic Zhu algebra \(A_0(V)\) is therefore not a relation killing it in the critical higher Zhu algebra.

## Base change and the transition kernel

There is an elementary sharpening of the diagonal part of Griffin's flat-base-change result. For every ring morphism \(R\to S\),

\[
 \boxed{
 A_N^{\mathrm{pres}}(M)\otimes_R S
 \cong A_N^{\mathrm{pres}}(M\otimes_R S).
 }
 \tag{11}
\]

Indeed, present the relation space (3) as the image of a map whose source is a direct sum of copies of \(M_h\) and \(M_h\otimes_R M\), indexed by \(k,t,h\). This map commutes with scalar extension: its coefficients are integers and its operations are linear or bilinear. Cokernels commute with scalar extension by right exactness, proving (11). The higher Zhu product formula also commutes with scalar extension wherever it defines a quotient product. No claim about arbitrary base change of completed enveloping algebras or all Zhu bimodules is needed.

Put

\[
 K_N=\ker(A_N^{\mathrm{pres}}\longrightarrow A_{N-1}^{\mathrm{pres}}).
\]

The kernel has a different base-change behavior. The exact transition sequence gives

\[
 \begin{aligned}
 \operatorname{Tor}_1^R(A_N^{\mathrm{pres}},S)
 &\longrightarrow
 \operatorname{Tor}_1^R(A_{N-1}^{\mathrm{pres}},S)
 \longrightarrow K_N\otimes_R S\\
 &\longrightarrow A_N^{\mathrm{pres}}(M_S)
 \longrightarrow A_{N-1}^{\mathrm{pres}}(M_S)
 \longrightarrow0.
 \end{aligned}
 \tag{12}
\]

Thus the cokernel of the first arrow is exactly the obstruction to identifying \(K_N\otimes_R S\) with the specialized transition kernel. For \(S=R/\pi R\), the Tor terms are the \(\pi\)-torsion submodules of the two enlarged presentations. Their torsion, rather than the diagonal quotient formula itself, is the obstruction in this specialization.

## A finite order without saturation

Let

\[
 B_N=\operatorname{im}\left(
 A_N^{\mathrm{pres}}(M)\longrightarrow
 \bigoplus_{m=0}^N\operatorname{End}_R(M_m)
 \right),
 \qquad
 \mathcal T_N=\operatorname{tors}_R A_N^{\mathrm{pres}}(M).
 \tag{13}
\]

**Proposition.** The torsion-free quotient of the enlarged presentation has a canonical associative product induced by its physical action, and there is an algebra isomorphism

\[
 \boxed{A_N^{\mathrm{pres}}(M)/\mathcal T_N\cong B_N.}
 \tag{14}
\]

Moreover \(B_N\) is a finite free \(R\)-order of rank \(\sum_{m\leq N}d_m^2\).

**Proof.** The relations (3) annihilate grades at most \(N\): the divided-translation case is (10), and the generalized-circle Jacobi identity expresses its zero mode as a sum of balanced words whose rightmost modes lower degree by at least \(N+1\). These are integral operator identities. Hence (13) is a well-defined module map at both primes. Its image is closed under multiplication because \(o(a*_N b)=o(a)o(b)\) holds on those grades over \(F\); both sides preserve the finite free \(R\)-lattices, so the equality holds over \(R\). Thus the image is an associative order without assuming associativity of the unsaturated presentation.

The characteristic-zero higher Zhu decomposition for a rational holomorphic VOA is

\[
 A_N(V)\cong
 \bigoplus_{m\leq N}\operatorname{End}_{\mathbb C}(V_m).
 \tag{15}
\]

See [Damiolini–Gibney–Krashen, arXiv:2403.11855v2, Corollary 3.1](https://arxiv.org/html/2403.11855v2). By (11) and faithful scalar extension from \(F\) to \(\mathbb C\), the action in (13) becomes an isomorphism over \(F\). Its kernel is therefore torsion. Conversely every torsion element acts by zero on the finite free target, so the kernel is exactly \(\mathcal T_N\). Finally \(B_N\) is a submodule of a finite free \(R\)-module; since \(R\) is a DVR, it is finite free. Its rank follows from the generic isomorphism. \(\square\)

This does not assume that the native algebra itself is finitely generated. It does not replace \(B_N\) by a maximal matrix order or adjoin energy projectors.

Projection to the old grades gives a surjection \(B_N\to B_{N-1}\). Write \(I_N\) for its kernel. Comparing the presentation and physical transition sequences by the snake lemma gives

\[
 \boxed{
 0\longrightarrow
 \ker(\mathcal T_N\to\mathcal T_{N-1})
 \longrightarrow K_N
 \longrightarrow I_N
 \longrightarrow
 \operatorname{coker}(\mathcal T_N\to\mathcal T_{N-1})
 \longrightarrow0.
 }
 \tag{16}
\]

Thus even the image of the enlarged-presentation transition kernel can be smaller than the full critical ideal of the finite physical order. The precise difference is a quotient of the preceding presentation's torsion.

There is also a concrete bound on the nonsplitting of the physical order. Let \(C_N\subseteq\operatorname{End}_R(M_N)\) be its top-grade image. The subdirect-product description gives a finite torsion \(R\)-algebra \(D_N\) with

\[
 B_N\cong B_{N-1}\times_{D_N}C_N.
 \tag{17}
\]

Explicitly, quotient the two factors by the ideals of elements that occur paired with zero in \(B_N\); the resulting quotients are canonically isomorphic. Their generic fibers are zero by (15). Since the central energy operator \(H=L_0\) has eigenvalues \(m\) on the old grades and \(N\) on the top grade, the common quotient obeys

\[
 \left(\prod_{\substack{0\leq m<N\\d_m>0}}(N-m)\right)D_N=0.
 \tag{18}
\]

This follows by applying the old-grade annihilating polynomial to its common image. It bounds the congruence gluing, but supplies no factor-twelve trace theorem.

## The first divided-energy operators in the mode order

Integral action of \(\binom Hk\) alone does not prove membership in \(B_N\). Define \(B_N^{\mathrm{mode}}\) to be the \(R\)-algebra of operators on \(\bigoplus_{m\leq N}M_m\) generated by all finite mode words of total degree zero. It is a finite free order containing \(B_N\), with the same generic fiber. When \(2\in R^\times\), the native degree-zero enveloping quotient identifies these two orders. The subsequent [integral composition construction](dyadic-state-channel.md#integral-composition-on-every-old-grade) proves \(B_N^{\mathrm{mode}}=B_N\) at both primes by explicit generalized Zhu residues, independently of the native identification. It does not extend that native source's residue-two scope.

For the coordinate hull, membership in \(B_N^{\mathrm{mode}}\) can be proved for \(k=2,3\) from the accepted low negative-coordinate distributions.

Those distributions place the actual states

\[
 u_2=\frac{L_{-2}^2-L_{-4}}2\mathbf1,\qquad
 u_3=\frac{L_{-2}^3}{3}\mathbf1
 \tag{19}
\]

in the model. For \(u_3\), use
\(Q_3=-L_{-2}^3/6+L_{-4}L_{-2}/2\) and
\(u_3=-2Q_3\mathbf1+L_{-4}L_{-2}\mathbf1\).
These are recorded in [the negative distribution calculation](../../lin-pei-divisibility/msg/construction-negative-coordinate-distribution-gate-2026-10-07.md#calculation).

Every finite balanced word in Virasoro modes belongs to \(B_N^{\mathrm{mode}}\) by definition. On grades at most \(N\), the accepted [normal-order formulas](../../lin-pei-divisibility/work/divided-virasoro-trace.md) give

\[
 o(u_2)=\binom H2+\sum_{m=1}^N L_{-m}L_m.
 \tag{20}
\]

Therefore \(\binom H2\in B_N^{\mathrm{mode}}\). The cubic formula similarly writes \(o(u_3)\) as
\(2\binom H3+6\binom H2+5H\) plus a finite integral sum of balanced mode words. Hence \(2\binom H3\in B_N^{\mathrm{mode}}\). Since

\[
 (H-2)\binom H2=3\binom H3,
\]

subtracting the two integral expressions proves \(\binom H3\in B_N^{\mathrm{mode}}\) without inverting two or three.

In particular, for \(N\leq3\), the physical projector \(\binom HN\) belongs to the mode order and splits its transition. The subsequent integral composition construction now puts these operators in \(B_N\) at two as well as three. This is distinct from the all-level split order obtained by explicitly adjoining the projectors in [the finite operator tower](selected-trace-correction.md#a-split-finite-operator-tower). Native torsion may still prevent a corresponding native-algebra splitting. No membership theorem for all \(\binom Hk\) is established here.

## A native cyclic contraction

There is a canonical trace operation before any splitting or saturation, wherever the native associative mode-bimodule construction is available. At residue two, its application to the completed native quotient has the source-scope qualification stated above. The following algebraic construction and proof do not require two to be invertible. Set

\[
 A=A_0^{\mathrm{nat}},\qquad
 P_N=A_{N,0}^{\mathrm{nat}},\qquad
 Q_N=A_{0,N}^{\mathrm{nat}},\qquad
 \mathfrak A_N=P_N\otimes_A Q_N.
 \tag{21}
\]

These are Griffin's native Zhu bimodules and mode-transition algebra. Mode multiplication supplies \(Q_N\otimes P_N\to A\), written \(qp\), and the product
\((p\otimes q)\star(p'\otimes q')=p(qp')\otimes q'\).
The underlying pairings are also described in [Damiolini–Gibney–Krashen, §1.1](https://arxiv.org/html/2403.11855v2#S1).

**Proposition.** There is an \(R\)-linear map of cocenters

\[
 \boxed{
 \kappa_N:
 \mathfrak A_N/[\mathfrak A_N,\mathfrak A_N]
 \longrightarrow A/[A,A],
 \qquad
 [p\otimes q]\longmapsto[qp].
 }
 \tag{22}
\]

**Proof.** Balancing \((pb)\otimes q=p\otimes(bq)\) changes the contraction from \((qp)b\) to \(b(qp)\), a commutator in \(A\). For two pure tensors, the contractions of their products in opposite orders are
\((q'p)(qp')\) and \((qp')(q'p)\), again differing by a commutator. Bilinearity proves the assertion. No torsion-free or projectivity assumption is used. \(\square\)

If \(d_N=0\), the physical transition algebra and its marked trace are zero, and the selected criterion below is immediate. In identifying the rational matrix cocenter with \(F\), assume \(d_N>0\).

Over \(F\), holomorphicity identifies \(A_F=F\), \(P_{N,F}=V_{N,F}\), \(Q_{N,F}=V_{N,F}^*\), and \(\mathfrak A_{N,F}=\operatorname{End}_F(V_{N,F})\). Its identity is the marked coevaluation

\[
 e_{N,F}=\sum_i v_i\otimes v_i^*,
\]

independent of the choice of basis. Equation (22) gives

\[
 \kappa_N([e_{N,F}])=d_N,\qquad
 \kappa_N([\omega e_{N,F}])=Nd_N.
 \tag{23}
\]

Thus this native contraction retains the desired dimension. Generic rationality supplies \(e_{N,F}\), not an integral representative of \(e_{N,F}\) or of its fraction \(N e_{N,F}/12\). Even an integral identity alone would only give the integer \(d_N\).

The distinction has an unconditional physical formulation at both primes. Define \(\mathcal Q_N\subseteq M_N^*=\operatorname{Hom}_R(M_N,R)\) to be the lattice spanned by rows of finite degree-\(-N\) mode words acting from \(M_N\) to \(M_0=R\mathbf1\). The corresponding creation image is exactly \(M_N\), because the word \(a_{-1}\) sends \(\mathbf1\) to every \(a\in M_N\). Thus define the physical transition algebra

\[
 \mathfrak A_N^{\mathrm{phys}}
 =M_N\otimes_R\mathcal Q_N
 \subseteq\operatorname{End}_R(M_N).
\]

Where the native construction is available, creation and annihilation send \(P_N,Q_N\) onto these physical lattices, so this is exactly the physical image of \(\mathfrak A_N\). The completion does not enlarge the row image: on the finitely many relevant grades, one can choose an algebraic representative modulo the open left-filtration ideal annihilating those grades. No native identification at residue two is needed to define \(\mathfrak A_N^{\mathrm{phys}}\).

Let

\[
 J_N^{\mathrm{pair}}
 =\operatorname{span}_R\{\varphi(v):
     \varphi\in\mathcal Q_N,\ v\in M_N\}\subseteq R.
 \tag{24}
\]

The matrix trace of \(\mathfrak A_N^{\mathrm{phys}}\) has image exactly \(J_N^{\mathrm{pair}}\). Where the native construction is available, it is also the composition of (22) with the vacuum augmentation of \(A\). Since the rational matrix cocenter is identified with \(F\) by matrix trace, one obtains the exact physical criterion

\[
 \frac N{12}[e_{N,F}]
 \in\operatorname{im}\!\left(
 HH_0(\mathfrak A_N^{\mathrm{phys}})\to HH_0(\mathfrak A_{N,F}^{\mathrm{phys}})
 \right)
 \quad\Longleftrightarrow\quad
 \frac{Nd_N}{12}\in J_N^{\mathrm{pair}}.
 \tag{25}
\]

Here \(HH_0\) means the cocenter, also for the possibly nonunital transition algebra. The same criterion holds with the native transition algebra wherever its stated construction and physical-image identification are available. In particular an integral lift in (25) would prove the required local integrality at \(N=n\). If \(J_n^{\mathrm{pair}}=R\), its existence is exactly the missing Lin–Pei integrality; if the ideal is proper, it is a stronger requirement. No universal assertion about this ideal or the class in (25) is proved.

## The coordinate-hull annihilation lattice

For the coordinate hull, the lattice \(\mathcal Q_N\) has an exact description. Let \(B\) be the normalized invariant bilinear form, integral on \(M\), and define

\[
 j_N:M_N\longrightarrow M_N^*,\qquad
 j_N(a)(v)=B(a,v).
 \tag{26}
\]

The generic form is nondegenerate, so \(j_N\) is injective with torsion cokernel. No perfectness over \(R\) is assumed.

**Proposition.** If the model is stable under the divided positive Möbius operators \(L_1^k/k!\), then

\[
 \boxed{
 \mathcal Q_N=j_N(M_N),\qquad
 J_N^{\mathrm{pair}}=B(M_N,M_N).
 }
 \tag{27}
\]

Consequently the physical transition algebra \(\mathfrak A_N^{\mathrm{phys}}\) is exactly
\(M_N\otimes_R j_N(M_N)\subseteq\operatorname{End}_R(M_N)\).

**Proof.** Invariance gives, for a homogeneous state \(a\in M_h\), the integral mode adjoint

\[
 (a_r)^\dagger
 =(-1)^h\sum_{k\geq0}
 \left(\frac{L_1^k a}{k!}\right)_{2h-r-k-2}.
 \tag{28}
\]

Every term preserves the model in its corresponding degree, and the sum is finite. Thus the adjoint of a finite mode word also preserves \(M\), reversing its degree.

Take a physical annihilation row represented by a finite \(R\)-linear combination \(Q\) of degree-\(-N\) mode words, as in the definition of \(\mathcal Q_N\). For \(v\in M_N\), normalization and (28) give

\[
 Qv=B(\mathbf1,Qv)\mathbf1
    =B(Q^\dagger\mathbf1,v)\mathbf1,
 \qquad Q^\dagger\mathbf1\in M_N.
 \tag{29}
\]

Hence every such row belongs to \(j_N(M_N)\). To apply the same argument to a native completed row where the construction is available, choose a finite representative modulo the open left-filtration ideal \(N_L^{N+1}\), which annihilates every grade at most \(N\). This uses the adjoint of that finite representative; it does not assert that the full completed operator has an integral adjoint in the same completion.

Conversely, for \(a\in M_N\), the finite annihilation operator

\[
 q_a=(a_{-1})^\dagger
 =(-1)^N\sum_{k\geq0}
 \left(\frac{L_1^k a}{k!}\right)_{2N-k-1}
 \tag{30}
\]

has degree \(-N\), is integral, and satisfies
\(q_a v=B(a,v)\mathbf1\) for \(v\in M_N\). It is a finite sum of physical mode words, so \(j_N(M_N)\subseteq\mathcal Q_N\) at both primes. Where the native construction is available, it also represents an element of the native annihilation bimodule. This proves (27). The assertion about the transition algebra follows from its tensor-product definition. \(\square\)

Thus the selected criterion (25), on the coordinate hull, is exactly

\[
 \frac N{12}[e_{N,F}]
 \text{ has an integral physical cocenter lift}
 \quad\Longleftrightarrow\quad
 \frac{Nd_N}{12}\in B(M_N,M_N).
 \tag{31}
\]

The same equivalence holds for an integral native cocenter lift within the stated source scope; the physical equivalence is unconditional at both primes. The coevaluation denominator and this trace ideal measure different parts of the same graded pairing: the former depends on the full cokernel \(M_N^*/j_N(M_N)\), whereas the latter is the ideal generated by its Gram-matrix entries. A unit trace ideal does not imply a perfect pairing. Neither condition is asserted universally.

## Scope of the remaining problem

The enlarged presentation removes an explicit order-two artifact of the circle-only presentation, so its torsion must be studied on its own terms. The finite quotient (14) and exact sequences (12) and (16) hold at both primes. The contraction (22) applies to the native construction within the stated source scope, and its physical counterpart and pairing description (27) hold at both primes.

The missing arithmetic is still a selected integral relation for the marked rational coevaluation, or a secondary construction retaining its value while controlling the native torsion. Complex semisimplicity, an integral action on finite grades, and an abstract Morita equivalence do not construct that relation. The earlier physical boundary-trace obstruction remains applicable to an uncorrected divided-boundary formula, while the split-image result remains separate from native torsion.

The subsequent [critical transition state](critical-transition-state.md) proves directly that the pairing rank-one algebra lies in the physical image of the presentation transition kernel, at both primes. Its explicit residue realizes creation followed by adjoint annihilation as a single integral state, without extending the native residue-two theorem. The [critical-order calculation](critical-order-descent.md) then computes every augmentation Tor group and the full pairing cocenter, and bounds the remaining physical transition discrepancy by the largest Gram elementary divisor. These results strengthen the actual state realization while leaving the selected arithmetic relation open.
