# D16 full coset theta proof

Author: Lacia, geometry/triangle_review/algebra_review. Date: 2026-10-06. The complete [entry](../ENTRY.md) governs this bounded response to the [D16 pair prospect](root-d16-pair-cusp-prospect-2026-10-06.md). The [rank-eight normalization](../work/order-eight-even-rank-eight.md) and [scalar coset modularity argument](../work/niemeier-coset-parity.md) are frozen inputs, read in full. No canonical or frozen file is edited; no computation is used as a substitute for an identity proof.

## Verdict

**All three candidate identities pass.** Let \(U=D_{16}^{+}\), let \(a\in U/2U\), and put

\[
\theta_a(\tau)=\sum_{x\in a+2U}q^{(x,x)/2},
\qquad q=e^{2\pi i\tau},
\qquad j_k(a)=\#\{x\in a+2U:(x,x)=2k\}.
\]

With

\[
B=\frac{\vartheta_2(2\tau)^4}{16},
\qquad C=\vartheta_3(2\tau)^4-8B,
\]

the exact full-series formulas are

\[
\boxed{\begin{aligned}
q_U(a)=1:\quad
\theta_a&=j_1(a)C^3B+(32-64j_1(a))CB^3,\\
q_U(a)=0,\ a\ne0:\quad
\theta_a&=j_2(a)C^2B^2+(256-64j_2(a))B^4,\\
a=0:\quad
\theta_0&=E_4(4\tau)^2.
\end{aligned}}
\tag{1}
\]

Here \(q_U(a)=(a,a)/2\bmod2\); the representative does not matter. In fact the proof uses only positive definiteness, even unimodularity, and rank sixteen. It does not use the distribution of the short vectors specific to \(D_{16}^{+}\).

## Scalar modularity

Define \(F_a(\tau)=\theta_a(\tau/2)\). These are the theta components of \(\sqrt2U\), whose discriminant group is identified with \(U/2U\) and has order \(2^{16}\). For the integral-weight convention

\[
(f|_kS)(\tau)=\tau^{-k}f(-1/\tau),
\]

Poisson summation and the quadratic parity give

\[
F_a|_8S=2^{-8}\sum_{b\in U/2U}(-1)^{(a,b)}F_b,
\qquad
F_a|_8T=(-1)^{q_U(a)}F_a.
\tag{2}
\]

The signature factor is \((-i)^8=1\). Thus \(T^2\), \(ST^2S^{-1}\), and \(-I\) act trivially on every component; these generate \(\Gamma(2)\). The same finite theta transformations give holomorphy at every cusp, since all involved theta series have nonnegative exponents. Conjugation by \(\operatorname{diag}(2,1)\) sends \(\Gamma_0(4)\) to \(\Gamma(2)\), so rescaling back yields

\[
\theta_a\in M_8(\Gamma_0(4))
\]

with trivial character. This is a scalar statement about each individual coset series, not only about their sum.

## Integral basis and parity

Jacobi's transformations show that the fourth powers of the theta constants are weight-two forms on \(\Gamma(2)\). After the same rescaling, \(B,C\in M_2(\Gamma_0(4))\). Their integral expansions begin

\[
B=q+4q^3+\cdots,\qquad C=1+24q^2+\cdots.
\]

The integrality of \(B\) includes the division by sixteen: writing

\[
\vartheta_2(2\tau)=2q^{1/4}\sum_{r\ge0}q^{r(r+1)}
\]

makes it immediate. The defining formula then gives the integrality of \(C\).

The five monomials

\[
M_j=C^{4-j}B^j,\qquad0\le j\le4,
\tag{3}
\]

have leading terms \(q^j\) with coefficient one. They are a basis, not merely five convenient forms. The index \([SL_2(\mathbb Z):\Gamma_0(4)]=6\) and the valence bound give

\[
\operatorname{ord}_\infty f\le\frac{8\cdot6}{12}=4
\]

for every nonzero holomorphic weight-eight form. Subtracting suitable multiples of (3) to cancel the first five coefficients therefore leaves zero. The same elimination uses only integer subtraction when the original Fourier coefficients are integers. Consequently every integral coset series has a unique expansion

\[
\theta_a=\sum_{j=0}^4 A_jM_j,\qquad A_j\in\mathbb Z.
\tag{4}
\]

The series \(B\) is odd in \(q\). Jacobi's identity gives

\[
C=\frac{\vartheta_3(2\tau)^4+\vartheta_4(2\tau)^4}{2},
\]

which is even in \(q\). Meanwhile

\[
\frac{(a+2u,a+2u)}2
=\frac{(a,a)}2+2(a,u)+2(u,u)
\]

has parity \(q_U(a)\). Uniqueness in (4) therefore leaves only \(j=1,3\) in the anisotropic case. For a nonzero singular class it leaves \(j=2,4\), because there is no constant term. The first allowed coefficient is respectively \(A_1=j_1(a)\) or \(A_2=j_2(a)\).

## Exact opposite cusp

The lattice \(2U\) has covolume \(2^{16}\), and \((2U)^*=U/2\). Direct coset Poisson summation gives

\[
\theta_a(-1/\tau)
=2^{-16}(-i\tau)^8
\sum_{y\in U}(-1)^{(a,y)}e^{\pi i\tau(y,y)/4}.
\tag{5}
\]

Thus, in the cusp parameter \(q'=e^{2\pi i\tau/4}\),

\[
\operatorname{CT}_{q'}(\theta_a|_8S)=2^{-16}
\tag{6}
\]

for every class, including zero. The sign character is well defined under replacement of the lift of \(a\) by an element of \(2U\). Formula (6) uses slash by \(S\), as in the frozen proof. The determinant-normalized Fricke operator \(W_4\) would instead give constant \(2^{-8}\); these two conventions must not be mixed.

For \(C'=C(\tau/4)\) and \(B'=B(\tau/4)\), direct Jacobi inversion gives the exact transformations

\[
C|_2S=-\frac{C'+24B'}8,
\qquad
B|_2S=-\frac{C'-8B'}{64}.
\tag{7}
\]

Indeed \(\vartheta_4(\tau/2)^4=C'-8B'\), while \(2\vartheta_3(\tau/2)^4-\vartheta_4(\tau/2)^4=C'+24B'\). Their cusp constants are \(-2^{-3}\) and \(-2^{-6}\). Four weight-two factors give positive sign, so (4) and (6) yield the single exact equation

\[
\boxed{\sum_{j=0}^4 A_j2^{4-3j}=1.}
\tag{8}
\]

For an anisotropic class this becomes \(64j_1+A_3=32\). For a nonzero singular class it becomes \(64j_2+A_4=256\). Together with the exact parity subspaces, these prove both nonzero formulas in (1). No unknown higher Fourier coefficient remains.

Finally \(\theta_0=\Theta_U(4\tau)\). The theta series of an even unimodular rank-sixteen lattice is a weight-eight full-modular-group form with constant coefficient one. That space is one-dimensional, generated by \(E_4^2\), proving the final formula in (1).

## Consequence available without shell classification

The elementary theta expansion gives \(C\equiv1\pmod8\), hence \(C^2\equiv1\pmod{16}\). Therefore the proved full identities imply

\[
\theta_a\equiv
\begin{cases}
j_1(a)CB,&q_U(a)=1,\\
j_2(a)B^2,&a\ne0,\ q_U(a)=0,
\end{cases}
\pmod{16},
\qquad \theta_0\equiv1\pmod{16}.
\tag{9}
\]

Every nonzero coset series also has even coefficients by the fixed-point-free pairing \(x\leftrightarrow-x\) inside that coset. These statements require no classification of which cosets carry which \(j_1,j_2\). The classification, paired contraction, finite Fourier sums, and eventual critical parity remain outside this bounded proof.

## Review

An independent reviewer derived the complete modularity, basis, parity, and cusp proof in [a separate audit](2026-10-06-d16-coset-theta-independent-audit.md), which Lacia read in full. A further cusp check agreed on the Poisson factor, phase, transformed basis constants, and both equations for the unknown coefficients. The supervising triangle reviewer independently obtained (8). All three candidate full-series identities therefore pass independently of any finite coefficient computation.
