# Signed BRST refinement route

Status: an exact obstruction to universal tensor-factor lifts, a primary-source audit of the standard BRST and chiral de Rham constructions, and a weaker anomaly criterion for further work. No universal signed Jacobi construction has been obtained. The analysis uses complex graded dimensions; it does not require a metric integral form or assume a TMF assignment.

## Required output

For a strongly rational holomorphic VOA \(V\) of central charge \(24n\), write \(f=Z_V\). All Jacobi forms below have trivial character for the full Jacobi group. The [specialization theorem](permutation-closure.md) shows that an integral weight-zero, weakly holomorphic Jacobi form \(\Phi_V\) of positive integer index \(m\), satisfying

\[
\Phi_V(\tau,0)=f(\tau),\qquad m\equiv n\pmod{12},
\tag{1}
\]

would imply the desired \(12\mid n\operatorname{CT}f\).

A finite-dimensional complex super vector space in each energy-charge degree gives integer superdimensions automatically. Thus a successful signed construction could avoid the integral-pairing obstacle of the earlier geometry route. Its unproved requirements would instead be finiteness, a lower energy bound, holomorphy, both Jacobi transformation laws, and the specialization (1).

## A universal multiplicative construction is impossible at the needed index

**Proposition.** Fix \(n\geq1\) and \(m\geq1\). Suppose a universal multiplier \(A_n(\tau,z)\), initially allowed to be meromorphic, has the property that

\[
\Phi_V(\tau,z)=Z_V(\tau)A_n(\tau,z)
\]

is an integral weight-zero, index-\(m\) weakly holomorphic Jacobi form specializing to \(Z_V\), for every strongly rational holomorphic VOA of charge \(24n\). Then \(12\mid m\).

**Proof.** Use the two actual VOAs

\[
V^{(a)}=V_{E_8}^{\otimes3n},\qquad
V^{(b)}=(V^\natural)^{\otimes n},
\]

whose characters are \(j^n\) and \((j-744)^n\). These two functions have no common zero on the upper half-plane. Consequently their products with \(A_n\) being holomorphic on \(\mathbb H\times\mathbb C\) forces \(A_n\) itself to be holomorphic there. Dividing the Jacobi laws by \(j^n\) on the open set where it is nonzero shows that \(A_n\) has weight zero and index \(m\); the laws extend across the omitted points.

Moreover,

\[
(j^n)^{-1}\in q^n\mathbb Z[[q]],
\]

so dividing the Fourier expansion of \(\Phi_{V^{(a)}}\) by \(j^n\) gives integral coefficients, finite charge support at each energy, and a finite lower energy bound for \(A_n\). Finally, specialization gives \(A_n(\tau,0)=1\). The specialization theorem applied to the constant modular function 1 yields \(12\mid m\). ∎

Thus, when \(12\nmid n\), no construction satisfying (1) can work by multiplying every input character by the same auxiliary factor. This statement allows the auxiliary factor to depend on the central-charge parameter; it only requires independence from the particular VOA at that charge.

This obstruction applies to a common BRST proposal. Suppose the chain space is \(V\otimes A_n\), its energy is the sum of the two energies, its elliptic charge acts only on \(A_n\), and the differential preserves both energy and elliptic charge. Assume the relevant complexes are finite in each bidegree so that Euler–Poincaré applies. Then

\[
\operatorname{sch}H(V\otimes A_n,Q)
=\operatorname{sch}(V\otimes A_n)
=Z_V\operatorname{sch}(A_n).
\tag{2}
\]

The differential may depend on all the vertex operators of \(V\); it still cannot change this Euler character. Therefore an ordinary charge-preserving tensor resolution of this kind cannot supply (1) at a nontrivial index class modulo 12. A possible escape must change the graded chain construction, use additional VOA-dependent sectors, or use a trace for which (2) is not the claimed invariant. Each escape requires a new argument for specialization and modularity.

## Standard Virasoro BRST does not supply the missing trace

Lian–Zuckerman, [*New Perspectives on the BRST-algebraic Structure of String Theory*, arXiv:hep-th/9211072v1](https://arxiv.org/pdf/hep-th/9211072v1), Section 2.1, starts with matter central charge 26 and the fermionic \((b,c)\) ghost system of weights \((2,-1)\). Equations (2.5)–(2.8) define the BRST current and give

\[
Q^2=0,\qquad \{Q,b_0\}=L_0^{\mathrm{tot}}.
\tag{3}
\]

Its ghost-number current satisfies \([F_0,Q]=Q\). These facts separate three possible traces.

* If an auxiliary charge commutes with \(Q\), its graded Euler character is unchanged by taking cohomology, under the finiteness assumptions of (2).
* Ghost number itself does not commute with \(Q\). The ghost-number-refined Poincaré polynomial of cohomology is therefore not the refined Euler character of the chain space. Already the exact two-term complex \(\mathbb C\xrightarrow{1}\mathbb C\), in ghost degrees 0 and 1, has chain polynomial \(1-y\) and zero cohomology. Agreement occurs at \(y=1\), not for general \(y\).
* If \(L_0^{\mathrm{tot}}\) is diagonalizable, (3) makes every nonzero total-weight cohomology class vanish. On the weight-\(h\) subspace, \(b_0/h\) is a contracting homotopy when \(h\neq0\). The resulting cohomology therefore cannot retain the original character as a trace in total worldsheet energy.

There is also an anomaly mismatch before these issues arise. The usual addition of two neutral free bosons gives matter central charge \(24n+2\). The critical BRST cancellation occurs only when \(n=1\), since

\[
(24n+2)-26=24(n-1).
\]

An additional Liouville or background-charge sector can change this central charge; Lian–Zuckerman discuss coupling matter of charge \(c\) to a charge-\(26-c\) Liouville sector in their introduction. Such a change does not by itself establish a discrete, finite, bounded charge-energy spectrum or (1).

Momentum gradings can survive (3), which is how critical-string BRST constructions recover many graded physical states. But replacing worldsheet energy by a momentum quadratic form is an additional step: a Lorentzian momentum lattice is indefinite, and summing all momenta does not automatically give the finite charge support and lower energy bound of a weakly holomorphic Jacobi form. This observation does not rule out a carefully chosen relative or momentum construction; it identifies properties that must be proved instead of inferred from BRST nilpotency.

## Removing ghost zero modes can remove Jacobi covariance

A simple exact product demonstrates why a relative or zero-mode prescription must be checked explicitly. Consider the balanced nonzero-mode factor

\[
R(\tau,z)=\prod_{k\geq1}
\frac{(1-yq^k)(1-y^{-1}q^k)}{(1-q^k)^2}.
\]

It has integral Laurent-polynomial coefficients and \(R(\tau,0)=1\). Put \(K(y)=y+y^{-1}-2\). The standard Jacobi product is

\[
\phi_{-2,1}(\tau,z)=K(y)R(\tau,z)^2.
\tag{4}
\]

The factor \(K\) records zero-mode contributions in a corresponding paired free-field expression. Removing it makes the specialization equal to 1 but changes the elliptic law:

\[
R(\tau,z+\tau)^2
=q^{-1}y^{-2}\frac{K(y)}{K(qy)}R(\tau,z)^2.
\tag{5}
\]

The extra ratio in (5) is not the Jacobi automorphy factor. Thus cancellation or deletion of zero modes cannot be assumed to preserve the desired index. Equation (4) is used only as an exact free-field product calculation, not as an identification of this particular expression with the full spin-\((2,-1)\) ghost character.

The failure already appears in the second Taylor coefficient. For \(D_z=(2\pi i)^{-1}\partial_z\), direct differentiation gives

\[
\left.D_z^2R^{2m}\right|_{z=0}
=-4m\sum_{k\geq1}\frac{q^k}{(1-q^k)^2}
=\frac m6(E_2-1).
\]

Consequently \(B=\left.D_z^2(fR^{2m})\right|_{z=0}\) satisfies

\[
B-\frac m6E_2f=-\frac m6f.
\]

For a nonzero weight-zero modular function \(f\), the right-hand side cannot also be a weight-two modular form. Thus this normalized nonzero-mode product fails even the weaker anomaly criterion below.

Likewise, canceling the Virasoro central charge does not determine the elliptic anomaly. The latter is controlled by the charge-current two-point function, not the stress-tensor central term. An \(N=2\) structure can relate these anomalies, but its charge normalization and its character properties must be established for the constructed system.

## Supersymmetric string embedding does not give the required specialization

Berkovits–Vafa, [*On the Uniqueness of String Theory*, arXiv:hep-th/9310170v1](https://arxiv.org/pdf/hep-th/9310170v1), constructs embeddings of critical bosonic string vacua into critical superstring vacua. Section 1, equations (1)–(2), builds an \(N=1\) algebra of central charge 15 from charge-26 matter and an additional spin-\((3/2,-1/2)\) ghost pair. Its subsequent amplitude comparison keeps track of ghost cancellation, picture changing, and zero modes. The initial discussion also distinguishes a hidden \(N=2\) construction that requires a matter \(U(1)\) current from their \(N=1\) construction without that choice.

These are critical-string and correlation-function constructions. They do not identify a weight-zero integral Jacobi character whose index is congruent to the original \(n\) and whose specialization is \(Z_V\). In particular, \(N=1\) supersymmetry supplies no elliptic \(U(1)\) charge, and a critical embedding changes the stress tensor and adds sectors whose zero-mode trace still needs analysis. The equations in that paper therefore cannot be used as a universal signed lift without these extra steps.

## Chiral de Rham uses a different cohomology

Malikov–Schechtman–Vaintrob, [*Chiral de Rham complex*, arXiv:math/9803041v7](https://arxiv.org/pdf/math/9803041v7), constructs \(\Omega_X^{\mathrm{ch}}\) for a smooth space \(X\). Its chiral de Rham differential raises fermion number, and Theorem 4.4 states that

\[
(\Omega_X,d_{\mathrm{DR}})\longrightarrow
(\Omega_X^{\mathrm{ch}},d_{\mathrm{DR}}^{\mathrm{ch}})
\]

is a quasi-isomorphism. In particular, taking this differential's cohomology removes the positive conformal-weight sector. Section 2.1 gives the corresponding topological algebra relation \([Q_0,G(z)]=L(z)\).

The elliptic genus instead uses the charge-preserving **sheaf cohomology** of the graded sheaf, or its equivalent bundle-index expression. Borisov–Libgober, [*Elliptic Genera and Applications to Mirror Symmetry*, arXiv:math/9904126v1](https://arxiv.org/pdf/math/9904126v1), Theorem 3.2 proves weight-zero Jacobi covariance of index \(d/2\) for a smooth compact Calabi–Yau manifold of complex dimension \(d\); Proposition 5.1 supplies the super Euler-characteristic expression. Compactness and the graded sheaf are substantive inputs.

For a smooth compact Calabi–Yau manifold of dimension \(2m\), write this integral Jacobi form as \(E_X(\tau,z)\). At \(z=0\) its symmetric and exterior-power factors cancel, leaving the topological Euler characteristic:

\[
E_X(\tau,0)=\chi(X).
\]

Tensoring with \(V\) therefore gives a Jacobi form specializing to \(\chi(X)Z_V\). Dividing by \(\chi(X)\neq0\) would require a new integrality argument. If that normalized auxiliary factor were integral, the specialization theorem applied to 1 would force \(12\mid m\). Thus an independent compact target does not evade the multiplicative obstruction.

An arbitrary strongly rational VOA is not supplied with such a target space or a sheaf-cohomology realization. Its reduced associated variety is a point, by \(C_2\)-cofiniteness; applying ordinary chiral de Rham to that point gives the trivial sheaf and discards the VOA spectrum. Retaining a nonreduced or derived object would require a separate construction and a comparison with the actual VOA. None of the cited results makes that comparison for the whole class in this problem.

## A stress-tensor-only construction cannot distinguish the formal obstruction

The universal Virasoro BRST operator is built from Virasoro and ghost modes. Its definition and nilpotency use their commutation relations, not all products of the original VOA.

The [modular route](modular-route.md) constructs, for every \(n\), an actual graded Virasoro representation at charge \(24n\) with character \(j^n+1\): all irreducible primary multiplicities are nonnegative integers at every grade. Its character is modular and integral, but its constant coefficient is 1 modulo 24. It violates the target when \(12\nmid n\), and it is not asserted to be a VOA.

Consequently, a proposed argument that uses only this Virasoro representation, free fields, finite graded dimensions, and genus-one modularity cannot prove the desired Jacobi output for all such inputs. The same argument would incorrectly furnish a forbidden lift of \(j^n+1\). A successful intrinsic construction must use additional VOA structure somewhere: for example, actual higher-point products, a resolution depending on the full relations, or a modularity theorem that does not extend to arbitrary Virasoro representations with modular characters. This is a scope test for a proposed proof, not a claim that every BRST construction necessarily ignores those structures.

## A weaker mechanism worth targeting

Full elliptic translation and a full Jacobi form are more than the arithmetic proof needs. A second-order anomaly identity would suffice.

Let \(f=\sum_e a(e)q^e\). Suppose an intrinsic construction gives a Laurent series \(B\) with even integral constant coefficient such that

\[
B-\frac m6E_2f\in M_2^!(\mathrm{SL}_2(\mathbb Z)),
\qquad m\equiv n\pmod{12},
\tag{6}
\]

where the weight-two form is holomorphic away from the cusp. Its constant coefficient is zero, so

\[
m\operatorname{CT}f
=6\operatorname{CT}B
+24m\sum_{s\geq1}\sigma_1(s)a(-s).
\tag{7}
\]

Both terms on the right are divisible by 12. Equation (6), with the stated evenness, therefore proves the target without constructing higher Taylor coefficients or an elliptic spectral-flow action.

Suppose a super vector space has a lower-bounded integer energy grading with finite-dimensional energy eigenspaces, an integral charge grading, and a charge-reversing symmetry preserving energy and parity. For its second-moment supertrace

\[
B=\operatorname{STr}\bigl(Q_{\mathrm{ell}}^2q^E\bigr),
\]

the constant coefficient is automatically even: every nonzero charge pairs with its negative, and charge zero contributes zero. Thus a promising weaker task is to construct this signed second moment and prove the precise modular anomaly in (6) using full VOA operations. Standard ghost number does not solve it, because its commutator with the BRST differential obstructs the naive charge-preserving Euler argument. Merely setting \(B=(m/6)E_2f\) is circular: the even integrality of its constant coefficient is already the desired congruence.

This weaker criterion is extracted from the established specialization proof, not a new universal input. The unresolved work is the VOA-dependent operator or complex and its Ward identity. No cited string embedding, chiral de Rham theorem, or free-field cancellation currently supplies that datum for every VOA in the problem.

The subsequent [intrinsic second-moment analysis](intrinsic-second-moment.md) excludes finite parameter-independent sums of ordinary one-point insertions, and gives a conditional alternative using quadratic traces of odd-primary zero modes. It separates the finite-grade characteristic-polynomial arithmetic from the required bracket-one modular normalization. Neither additional input is asserted to follow universally from strong rationality.

## Review

One independent focused review checked the two-seed multiplier proposition, the BRST grading and finiteness hypotheses, the zero-mode product and its second derivative, the anomaly signs, and the four primary-source claims. The review found no substantive mathematical error. Its requested clarifications about the Calabi–Yau target and the integral, parity-preserving charge reversal have been incorporated.
