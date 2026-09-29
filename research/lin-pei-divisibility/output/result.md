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
```

The first checks powers of \(j\) and the formal primary multiplicities through exponent/grade 120; the second checks symmetric and cyclic formulas for 21 seeds through tensor multiplicity 8. The third passes 690 seed/group closure checks and the original 576 finite comparison checks. The fourth disproves the extrapolated mod-12 comparison: \(H=S_9,P=j+1\) gives residue 6 modulo 12, verified by two exact methods. All four scripts passed their stated checks. The [comparison failure](../work/permutation-congruence.md) does not contradict satisfying-seed closure, since \(j+1\) fails the seed divisibility. The all-order conclusions above rest on written derivations and independent mathematical review, not finite extrapolation.

The central unresolved task is a realizability constraint that still works for \(V_1=0\), or for levels and charge pairings insufficient for the trace criterion. Two concrete directions remain: arithmetic constraints on genuine framed-VOA extensions, and an integral or representation-theoretic refinement of the all-genus partition function. General permutation closure for satisfying seeds remains a [separate open subproblem](../work/permutation-general.md#closure-question); the stronger comparison strategy has failed, and even a closure theorem would need a generation theorem to cover all VOAs. The evolving [research status](../work/status.md) records concrete next questions and the completion audit.

Completion has not been established: there is neither a proof covering every VOA in the fixed class nor a constructed counterexample with all premises verified. The research goal remains active.
