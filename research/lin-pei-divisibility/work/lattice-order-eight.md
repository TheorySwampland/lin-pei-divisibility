# Lattice orbifold of order eight

The full [entry](../ENTRY.md), [fixed problem](../input/problem.md), and [completed order-four theorem](even-charge-orbit.md#completion-of-the-order-four-lattice-case) were read. The Markdown skill was applied. This note derives the actual canonical tower and its exact arithmetic obstruction; it does not assume general closure under successive orbifolds.

## Result and scope

Let \(L\) be positive definite even unimodular of rank \(24n\), and let \(g\in\operatorname{Aut}(V_L)\) have actual order eight and type zero. Its canonical orbifold \(W\) exists in the required VOA class, and

\[
\boxed{3\mid d_W,\qquad d_W=\dim W_n.}
\tag{1}
\]

Thus Lin–Pei holds for this family whenever \(4\mid n\). The canonical tower below identifies its exact remaining condition in terms of a particular negative eigenspace; no general divisor six is asserted at order eight.

There is also a complete reduction for every action whose normal-form lattice isometry \(\nu\) has order at most four:

\[
\boxed{|\nu|\le4\quad\Longrightarrow\quad12\mid n d_W.}
\tag{2}
\]

In this case the divisor is at least six for every \(n\), and twelve for odd \(n\). If \(|\nu|\le2\), it is twelve for every \(n\); if \(\nu=1\), it is twenty-four. These conclusions follow by compressing the inner kernel to an actual lattice extension before applying the completed lower-order theorem. The construction includes shifts that cancel standard-lift order doubling.

## Canonical sector and intermediate involution

Write \(X_{ij}\), with indices in \(\mathbb Z/8\mathbb Z\), for the canonical irreducible modules of \(V_L^{\langle g\rangle}\). [EMS, Theorems 5.13 and 5.16](https://arxiv.org/html/1507.08142v3#S5) give

\[
X_{ij}\boxtimes X_{kl}=X_{i+k,j+l},\qquad
q(i,j)=ij/8\pmod1,\qquad X_{ij}'=X_{-i,-j}.
\tag{3}
\]

All nonvacuum sectors have positive conformal weight. For a nonidentity power of a lattice automorphism, the moving oscillator contribution is positive unless that power is a pure shift; a nonidentity pure shift has a momentum coset excluding zero. This is also stated explicitly in [Höhn–Möller, Section 3.4](https://arxiv.org/html/2010.00849v3#S3.SS4). The untwisted nonvacuum eigenspaces have positive weights because the original vacuum is fixed. Consequently the isotropic extensions used here are actual simple, rational, \(C_2\)-cofinite, self-contragredient holomorphic VOAs of CFT type, with central charge \(24n\).

The square \(g^2\) has order four and type zero. Its canonical modules, restricted to the original fixed algebra, are

\[
Y_{a,j}=X_{2a,j}\oplus X_{2a,j+4},
\qquad a,j\in\mathbb Z/4\mathbb Z.
\]

Their fusion is additive, their conformal quadratic form is \(aj/4\), and the untwisted second label agrees with the \(g^2\)-eigenvalue. Thus its canonical orbifold is

\[
U=V_L^{\operatorname{orb}(g^2)}
=\bigoplus_{a\bmod4,\ b\bmod2}X_{2a,4b}.
\tag{4}
\]

Define \(k\) on the summand \(X_{2a,4b}\) by multiplication by \((-1)^b\). This character of the extension grading is an actual involution, and it extends the original action of \(g\) on \(V_L^{g^2}\). Its fixed algebra is

\[
U^k=\bigoplus_{a\bmod4}X_{2a,0}.
\]

The corresponding isotropic subgroup is \(K=\langle(2,0)\rangle\). Its orthogonal complement has \(j\equiv0\pmod4\); the quotient \(K^\perp/K\) has representatives \(00,04,10,14\), with conformal weights \(0,0,0,1/2\pmod1\). The extension module formula in EMS Theorem 4.2 therefore identifies

\[
U(k)_{\mathbb Z}=\bigoplus_{i\text{ odd}}X_{i0},\qquad
U(k)_{\mathbb Z+1/2}=\bigoplus_{i\text{ odd}}X_{i4}.
\tag{5}
\]

This proves that \(k\) has type zero and that

\[
\boxed{U^{\operatorname{orb}(k)}
=\bigoplus_{i\bmod8}X_{i0}=W.}
\tag{6}
\]

The phase in this construction is specific. All lifts of \(g|_{V_L^{g^2}}\) to \(U\) fix the original fixed algebra pointwise, hence act by the characters

\[
\chi_r(2a,4b)=\mathrm i^{ra}(-1)^b,
\qquad r\in\mathbb Z/4\mathbb Z.
\]

The choices \(r=1,3\) have order four. The other order-two choice, \(r=2\), fixes the subgroup \(\langle(2,4)\rangle\). Its orthogonal quotient has twisted representatives \((1,2)\) and \((1,6)\), of weights \(1/4\) and \(3/4\pmod1\). That lift has type one. Hence \(k\) is the unique type-zero involution lift in this tower; changing the phase cannot tune its negative-eigenspace parity while preserving (6).

## Exact integer-grade congruence

Put \(x_{ij}=\dim(X_{ij})_n\). Contragredience gives \(x_{ij}=x_{-i,-j}\). Define

\[
A=x_{00}+x_{40}+2x_{20},\qquad
B=x_{04}+x_{44}+2x_{24},\qquad
O=2(x_{10}+x_{30}).
\tag{7}
\]

Then

\[
d_U=A+B,\qquad d_W=A+O,\qquad
\dim(U_n)^{k=-1}=B,\qquad \dim U(k)_n=O.
\tag{8}
\]

The factor two in the last term of \(B\) is the equality \(x_{24}=x_{64}\); the two factors in \(O\) pair the inverse odd twists. These are dimensions of specified canonical sectors. For example, the whole integer-weight part of the \(g^4\)-twisted module also contains \(X_{42}\) and \(X_{46}\), which do not belong to (4). Replacing a canonical summand by that whole integer-weight space would change the tower.

The [internal involution congruence](involution-route.md) applied to \(k\) gives the weighted sector identity

\[
\boxed{O\equiv A-B\pmod{24},\qquad
d_W\equiv2d_U-3B\pmod{24}.}
\tag{9}
\]

The completed order-four lattice input is exactly

\[
6\mid d_U\quad\text{for every }n,
\qquad12\mid d_U\quad\text{if }n\text{ is odd}.
\tag{10}
\]

It gives no general assertion \(12\mid d_U\) for even \(n\). From (9)–(10),

\[
\boxed{d_W\equiv-3B\pmod{12},\qquad d_W\equiv B\pmod4.}
\tag{11}
\]

In particular (1) follows. Since the factor three is already supplied, the full target is equivalent to

\[
\boxed{2^{\max(0,2-v_2(n))}\mid B.}
\tag{12}
\]

Explicitly, the remaining condition is \(4\mid B\) for odd \(n\), \(2\mid B\) for \(n\equiv2\pmod4\), and no condition when \(4\mid n\). When \(n\) is odd, (9) sharpens to \(d_W\equiv-3B\pmod{24}\). Neither inverse-sector pairing nor (10) alone proves that \(B\) is even: its two self-contragredient terms \(x_{04},x_{44}\) remain.

## Odd-sector cutoff

Use the [normal form](lattice-normal-form.md)

\[
g=\widehat\nu e^{2\pi i h_0},\qquad
h\in(L^\nu)\otimes\mathbb Q,\qquad \nu^8=1.
\]

Let \(r,t,s,s\) be the multiplicities of \(+1,-1,i,-i\), and let \(u\) be the multiplicity of each primitive eighth root. Rationality of the lattice isometry gives a common multiplicity \(u\) for those four roots, so

\[
r+t+2s+4u=24n.
\]

Every odd power of \(\nu\) has the same oscillator anomaly,

\[
\rho_{\mathrm{osc}}=\frac{4t+6s+11u}{64}
\ge\frac{11(24n-r)}{256}.
\tag{13}
\]

This is the standard sum \(\frac14\sum_{0<\alpha<1}\alpha(1-\alpha)\dim\mathfrak h_\alpha\). Its contribution per moving real dimension is at least \(11/256\). The momentum energy of every shifted odd twist is nonnegative. Consequently

\[
\boxed{11r<8n\quad\Longrightarrow\quad
(V_L(g^i))_n=0\ \text{for every odd }i,
\quad O=0.}
\tag{14}
\]

In particular every fixed-point-free lattice presentation has \(O=0\). The cutoff uses all odd powers: for a nonzero shift, checking only \(\rho_g>n\) would not automatically check \(\rho_{g^3}>n\).

Whenever \(O=0\), equation (9) becomes

\[
\boxed{2d_W\equiv d_U\pmod{24},\qquad
12\mid n d_W\ \Longleftrightarrow\ 24\mid n d_U.}
\tag{15}
\]

Thus the cutoff gives \(6\mid d_W\) for odd \(n\), but still leaves \(24\mid d_U\) as the full odd-\(n\) condition. For \(n\equiv2\pmod4\), it leaves \(12\mid d_U\). The known lower-order theorem does not supply either strengthened intermediate divisor automatically.

## Pure inner extension as a lattice VOA

The inner-kernel compression below needs an actual lattice identification. Let \(\sigma_z=e^{2\pi i z_0}\) have order \(a>1\), type zero, and act on \(V_L\). Choose the real rational representative \(z\), with \(az\in L\) and exact order \(a\) modulo \(L\). The momentum energies in \(L-z\) differ from \(z^2/2\) by multiples of \(1/a\); type zero therefore gives

\[
a z^2/2\in\mathbb Z.
\]

Set

\[
J_0=\{\lambda\in L:(z,\lambda)\in\mathbb Z\}.
\]

Its index is \(a\), and \(V_L^{\sigma_z}=V_{J_0}\). Choose \(\lambda_0\in L\) with

\[
(z,\lambda_0)\equiv z^2/2\pmod1,
\qquad v=\lambda_0-z.
\]

Such a choice exists because the character has image of order \(a\). Then \(v\in J_0^*\), \(v^2\in2\mathbb Z\), and \(av\in J_0\). If \(bv\in J_0\), then \(bz\in L\), so \(a\mid b\); hence \(v+J_0\) has exact order \(a\). Therefore

\[
J=J_0+\mathbb Z v
\tag{16}
\]

is even, of index \(a\) over \(J_0\), with determinant \(a^2/a^2=1\).

The integer-weight part of the generator-twisted module \(V_{L-z}\) is exactly \(V_{v+J_0}\). For a primitive generator, the type-zero formula \(q(1,j)=j/a\) identifies that entire integer part with its canonical zero-eigenvalue sector. Its fusion powers over \(V_{J_0}\) are \(V_{bv+J_0}\), so the canonical extension is

\[
\boxed{V_L^{\operatorname{orb}(\sigma_z)}\cong V_J.}
\tag{17}
\]

Both extensions have precisely these lattice modules and their nonzero simple-current products; the usual rescaling uniqueness identifies their VOA structures. In particular, the identification follows from the generator sector and its fusion powers. For a nonprimitive power of \(\sigma_z\), its whole integer-weight twisted space can contain extra sectors and is not substituted for the canonical one.

The case \(a=1\) is the identity extension. A finite-order inner automorphism is conjugate to a rational torus shift by [Höhn–Möller, Proposition 2.12](https://arxiv.org/html/2010.00849v3#S2.Thmthm12), so (17) also applies to every finite-order inner automorphism of type zero after conjugation.

## Inner-kernel compression

More generally, let \(g\) have order \(N=ma\), type zero, and suppose \(g^m\) is inner. Use the canonical sectors \(X_{ij}\) for \(\mathbb Z_N^2\), with \(q(i,j)=ij/N\). The canonical \(g^m\)-orbifold is

\[
U'=\bigoplus_{r\bmod a,\ s\bmod m}X_{mr,as}.
\tag{18}
\]

Indeed its modules restrict as \(\bigoplus_{s\bmod m}X_{mr,j+as}\), with labels \((r,j)\in\mathbb Z_a^2\), additive fusion and quadratic form \(rj/a\). The horizontal sum gives (18).

On (18), define \(k\) by the scalar \(e^{2\pi i s/m}\). It has actual order \(m\), extends \(g\) on \(V_L^{g^m}\), and fixes the subgroup \(\langle(m,0)\rangle\). The orthogonal quotient has representatives \((i,as)\), with \(i,s\in\mathbb Z_m\), and quadratic form

\[
q(i,as)=is/m\pmod1.
\]

Thus \(k\) has type zero, and its canonical sector labeled \((i,s)\) is \(\bigoplus_{r\bmod a}X_{i+mr,as}\). The horizontal extension consequently gives

\[
\boxed{(U')^{\operatorname{orb}(k)}
=\bigoplus_{i\bmod N}X_{i0}
=V_L^{\operatorname{orb}(g)}.}
\tag{19}
\]

All positivity statements follow from the original sectors. By (17), \(U'\) is a positive definite even unimodular lattice VOA of the original rank. Therefore (19) compresses the inner kernel to a new lattice seed and a type-zero action of order \(m\); it does not posit closure for arbitrary nonlattice intermediate VOAs.

**Corollary.** Whenever Lin–Pei has been proved for every type-zero lattice-VOA automorphism of order \(m\), it also holds for every actual finite-order type-zero automorphism \(g\) of order \(N\) with \(m\mid N\) and \(g^m\) inner. In the lattice normal form one can take \(m=|\nu|\), since that power is a torus automorphism. Thus the completed prime-order and order-four lattice theorems also cover arbitrarily large total orders whose underlying normal-form lattice isometry has one of those orders. Any subsequently proved order-\(m\) lattice theorem has the same consequence.

For the order-eight problem, the normal form has \(|\nu|\mid8\). If \(|\nu|\le4\), then \(g^4\) is a pure inner involution. Taking \(m=4,a=2\) in (18)–(19) gives an actual lattice intermediate and an order-four type-zero quotient, so the [completed order-four theorem](even-charge-orbit.md#completion-of-the-order-four-lattice-case) proves (2), with its precise divisors six for every \(n\) and twelve for odd \(n\). If \(|\nu|\le2\), take \(m=2,a=4\) and apply the [lattice involution theorem](lattice-involution.md), obtaining twelve for every \(n\). If \(\nu=1\), the [pure inner theorem](lattice-order-four.md#pure-inner-automorphism-of-any-finite-order) supplies twenty-four.

In these cases the standard lift may have larger order than the lattice isometry. Its relevant power is still a torus character; only the actual order and type of \(g\) were used in the sector calculation and lattice extension.

## Formal character barrier

There is a formal perturbation showing that ordinary character integrality and the lower-order divisors alone do not settle the remaining condition. It does not construct a lattice or VOA with the perturbed characters.

Take the actual lattice \(L=\Lambda^9\), with \(\Lambda\) the Leech lattice, so \(n=9\). Let \(g\) cyclically permute the first eight factors and fix the ninth. Its generator-twisted lowest weight is

\[
\rho_g=\frac{24}{24}\left(8-\frac18\right)=\frac{63}{8}.
\]

Thus it has actual order eight and type zero. The ordinary nonvacuum eigenspaces \(X_{0j}\), \(j\ne0\), all have lowest weight one: the first eight Heisenberg factors contain every eighth-root eigenvalue. The module \(X_{00}\) has lowest weight zero.

Let \(T(i,j)\) denote its canonical twisted traces. Modify only the identity trace by

\[
\widetilde T(0,0)=T(0,0)+48,
\qquad \widetilde T(i,j)=T(i,j)\quad\text{if }(i,j)\ne(0,0).
\tag{20}
\]

The identity label is fixed by the modular action. Therefore the added constant preserves the complete modular transformation law. Fourier inversion adds \(6q^0\) to each of the eight ordinary characters \(\operatorname{ch}X_{0j}\), and leaves every other sector character unchanged. All coefficients remain nonnegative integers. Since the added term has conformal weight nine, every conformal minimum remains unchanged. The modular matrices and their numerical fusion rules remain unchanged, as do the quantum-dimension limits: adding a bounded constant does not affect the dominant character growth. The seed character polynomial changes by 48, so its constant value modulo 48 is also unchanged.

The three canonical extension characters change by different amounts:

| Extension | Added constant |
| --- | --- |
| \(V_L^{\operatorname{orb}(g^4)}\) | \(24\) |
| \(V_L^{\operatorname{orb}(g^2)}\) | \(12\) |
| \(V_L^{\operatorname{orb}(g)}\) | \(6\) |

These follow either from the respective group averages or by counting their ordinary-sector summands: four, two, and one. Consequently the established involution and order-four divisors survive the perturbation.

The actual baseline orbifold is the orbifold of the first eight factors tensored with the untouched ninth Leech VOA. Its surviving integral lattice currents have pairing content one, so the current trace theorem gives \(24\mid d_W\). The final perturbed formal coefficient is therefore six modulo twelve and two modulo four. It fails Lin–Pei at \(n=9\), while retaining all the scalar character properties just listed and every nonidentity twisted trace.

This is an obstruction to deriving the missing parity from those scalar data alone. The baseline's refined current data, operator products, and actual Leech tensor-factor structure are not among the preserved data. No compatible such structure, lattice realization, or VOA realization of the perturbed system is asserted. The actual baseline continues to satisfy the conjecture.

## Review status

The `four_cusp` agent independently checked the order-eight sector normalization, all four phase lifts, the unique type-zero involution, and the exact negative eigenspace in (7). The `shifted_involution_review` agent independently checked the formal perturbation. The `kernel_jump` agent passed the assembled note, including the cutoff and formal barrier; its focused `order_eight_inner_review` child passed the pure-inner lattice extension and general compression, including noncoprime \(m,a\). The supervising arithmetic agent independently passed the main proof, and both that agent and the root reviewer passed the general compression corollary. The sole source-location correction from the assembled review has been applied. Final whole-note review status: **PASS**. No general divisor six for genuine order-eight isometries, no lower bound for a twisted multiplicity, and no universal VOA conclusion are asserted.
