# Finite eta phase and the net pairing

Research date: 2026-10-22. The [entry](../ENTRY.md) was reread in full, and the supplied September 25 theorem is used at commit 1581d4c under its original hypotheses. The geometric classes from [relative-index-class.md](relative-index-class.md) are retained without a new audit.

The new forward result is a finite analytic construction. The proposed relative obstruction is the eta phase of an ordinary Dirac operator twisted by a finite virtual real bundle, together with an explicit string counterterm. It defines a flat string-bordism character whose restriction to spin-nullbordant strings has exactly the order predicted by the Lin–Pei defect. No infinite-dimensional Dirac operator, hypothetical VOA-to-TMF map, or unitarity hypothesis is needed to define this character.

A second result limits a prospective cancellation argument: the formal character \(j^n+1\) is realized by a genuine locally normal representation of the Virasoro net, with a unique invariant vacuum vector and bounded annulus operations. Its eta phase is nonzero whenever \(12\nmid n\). Consequently Virasoro positivity, the gravitational cocycle, annulus composition and scalar character modularity do not imply the missing cancellation. This representation is not a holomorphic VOA or a vacuum extension of that net.

## Finite real twist

Let \(Z_V=q^{-n}\sum_{m\ge0}(\dim V_m)q^m=P(j)\) be the character of a target VOA. Set

\[
d=48n-20,\qquad N=3n-1,\qquad
B_V(q)=\Delta^{1-2n}Z_V(q)=\sum_{s\ge-N}b_sq^s.
\tag{1}
\]

All \(b_s\) are integers. For a real vector bundle \(T\), put

\[
\Theta(T;q)
=\prod_{\ell\ge1}\operatorname{Sym}_{q^\ell}
\bigl(T-\operatorname{rank}T\bigr)
=\sum_{r\ge0}\Theta_r(T)q^r
\in KO^0[[q]].
\tag{2}
\]

Symmetric powers of a virtual bundle are interpreted by the usual inverse-series rule. Each coefficient \(\Theta_r(T)\) is a finite virtual real bundle: only \(\ell\le r\) can contribute. The expression is stable under adding trivial real summands to \(T\).

Define the finite virtual real bundle

\[
\boxed{\quad
E_V(T)=\sum_{r=0}^{N}b_{-r}\Theta_r(T).
\quad}
\tag{3}
\]

It is determined by the VOA dimensions in grades \(0,\ldots,3n-1\). Integer multiplicities multiply real bundles, so a real form of the VOA is not a premise. Positive and negative virtual summands are treated additively throughout.

For a spin manifold, the operator used below is the ordinary spin Dirac operator twisted by \(E_V(T)_{\mathbb C}\). This is a finite-dimensional geometric twist. The notation in (2) packages its construction but introduces no infinite sum of eta invariants.

## Exact local cancellation

Write the normalized Witten characteristic series and its modular correction as

\[
\Phi(T;q)=\widehat A(T)\operatorname{ch}\bigl(\Theta(T;q)_{\mathbb C}\bigr),
\qquad
\Psi(T;q)=\exp\!\left(\frac{E_2(q)p_1(T)}{24}\right)\Phi(T;q).
\tag{4}
\]

The coefficient of \(p_1\) in the logarithm of \(\Phi\) is \(-E_2p_1/24\). The remaining Eisenstein series have weights at least four. Consequently every characteristic coefficient of the degree-\(d\) component \(\Psi_d\) is a modular form of weight \(d/2\). These standard characteristic-series identities appear in [Bunke–Naumann, arXiv:0912.4875v1, §3.3, equations (16)–(21)](https://arxiv.org/html/0912.4875v1#S3.SS3).

The modular weight of \(B_V\) is \(12-24n\), so

\[
(12-24n)+d/2=2.
\tag{5}
\]

Every coefficient of \(B_V\Psi_d\), regarded as a polynomial in Pontryagin classes, is thus a weakly holomorphic modular form of weight two. Its constant coefficient is zero. This gives the exact polynomial factorization

\[
\begin{aligned}
A_V(T)
&:=\frac12\bigl[\widehat A(T)
\operatorname{ch}(E_V(T)_{\mathbb C})\bigr]_d\\
&=\frac12[q^0]\bigl(B_V\Phi_d(T;q)\bigr)
=\lambda(T)\,Q_V(T),
\qquad \lambda=\frac{p_1}{2},
\end{aligned}
\tag{6}
\]

where one explicit rational characteristic polynomial is

\[
Q_V(T)
=[q^0]\left(
B_V(q)\left[\frac{\Phi(T;q)-\Psi(T;q)}{p_1(T)}\right]_{d-4}
\right).
\tag{7}
\]

The quotient in (7) is a formal characteristic power series regular at \(p_1=0\), because its numerator is divisible by \(p_1\). Formula (6) is a polynomial identity, not only an equality of integrals on particular manifolds.

In particular, on a closed string \(d\)-manifold \(X\), the ordinary half-index is zero:

\[
\frac12\operatorname{ind}_{\mathbb C}D_{X,E_V}
=\int_X A_V=0.
\tag{8}
\]

Indeed, a geometric string refinement supplies \(H\) with \(dH=\lambda\), and \(Q_V\) is closed, so the integral is \(\int_Xd(HQ_V)=0\). This is local anomaly cancellation. It does not assert that the remaining boundary phase is trivial.

## Flat string character

Let \(M^{d-1}\) be a closed spin manifold equipped with a fixed topological string structure. Choose a Riemannian metric and a compatible geometric string refinement, whose three-form is denoted \(H\) and satisfies

\[
dH=\lambda(\nabla^{TM}).
\tag{9}
\]

The compatibility with the given string structure matters: arbitrary changes of the cohomology class of \(H\) can change the topological string structure and are not being declared irrelevant.

Use \(TM\oplus\mathbb R\) in (3) when comparing with a \(d\)-dimensional filling; stability of \(\Theta\) makes this the same virtual twist as using \(TM\). Let

\[
\xi(D)=\frac{\eta_{\mathrm{APS}}(D)+\dim_{\mathbb C}\ker D}{2}
\tag{10}
\]

be the reduced eta invariant. Define

\[
\boxed{\quad
\chi_V(M)=
\frac12\xi\!\left(D_{M,E_V}\right)
-\int_M H\wedge Q_V(\nabla^{TM})
\pmod{\mathbb Z}.
\quad}
\tag{11}
\]

For a virtual bundle, the first term is the difference of the reduced eta invariants of its positive and negative summands.

**Proposition.** Formula (11) is independent of the metric and geometric refinement of the fixed string structure, is additive under disjoint union, and vanishes on string boundaries. It therefore defines

\[
\chi_V:\Omega_{48n-21}^{\mathrm{String}}\longrightarrow\mathbb R/\mathbb Z.
\tag{12}
\]

**Proof.** The relevant even dimension is \(d\equiv4\pmod8\). The chiral spinor bundles in this dimension carry quaternionic structures. Tensoring with a real bundle preserves these structures, and they preserve the APS boundary domain. The complex APS index is therefore even. In particular, for a compact spin filling \(X\) with product geometry near \(M=\partial X\), the APS formula gives

\[
\frac12\xi(D_{M,E_V})
\equiv\int_X A_V
\pmod{\mathbb Z}.
\tag{13}
\]

This explains both the factor \(1/2\) in front of \(\xi\) and the factor \(1/4\) implicit in front of \(\eta+\dim\ker\). Merely using an arbitrary complex twist would not justify this normalization.

The same argument on a cylinder compares two choices of differential data refining the same topological string structure. The change of the eta term modulo \(\mathbb Z\) is the integral of \(A_V=\lambda Q_V\) over the cylinder. The change of the second term is the same integral by \(dH=\lambda\) and Stokes' theorem. Their difference is zero. This also handles eigenvalues crossing zero, since the half-index remains integral.

If \(M\) bounds a string manifold \(X\), its geometric string refinement can be extended over a collar and then over \(X\), with the usual compatible interpolation. Combining (6), (9) and (13) yields

\[
\chi_V(M)
=\int_X\lambda Q_V-\int_MH Q_V
=0\pmod{\mathbb Z}.
\tag{14}
\]

Disjoint-union additivity follows from additivity of the two terms. For orientation reversal, \(\xi(-D)=-\xi(D)+\dim_{\mathbb C}\ker D\); the kernel is even dimensional by the boundary quaternionic structure in dimension \(d-1\equiv3\pmod8\). Hence the extra half-kernel term is integral, and (11) changes sign modulo \(\mathbb Z\). ∎

The local density and half-eta normalization agree with the general \(KO((q))\) anomaly formulas of [Tachikawa–Yamashita, arXiv:2108.13542v2, equations (2.16)–(2.19)](https://arxiv.org/html/2108.13542v2#S2.SS2.SSS4). The proof above is an ordinary finite APS construction specialized to the character. It does not assume the physical classification of all anomalies by invertible field theories.

## Relative value and exact order

For a relative spin/string class \(y=[X,M]\), equations (11) and (13) give

\[
\chi_V(M)=
\int_X A_V-\int_MH Q_V
\pmod{\mathbb Z}.
\tag{15}
\]

The relative Witten genus has precisely the compatible bulk-minus-boundary convention in [Tachikawa–Yamashita, arXiv:2305.06196v3, Proposition 2.74](https://arxiv.org/html/2305.06196v3#S2.SS3). Therefore

\[
\chi_V(\partial y)
=\frac12[q^0]\left(
B_V\,\operatorname{Wit}_{\mathrm{rel}}(y)
\right)\pmod{\mathbb Z}.
\tag{16}
\]

The sign in (16) is positive with the APS convention (10). An opposite convention for the boundary eta invariant reverses both signs and leaves vanishing and order unchanged.

Apply (16) to the already constructed class \(y_n\), whose boundary is \(b_n\). The modular ambiguity contributes zero and the even integral ambiguity contributes an integer. Hence

\[
\boxed{\qquad
\chi_V(b_n)=\frac{n\dim V_n}{12}\pmod{\mathbb Z}.
\qquad}
\tag{17}
\]

There is also a complete order statement on the subgroup

\[
K_n=\ker\!\left(
\Omega_{48n-21}^{\mathrm{String}}
\longrightarrow\Omega_{48n-21}^{\mathrm{Spin}}
\right).
\tag{18}
\]

The relative-image theorem identifies the available fractional relative genera with a cyclic group of order

\[
a_n=\frac{24}{\gcd(24,2n)}.
\tag{19}
\]

Its generator pairs with the character to \(\dim V_n/a_n\) modulo \(\mathbb Z\). The test \(b_n\) is another generator of this image, since \(2n/\gcd(24,2n)\) is a unit modulo \(a_n\). Consequently

\[
\boxed{\qquad
\operatorname{ord}\!\left(\chi_V|_{K_n}\right)
=\frac{a_n}{\gcd(a_n,\dim V_n)}.
\qquad}
\tag{20}
\]

Thus Lin–Pei divisibility is equivalent to triviality of this finite eta character on the spin-nullbordant subgroup. It is enough to prove its triviality on \(b_n\). No claim about additional values on non-spin-nullbordant string manifolds is needed here.

## A unitary annulus witness with nontrivial phase

All constructions (1)–(20) apply to an integral modular function with the same pole bound, whether or not it is a VOA character. The following observation strengthens that limitation by retaining the entire unitary Virasoro action.

**Proposition.** For every \(n\ge1\), there is a unitary positive-energy Virasoro representation \(\mathcal H_n\) of central charge \(24n\), with a unique vacuum and finite-dimensional integer-energy spaces, such that

\[
\operatorname{Tr}_{\mathcal H_n}q^{L_0-n}=j^n+1.
\tag{21}
\]

Its positive-width circular annuli are trace class, and it has a holomorphic bounded \(*\)-representation of the centrally extended annulus semigroup. It is also an actual locally normal representation of the Virasoro net \(\mathrm{Vir}_{24n}\), with a unique Möbius-invariant unit vector up to phase.

**Proof.** Write \(\mathcal E(q)=\prod_{\ell\ge1}(1-q^\ell)\). At \(c>1\), the irreducible unitary Virasoro modules have the unshifted characters

\[
\operatorname{ch}L(c,0)=\frac{1-q}{\mathcal E(q)},
\qquad
\operatorname{ch}L(c,h)=\frac{q^h}{\mathcal E(q)}
\quad(h>0).
\tag{22}
\]

For these statements, [Langlands, *On unitary representations of the Virasoro algebra* (1988), pp. 2–3, Lemmas 2–3 and the Kac determinant](https://publications.ias.edu/sites/default/files/VirasoroAlg-ps.pdf), gives positivity and absence of singular vectors when \(c>1,h>0\). PBW gives the second character. At \(h=0\), the only zero Kac root is \(h_{1,1}=0\); its radical is the submodule generated by \(L_{-1}\mathbf1\), giving the first character.

Define multiplicities \(a_h\) by

\[
\begin{aligned}
\sum_{h\ge1}a_hq^h
&=q^n(j^n+1)\mathcal E(q)-(1-q)\\
&=E_4^{3n}\mathcal E(q)^{1-24n}
+q^n\mathcal E(q)-(1-q).
\end{aligned}
\tag{23}
\]

The first term on the last line has constant coefficient one and every positive coefficient at least one. This follows directly from the positive coefficients of \(E_4^{3n}\) and \(\prod_{\ell\ge1}(1-q^\ell)^{-(24n-1)}\). Euler's pentagonal-number identity gives coefficients in \(\{-1,0,1\}\) for \(\mathcal E(q)\). Thus every \(a_h\) is a nonnegative integer, and the constant coefficient in (23) is zero.

Take the Hilbert direct sum

\[
\mathcal H_n=
\widehat{L(24n,0)}
\ \widehat\oplus\
\widehat{\bigoplus_{h\ge1}L(24n,h)^{\oplus a_h}}.
\tag{24}
\]

Only finitely many summands contribute to any fixed energy, and the unique weight-zero vector lies in the vacuum summand. Equations (22)–(23) prove (21). Absolute convergence for \(|q|<1\) gives trace class for \(r^{L_0}\), \(0<r<1\).

[Henriques–Tener, arXiv:2506.08684v1, Theorem A, proved as Theorems 5.5 and 6.4](https://arxiv.org/html/2506.08684v1), integrates every unitary positive-energy Virasoro representation of this kind to the asserted holomorphic bounded \(*\)-representation. The annulus semigroup includes zero-width annuli, so trace class is asserted here only for the positive-width circular operators.

To establish local normality without assuming an integration theorem for arbitrary Virasoro modules, take the actual unitary lattice VOA for \(E_8^{\oplus3n}\), and restrict its net to the Virasoro subnet generated by the common stress-energy tensor. Choose a nonzero complex isotropic vector \(a\) in its Heisenberg space, so \((a,a)=0\). For every integer \(h\ge1\),

\[
v_h=(a_{-1})^h\mathbf1
\tag{24a}
\]

is nonzero and Virasoro primary of weight \(h\). Indeed, \([L_k,a_{-1}]=a_{k-1}\): the \(k=1\) action has zero Heisenberg charge, the possible \(k=2\) contractions vanish by \((a,a)=0\), and all higher actions annihilate the vector. Positivity of the lattice Hermitian form gives \(v_h\) positive norm. The generated unitary Virasoro module is \(L(24n,h)\).

The orthogonal projection onto its Hilbert completion commutes with \(L_0\), preserves energy Sobolev spaces, and commutes with the Virasoro modes on finite-energy vectors. Hence it commutes with the closed smeared stress-energy fields and reduces the Virasoro subnet. Its compression is therefore a locally normal representation of \(\mathrm{Vir}_{24n}\). This gives every summand in (24) as an actual subnet representation; their Hilbert direct sum is locally normal. Positive lowest weight excludes an invariant vector in every \(h>0\) summand, proving uniqueness of the invariant vacuum vector. ∎

Its flat eta character satisfies

\[
\chi_{\mathcal H_n}(b_n)=\frac n{12}\pmod{\mathbb Z},
\tag{25}
\]

because \([q^0]j^n\in24\mathbb Z\). This is nonzero whenever the original divisor is nontrivial.

The representation in (24) does not furnish a multiplication or state-field map creating all its primary states from the vacuum. In particular the Virasoro-generated algebra leaves the vacuum summand invariant, so the vacuum is not cyclic on the whole direct sum for that local algebra. It is therefore not a counterexample to the VOA proposition or to the accepted net theorem. It proves that positivity, the complete Virasoro relations, the annulus semigroup and modularity of the vacuum-shifted trace are insufficient for eta cancellation. A successful net argument must use further local fields and their sewing relations.

## Scope of lower-dimensional anomaly cancellation

The ordinary two-dimensional gravitational anomaly does not supply the missing information. Its spin classification group is \((I_{\mathbb Z}M\mathrm{Spin})^4\cong\mathbb Z\), and restriction to string bordism reduces a generator modulo 24, as in [Tachikawa–Yamashita, v2, Corollary D.9](https://arxiv.org/html/2108.13542v2#A4). The chiral theory with \(c_L=24n,c_R=0\) has anomaly integer \(\pm48n\), so its restriction is zero for every \(n\). The two traces \(j^n\) and \(j^n+1\) have the same central charge and gravitational cocycle but differ by \(n/12\) in (25). Thus the higher character-dependent phase cannot factor through this ordinary gravitational anomaly on the class of unitary Virasoro/annulus data just constructed.

A geometric string structure does supply useful surface-level trivializations. [Bunke, arXiv:0909.0846v2, Theorems 1.1 and 1.3](https://arxiv.org/html/0909.0846v2) constructs a section of a particular relative Pfaffian line, with connection derivative given by fiber integration of the string three-form. Such a trivializing section need not be parallel. Its existence is therefore not a statement that the flat character (11) vanishes. Adding the fusion and thin structure in loop-space transgression recovers the geometric string structure, by [Waldorf, arXiv:1403.5656v3, Theorem A](https://arxiv.org/html/1403.5656v3); it does not add a \(V\)-dependent trivialization of (11).

There is also a concrete limitation on invoking critical heterotic consistency directly. The physical compactification setup in Tachikawa–Yamashita, v2, §2.1 and equation (2.10), has internal charges

\[
(c_L,c_R)=\left(26-d_{\mathrm{phys}},
\frac32(10-d_{\mathrm{phys}})\right),
\qquad \nu=-22-d_{\mathrm{phys}}.
\tag{26}
\]

Matching the degree \(\nu=-48n\) forces \(d_{\mathrm{phys}}=48n-22\ge26\), and hence \(c_R=48-72n<0\). The given unitary chiral input with trivial right-moving sector is not such a critical unitary compactification. The all-degree mathematical anomaly map remains meaningful, but its vanishing cannot be imported from that restricted physical setup.

## Remaining operation

The analytic obstruction now exists as a finite, explicit, bordism-invariant phase, even for the original complex VOA class. Complete rationality and unitarity are not required to manufacture it. They would have to enter a proof of its triviality.

The remaining sufficient operation is a \(V\)-dependent cancellation of (11) on \(b_n\), compatible with the actual state-field correspondence or local-net sewing. Ordinary APS integrality proves only (13), leaving the eta and string-counterterm combination in (11); omitting that combination assumes the answer. The supplied annulus estimates establish the operators they state but do not make this additional combination zero. The unitary Virasoro witness shows precisely why an argument using only their annulus representation input cannot close that step.

The subsequent [OPE/Pfaffian construction](ope-boundary-trivialization.md) represents \(b_n\) by an exact string mapping torus, realizes its full phase as corrected inverse-Pfaffian holonomy with zero parity sign, and supplies a canonical parallel filling state on extending families. It also realizes the finite twist as the critical super-bundle of an actual fiberwise vertex superalgebra. The remaining compatibility is at the closing monodromy; the first universal stress-tensor differential, including the specified auxiliary corrections, does not supply it.

The [square-zero extension](square-zero-ope-model.md) equips the witness (24) with actual conformal vertex products and algebraic vacuum cyclicity, while preserving its character and nonzero phase. It has local integral models but fails simplicity, nondegenerate invariant pairing, rationality, cofiniteness, and holomorphy. Thus adding OPE identities alone is also insufficient. The [BRST/BV construction](pfaffian-ope-descent.md) supplies an exact finite resolution and Gaussian descent, but both retain the Pfaffian line and its prescribed connection.
