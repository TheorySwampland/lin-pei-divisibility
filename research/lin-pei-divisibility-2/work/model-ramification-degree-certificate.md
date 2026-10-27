# Model ramification degree certificate

Research continuation from synchronized commit `3e3b2d6`. The [entry](../ENTRY.md) and current next step were reread. The finite exact state-rescaling criterion admits an explicit bound on the ramification needed for a feasible construction. The bound depends on the integer multiplicity matrix of the chosen actual words and tests; the sizes of their coefficient valuations affect the scaling numerators but not this denominator bound.

The resulting model is normalized, positive-coordinate-stable and has finite integral full \(C_2\). Full negative-coordinate stability remains conditional on the additional actual certificate supplied for that model. In particular, choosing a new small-denominator feasible point does not preserve an unrecorded all-height residual property of a different feasible point.

## Finite actual constraint matrix

Use the actual strong generators, complete finite strong-word columns, full negative-product columns and exact minors of the [determinant state-rescaling criterion](determinant-state-rescaling.md). Fix the original conformal generator with scaling parameter zero. After eliminating this parameter, let

\[
\lambda=(\lambda_1,\ldots,\lambda_t)\in\mathbb R^t
\tag{1}
\]

be the remaining scaling parameters. The specified singular products, positive-coordinate images and primitive power witnesses have a simultaneous exact feasibility set

\[
\mathcal F=\bigcup_{\sigma\in\Sigma}P_\sigma,
\qquad
P_\sigma=\{\lambda:A_\sigma\lambda\le b_\sigma\},
\tag{2}
\]

where every \(A_\sigma\) and \(b_\sigma\) is integral. Indeed, a row is the difference of two sums of integer word multiplicities, and its constant is the difference of two valuations in the original DVR. All cancellations in the actual state determinants are evaluated before these valuations are taken. The finite coefficientwise expansion of a chosen witness is not substituted for the exact membership test.

Additional integral affine equalities or weak inequalities can be included in (2). An equality is represented by its two opposite inequalities. Any failed rational-span test still makes the construction infeasible and is not repaired by the argument below.

For an integer matrix \(A\) with \(t\) columns, define

\[
\Delta(A)
=\max\left(\{1\}\cup
\{|\det A_{I,J}|:
1\le |I|=|J|\le t,\ \det A_{I,J}\ne0\}\right).
\tag{3}
\]

This uses all square minors, including smaller minors when the row rank is less than \(t\). Put \(\Delta(A)=1\) if there are no nonzero minors.

## A bounded-denominator feasible point

**Lemma.** If \(A\lambda\le b\), with integral \(A,b\), has a real solution, it has a rational solution whose common denominator divides a nonzero square minor of \(A\), or is one. In particular some common denominator \(e\) satisfies

\[
1\le e\le\Delta(A).
\tag{4}
\]

**Proof.** Write \(\lambda=x^+-x^-\) and introduce nonnegative slack coordinates. The system becomes

\[
Bz=b,
\qquad z\ge0,
\qquad B=(A\ -A\ I_m),
\tag{5}
\]

where \(m\) is the number of inequalities. Among its feasible points choose one with the fewest nonzero coordinates. The columns in its support are linearly independent. Otherwise a nonzero relation among those columns could be given a sign with at least one positive coefficient; subtract the largest admissible nonnegative multiple of that relation. All coordinates remain nonnegative and at least one positive coordinate becomes zero, a contradiction.

The slack columns make \(B\) have row rank \(m\). Extend the independent support to an \(m\)-column basis \(B_J\), assigning zero to the additional coordinates. Cramer's rule now writes every coordinate as an integer divided by \(\det B_J\). Expanding this determinant along its selected identity columns leaves, up to sign, a square minor of the remaining columns of \((A\ -A)\). A nonzero determinant cannot use both a column of \(A\) and its negative. Thus \(|\det B_J|\) is the absolute value of a square minor of \(A\), or is one if only identity columns remain. Subtracting \(x^-\) from \(x^+\) preserves the denominator bound. This proof also covers a feasible polyhedron with lineality or no vertex in its original coordinates. \(\square\)

Apply the lemma to any nonempty branch of (2). Therefore

\[
\boxed{
\mathcal F\ne\varnothing
\quad\Longrightarrow\quad
\exists\lambda\in\mathcal F\cap\mathbb Q^t,
\quad e\lambda\in\mathbb Z^t,
\quad 1\le e\le D_{\rm fin},
\qquad
D_{\rm fin}=\max_{\sigma\in\Sigma}\Delta(A_\sigma).
}
\tag{6}
\]

One need not enumerate the branches merely to bound the denominator. Form the finite matrix \(A_{\rm all}\) whose rows are every possible old-minor minus new-minor multiplicity row, together with all additional affine constraints. Every branch uses a subset of these rows, so \(D_{\rm fin}\le\Delta(A_{\rm all})\).

For a coarser bound, if \(t\ge1\) and every row entry has absolute value at most \(C\), Hadamard's inequality gives

\[
\Delta(A_{\rm all})
\le\left\lceil(\sqrt t\,\max(1,C))^t\right\rceil.
\tag{7}
\]

For \(t=0\), there is no scaling choice and no ramification is needed. Bounds (6)–(7) are finite bounds for the supplied actual data, not bounds depending only on the generic VOA's central charge or character.

## Actual realization with bounded total degree

Let \(R\) have fraction field \(F\) and uniformizer \(\pi\). For the integer \(e\) in (6), take

\[
S=R[\varpi],
\qquad \varpi^e=\pi.
\tag{8}
\]

The polynomial \(X^e-\pi\) is Eisenstein. Its quotient is a DVR: it is a finite local domain over \(R\), its maximal ideal is generated by \(\varpi\), and its residue field is the original residue field. Its fraction field has total degree \(e\) over \(F\). For \(e=1\), use \(S=R\).

Scale the original nonconformal states by the integer powers \(\varpi^{e\lambda_i}\), retaining the original conformal state. Every exact minor valuation and affine multiplicity term is multiplied by \(e\), so all specified membership tests remain true. The existing determinant construction gives an actual normalized ordinary strongly generated vertex order \(M\) over \(S\), with the supplied positive coordinates and Hasse translations, and

\[
\boxed{
M/\mathcal C_2(M)\text{ finite over }S,
\qquad
[\operatorname{Frac}(S):F]\le D_{\rm fin}.
}
\tag{9}
\]

No unramified extension is required for this realization. If \(L_i\) and \(h_i\) are the primitive powers and generator weights in the finite test, the same explicit bounds remain

\[
\operatorname{gen}_S(M/\mathcal C_2(M))\le\prod_iL_i,
\qquad
(M/\mathcal C_2(M))_h=0
\quad\left(h>\sum_i(L_i-1)h_i\right).
\tag{10}
\]

The right-hand constants \(b_\sigma\) can make the integers \(e\lambda_i\) large. Thus a bounded extension degree does not bound the scaling costs, Gram exponents or original dual-source clearing factors. The theorem changes none of those records.

## Finite strict conditions

A finite list of strict affine valuation conditions can also be retained. For a branch with weak conditions \(A\lambda\le b\) and strict conditions \(C\lambda<d\), all coefficients integral, add one variable \(\varepsilon\) and impose

\[
A\lambda\le b,
\qquad C\lambda+\varepsilon\mathbf1\le d,
\qquad 0\le\varepsilon\le1.
\tag{11}
\]

Strict feasibility is equivalent to the existence of a point of (11) with \(\varepsilon>0\). The maximum of \(\varepsilon\) is attained: the projection of this polyhedron to the bounded \(\varepsilon\)-interval is a polyhedron. Choose an optimizer with minimal support after conversion to the nonnegative form (5). A dependence among its supported columns either permits an objective increase or preserves the objective; the latter permits support reduction. Thus an optimal basic feasible point exists. Applying the determinant argument to the integer coefficient matrix \(\widetilde A\) of (11) gives

\[
\boxed{
e\le\Delta(\widetilde A),
\qquad e\lambda\in\mathbb Z^t,
\qquad e\varepsilon\in\mathbb Z_{>0}.
}
\tag{12}
\]

After the extension (8), every prescribed strict positive valuation gap is at least one. This can preserve a finite set of required equalities, strict inequalities and valuation signs used by an actual additional certificate. It does not assert that all higher-grade residue matrices or all graded subquotients are determined by those finite signs.

## Conditional passage to the full coordinate hull

For the particular bounded-degree model \(M\) constructed above, the accepted coordinate construction gives

\[
M\subseteq H(M)\subseteq M^\#.
\tag{13}
\]

If an actual residual composition or uniform subquotient-bottom certificate is established for this \(M\), the [residual saturation theorem](model-residual-saturation-certificate.md) makes \(H(M)\) fully coordinate-stable and cofinite over the **same** DVR \(S\). With its certified bottom bound \(b\), the entire pairing conductor is bounded by

\[
c=\max_{h\le b}\delta_h(M).
\tag{14}
\]

Nonzero \(c\) is allowed. No further ramification is needed, so (9) remains the total extension-degree bound. The same conclusion applies if another proved actual all-height condition supplies the required coordinate closure or divided-product quotient for this model.

The qualification “for this model” matters. A residual composition certificate known only at a different feasible scaling point is not transported by (6). To obtain a degree bound for a certificate defined uniformly on a finite affine chamber, include its proved finite weak and strict conditions before applying (6) or (12). No such chamber description of the general all-height residual condition is established here.

The original source comparison remains the one in the saturation theorem: a uniform inclusion \(\varpi^sH(M)\subseteq M\) maps each old dual leg into the new dual after multiplication by \(\varpi^s\), and returns a two-input full relation with cost \(\varpi^{2s}\). Bounded ramification degree and a cofinite new quotient do not remove these actual factors or improve a fixed old coevaluation. The unresolved universal step is still a feasible finite construction together with its actual all-height closure or residual certificate.
