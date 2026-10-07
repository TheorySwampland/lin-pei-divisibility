# A weight-two obstruction to a perfect integral model

Date: 2026-10-07. This result concerns an actual arithmetic premise for the universal [research task](../ENTRY.md), not formal character data. A graded model closed under all VOA modes and having a perfect normalized invariant pairing in weight two would force \(\dim V_n/12\) to be integral at the modeled prime, without the parameter-dependent relaxation in Lin–Pei. The known Gemünden–Keller charge-72 VOA violates that stronger divisor at three while satisfying Lin–Pei. It therefore rules out universal weight-two perfectness, even without any assertion about the reduced representation theory.

## Model and result

Let \(V\) satisfy the entire [fixed problem](../input/problem.md), with charge \(24n\), and let \(B\) be its invariant symmetric bilinear form normalized by \(B(\mathbf1,\mathbf1)=1\). Let \(V_K\) be a form over a characteristic-zero field \(K\), and let \(A\subset K\) be a DVR of residue characteristic \(p\). A graded mode-closed model consists of full finite free lattices \(M_h\subset(V_K)_h\) such that
\[
u_jv\in M_{\operatorname{wt}(u)+\operatorname{wt}(v)-j-1}
\quad(u,v\in M\text{ homogeneous},\ j\in\mathbb Z).
\tag{1}
\]
Negative grades are zero. No simplicity, rationality, holomorphy or nondegeneracy is assumed after reduction. The conclusion below does not even require the conformal vector to belong to the chosen lattice initially.

If \(B|_{M_2}\) is perfect over \(A\), meaning that it identifies \(M_2\) with its \(A\)-dual, then
\[
\boxed{\frac{\dim V_n}{12}\in A.}
\tag{2}
\]
In particular, for \(p=2,3\), this gives \(v_p(\dim V_n)\ge v_p(12)\), without the reduction by \(\gcd(12,n)\) present in Lin–Pei. Perfectness in other grades is unnecessary.

## Trace identity

Write \(d=\dim V_n\). For every \(x\in V_2\), the exact characteristic-zero identity is
\[
\boxed{\operatorname{Tr}_{V_n}x_1=\frac{d}{12}B(\omega,x).}
\tag{3}
\]

Here is the extension of the frozen [weight-two residue argument](../work/framed-trace-review.md#conformal-factor-generalization) to arbitrary \(x\). Invariance implies \(L(1)V_1=0\), since its pairing with the vacuum is the pairing with \(L(-1)\mathbf1=0\). Thus
\[
x^{\mathrm{qp}}=x-\tfrac12L(-1)L(1)x
\]
is quasiprimary and has \(B(\omega,x^{\mathrm{qp}})=B(\omega,x)\). For \(a\in V_1\), its zero mode \(a_0\) is skew with respect to \(B\) on each grade, so its trace vanishes. Also \(o(L(-1)a)=-a_0\). The removed derivative therefore changes no graded trace.

Since \(B(\omega,\omega)=12n\), the state
\[
x^{\mathrm{qp}}-\frac{B(\omega,x)}{12n}\omega
\]
is primary of weight two. Its one-point function is a scalar weakly holomorphic full-group modular form of weight two. The residue theorem on the compact modular curve makes its constant coefficient zero, exactly as in the cited frozen proof. At the critical grade, \(\omega_1=L(0)=nI\), giving (3). The characteristic-zero divisions used in this proof impose no integrality assumption on the separate primary or derivative terms.

## Perfectness argument

Put \(\alpha=d/12\). For \(x\in M_2\), mode closure makes \(x_1\) an endomorphism of the finite free \(M_n\); hence its trace belongs to \(A\). Equation (3) gives
\[
B(\alpha\omega,M_2)\subseteq A.
\]
Perfectness in weight two now implies \(\alpha\omega\in M_2\), by the dual-lattice definition.

Both \(V_2\) and \(V_3\) are nonzero. The former contains \(\omega\), and the latter contains \(L(-3)\mathbf1\ne0\), since \(L(1)L(-3)\mathbf1=4\omega\). On \(M_2\) and \(M_3\), the mode \((\alpha\omega)_1\) is respectively the scalar \(2\alpha\) and \(3\alpha\). A scalar preserving a nonzero finite free \(A\)-lattice belongs to \(A\). Thus
\[
2\alpha,\ 3\alpha\in A,\qquad
\alpha=3\alpha-2\alpha\in A,
\tag{4}
\]
proving (2). The proof works for ramified DVRs and requires no perfect pairing outside weight two.

## Actual obstruction at three

The independently source-audited [Gemünden–Keller seed](../work/metacyclic-character-transfer.md#known-charge-72-example) is a strongly rational holomorphic VOA with
\[
c=72,\qquad
Z_V=q^{-3}+12q^{-1}+200+O(q).
\]
Its existence and character are [Gemünden–Keller, Theorem 1.1 and the first row of §8.2](https://arxiv.org/html/1909.09626v1#S8.SS2); the frozen unit note already verifies that the source's tame class is exactly the required strong-rationality class.

Here \(n=3\), \(V_1=0\), \(\dim V_2=12\), and \(d=200\). At every DVR above three,
\[
\frac d{12}=\frac{50}{3}\notin A.
\]
Equation (2) therefore excludes every graded mode-closed model of this VOA whose normalized weight-two pairing is perfect. Its critical dimension 200 is divisible by the required \(D(3)=4\), so this is not a counterexample to Lin–Pei.

The obstruction can also be seen inside every conformal model with an integral normalized pairing. Formula (3) forces \(B(\omega,M_2)\subseteq3A\). If \(\omega\in M_2\), its reduction is nonzero: otherwise \(\omega/\pi\in M_2\), for a uniformizer \(\pi\), and its zero mode would act by the nonintegral scalar \(2/\pi\) on \(M_2\). Hence the reduced \(\omega\) is a nonzero vector in the radical of the weight-two pairing. In this example the radical is unavoidable; it is not merely an artifact of the deliberately degenerate model constructed earlier.

## Actual obstruction at two

The independently reviewed [super-permutation construction](../work/iterated-super-permutation-odd-seed.md) gives an actual target VOA \(W\) of charge 96 with odd \(d=\dim W_4\), divisible by three. At any DVR above two, \(d/12\notin A\), so (2) excludes a perfect normalized weight-two pairing on every graded mode-closed model of \(W\).

For an integral conformal model, (3) gives the sharper inclusion \(B(\omega,M_2)\subseteq4A\). The conformal vector is primitive: if \(\omega/\pi\in M_2\), its zero mode acts by the nonintegral scalar \(3/\pi\) on the nonzero lattice \(M_3\). Its reduction is therefore a nonzero vector in the weight-two radical. This is an unavoidable obstruction at two, just as the charge-72 example is at three.

Here \(n=4\) and the required divisor is three, which \(d\) satisfies. The example is compatible with the weaker condition \(n\in B(\omega,M_2)\) below, but does not prove \(4\in B(\omega,M_2)\).

## One-dimensional weight two

The later independently reviewed [actual construction](../work/one-dimensional-weight-two-voa.md) gives a target VOA at \(n=2^{10414}\) with \(V_1=0\) and \(V_2=\mathbb C\omega\). For any conformal mode-closed DVR model, the conformal-ray argument using grades two and three forces \(M_2=A\omega\). Consequently \(I_\omega=12nA\), which cannot contain \(n\) above either two or three. Above three the parameter \(n\) is a unit.

This actual example therefore disproves the universal weaker pairing-ideal premise proposed below, and also disproves perfectness restricted to primes not dividing \(n\). Even a model initially omitting \(\omega\) has \(M_2=aA\omega\) with \(a\in A\); its Gram entry \(a^2\,12n\) cannot be a unit at either relevant prime. These conclusions use no value or divisibility assertion for \(\dim V_n\).

## Consequence and review

The [local conformal-model theorem](../work/local-conformal-model.md) and its [controlled degeneration](../work/local-model-degeneration.md) remain valid. A strengthening to universal perfectness fails at each of the two relevant primes. The one-dimensional example additionally excludes a universal perfectness statement restricted to \(p\nmid n\), through its prime-three obstruction.

For example, for an integral conformal model put \(I_\omega=B(\omega,M_2)\subset A\). Equation (3) gives \((d/12)I_\omega\subset A\). Therefore
\[
n\in I_\omega\quad\Longrightarrow\quad\frac{nd}{12}\in A,
\tag{5}
\]
which is exactly the required local Lin–Pei divisibility. This remains a sufficient condition on an actual model, but the one-dimensional example now disproves its universal realization. Necessity for Lin–Pei is not asserted. The charge-72 seed has \(n=3\) and \(I_\omega\subseteq3A\), so it is compatible with (5), despite excluding perfectness; this does not establish \(3\in I_\omega\) for that seed.

One independent reviewer checked the complete trace derivation first for the current-free example, then for arbitrary \(V_1\), including derivative removal, skew weight-one modes, the dual-lattice step, nonzero grades two and three, and ramified coefficients. The complete saved note, including the unavoidable radical and the weaker sufficient condition (5), also passed the same independent reviewer. Existing seed construction and character checks were reused rather than repeated. The author read back the complete argument and retained the distinction between the stronger consequence (2) and the parameter-dependent target.

After the charge-96 seed passed independent construction review, the same intrinsic reviewer checked the added prime-two corollary, including the exact inclusion in \(4A\), ramification, and primitivity using grade three. The corollary passed without correction.

The [pairing-ideal assessment](conformal-pairing-ideal-gate-2026-10-07.md) rules out a direct uniform-dual normalization and separates all-grade integral first traces from integral mode action on an actual seed. That assessment alone left selective normalization open. The later one-dimensional actual construction and its complete independent review now disprove universal existence of such a model satisfying (5).
