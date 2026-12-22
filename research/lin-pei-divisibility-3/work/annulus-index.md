# Annulus determinant and the exact index obstruction

For a unitary target VOA, the actual vacuum representation produces a character-sensitive equivariant determinant line, an ordinary Toeplitz index equal to \(-n\dim V_n\), and a finite circle eta phase equal to \(-n\dim V_n/12\) modulo integers. The full annulus Fredholm determinant gives a second analytic formulation: Lin–Pei holds precisely when a specified fractional determinant has no branch at its critical spectral zero.

These constructions keep the original conformal grading and require no integral VOA order. They identify the extra descent or root operation that an index proof must supply. They do not establish that operation. The nonunitary part of the target remains outside the analytic net construction.

Research date: 2026-10-28. [ENTRY.md](../ENTRY.md) was reread in full. The supplied September 25, 2026 [VOA–net theorem](../input/openai/unitary-voa-conformal-nets/README.md), pinned at commit 1581d4c, is adopted under its stated unitary hypotheses without a new audit. The calculations below are author derivations, not independently reviewed.

## Actual analytic input

Let \(V\) be strongly rational, holomorphic and unitary, with \(c=24n\), \(n\ge1\). Write

\[
\mathcal H=\widehat{\bigoplus}_{r\ge0}V_r,\qquad
H=V_n,\qquad D=\dim H.
\]

The supplied theorem provides the completely rational net and its actual positive-energy projective representation \(U\) of
\(G=\operatorname{Diff}^+(S^1)\). Normalize rotations by

\[
U(r_\theta)=e^{i\theta L_0}.
\tag{1}
\]

Thus the vacuum has rotation weight zero, and \(H\) has rotation weight \(n\). The cylinder evolution with the character normalization is \(q^{L_0-n}\), not \(q^{L_0}\).

All infinitesimal expressions below act first on finite-energy vectors. Polynomial energy bounds give their common smooth domain. For the standard positive-energy integration and smooth-domain framework, see [Goodman–Wallach, Projective unitary positive-energy representations of Diff(\(S^1\))](https://doi.org/10.1016/0022-1236(85)90090-4), and the energy-domain discussion in [Carpi–Del Vecchio–Iovieno–Tanimoto, Positive energy representations of Sobolev diffeomorphism groups of the circle](https://doi.org/10.1007/s13324-020-00429-5).

If \(D=0\), the requested divisibility is immediate. The interesting case below is \(D>0\).

## Relative determinant over the diffeomorphism orbit

Let \(R\cong S^1\) be the rotation subgroup and let \(\mathcal B=G/R\). For \(gR\in\mathcal B\), define finite-dimensional subspaces of the fixed Hilbert space \(\mathcal H\) by

\[
E_n(gR)=U(g)H,\qquad E_0(gR)=U(g)\mathbb C\mathbf1.
\tag{2}
\]

These are well defined: a scalar change of the projective lift does not change a subspace, and right multiplication by a rotation preserves both original subspaces. They form finite-rank bundles, with \(E_0\) a line bundle. Define

\[
\boxed{\mathcal L_n=\det E_n\otimes E_0^{\otimes(-D)}.}
\tag{3}
\]

**Proposition.** The line (3) is an honest \(G\)-equivariant line bundle, independent of choices of projective lifts. Its isotropy character at the identity coset is

\[
r_\theta\longmapsto e^{i\theta nD}.
\tag{4}
\]

**Proof.** The action of \(U(h)\) sends each subspace in (2) to the subspace labelled by \(hgR\). A scalar \(z\) multiplying \(U(h)\) multiplies its action on \(\det E_n\) by \(z^D\), and its action on \(E_0^{\otimes(-D)}\) by \(z^{-D}\). The factors cancel, including the projective multiplier in a composition. Equation (1) gives (4). ∎

This construction uses the finite-energy subspace as an actual subspace of a Hilbert representation, rather than treating its spectral projection as a sector intertwiner.

### Curvature calculation

Let \(P\) be the orthogonal projection onto \(H\). Equip \(E_n\) with the Grassmannian connection \(P(g)d\), where \(P(g)=U(g)PU(g)^*\), and use the corresponding determinant connection. In complexified infinitesimal directions represented by operators \(A,B\), its curvature trace at the identity coset is

\[
\Omega_n(A,B)=
\operatorname{Tr}\bigl(P[[A,P],[B,P]]P\bigr)
=-\operatorname{Tr}\bigl(P[A,B]P\bigr).
\tag{5}
\]

The last equality uses the vanishing of the trace of the finite-dimensional commutator \([PAP,PBP]\). It is therefore valid even though the ambient representation is infinite dimensional. All the operators appearing in the trace have finite-dimensional input and output at this point.

For Fourier directions \(L_m,L_{-m}\), \(m\ge1\), the Virasoro relation gives

\[
\begin{aligned}
\Omega_n(L_m,L_{-m})
&=-D\left(2mn+\frac c{12}(m^3-m)\right)
=-2nDm^3,\\
\Omega_0(L_m,L_{-m})
&=-\frac c{12}(m^3-m)
=-2n(m^3-m).
\end{aligned}
\tag{6}
\]

Thus the relative determinant connection has

\[
\boxed{\Omega_{\mathcal L_n}(L_m,L_{-m})=-2mnD.}
\tag{7}
\]

The sign in (5) fixes the curvature convention; reversing the convention reverses all three displayed curvatures. The important cancellation is exact: subtracting \(D\) vacuum determinant lines removes the central Virasoro term and leaves the ordinary rotation weight \(nD\).

## Exact root and index criterion

**Theorem.** The relative determinant line \(\mathcal L_n\) admits a \(G\)-equivariant twelfth root if and only if

\[
12\mid nD.
\tag{8}
\]

**Proof.** A \(G\)-equivariant line bundle on the homogeneous space \(G/R\) is determined by its one-dimensional representation on the fibre over the identity coset. The continuous characters of \(R=S^1\) are precisely \(e^{i\theta b}\), \(b\in\mathbb Z\). The character (4) is a twelfth power precisely when \(nD=12b\) for such an integer. Conversely that character \(b\) defines the required associated line \(G\times_R\mathbb C_b\). ∎

There are two important distinctions in this statement.

First, the underlying base \(\mathcal B\) is contractible. One can identify its cosets with orientation-preserving diffeomorphisms fixing \(0\). Their lifts satisfy \(f(0)=0\), \(f(\theta+2\pi)=f(\theta)+2\pi\) and \(f'>0\). The interpolation \((1-t)f(\theta)+t\theta\) preserves these properties and contracts the space. Thus the ordinary line (3) always admits a twelfth root. Only equivariance detects (8).

Second, after replacing \(G\) by its universal covering group, the rotation stabilizer becomes \(\mathbb R\). The character

\[
\theta\longmapsto e^{i\theta nD/12}
\tag{9}
\]

then exists for every \(n,D\). Its descent through the deck transformation \(\theta\mapsto\theta+2\pi\) is exactly (8). Consequently an operation defined only for lifted annuli or lifted diffeomorphisms does not yet provide the needed root.

There is an explicit ordinary index attached to (4). On the Hardy space
\(H^2(S^1,H)\), multiplication by \(z^n I_H\) is the \(n\)-fold unilateral shift on each of \(D\) summands. Its kernel is zero and its cokernel is

\[
\operatorname{span}\{1,z,\ldots,z^{n-1}\}\otimes H,
\]

so

\[
\operatorname{ind}T_{z^nI_H}=-nD.
\tag{10}
\]

Equivalently the scalar determinant symbol is \(z^{nD}\). An ordinary circle-valued twelfth root of this symbol exists precisely when (8) holds; its Toeplitz index would then be \(-nD/12\). Declaring a fractional Toeplitz index before constructing that root would assume the conclusion.

## Finite circle eta realization

The same obstruction has a finite-rank Dirac realization with completely specified domain. Put \(\alpha=n/12\), and consider

\[
\mathscr D_\alpha=-i\frac d{d\theta}
\]

on \(L^2([0,2\pi],H)\), with self-adjoint domain

\[
\operatorname{dom}\mathscr D_\alpha
=\{f\in H^1([0,2\pi],H):
f(2\pi)=e^{2\pi i\alpha}f(0)\}.
\tag{11}
\]

The boundary twist is exactly \(U(r_{2\pi/12})|_H\). Its eigenvalues are \(k+\alpha\), \(k\in\mathbb Z\), each with multiplicity \(D\). Let \(\xi=(\eta(0)+\dim\ker)/2\) be the reduced eta invariant.

**Proposition.**

\[
\boxed{
\xi(\mathscr D_\alpha)-\xi(\mathscr D_0)
\equiv-\frac{nD}{12}\pmod{\mathbb Z}.
}
\tag{12}
\]

**Proof.** If \(a=\{\alpha\}\in(0,1)\), the spectral definition gives

\[
\eta_{\mathscr D_\alpha}(s)
=D\bigl(\zeta(s,a)-\zeta(s,1-a)\bigr).
\]

Using \(\zeta(0,a)=1/2-a\), one obtains
\(\xi(\mathscr D_\alpha)=D(1/2-a)\). The untwisted operator has symmetric nonzero spectrum and a \(D\)-dimensional kernel, hence \(\xi(\mathscr D_0)=D/2\). Their difference is \(-Da\equiv-D\alpha\pmod{\mathbb Z}\). For integral \(\alpha\), both spectra agree and the same congruence is immediate. The zeta value used here is the \(m=0\) case of [DLMF equation 25.11.14](https://dlmf.nist.gov/25.11.E14). ∎

Thus the eta phase is the inverse determinant of the twelfth rotation:

\[
\exp\left(2\pi i\bigl[\xi(\mathscr D_\alpha)-\xi(\mathscr D_0)\bigr]\right)
=\det(U(r_{2\pi/12})|_H)^{-1}.
\tag{13}
\]

This is an ordinary finite-rank twist of a one-dimensional elliptic operator. It uses neither an infinite-dimensional Dirac operator nor a hypothetical TMF class. Its existence does not force the phase to be one: twisted boundary conditions admit precisely these phases. An APS or spectral-flow index along an interpolation retains the same eta correction. Removing that correction requires an additional geometric trivialization, which in this construction is the descent in (9).

The older [finite relative eta construction](../../lin-pei-divisibility-2/work/net-relative-pairing.md) detects the same Lin–Pei residue on specified high-dimensional string bordism classes. Equation (12) is a different, direct circle realization from the actual finite-energy rotation. It does not replace the older missing bordism-cancellation theorem.

## Full annulus Fredholm determinant

Fix \(0<q<1\). The actual shifted annulus operator

\[
A_q=q^{L_0-n}
\tag{14}
\]

is positive and trace class. Its eigenvalue on \(V_m\) is \(q^{m-n}\), and its trace is the original character \(Z_V(q)\). Define its ordinary Fredholm determinant

\[
\mathfrak D_V(q,z)
=\det\nolimits_F(I-zA_q)
=\prod_{m\ge0}(1-zq^{m-n})^{\dim V_m}.
\tag{15}
\]

Trace-class convergence makes (15) entire in \(z\). The finitely many eigenvalues larger than one cause no difficulty. At \(z=1\), only the critical eigenspace \(V_n\) contributes a zero, so

\[
\boxed{
\mathfrak D_V(q,z)=(1-z)^D G_q(z),
\qquad G_q\text{ holomorphic},\quad G_q(1)\ne0.
}
\tag{16}
\]

The nonvanishing statement follows by removing the isolated eigenvalue \(1\); the remaining trace-class determinant has no zero there. A sufficiently small disc around \(z=1\) therefore admits a holomorphic logarithm of \(G_q\).

**Corollary.** A local branch of
\[
\mathfrak D_V(q,z)^{\,n/12}
\tag{17}
\]
extends single-valuedly and holomorphically through \(z=1\) if and only if \(12\mid nD\).

**Proof.** The nonzero factor \(G_q^{n/12}\) has a holomorphic branch on the disc. The other factor has local exponent \(nD/12\), which is a nonnegative integer precisely under the stated condition. ∎

This criterion retains the full annulus operator and its exact vacuum shift. It does not insert a finite-energy projector into a sector diagram. The operator theory guarantees (15), but does not furnish the fractional-root operation (17). A prospective geometric determinant construction must identify an actual single-valued line or section whose local expression is (17), with the chosen normalization. Giving another trace-class operator or another branch on the universal cover is insufficient.

## Remaining mathematical step

The analytic carriers now have precise, finite tests:

* an honest relative determinant line of rotation weight \(nD\);
* a Toeplitz index \(-nD\);
* a reduced eta phase \(-nD/12\) with explicit twisted boundary condition;
* a full-annulus determinant whose critical zero has multiplicity \(D\).

The universal assertion would follow from a construction forcing the equivariant root (8), or the normalized local determinant extension (17). The present derivations do not force either. They show that the needed factor twelve is a genuine descent condition, not a consequence of ordinary Fredholm integrality, finite energy multiplicity, or existence of lifted annulus operators. A successful completion must supply extra compatibility with actual VOA sewing or another character-sensitive geometric operation.
