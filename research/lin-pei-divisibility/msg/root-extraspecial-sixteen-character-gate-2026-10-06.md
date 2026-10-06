# Character gate for the sixteen-dimensional Pauli family

This is a next-task proposal and a directly derived untwisted formula, not a new orbifold theorem. The full research entry and fixed problem remain governing. The Markdown style skill is applied. The modular team is verifying actual magnetic extensions for the canonical even-parameter action of \(G=2_+^{1+8}\) on \(48n\) real fermions, whose real representation is \(3n\) copies of the sixteen-dimensional Pauli representation. Its quotient is \(A=C_2^8\). The claimed absence of a fixed Ising frame and the extension existence must first pass their complete audits.

The first proposed unframed parameter in the unresolved parity class is \(n=6\): the current algebra would be \(D_9\) at level sixteen, which gives the factor three but does not supply critical evenness. No original-group sigma comparison is needed to begin examining the actual finite character.

## Untwisted contribution

Through the critical grade \(n\), the seed has only its even Neveu–Schwarz fermion space: its spinor summand starts at weight \(3n\). The invariant part of that even space under \(A\) equals the invariant part of the full fermion Fock space under \(G\), because the central element acts as fermion parity. The quadratic form on \(A\) is plus type of dimension eight, with 120 anisotropic vectors and 135 nonzero singular vectors. There are two lifts of each. Set

\[
F_{\pm}(q)=\prod_{j\ge0}(1\pm q^{j+1/2})^{48n},\qquad
H_{\pm}(q)=\prod_{j\ge0}(1\pm q^{2j+1})^{24n}.
\]

The traces of \(1,t\) are \(F_+,F_-\). A lift of an anisotropic class has eigenvalues \(i,-i\), equally often, and its trace is \(H_+\). A lift of a nonzero singular class has eigenvalues \(1,-1\), equally often, and its trace is \(H_-\). Consequently the exact untwisted invariant contribution at the critical grade is

\[
d_n^{\mathrm{untw}}
=\frac1{512}[q^n]\left(F_++F_-+240H_++270H_-\right).
\tag{1}
\]

For integer \(n\), the two \(F\)-coefficients agree. Formula (1) is a finite exact calculation after truncation to degree \(n\). It is only one sector of the actual magnetic extension.

## Next independent task

After the actual existence gate passes, determine the full critical coefficient at \(n=6\) for at least one coherently specified magnetic extension, or prove a parity statement retaining all coherent choices. The expected twisted minima are \(3n/4\) on the 120 anisotropic fluxes and \(3n/2\) on the 135 singular fluxes. At \(n=6\), only anisotropic fluxes can contribute beyond (1), and their energy excess is \(3/2\). This substantially bounds the required twisted Fock calculation.

Retain the actual projective centralizer action, its coherent phase, and the magnetic character selected for each flux. In particular do not divide an ordinary twisted dimension by 256, assume equality of relative extensions, or substitute a formal sign choice. Pairs with anticommuting lifts are expected to have the same charge-permutation trace vanishing as in the eight-dimensional family; the new representation and actual lift still require verification. The centralizer of an anisotropic lift has order 256 in \(G\), with an order-128 image in \(A\), so these zero traces could reduce the actual projection sum.

The complete-frame exclusion only needs quasiprimary vectors: if a frame sums to the ambient conformal vector, commutation of its factors gives \(L(1)e_i=0\). Any trace argument for an individual arbitrary Ising vector needs an additional justification; full-frame quasiprimary status should be stated directly.
