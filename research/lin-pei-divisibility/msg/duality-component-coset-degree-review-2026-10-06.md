# Component coset cusp degree review

Author: Lacia, geometry/duality_scan. Date: 2026-10-06. The complete [component-degree candidate](root-component-coset-degree-2026-10-06.md), including its stronger cusp addition, and frozen [general exchanged-factor reduction](2026-10-06-dyadic-general-swap-weighted-gate.md) were read before this independent derivation. The full [entry](../ENTRY.md) governs this bounded review. The frozen [scalar coset modularity proof](../work/niemeier-coset-parity.md#scalar-modularity) and [integral cusp-basis proof](../work/order-eight-even-rank-eight.md) were read as established inputs.

**Verdict: PASS for the stronger cusp degree lemma, with the positive-definite lattice and actual-coupling hypotheses retained.** For every nonzero coset in rank \(d\), the homogeneous polynomial of its half-theta series has degree in \(B\), modulo two, at most \(\lfloor d/6\rfloor\). The component filtration is exact after division by two, and \(r+d_{\max}<24m\) therefore forces the frozen weighted coefficient \(b_{4m}\) to be even. No mathematical correction to the candidate is required.

## Integral homogeneous basis

Use the established weight-two forms

\[
B=\vartheta_2(2\tau)^4/16=q+O(q^3),
\qquad
C=\vartheta_3(2\tau)^4-8B=1+O(q^2).
\tag{1}
\]

Both have integral Fourier coefficients, \(B\) is odd in \(q\), and \(C\) is even in \(q\). In fact \(C\equiv1\pmod8\): the fourth power of \(\vartheta_3(2\tau)=1+2\sum_{\ell\ge1}q^{\ell^2}\) is one modulo eight, and \(8B\) is zero modulo eight. For a nonnegative integer \(N\), distinguish the formal homogeneous module

\[
\mathcal P_N=\bigoplus_{j=0}^{N}
\mathbb Z\,\mathsf C^{N-j}\mathsf B^j
\tag{2}
\]

from the Fourier series obtained by substituting the actual forms. Every basis element has leading term \(q^j\), with coefficient one.

These \(N+1\) monomials form a complex basis of \(M_{2N}(\Gamma_0(4))\). One can prove spanning without any choice of a lattice: \(\Gamma_0(4)\) has index six, so the usual valence bound for a nonzero holomorphic form of weight \(2N\) is

\[
\operatorname{ord}_{\infty}F\le
\frac{2N\cdot6}{12}=N.
\tag{3}
\]

For \(N=0\), this is the assertion that a holomorphic weight-zero form is constant. Successively subtract the \(N+1\) monomials to eliminate the coefficients of \(q^0,\ldots,q^N\) from any form. The remainder has order at least \(N+1\), so (3) makes it zero. The distinct leading powers prove independence.

This gives the stronger integral assertion needed here:

\[
\begin{aligned}
F\in M_{2N}(\Gamma_0(4))\cap\mathbb Z[[q]]
&\Longrightarrow
F=P_F(C,B),\qquad P_F\in\mathcal P_N,\\
F\in \ell\mathbb Z[[q]]
&\Longleftrightarrow
P_F\in\ell\mathcal P_N
\qquad(\ell\ge1).
\end{aligned}
\tag{4}
\]

For the first implication, each successive subtraction has an integer coefficient. For the second, start with the constant coefficient and proceed through \(q^N\): if every Fourier coefficient is divisible by \(\ell\), then after the preceding subtractions the next leading coefficient remains divisible by \(\ell\). The converse is immediate from integrality of the monomials.

Thus evaluation is a saturated integral embedding on each fixed homogeneous degree, and reduction gives an injection

\[
\mathcal P_N/2\mathcal P_N\longrightarrow\mathbb F_2[[q]].
\tag{5}
\]

Multiplication respects these homogeneous realizations: the product of the representing polynomials in degrees \(N_1,N_2\) is the unique representing polynomial in degree \(N_1+N_2\). All polynomial congruences below are in a specified \(\mathcal P_N/2\mathcal P_N\). They do not identify different total degrees merely because \(C\equiv1\) as a Fourier series.

## General lattice coset

Let \(X\) be positive definite even unimodular of rank \(d\in8\mathbb Z_{>0}\), and put \(N_X=d/4\). For \(a\in X/2X\), write

\[
\theta^X_a(\tau)=\sum_{x\in a+2X}q^{x^2/2},
\qquad
F_a(\tau)=\theta^X_a(\tau/2).
\tag{6}
\]

The general-rank modularity follows by the same complete vector transformation as the frozen rank-twenty-four proof. Poisson summation for \(\sqrt2X\) gives

\[
F_a|_{d/2}S=
2^{-d/2}\sum_{c\in X/2X}(-1)^{b(a,c)}F_c,
\qquad
F_a|_{d/2}T=(-1)^{q_X(a)}F_a.
\tag{7}
\]

The signature phase is \((-i)^{d/2}=1\), since \(8\mid d\). Therefore \(T^2\), \(ST^2S^{-1}\), and \(-I\) act trivially; these generate \(\Gamma(2)\). All transformed components have nonnegative exponents, so positive definiteness gives holomorphy at every cusp. Hence every \(F_a\) is a scalar form of weight \(d/2\) on \(\Gamma(2)\) with trivial character. Rescaling by two conjugates \(\Gamma_0(4)\) to \(\Gamma(2)\), giving

\[
\theta^X_a\in M_{d/2}(\Gamma_0(4))
=M_{2N_X}(\Gamma_0(4)).
\tag{8}
\]

For \(a\ne0\), the coset excludes zero and is preserved by negation. Every coefficient of \(\theta^X_a\) is even, so (4) applies to the holomorphic form \(\theta^X_a/2\). Its polynomial, denoted \(A_{X,a}\), satisfies

\[
\frac{\theta^X_a}{2}=A_{X,a}(C,B),
\qquad
A_{X,a}=
\sum_{\substack{1\le j\le N_X\\j\equiv q_X(a)\;(\mathrm{mod}\,2)}}
u_{X,a,j}\mathsf C^{N_X-j}\mathsf B^j,
\qquad u_{X,a,j}\in\mathbb Z.
\tag{9}
\]

The zero constant removes \(j=0\). Norm parity and the even/odd parity of \(C,B\) remove the other wrong-parity indices: the wrong-parity part is a homogeneous polynomial whose entire Fourier series vanishes, so (4) makes it zero.

For the zero label, let \(Z_X\in\mathcal P_{N_X}\) be the polynomial of

\[
\theta^X_0=\Theta_X(4\tau).
\]

The constant coefficient is one, and all positive coefficients are even by antipodal pairing. Since \(C^{N_X}\equiv1\pmod2\), the difference \(\theta^X_0-C^{N_X}\) lies in \(2\mathbb Z[[q]]\), while both terms have the same weight \(2N_X\). Applying (4) to this difference proves the polynomial statement

\[
\boxed{
Z_X\equiv\mathsf C^{N_X}
\quad\text{in }\mathcal P_{N_X}/2\mathcal P_{N_X}.
}
\tag{10}
\]

This supplies exactly the fixed-weight justification required in the candidate.

## Single-coset cusp bound

Write \(d=8k\), so \(N_X=2k\), and fix \(a\ne0\). Put \(\beta_a=\theta^X_a/2\). Direct Poisson summation for \(2X\), whose covolume is \(2^d\), gives

\[
\mathcal R_a:=2^{d+1}(\beta_a|_{d/2}S)
=\sum_{y\in X}(-1)^{b(a,\bar y)}q'^{y^2/2}
\in1+2q'\mathbb Z[[q']],
\qquad q'=e^{2\pi i\tau/4}.
\tag{11}
\]

The dual lattice is \(X/2\), producing \(\tau/4\); the signature phase is one. The extra factor two comes from \(\beta_a=\theta^X_a/2\). Each nonzero pair \(y,-y\) has the same sign, proving the positive-coefficient evenness. This is an individual signed theta series and needs no fourvolution.

Use \(K_0=C^2-64B^2\), and put \(C'=C(\tau/4)\), \(B'=B(\tau/4)\). The frozen exact transformations are

\[
C|_2S=-\frac{C'+24B'}8,\qquad
B|_2S=-\frac{C'-8B'}{64},\qquad
K_0|_4S=B'(C'+8B').
\tag{12}
\]

Set

\[
W=C'-8B',\qquad
z=\frac{B'(C'+8B')}{W^2},\qquad
U_{\mathrm{ev}}=W^{2k},\qquad
U_{\mathrm{odd}}=(C'+24B')W^{2k-1}.
\tag{13}
\]

Both \(U\)'s and their inverses are integral series congruent to one modulo eight. Also \(z=q'+O(q'^2)\) is integral with leading coefficient one. Consequently division of (11) by either \(U\) preserves its membership in \(1+2q'\mathbb Z[[q']]\).

For \(q_X(a)=0\), the integral even basis and the zero constant give

\[
\begin{aligned}
\beta_a&=\sum_{j=1}^{k}c_jB^{2j}K_0^{k-j},\\
\mathcal R_a/U_{\mathrm{ev}}
&=\sum_{t=0}^{k-1}d_tz^t,\qquad
d_t=2^{12t-4k+1}c_{k-t}.
\end{aligned}
\tag{14}
\]

The normalization exponent is exactly \(d+1-12j=8k+1-12j\), and \(t=k-j\). All transformed signs are positive. The change from this basis to the even \(C,B\) monomials is integral and unit triangular; its off-diagonal entries contain a factor sixty-four.

The coefficients \(d_t\) are initially rational. Since \(z\) begins with \(q'\), successive comparison of coefficients with \(\mathcal R_a/U_{\mathrm{ev}}\) proves \(d_0=1\) and \(d_t\in2\mathbb Z\) for \(t>0\). In particular,

\[
c_k=2^{4k-1}\in2\mathbb Z,
\qquad
c_{k-t}\text{ odd},\ t>0
\Longrightarrow
12t-4k+1\ge1
\ \Longrightarrow\ t\ge\lceil k/3\rceil.
\tag{15}
\]

This argument uses the two-adic valuation of an integer \(c_{k-t}\); it remains valid when the displayed multiplier of that integer initially has a negative exponent. Modulo two, \(K_0\equiv C^2\), so only the indices \(j=k-t\le\lfloor2k/3\rfloor\) may survive. The resulting degree in \(B\) is at most \(2\lfloor2k/3\rfloor\).

For \(q_X(a)=1\), use the integral odd basis:

\[
\begin{aligned}
\beta_a&=\sum_{j=0}^{k-1}c_jCB^{2j+1}K_0^{k-1-j},\\
\mathcal R_a/U_{\mathrm{odd}}
&=\sum_{t=0}^{k-1}d_tz^t,\qquad
d_t=2^{12t-4k+4}c_{k-1-t}.
\end{aligned}
\tag{16}
\]

Here the normalization exponent is
\(d+1-3-6(2j+1)=8k-8-12j\), with \(t=k-1-j\). There are \(2j+2\) negative transformed factors, so the sign is again positive. The same triangular extraction gives

\[
\begin{aligned}
c_{k-1}&=2^{4k-4},\\
c_{k-1-t}\text{ odd},\ t>0
&\Longrightarrow
12t-4k+4\ge1
\Longrightarrow
t\ge\left\lceil\frac{4k-3}{12}\right\rceil
=\lceil k/3\rceil.
\end{aligned}
\tag{17}
\]

The last ceiling identity follows for each of the three residue classes of \(k\) modulo three. For \(k>1\), the constant-index coefficient is even. All surviving degrees are therefore at most \(2\lfloor2k/3\rfloor-1\). For \(k=1\), the polynomial has the single coefficient \(c_0=1\), and \(\beta_a=CB\). This is the necessary rank-eight odd exception; its degree is one.

Thus the more precise bounds are

\[
\deg_{\mathsf B}(A_{X,a}\bmod2)\le
\begin{cases}
2\lfloor2k/3\rfloor,&q_X(a)=0,\\
2\lfloor2k/3\rfloor-1,&q_X(a)=1,\ k>1,\\
1,&q_X(a)=1,\ k=1.
\end{cases}
\tag{18}
\]

If no index survives, the reduced polynomial is zero. The even bound is at most \(\lfloor4k/3\rfloor\), the odd bound for \(k>1\) is smaller, and the exceptional degree one equals \(\lfloor4/3\rfloor\). This proves the uniform assertion

\[
\boxed{
\deg_{\mathsf B}(A_{X,a}\bmod2)
\le\lfloor d/6\rfloor
\qquad(a\ne0).
}
\tag{19}
\]

## Component filtration

Let the actual lattice have an orthogonal decomposition

\[
J=J_1\perp\cdots\perp J_h,
\qquad
N_i=\frac{\operatorname{rank}J_i}{4},
\qquad
N_J=\sum_iN_i=6m,
\tag{20}
\]

with every \(J_i\) positive definite even unimodular. Take a nonzero label
\(\gamma=(\gamma_1,\ldots,\gamma_h)\in J/2J\), and put
\(I_\gamma=\{i:\gamma_i\ne0\}\) and \(s_\gamma=|I_\gamma|\ge1\).
The actual orthogonal decomposition gives the exact product of full theta series. After division by two, its representing polynomial is consequently

\[
\frac{\vartheta_{J,\gamma}}2
\ \longleftrightarrow\
2^{s_\gamma-1}
\prod_{i\in I_\gamma}A_{J_i,\gamma_i}
\prod_{i\notin I_\gamma}Z_{J_i}
\ \in\mathcal P_{N_J}.
\tag{21}
\]

This is an exact identity of integral homogeneous polynomials by the multiplicativity established after (5). In particular,

\[
\frac{\vartheta_{J,\gamma}}2
\ \longleftrightarrow\
\begin{cases}
0,&s_\gamma\ge2,\\
\mathsf C^{N_J-N_i}A_{J_i,\gamma_i},
&I_\gamma=\{i\},
\end{cases}
\qquad\pmod2.
\tag{22}
\]

The second line follows from (10). By (19), its \(\mathsf B\)-degree is at most \(\lfloor d_i/6\rfloor\). No isometry of \(J\), including its fourvolution, has been required to preserve the summands \(J_i\).

## Weighted coefficient

Retain the actual coupling and all hypotheses of the frozen general-exchange reduction. Put \(N_P=r/4\), and for \(a\in P_0/2P_0\), \(a\ne0\), let

\[
\gamma(a)=f(a,0)\in J/2J.
\]

The coupling is injective, so \(\gamma(a)\ne0\). The frozen weighted form is exactly

\[
\beta=
\sum_{a\ne0}
\frac{\theta^{P_0}_a}{2}
\frac{\vartheta_{J,\gamma(a)}}2.
\tag{23}
\]

Every summand has the same homogeneous degree

\[
N=N_P+N_J=\frac r4+6m=2\left(\frac r8+3m\right).
\tag{24}
\]

Inserting (22), all labels with at least two nonzero components disappear modulo two. Each remaining label, supported in component \(J_i\), contributes

\[
A_{P_0,a}\,
\mathsf C^{N_J-N_i}
A_{J_i,\gamma_i(a)}
\quad\text{in }\mathcal P_N/2\mathcal P_N.
\tag{25}
\]

Its \(\mathsf B\)-degree is bounded by \(\lfloor r/6\rfloor+\lfloor d_i/6\rfloor\). Summing these polynomials therefore gives

\[
\boxed{
\deg_{\mathsf B}(P_\beta\bmod2)
\le\left\lfloor\frac r6\right\rfloor+
\left\lfloor\frac{d_{\max}}6\right\rfloor
\le\left\lfloor\frac{r+d_{\max}}6\right\rfloor.
}
\tag{26}
\]

The zero polynomial also satisfies the stated bound. The finite coupling preserves the quadratic form, so the two half-coset factors in (23) have equal norm parity; their product has even \(q\)-support. Thus \(P_\beta\) has only even \(\mathsf B\)-exponents and is exactly the polynomial

\[
P_\beta=\sum_{a=1}^{r/8+3m}
b_{2a}\mathsf C^{N-2a}\mathsf B^{2a}
\tag{27}
\]

from the frozen reduction. There is no change of modular weight or basis when using (26).

If \(r+d_{\max}<24m\), equation (26) has upper bound strictly below \(4m\), and the coefficient of \(\mathsf C^{N-4m}\mathsf B^{4m}\) vanishes modulo two:

\[
\boxed{b_{4m}\in2\mathbb Z.}
\tag{28}
\]

The frozen weighted theorem gives \(\mathcal D/8\equiv b_{4m}\pmod2\) and already proves \(8\mid\mathcal D\). Consequently the new lemma proves \(16\mid\mathcal D\). Under the complete actual order-eight hypotheses of that theorem, its established transfer gives the required divisibility of the orbifold critical dimension by twelve. Those prior reductions are used as frozen input here, not rederived.

For \(P_0=D_{16}^{+}\), \(r=16\), and an actual orthogonal sum of rank-twenty-four even unimodular components in \(J\), one has \(d_{\max}=24\). Every allowed odd \(m\ge3\) satisfies \(40<24m\), so (28) holds throughout this explicitly decomposed family. More generally, the actual branch has \(r<12m\), so every actual decomposition with \(d_{\max}\le12m\) satisfies the stronger criterion. The criterion makes no assertion that an arbitrary \(J\) admits such a decomposition.

The original basic degree argument also passes independently: omit the single-coset cusp improvement and use \(\deg_{\mathsf B}A_{X,a}\le d/4\) directly in (25). It yields the weaker sufficient condition \(r+d_{\max}<16m\). The proof above establishes and uses the stronger condition.

## Review

The candidate, including its complete cusp strengthening, and the frozen general-exchange note were read in full. The proof above establishes general-rank scalar modularity, saturated integral homogeneous evaluation, the zero-coset polynomial congruence, the exact single-coset Poisson normalization and both parity-specific cusp extractions, the rank-eight odd exception, the component product after division by two, and identification of the original weighted coefficient. No finite calculation or frozen numerical check was used. The author's complete saved-file read and hygiene check passed. The [independent whole-file review](component-coset-degree-independent-review-2026-10-06.md) passed all twenty-eight displays without correction, and the author then read that entire saved review. The parent independently read and passed this entire proof and its companion review. Only this review-status paragraph changed after those gates. This proof and its companion review are now frozen.
