# Nonunitary extension obstruction

Research date: 2026-10-22. Status: a general obstruction to constructing a target VOA from rational nonunitary factors; the Lin–Pei proposition remains unresolved. The argument below is complete at the level of the cited modular-transformation results, and has not been assigned a separate independent review.

The target is the full strongly rational holomorphic complex VOA class in the [problem statement](../input/01-lin-pei-divisibility.md). A modular category with a Lagrangian algebra is insufficient to construct a counterexample: the grading of an actual extension is constrained more strongly than its twists modulo integers. In fact, every strongly rational conformal base of a target VOA has nonnegative irreducible conformal weights and a positive vacuum column in its modular \(S\)-matrix. This rules out a broad nonunitary gluing mechanism without testing divisibility family by family.

## Conformal subalgebra theorem

**Proposition.** Let \(A\hookrightarrow V\) be an inclusion of strongly rational VOAs with the same conformal vector, and suppose \(V\) is holomorphic. Write \(A=M_0,M_1,\ldots,M_r\) for the irreducible \(A\)-modules, \(h_i\) for their lowest conformal weights, and \(S\) for the genus-one modular \(S\)-matrix of \(A\). Then

\[
 h_i\geq0\quad\text{for all }i,
 \qquad S_{i0}>0\quad\text{for all }i.
\]

Consequently \(c_{\mathrm{eff}}(A)=c(A)=c(V)\), and the canonical spherical dimensions of all simple objects of \(\operatorname{Rep}(A)\) equal their Frobenius–Perron dimensions. In particular \(\operatorname{Rep}(A)\) is pseudounitary.

Here strongly rational has exactly the five properties fixed in the input. Neither VOA unitarity nor strict positivity of all nonvacuum module weights is a hypothesis or a conclusion. The central charge need not be a multiple of \(24\).

**Source input.** [Dong–Lin–Ng, *Congruence property in conformal field theory*, Algebra & Number Theory 9 (2015), 2121–2166](https://msp.org/ant/2015/9-9/ant-v9-n9-p03-s.pdf), use hypotheses (V1),(V2) matching these strong-rationality assumptions. Their Corollary 3.6 proves that the native genus-one \(S\)-matrix is unitary. Proposition 3.8 proves that the extension multiplicity matrix commutes with the modular representation. Its proof uses all genus-one trace functions, so it does not require linear independence of ordinary characters. Theorem 3.10 identifies the native and normalized categorical \(S\)-matrices up to one common sign.

**Proof.** Rationality gives an \(A\)-module decomposition

\[
 V\cong\bigoplus_{i=0}^r b_iM_i,
 \qquad b_i\in\mathbb Z_{\geq0},\qquad b_0=1.
\]

Each multiplicity is finite: a copy of \(M_i\) contributes a nonzero lowest-weight space to the finite-dimensional conformal weight space \(V_{h_i}\). Since the conformal vectors agree, a summand with \(h_i<0\), or with nonintegral \(h_i\), cannot occur. If \(i\ne0\) and \(h_i=0\), it also cannot occur because \(V_0=\mathbb C\mathbf1\) is already supplied by \(M_0=A\). Thus

\[
 b_i>0\quad\Longrightarrow\quad
 \bigl(i=0\text{ or }h_i\in\mathbb Z_{>0}\bigr).
 \tag{1}
\]

Holomorphicity makes the extension modular invariant the rank-one matrix

\[
 X=bb^{\mathsf T},\qquad SX=XS.
 \tag{2}
\]

By [Gannon, *Comments on nonunitary conformal field theories*, arXiv:hep-th/0305070v1, §3, equation (8) and Fact 2](https://arxiv.org/html/hep-th/0305070v1), there is a unique label \(o\) such that \(S_{io}>0\) for every \(i\), and \(h_o=\min_i h_i\). This assertion does not assume the Galois shuffle property or uniqueness of the module of minimal conformal weight. Its elementary ingredients are recalled below.

Taking the \((o,o)\)-entry of \(X=SXS^\dagger\), and using symmetry of \(S\), gives

\[
 b_o^2
 =\left|\sum_i S_{oi}b_i\right|^2>0.
 \tag{3}
\]

Every term in the sum is nonnegative, and its \(i=0\) term is strictly positive. Hence \(b_o>0\). Since \(h_o\leq h_0=0\), equation (1) forces \(o=0\). It follows at once that \(h_i\geq0\) and \(S_{i0}>0\) for all \(i\).

The effective central charge is \(c(A)-24\min_i h_i=c(A)\). The categorical dimension of \(M_i\) is \(S_{i0}/S_{00}\), since the common normalization sign cancels. The positive vacuum column is the common Perron–Frobenius eigenvector of the fusion matrices, so these dimensions are their Perron–Frobenius eigenvalues. Their squared sum therefore equals the Frobenius–Perron dimension of the category. This is pseudounitarity. \(\square\)

## Minimal column argument

The unique positive column need not be the unique minimal-weight module. Gannon obtains the column using Perron–Frobenius for a positive weighted sum of fusion matrices, together with \(S\chi(i)=\chi(i)\) to fix its sign. To handle degeneracy, put \(h=\min_i h_i\), and define \(v_i=\dim(M_i)_{h_i}\) when \(h_i=h\), and \(v_i=0\) otherwise. Character positivity gives

\[
 w:=Sv
 =\lim_{t\downarrow0}
 e^{-2\pi(c/24-h)/t}\bigl(\chi_{M_i}(it)\bigr)_i
 \quad\text{is componentwise nonnegative}.
\]

Since \(S\) is invertible, \(w\ne0\). If \(h_o>h\), unitarity would give

\[
 \langle S_{\bullet o},w\rangle=v_o=0,
\]

contradicting the positivity of \(S_{\bullet o}\) and nonnegativity of \(w\). Thus \(h_o=h\). This avoids assuming a nonzero leading coefficient in the vacuum high-temperature asymptotic, where contributions from degenerate lowest-weight modules could initially cancel.

## Tensor and mirror consequence

Suppose a target \(V\) has a strongly rational full conformal tensor subalgebra

\[
 A=U_1\otimes\cdots\otimes U_s.
\]

The irreducible \(A\)-modules are tensor products, so

\[
 \min h(A)=\sum_{a=1}^s\min h(U_a).
\]

Every term is at most zero because each factor has its vacuum module of weight zero. The proposition says the sum is zero. Therefore every factor has minimum weight zero, and no factor has a negative-weight irreducible module. The categorical dimensions also factor; taking vacuum objects in all but one factor shows that each factor's canonical categorical dimensions are positive. Thus each factor's representation category is pseudounitary.

This excludes using a nonunitary Virasoro minimal model as one factor in any such construction. Its minimum conformal weight is
\[
 h_{\min}(M(p,q))=\frac{1-(p-q)^2}{4pq}<0
 \qquad\text{when }|p-q|>1.
\]
More generally the theorem excludes every proposed rational factor with \(h_{\min}<0\), or with a nonpseudounitary representation category. For minimal \(W\)-models, this is a criterion on the actual conformal weights or canonical categorical dimensions; no assertion that every nonunitary \(W\)-algebra fails it is needed.

Tensoring a forbidden factor with a unitary theory, or with a previously known holomorphic theory, cannot repair the obstruction. The extra factor still has a vacuum module of lowest weight zero, so the tensor product still has a negative-weight module. Increasing the total central charge does not change this conclusion.

The same conclusion applies to an exotic non-PCT-invariant subalgebra \(U\subset V\) when its commutant \(W\) is strongly rational and \(U\otimes W\hookrightarrow V\) is full conformal. No compatibility with an ambient Hermitian form was used. If the commutant or the full tensor product lacks the required rationality or grading properties, this theorem is inapplicable; that omission cannot be replaced by categorical analogy.

## Gluing theorem

[Creutzig–Kanade–McRae, *Gluing Vertex Algebras*, arXiv:1906.00119v2, Theorem 5.10 and Corollary 5.13](https://arxiv.org/html/1906.00119v2) give the relevant construction mechanism. Given actual self-contragredient VOAs \(U,W\) and the required braid-reversed equivalence of their module categories, the canonical object

\[
 D=\bigoplus_i M_i'\otimes F(M_i)
\]

has a simple conformal vertex-algebra extension structure under the stated rigidity and twist conditions. Their strong-rationality conclusion additionally requires that the extension be of CFT type.

For a full ribbon equivalence, the canonical diagonal algebra is Lagrangian; see [Davydov–Müger–Nikshych–Ostrik, arXiv:1009.2117v2, §4.2 and Corollary 3.32](https://arxiv.org/html/1009.2117v2). Its trivial local-module category is the categorical reason to expect holomorphicity once it is realized as an eligible VOA extension. The condition on twists only controls

\[
 h(M_i)+h(F(M_i))\pmod{\mathbb Z}.
\]

For the actual direct sum to be of CFT type, every nonvacuum summand must instead have strictly positive integral lowest weight, while the vacuum summand occurs once. Those inequalities are extra realization data. If either factor violates the tensor consequence above, a full holomorphic strongly rational CFT-type realization is impossible, even though the abstract canonical algebra exists.

In particular, the double \(\mathcal C\boxtimes\mathcal C^{\mathrm{rev}}\) of a nonpseudounitary modular category always has its abstract canonical algebra, but that fact does not construct a target VOA. A positive-grading realization would contradict the conformal subalgebra theorem. The obstruction is to the complete VOA realization, not to the existence of the abstract algebra object.

## Remaining scope

Pseudounitarity concerns dimensions in a finite tensor category. It does not furnish a positive multiplicative conjugation on the infinite-dimensional VOA. The proposition therefore does not close the unitarity gap. Taking \(A=V\) only recovers the already trivial category of a holomorphic VOA. Other zero-weight irreducible \(A\)-modules are not excluded if they do not occur in \(V\).

The [field-automorphism argument](unitarity-reduction.md#field-automorphism) already rules out changing a known character through scalar transport of an actual VOA. A Galois shuffle of modular data is a different operation; it provides neither the required positive grading nor new structure constants. Likewise, the [conformal-vector obstruction](unitarity-reduction.md#conformal-vector-change) prevents repairing a shifted construction merely by choosing a different strong-CFT conformal vector on the same vertex algebra.

No actual strongly rational holomorphic nonunitary counterexample was obtained. The extension route is now sharply constrained: a useful construction must start with an actual rational base whose irreducible conformal weights are nonnegative and whose canonical representation category is pseudounitary, and must still produce a CFT-type holomorphic extension. No theorem found here promotes these necessary properties to VOA unitarity or to a new character violating Lin–Pei.
