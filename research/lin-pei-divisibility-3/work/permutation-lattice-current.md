# Permutation and lattice current

The fixed order-three probe below is an actual holomorphic CFT-type orbifold for every strongly rational holomorphic seed \(V\) of central charge \(24n>0\). It contains an invariant lattice current of norm two whose zero mode remains integral on every twisted summand. Thus the current theorem forces \(12\mid\dim X_{3n+1}\).

This does not extract a new congruence on \(n\dim V_n\). The same coupled character operation, applied to every \(f\in\mathbb Z[j]\), produces an integral weakly holomorphic Jacobi function of index one. Its constant coefficient is always divisible by twelve. The current conclusion therefore holds identically on the whole already known seed-character ring.

The exact integrality condition for a lattice current is also established: it must pair integrally with the full lattice and with each shifted momentum coset. Invariance of the current alone does not ensure this. The proofs and the scope of the arithmetic conclusion are recorded below; these author derivations have not received a separate independent review.

## Fixed actual construction

Take the even unimodular lattice

\[
L=E_8^{\oplus3},
\qquad
\alpha=(1,-1,0,0,0,0,0,0)\in E_8,
\qquad
\beta=(0,0,1,-1,0,0,0,0)\in E_8.
\]

Thus \(\alpha^2=\beta^2=2\) and \((\alpha,\beta)=0\). Put

\[
a=(\alpha,\alpha,\alpha),\qquad
h=(\beta,0,0).
\tag{1}
\]

Then \(a^2=6\), \(h^2=2\), and \((a,h)=0\). Define the actual lattice inner automorphism

\[
s=\exp(2\pi i a_0/3)
\]

on \(V_L\). It acts trivially on the Heisenberg oscillators and by

\[
s(e^\lambda)=\zeta^{(a,\lambda)}e^\lambda,\qquad
\zeta=e^{2\pi i/3},
\]

on lattice states. It has exact order three, since \(a\notin3L\) and \(L=L^*\).

Let \(\sigma=(123)\) permute \(V^{\otimes3}\), and set

\[
W=V^{\otimes3}\otimes V_L,\qquad
g=\sigma\otimes s,\qquad
X=W^{\operatorname{orb}(g)}.
\tag{2}
\]

The central charge of \(W\), and hence of \(X\), is

\[
c_X=72n+24=24(3n+1).
\tag{3}
\]

The permutation-twisted module is the actual Barron–Dong–Mason module on the vector space \(V\). Its conformal operator is

\[
L_0^{\sigma^i}=\frac13L_0^V+\frac{8n}{3},
\qquad i=1,2.
\tag{4}
\]

This is [Barron–Dong–Mason, arXiv:math/9803118v2, Theorem 3.9 and its proof](https://arxiv.org/html/math/9803118), specialized to a three-cycle.

Li transport gives the actual \(s^i\)-twisted lattice module with momentum set \(L+i a/3\), up to the harmless choice of the opposite sign convention. Its conformal weights and the action of a Heisenberg current \(k\) are

\[
N+\frac12|\lambda+i a/3|^2,
\qquad
k_0=(k,\lambda+i a/3),
\qquad \lambda\in L,\quad N\in\mathbb Z_{\ge0}.
\tag{5}
\]

The operator shifts in (5) follow directly from the \(\Delta\)-operator calculations in [Krauel–Mason, arXiv:1103.0994v1, equation (7) and the following current calculation](https://arxiv.org/html/1103.0994v1). This uses a specified lattice shift and does not require a general assertion about all inner automorphisms.

The shortest momentum in \(E_8\pm\alpha/3\) has squared norm \(2/9\). Indeed, \(0\) is the unique closest lattice vector to \(\mp\alpha/3\): this point has norm \(\sqrt2/3<\sqrt2/2\), while every nonzero \(E_8\) vector has norm at least \(\sqrt2\). Consequently the two twisted lattice modules have lowest weight \(1/3\). The two nontrivial \(g\)-twisted \(W\)-modules therefore have lowest weight

\[
\rho_g=\rho_{g^2}=\frac{8n+1}{3}>0.
\tag{6}
\]

In particular, \(9\rho_g\equiv0\pmod3\), so \(g\) has type zero. The untwisted nonvacuum eigenspaces also have positive weight. Thus the positivity and type hypotheses of [van Ekeren–Möller–Scheithauer, arXiv:1507.08142v3, Theorems 5.13 and 5.16](https://arxiv.org/html/1507.08142) hold. They construct the actual strongly rational holomorphic CFT-type VOA \(X\) in (2). No unitarity hypothesis on \(V\) is needed.

## Exact current integrality

Every Heisenberg current \(k\in L\otimes\mathbb C\) is fixed by \(s\) and therefore belongs to the untwisted fixed-point subalgebra of \(X\). Nevertheless, the exact condition for its zero mode to have integral spectrum on the whole extension is

\[
\boxed{
k_0\text{ has integral spectrum on }X
\quad\Longleftrightarrow\quad
k\in L,\quad (k,a)\in3\mathbb Z.
}
\tag{7}
\]

Sufficiency follows from (5): the charge of every momentum in every sector is then integral. Oscillators and seed states do not change this lattice charge.

For necessity, first consider the untwisted fixed-point part. For any \(\lambda\in L\), the state \(e^\lambda\) has some \(s\)-eigenvalue. The three independent seed states

\[
\omega\otimes\mathbf1\otimes\mathbf1,\qquad
\mathbf1\otimes\omega\otimes\mathbf1,\qquad
\mathbf1\otimes\mathbf1\otimes\omega
\]

form a regular orbit for \(\sigma\). An appropriate eigenvector in their span pairs with \(e^\lambda\) to give a nonzero \(g\)-invariant state. Thus every \(\lambda\in L\) occurs as the lattice momentum of a vector in \(X\), which forces \((k,L)\subseteq\mathbb Z\). Unimodularity gives \(k\in L\).

The twisted projection does not remove arbitrary fractional-charge momentum states. For every \(m\ge2\),

\[
L_mL_{-m}\mathbf1
=\frac{24n}{12}(m^3-m)\mathbf1\ne0,
\]

so \(V_m\ne0\). Hence seed states exist in every residue class modulo three. Fix any state in either shifted lattice module, including its oscillator degree. Its conformal weight belongs to \(\frac13\mathbb Z\). By (4), one can choose a seed state \(v\in V_m\), with \(m\ge2\) in the appropriate residue class, so that the total \(g^i\)-twisted conformal weight is integral.

Under the type-zero labeling, the integral-weight subspace of a nontrivial twisted module is precisely the summand selected for the holomorphic orbifold. Thus every shifted lattice state survives when paired with a suitable seed state. Integrality on \(X\) forces

\[
(k,\lambda+i a/3)\in\mathbb Z
\]

for all \(\lambda\in L\) and \(i=1,2\). Since \(k\in L\), this is equivalent to \((k,a)\in3\mathbb Z\), proving (7).

For the chosen \(h\) in (1), condition (7) holds and its current index is

\[
M_h=\frac{h^2}{2}=1.
\tag{8}
\]

Therefore [the established integral-current identity](ternary-fusion-integrality.md#a-finite-integral-current-operation) applies to the actual endpoint and proves \(12\mid\dim X_{3n+1}\).

For comparison, the equally invariant norm-two current \(k=(\alpha,0,0)\) fails (7), since \((k,a)=2\). Its twisted charges include \(2/3\). The smallest positive integer rescaling that restores integrality is \(3k\), whose index is nine and is no longer prime to three. This is the fractional-charge obstruction that an untwisted-only current check would miss.

## Coupled character with the surviving current

Let \(f(\tau)=\operatorname{ch}_V(\tau)\), and put \(y=e^{2\pi iz}\). The lattice twisted-twining functions in a phase-free type-zero normalization are

\[
B_{i,b}(\tau,z)
=\eta(\tau)^{-24}
\sum_{\lambda\in L}
\zeta^{b((a,\lambda)+i)}
q^{|\lambda+i a/3|^2/2}
y^{(h,\lambda+i a/3)},
\qquad i,b\in\mathbb F_3.
\tag{9}
\]

The full charge in the exponent of \(y\) is necessary in general. For the fixed orthogonal choice (1), it reduces to \((h,\lambda)\).

The phase in (9) is the canonical one: for \(i\ne0\), the \(s\)-eigenvalue \(\zeta^{(a,\lambda)+i}\) obeys \(L_0\equiv ij/3\pmod1\). Ordinary theta transformation and Poisson summation give

\[
B_{i,b}(-1/\tau,z/\tau)
=e^{2\pi iz^2/\tau}B_{b,-i}(\tau,z),
\qquad
B_{i,b}(\tau+1,z)=B_{i,b+i}(\tau,z).
\tag{10}
\]

The period transformations have no characteristic-changing phase:

\[
B_{i,b}(\tau,z+r\tau+s)
=e^{-2\pi i(r^2\tau+2rz)}B_{i,b}(\tau,z),
\qquad r,s\in\mathbb Z.
\tag{11}
\]

For (11), reindex \(\lambda\mapsto\lambda+rh\); the possible insertion phase is \(\zeta^{-br(a,h)}=1\), and every charge is integral. Thus all nine functions have the same index-one elliptic law.

The corresponding seed permutation functions are

\[
\begin{aligned}
P_{0,0}(f;\tau)&=f(\tau)^3,\\
P_{0,b}(f;\tau)&=f(3\tau)&& (b\ne0),\\
P_{i,b}(f;\tau)&=f((\tau+i^{-1}b)/3)&& (i\ne0).
\end{aligned}
\tag{12}
\]

The inverse is in \(\mathbb F_3\). For an actual seed, (12) follows from the permutation trace and (4); its phase agrees with the type-zero labeling because the seed central charge is \(24n\). The actual endpoint current trace is

\[
J_f(\tau,z)=
\frac13\sum_{i,b\in\mathbb F_3}
P_{i,b}(f;\tau)B_{i,b}(\tau,z).
\tag{13}
\]

In particular, \(J_f(\tau,0)\) is the actual character of \(X\) when \(f=\operatorname{ch}_V\).

## Arithmetic limitation of this probe

The formulas in (12)–(13) also define an arithmetic operation for any \(f\in\mathbb Z[j]\), without asserting that such an \(f\) is realized by a VOA. The \(P_{i,b}\) have the same permutation covariance under \(S,T\), since \(f\) is invariant under \(\mathrm{SL}_2(\mathbb Z)\). Equations (10)–(11) make \(J_f\) a scalar weakly holomorphic Jacobi function of weight zero and index one.

Its Fourier coefficients are integers. To see the only division that needs attention, let

\[
B^{s}=\frac13(B_{0,0}+B_{0,1}+B_{0,2})
\]

be the actual invariant lattice character with the current insertion. The untwisted part of (13) is

\[
\frac{f(\tau)^3-f(3\tau)}3 B_{0,0}
+f(3\tau)B^{s}.
\tag{14}
\]

The first quotient is an integral Laurent series by the characteristic-three Frobenius congruence. The coefficients of \(B^s\) are integers. For each \(i\ne0\), averaging over \(b\) simply retains the integral \(q\)-exponents of

\[
f(\tau/3)B_{i,0}(\tau,z);
\]

the matching phases in (9) and (12) show this directly. This proves integral Fourier coefficients for (13), even when the input coefficients are signed.

Write

\[
J_f(\tau,z)=\sum_{k,r}c(k,r)q^k y^r,
\qquad
Z_f(\tau)=J_f(\tau,0)=\sum_k A_kq^k.
\]

The Jacobi law gives the weight-two weakly holomorphic modular form

\[
\left.(y\partial_y)^2J_f\right|_{y=1}
-\frac16E_2Z_f.
\tag{15}
\]

Its constant coefficient is zero: a weight-two modular form times \(d\tau\) is a meromorphic differential on the compact modular curve, with no poles except possibly at the cusp, so the residue there vanishes. The \(-I\) law gives \(c(k,r)=c(k,-r)\). Taking the constant coefficient of (15) consequently yields

\[
\frac{A_0}{12}
=\sum_r\binom r2 c(0,r)
+2\sum_{s>0}\sigma_1(s)A_{-s}
\in\mathbb Z.
\tag{16}
\]

All sums are finite. In particular,

\[
\boxed{
12\mid[q^0]J_f(\tau,0)
\quad\text{for every }f\in\mathbb Z[j].
}
\tag{17}
\]

For the actual seed, (16) is the same critical current identity applied to the actual endpoint. Equation (17) shows that this conclusion imposes no extra arithmetic condition on the seed beyond its already known membership in \(\mathbb Z[j]\). Thus this fixed coupled permutation/lattice construction, followed by its norm-one current-index congruence, cannot extract the original ternary Lin–Pei residue.

This limitation concerns the specified current conclusion and this coupled operation. It does not rule out an argument retaining additional endpoint structure or a different operation. The parent [residue probe](permutation-lattice-residue-probe.md) records the complementary symbolic character calculation.
