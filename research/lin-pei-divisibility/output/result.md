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

The general framed \(2\)-primary requirement remains unresolved. No sufficiently small frame is asserted to exist for every framed VOA. In the reduction chain, the reverse orbifold's negative eigenspace has dimension congruent to \(d_n\) modulo four for every permitted reduction involution. Thus choosing that involution cannot improve the missing parity condition; a proof needs further sector compatibility or another structural input. See [the reverse-orbifold analysis](../work/reverse-orbifold.md).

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

There is also an unconditional family of actual orbifolds: if an even positive-definite unimodular lattice \(L\) of rank \(24n\) has a fixed-point-free isometry of prime order \(p\), its standard lift produces a type-zero holomorphic orbifold \(W\) satisfying

\[
\boxed{\frac{24}{\gcd(24,p)}\mid\dim W_n.}
\]

All nontrivial twisted modules have lowest conformal weight \(n+n/p>n\), so they contribute nothing at the distinguished grade. The untwisted projection and an eta-product logarithmic derivative prove the displayed divisor. For \(p=3\), an additional [invariant projection trace](../work/lattice-projection.md), independently checked in [the projection review](../work/lattice-projection-review.md), upgrades the divisor from eight to 24: unimodularity supplies an invariant rational rank-four subspace with Gram determinant prime to three, whose partial Heisenberg conformal vector provides the missing factor of three. Its currents need not survive in the orbifold. Therefore the full target holds for this entire prime-order family: the proven divisor is 12 for \(p=2\) and 24 for every odd prime. The [lattice-orbifold note](../work/lattice-prime-orbifold.md) checks the lift order, positivity, and every VOA existence hypothesis from primary sources.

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
```

The first checks powers of \(j\) and the formal primary multiplicities through exponent/grade 120; the second checks symmetric and cyclic formulas for 21 seeds through tensor multiplicity 8. The third passes 690 seed/group closure checks and the original 576 finite comparison checks. The fourth disproves the extrapolated mod-12 comparison: \(H=S_9,P=j+1\) gives residue 6 modulo 12, verified by two exact methods. The fifth compares two exact methods for 120 eta-parameter constant coefficients and checks the Leech and Leech-square inversion examples. All five scripts passed their stated checks. The [comparison failure](../work/permutation-congruence.md) does not contradict satisfying-seed closure, since \(j+1\) fails the seed divisibility. The all-order conclusions above rest on written derivations and independent mathematical review, not finite extrapolation.

The central unresolved task is a realizability constraint covering VOAs outside the proved families, including unframed cases with \(V_1=0\) and no known suitable conformal factor. Within the framed subclass, the remaining issue is the \(2\)-primary divisor beyond the code-dimension and local criteria; the signed-code-count formulation retains the actual extension data needed for that question. An integral or representation-theoretic refinement of the all-genus partition function remains another route. Arbitrary permutation closure is established, but no universal generation theorem is available here. Its Jacobi specialization lemma reformulates the desired arithmetic exactly and does not independently force a lift for every VOA. The evolving [research status](../work/status.md) records concrete next questions and the completion audit.

Completion has not been established: there is neither a proof covering every VOA in the fixed class nor a constructed counterexample with all premises verified. The research goal remains active.
