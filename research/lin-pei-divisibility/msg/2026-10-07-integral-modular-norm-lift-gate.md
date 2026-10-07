# Integral modular norm-lift gate

The full [entry](../ENTRY.md) governs this bounded follow-up to the [ternary filtration gate](2026-10-07-ternary-signed-theta-filtration-gate.md). Lacia applies the Markdown style skill. The result below is an exact criterion for repairing the modular norm lift in the original coefficient labels. It does **not** decide the criterion for the actual theta difference and supplies no new divisibility theorem.

## Original integral module

Retain the actual moving theta difference and coefficientwise norm lift from the [integral neighbor comparison](2026-10-07-dyadic-order-nine-integral-neighbor-comparison.md):

\[
y=c-c_{\mathrm a}=3Nz_{\mathrm{coef}},\qquad
x=y/3,\qquad N=1+\tau+\tau^2,\qquad \tau x=x.
\tag{1}
\]

First let \(V_{\mathbb Q}\) be the subspace of the complex holomorphic vector-valued modular-form space of weight \(3t\), for the same moving Weil representation, consisting of forms whose Fourier coefficients in the **original coset labels** are rational. Define its coefficient lattice and then its three-adic completion by

\[
M_{(3)}=V_{\mathbb Q}\cap\mathbb Z_{(3)}[A][[q^{1/3}]],
\qquad M=M_{(3)}\otimes_{\mathbb Z_{(3)}}\mathbb Z_3.
\]

The Fourier expansion embeds this completion in the formal coefficient module below. Holomorphy and the transformation law are imposed before completion; an arbitrary \(\mathbb Z_3\)-coefficient series is not being treated as a complex analytic function. Since \(\tau\) commutes with the Weil representation and permutes the original labels, it preserves both lattices. The module \(M\) is three-torsion-free. The actual \(x\) already belongs to \(M_{(3)}^\tau\): it has rational theta coefficients, division by three preserves modularity, and the established orbit count proves its coefficient integrality.

Let \(Q=\mathbb Z_3[A][[q^{1/3}]]\) be the ambient formal coefficient module. Equation (1) gives \(x\in NQ\). It does not give \(x\in NM\).

Integrality is measured in the original theta labels at infinity, with the full modular law transporting the cusp frame. The normalized Weil Fourier matrix has powers of three in its denominator, so the unchanged raw basis need not be stable under it. Enlarging the coefficient lattice to make Fourier transformations integral would change the question and could lose the label arithmetic needed in \(H=\langle f,z\rangle\).

## Exact repair criterion

For every three-torsion-free \(\mathbb Z_3\)-module \(M\) with \(\tau^3=1\), and every \(x\in M^\tau\),

\[
\boxed{x\in NM
\quad\Longleftrightarrow\quad
\overline x\in(\tau-1)^2(M/3M).}
\tag{2}
\]

Necessity follows from \(N\equiv(\tau-1)^2\pmod3\). Conversely, lift the asserted preimage to \(F\in M\) and write \(x=NF+3w\), with \(w\in M\). Invariance of \(x,NF\), together with three-torsion-freeness, gives \(\tau w=w\). Hence \(Nw=3w\), and \(z=F+w\) is an integral modular solution of \(Nz=x\).

Equivalently, the rational modular solution \(x/3=y/9\) can be repaired precisely when

\[
\boxed{\exists u\in M\cap\ker N:\quad u\equiv-x\pmod{3M};
\qquad z=(x+u)/3.}
\tag{3}
\]

Indeed, a lift \(z\) gives \(u=3z-x\). Conversely the displayed formula is integral and satisfies \(Nz=x\). Starting from the witness \(F\) in (2), one may take \(u=(3-N)F\), since \(N^2=3N\). Thus (3) describes the allowed modular kernel correction without asserting it exists.

For the actual coefficientwise lift, the unresolved obstruction is the class of \(x\) in

\[
\mathcal O_M
=\frac{M^\tau\cap NQ}{NM}
=\ker\!\left[
\widehat H^0(C_3,M)\longrightarrow\widehat H^0(C_3,Q)
\right].
\tag{4}
\]

Here \(\widehat H^0(C_3,M)=M^\tau/NM\). Every class is killed by three, because \(Nv=3v\) on invariant elements. Equation (2) identifies its vanishing inside the reduction of the holomorphic modular-form module, not inside the larger space of arbitrary Fourier coefficients.

## Why saturation is insufficient

Take the regular coefficient module \(Q_0=\mathbb Z_3[C_3]\), put \(u_0=1+\tau+\tau^2\), and set \(M_0=\mathbb Z_3u_0\). The inclusion \(M_0\subset Q_0\) is saturated: \((1,1,1)\) is a primitive vector. Yet \(u_0=N(1)\), while \(NM_0=3M_0\). Thus the corresponding obstruction is \(\mathbb F_3\), and the coefficient norm preimage does not lift inside the saturated submodule.

This is an algebraic witness to the missing implication, not an example of the actual Weil-form module or an actual theta obstruction. In particular it does not prove \(\mathcal O_M\ne0\) for the moving weight or that the actual class \([x]\) is nonzero.

## Boundary

The existing actual geometry supplies (1), and therefore kills the class in the ambient coefficient module. It has not supplied the stronger membership in (2), or a modular kernel correction in (3). Neither the vanishing nor the nonvanishing of the actual class in (4) has been established. The module formulation isolates the missing datum; it is not progress on the modulo-27 residue by itself. This bounded gate stops here.

The author checked the short algebra and read the complete saved note. An existing algebra reader independently checked (2), the Tate-kernel description, and the saturated-diagonal witness before assembly. The research lead read the entire assembled note and returned **PASS** for all four equations, the repair, the Tate kernel, and the saturated witness. The requested definition clarification was then made: the rational analytic space and its original-label coefficient lattice precede three-adic completion. The author read back that clarification and the final review record. This note is frozen with the actual class undecided. No further review layer, module-family investigation, example search, canonical edit, staging, or commit is initiated by this note.
