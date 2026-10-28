# Affine BRST determinant and its quantum normalization

The original BRST complex admits an actual finite BV construction compatible with its affine BPZ duality. Its Gaussian quantum master equation holds, and its residual Lagrangian retains the original \(D=\dim V_n\) physical states. The construction produces a semidensity line, not a canonical scalar partition function. Its polarized infinite determinant retains the eta character \(\chi_\eta^{\,nD}\).

The missing datum is a global normalization of the genus-one scalar term. It is invisible to the fiberwise quantum master equation, even with interactions: adding a field-independent genus-one function preserves that equation. The finite determinant and dihedral calculations in [the companion note](affine-bpz-line.md) locate the phase more precisely at the infinite vacuum-energy subtraction.

This analysis keeps the original relative complex and does not reuse the centered screened bracket whose Jacobi identity failed. No unitary structure is assumed. The finite constructions and deductions below await independent review; no universal divisibility result is claimed.

## Original relative and absolute complex

For \(n\ge2\), let
\[
U=\mathbb Ze\oplus\mathbb Zf,\qquad(e,f)=1,\qquad
Q=e+(n-1)f,\qquad Q^2=2(n-1).
\]
Let \(C_\alpha\) be the total-weight-zero relative BRST complex at momentum \(\alpha\). Its Euler index and BPZ duality are
\[
I(\alpha)=\sum_g(-1)^{g+1}\dim H^g(C_\alpha)
=c\!\left(-\frac{(\alpha-Q)^2}{2}\right),
\tag{1}
\]
\[
C_\alpha^g\times C_{2Q-\alpha}^{\,2-g}\longrightarrow\mathbb C.
\tag{2}
\]
Here \(Z_V=\sum c(k)q^k\), and \(c(0)=D\). Each \(C_\alpha\) is finite-dimensional because the matter ground weight is bounded below at fixed momentum and the smallest ghost energy is \(-1\).

The actual absolute ghost completion is
\[
C_\alpha^{\mathrm{abs}}=C_\alpha\oplus c_0C_\alpha
\tag{3}
\]
as a graded vector space. Its differential is the original BRST operator \(d\), including the ordinary zero-mode coupling; (3) is not asserted to split as complexes. The identities
\[
\{b_0,c_0\}=1,\qquad\{d,b_0\}=L_0=0
\tag{4}
\]
make the relative summand a subcomplex.

Absolute BPZ duality pairs ghost numbers summing to three and momenta summing to \(2Q\). The relative summand is isotropic for this absolute pairing, because the ghost pairing needs the \(c_0\) zero mode. Its half-dimensionality makes it Lagrangian after the standard string-field suspension. Equivalently, the relative pairing (2) is obtained by inserting the missing zero mode.

These are the ordinary BRST and zero-mode operations, not newly introduced screeners. The general BRST product and pairing conventions can be taken from [Lian–Zuckerman, §2](https://arxiv.org/html/hep-th/9211072v1).

## Finite quadratic BV model

Choose a finite momentum set \(F\) invariant under \(\alpha\mapsto2Q-\alpha\), and put
\[
E_F=\bigoplus_{\alpha\in F}C_\alpha^{\mathrm{abs}}[1],
\qquad
L_F=\bigoplus_{\alpha\in F}C_\alpha[1].
\]
The suspended absolute BPZ form is a nondegenerate odd symplectic form \(\Omega_F\). The actual differential \(d\) preserves it and preserves \(L_F\). Thus it has the quadratic Hamiltonian
\[
\mathcal S_F(x)=\frac12\Omega_F(x,dx).
\tag{5}
\]
In compatible linear Darboux coordinates the BV Laplacian satisfies
\[
\{\mathcal S_F,\mathcal S_F\}=0,\qquad
\Delta_{\mathrm{BV}}\mathcal S_F
=\frac12\operatorname{div}(d)=0.
\tag{6}
\]
The first equality is \(d^2=0\). For the second, \(d\) raises ghost number, so its finite linear supertrace is zero. Consequently
\[
\boxed{
\Delta_{\mathrm{BV}}
\left(e^{\mathcal S_F/\hbar}\rho_F^{1/2}\right)=0
}
\tag{7}
\]
for a constant Darboux semidensity \(\rho_F^{1/2}\).

The coordinate-invariant object in (7) is a semidensity. Odd symplectic transformations do not preserve a distinguished volume form; the canonical odd Laplacian acts on semidensities. This distinction is established in [Khudaverdian, *Semidensities on Odd Symplectic Supermanifolds*, §1–2 and §4.3](https://arxiv.org/html/math/0012256v1).

A cyclic splitting of the finite complex separates cohomology from contractible pairs. Formal Gaussian elimination of the contractible pairs gives a semidensity on residual cohomology. This is finite linear algebra: choose paired bases for boundaries and their contracted partners, integrate the corresponding quadratic pairs, and retain the unintegrated cohomology coordinates. It preserves the original physical Lagrangian; it does not replace its differential by \(d+tSb_0\).

Neither the existence of (7) nor a choice of cyclic contraction supplies a canonical scalar normalization of that residual semidensity.

## The physical index survives as a Lagrangian

For every centered isotropic momentum \(\beta\), including \(\beta=0\),
\[
H^1(C_{Q+\beta})\simeq V_n,\qquad
H^g(C_{Q+\beta})=0\quad(g\ne1).
\tag{8}
\]
For a ray parallel to \(e\), use the opposite light-cone component equal to \(n-1\); for a ray parallel to \(f\), use the component equal to one. The quartet coefficients are nonzero multiples of the nonzero oscillator number. The finite algebraic contraction therefore removes the longitudinal oscillators without any Hermitian hypothesis.

The absolute-relative sequence gives
\[
H^1(C_{Q+\beta}^{\mathrm{abs}})\simeq V_n,\qquad
H^2(C_{Q+\beta}^{\mathrm{abs}})\simeq V_n,
\tag{9}
\]
with \(b_0\) identifying the second copy with the first. BPZ pairs the ghost-one copy at \(\beta\) with the ghost-two copy at \(-\beta\).

Thus the residual finite BV space consists of physical fields and antifields. Choosing its original relative Lagrangian retains the \(D\)-dimensional physical space. Taking the full absolute Euler supertrace instead gives
\[
-D+D=0.
\]
That cancellation is a different observable. It cannot be used as a cancellation of the eta phase while still claiming the original relative index \(D\).

The unshifted critical relative form on \(V_n\) is symmetric. It does not canonically turn \(V_n\) into a symplectic space or force its rank to be even. The companion note gives the determinant-line and orientation calculation in detail.

## Affine charge in the master equation

The affine pairing is retained rather than replaced by an ordinary recentered product. A cyclic genus-zero OPE vertex has nonzero coefficient only when its incident momenta sum to \(2Q\). Every BPZ contraction removes two momenta whose sum is \(2Q\).

For a connected sewing graph with \(v\) vertices and \(e\) internal edges, this gives
\[
\sum_{\mathrm{external}}\alpha_i
=2Q(v-e)=2(1-g)Q,
\qquad g=e-v+1.
\tag{10}
\]
This is an exact charge count for any such graph. It does not assume convergence or construction of a complete higher-genus theory for the indefinite auxiliary algebra.

In the grading by incident state labels, the BV antibracket and Laplacian remove charge \(2Q\). A homogeneous master action may therefore be organized as
\[
\mathcal S=\sum_{g\ge0}\hbar^g\mathcal S_g,\qquad
\deg_{\mathrm{mom}}\hbar=2Q,\qquad
\deg_{\mathrm{mom}}\mathcal S_g=2(1-g)Q.
\tag{11}
\]
This records the background charge in the loop parameter. It does not erase the earlier failure of an ordinary centered Lie bracket.

## Exact genus-one scalar freedom

Equation (11) gives genus-one terms momentum zero. Suppose a family of BV semidensities satisfies the fiberwise quantum master equation, with modular parameter \(\tau\). For any field-independent function \(F(\tau)\),
\[
\boxed{\mathcal S\longmapsto
\mathcal S+\hbar F(\tau)}
\tag{12}
\]
preserves that equation. Both the antibracket and \(\Delta_{\mathrm{BV}}\) differentiate field variables, so they annihilate \(F\). The quantum state is multiplied by \(e^{F(\tau)}\).

This remains true with interactions and every retained nonvacuum OPE term. It is not only a limitation of the Gaussian approximation. The added term has exactly the allowed genus-one charge. Thus a fiberwise quantum master equation cannot determine the scalar modular multiplier.

If a compatible flat connection has also been supplied, its locally constant scalar ambiguity is the corresponding version of this statement. Tensoring with a flat character line leaves the local equations and local flatness unchanged. Global equivariance and a prescribed vacuum normalization must distinguish these possibilities.

A choice that multiplies the answer by an inverse eta factor is therefore an added normalization, not a consequence of (7) or (12). To use it for Lin–Pei, it must be constructed from the actual theory and shown to preserve the original character observable.

## Finite determinant and infinite vacuum phase

The companion [affine BPZ calculation](affine-bpz-line.md) constructs the polarized Clifford oscillator determinant from the original self-dual relative complexes. On one null ray the cohomology has rank \(D\) at every positive oscillator number \(m\). At cutoff \(N\), the centered Hamiltonian gives
\[
Z_{N,D}(q)
=q^{-D N(N+1)/4}\prod_{m=1}^{N}(1-q^m)^D.
\tag{13}
\]
Its \(2n\)-th power is \(T\)-invariant for every pair of integers \(n,D\): its vacuum exponent is
\[
-\frac{nD\,N(N+1)}2\in\mathbb Z.
\tag{14}
\]
Thus finite BPZ duality and every such finite cancellation pass even when \(12\nmid nD\).

The infinite vacuum subtraction used by the holomorphic eta determinant replaces
\[
\sum_{m\ge1}m\quad\text{by}\quad\zeta(-1)=-\frac1{12}.
\]
Its vacuum factor is then \(q^{D/24}\), and
\[
Z_{\infty,D}=\eta(\tau)^D,\qquad
Z_{\infty,D}^{\,2n}(\tau+1)
=e^{2\pi i nD/12}Z_{\infty,D}^{\,2n}(\tau).
\tag{15}
\]
This is the exact location of the remaining residue. Finite-cutoff invariance does not pass through the required vacuum renormalization without a comparison of its scalar counterterm.

The zero centered-momentum space is kept as residual physical data. Adding and tracing a full graded Clifford zero-mode module is different: an invertible odd Clifford generator makes its uninserted supertrace zero when \(D>0\). That vanishing does not recover the required coefficient \(D\).

## A genuine Pfaffian retains the same kind of character

The obstruction is not merely hypothetical freedom to attach an arbitrary line. In [Freed, *On Determinant Line Bundles*, §4, equation (4.9) and the following paragraph](https://people.math.harvard.edu/~dafr/detsur.pdf), the odd-spin torus Dirac family has a genuine Pfaffian line, with its Quillen metric and connection. A holomorphic section satisfies
\[
s^4=\eta(\tau)^4\,d\tau.
\]
Its flat section transforms under the metaplectic group by the order-24 eta character. The holonomy is expressed through the mapping-torus \(\xi\)-invariant. Square-root determinant geometry and flatness therefore coexist with this nontrivial character.

The comparison here is at the explicitly matching eta factor. No identification of the entire VOA BRST family with a geometric Dirac family is assumed. The example excludes the inference that a Pfaffian or a flat determinant connection automatically removes its modular phase.

With the normalization from the [scalar Borcherds product](brst-denominator.md), the remaining flat factor of its \(2n\)-th power is exactly
\[
\boxed{\chi_\eta^{\,nD},\qquad
\chi_\eta(T)=e^{2\pi i/12}.}
\tag{16}
\]
Its triviality is the original condition \(12\mid nD\).

## Useful next interface

The original complex now has a concrete BV semidensity construction and a definite polarized determinant. A new proof needs a comparison that fixes the genus-one scalar term globally. Concretely, it must provide an \(SL_2(\mathbb Z)\)-equivariant normalization whose comparison with (15) preserves the prescribed vacuum and original relative index, and whose character is the inverse of (16), or prove directly that (16) is trivial.

A local quantum master equation, a finite quadratic-line orientation, and a finite-cutoff dihedral reflection do not supply that datum. A complete global sewing construction could in principle supply it; the present work does not rule out that route or assert it from the available finite complex.
