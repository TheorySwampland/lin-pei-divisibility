# Mixed bracket moment

Status: square-bracket parity gives a larger class of skew zero modes with clean quadratic modular identities. A finite coefficient-matrix criterion preserves arithmetic of combined operators rather than assuming arithmetic of their separate components. An unweighted quadratic trace still cannot provide the desired anomaly when \(V_1=0\). No universal modular normalization is constructed.

This note continues [finite-grade skew realization](higher-zhu-realization.md) under [the fixed problem](../input/problem.md), with \(c=24n\), \(f=Z_V\), and \(E_2=1-24\sum_{r\geq1}\sigma_1(r)q^r\). It uses only new derivations; the earlier primary criterion and its arithmetic obstruction remain intact.

## Square-bracket parity equals transpose parity

**Lemma.** As operators on \(V\),

\[
\boxed{e^{L(1)}(-1)^{L(0)}=(-1)^{L[0]}.}
\tag{1}
\]

Consequently, for every square-bracket homogeneous state \(a\in V_{[k]}\),

\[
o(a)^*=(-1)^k o(a).
\tag{2}
\]

Here \(o(a)\) is the ordinary zero mode extended linearly over ordinary homogeneous components, and \(*\) is transpose for the normalized invariant symmetric form.

**Proof.** Zhu's coordinate definition gives

\[
D=L[0]=L(0)+\sum_{j\geq1}\frac{(-1)^{j+1}}{j(j+1)}L(j).
\]

Set \(\phi=e^{L(1)}(-1)^{L(0)}\). The commutator formula gives

\[
\operatorname{Ad}(e^{L(1)})L(j)
=\sum_{s\geq0}\binom{1-j}{s}L(j+s).
\]

Substitution shows \(\phi D\phi^{-1}=D\). For the coefficient of \(L(r)\), \(r\geq2\), the required finite identity is

\[
\sum_{j=2}^{r}\frac{(-1)^j\binom{r-2}{j-2}}{j(j+1)}
=\int_0^1t(1-t)^{r-1}\,dt
=\frac1{r(r+1)};
\]

the coefficients of \(L(0)\) and \(L(1)\) are immediate. All sums act locally finitely on a vector of bounded ordinary weight.

The top ordinary component of a nonzero \(D\)-eigenvector of eigenvalue \(k\) has ordinary weight \(k\). On this component, \(\phi\) acts by \((-1)^k\). Thus \(\phi a-(-1)^ka\) would be a \(D\)-eigenvector of eigenvalue \(k\) with top ordinary weight below \(k\), which is impossible. This proves (1). The invariant-form identity \(o(v)^*=o(\phi v)\) gives (2). ∎

The coordinate and adjoint definitions are in [Mason–Tuite, equations (77)–(78) and §4.2](https://arxiv.org/pdf/0912.0117v1); the transpose anti-involution is also recorded in [Dong–Li–Mason, Theorem 2.3(ii)](https://arxiv.org/html/q-alg/9612010v2#S2). Identity (1) is proved above rather than attributed to an unverified source statement.

If a finite representative \(v\) has globally skew zero mode \(Q=o(v)\), replace it by \((v-\phi v)/2\). Its zero mode remains \(Q\), and (1) decomposes it into finitely many odd bracket weights. In particular, the skew operators realized by higher Zhu algebras can be written

\[
Q=\sum_{k\ \mathrm{odd}}o(a_k),\qquad a_k\in V_{[k]}.
\tag{3}
\]

Every summand is globally skew. The integral characteristic polynomial arranged for \(Q\) on selected grades does not thereby become integral for each summand.

This statement is stronger than ordinary quasiprimary decomposition for modular purposes: each state in (3) has one bracket weight. It does not give a single bracket-homogeneous representative. In particular, \(L[-1]=L(-1)+L(0)\) has identically zero ordinary zero mode, so applying bracket derivatives does not preserve a nonzero operator while raising its weight.

## A bracket-weight-five operator moves the conformal vector

The larger class in (2) strictly escapes the ordinary-primary obstruction. Let \(u\in V_2\) be an ordinary Virasoro-primary state. Put

\[
\begin{aligned}
q&=L(-3)u-L(-2)L(-1)u+\frac16L(-1)^3u,\\
b_3&=L(-1)u+2u,\\
b_5&=q+\frac c{24}b_3.
\end{aligned}
\tag{4}
\]

Direct Virasoro commutation gives

\[
L(1)q=0,\quad L(2)q=-\frac c2L(-1)u,
\quad L(3)q=2cu,
\quad L(m)q=0\ (m\geq4).
\]

Therefore \(L[0]q=5q+(c/12)b_3\), \(L[0]b_3=3b_3\), and \(b_5\in V_{[5]}\). Moreover, \(o(b_3)=0\), so \(o(b_5)=o(q)\). Skew symmetry gives

\[
\boxed{o(b_5)\omega=-2cu.}
\tag{5}
\]

For nonzero \(u\), this is nonzero. Such \(u\) exists in the actual Moonshine VOA. Thus odd bracket states enlarge the allowed operator class: every ordinary odd-primary zero mode kills \(\omega\), but (5) does not. No characteristic-polynomial integrality is claimed for this example.

## Quadratic recursion for the enlarged class

Take finitely many states \(a_i\in V_{[k_i]}\), with each \(k_i\) odd and positive. Set

\[
Q_i=o(a_i),\quad
T_{ij}=\operatorname{Tr}_V Q_iQ_jq^{L_0-n},\quad
A_{ij}=Z(a_i[1]a_j,\tau).
\]

Equation (2) makes every \(Q_i\) skew. Zhu's recursion, [Dong–Mason, equation (3.7)](https://arxiv.org/html/math/0201318), gives

\[
\boxed{T_{ij}-\frac1{12}E_2A_{ij}\in M_{k_i+k_j}^!,
\qquad A_{ij}\in M_{k_i+k_j-2}^!.}
\tag{6}
\]

Only bracket homogeneity is needed for the modular weights. Ordinary primarity is unnecessary once (2) supplies the transpose sign. The higher-primary criterion therefore extends to odd bracket-homogeneous states, with exactly its original finite-grade arithmetic and normalization hypotheses.

For the same reason, the [arithmetic obstruction at weight seven](contraction-arithmetic.md) extends to this larger class when \(c=24\) and \(V_1=0\), retaining its per-operator characteristic-polynomial and integral-multiplier hypotheses. A bracket-weight-seven state has \(A/\Delta=\alpha H(j)+12t\), where \(t=\operatorname{Tr}_{V_2}Q^2\) and \(\alpha\) is its leading coefficient. The derivation uses modular weight, the missing grade, and \(Q\mathbf1=0\), the last following from skewness on the one-dimensional vacuum. It does not require the primary norm formula for \(\alpha\). Reduction modulo the same monic \(H\) therefore still forbids that arithmetic normalization at 2 and 3. This does not exclude the later matrix criterion with complex multipliers and arithmetic only on specified combinations.

## The raw combined square still needs a current

**Proposition.** Let \(Q=o(v)\) be globally skew, with \(v\) finite, and put \(T_Q=\operatorname{Tr}_VQ^2q^{L_0-n}\). If

\[
T_Q-\frac n6E_2f\in M_2^!,
\tag{7}
\]

then the bracket-weight-one component \(a_1\) in (3) satisfies \(a_1[1]a_1=2n\mathbf1\). In particular, (7) is impossible when \(V_1=0\).

**Proof.** Sum (6) over the components in (3), grouping by the even total weight \(R\):

\[
T_Q=\sum_{R\geq2}\left(F_R+\frac1{12}E_2A_R\right),
\quad F_R\in M_R^!,\quad A_R\in M_{R-2}^!.
\]

The sum is finite. Fix \(\tau\) with \(f(\tau)\neq0\), use \(\gamma_t=\left(\begin{smallmatrix}1&0\\t&1\end{smallmatrix}\right)\), and put \(x=t\tau+1\). The extra transformation term contributed by \(E_2A_R/12\) is

\[
\frac1{2\pi i\tau}(x^R-x^{R-1})A_R(\tau).
\]

All ordinary modular terms contribute even powers of \(x\). Comparing the odd powers with the required anomaly \(nf(\tau)(x^2-x)/(\pi i\tau)\) gives \(A_R=0\) for \(R\neq2\) and \(A_2=2nf\). Only the pair of bracket weights \(1,1\) contributes to \(A_2\). Since \(V_{[1]}=V_1\), its bracket-one product is a scalar multiple of the vacuum, giving the claim. ∎

Thus arbitrary finite-grade skew interpolation does not directly construct (7). Its combined operator can have all the required finite arithmetic and still lack any weight-two modular anomaly.

A common scalar modular multiplier also has a precise restriction. If \(C\in M_w^!\) is nonzero and \(CT_Q-(n/6)E_2f\in M_2^!\), the same comparison, allowing Laurent powers of \(x\), forces all trace blocks except total weight \(R=2-w\) to vanish. The surviving anomaly must satisfy \(CA_{2-w}=2nf\). An integral Fourier multiplier permits using even squared traces of that same combined operator on the finitely many contributing grades, but does not merge distinct nonzero modular weights.

## A finite matrix criterion preserving combined arithmetic

Different modular multipliers can instead be organized as a symmetric matrix. This gives a sufficient condition without assigning an integral characteristic polynomial to every \(Q_i\).

**Proposition.** With the states and traces in (6), suppose a symmetric matrix \(C=(C_{ij})\) satisfies

\[
C_{ij}\in M_{2-k_i-k_j}^!,
\qquad \sum_{i,j}C_{ij}A_{ij}=2nf.
\tag{8}
\]

Choose \(R\geq0\) so every entry lies in \(q^{-R}\mathbb C[[q]]\). For \(0\leq s\leq n+R\), form the finite coefficient matrix

\[
C^{(s)}=\bigl([q^{n-s}]C_{ij}\bigr)_{i,j}.
\]

Assume it admits a finite decomposition

\[
C^{(s)}=\sum_\ell b_{s\ell}v_{s\ell}v_{s\ell}^{\mathsf T},
\qquad b_{s\ell}\in\mathbb Z,
\tag{9}
\]

where each combined operator \(X_{s\ell}=\sum_i(v_{s\ell})_iQ_i|_{V_s}\) has integral characteristic polynomial. The vectors \(v_{s\ell}\) may have complex entries. Then \(12\mid n\dim V_n\).

**Proof.** Define \(B=\sum_{i,j}C_{ij}T_{ij}\). Equations (6) and (8) give \(B-(n/6)E_2f\in M_2^!\). Its constant coefficient is

\[
\operatorname{CT}B
=\sum_{s=0}^{n+R}\sum_\ell b_{s\ell}\operatorname{Tr}X_{s\ell}^2.
\]

Every \(X_{s\ell}\) is skew. Its integral characteristic polynomial and Newton's identity give \(\operatorname{Tr}X_{s\ell}^2\in2\mathbb Z\), so \(\operatorname{CT}B\) is even. The weight-two residue identity then proves the target. ∎

For a single combined operator \(Q=\sum_i r_iQ_i\) whose finite-grade characteristic polynomials are known to be integral, a concrete special case is

\[
C^{(s)}=d_s\,rr^{\mathsf T},\qquad d_s\in\mathbb Z.
\tag{10}
\]

This preserves precisely the combined arithmetic supplied by higher Zhu interpolation; it does not ask for component arithmetic. It imposes explicit finite Fourier-coefficient conditions on modular forms of different weights, in addition to the global contraction identity (8). No claim is made that such forms always exist.

The multiplier entries need not have integral Fourier coefficients, even in the finite range used in (9). The even constant term follows entirely from the integer coefficients \(b_{s\ell}\) and the characteristic polynomials of the specified combined operators. Integral Fourier multipliers remain a permitted special case, but their integrality alone does not establish (9).

The theorem is a finite algebraic test after the modular multiplier matrix is specified. Higher Zhu surjectivity supplies possible combined arithmetic operators, while (8) and (9) are additional compatibility conditions. A proof that ignores this compatibility would again split an integral combined operator into components whose arithmetic has not been controlled.

## Review

An independent focused review checked the parity identity and transpose, the weight-five witness and its sign, the generalized Zhu recursion, both modular-weight obstructions, and the finite matrix criterion. It also confirmed that global integral Fourier coefficients are unnecessary once (9) and the combined characteristic-polynomial conditions are imposed. Its requested scope clarification distinguishing the earlier bracket-seven obstruction from this weaker criterion has been incorporated.
