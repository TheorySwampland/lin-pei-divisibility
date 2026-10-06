# D16 coset theta independent audit

Author: Lacia, geometry/triangle_review/algebra_review/restricted_mobius. Date: 2026-10-06. The full [entry](../ENTRY.md) governs this bounded check of the full coset formulas in [the D16 pair prospect](root-d16-pair-cusp-prospect-2026-10-06.md). The frozen [rank-eight cusp proof](../work/order-eight-even-rank-eight.md) and [scalar coset modularity proof](../work/niemeier-coset-parity.md) are inputs. No frozen or canonical file is changed. Low-shell classification and the paired contraction are outside this check.

## Finding

**PASS.** For \(U=D_{16}^{+}\), let

\[
\theta_a(\tau)=\sum_{x\in a+2U}q^{x^2/2},
\qquad q=e^{2\pi i\tau},
\qquad j_k(a)=\#\{x\in a+2U:x^2=2k\}.
\]

With the frozen normalization of \(C\) and \(B\), the exact full-series identities are

\[
\boxed{\begin{aligned}
q(a)=1:\quad
\theta_a&=j_1(a)C^3B+(32-64j_1(a))CB^3,\\
q(a)=0,\ a\ne0:\quad
\theta_a&=j_2(a)C^2B^2+(256-64j_2(a))B^4,\\
a=0:\quad
\theta_0&=E_4(4\tau)^2.
\end{aligned}}
\tag{1}
\]

These follow from modularity and uniqueness in the relevant two-dimensional parity subspaces. No finite coefficient agreement is used in place of a proof.

## Scalar modularity and basis

Put \(F_a(\tau)=\theta_a(\tau/2)\). These are the theta components of the even lattice \(\sqrt2U\). Its discriminant group is \(U/2U\), of order \(2^{16}\). Poisson summation and evenness give

\[
F_a|_8S=2^{-8}\sum_{c\in U/2U}(-1)^{(a,c)}F_c,
\qquad
F_a|_8T=(-1)^{q(a)}F_a.
\tag{2}
\]

The signature phase is \((-i)^8=1\). Thus \(T^2\), \(ST^2S^{-1}\), and \(-I\) act trivially; these generate \(\Gamma(2)\). The vector transformations and positive definiteness also give holomorphy at every cusp. Conjugation by \(\operatorname{diag}(2,1)\) identifies \(\Gamma_0(4)\) with \(\Gamma(2)\), proving

\[
\theta_a\in M_8(\Gamma_0(4)).
\]

The five forms \(C^{4-j}B^j\), \(0\le j\le4\), belong to this space and have distinct leading terms \(q^j\), each with coefficient one. They form a basis: the index of \(\Gamma_0(4)\) in \(SL_2(\mathbb Z)\) is six, so the valence formula bounds the order at infinity of a nonzero holomorphic weight-eight form by \(8\cdot6/12=4\). Cancelling the first five coefficients of any form against these monomials must therefore leave zero. The triangular expansion also shows that the coordinates of an integral Fourier series in this basis are integers.

Every exponent occurring in \(\theta_a\) has parity \(q(a)\), since

\[
(a+2u)^2/2=a^2/2+2(a,u)+2u^2.
\]

The series \(C\) is even in \(q\), and \(B\) is odd. An anisotropic theta series consequently has only the terms \(C^3B\) and \(CB^3\). A nonzero singular theta series has only \(C^2B^2\) and \(B^4\), because its constant coefficient is zero. In the first case the coefficient of \(C^3B\) is \(j_1(a)\); in the second the coefficient of \(C^2B^2\) is \(j_2(a)\).

## Opposite cusp normalization

The lattice \(2U\) has covolume \(2^{16}\) and dual lattice \(U/2\). Direct Poisson summation therefore gives

\[
\theta_a(-1/\tau)
=2^{-16}(-i\tau)^8
\sum_{x\in U}(-1)^{(a,x)}e^{\pi i\tau x^2/4}.
\tag{3}
\]

After applying the weight-eight slash operator, the phase is positive. The unique zero vector contributes one, independently of \(a\), so

\[
\operatorname{CT}(\theta_a|_8S)=2^{-16}.
\tag{4}
\]

For clarity, the frozen transformations of the weight-two basis can also be derived directly. Jacobi inversion gives

\[
B|_2S=-\frac{\vartheta_4(\tau/2)^4}{64},
\qquad
C|_2S=-\frac{2\vartheta_3(\tau/2)^4-\vartheta_4(\tau/2)^4}{8}.
\]

Writing \(C'=C(\tau/4)\), \(B'=B(\tau/4)\), and using \(\vartheta_3^4=\vartheta_2^4+\vartheta_4^4\), this is

\[
C|_2S=-\frac{C'+24B'}8,
\qquad
B|_2S=-\frac{C'-8B'}{64}.
\tag{5}
\]

Thus their cusp constants are respectively \(-2^{-3}\) and \(-2^{-6}\). Every weight-eight basis monomial has four weight-two factors, so its constant has positive sign:

\[
\operatorname{CT}(C^3B|_8S)=2^{-15},\quad
\operatorname{CT}(CB^3|_8S)=2^{-21},
\]

\[
\operatorname{CT}(C^2B^2|_8S)=2^{-18},\quad
\operatorname{CT}(B^4|_8S)=2^{-24}.
\tag{6}
\]

Consequently an anisotropic expansion \(j_1C^3B+\lambda CB^3\) satisfies \(64j_1+\lambda=32\), and a nonzero singular expansion \(j_2C^2B^2+\mu B^4\) satisfies \(64j_2+\mu=256\). This proves the first two identities in (1). Finally \(\theta_0=\Theta_U(4\tau)\), and the normalized theta series of an even unimodular rank-sixteen lattice is \(E_4^2\): it is a weight-eight form on \(SL_2(\mathbb Z)\), whose space in that weight is one-dimensional. This proves the zero-class identity.

The Poisson factor, signature sign, four cusp monomial constants, and both resulting linear equations received an additional independent check by the cusp-normalization subagent. No conclusion about the distribution of \(j_1\) or \(j_2\), nor the critical paired parity, is included here.
