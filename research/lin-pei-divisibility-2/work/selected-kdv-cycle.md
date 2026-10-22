# A Zhu primitive for the selected trace

Status: an exact transgression formula converts any actual Zhu presentation of the conformal vector into an Euler-weighted sum of balanced nonzero-mode products. Its quasiprimary form gives a finite arithmetic certificate that permits fractional Zhu coefficients, rather than assuming an integral presentation of \(\omega\). The certificate is sufficient when it exists; its universal realization is excluded by the later result linked below. A concrete circle product also shows why a Zhu boundary is not automatically a cyclic boundary of the physical zero-mode algebra. This advances the OPE formulation of the selected KdV trace; it does not prove its integrality.

The later [secondary-trace analysis](zhu-secondary-trace.md#a-coefficientwise-certificate-affects-lower-grades) proves that this coefficientwise certificate cannot be universal: it would force false lower-grade divisibility on an inherited actual target. The formulas and conditional certificate below remain valid. A universal argument must instead use grade-dependent cancellation or another selected refinement.

The [entry](../ENTRY.md) was reread in full, and the clean worktree at `6564328` inspected. The [selected KdV trace](zero-mode-arithmetic.md#the-natural-kdv-normalization) and its arithmetic equivalence are accepted without repeating those calculations. The full nonunitary VOA class remains in scope.

## The actual primitive

For homogeneous \(a\in V_h\), the ordinary Zhu circle product is

\[
a\circ b=\operatorname{Res}_z\frac{(1+z)^h}{z^2}Y(a,z)b
=\sum_{i=0}^{h}\binom hi a_{i-2}b.
\tag{1}
\]

For a strongly rational holomorphic VOA, \(A(V)=\mathbb C\), and \(\omega\) maps to zero because it acts as zero on the vacuum top level. Hence there is a finite actual state identity

\[
\omega=\sum_i\lambda_i a_i\circ b_i.
\tag{2}
\]

This is a primitive in the ordinary Zhu presentation. It is not yet a closed elliptic chiral cycle, an integral primitive, or a physical commutator identity. The existence assertion uses only the definition of \(O(V)\) and the known zeroth Zhu algebra. The usual correspondence is in [Dong–Li–Mason, *Vertex operator algebras and associative algebras*, §3–4](https://arxiv.org/html/q-alg/9612010v2#S3).

One may take (2) over a field of definition of the VOA: a finite linear system witnessing membership in the circle span stays solvable over the base field if it is solvable after extension to \(\mathbb C\). In a fixed local model its coefficients may nevertheless have denominators at two or three.

A presentation using only vacuum Virasoro states is impossible. The vacuum Virasoro subalgebra at \(c=24n>1\) is the universal simple vacuum algebra. On the highest-weight line of any of its positive-weight Verma modules, every Zhu circle product acts by zero, while \(\omega\) acts by the nonzero highest weight. Thus (2) necessarily uses vertex products outside the vacuum Virasoro subalgebra. It is a universal source of genuine non-Virasoro OPE data, although its arithmetic normalization is not supplied by holomorphy.

## Circle transgression

For homogeneous \(a\in V_h\), use energy-shift notation

\[
A_s=a_{h-1-s},
\qquad A_s:V_m\longrightarrow V_{m+s}.
\tag{3}
\]

For \(b\in V_k\), use \(B_s=b_{k-1-s}\). Then

\[
\boxed{o(a\circ b)
=\sum_{s\geq1}s\bigl(A_sB_{-s}-B_sA_{-s}\bigr).}
\tag{4}
\]

The sum is locally finite because the rightmost factor lowers the grade by \(s\). The zero mode on the left is extended linearly over the different ordinary weights in (1).

**Derivation.** In the mode iterate identity, put \(m=i-2\) and \(j=h+k-i\), so that

\[
(a_m b)_j
=\sum_{r\geq0}(-1)^r\binom mr
\bigl(a_{m-r}b_{j+r}-(-1)^m b_{m+j-r}a_r\bigr).
\tag{5}
\]

The first ordering has shift \(s=h+1-i+r\). Summing its coefficients over \(i\) gives the generating series

\[
\sum_{i=0}^h\binom hi x^{h+1-i}(1-x)^{i-2}
=\frac{x}{(1-x)^2}
=\sum_{s\geq1}s x^s.
\tag{6}
\]

For the other ordering, the coefficient of a fixed \(r\) uses

\[
\sum_{i=0}^h(-1)^i\binom hi\binom{i-2}{r}
=(-1)^h\binom{-2}{r-h},
\tag{7}
\]

with the right side zero for \(r<h\). Since \(\binom{-2}{r-h}=(-1)^{r-h}(r-h+1)\), its resulting coefficient is \(-s\) for \(s=r-h+1\geq1\). This proves (4).

Applying (4) to (2), then taking the trace on the critical grade, gives the exact finite formula

\[
\boxed{
n d_n=\sum_i\lambda_i\sum_{s=1}^{n}s\,
\operatorname{Tr}_{V_n}
\bigl(A_{i,s}B_{i,-s}-B_{i,s}A_{i,-s}\bigr).
}
\tag{8}
\]

Each product factors through \(V_{n-s}\). Rectangular cyclicity moves it to that lower grade, but does not turn the displayed difference into a commutator on a single space. That distinction is essential to the arithmetic question.

## Quasiprimary coordinates

Put \(T=L(-1)\). The algebraic Möbius decomposition allows the finite inputs in (2) to be expanded as descendants of quasiprimary states. Consider one pair

\[
a=T^r u,\qquad b=T^t v,
\qquad
u\in\ker L(1)\cap V_h,\quad
v\in\ker L(1)\cap V_k,
\quad h,k>0.
\tag{9}
\]

Vacuum input terms have zero zero-mode action and can be omitted from the trace formula. Let \(U_s=u_{h-1-s}\) and \(V_s=v_{k-1-s}\). Translation gives

\[
A_s=(-1)^r(h-s)_rU_s,
\qquad
B_s=(-1)^t(k-s)_tV_s,
\tag{10}
\]

where \((x)_r=x(x+1)\cdots(x+r-1)\).

The invariant symmetric bilinear form, not a Hermitian form, gives

\[
U_s^*=(-1)^hU_{-s},\qquad V_s^*=(-1)^kV_{-s},
\]

and therefore

\[
\operatorname{Tr}_{V_n}(V_sU_{-s})
=(-1)^{h+k}\operatorname{Tr}_{V_n}(U_sV_{-s}).
\tag{11}
\]

Substitution in (4) yields

\[
\operatorname{Tr}_{V_n}o((T^ru)\circ(T^tv))
=\sum_{s=1}^{n}Q_{h,k,r,t}(s)\,
\operatorname{Tr}_{V_n}(U_sV_{-s}),
\tag{12}
\]

with the explicit integer polynomial

\[
\boxed{
Q_{h,k,r,t}(s)=(-1)^{r+t}s
\left[(h-s)_r(k+s)_t
-(-1)^{h+k}(h+s)_r(k-s)_t\right].
}
\tag{13}
\]

If \(P(s)=(h-s)_r(k+s)_t\), the bracket in (13) is \(P(s)-(-1)^{h+k}P(-s)\). It selects one parity of an integer polynomial and doubles its coefficients. In particular,

\[
\boxed{
Q_{h,k,r,t}\in
\begin{cases}
2s^2\mathbb Z[s^2],&h+k\text{ even},\\
2s\mathbb Z[s^2],&h+k\text{ odd}.
\end{cases}}
\tag{14}
\]

For \(r=t=0\), same-parity quasiprimary pairs contribute zero trace, while opposite-parity pairs have coefficient \(2s\). Higher derivatives retain exact extra divisibility through (13); merely raising their weights does not authorize discarding the accompanying denominators in a Zhu presentation.

## A finite arithmetic certificate

Fix one of the mode-closed DVR models \(M\) allowed by the inherited [local conformal-model theorem](../../lin-pei-divisibility/work/local-conformal-model.md). Write its coefficient DVR as \(A\), with fraction field \(K\), and let its residue characteristic be \(p\in\{2,3\}\). Its graded pieces are finite free of the original dimensions. Neither a perfect invariant pairing nor good reduced representation theory is assumed.

Every finite field-level presentation can be expanded into pairs (9). By rescaling the finitely many quasiprimary inputs and absorbing their scale factors into the coefficients, write

\[
\omega=w+\sum_{i=1}^N\lambda_i
(T^{r_i}u_i)\circ(T^{t_i}v_i),
\qquad u_i,v_i\in M,
\qquad\lambda_i\in K,
\tag{15}
\]

where \(w\) is a finite combination of vacuum-input circle products and \(o(w)=0\). Explicitly, \(a\circ\mathbf1=Ta+h a\) for \(a\in V_h\), while \(\mathbf1\circ b=0\). This use of quasiprimary coordinates is over characteristic zero; no claim that the quasiprimary projection preserves \(M\) is made. The rescaling step accounts for any resulting denominators.

Mode closure ensures that

\[
\tau_{i,s}:=\operatorname{Tr}_{V_n}(U_{i,s}V_{i,-s})\in A.
\tag{16}
\]

Moreover \(\tau_{i,s}=0\) if \(V_{n-s}=0\). Hence the following is a sufficient, finite, coefficientwise certificate:

\[
\boxed{
\frac{\lambda_iQ_{h_i,k_i,r_i,t_i}(s)}{12}\in A
\quad
\text{for every }i\text{ and every }1\leq s\leq n
\text{ with }V_{n-s}\ne0.
}
\tag{17}
\]

Under (17), equations (8), (12), and (16) imply

\[
\frac{n d_n}{12}\in A.
\tag{18}
\]

Applying this at both primes proves the required integrality of the selected critical KdV trace, using its already established fractional-part identity. The certificate does not require integral matrices for the normalized KdV charge or integral values of \(\beta\) on all moments.

Condition (17) explicitly permits \(\lambda_i\notin A\). A polynomial \(Q_i(s)\) with enough divisibility can absorb a necessary denominator of the Zhu primitive. This is why the criterion is not excluded merely by failure of an integral presentation of \(\omega\).

It can be expressed as a finite lattice-membership problem before computing the mixed traces. For a fixed finite list of descendant pairs, put

\[
q_i=\min_{\substack{1\leq s\leq n\\V_{n-s}\ne0\\Q_i(s)\ne0}}
v_A(Q_i(s)),
\qquad
J_i=\{\lambda\in K:v_A(\lambda)\geq v_A(12)-q_i\}.
\tag{19}
\]

If every relevant \(Q_i(s)\) is zero, put \(J_i=K\). Let \(O_{\mathrm{vac}}\) be the field span of the vacuum-input circle products. The coefficientwise certificate is exactly a presentation of the class of \(\omega\) in \(V_K/O_{\mathrm{vac}}\) lying in the image of \(\bigoplus_iJ_i\) under the circle-product map for that list. The ideals \(J_i\) may be fractional. In a ramified DVR the valuations in (19) are uniformizer valuations, so \(v_A(p)\) is retained; reducing modulo the residue field alone would not suffice.

This is a sufficient certificate, not a necessary condition for Lin–Pei. Actual cancellation among the \(\tau_{i,s}\) may establish integrality even when (17) fails. Nor does holomorphy establish the required lattice membership. Its ordinary conclusion is only the field-level presentation (15). The [ordinary-circle defect](integral-zhu-defect.md) obstructs an integral primitive using only circle products at two. That theorem does not determine the torsion after additional native divided-translation relations are imposed.

## A Zhu boundary need not be a cyclic boundary

There is an exact countertest inside every target VOA. Take \(u=v=\omega\), \(h=k=2\), \(r=1\), and \(t=0\) in (13). Then \(Q(s)=2s^2\), and in fact the operator identity is

\[
\boxed{
o((T\omega)\circ\omega)
=2\sum_{s\geq1}s^2L(-s)L(s).
}
\tag{20}
\]

On \(V_2\), only \(s=1,2\) contribute. Rectangular trace cyclicity gives

\[
\operatorname{Tr}_{V_2}L(-1)L(1)=2d_1,
\qquad
\operatorname{Tr}_{V_2}L(-2)L(2)=\frac c2,
\]

so

\[
\boxed{\operatorname{Tr}_{V_2}o((T\omega)\circ\omega)
=4d_1+4c\ne0.}
\tag{21}
\]

The state \((T\omega)\circ\omega\) belongs to \(O(V)\), but its actual zero mode has a nonzero physical graded trace. It therefore is not a sum of commutators in \(\mathcal Z(V)\). A proposed cyclic transgression must retain the balanced-mode contribution (4); it cannot simply declare ordinary Zhu boundaries to be physical trace boundaries.

## Remaining OPE input

Holomorphy provides a genuine finite primitive using non-Virasoro products. Equations (4) and (13) describe exactly how that primitive enters the critical first trace. Certificate (17) can be used where it exists, but the later counterexample excludes it for the full target class. A universal argument needs a weaker integral cancellation in the actual mixed traces or another selected refinement. The field-level Zhu relation, transpose symmetry, and local mode-closed models do not presently supply that control.

No global elliptic lift of the primitive or nonvacuum differential proving the selected trace integral has been constructed. The formulas above specify a concrete nonzero-mode route and its required denominators without imposing the already disproved stronger integral-character or integral-KdV-operator conditions.
