# An anisotropic current gluing constraint at three

Research date: 2026-10-28. The rank-one and rank-two anisotropic current branch has an actual finite gluing orbit, not merely a collection of formal Jacobi forms. Every nontrivial local reflection is realized by an eligible toral order-three orbifold. The critical character coefficient transforms by the spinor character of this finite orthogonal group. A gluing or ordinary-character stabilizer with negative spinor character therefore proves the ternary conclusion. Such a stabilizer has not been shown to exist universally.

The full [entry](../ENTRY.md) was reread. The [accepted current theorem](ternary-fusion-integrality.md#general-current-embedding-restriction) is used without a new audit. The [actual toral positivity theorem](inner-twist-positivity.md) is used in its stated scope; like the new deductions below, it is author work awaiting independent review. No family scan, lattice stabilization, or integral twisted-state lattice is used.

## Actual lattice and commutant

Let \(V\) be an eligible holomorphic VOA of central charge \(24n\), and put \(D=\dim V_n\). The full integral-charge lattice in a Cartan subalgebra is

\[
L=\{h:h_0\text{ has integral spectrum on all of }V\},
\qquad q(h)=\frac{(h,h)}2.
\]

This is the associated lattice, with full momentum lattice \(L^*\); it is not an arbitrarily chosen affine root lattice. Its actual Heisenberg commutant \(C\) is strongly rational, has \(C_1=0\), and has central charge \(24n-r\), where \(r=\operatorname{rank}L\). Write \(A=L^*/L\). In a fixed labeling by the original gluing equivalence,

\[
V=\bigoplus_{x\in A}V_{L+x}\otimes C_x,
\qquad
C_x\boxtimes C_y\cong C_{x+y},
\qquad
h(C_x)\equiv-q_A(x)\pmod1.
\tag{1}
\]

Every irreducible \(C\)-module occurs. The equivalence is ribbon reversing, so the native categorical dimensions are one. The package is stated for holomorphic strongly rational VOAs in [Möller–Rayhaun, §8.3, equation (12)](https://arxiv.org/html/2410.18166v2#S8.SS3), using the lattice and coset theorems of [Mason](https://arxiv.org/abs/1110.0544) and [Creutzig–Kanade–Linshaw–Ridout](https://arxiv.org/abs/1611.00305). The exact positivity needed below is supplied by [inner-twist-positivity.md](inner-twist-positivity.md#strict-positivity-of-every-nontrivial-toral-twist).

For \(\sigma\in O(A,q_A)\), use the gluing notation

\[
V_\sigma=\bigoplus_{x\in A}V_{L+x}\otimes C_{\sigma x},
\qquad
F_\sigma(\tau)=\eta(\tau)^{-r}
\sum_{x\in A}\Theta_{L+x}(\tau)\operatorname{ch}_{C_{\sigma x}}(\tau).
\tag{2}
\]

The actual extensions in the local orbit below are obtained by explicit successive inner orbifolds, so their existence is not inferred from (2) alone. The general categorical gluing mechanism is [Creutzig–Kanade–McRae, Theorem 5.10](https://arxiv.org/html/1906.00119#S5).

The remaining current branch has \(q(L)\subset3\mathbb Z\). In this note assume

\[
(L,(\ ,\ ))=(M,3B_0),\qquad
q_0(h)=B_0(h,h)/2,
\]

with \(B_0\) nondegenerate modulo three and \(q_0\) anisotropic on \(M/3M\). Thus \(r=1\) or \(2\). Scaling means scaling the bilinear form by three, not replacing the underlying module by \(3M\). The rank-one notation is \(L=\langle6s\rangle\), \(3\nmid s\), with \(q_0(x)=sx^2\).

The three-primary discriminant group is

\[
A_3=(\tfrac13L)/L\cong L/3L,
\qquad q_A(h/3)=q_0(h)/3\pmod1.
\tag{3}
\]

Write \(A=A_3\perp A_{3'}\). Every local isometry below acts trivially on \(A_{3'}\).

## Actual anisotropic reflection

Choose \(h\in L\setminus3L\), write \(q(h)=3s\) with \(3\nmid s\), and set \(\delta=h/3\). Since all pairings in \(L\) are divisible by three, \(\delta\in L^*\). The actual action

\[
g_h=\exp(2\pi i h_0/3)
\]

has order three and type zero. Its nonidentity twisted sectors are strictly positive by the accepted toral positivity result. The cyclic extension is therefore an eligible holomorphic VOA.

Let \(p\in L^*\) be an original momentum and \(i\in\mathbb F_3\) the Li-twist label. Its shifted momentum is \(p'=p+i\delta\). The change of total weight modulo one is

\[
q(p')-q(p)=\frac{i(h,p)+i^2s}{3}.
\]

For \(i\ne0\), keeping integral total weights imposes

\[
(h,p)\equiv-is\pmod3,
\qquad
(h,p')\equiv is\pmod3.
\tag{4}
\]

Together with the electric fixed sector at \(i=0\), this determines exactly one twist label for every new momentum coset. If \(\bar s^{-1}\) denotes the inverse of \(s\) modulo three, the old and new cosets are related by

\[
\boxed{
r_h(x)=x-\bar s^{-1}(h,x)\,\delta,
\qquad
r_h^2=1,
\qquad q_A(r_hx)=q_A(x).
}
\tag{5}
\]

Here \((h,x)\) is read modulo three. Formula (5) is well defined because \((h,L)\subset3\mathbb Z\). It is the orthogonal reflection on \(A_3\), and is the identity on \(A_{3'}\).

The original momentum-zero commutant stays \(C\): a new zero momentum would require \(p=-i\delta\), for which (4) becomes \(-2is\equiv-is\), hence \(i=0\). Similarly the pure lattice sector stays \(L\). Consequently

\[
\boxed{V_\sigma^{\operatorname{orb}(g_h)}\cong V_{\sigma r_h}.}
\tag{6}
\]

The dual grading is itself current defined: its exponent on a new momentum is \(i\equiv\bar s^{-1}(h,p')\), so the dual action is \(\exp(2\pi i\bar s^{-1}h_0/3)\). This is precisely the anisotropic type-IIa gluing case in [Möller–Rayhaun, Proposition 8.11 and §8.4](https://arxiv.org/html/2410.18166v2#S8.SS4). The isotropic case \(q(h)\in9\mathbb Z\) instead changes the commutant and is handled by the separate condensation branch.

## Finite spinor transfer

Let

\[
G=O(A_3,q_A),\qquad
\chi_3:G\longrightarrow\mathbb F_3^\times=\{1,-1\}
\]

be the spinor character, normalized on a reflection by

\[
\chi_3(r_h)=q_0(h)\pmod3.
\tag{7}
\]

All nonzero vectors are anisotropic, and the reflections generate \(G\). Thus (6) gives every \(V_\sigma\), \(\sigma\in G\), as an actual eligible endpoint, with the same \(L\) and \(C\). The accepted current/cusp transfer then gives

\[
\boxed{
D_{\sigma r_h}\equiv q_0(h)D_\sigma\pmod3,
\qquad
D_\sigma\equiv\chi_3(\sigma)D\pmod3,
\qquad D_\sigma=\operatorname{CT}F_\sigma.
}
\tag{8}
\]

For rank one, \(G=\{1,-1\}\); its nontrivial element has \(\chi_3(-1)=s\pmod3\). If \(s\equiv1\), the local spinor character is trivial and no negative-spinor local stabilizer exists. If \(s\equiv-1\), it is the sign character.

For rank two, choose \(q_0=x^2+y^2\) over \(\mathbb F_3\). Then \(G\cong O^-_2(3)\) has order eight. The axis reflections have spinor character \(+1\), the diagonal reflections have character \(-1\), and a quarter rotation has character \(-1\). The full negation has character \(+1\).

### A finite actual stabilizer criterion

Let \(K_L\subset O(A)\) preserve the vector of ordinary lattice theta series and let \(K_C\subset O(A)\) preserve the vector of actual commutant characters. Images of actual lattice isometries and commutant automorphisms lie in these groups, but an ordinary-character equality is enough. If

\[
\sigma\in G\cap K_CK_L,
\qquad \chi_3(\sigma)=-1,
\tag{9}
\]

then reindexing (2) gives \(F_\sigma=F_1\), while (8) gives \(D_\sigma\equiv-D\). Hence

\[
\boxed{3\mid D.}
\tag{10}
\]

This criterion retains the actual gluing and can use character symmetry without assuming an automorphism lift. It is a sufficient new realizability condition. A universal proof still needs to establish such a stabilizer, or an equivalent cancellation, from the actual commutant structure.

## The prime-to-three component cannot be dropped

Let \(J_3\) negate \(A_3\) and let \(J_{3'}\) negate \(A_{3'}\). Ordinary contragredience gives

\[
\Theta_{L-x}=\Theta_{L+x},\qquad
\operatorname{ch}_{C_{-x}}=\operatorname{ch}_{C_x}.
\]

Since full negation is \(J_3J_{3'}\), these identities imply exactly

\[
\boxed{F_{J_{3'}}=F_{J_3},}
\tag{11}
\]

and do not imply that either side equals \(F_1\). In the rank-one branch \(s\equiv-1\), equations (8) and (11) give

\[
\operatorname{CT}F_{J_{3'}}\equiv-D\pmod3.
\]

Thus declaring prime-to-three gluing to act trivially on the ternary residue would already insert the missing conclusion. The full discriminant component must be retained when using a lattice \((-1)\)-isometry or contragredience as a stabilizer.

## A rank-one theta cancellation

Suppose the actual associated lattice is \(L=\langle12\rangle\). Then \(A=\mathbb Z/12\), \(q_A(x)=x^2/24\), and the local three-primary reflection is

\[
r(x)=5x\pmod{12}.
\]

Write

\[
\Theta_x(\tau)=\sum_{k\in\mathbb Z}q^{(12k+x)^2/24},
\qquad c_x(\tau)=\operatorname{ch}_{C_x}(\tau).
\]

The only nontrivial terms of the difference survive in the two paired orbits \(\{1,5\}\) and \(\{7,11\}\); the other exchanged pairs are contragredient. Hence

\[
F_1-F_r=\frac2\eta(\Theta_1-\Theta_5)(c_1-c_5).
\]

Euler's pentagonal expansion gives the exact identity

\[
\Theta_1-\Theta_5
=\sum_{k\in\mathbb Z}(-1)^kq^{(6k+1)^2/24}
=\eta.
\]

Consequently the actual holomorphic-character difference is

\[
\boxed{F_1-F_r=2(c_1-c_5).}
\tag{12}
\]

Both modules are actual simple currents of the same conformal-weight class \(23/24\pmod1\); they are not contragredient to one another. Positivity gives leading exponent at least \(1-n\) in each character. Equation (12) makes their difference a scalar weakly holomorphic modular function with integer coefficients:

\[
c_1-c_5=Q(j),\qquad Q\in\mathbb Z[j],\qquad\deg Q\le n-1.
\tag{13}
\]

The transfer (8) gives the exact remaining residue

\[
\boxed{
D\equiv\operatorname{CT}(c_1-c_5)\equiv Q(0)\pmod3.
}
\tag{14}
\]

This is an actual commutant-module comparison obtained after an exact lattice cancellation. The virtual difference in (13) is not asserted to be the character of a holomorphic VOA of smaller central charge. Pointed fusion and equal twists do not identify \(C_1\) with \(C_5\), and no universal divisibility of the remaining coefficient is proved here.

### A precise boundary of the modular data

The remaining freedom is visible even with the correct rank-one branching and vacuum. In the twelve-component character representation, let

\[
v=e_1+e_{11}-e_5-e_7.
\]

For the lattice character representation,

\[
S_{xy}=12^{-1/2}e^{-2\pi ixy/12},\qquad
T_{xx}=e^{2\pi i(x^2-1)/24}.
\]

A direct finite Fourier sum gives \(Sv=v\), while \(Tv=v\) follows because all four supported labels have \(x^2\equiv1\pmod{24}\). The same real vector is invariant in the dual commutant character representation. Therefore the formal change

\[
(c_x)_x\longmapsto(c_x)_x+t v,\qquad t\in\mathbb Z,
\]

preserves the full modular representation, integral exponent classes, contragredience, and the vacuum commutant character \(c_0\). The exact theta identity above changes \(F_1\) by \(2t\), with no change to its polar coefficients. At \(n\ge2\), this also leaves every original VOA grade below \(n\), including the complete current space, unchanged. Thus the modular-data freedom does not require introducing a larger apparent current sector.

This is not asserted to preserve nonnegative coefficients or the actual VOA products of \(C\). It is not an eligible counterexample. It pinpoints the extra obligation: actual commutant realizability must control this invariant character direction; the finite metric group, vacuum, and modular covariance do not remove it.

## Remaining finite embedding obligation

For each actual \((L,C)\), the local orbit has two members in rank one and eight in rank two. Its character coefficients are finite convolution sums of lattice representation numbers, oscillator dimensions, and the original \(C_x\)-grades. The Cartan rank and \(C_1=0\) remain part of this source; they cannot be replaced by a formal integral Jacobi function with a larger apparent current space.

The proved general constraint is the spinor transfer (8), together with the sufficient actual stabilizer test (9). The rank-one identity (12) isolates a concrete surviving commutant difference. A universal negative-spinor stabilizer, or a further fusion relation forcing the corresponding virtual critical coefficient to vanish modulo three, remains unproved.
