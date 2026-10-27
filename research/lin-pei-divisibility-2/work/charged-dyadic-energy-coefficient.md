# Charged dyadic energy coefficient

Author derivation, 2026-10-27, bounded batch 46. The [entry](../ENTRY.md) and current next step were read in full. The complete energy correction in [the deck-weight comparison](charged-deck-weight-comparison.md), (21)–(23), admits a better dyadic state bound than the displayed \(N!\) bound. The proof uses coefficients of the actual fixed-bracketing state polynomial, without evaluating it on a deck.

If the original \(H_k\) are cleared by \(\pi^{\Delta_N}\), the conformal vector belongs to the given order, and the ordinary star product preserves that order, the whole correction is cleared at residue characteristic two by

\[
\boxed{\Delta_N+v_\pi\bigl(\lfloor N/4\rfloor!\bigr).}
\tag{1}
\]

This is a bound for the complete actual correction state. It does not supply the missing labelled circle certificate comparing it with the original \(\widehat\kappa_N\). The same scalar coefficient method gives no improvement at three.

## Retained actual sum

Keep exactly

\[
\begin{aligned}
H_k&=\sum_{\substack{a+b=N\\i+j=k}}
\mathcal B^0_{a,i}*\mathcal B^1_{b,j},\\
\mathcal E_N&=\sum_{j=1}^{N}R_j*H_{N-j},\\
R_j&=\frac{(-1)^j}{j!}
\bigl(\cdots((X*(X-\mathbf1))*(X-2\mathbf1))\cdots
*(X-(j-1)\mathbf1)\bigr),\qquad
X=4(h\mathbf1-\omega).
\end{aligned}
\tag{2}
\]

The product in \(R_j\) is left associated, with \(R_1=-X\). No positive-level partner or coevaluation in \(H_k\) is changed. The original second placement \(J_N\) remains unchanged in the comparison
\(\widehat\kappa_N-(H_N-J_N)-\mathcal E_N\in O(U)\).

Define actual left star powers

\[
W_0=\mathbf1,\qquad W_1=\omega,\qquad
W_{r+1}=W_r*\omega,
\tag{3}
\]

and scalar coefficients by

\[
(-1)^j\binom{4(h-t)}{j}
=\sum_{r=0}^{j}c_{j,r}t^r.
\tag{4}
\]

Then there is an equality of actual states

\[
\boxed{R_j=\sum_{r=0}^{j}c_{j,r}W_r.}
\tag{5}
\]

Indeed, expand each factor in (2) as a scalar multiple of \(\mathbf1\) plus a scalar multiple of \(\omega\), retaining the prescribed left bracketing. Since \(\mathbf1\) is an exact two-sided unit for the ordinary star product, each term is the left power (3). No associativity relation, circle reduction, or quotient is used in (5).

## Exact scalar denominator

Let \(p\) be a prime, put \(e=v_p(4)\), and consider the falling-factorial numerator

\[
F_j(x)=\prod_{r=0}^{j-1}(4x-r).
\tag{6}
\]

Its coefficient content has the exact valuation

\[
\begin{aligned}
v_p(\operatorname{cont}F_j)
&=\sum_{r=0}^{j-1}\min(e,v_p(r))\\
&=\sum_{\ell=1}^{e}\left\lceil\frac{j}{p^\ell}\right\rceil,
\qquad v_p(0)=+\infty.
\end{aligned}
\tag{7}
\]

To verify exactness, divide each linear factor by its displayed content. If \(v_p(r)<e\), its reduction modulo \(p\) is a nonzero constant; otherwise its reduction is a nonzero linear polynomial. Their product is nonzero in \(\mathbb F_p[x]\). Thus the product acquires no further common coefficient factor. The second equality in (7) counts the multiples of \(p^\ell\) in \(0,\ldots,j-1\).

Subtracting (7) from \(v_p(j!)\) shows that the maximal denominator valuation among the coefficients of \(\binom{4x}{j}\) is

\[
\begin{aligned}
d_{p,j}
&=\max\left(0,
v_p\left(\left\lfloor\frac{j}{p^e}\right\rfloor!\right)
-\#\{1\le\ell\le e:p^\ell\nmid j\}\right),\\
\max_{1\le j\le N}d_{p,j}
&=v_p\left(\left\lfloor\frac{N}{p^e}\right\rfloor!\right).
\end{aligned}
\tag{8}
\]

For the first line, split Legendre's factorial sum at \(e\), and use \(\lceil j/p^\ell\rceil-\lfloor j/p^\ell\rfloor=1\) exactly when \(p^\ell\nmid j\). The upper bound in the second line is immediate; equality holds at \(j=p^e\lfloor N/p^e\rfloor\) when this is positive. If it is zero, every denominator valuation is zero.

The substitutions \(x=h-t\) and its inverse preserve \(\mathbb Z_{(p)}[t]\). Hence the same exact common denominator bound applies to the coefficients \(c_{j,r}\) in (4). In particular,

\[
\boxed{
2^{v_2(\lfloor N/4\rfloor!)}c_{j,r}\in\mathbb Z_{(2)}
\quad(1\le j\le N),
\qquad
3^{v_3(N!)}c_{j,r}\in\mathbb Z_{(3)}.
}
\tag{9}
\]

The dyadic uniform exponent in (9) is exact for the collection of scalar polynomials through \(N\). At three, the numerator in (6) is primitive, and the leading coefficient at \(j=N\) is \((-4)^N/N!\) up to the harmless sign from (4); its ternary denominator already has valuation \(v_3(N!)\). This is coefficient sharpness in the polynomial ring, not nonintegrality of a particular VOA state or of the complete correlated sum.

## Whole-state coefficient certificate

Let \(R\) be the characteristic-zero DVR of residue characteristic two, let \(U_R\) be the specified order, and assume

\[
\omega\in U_R,\qquad
U_R*U_R\subseteq U_R,\qquad
\pi^{\Delta_N}H_k\in U_R\quad(0\le k\le N).
\tag{10}
\]

Put \(D_N=2^{v_2(\lfloor N/4\rfloor!)}\). Equations (5) and (9) give the explicit finite equality

\[
\boxed{
\pi^{\Delta_N}D_N\mathcal E_N
=\sum_{r=0}^{N}W_r*
\left(\sum_{j=\max(1,r)}^{N}
D_Nc_{j,r}\,\pi^{\Delta_N}H_{N-j}\right)
\in U_R.
}
\tag{11}
\]

Every displayed scalar in the inner sum is integral in \(R\), and every state label is an actual state in the original order. Equation (11) retains the entire correction before concluding integrality. It does not require the individual original coevaluation summands inside \(H_k\) to have the optimal conductor of their combined sum. Conversely, no extra cancellation between different \(H_k\) is assumed.

Since \(v_\pi(D_N)=v_\pi(\lfloor N/4\rfloor!)\), (11) proves (1). At three the same argument retains \(\Delta_N+v_\pi(N!)\). Additional VOA relations or correlations between the actual \(H_k\) might improve either bound; the scalar content calculation does not exclude them.

The result is an integral coefficient certificate for the displayed correction state, conditional on (10). It does not assert that the natural divided \(\mathfrak{sl}_2\) operations already provide integral zero-mode state representatives, and it does not infer any integral property from the values on the deck bottoms. The generic class comparison, its uncompiled complete circle labels, and the canonical source-conductor premise remain separate. In particular, the improvement still grows with \(N\) and does not settle the universal arithmetic endpoint.

## Author check

The coefficient-content argument (7)–(8) is a direct proof. A finite exact rational-polynomial check through \(j=16\) checked the dyadic and ternary denominator formula, including the first dyadic denominator at \(j=8\). The file received an author readback for the actual fixed bracketing, retention of the full correction sum, and separation of the state bound from a circle-certificate bound. No VOA-family scan or audit of frozen work was performed.
