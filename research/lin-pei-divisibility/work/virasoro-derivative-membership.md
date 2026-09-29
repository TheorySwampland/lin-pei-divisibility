# One actual Virasoro derivative membership

Status: an explicit rational certificate proves that the first Serre derivative of the universal weight-thirteen contraction belongs to the actual odd-contraction ideal at central charge \(24\). Its multipliers have cusp pole at most one. The identity holds as a universal Virasoro trace differential operator, without specializing the character. It does not prove derivative closure, membership of further derivatives, or the corresponding statement at other central charges. Arithmetic compatibility remains separate.

The full [entry](../ENTRY.md) and [problem](../input/problem.md) were read. This note continues the specific realizability question in [the differential reduction](contraction-differential.md), using new files only.

## The certificate

Use the square-bracket vacuum Virasoro subalgebra at charge \(24\). For a partition \(\lambda=(\lambda_1,\ldots,\lambda_r)\), with every part at least two, write

\[
w_\lambda=L[-\lambda_1]\cdots L[-\lambda_r]\mathbf1.
\]

Put

\[
a=w_{(2,2)}[0]w_{(5,5)},\qquad
A_{13}=Z_V(a[1]a),\qquad
p=w_{(3,2,2,2)},\qquad
x=E_4,\quad y=E_6,\quad S=x^3-y^2=1728\Delta.
\tag{1}
\]

The state \(a\) is the unscaled weight-thirteen state of [the universal Virasoro construction](virasoro-arithmetic.md). For every bracket state in this note, oddness means odd square-bracket weight. No ordinary primarity is assumed.

**Theorem, with an explicit exact-arithmetic certificate.** For every VOA in the fixed problem with \(c=24\), there are ten rational polynomials \(P_i(x,y)\), given in the coefficient file below, such that

\[
\boxed{\sum_{i=1}^{10}P_i(E_4,E_6)\,
Z_V(p[1]w_{\lambda_i})
=1728\Delta\,\delta A_{13}.}
\tag{2}
\]

The ten right states and their contraction weights are as follows.

| \(i\) | \(\lambda_i\) | \(\operatorname{wt}(p[1]w_{\lambda_i})\) | \(\operatorname{wt}P_i\) |
|---|---|---:|---:|
| 1 | \((3,2,2,2)\) | 16 | 22 |
| 2 | \((3,3,3,2)\) | 18 | 20 |
| 3 | \((3,2,2,2,2)\) | 18 | 20 |
| 4 | \((4,3,2,2,2)\) | 20 | 18 |
| 5 | \((3,3,3,2,2)\) | 20 | 18 |
| 6 | \((3,2,2,2,2,2)\) | 20 | 18 |
| 7 | \((4,4,4,3)\) | 22 | 16 |
| 8 | \((4,4,3,2,2)\) | 22 | 16 |
| 9 | \((4,3,3,3,2)\) | 22 | 16 |
| 10 | \((3,3,3,3,3)\) | 22 | 16 |

The [explicit coefficient file](virasoro_derivative_certificate.json) records the nineteen nonzero monomials of the ten \(P_i\), with every coefficient given as an exact rational number. No coefficient is determined by the chosen VOA or its character. The [verification script](virasoro_derivative_check.py) reads this fixed data and recomputes all state products and trace operators; it does not regenerate or fit the coefficients during verification.

Dividing (2) by \(S\) gives

\[
\delta A_{13}
=\sum_i B_i\,Z_V(p[1]w_{\lambda_i}),\qquad
B_i=\frac{P_i}{1728\Delta}
\in M_{26-\operatorname{wt}(p[1]w_{\lambda_i})}^!.
\tag{3}
\]

Every multiplier is holomorphic on the upper half-plane and has cusp pole at most one. Thus (3) is membership in the actual ideal \(I_{\mathrm{odd}}(V)\) defined in the preceding note. A fixed rational rescaling of \(a\) only rescales all ten coefficients by its square.

## Exact trace reduction

The verification uses independent formal symbols \(f_r\), of weight \(2r\), standing for successive Serre derivatives \(\delta^r Z_V\). Let \(\Phi(v)\) be the universal one-point trace expression of a bracket vacuum state. It starts with

\[
\Phi(\mathbf1)=f_0,\qquad
\delta f_r=f_{r+1},\qquad
\delta x=-y/3,\qquad
\delta y=-x^2/2.
\tag{4}
\]

For a bracket-homogeneous state \(v\), the reduction rules are

\[
\Phi(L[-2]v)
=\delta\Phi(v)
+\sum_{m\geq2}\mathcal E_{2m}\Phi(L[2m-2]v),
\tag{5}
\]

and, for \(r\geq3\),

\[
\Phi(L[-r]v)
=(-1)^r\sum_{m\geq2}
\binom{2m-1}{r-2}\mathcal E_{2m}\Phi(L[2m-r]v).
\tag{6}
\]

Here \(\mathcal E_{2m}\) has the Dong–Mason normalization, with \(\mathcal E_2=-E_2/12\). Equation (5) is [Dong–Mason, equation (2.1)](https://arxiv.org/pdf/math/9803116v1). Equation (6) follows from their [quadratic recursion, equation (3.7)](https://arxiv.org/html/math/0201318), applied with first state \(L[-1]^{r-2}\widetilde\omega/(r-2)!\), whose zero mode is zero. The derivative-mode coefficient is \((-1)^r\binom{2m-1}{r-2}\). The only potentially surviving negative Virasoro mode is \(L[-1]\), whose trace vanishes; the \(E_2\) term therefore contributes nothing to (6).

The Virasoro relations reduce each positive mode on the right to PBW form. Each trace on the right of (5)–(6) has lower state weight, so this is a finite exact recursion. Genuine Eisenstein series are reconstructed as rational polynomials in \(x,y\); their required number of initial Fourier coefficients determines them uniquely at level one.

The bracket iterate identity used for products is

\[
\begin{aligned}
(L[-r]u)[t]v
={}&\sum_{j\geq0}\binom{r+j-2}{j}
L[-r-j]\,u[t+j]v\\
&+(-1)^r\sum_{j\geq0}\binom{r+j-2}{j}
u[t-r+1-j]\,L[j-1]v.
\end{aligned}
\tag{7}
\]

It is the ordinary VOA iterate identity in square-bracket coordinates. The program truncates the first sum when the inner mode action would have negative weight, and the second after the positive Virasoro mode exceeds the target weight. Both truncations retain every potentially nonzero term.

The checker verifies the polynomial identity

\[
\sum_iP_i(x,y)\Phi(p[1]w_{\lambda_i})
-(x^3-y^2)\delta\Phi(a[1]a)=0
\tag{8}
\]

coefficient by coefficient in the independent \(f_r,x,y\). Substitution \(f_r=\delta^rZ_V\) then proves (2). In particular, the verification uses neither \(Z_V=J\) nor any restriction on \(V_1\).

Run the complete certificate check with

    uv run --with sympy python research/lin-pei-divisibility/work/virasoro_derivative_check.py

The PBW and trace engine is in [the separate exploratory script](virasoro_contraction_probe.py). Its signs and normalization were additionally checked against the previously established weight-nine Moonshine formula: specializing its universal trace operator to \(Z_V=J\) gives exactly

\[
-\frac{5766336}{85085}E_4\Delta
(j^2-1704j+350304),
\]

in the raw commutator normalization of the earlier construction. This independent example is a check on the recursion; equation (8), rather than that specialization, is the certificate for the theorem.

## Why localization matters

The initial complete search at weight \(26\) allowed every odd vacuum contraction and holomorphic modular multipliers. Quotienting odd states by the trace-invisible image of \(L[-1]\) leaves no state below weight nine, so only odd pairs with weights at least nine and sum at most twenty-eight can occur. In the twenty-one-dimensional space of formal trace monomials of weight \(26\), this search has rank fourteen, while adjoining \(\delta\Phi(a[1]a)\) raises the rank to fifteen.

This is a computational obstruction to that restricted universal differential-operator identity. It is not a nonmembership result for a fixed character, and does not exclude weakly holomorphic multipliers. Equation (2) explicitly removes the obstruction after one multiplication by \(\Delta\).

The certificate was found by solving on the charts \(x\neq0\) and \(y\neq0\). Homogeneous local solutions \(B_i^{(x)}\) and \(B_i^{(y)}\) need only denominators \(x^2\) and \(y^2\), respectively. The combination

\[
B_i=\frac{x^3B_i^{(x)}-y^2B_i^{(y)}}{x^3-y^2}
\tag{9}
\]

has a polynomial numerator and gives (3). The fixed coefficient file and direct check (8) make these search steps unnecessary for verification.

## Scope

The established statement is one actual derivative membership at charge \(24\), with rational multipliers and a controlled cusp pole. The certificate is stronger than an identity for one chosen character, because the formal Serre jets were kept independent. It is weaker than the required universal closure theorem: no iteration of (3) is justified until derivatives of the ten new contractions are themselves controlled.

The same distinction applies to central charge. The PBW recurrence includes the central term, and every coefficient in this certificate was checked at \(c=24\). Applying these coefficients unchanged at \(c=48\), or at general \(24n\), is not justified. Finally, rational modular coefficients do not establish the finite-grade arithmetic condition in the mixed-moment criterion.

## Review

A focused independent review first audited the PBW action, iterate identity, finite mode bounds, trace recursion, Eisenstein normalization, and completeness of the restricted holomorphic search. It then independently ran the exact certificate checker: all ten contractions were recomputed, every formal-jet residual vanished, and the homogeneous weight and pole assertions passed. The reviewer also checked the actual-state interpretation, character-independent substitution, absence of any \(V_1=0\) or full-unitarity assumption, and the stated one-derivative, charge-\(24\), and arithmetic limitations. No correction was required.
