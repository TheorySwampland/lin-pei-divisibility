# Linear-dilaton compensation check

Author: Lacia, `geometry/duality_scan`. Status: independent review PASS; no divisibility theorem or new VOA construction is claimed. This investigates the background-charge escape explicitly left open in [the signed-refinement note](../work/signed-refinement.md#standard-virasoro-brst-does-not-supply-the-missing-trace).

## Exact compensation

Let \(V\) have charge \(24n\), and let \(U=\mathbb Ze+\mathbb Zf\) have \(e^2=f^2=0\), \((e,f)=1\). For \(n>1\), set

\[
\beta=e+(n-1)f,\qquad \beta^2=2(n-1).
\]

The rank-two Heisenberg conformal vector

\[
\omega_\beta=\omega_U+\beta(-2)\mathbf1
\]

has modes and central charge

\[
L_m^\beta=L_m^U-(m+1)\beta(m),\qquad
c_\beta=2-12\beta^2=26-24n.
\tag{1}
\]

Thus \(V\otimes V_{U,\beta}\) has exactly charge 26, with integral conformal weights in each lattice momentum sector. This repairs the numerical BRST anomaly for every \(n\). It is a generalized lattice vertex algebra with an indefinite momentum grading, not a new strongly rational VOA. No no-ghost isomorphism is inferred from charge cancellation.

On the momentum ground state \(e^\alpha\),

\[
h_\beta(\alpha)=\frac{\alpha^2}{2}-(\beta,\alpha)
=\frac{(\alpha-\beta)^2}{2}-(n-1).
\tag{2}
\]

Consequently, if a transverse no-ghost identification at momentum \(\alpha\) were separately proved, its matter grade would have to be

\[
1-h_\beta(\alpha)=n-\frac{(\alpha-\beta)^2}{2}.
\tag{3}
\]

In particular, the critical piece \(V_n\) would lie at the centered momentum \(\alpha=\beta\). Equation (3) is only the mass-shell bookkeeping required by such an identification.

## Vacuum normalization obstruction

The same shift gives, for \(a\in U\otimes\mathbb C\),

\[
L_1^\beta a(-1)\mathbf1=-2(\beta,a)\mathbf1,
\qquad L_{-1}^\beta\mathbf1=0.
\tag{4}
\]

If \(B\) is an invariant bilinear form for the shifted conformal structure, Virasoro adjointness therefore implies

\[
0=B(L_{-1}^\beta\mathbf1,a(-1)\mathbf1)
=-2(\beta,a)B(\mathbf1,\mathbf1).
\]

For nonzero \(\beta\), nondegeneracy of the Heisenberg form permits \((\beta,a)\ne0\), hence

\[
B(\mathbf1,\mathbf1)=0.
\tag{5}
\]

Thus this compensation cannot retain a conformally invariant pairing normalized by \(B(\mathbf1,\mathbf1)=1\). This does **not** say that every invariant form is degenerate: the vacuum can pair with another weight-zero state.

## The duality is affine

The opposed zero mode of \(a(-1)\mathbf1\) is

\[
a(0)^{\mathrm{opp}}=-a(0)+2(\beta,a).
\tag{6}
\]

Indeed, \(L_0^\beta a(-1)\mathbf1=a(-1)\mathbf1\), equation (4) gives the only nonzero \(L_1\) correction, and the opposed field definition gives (6). A pairing between momentum sectors \(\alpha\) and \(\gamma\) can therefore be nonzero only when

\[
\alpha+\gamma=2\beta.
\tag{7}
\]

The reflection is \(\alpha\mapsto2\beta-\alpha\), not an additive automorphism of the momentum group. It sends momentum zero to \(2\beta\), so it cannot be implemented by a vacuum-preserving vertex algebra automorphism. If one relabels momentum by \(p=\alpha-\beta\), duality becomes \(p\leftrightarrow-p\) and the mass shell becomes \(n-p^2/2\), but a nonzero vertex product of relabeled degrees \(p,q\) has degree

\[
p+q+\beta.
\tag{8}
\]

Therefore centering the mass shell does not simultaneously preserve the ordinary additive root grading. This is an exact mismatch for a proposed direct transplant of the usual charge-24 physical-state denominator construction. It is not an impossibility theorem for all modified BRST constructions.

For the full lattice \(U\), \(2\beta\in U\); the resulting lattice module can still be isomorphic to its contragredient after forgetting its individual momentum labels. Hence one must not replace the precise conclusions (5), (7), and (8) by a claim that the full shifted lattice vertex algebra is necessarily non-self-contragredient.

## Source and next check

The complete calculation and its source normalization passed the independent [companion review](genus3-brst-background-euler-2026-10-06.md#independent-review-of-the-companion-compensation-note). That note also proves a finite fixed-momentum relative Euler formula without a no-ghost theorem, and isolates the whole-lattice finiteness obstruction and the failure of every linear-charge one-slice moment.

The formulas can all be checked directly from the Heisenberg relations. They agree with [Allen–Lentner–Schweigert–Wood, *Duality structures for representation categories of vertex operator algebras and the Feigin–Fuchs boson*](https://link.springer.com/article/10.1007/s00029-025-01032-x): Proposition 3.6, equations (3.20)–(3.22), gives the background-charge stress tensor and central charge; Proposition 3.8, equation (3.31), gives the shifted Fock weight; Proposition 3.11(4), equation (3.36), gives the contragredient momentum \(2\xi-\rho\). Their framework explicitly permits an indefinite Heisenberg form and uses the momentum grading.

The possible gain is concrete: charge cancellation and the desired critical grade can be achieved simultaneously. The missing step is also concrete: a BRST construction would need a finite coefficient-sensitive trace compatible with this affine duality and would need to prove its modular anomaly. Ordinary unshifted root pairing and normalized vacuum duality cannot simply be carried over. At \(n=1\), choosing \(\beta=0\) recovers the standard critical situation; no new proof is supplied for that already established case.
