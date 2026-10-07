# Nonunitary diagonal review

Verdict: **PASS**. This is the sole independent complete proof and source review of [the nonunitary diagonal obstruction](../work/nonunitary-diagonal-obstruction.md), including all thirteen displayed equations. The reviewer read the entire candidate and the relevant original-source statements. No mathematical correction was required. No helper, numerical group sweep, commit, or canonical-output edit was used.

## Modular hypothesis

The hypotheses on the two factors are sufficient. In [Dong–Lin–Ng](https://arxiv.org/pdf/1201.6644), assumptions (V1) and (V2), on printed page 13, require simplicity, self-contragredience, CFT type, rationality, and \(C_2\)-cofiniteness; they do not require positive simple-module conformal weights. Theorem 3.4 gives symmetry, charge-conjugation square, the inverse identities, and Verlinde's formula. Theorem 3.10(i) identifies the genus-one matrix with normalized categorical \(S\) up to a sign. The rationality of central charge and module weights and convergence of the characters are also stated in the paper. Thus no positivity assumption is imported into the least-weight lemma.

The sign in equation (2) is handled correctly. [Lacabanne, Proposition 2.6](https://arxiv.org/pdf/1807.00766v3#page=5), uses the same pivotal structure on the original and reverse braided categories. In the spherical case its left and right trace matrices agree, so its formula gives the reverse unnormalized matrix by dualizing one index. [EGNO, Proposition 8.14.2](https://math.mit.edu/~etingof/egnobookfinal.pdf#page=244), supplies the unnormalized square identity. Normalizing the reverse matrix by the same square root consequently gives the inverse matrix; the two character normalizations may differ by the remaining sign. No complex conjugation of character functions and no unitary VOA structure is assumed in this step.

Absorbing a conventional dual into the module matching is harmless: a ribbon equivalence preserves dual labels, and simultaneous dualization of both matrix indices leaves \(S\) unchanged. The conformal weights of dual modules also agree. The full diagonal hypothesis is an actual module decomposition with conformal grading, rather than just the existence of a categorical diagonal algebra.

## Least-weight argument

Equations (3) and (4) collect the top-dimensional contributions of every module attaining the minimum. The modular transformation is used in the correct direction: apply \(S\) to characters at \(i/t\) to obtain the characters at \(it\). Every other top weight and every positive descendant level is exponentially smaller than the displayed scale. The finite number of simple modules makes this simultaneous asymptotic expansion legitimate.

Since the scaling exponential is positive and real, positivity of each character on the imaginary axis implies that the limiting coefficient vector \(v=Su\) is real and nonnegative. It need not be strictly positive. Invertibility of \(S\), together with \(u\ne0\), gives \(v\ne0\). The proof does not confuse strict positivity of the functions with strict positivity of every leading coefficient.

Verlinde diagonalization gives all distinct fusion-ring characters as the normalized columns of \(S\). The Frobenius–Perron character is therefore represented by a unique column \(o\), with strictly positive entries after division by its vacuum entry. This argument uses the full genus-one representation; it does not require the scalar characters of different modules to be linearly independent.

Equation (6) correctly forces \(o=o^*\): invariance of Frobenius–Perron dimensions under duality and the inverse identities make the two unnormalized columns identical. Invertibility then identifies their labels. In equation (7), the transpose is the ordinary transpose, not the conjugate transpose. Substitution of the column expression for \(p\), symmetry of \(S\), and \(S^2=C\) give exactly

\[
p^Tv=\frac{u_o}{S_{0o}}>0.
\]

The strict inequality uses only \(p>0\), \(v\ge0\), and \(v\ne0\). Since \(u_o\) is a nonnegative integer, it follows first that \(u_o>0\), then that \(S_{0o}>0\). This remains valid with several least-weight modules or with zero entries of \(v\). No uniqueness-of-minimum conjecture is used.

## Diagonal consequence

The ribbon-reverse equivalence preserves the fusion ring and its Frobenius–Perron dimensions. Equation (8) therefore makes the same matched column the Frobenius–Perron column on the second side. Applying the proved lemma to both factors forces both vacuum entries of that column to be positive, fixing \(\varepsilon=+1\).

Both least conformal weights are at most zero because the vacuum is available. Their matched tensor product occurs in the actual direct sum in (1), with a nonzero tensor product of top spaces. Its weight must be nonnegative in the extension, so both minima are zero. If the matched label were nonvacuum, this tensor top would contribute an additional positive dimension at weight zero alongside the vacuum summand. Thus the one-dimensional vacuum forces \(o=0\).

This verifies equations (9) and (10), including all uses of the grading and vacuum multiplicity. The resulting vacuum-column ratios are the canonical categorical dimensions and equal the Frobenius–Perron dimensions. The conclusion concerns the actual canonical ribbon structures. It is stronger than merely knowing that the underlying fusion category admits some positive spherical structure, and it does not assert the existence of a unitary VOA structure. The note also correctly stops at nonnegative conformal weights: the argument does not exclude an individual nonvacuum factor of weight zero when its matched partner has positive weight.

## Application boundary

[Huang, Theorem 2.1](https://arxiv.org/html/q-alg/9505020v1#S2), was independently retrieved and read. Relabeling its indices \(n=r\), \(m=s\) gives equation (11) with precisely the stated ranges. To justify equation (12) explicitly, choose the inverse \(r\) of \(p\) modulo \(q\) in \(1,\ldots,q-1\) and set \(s=(pr-1)/q\). Integrality and \(pr\ne1\) give \(1\le s\le p-1\). Conversely, \(pr=qs\) is impossible within those ranges. Hence the smallest absolute value of \(pr-qs\) is one, and the displayed minimum follows. It is negative for every nonunitary minimal model, and the Yang–Lee values quoted in the note are correct.

The \(W\)-algebra statement is conditional on strong rationality and the specified negative-weight or dimension defect. It does not classify all nonunitary \(W\)-algebras. [Arakawa–van Ekeren–Moreau, Theorem 4.11](https://arxiv.org/pdf/2102.13462v3#page=26), was checked in the original HTML MathML as well as the PDF text: part (1) uses \(f\in\overline{\mathbb O_k}\) with admissible level and an even good grading; part (2) strengthens to \(f\in\mathbb O_k\) for uniqueness. The candidate preserves that distinction and does not treat the theorem as supplying all strong rationality hypotheses.

Equation (13) is correct elementary semilinear algebra. An actual conjugation sends a homogeneous basis to a basis of the same cardinality, fixes the integral grading eigenvalues, and fixes a rational central charge. Thus the formal character and, at charge \(24n\), the critical dimension remain identical. [Johnson-Freyd, Sections 2.1 and 4.4](https://arxiv.org/html/1811.06495v2), supports the distinction between algebraic VOA conjugation and the separate comparison of modular structures. No assertion that entrywise Galois conjugation of abstract modular data produces an actual VOA is used.

## Final scope

The proof excludes a full diagonal CFT extension whenever either actual factor has a negative simple-module weight or a canonical categorical dimension different from its Frobenius–Perron dimension. It uses neither holomorphicity nor additional regularity of the extension beyond the actual decomposition and CFT grading stipulated in (1). It does not exclude partial pairings, nonrational commutants, or nonunitary factors whose weights and canonical dimensions satisfy the necessary conditions.

The reviewer completed a whole-file readback of this review. The candidate may be marked independently reviewed and frozen with this record as its review pointer.
