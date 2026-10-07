# Holomorphic extension positivity

Status: proved; author readback and root's sole independent whole-proof review passed. This note strengthens the [nonunitary diagonal obstruction](nonunitary-diagonal-obstruction.md) using its frozen least-weight lemma. The [entry](../ENTRY.md) and [fixed problem](../input/problem.md) govern its application to the universal research objective.

An actual finite conformal extension to a strongly rational holomorphic VOA of CFT type forces nonnegative simple-module weights and positive canonical categorical dimensions in the strongly rational subalgebra. Thus the full diagonal and ribbon-mirror hypotheses can be removed from the previous construction obstruction. This proves neither VOA unitarity nor strict positivity of every nonvacuum module weight.

## Theorem

Let \(U\subset V\) be an actual conformal inclusion of strongly rational VOAs, with \(V\) holomorphic, and suppose \(V\) is a finite extension of \(U\). Here strong rationality includes CFT type and self-contragredience but imposes no sign condition on simple-module weights. For every simple \(U\)-module \(U_i\), its lowest conformal weight \(h_i\) and its dimension \(d_i\) for the canonical ribbon structure satisfy

\[
h_i\ge0,
\qquad
d_i=\operatorname{FPdim}(U_i)>0.
\tag{1}
\]

There is no restriction on the central charge beyond the stated hypotheses.

## Branching matrix

Write the actual restriction and its branching vector as

\[
V\mathord\downarrow_U=\bigoplus_{i\in I}m_iU_i,
\qquad
m=(m_i)_{i\in I},
\qquad
m_i\in\mathbb Z_{\ge0},
\qquad m_0=1.
\tag{2}
\]

The vacuum occurs at least once through the inclusion. A second copy would contribute a second independent weight-zero vector to \(V\), so its multiplicity is exactly one. If \(m_i>0\), the conformal inclusion identifies the lowest-weight space of that summand with a nonzero space in \(V\); consequently \(h_i\ge0\). If in addition \(i\ne0\) and \(h_i=0\), the same unique-vacuum condition is violated.

Let \(S\) be the actual genus-one modular matrix of \(U\). The new input is [Dong–Lin–Ng, Proposition 3.8](https://arxiv.org/pdf/1201.6644v7#page=18). For an actual extension between VOAs satisfying their assumptions (V1) and (V2), the matrix obtained by summing the outer products of the branching vectors of all simple extension modules commutes with the modular representation. These assumptions are precisely the strong rationality properties used here, with no positivity requirement on module conformal weights. Since \(V\) is holomorphic, it has only one simple module, and this matrix becomes

\[
X=mm^T,
\qquad SX=XS.
\tag{3}
\]

The source proves this through trace functions with arbitrary insertions and higher Zhu algebras. In particular, (3) remains valid when distinct simple \(U\)-modules have linearly dependent scalar characters. It is not inferred merely by comparing coefficients in the single vacuum character identity.

The image of \(X\) is the line \(\mathbb C m\). Equation (3) and invertibility of \(S\) show that this line is preserved, so

\[
Sm=\lambda m,
\qquad \lambda\ne0,
\qquad \lambda^4=1.
\tag{4}
\]

The last identity follows from \(S^2=C\), with \(C\) the charge-conjugation permutation matrix, and hence \(S^4=1\). No positivity of the canonical categorical dimensions has been used.

## Minimum-weight support

Apply the [least-weight lemma](nonunitary-diagonal-obstruction.md#least-weight-lemma) to \(U\). Let \(p_i=\operatorname{FPdim}(U_i)>0\). The lemma gives a unique Frobenius–Perron column label \(o\) with

\[
h_o=\min_i h_i,
\qquad o=o^*,
\qquad S_{0o}>0,
\qquad S_{io}=S_{0o}p_i.
\tag{5}
\]

That lemma already permits several modules of minimum conformal weight; no uniqueness assumption is added here.

Take component \(o\) of (4) and use symmetry of \(S\). Then

\[
\lambda m_o
=(Sm)_o
=S_{0o}\sum_{i\in I}p_i m_i
>0.
\tag{6}
\]

The strict inequality holds because \(m_0=1\), all \(m_i\ge0\), and every \(p_i>0\). Thus \(m_o>0\), and \(\lambda\) is positive real. Equation (4) then gives \(\lambda=1\). In particular, the Frobenius–Perron minimum-weight module is forced to occur in the actual extension, even if the branching support is a proper subset of the simple modules.

Because the vacuum module has weight zero, \(h_o\le0\). Because \(m_o>0\), the extension's nonnegative grading gives \(h_o\ge0\). Hence \(h_o=0\), and all \(h_i\ge0\). If \(o\ne0\), its positive multiplicity would supply an extra weight-zero space in addition to the vacuum copy in (2). Therefore \(o=0\).

Finally, (5) becomes \(S_{i0}/S_{00}=p_i\). [Dong–Lin–Ng, Theorem 3.10(i)](https://arxiv.org/pdf/1201.6644v7#page=19), identifies these ratios with the dimensions for the canonical ribbon structure; its possible global sign cancels in the ratio. This proves (1).

## Tensor factor

Suppose now that the inclusion is \(U=A\otimes B\subset V\), where \(A\) and \(B\) are strongly rational and the actual extension is finite, conformal, strongly rational, holomorphic, and of CFT type. The tensor product is strongly rational, with simple modules \(A_i\otimes B_j\). Apply the theorem and then specialize to the modules \(A_i\otimes B_0\) and \(A_0\otimes B_j\). Their conformal weights and canonical dimensions are those of the nonvacuum factor, because the vacuum weight is zero and its dimension is one. Thus

\[
h_A(i)\ge0,
\quad d_A(i)=\operatorname{FPdim}(A_i)>0,
\qquad
h_B(j)\ge0,
\quad d_B(j)=\operatorname{FPdim}(B_j)>0.
\tag{7}
\]

The extension may have arbitrary nonnegative branching multiplicities and arbitrary support. Neither a full diagonal decomposition nor a ribbon-reverse equivalence between the factors is needed. The inclusion need not present \(A\) and \(B\) as mutual commutants.

## Construction consequence

Partial branching does not evade the obstruction for a strongly rational factor with a negative simple-module conformal weight or with canonical dimensions differing from Frobenius–Perron dimensions. In particular, the negative-weight nonunitary minimal models excluded by the previous note remain excluded with any strongly rational partner in this more general finite conformal holomorphic-extension setting. No additional classification of minimal-model parameters is required.

The remaining possibility is narrower: a nonunitary factor whose simple-module weights are all nonnegative and whose canonical categorical dimensions are all positive is not excluded. The theorem also says nothing about a nonrational partner, a nonconformal embedding, or an extension failing the stated regularity and CFT hypotheses. It does not prove that all possible nonunitary constructions are exhausted.

Vacuum-character positivity alone would leave open cancellations among leading modular coefficients. The actual extension matrix (3), together with the positive Frobenius–Perron column, supplies the missing support statement (6). The conclusion therefore uses genuine extension structure and is not a theorem about arbitrary formal character polynomials or abstract modular data without a VOA realization.

## Review

The author read Proposition 3.8 and its complete proof in the original source, checked its assumptions against the theorem, and checked all seven displayed equations. The argument uses the already reviewed least-weight lemma as an input. Author whole-file readback is complete; no numerical test is needed for the finite-dimensional linear-algebra argument. No canonical-output edit or commit was made.

Root completed the sole independent whole-proof review, reading all seven equations and the full source proof of Proposition 3.8. The branching matrix remains valid with dependent scalar characters; its invariant line, the positive Frobenius–Perron component, the forced actual minimum-weight summand, and the unique-vacuum conclusion all pass. The tensor-factor consequence and the retained limits concerning unitarity and strict positivity also pass. No mathematical correction was required.
