# Review of the balanced divided Hecke gate

## Result

**PASS** for every equation and the stated scope of the saved [divided Hecke gate](2026-10-07-balanced-divided-hecke-gate.md). Lacia independently read the complete assembled note, checked the actual integral input against the frozen [cube-fixed companion](../work/order-nine-cube-companion.md), and rederived the operator and division formulas symbolically. An existing independent helper separately checked the Jacobi extraction and Eisenstein correction before assembly. The full research entry and fixed problem govern this review, and the Markdown style skill is applied.

No finite Fourier truncation, numerical inventory, or predecessor computation is used in this audit. The primary note and frozen note were not edited.

## Integral input

The companion theorem supplies divisibility by nine in the polynomial ring $\mathbb Z[j]$, rather than merely a congruence between finitely many theta coefficients. Multiplication by $\Delta^n$ therefore gives the actual integral form

\[
H=\frac{\Theta_L-\Theta_{L_{\mathrm a}}}{9}
=\sum_{j=1}^n h_jE_4^{3(n-j)}\Delta^j.
\]

The common monic term of the two degree-$n$ character polynomials cancels, so $H$ is cuspidal and there is no $j=0$ basis term. The displayed $n$ forms have successive leading terms $q,\ldots,q^n$ and form the usual integral basis of $S_{12n}$. In particular,

\[
h_n=\frac{P_L(0)-P_{L_{\mathrm a}}(0)}9.
\]

Together with $27\mid P_{L_{\mathrm a}}(0)$ and the companion theorem's remaining-residue criterion, this identifies the actual target as $h_n\equiv0\pmod3$ when $3\nmid n$. No different neighbor lattice is substituted into this argument.

## Ordinary operator

For $j<n$, the product rule gives

\[
D\!\left(E_4^{3(n-j)}\Delta^j\right)
=nE_2E_4^{3(n-j)}\Delta^j
-(n-j)E_4^{3(n-j)-1}E_6\Delta^j.
\]

Subtracting $nE_2$ times the basis element proves equation (4). For $j=n$, $D\Delta^n=nE_2\Delta^n$ gives exact vanishing. Thus the top coefficient is absent from the Serre derivative over the integers.

Over $\mathbb F_3$, $E_2=E_4=E_6=1$ and $\Delta=q\varphi(q^3)^8$. Consequently $D\Delta^j=j\Delta^j$, and the support of $\Delta^j$ lies in exponent class $j$ modulo three. Frobenius gives $\Delta^{3k}=V_3\Delta^k$. These observations prove equation (6). The distinct initial exponents of the powers of $\Delta$ give their linear independence. Hence the Serre-derivative kernel consists precisely of the powers with $j\equiv n\pmod3$, and $U_3$ kills that whole kernel because $3\nmid n$. Equation (7) follows.

## Jacobi extraction

The cited [Jacobi identity in Garvan's thesis, Chapter 5, printed page 95](https://qseries.org/fgarvan/masters-thesis/msc-ch5.PDF) has the normalization used in equation (9). Splitting its summation index into classes modulo three gives the exact integral dissection

\[
\varphi(q)^3=X(q^3)+3qY(q^3),\qquad
Y(q)=-\varphi(q^3)^3.
\]

The class $\ell=3u+1$ contributes exactly $-3q\varphi(q^9)^3$; both other classes have exponents divisible by three. Reduction modulo three gives $X\equiv\varphi$ and $Y\equiv-\varphi^9$.

In

\[
\Delta^j=q^j\bigl(X(q^3)+3qY(q^3)\bigr)^{8j},
\]

the binomial term with index $s$ has Fourier exponents congruent to $j+s$ modulo three. Thus $U_3$ selects exactly $s\equiv-j\pmod3$.

For $j=3k+1$, every selected term has a factor nine. Modulo 27, only $s=2$ contributes. After division by nine its coefficient is $\binom{8j}{2}\equiv1\pmod3$, and its remaining series is

\[
q^{k+1}\varphi^{8j-2+18}
=q^{k+1}\varphi^{24(k+1)}
=\Delta^{k+1}.
\]

For $j=3k+2$, every selected term has a factor three. Modulo nine, only $s=1$ contributes. After division by three, $8j\equiv1\pmod3$ and the single factor $Y$ gives the minus sign:

\[
-q^{k+1}\varphi^{8j-1+9}=-\Delta^{k+1}.
\]

This proves equations (12) and (13), including coefficientwise integrality before reduction, for every $k\ge0$.

## Eisenstein correction

Expanding $(1+240\sum\sigma_3q^m)^{3b}$ modulo 27 gives

\[
E_4^{3b}\equiv1+18b\sum_{m\ge1}\sigma_1(m)q^m\pmod{27}.
\]

The quadratic term is divisible by 27 because $3\mid\binom{3b}{2}$, and every higher term already contains $240^3$. In the linear term, $\sigma_3(m)\equiv\sigma_1(m)\pmod3$ gives the stated coefficient. This also proves $E_4^{3b}\equiv1\pmod9$.

For $m\equiv2\pmod3$, pairing divisors $d$ and $m/d$ proves $\sigma_1(m)\equiv0\pmod3$; there is no fixed divisor pair, since a square cannot be two modulo three. Since $\Delta^{3k+1}$ has support one modulo three, this implies

\[
U_3\!\left(\Bigl(\sum_{m\ge1}\sigma_1(m)q^m\Bigr)\Delta^{3k+1}\right)\equiv0\pmod3.
\]

Therefore the Eisenstein correction vanishes after division by nine in the $3k+1$ case. In the $3k+2$ case, its divisibility by nine already makes it vanish after division by three and reduction modulo three. Both identities in equation (8) are valid with the full $E_4^{3b}$ factor. The note correctly avoids replacing that factor by one prematurely.

## Hecke condition

Equation (16) defines exact integral projections on the specified basis coefficients. A projection that only agrees modulo three would not suffice for either divided operation. The note explicitly preserves this distinction from Fourier residue-class extraction.

The standard weight-$12n$ formula

\[
T_3=U_3+3^{12n-1}V_3
\]

preserves level-one cusp forms. Equation (8) proves that $T_3\Pi_1H$ is coefficientwise divisible by nine and $T_3\Pi_2H$ is coefficientwise divisible by three. Division therefore gives the integral cusp forms $G_1,G_2$ in equation (17). Since $12n-1\ge11$, the $V_3$ contribution vanishes modulo three after either division. Equation (18) follows with the displayed signs.

For $n\equiv\alpha\pmod3$ and $d=\lceil n/3\rceil$, the largest exponent in the appropriate polynomial $\overline{G_\alpha}$ is at most $d$. Its coefficient is $\overline h_n$ if $\alpha=1$ and $-\overline h_n$ if $\alpha=2$. Independence of the powers of $\overline\Delta$ proves

\[
27\mid P_L(0)-P_{L_{\mathrm a}}(0)
\quad\Longleftrightarrow\quad
\deg_{\overline\Delta}\overline{G_\alpha}\le d-1.
\]

This includes the zero polynomial. The stronger block-divisibility conditions stated after equation (19) imply the degree bound, as claimed.

## Scope

The argument detects the missing coefficient through a divided integral Hecke operation. It does not prove that coefficient vanishes for every actual balanced lattice. Every operator identity is valid for arbitrary integral forms in the displayed basis, so the degree drop still requires information specific to the actual theta difference.

**Final saved-file review: PASS.** No correction to the primary argument is required. The modulo-27 lattice residue remains open.
