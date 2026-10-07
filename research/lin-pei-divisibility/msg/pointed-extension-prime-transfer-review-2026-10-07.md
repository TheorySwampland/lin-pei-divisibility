# Pointed-extension transfer review

**Verdict: PASS.** Lacia independently read every line of the saved [candidate](../work/pointed-extension-prime-transfer.md), including all 24 numbered equations, the corrected equation (2), the added scope paragraph after (21), the CMSY source clarification after (13), and the twist-index kernel clarification before (19). No mathematical correction is required.

Reviewed SHA-256:

    241024836e21ee53b77c71098dce9f4184e9108a5ffc8caa7781bd8361e36bae

The [cyclic elliptic congruence](../work/cyclic-elliptic-congruence.md), [lattice-subalgebra theorem](../work/lattice-subalgebra-odd-group-eight.md), and [common-subalgebra audit](common-subalgebra-coverage-2026-10-07.md) were read in full. The earlier source audits were reused for their verified sources; the assembled proof was checked afresh.

## Gate status

| Gate | Verdict | Check |
| --- | --- | --- |
| Actual category and endpoint | PASS | The standard metric ribbon structure, multiplicity one, and actual holomorphic endpoints are explicit hypotheses. |
| Nonnegative module weight | PASS | The actual grading group is finite abelian, so the cited solvable-group result covers every irreducible fixed-point module. |
| Isotropic reconstruction | PASS | The restricted braided quadratic form is trivial. HKL reconstruction with Remark 3.3 gives the underlying extension without prior strict positivity. |
| Simplicity and CFT type | PASS | Nonzero inverse-degree multiplication proves simplicity. The invariant-form/radical argument establishes one-dimensional weight zero separately from CMSY's convention. |
| Local module and holomorphy | PASS | Condensation gives the standard metric quotient. The revised source sentence explicitly invokes the broader setting of CMSY's proof. |
| Exact overlap path | PASS | Each step divides the remaining overlap index by exactly its prime order; their product is exactly the original index. |
| Canonical cyclic identification | PASS | The two axes give full positivity and type zero. The twist-index kernel is the electric axis, so the other axis is the canonical support. Prime two is included. |
| Arithmetic transfer | PASS | Composition multiplies coefficients by the product of prime orders. Invertibility modulo four or three gives the claimed equivalences. |
| Rational approximation | PASS | Reflection factorization proves one-place density in the entire orthogonal group, in every rank and at the prime two. |
| Common lattice and embedding | PASS | The intersection is an even full-rank finite-index sublattice. No primitive-embedding hypothesis is needed. |
| Ribbon and multiplicity in the corollary | PASS | Mirror equivalence gives the standard ribbon category; restriction gives distinct simple currents with multiplicity one. |
| Scope | PASS | The positive-rank determinant range was already covered numerically by the current theorem. The controlled construction does not supply universal coverage. |

## Approximation check

The reflection argument is valid over $\mathbb Q_\ell$, including $\ell=2$. If $u=a(v)$ and $(v,v)\ne0$, then

\[
(u-v,u-v)+(u+v,u+v)=4(v,v)\ne0.
\]

Reflection in $u-v$, when nonisotropic, sends $u$ to $v$. Otherwise reflection in $u+v$ sends $u$ to $-v$, and reflection in $v$ sends $-v$ to $v$. The resulting orthogonal map fixes $v$ and restricts to its nondegenerate orthogonal complement. Induction proves the asserted factorization; no determinant component is excluded.

The formula

\[
r_t(x)=x-\frac{2(x,t)}{(t,t)}t
\]

is continuous on the open nonisotropic locus. Density of rational vectors therefore approximates each of the finitely many reflections, and hence their product. The open lattice-stabilizer coset turns approximation into exact local lattice equality. Rank zero is separately handled.

Same genus supplies the initial rational isometry class. After the coordinate change, localization commutes with the intersection $K=L\cap M$, so $K_\ell=L_\ell=M_\ell$. Neither finite index has an $\ell$-part. Equal endpoint determinants make the two indices equal. This requires no rank-three or spinor-genus hypothesis.

## Embedding and multiplicity check

The rational isometry need not preserve the original integral lattice. It gives an isometry $L_{\mathrm{original}}\to aL_{\mathrm{original}}$, and hence a lattice-VOA isomorphism. The actual embedding on that endpoint is

\[
V_K\longrightarrow V_{aL_{\mathrm{original}}}
\cong V_{L_{\mathrm{original}}},
\]

equivalently arising from the integral sublattice $a^{-1}K\subset L_{\mathrm{original}}$. Combining this with a chosen commutant isomorphism supplies two embeddings of the same abstract conformal VOA $C\otimes V_K$. No common ambient multiplication is assumed.

For a mirror summand indexed by $\alpha+L$,

\[
V_{\alpha+L}\big|_{V_K}
=\bigoplus_{\lambda\in L/K}V_{\alpha+\lambda+K}.
\]

The $k$ labels within this sum are distinct. Across different classes $\alpha+L$, the commutant labels differ because the mirror map is bijective. Thus the $\delta k$ tensor factors are pairwise nonisomorphic simple currents. Their isotropic support has square-root order in the metric group of order $(\delta k)^2$, so it is Lagrangian. The other endpoint has the same verified properties.

## Extension and source check

The CFT-type argument uses an averaged vacuum functional annihilating $L_1(A_S)_1$. The corresponding invariant form is nondegenerate by simplicity. Its restriction to weight zero annihilates the radical, forcing that radical to vanish. The differential vertex subalgebra generated by weight-zero elements is commutative. Differentiating an idempotent then forces its translation to vanish; its constant central field would split the VOA unless the idempotent were trivial. This closes the convention issue without inferring positivity of $C$.

For adjacent extensions, each nonvacuum axis module has positive weight because it occurs in an actual CFT-type endpoint. Every off-axis module has nonintegral conformal weight and is nonnegative. The full positivity required by the cyclic construction is therefore proved. The second axis maps bijectively to the twist index, proving the integral-sector selection and the canonical normalization.

The primary [HKL theorem and remark](https://arxiv.org/pdf/1406.3420#page=10) were checked directly. The revised reference after (13) correctly points to the application of the local-module correspondence in the proof of [CMSY Theorem 4.10](https://arxiv.org/pdf/2409.14618v2#page=47), whose extension hypotheses match the present use. The earlier citation precision concern is resolved.

## Coverage check

The new positive-rank qualification is present and necessary. If every Gram entry is divisible by $\ell$, then so is its determinant. Hence $\ell\nmid\delta$ implies $\ell\nmid t$. Taking the trivial group in the frozen lattice-subalgebra theorem gives $24\mid t\dim V_n$ at either endpoint, already supplying eight-divisibility at two or three-divisibility at three. The corollary adds a controlled transfer construction, not a new satisfying family under this determinant hypothesis.

The main theorem (4) remains broader because it need not arise from a positive-rank Heisenberg decomposition. Its common-subalgebra and overlap hypotheses are substantive. Universal seed coverage, same-prime overlap, and the singleton current-free hyperbolic case remain outside the conclusion.

Only this owned review file was written. The candidate and canonical files were not edited, and no commit was made.
