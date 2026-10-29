# The positive quotient of the higher Zhu tower

Research date: 2026-10-28. Fourteenth batch. Author derivation awaiting review.

## Result

For a fixed multiplicative conjugation of a target VOA, the higher Zhu algebras have a sharp positivity dichotomy. If the corresponding invariant Hermitian form is indefinite anywhere, then every sufficiently high conformal-energy block is indefinite. Every positive functional on every higher Zhu algebra annihilates that entire tail. The largest quotient admitting a faithful positive representation therefore stabilizes at a finite initial segment.

This gives an obstruction to assembling unitarity from abstract finite matrix algebras: positive functionals compatible with all higher Zhu projections can exist while seeing only the vacuum. Adding the actual creation and opposite-annihilation maps detects the missing sign in one finite relation. The vacuum functional extends positively over those transitions exactly when the original Hermitian form is positive on the retained grades.

The example \(V_{E_8}^{\otimes3}\), with the conjugation modified by a factor interchange, realizes complete collapse to the vacuum quotient at every level. The VOA itself remains unitary for its usual conjugation. This is an actual counterexample to an automatic positivity claim about the prescribed involution; it is not a Lin–Pei counterexample.

No universal proof of \(12\mid n\dim V_n\), eligible counterexample, or construction of a positive multiplicative conjugation is obtained.

## Source boundary

The target is every strongly rational holomorphic complex VOA \(V\) of central charge \(24n\), \(n\geq1\). The argument below needs a supplied multiplicative conjugation \(\phi\). Its existence is not part of the problem's hypotheses.

The earlier [finite-conjugation calculation](../../lin-pei-divisibility-2/work/finite-conjugation-positivity.md) already gives finite real polynomial equations, a noneffective finite positivity cutoff, high-mode Gram criteria and the ordinary-module induction obstruction. The earlier [zero-weight monodromy calculation](../../lin-pei-divisibility-2/work/zero-weight-algebra-sector.md) already gives the bounded-subharmonic argument and the representing ground-state algebra. The earlier [universal orbifold construction](../../lin-pei-divisibility-2/work/universal-orbifold.md) already treats full permutation closure. None is claimed as new here.

Kac–Möseneder Frajria–Papi, [arXiv:2610.29878v1, Theorem 1.1 and Section 3](https://arxiv.org/html/2610.29878v1), derives positivity of a VOA from a supplied unitary positive-energy module using high-mode norms. That result does not produce the module. The new statement below instead determines all positive functionals on the prescribed finite Zhu tower, including their exact support and eventual collapse.

The focused [companion note](high-mode-unitarity-criterion.md) proves the finite-block positivity criterion and its elementary matrix lemma. The propagation, stabilization and actual transition-extension statements below continue that calculation.

## Prescribed involution and its positive quotient

Normalize the invariant symmetric bilinear form by \(B(\mathbf1,\mathbf1)=1\). Let \(\phi\) be a conjugate-linear VOA involution fixing the conformal vector, and write

\[
H(u,v)=B(\phi u,v).
\tag{1}
\]

Thus \(H\) is conjugate linear in the first argument, invariant, Hermitian, nondegenerate on every grade, and satisfies \(H(\mathbf1,\mathbf1)=1\). It need not be positive.

For \(N\geq0\), holomorphicity and rationality give

\[
A_N(V)\cong
\bigoplus_{\substack{0\leq r\leq N\\d_r>0}}\operatorname{End}_{\mathbb C}(V_r),
\qquad d_r=\dim V_r.
\tag{2}
\]

The anti-isomorphism \(e^{L_1}(-1)^{L_0}\), composed with \(\phi\), gives the conjugate-linear involution \(*_\phi\). Under (2), it is the adjoint for \(H|_{V_r}\). The needed higher-Zhu facts are [Dong–Li–Mason, arXiv:q-alg/9612010v2, Theorem 2.3, Proposition 2.4, Proposition 3.4 and Theorem 4.10](https://arxiv.org/html/q-alg/9612010v2).

Call a linear functional \(\ell\) positive if \(\ell(x^{*_\phi}x)\geq0\) for every \(x\). Define \(A_N^+\) to be the direct sum of the blocks in (2) on which \(H|_{V_r}\) is definite, with either sign allowed. Equivalently, it is the largest quotient of this prescribed finite-dimensional star algebra admitting a faithful positive Hilbert-space representation.

**Lemma 1.** Every positive functional on \(A_N(V)\) factors through \(A_N^+\). Every positive functional on \(A_N^+\) pulls back to one on \(A_N(V)\). In particular,

\[
A_N^+
=
\bigoplus_{\substack{0\leq r\leq N\\ H|_{V_r}\ \mathrm{definite}}}
\operatorname{End}_{\mathbb C}(V_r).
\tag{3}
\]

**Proof.** Work in one nonzero block. After a change of basis, its Hermitian Gram matrix is \(J=\operatorname{diag}(\epsilon_1,\ldots,\epsilon_d)\), where each \(\epsilon_i=\pm1\). Then

\[
E_{ij}^{*_\phi}E_{ij}=\epsilon_i\epsilon_j E_{jj}.
\tag{4}
\]

If the signature is mixed, for every \(j\) there is an \(i\) with \(\epsilon_i\epsilon_j=-1\). Positivity applied to \(E_{jj}\) and \(E_{ij}\) gives \(\ell(E_{jj})\geq0\) and \(-\ell(E_{jj})\geq0\), hence \(\ell(E_{jj})=0\). Therefore \(\ell(1_{\mathrm{block}})=0\). The Cauchy–Schwarz inequality for the positive semidefinite form \((x,y)\mapsto\ell(x^*y)\) shows that \(\ell\) vanishes on the block. If \(J\) has one sign, the adjoint is an ordinary positive matrix adjoint; the usual positive functionals exist and separate points. Direct sums give (3). \(\square\)

The sign qualification matters. A negative-definite grade gives exactly the same adjoint as its positive rescaling, so a diagonal algebra alone does not remember the sign of that grade relative to the vacuum.

## A negative grade forces a permanent tail

**Theorem 2.** Suppose \(H\) is not positive definite, and let \(r\geq1\) be the least grade containing a negative vector. Then

\[
H|_{V_m}\ \text{has mixed signature for every }m\geq\max(2,r).
\tag{5}
\]

Consequently every positive functional on every \(A_N(V)\) annihilates every block of grade at least \(\max(2,r)\). The positive quotient (3) is independent of \(N\) once \(N\geq\max(2,r)\).

**Proof.** Put

\[
Q_h=\ker(L_1:V_h\longrightarrow V_{h-1}).
\]

The Möbius decomposition and invariant pairing give

\[
V=\mathbb C\mathbf1\oplus
\bigoplus_{h>0}\bigoplus_{k\geq0}L_{-1}^{\,k}Q_h,
\qquad
H(L_{-1}^{\,k}a,L_{-1}^{\,k}b)
=k!(2h)_kH(a,b)
\quad(a,b\in Q_h).
\tag{6}
\]

Different strings are orthogonal when their quasiprimary inputs are orthogonal. These identities use only \(L_1V_1=0\), the \(\mathfrak{sl}_2\) commutator and the nondegenerate invariant pairing; the earlier finite-conjugation note records their derivation.

By minimality of \(r\), every descendant in \(V_r\) coming from a smaller positive grade lies in a positive subspace. The orthogonal decomposition (6) therefore supplies \(a\in Q_r\) with \(H(a,a)<0\). For every \(m\geq r\),

\[
H(L_{-1}^{\,m-r}a,L_{-1}^{\,m-r}a)
=(m-r)!(2r)_{m-r}H(a,a)<0.
\tag{7}
\]

On the other hand, for every \(m\geq2\), the actual Virasoro vector \(L_{-m}\mathbf1\) has

\[
H(L_{-m}\mathbf1,L_{-m}\mathbf1)
=
H(\mathbf1,L_mL_{-m}\mathbf1)
=\frac{c}{12}(m^3-m)>0.
\tag{8}
\]

Here \(c=24n>0\). Thus every grade in (5) contains both signs. Lemma 1 kills all those blocks, proving stabilization. \(\square\)

When \(H|_{V_1}\) is positive and \(r\geq2\), the statement is particularly simple:

\[
A_N^+\cong A_{r-1}(V)
\qquad(N\geq r).
\tag{9}
\]

If the first failure is in grade one, a negative-definite \(V_1\) can survive in (3), but every grade at least two is killed. If \(V_1\) itself is indefinite, only the vacuum block survives.

**Corollary 3.** For the fixed \(\phi\), the following are equivalent:

1. \(H\) is positive definite on \(V\).
2. The dimensions \(\dim_{\mathbb C}A_N^+\) are unbounded as \(N\to\infty\).
3. For arbitrarily large \(m\), a positive functional on some \(A_N(V)\), \(N\geq m\), is nonzero on the grade-\(m\) block.

If (1) holds, all blocks survive, and (8) ensures infinitely many nonzero grades. If (1) fails, Theorem 2 bounds every positive support. This criterion is weaker in its formulation than faithful positivity at every finite level; it still requires the same physical involution throughout.

In particular, an inverse system of positive vacuum functionals says nothing about (2) or (3). For every \(\phi\), the projection \(A_N(V)\to A_0(V)=\mathbb C\) gives a positive normalized functional. Those functionals are compatible with every map \(A_{N+1}\to A_N\), including when all their high-energy blocks have been discarded.

## Actual transition and positive extension

There is a finite enlargement which restores the signs relative to the vacuum. Put

\[
W_N=\bigoplus_{s=0}^N V_s
\]

and let \(P_s\) be its grade projections. Let \(\mathcal B_N\subseteq\operatorname{End}(W_N)\) be the algebra generated by the compressed actual VOA modes

\[
P_r a_{(k)}P_s,
\qquad 0\leq r,s\leq N,
\]

where \(a\) ranges over homogeneous states and \(k\in\mathbb Z\). Give it the adjoint for \(H|_{W_N}\).

**Proposition 4.** One has \(\mathcal B_N=\operatorname{End}(W_N)\). The prescribed higher Zhu algebra is its diagonal subalgebra. The vacuum functional on \(A_N(V)\) extends to a positive functional on \(\mathcal B_N\) if and only if \(H\) is positive definite on \(W_N\).

**Proof.** For \(v\in V_r\), the actual creator

\[
C_v=P_rv_{(-1)}P_0
\tag{10}
\]

sends \(\mathbf1\) to \(v\) and annihilates the other grades. Opposite modes supply its \(H\)-adjoint \(C_v^*\), which maps \(w\in V_r\) to \(H(v,w)\mathbf1\). Nondegeneracy of \(H|_{V_s}\) shows that the products \(C_vC_w^*\) span every rank-one map \(V_s\to V_r\). Thus they span \(\operatorname{End}(W_N)\). The adjoint of a compressed mode is a finite combination of opposite modes, so this is an actual star algebra.

If \(H|_{W_N}>0\), the vector functional \(x\mapsto H(\mathbf1,x\mathbf1)\) is a positive extension.

Conversely, let \(v\in V_r\), \(r\leq N\), have \(H(v,v)<0\). The creator (10) satisfies the exact finite relation

\[
C_v^*C_v=H(v,v)P_0.
\tag{11}
\]

Any positive extension \(\widetilde\ell\) of the normalized vacuum functional would then give

\[
0\leq\widetilde\ell(C_v^*C_v)
=H(v,v)\widetilde\ell(P_0)=H(v,v)<0,
\]

a contradiction. Since each grade is nondegenerate and the vacuum has positive norm, absence of negative vectors is exactly positive definiteness. \(\square\)

For a quasiprimary \(v\) of weight \(r\), the adjoint in this certificate is explicitly

\[
C_v^*
=
P_0\,(-1)^r\phi(v)_{(2r-1)}\,P_r.
\tag{12}
\]

Thus the obstruction uses an actual creation field and its actual opposite field, with no hypothetical representation or chosen positive matrix transpose. Its normalization is the original vacuum pairing.

Proposition 4 does not claim that compressed modes obey the uncompressed VOA relations after arbitrary intermediate energies are deleted. It identifies the finite algebra actually generated by those compressed operators. Equation (11) is literal on its stated source and does not use an omitted intermediate grade.

## An eligible realization of complete collapse

Let

\[
V=V_{E_8}\otimes V_{E_8}\otimes V_{E_8},
\]

with its usual positive invariant form \(H_0\), compatible conjugation \(\phi_0\), and total central charge \(24\). Let \(g\) exchange the first two factors. Since \(g^2=1\), \(g\phi_0=\phi_0g\), and \(g\) preserves every VOA product and the conformal vector,

\[
\phi=g\phi_0
\]

is another multiplicative conjugation. Its normalized invariant Hermitian form is

\[
H_\phi(u,v)=H_0(gu,v).
\tag{13}
\]

The weight-one space has dimension \(3\cdot248=744\). The symmetric first-two-factor subspace and the third factor give the \(+1\)-eigenspace of \(g\), of dimension \(496\); the antisymmetric first-two-factor subspace is its \(-1\)-eigenspace, of dimension \(248\). Therefore

\[
\operatorname{signature}(H_\phi|_{V_1})=(496,248).
\tag{14}
\]

Theorem 2 and Lemma 1 give

\[
\boxed{A_N^+\cong\mathbb C\qquad\text{for every }N\geq0.}
\tag{15}
\]

The only positive functionals on the prescribed \(A_N\) are nonnegative multiples of the vacuum projection.

For an \(H_0\)-unit vector \(e\in(V_{E_8})_1\), take

\[
v=e\otimes\mathbf1\otimes\mathbf1
-\mathbf1\otimes e\otimes\mathbf1.
\]

Then \(H_\phi(v,v)=-2\), so the actual operators in \(\mathcal B_1\) obey \(C_v^*C_v=-2P_0\). The compatible positive vacuum functionals on the whole Zhu tower cannot extend even to this first finite transition algebra.

This example preserves the eligible VOA, its rationality, holomorphicity, invariant bilinear form, energy spectrum and character. It changes only the multiplicative conjugation used to prescribe adjunction. It therefore disproves an automatic inference from that complex data and semisimplicity to positivity for an arbitrary compatible conjugation. It does not disprove existence of a good conjugation: \(\phi_0\) is one.

## Consequence for the research target

A finite-algebra unitarization route must obtain positive support in unbounded physical grades for one common multiplicative conjugation, or provide positive extensions across actual creation and annihilation maps. Positivity of the vacuum quotient, abstract \(C^*\)-algebra structures on the matrix blocks, and compatible positive functionals on the diagonal tower are all insufficient. The collapse can occur for an actual strongly rational holomorphic VOA.

The new statements are the support formula (3), permanent-tail obstruction (5), positive-quotient dichotomy, and finite transition extension criterion (11). They do not supply the required positive support universally. Even a successful unitarization theorem would still need an applicable arithmetic theorem; no VOA-to-TMF construction or universal Lin–Pei theorem is assumed here.

The specified divisibility remains unresolved.
