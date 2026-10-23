# Socle charge translation on ordinary modules

Research date: 2026-10-24. The actual socle field equation quantizes every irreducible ordinary module and gives an invertible translation of its charge and energy spaces. An explicit square-root charge bound follows without a spanning-set theorem. Applied to the holomorphic completion, this reduces the final contradiction to a twist of order at most two. This is a further author deduction from [socle bosonization](socle-bosonization.md), without an independent proof review.

## The dressed module field

Use the grading-preserving conformal structure constructed in the preceding note. Thus \(H\) is simple, self-contragredient and nonnegatively graded, and there are actual states \(b\in H_0\), \(J\in H_1\), and a positive even integer \(N\) with

\[
J_{-1}b=Tb,\qquad J_0b=Nb,\qquad
J_nb=0\ (n>0),\qquad J_1J=N1,
\qquad L_1J=-N1.
\tag{1}
\]

Let \(M\) be an irreducible ordinary untwisted module with finite-dimensional weight spaces and spectrum contained in \(h+\mathbb Z_{\ge0}\). For the explicit real bound below, take \(h\) real. Write \(D=J_0\) on this module.

The fixed-state nonvanishing used for the adjoint module holds here too:

\[
u\ne0\quad\Longrightarrow\quad Y_M(b,z)u\ne0.
\tag{2}
\]

Indeed, the fixed-state kernel is a submodule by locality, exactly as in the preceding note. If nonzero, irreducibility makes it all of \(M\). The annihilator of a nonzero module is an ideal of the simple vertex algebra \(H\), so \(Y_M(b,z)=0\) would imply \(b=0\). This proves (2).

Define on fixed inputs

\[
\mathcal A_M(z)=
\exp\!\left(-\sum_{r>0}\frac{J_{-r}}r z^r\right)
Y_M(b,z)
\exp\!\left(\sum_{r>0}\frac{J_r}r z^{-r}\right).
\tag{3}
\]

The positive-mode exponential is finite on each input because positive modes lower its ordinary weight. The same mode calculation as for the adjoint module gives

\[
z\partial_z\mathcal A_M=\mathcal A_M D,
\qquad [J_r,\mathcal A_M]=0\ (r\ne0),
\qquad [D,\mathcal A_M]=N\mathcal A_M.
\tag{4}
\]

The fixed-state injectivity proof also transfers: commute \(\mathcal A_M\) through the finite positive-mode words in the inverse right exponential, then use (2). Consequently the coefficient equations

\[
(\mathcal A_M)_r(D-r)=0\qquad(r\in\mathbb Z)
\tag{5}
\]

force \(D\) to be semisimple with integral spectrum on every ordinary grade of \(M\). No rationality or \(C_2\)-cofiniteness is needed for this step. Untwistedness is used in the integer Laurent powers in (3).

## Translation is invertible

Write \(M_{E,\lambda}\) for the joint energy and charge space. Equations (3)–(5) give an injective map

\[
\mathcal A_{M,\lambda}:
M_{E,\lambda}\longrightarrow M_{E+\lambda,\lambda+N}.
\tag{6}
\]

The energy shift is \(\lambda\) because \(b\) has weight zero and its dressed Laurent coefficient has that degree. The last commutator in (4) gives the charge shift.

Take the ordinary contragredient module \(M'\), also irreducible. The scalar anomaly in (1) gives the zero-mode adjoint formula

\[
D^\dagger=-D+N.
\tag{7}
\]

Its perfect graded pairing therefore identifies

\[
(M_{E,\lambda})^*\cong M'_{E,N-\lambda}.
\tag{8}
\]

Apply (6) in \(M'\) to \(M'_{E+\lambda,-\lambda}\), whose target is \(M'_{E,N-\lambda}\). By (8), its dimension inequality is the reverse of the one from (6) in \(M\). Finite dimensionality therefore makes (6) an isomorphism:

\[
\boxed{M_{E,\lambda}\cong M_{E+\lambda,\lambda+N}.}
\tag{9}
\]

Iteration, including the inverse maps, gives for every integer \(k\)

\[
\boxed{
M_{E,\lambda}\cong
M_{E+k\lambda+N k(k-1)/2,\lambda+kN}.}
\tag{10}
\]

This is an actual dressed-field isomorphism of finite energy-charge spaces. It is not inferred from modular invariance or an assumed lattice subalgebra. It commutes with nonzero oscillator modes wherever their source and target are defined, by (4).

## An explicit charge bound

Every nonzero space on the right of (10) has energy at least \(h\). Hence

\[
E+k\lambda+\frac N2k(k-1)\ge h
\qquad(k\in\mathbb Z).
\tag{11}
\]

Put \(a=\lambda-N/2\), and take an integer \(k\) at distance at most one half from \(-a/N\). Completing the square in (11) gives

\[
\boxed{
\left|\lambda-\frac N2\right|^2
\le 2N(E-h)+\frac{N^2}{4}.}
\tag{12}
\]

All charges are real integers by (5). Thus their growth is explicitly bounded by a constant times the square root of energy. This argument uses lower-bounded ordinary grading, contragredient duality and the field equation. It does not use \(C_2\)-cofiniteness, a choice of generators, or a difference-one spanning theorem.

For the adjoint module, \(h=0\), so (12) supplies the growth control needed in the [spectral-flow construction](background-current-spectral-flow.md#charge-bound-and-ordinary-grading). For fixed real \(t\), the shifted energy

\[
E+t\lambda+\frac N2(t^2-t)
\tag{13}
\]

tends to positive infinity as \(E\) tends to infinity. Old spaces are finite dimensional, with finitely many charges on each. For rational \(t\), (13) lies in a translate of \(r^{-1}\mathbb Z\) for a fixed positive integer \(r\). It therefore defines an ordinary grading whenever the corresponding Li twist is formed. Semisimplicity follows from the commuting semisimple operators \(L_0,D\).

The bijection (10) also gives an elliptic identity for the centered trace, as a formal character or in its domain of convergence:

\[
F_M(z,\tau)=\operatorname{Tr}_M
e^{2\pi iz(D-N/2)}q^{L_0-c/24},
\]
\[
F_M(z+1,\tau)=F_M(z,\tau),\qquad
F_M(z+\tau,\tau)
=e^{-\pi iN(\tau+2z)}F_M(z,\tau).
\tag{14}
\]

The first equality uses even \(N\) and integral charges. The second is the reindexing (9), including its energy shift. It does not assert a new modular transformation theorem.

## An order-two holomorphic contradiction

For the completion, choose \(t=1/2\) in the established nonprimary Li construction. The automorphism is

\[
g=\exp(-\pi iD),\qquad g^2=1.
\tag{15}
\]

Equations (12)–(13) directly prove that its irreducible twisted module is ordinary. Its original vacuum vector has new weight

\[
\frac N2\left(\frac14-\frac12\right)=-\frac N8<0.
\tag{16}
\]

The holomorphic twisted-weight nonnegativity theorem used in [the completion proof](holomorphic-completion-cft.md) excludes (16). If \(g=1\), holomorphicity already excludes an ordinary irreducible module with this negative weight. Otherwise this is a single involution twist. Thus the completion proof can use only an automorphism of order at most two and the explicit estimate (12); it does not need arbitrarily small flow parameters or the general \(C_2\)-spanning bound for this current.

For a nonholomorphic VOA, (15) instead constructs a negative-weight module twisted by this specified automorphism. No nonnegativity theorem for that general twisted sector is inferred. Quantization of ordinary modules alone does not identify the twist with an untwisted module or prove strict positivity of all modules of the original conformal base.

## Positive modular row

The [positive-row comparison](positive-vacuum-row-obstruction.md) supplies a separate nonholomorphic consequence. If the actual ordinary-trace modular vacuum row is nonnegative with positive vacuum entry, and the central charge and ordinary lowest weights are real, some untwisted ordinary module has lowest weight at most \(-N/8\). This is a vector Jacobi comparison with an explicit sign premise; it does not assume positivity of an arbitrary twisted sector.
