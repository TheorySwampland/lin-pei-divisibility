# Relative ghost trace and its torsion pole

The actual ghost charges in the hidden \(N=2\) completion give a meromorphic Jacobi kernel of index \(n\). A theta connection repairs its relative zero-mode extraction and produces a weight-zero Jacobi function normalized to one at \(z=0\). For \(n\ge3\), the repaired function has an explicit nonzero double pole at every nonzero \((n-1)\)-torsion point. No nonzero finite sum of the ordinary picture changes described below removes this entire divisor.

This is a concrete meromorphic completion of the ghost calculation, not an integral weak Jacobi genus. The relative BRST deformation retract preserving \(D=\dim V_n\) remains valid, but its cohomology equivalence does not preserve a trace flavored by a current under which the differential has charge one.

Research date: 2026-10-28. [ENTRY.md](../ENTRY.md) was reread in full. The preceding [ghost supersymmetric index](ghost-supersymmetric-index.md) and [relative BV retract](ghost-supersymmetry-map.md) are retained with their stated Fock domains. This note concerns pictures and polarizations of that construction; no VOA family scan or independent review was performed.

## Charge and convergent oscillator kernel

Let \(n\ge2\) and \(k=n-1\). The hidden \(N=2\) current at parameter \(\lambda=2-n\) has charges

\[
(\widetilde b,\widetilde c):(-1,1),\qquad
(b,c):(n,-n),\qquad
(\beta,\gamma):(k,-k).
\tag{1}
\]

The first two pairs anticommute and the last pair commutes. The current level is
\(1+n^2-k^2=2n\), giving Jacobi index \(n\). These are the actual fields of [Figueroa-O'Farrill, arXiv:hep-th/9507145v1, §§3–4](https://arxiv.org/pdf/hep-th/9507145v1), specialized and calculated in the preceding note.

Write \(q=e^{2\pi i\tau}\), \(y=e^{2\pi iz}\), and use the odd theta function with periods \(1,\tau\). Normalize

\[
\Theta(\tau,z)=\frac{\theta_1(\tau,z)}{i\eta(\tau)}.
\]

The meromorphic oscillator determinant for (1), in a fixed periodic spin sector and symmetric zero-mode normalization, is

\[
\mathcal K_n(\tau,z)
=\frac{\Theta(\tau,z)\Theta(\tau,nz)}
{\Theta(\tau,kz)}.
\tag{2}
\]

Up to the displayed vacuum monomial its product is explicit:

\[
\begin{aligned}
\mathcal K_n
={}&q^{1/12}y^{-1}
\frac{(1-y)(1-y^n)}{1-y^k}\\
&\times\prod_{r\ge1}
\frac{(1-yq^r)(1-y^{-1}q^r)
(1-y^nq^r)(1-y^{-n}q^r)}
{(1-y^kq^r)(1-y^{-k}q^r)}.
\end{aligned}
\tag{3}
\]

The commuting geometric-series trace converges absolutely in

\[
|q|<|y^k|<1.
\tag{4}
\]

The fermionic factors cause no further occupation-number restriction. Formula (3) then continues meromorphically to all \(z\). Finite changes of vacuum convention or picture shift introduce nonzero \(q,y\) monomials and signs; those must be retained when comparing actual modules. Formula (2) is the universal charged oscillator factor, not an assertion that the whole indefinite-lattice matter trace converges.

Theta transformations give weight zero and index \(n\), with modular multiplier \(\chi_\eta\), the character of \(\eta^2\). Indeed each \(\Theta\) has that character, and the exponent in (2) is \(1+1-1=1\). The elliptic signs cancel because \(1+n-k=2\). The theta transformations used here are the standard ones recorded in [DLMF §20.7(viii)](https://dlmf.nist.gov/20.7.viii), after replacing its angular argument by \(\pi z\).

## A theta connection that repairs the relative zero

The original relative operation divides by \(1-y\), which introduces the extra elliptic ratio \((1-y)/(1-qy)\). A geometric replacement can be built from the same oscillator determinant. Put

\[
e(\tau,z)=\frac{\theta_1(\tau,z)}{i\eta(\tau)^3},
\qquad
F_n(\tau,z)=\frac{e(\tau,z)e(\tau,nz)}{e(\tau,kz)}.
\tag{5}
\]

Then \(\mathcal K_n=\eta^2F_n\). The function \(F_n\) has weight \(-1\), index \(n\), and trivial modular character. It is odd in \(z\), and

\[
e(\tau,z)=-2\pi iz+O(z^3),
\qquad
F_n(\tau,z)=-2\pi i\frac nk z+O(z^3).
\tag{6}
\]

Let \(D_z=(2\pi i)^{-1}\partial_z\). Define

\[
\boxed{
\nabla_n F_n=D_zF_n-2nF_nD_z\log e(\tau,z),
\qquad
A_n=\frac{k}{n(2n-1)}\nabla_nF_n.
}
\tag{7}
\]

**Proposition.** The function \(A_n\) is a meromorphic Jacobi form of weight zero and index \(n\), with trivial character, and \(A_n(\tau,0)=1\).

**Proof.** Under \(z\mapsto z+\ell\tau+\mu\), differentiating the index-\(n\) law adds \(-2n\ell F_n\), while \(D_z\log e\) changes by \(-\ell\). These contributions cancel in (7). Under a modular transformation, \(D_zF_n\) acquires the extra term \(2nc z F_n/(c\tau+d)\) after the weight factor is separated; \(D_z\log e\) acquires \(cz/(c\tau+d)\). These also cancel. Thus the derivative raises the weight from \(-1\) to zero while preserving the index. From (6),
\[
\left.\nabla_nF_n\right|_{z=0}
=-\frac nk+2n\frac nk=\frac{n(2n-1)}k,
\]
which proves the normalized value. ∎

This is an explicit repair of the elliptic law, derived from the actual ghost charge ratio. It is not yet an operator trace on a BRST completion: the connection insertion and its scalar normalization require such a realization. Its divisor shows a further obstruction even at the level of meromorphic functions.

## Nonzero principal part at every nontrivial torsion point

Assume \(n\ge3\), so \(k\ge2\), and let

\[
z_0\notin\mathbb Z+\tau\mathbb Z,
\qquad kz_0\in\mathbb Z+\tau\mathbb Z.
\tag{8}
\]

The zero of \(e(\tau,kz)\) is simple. Neither numerator vanishes: \(e(\tau,z_0)\ne0\), and \(nz_0=z_0+kz_0\) is congruent to \(z_0\) modulo the period lattice. Therefore

\[
F_n(\tau,z)=\frac{R_{z_0}}{z-z_0}+O(1),
\qquad
\boxed{
R_{z_0}
=\frac{e(\tau,z_0)e(\tau,nz_0)}
{k\,\partial_z e(\tau,kz_0)}\ne0.
}
\tag{9}
\]

Here \(\partial_z e(\tau,kz_0)\) denotes the derivative in the second argument of \(e\), evaluated at \(kz_0\); the separate chain-rule factor \(k\) is displayed.

Since \(D_z\log e(\tau,z)\) is regular at \(z_0\), the connection term in (7) has only a simple pole there. The derivative gives the nonzero double-pole coefficient

\[
\boxed{
A_n(\tau,z)
=-\frac{kR_{z_0}}{2\pi i\,n(2n-1)}
\frac1{(z-z_0)^2}
+O((z-z_0)^{-1}).
}
\tag{10}
\]

Thus neither the relative zero-mode repair nor multiplication by a nonzero \(z\)-independent matter trace can make \(A_n\) weak Jacobi. This obstruction is uniform in \(n\ge3\).

For the boundary value \(n=2\), the denominator in (5) cancels and \(F_2=e(\tau,2z)\). The repaired function is holomorphic in \(z\), but its constant Fourier term is
\[
A_2(\tau,z)=\frac{y^{-1}+4+y}{6}+O(q).
\tag{11}
\]
The normalization to value one has therefore lost integrality. This is a boundary check of the symbolic construction, not a verification of a VOA family.

## Finite picture changes cannot cancel the entire divisor

For a commuting oscillator with monomial \(X=q^a y^b\), reversing its Fock polarization changes its rational character according to
\[
\frac1{1-X^{-1}}=-\frac{X}{1-X}.
\tag{12}
\]
A fermionic reversal similarly gives
\[
1-Y^{-1}=-Y^{-1}(1-Y).
\tag{13}
\]
Consequently any finite oscillator polarization change multiplies the meromorphic character by a nonzero Laurent monomial and a sign. The accompanying [ghost polarization calculation](ghost-polarization-character.md) treats the actual zero-mode differential and compact-support alternative, with their parity and charge shifts.

**Theorem.** Fix the spin sector and the kernel (5), with \(n\ge3\). No nonzero finite signed combination of finite picture changes of this kernel is holomorphic in \(z\). The same holds after applying the connection in (7).

**Proof.** Such a combination has the form \(P(\tau,y)F_n(\tau,z)\), where, for fixed generic \(\tau\), \(P\) is a Laurent polynomial in \(y\). Choose one \(z_0\) satisfying (8). Its translates \(z_0+\ell\tau\), \(\ell\in\mathbb Z\), are still nontrivial \(k\)-torsion points on the elliptic curve, and every corresponding principal part is nonzero by the elliptic transformation law. In the \(y\)-plane these are infinitely many distinct points \(y_0q^\ell\). A nonzero Laurent polynomial cannot vanish at all of them. Hence at least one pole remains.

After applying the connection, the product rule gives
\[
\nabla_n(PF_n)=P\nabla_nF_n+(D_zP)F_n.
\]
Its double-pole coefficient at each torsion translate is \(P\) times the nonzero coefficient (10); the second term has at most a simple pole. The same infinite-zero argument applies. ∎

The theorem allows finite signed sums and finite virtual complexes, not merely one polarization. Such sums can cancel individual principal parts, but cannot remove the full elliptically repeated divisor unless their meromorphic character is zero. A zero meromorphic result cannot have the required nonzero value \(D\) as a holomorphic Jacobi function. Distributional traces supported at the convergence walls are a different object and are not included in this assertion.

The companion note gives an additional arithmetic obstruction already in the zero-mode complex. With \(S_k(y)=1+y+\cdots+y^{k-1}\), its character is
\[
\chi_+(y)=\frac{1-y^{-n}}{1-y^{-k}}
=y^{-1}\frac{S_{k+1}(y)}{S_k(y)}.
\tag{13a}
\]
For a finite signed combination of normalized one-class pictures, write its multiplier as \(P(y)\in\mathbb Z[y^{\pm1}]\). Its retained quartet Euler multiplicity is \(P(1)\). Since \(S_k\) and \(S_{k+1}\) are coprime, cancellation of all nonidentity \(k\)-th-root poles forces \(S_k\mid P\), hence \(k\mid P(1)\). Thus even this smaller cancellation cannot retain one quartet class for \(k\ge2\). The rational limit \(\chi_+(1)=n/k\) is not the cohomology Euler characteristic; the latter is one, and the discrepancy is precisely why flavored chain traces cannot be replaced by cohomology traces without a comparison.

## Full spectral flow and trace convergence

The ordinary picture expansions occupy different convergence annuli. In the normalization (4), shifting the commuting polarization by \(p\) changes its geometric-series domain to
\[
|q|^{p+1}<|y^k|<|q|^p.
\tag{14}
\]
Adjacent open annuli are disjoint. There is therefore no common domain of absolute Fock-trace convergence for a direct sum containing all these pictures. Meromorphic continuation can compare their formulas, but does not turn that sum into a convergent trace.

Pure integral \(N=2\) spectral flow also does not produce a new holomorphic sum of the continued kernel. Its normalized transform is
\[
q^{ns^2}y^{2ns}F_n(\tau,z+s\tau)=F_n(\tau,z),
\qquad s\in\mathbb Z.
\tag{15}
\]
Thus an undamped sum of these analytically continued sectors repeats the same nonzero meromorphic function and fails even the term-to-zero test. The same identity holds for \(A_n\). Adding arbitrary damping or charge-dependent coefficients changes the proposed state-space trace and requires new data; it is not supplied by the spectral-flow identity itself.

This does not rule out every infinite derived construction. A complex that glues different pictures with new maps, supports, boundary terms or additional sectors can have information not contained in (12)–(15). It must establish its own convergent or formal graded trace and prove the ordinary Jacobi transformation law after taking the relevant relative cohomology.

## Cohomological and Thom boundary

In the Koszul quartet, \(Q_{\mathrm K}=\operatorname{Res}(b\gamma)\) has \(J_0\)-charge one:
\[
[J_0,Q_{\mathrm K}]=Q_{\mathrm K}.
\tag{16}
\]
Therefore \(y^{J_0}\) is not a chain map. An acyclic pair in adjacent cohomological degrees and adjacent charges contributes a nonzero multiple of \(1-y\) to the flavored Euler trace. The actual contraction preserving \(D\) at \(y=1\) does not justify identifying flavored traces before and after contraction.

The local compact-support replacement has the same issue. For \(Q=x\partial_\theta\), replacing \(\mathbb C[x]\) by principal parts \(\mathbb C[x,x^{-1}]/\mathbb C[x]\) preserves a single cohomology class only after its specified parity and charge shift; its rational denominator remains. Multiplying by the literal Thom Euler factor \(1-X\) is instead a derived restriction at \(x=0\). The restricted differential is zero, and both exterior classes survive. This changes the cohomology and gives zero unflavored Euler characteristic. The complete mode and charge calculation is in [ghost-polarization-character.md](ghost-polarization-character.md).

Accordingly the simple theta/Thom operation repairs the transformation law only as the meromorphic function (7); the ordinary finite-picture and local compact-support operations do not remove its torsion divisor while retaining the original relative index. A successful continuation needs an actual additional sector or gluing operation canceling the principal parts (9)–(10), together with a comparison preserving \(D\). The universal Lin–Pei proposition remains unresolved.
