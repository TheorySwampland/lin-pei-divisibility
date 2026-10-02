# Charge-32 genus-two integrality

Status: an independently reviewed Fourier-integrality theorem for the normalized genus-two form of every strongly rational holomorphic complex VOA of charge 32 with zero weight-one space. The Barnes–Wall orbifold supplies an actual example. Its tensor cube enlarges the actual class in [genus-two arithmetic](genus-two-arithmetic.md), but does not enlarge the established coverage of the Lin–Pei conjecture.

## Theorem

Let \(U\) be a strongly rational holomorphic complex VOA with \(c=32\) and \(U_1=0\). Let \(F_U\) denote its normalized genus-two Siegel modular form, of weight 16, with constant Fourier coefficient 1. In the primitive Igusa normalization,
\[
\boxed{
F_U=X_4^4-992X_4Y_{12}+61504X_4X_{12}+246016X_{16}.
}
\tag{1}
\]
Every Siegel Fourier coefficient of \(F_U\) is therefore an integer, including at the primes 2 and 3. No unitarity or integral VOA form is assumed.

Existence of the normalized complex form, its Heisenberg normalization, and separating factorization follow from [Carpi–Codogni, Theorem 1.1, Section 7, and Proposition 7.6](https://arxiv.org/html/2605.26972v1), in the scope checked in the [geometry route](geometry-route.md#established-geometric-input). In Schottky coordinates this normalization reads
\[
Z_U^{(2)}=\widehat F_U\,\bigl(Z_{M(1)}^{(2)}\bigr)^{32},
\tag{2}
\]
where the hat denotes pullback by the period map and \(M(1)\) is one Heisenberg boson. The vacuum coefficient of each factor is 1.

## Primitive normalization

Write \(E_4=X_4\), \(E_6=X_6\), and
\[
\Psi_{12}=\frac{X_4^3-X_6^2}{1728},\qquad
Y_{12}=\Psi_{12}+144X_{12},\qquad
X_{16}=\frac{X_4X_{12}-X_6X_{10}}{12}.
\tag{3}
\]
All five forms \(X_4,X_6,X_{10},X_{12},X_{16}\), as well as \(Y_{12}\), have integral Fourier coefficients by [Igusa's theorem as stated in Kikuta, Section 2.4, equation (2.2) and Theorem 2.2](https://arxiv.org/pdf/1903.12036#page=6). In particular, the denominator in the definition of \(X_{16}\) does not mean that its Fourier coefficients are merely integral away from 2 and 3.

For comparison with the physics convention of Keller–Mathys–Zadeh (KMZ),
\[
\chi_{10}=-\frac14X_{10},\qquad
\chi_{12}=\frac1{12}X_{12},\qquad
\psi_{12}=\Psi_{12}.
\tag{4}
\]
The first equality follows by comparing [KMZ, equation (A.10)](https://arxiv.org/html/1705.05862#A1) with Kikuta's definition. For the second, use the one-dimensional weight-12 cusp space and the Witt images \(W(\chi_{12})=\Delta\otimes\Delta\), from [KMZ, equation (2.17)](https://arxiv.org/html/1705.05862#S2.SS3), and \(W(X_{12})=12\Delta\otimes\Delta\), from [Kikuta–Takemori, Section 4.3](https://arxiv.org/html/1508.01610#S4.SS3). This avoids relying on a comparison of printed weight-12 Eisenstein prefactors.

Equation (1) is equivalently
\[
F_U=E_4^4-992E_4\psi_{12}-730112E_4\chi_{12}
+\frac{246016}{3}E_6\chi_{10}.
\tag{5}
\]
This agrees with [KMZ, equation (4.23)](https://arxiv.org/html/1705.05862#S4.SS3.SSS4) at \(N_1=C_{111}=0\). The following proof identifies the actual normalized form using only bilinear sewing, so it does not extend a positivity argument beyond its hypotheses.

## Identification by sewing

Use lowercase \(e_4,e_6\) for elliptic Eisenstein series. The normalized genus-one form is
\[
f_U=\eta^{32}\operatorname{ch}_U=e_4^4-992e_4\Delta.
\tag{6}
\]
Indeed, \(M_{16}(\mathrm{SL}_2(\mathbb Z))\) has basis \(e_4^4,e_4\Delta\); its constant term is 1, and its coefficient of \(q\) is \(-32\), since \(U_1=0\).

The complex Siegel weight-16 space has basis
\[
X_4^4,\quad X_4Y_{12},\quad X_4X_{12},\quad X_6X_{10}.
\]
Its Witt kernel is the line \(\mathbb C X_6X_{10}\). From (3),
\[
\begin{aligned}
W(Y_{12})&=e_4^3\otimes\Delta+\Delta\otimes e_4^3,\\
W(X_{16})&=e_4\Delta\otimes e_4\Delta.
\end{aligned}
\]
Consequently the right side \(F_*\) of (1) has \(W(F_*)=f_U\otimes f_U\): the last two coefficients contribute
\[
12\cdot61504+246016=984064=992^2
\]
to \(e_4\Delta\otimes e_4\Delta\). Separating factorization implies
\[
F_U-F_*=\kappa X_6X_{10}
\tag{7}
\]
for some complex \(\kappa\).

It remains to determine this single coefficient. Put \(q_a=e^{2\pi i\Omega_{aa}}\), \(r=e^{2\pi i\Omega_{12}}\), and \(u=r+r^{-1}-2\). The initial Fourier coefficients needed below are

| Form | Coefficient of either \(q_a\) | Coefficient of \(q_1q_2\) |
| --- | --- | --- |
| \(X_4\) | \(240\) | \(240u^2+14400u+57600\) |
| \(X_6\) | \(-504\) | \(-504u^2+42336u+254016\) |
| \(X_{10}\) | \(0\) | \(u\) |
| \(X_{12}\) | \(0\) | \(u+12\) |

The Eisenstein coefficients follow from [KMZ, Appendix A.2, equation (A.8)](https://arxiv.org/html/1705.05862#A1.SS2). The cusp rows follow from the primitive coefficients \(a_{X_{10}}(1,1,1)=a_{X_{12}}(1,1,1)=1\), together with \(W(X_{10})=0\) and \(W(X_{12})=12\Delta\otimes\Delta\); cuspidality eliminates the rank-one terms. Substitution in (1) gives
\[
[q_a]F_*=-32,\qquad
[q_1q_2]F_*=1024+64u-32u^2.
\tag{8}
\]
In Schottky coordinates, now put \(u=x+x^{-1}-2\). The period map gives
\[
q_1=p_1(1+2up_2+\cdots),\quad
q_2=p_2(1+2up_1+\cdots),\quad r=x+O(p_1p_2),
\tag{9}
\]
where omitted terms do not affect the coefficient of \(p_1p_2\). This is [Gaberdiel–Keller–Volpato, Table 1](https://arxiv.org/html/1002.3371#A5). Thus
\[
[p_a]\widehat F_*=-32,\qquad
[p_1p_2]\widehat F_*=1024-64u-32u^2.
\tag{10}
\]

For \(r_0\) independent Heisenberg currents, Wick contraction gives
\[
[p_1p_2]\bigl(Z_{M(1)}^{(2)}\bigr)^{r_0}
=r_0^2+r_0\left((x-1)^2+\frac{(x-1)^2}{x^2}\right)
=r_0^2+r_0(u^2+2u).
\tag{11}
\]
There are \(r_0^2\) contractions pairing the two states within each handle and two cross contractions, each summed over \(r_0\) equal current labels. The coefficient of either \(p_a\) is \(r_0\). At \(r_0=32\), (10)–(11) and (2) give
\[
[p_1p_2]\left(\widehat F_*\bigl(Z_{M(1)}^{(2)}\bigr)^{32}\right)
=(1024-64u-32u^2)+(1024+64u+32u^2)-2\cdot32^2=0.
\]
The actual \([p_1p_2]Z_U^{(2)}\) is the inverse-Gram contraction over \(U_1\otimes U_1\), hence is zero. This bilinear sewing formula is [KMZ, equation (3.3)](https://arxiv.org/html/1705.05862#S3.SS1), before the choice of a Hermitian structure. On the other hand, the correction (7) changes that coefficient by \(\kappa u\), since \(X_6X_{10}\) begins with \(q_1q_2u\). Therefore \(\kappa=0\). This proves (1) for the full stated complex VOA class. ∎

## Actual example and scope

Let
\[
B=\widetilde V_{\mathrm{BW}_{32}}
=V_{\mathrm{BW}_{32}}^+\oplus V_{\mathrm{BW}_{32}}^{T,+}.
\]
[Shimakura, introduction and Sections 1.1 and 1.4](https://arxiv.org/html/1310.6832), records this holomorphic framed Barnes–Wall orbifold, its central charge 32, simplicity, CFT type, and \(B_1=0\). Framed VOAs are rational by [Dong–Griess–Höhn, Theorem 2.12](https://arxiv.org/html/q-alg/9707008); the paragraph following Proposition 2.16 there records their \(C_2\)-cofiniteness. The contragredient is isomorphic to \(B\) because \(B\) is the unique irreducible module. Thus \(B\) meets every strong-rationality hypothesis used above.

The actual charge-96 VOA \(V=B^{\otimes3}\) has normalized genus-two form \(F_B^3\), which is Fourier integral. It belongs to the [fixed charge-\(24n\) class](../input/problem.md), with \(n=4\), and lies outside the tensor closure of lattice VOAs and charge-24 VOAs considered in the preceding note. Indeed, \(V_1=0\) rules out every positive-rank lattice factor. Moreover, (6) gives
\[
\dim B_2=139504,\qquad \dim V_2=418512.
\]
Any tensor product of four charge-24 VOAs with zero weight-one space instead has weight-two dimension \(4\cdot196884=787536\), because each character is \(j-744\). Therefore it cannot be isomorphic to \(V\).

The character already yields
\[
\operatorname{ch}_V=j(j-992)^3,
\]
whose character polynomial has zero value at \(j=0\). The existing constant-term argument already proves the target divisibility for this example. The new result here is integrality of its **actual normalized genus-two form**, and of that form for every \(c=32\), \(U_1=0\) VOA. It does not establish a universal Fourier-integrality theorem or remove the odd-\(n\) factor-of-two gap.

## Review

Independent whole-note review passed the primitive normalization (4), the integral expression (1), the Witt-kernel reduction, the low sewing coefficient, the absence of a unitarity assumption, and the Barnes–Wall VOA hypotheses and tensor-cube scope. Separate exact rational calculations checked the Fourier table substitution, period correction, Wick cancellation, coefficient conversion, and genus-one dimensions. Local links and whitespace checks passed.
