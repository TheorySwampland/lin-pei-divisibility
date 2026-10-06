# Shifted single-EE8 rank obstruction

This short extension of the [standard-neighbor obstruction](2026-10-06-ee8-neighbor-child.md) passed the [independent extension review](2026-10-06-shifted-ee8-extension-review.md).

Let \(M\cong\sqrt2E_8\) be primitive in an even unimodular \(L\), let \(R=L\cap M^\perp\), and let \(t=-1_M\oplus1_R\). Let \(\tau\) be an actual type-zero order-two lift of \(t\) with positive twisted lowest weight, so its canonical holomorphic orbifold exists. Suppose that \(\tau|_{V_R}\) is nontrivial.

After a Heisenberg torus conjugation supported on \(M\), write

\[
\tau=\widehat t\,e^{2\pi i s_0},\qquad s\in R_{\mathbb Q},
\]

where the standard lift fixes \(V_R\). The nontrivial fixed phase is exactly \(s\notin R^*\). The \(\tau\)-twisted momenta lie in \(R^*-s\), so no twisted state has zero \(R\)-momentum.

Put \(\Omega=V_L^{\operatorname{orb}(\tau)}\) and \(H_R=(R\otimes\mathbb C)(-1)\mathbf1\subset\Omega_1\). Its adjoint action is diagonal by \(R\)-momentum, hence it is toral. The zero-\(R\)-momentum weight-one part of the untwisted sector is precisely \(H_R\): a lattice exponential at such momentum would come from \(M\), which has no norm-two vector, and the \(M\)-Heisenberg currents are anti-invariant. The twisted sector contributes none because its momenta avoid zero. Therefore

\[
C_{\Omega_1}(H_R)=H_R.
\]

The Lie algebra \(\Omega_1\) is reductive. An abelian centralizer of a toral subalgebra is a Cartan subalgebra, so

\[
\operatorname{rank}\Omega_1=\operatorname{rank}R
=\operatorname{rank}L-8.
\]

In particular, \(\Omega\) is not a lattice VOA of central charge \(\operatorname{rank}L\). This excludes a shifted single-block inversion as a lattice seed replacement, assuming its actual type-zero orbifold exists; it asserts no divisor or comparison for that nonlattice orbifold.

Combined with the reviewed standard case, this exhausts single-block inversion lifts as lattice replacements: the standard case gives a self-neighbor with unchanged primitive-eighth action, and the genuinely shifted case fails the full-rank lattice criterion. The author reread the complete argument after the independent review. Final review: **PASS**.
