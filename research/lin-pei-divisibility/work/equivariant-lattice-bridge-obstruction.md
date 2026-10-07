# Equivariant lattice bridge obstruction

Status: proved and frozen after primary source checks, author readback, and the sole independent whole-proof review. The direct full-rank common-lattice reduction below is impossible, already for an anomaly-free cyclic action of order three. This does not disprove divisibility.

## Result

Let \(\Lambda\) be the Leech lattice and let \(\tau\) be a fixed-point-free isometry of order three. Choose its standard order-three lift \(\widehat\tau\) to \(V_\Lambda\). For any integer \(r\geq1\), put

\[
L=\Lambda^{\oplus r},\qquad N=24r,\qquad
A=V_L=V_\Lambda^{\otimes r},\qquad B=V_{D_N^+},
\tag{1}
\]

and let \(H=C_3\) act on \(A\) diagonally by \(\widehat\tau^{\otimes r}\).

**Proposition.** There is no positive-definite even lattice \(T\) of rank \(N\), action of \(H\) on \(V_T\), and pair of \(H\)-equivariant conformal VOA embeddings

\[
V_T\hookrightarrow A,\qquad V_T\hookrightarrow B,
\tag{2}
\]

where the action on \(B\) is inner. Here conformal means that the embeddings preserve the conformal vector. No assumption is made that either embedding comes from a literal inclusion of lattices, and no restriction on extension index is needed.

Consequently a universal equivariant full-rank common-lattice comparison of index prime to three cannot reduce arbitrary lattice actions to the inner \(D_N^+\) family. The obstruction persists for eight diagonal tensor copies and already rules out a literal equivariant rational-isometry/common-sublattice construction.

## Proof

[Chen–Lam–Shimakura, §3.1, printed p.13](https://arxiv.org/pdf/1606.05961v2#page=13), supplies the fixed-point-free Leech isometry and an order-three VOA lift. [van Ekeren–Möller–Scheithauer, Proposition 7.3, printed p.28](https://arxiv.org/pdf/1507.08142v3#page=28), ensures that a standard lift has order three.

The lattice \(L\) is rootless, so its weight-one Lie algebra is the abelian Heisenberg space \(L\otimes\mathbb C\). The eigenvalues of \(\tau\) on \(\Lambda\otimes\mathbb C\) are \(\zeta_3\) and \(\zeta_3^2\), each with multiplicity twelve: fixed-point-freeness excludes eigenvalue one, and the rational representation has equal conjugate multiplicities. Therefore

\[
\dim A_1=N,
\qquad
\operatorname{tr}(\widehat\tau^{\otimes r}\mid A_1)
=12r(\zeta_3+\zeta_3^2)=-12r.
\tag{3}
\]

Suppose (2) existed. The weight-one Lie algebra \((V_T)_1\) injects into the abelian algebra \(A_1\). A norm-two vector of \(T\) would supply a nonabelian root subalgebra, so \(T\) must be rootless. Thus \((V_T)_1=T\otimes\mathbb C\) has dimension \(N\), and its image is all of \(A_1\). Its \(H\)-character is consequently fixed by (3); changing the source embedding cannot change it.

Write \(\mathfrak h\) for its image in

\[
B_1\cong\mathfrak{so}_{2N}(\mathbb C).
\tag{4}
\]

The subspace \(\mathfrak h\) is an actual Cartan subalgebra. Indeed, restriction along (2) makes \(B\) a weak \(V_T\)-module. [Dong–Li–Mason, Theorem 3.16](https://arxiv.org/html/q-alg/9508018), decomposes it into standard lattice modules \(V_{T+\beta}\). Every Heisenberg zero mode is diagonalizable on these modules. Its restriction to the invariant finite-dimensional space \(B_1\) is therefore diagonalizable, so \(\mathfrak h\) is a toral abelian Lie subalgebra. Its dimension is \(N=\operatorname{rank}\mathfrak{so}_{2N}\), hence it is a Cartan.

Equivariance makes \(\mathfrak h\) stable under \(H\). Since the target action is inner, its action on this Cartan factors through the Weyl group

\[
W(D_N)\cong (C_2)^{N-1}\rtimes S_N.
\tag{5}
\]

Every signed permutation of odd order has nonnegative trace in the natural \(N\)-dimensional representation. Nonfixed coordinates contribute zero to its diagonal, and a fixed coordinate must have sign \(+1\), since sign \(-1\) would give an eigenvalue of order two. Thus the image of the generator of \(H\) in (5) has trace at least zero. Equations (2)–(3) instead force that trace to be \(-12r<0\). This contradiction proves the proposition. For \(r=8\), the incompatible source trace is \(-96\). ∎

## Anomaly

The example also satisfies the anomaly-free hypothesis relevant to magnetic orbifolds. The twisted lattice-module formula in [van Ekeren–Möller–Scheithauer, Theorem 7.6, printed p.30](https://arxiv.org/pdf/1507.08142v3#page=30), gives the lowest conformal weight. There is no fixed momentum direction, so the oscillator contribution is the entire minimum:

\[
\rho_r
=\frac{1}{4\cdot3^2}\bigl(1\cdot2\cdot12r+2\cdot1\cdot12r\bigr)
=\frac{4r}{3}.
\tag{6}
\]

The inverse generator has the same minimum. With the cyclic type convention \(t=|H|^2\rho_r\pmod{|H|}\) from the same paper, §5, printed p.18, this gives

\[
t=9\rho_r=12r\equiv0\pmod3.
\tag{7}
\]

Thus the full \(C_3\) anomaly class vanishes, not merely a proper subgroup restriction. Both nonidentity twisted modules have positive conformal weight, and the untwisted nonvacuum eigenspaces have positive integral weight. The cyclic orbifold construction therefore applies. For \(r=1\), Chen–Lam–Shimakura's Theorems 3.1 and 1.1 identify the resulting holomorphic extension with the Moonshine VOA. No such identification is needed for the obstruction.

## Scope

The contradiction uses the supplied action, actual conformal embeddings, and its character on the intrinsic abelian weight-one algebra. It is independent of extension index, cocycle choices, twisted-sector phase normalization, and anomaly trivialization. It therefore survives imposing an index prime to three or imposing anomaly-freedom.

This rules out the direct full-rank lattice common base in (2). It does not exclude a nonlattice common subalgebra, or a multistep orbifold path that changes the relevant Cartan in an intermediate VOA. Nor does it identify the diagonal orbifold of \(A\) with the tensor product of the individual orbifolds. Those are separate possible inputs to a broader reduction.

## Review

The primary Leech-lift statement, lattice-module regularity theorem, standard-lift order, twisted-weight formula, and cyclic type convention were checked directly. Author readback checked all seven numbered displays, the arbitrary-embedding Cartan argument, the diagonal tensor action, and the stated limitation. The research lead's sole independent whole-proof review checked all seven displays and the primary sources, and passed without correction. The note is frozen; no additional review was performed.
