# Integral fourth root of the coordinate scalar

Research date: 2026-10-23. The [entry](../ENTRY.md) was reread in full. The mixed coordinate scalar at central charge \(24n\), with the fixed splittings of the accepted [coordinate hull](../../lin-pei-divisibility/work/genus-zero-coordinate-hull.md), has an integral normalized fourth root at central charge \(6n\). In characteristic two its descended half-central parameter is \(3n\). The absence of a positive-definite even unimodular lattice of rank \(6n\) causes no obstruction to this scalar construction.

## The auxiliary lattice

Let \(H=\mathbb Ze\oplus\mathbb Zf\) have form

\[
B(e,e)=B(f,f)=0,\qquad B(e,f)=1.
\tag{1}
\]

It is even and self-dual, with signature \((1,1)\). For every positive integer \(m\), its orthogonal sum \(H^{\oplus m}\) has rank \(2m\). Let \(W_m\) be its standard integral lattice vertex algebra.

[Borcherds, *The fake monster formal group*, Lemma 5.6 and Theorem 5.7, pp. 18–19](https://arxiv.org/pdf/math/9805123) supplies the integral positive and negative Virasoro coordinate distributions for any even self-dual lattice; positive definiteness is not assumed. The proof uses the integral positive action and its adjoint. Its description of the primitive central generator is \(c/2\), and it explicitly uses even self-dual lattices of every positive even rank. These statements apply directly to \(H^{\oplus m}\).

Only the lattice-charge-zero part of \(W_m\) is needed. Over \(\mathbb Q\) it is the rank-\(2m\) Heisenberg vacuum vertex algebra, with conformal vector

\[
\omega_m=\sum_{i=1}^{m}(e_i)_{-1}(f_i)_{-1}\mathbf1,
\qquad c=2m.
\tag{2}
\]

This charge-zero part is nonnegatively energy graded, and each energy piece is finite free over \(\mathbb Z\). All Virasoro coordinate operators preserve lattice charge, so every coordinate transform of the vacuum remains in this part. Its vacuum functional is integral and normalized by \(B(\mathbf1,\mathbf1)=1\).

The full indefinite lattice algebra is not being used as a strongly rational holomorphic auxiliary VOA. Its possibly unbounded nonzero-charge energies never enter the calculation. The lattice is a device for proving integrality of universal vacuum coefficients.

## A normalized integral cocycle

Work in a finite universal coordinate parameter algebra over \(\mathbb Z\), modulo a power of its parameter ideal. Fix the same positive and negative splittings as in the accepted construction, and use the associated ordered section \(U_c(g)\) near the identity. Over \(\mathbb Q\), write its central composition law as

\[
U_c(g)U_c(h)=C_c(g,h)U_c(gh),
\qquad C_c(1,h)=C_c(g,1)=1.
\tag{3}
\]

The section is assembled from split coordinate operators and their inverses after the fixed coordinate factorization. At any fixed parameter order these are finite operators on each selected energy piece.

For \(c=2m\), all these factors preserve the integral charge-zero lattice of \(W_m\). Therefore the following exact expression is integral:

\[
\boxed{
C_{2m}(g,h)
=B\!\left(\mathbf1,
U_{2m}(g)U_{2m}(h)U_{2m}(gh)^{-1}\mathbf1\right).
}
\tag{4}
\]

It equals the scalar in (3) by the characteristic-zero composition law. Its constant term is one, hence it is an integral unit in each nilpotent parameter algebra. The cocycle identity holds integrally because it holds over \(\mathbb Q\), and the universal parameter algebra is torsion free. Compatibility between truncations gives an integral formal cocycle.

The same argument applies to the multipoint scalar \(\mu_c\) used in the coordinate hull. Evaluate its defining universal Virasoro vacuum correlation in the charge-zero part of \(W_m\). Integral modes and pairing give integral ordered coefficients; clearing the finitely many collision poles gives integral rational coefficients exactly as in the hull proof. No characteristic-zero block comparison for the indefinite lattice algebra is needed: that comparison has already defined the universal scalar on the original target, while this auxiliary algebra evaluates the same Virasoro vacuum expression.

## Tensor multiplicativity gives the fourth root

Under orthogonal direct sum of hyperbolic lattices, the charge-zero vacuum representation, coordinate action, and normalized pairing tensor multiply. Universality of Virasoro vacuum coefficients therefore gives exact identities with the fixed splittings:

\[
C_{2(a+b)}=C_{2a}C_{2b},\qquad
\mu_{2(a+b)}=\mu_{2a}\mu_{2b}.
\tag{5}
\]

In particular, \(C_{2m}=C_2^m\) and \(\mu_{2m}=\mu_2^m\), where every factor is integral. Taking \(m=3n\) proves

\[
\boxed{
C_{24n}=C_{6n}^{\,4},\qquad
\mu_{24n}=\mu_{6n}^{\,4},\qquad
C_{6n},\mu_{6n}\text{ integral}.
}
\tag{6}
\]

Over the characteristic-zero completed parameter ring, the normalized fourth root is unique: logarithm identifies the group of series with constant term one with its additive parameter ideal. Thus (6) provides the actual normalized root of the original scalar. It is not a change to another cocycle by an unspecified coboundary, and its integrality is not inferred merely by taking a formal binomial fourth root.

Reduction modulo two gives

\[
\overline C_{24n}(\boldsymbol a,\boldsymbol b)
=\overline C_{6n}(\boldsymbol a^4,\boldsymbol b^4).
\tag{7}
\]

Here the universal coefficients of \(C_{6n}\) lie in \(\mathbb Z\), so their reductions belong to \(\mathbb F_2\). After arbitrary characteristic-two base extension, (7) is precisely pullback by relative fourth Frobenius in the coordinate parameters. In the multipoint formula, the insertion coordinates are reindexed by \(t_i=z_i^4\) as well. No inverse Frobenius on the base is required.

## The half-central parameter survives

The central parameter of the descended cocycle is the integral half-central parameter at \(c=6n\). Consequently any descended infinitesimal coordinate generators \(D_j\), with the original Virasoro convention, satisfy

\[
\boxed{
[D_r,D_s]=(r-s)D_{r+s}
+\delta_{r+s,0}\,3n\binom{r+1}{3}\operatorname{id}.
}
\tag{8}
\]

This formula is reduced from an integral identity; it does not interpret \(c/12\) by division in characteristic two. In particular,

\[
[D_2,D_{-2}]=4D_0+3n\operatorname{id}
=n\operatorname{id}\quad\text{in characteristic two}.
\tag{9}
\]

For odd \(n\), the central term is nonzero even though the image of the integer \(6n\) itself is zero. This is the scalar normalization required for the unit norm of the reindexed quartic stress state.

The scalar construction alone does not establish fourth-Frobenius descent of the state action or identify its infinitesimal generators with every mode of \(v_4\). Those require the coordinate coefficient vanishing and state-field covariance. It removes the scalar obstruction to those steps and supplies their full central normalization. It does not construct the selected invariant lift or prove the original quarter-phase vanishes.
