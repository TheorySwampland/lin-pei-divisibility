# A higher integral projective overlap

Fourteenth-batch exploration, 2026-10-28. This record constructs new finite higher coefficients of the integral binary overlap from [binary-lifted-overlap.md](binary-lifted-overlap.md). The previously established characteristic-two quaternion criterion and integral Hensel normalization are inputs. The new parameter, projective and Hodge jets are computed through normal degree six, and the finite fourth-power and central-map identities pass. New derivations await independent review; no scalar VOA evaluator or selected cap cancellation is inferred.

The requested output is the actual projective map, moved parameters, and Hodge multiplier through normal degree six, at finite dyadic precision, with enough elliptic degree to retain \(b^4s^4\) and \(b^3s^6\). The first elliptic parameter remains a variable throughout. No unchanged CM slice or naive lift of the rank-sixty-four residue ring is used.

## The finite ring

The coefficient ring is
\[
\mathcal O=W(\mathbb F_4),\qquad
\mathscr B=\mathcal O[[a,b,s]],\qquad
\mathcal A=\mathscr B/(8,\mathfrak m^{12},s^7),
\quad \mathfrak m=(2,a,b,s).
\]
The lifted groupoid preserves this ideal. In particular the two selected monomials have total degrees eight and nine, respectively, and are retained. The coefficient precision on a monomial of degree \(d\) is \(2^{\min(3,12-d)}\); so both selected monomials retain full precision modulo eight. This records the maximal-ideal quotient rather than replacing it by a nonstable coordinate-degree truncation.

## The exact calculation

The calculation solves the actual four elliptic boundary equations and the seven weighted projective equations, retaining \(H+2Q\), \(E=H_0+2Q_0\), and \(J=A-BC\). It outputs the two projective numerator coefficients, denominator coefficient, all four \(Q_i\), the three moved parameters, the smoothing unit \(T=s'/s\), and
\[
M=T^{-1}J^3E^{-2}.
\]
The branch is the order-four residue automorphism with \(r=1\) and \(y\)-shift \(\bar\zeta\), where \(\zeta^2+\zeta+1=0\). The other order-four branches are obtained by the original integral order-three conjugation. The first elliptic parameter \(a\) is retained throughout the solve and every composition.

The reproduction artifacts are [binary-higher-projective-jet.py](binary-higher-projective-jet.py) and [binary-higher-projective-jet.json](binary-higher-projective-jet.json). The command actually executed, from the repository root, is

    uv run python research/lin-pei-divisibility-3/work/binary-higher-projective-jet.py

The saved script uses only the Python standard library. Arithmetic is exact in \((\mathbb Z/8)[\zeta]/(\zeta^2+\zeta+1)\). It first solves formal coefficient equations in an ordinary degree-truncated computation workspace, then projects to the actual stable maximal-ideal quotient. The workspace is not declared to be a geometric carrier.

The JSON contains every nonzero coefficient of
\[
A,B,C,E,Q_0,Q_1,Q_2,Q_3,\ a',b',s',T,M,M^{12},
\]
together with the four elliptic boundary series. It also contains the complete finite projective map and these same parameter/frame quantities for the central involution obtained by composing the generator with itself. A coefficient record specifies its exponents in \(a,b,s,\zeta\), its value, and its actual modulus. An omitted coefficient is zero at the stated finite precision; this does not assert that the full formal coefficient vanishes.

The executed checks are:

* The four original elliptic boundary equations.
* All seven normalized projective coefficient equations, including their required lower normal divisibilities.
* The fourth-power parameter identity, Hodge cocycle, and smoothing-unit cocycle.
* The directly composed central projective curve identity, its target cubic coefficient identity, and its projective Hodge multiplier.

All passed. These checks concern the new finite geometric extraction. They do not independently verify a physical-current comparison or revisit the settled residue-field theorem.

## The selected higher coefficients

The following table is evaluated only on the **source** chart \(a=0\). The moved target \(a'\) is retained, and in particular its constant value is \(6\pmod8\). Both displayed monomials have full precision modulo eight in \(\mathcal A\).

| Quantity | \([b^4s^4]\) | \([b^3s^6]\) |
| --- | --- | --- |
| \(A\) | \(2+2\zeta\) | \(4+7\zeta\) |
| \(B\) | \(5+5\zeta\) | \(0\) |
| \(C\) | \(0\) | \(5+6\zeta\) |
| \(E\) | \(2\zeta\) | \(7+5\zeta\) |
| \(Q_0\) | \(2+\zeta\) | \(3+2\zeta\) |
| \(Q_1\) | \(7\) | \(4+5\zeta\) |
| \(Q_2\) | \(0\) | \(2+4\zeta\) |
| \(Q_3\) | \(0\) | \(0\) |
| \(a'\) | \(2+4\zeta\) | \(7+4\zeta\) |
| \(b'\) | \(0\) | \(0\) |
| \(T\) | \(3+6\zeta\) | \(6+2\zeta\) |
| \(M\) | \(6\) | \(2\) |
| \(M^{12}\) | \(2\) | \(4\) |

This is a coefficient display from the full moving-base data, not a further quotient asserting that \(a=0\) is preserved.

For additional context, the source \(a=0\) expansions below display all terms of ordinary \(b,s\) total degree at most nine through \(s^6\), uniformly modulo eight. The remaining finite coefficients, including terms involving \(a\), are in the JSON.
\[
\begin{aligned}
a'={}&6+4bs+4b^2s^2+4b^3s^3\\
&+\bigl((6+4\zeta)b+(2+4\zeta)b^4\bigr)s^4\\
&+\bigl(5+(7+4\zeta)b^3\bigr)s^6,\\[1mm]
b'={}&b+(6+4\zeta)b^2s+(3+b^3)s^2\\
&+\bigl((4+4\zeta)b+(2+6\zeta)b^4\bigr)s^3\\
&+\bigl((5+6\zeta)b^2+(2+6\zeta)b^5\bigr)s^4\\
&+(7+6b^3)s^5+(2+6\zeta)b\,s^6.
\end{aligned}
\tag{1}
\]
The nonzero \(a'\) terms are part of every subsequent evaluation. In particular the \(a'\)-coefficient \(7+4\zeta\) in the selected sixth normal term cannot be replaced by its residue-field value.

The smoothing and Hodge units on the same source display are
\[
\begin{aligned}
T={}&5+2\zeta+3bs+(5+2\zeta)b^2s^2\\
&+\bigl(7+\zeta+(2+\zeta)b^3\bigr)s^3\\
&+\bigl(b+(3+6\zeta)b^4\bigr)s^4
+(6+3\zeta)b^2s^5\\
&+\bigl(2+2\zeta+(6+2\zeta)b^3\bigr)s^6,\\[1mm]
M={}&1+2\zeta+4bs+(1+2\zeta)b^2s^2\\
&+(2\zeta+6\zeta b^3)s^3
+\bigl((1+6\zeta)b+6b^4\bigr)s^4\\
&+4\zeta b^2s^5+(7+3\zeta+2b^3)s^6.
\end{aligned}
\tag{2}
\]
They are the literal units in the projective and node formulas of the preceding note, including all old/new \(T\)-factors.

The twelfth Hodge power is particularly short:
\[
\boxed{
M^{12}
=1+4b^2s^2+(4b+2b^4)s^4
+(4+4\zeta+4b^3)s^6
}
\tag{3}
\]
in this displayed range modulo eight. All products of its nonconstant terms that could contribute through normal degree six are zero modulo eight. Thus the corresponding weight-\(12n\) selected frame contacts are
\[
\boxed{
[b^4s^4]M^{12n}=2n,\qquad
[b^3s^6]M^{12n}=4n
\pmod8
}
\tag{4}
\]
on the source \(a=0\) chart. These are geometric frame contacts, not values of an isolated physical cap.

## The composed central jet

The script composes actual projective maps, not only their parameter substitutions. If the second map's coefficients are evaluated at the first moved parameter, put
\[
d_0=1+C_1B_2.
\]
Then
\[
A_{\rm c}=(A_1A_2+B_1C_2)/d_0,\quad
B_{\rm c}=(A_1B_2+B_1)/d_0,\quad
C_{\rm c}=(C_1A_2+C_2)/d_0,
\]
\[
E_{\rm c}=E_1E_2/d_0^3,\qquad
Q_{\rm c}(x)=
\frac{E_1Q_2(x)+
\sum_{i=0}^3Q_{1,i}(A_2x+B_2)^i(C_2x+1)^{3-i}}
{d_0^3}.
\tag{5}
\]
Here the numerical subscripts label the two maps, not series coefficients. This normalization retains the entire \(y\)-shift. Its direct curve and target-coefficient identities were checked in \(\mathcal A\).

On the source \(a=0\), the parameter and Hodge entries relevant to the cubic scalar comparison are
\[
[s^2]a'_{\rm c}=0\pmod8,\qquad
[s^3]b'_{\rm c}=4b+6b^4\pmod8,
\]
\[
[s^3]M_{\rm c}^{12}=0\pmod8.
\tag{6}
\]
Each assertion here has the elliptic degree range available in the finite ring; in particular all coefficients through \(b^6\) used below have full precision modulo eight. The source \(a=0\) central Hodge power is
\[
M_{\rm c}^{12}=1+4s^6
\tag{7}
\]
through total degree nine in the same display convention. The full central coefficients, including the moved \(a\)-variable, remain in the artifact.

## A bounded cubic scalar consequence

The achieved exact first normal central calculation gives, at \(a=0\),
\[
a'_{\rm c}=O(s^2),\quad b'_{\rm c}=b+O(s^2),\quad
s'_{\rm c}=-s+O(s^3),\quad
F_1(0,b)=0.
\]
It also gives an integral formula for \(F_1(a,b)\) throughout the original chart. These are inputs from [binary-lifted-overlap.md](binary-lifted-overlap.md#the-central-first-normal-coefficient).

Let
\[
\alpha_2=[s^2]a'_{\rm c}(0,b,s),\quad
\beta_3=[s^3]b'_{\rm c}(0,b,s),\quad
\mu_3=[s^3]M_{\rm c}^{12n}(0,b,s).
\]
For the actual characteristic-zero vacuum scalar, write
\[
F(a,b,s)=F_0(a,b)+sF_1(a,b)+s^2F_2(a,b)+s^3F_3(a,b)+\cdots.
\]
The original boundary satisfies \(\partial_aF_0(0,b)=0\), since both \(c_4(E_a)^3\) and \(\Delta(E_a)-\Delta(E_0)\) start in degree three in \(a\). Expanding the actual central equivariance identity through normal degree three therefore gives the complete relation
\[
\boxed{
2F_3(0,b)
=\beta_3\,\partial_bF_0(0,b)
-\alpha_2\,\partial_aF_1(0,b)
-\mu_3F_0(0,b).
}
\tag{8}
\]
The moved-\(a\) correction is retained. There is no cubic \(F_2\) contribution: the exact first moved-modulus coefficients and the \(s^2\)-coefficient of \(s'_{\rm c}\) vanish at \(a=0\). The \(b\)-derivative of \(F_1(0,b)\) also vanishes because that whole function is zero. These are the specific reasons for the omissions, rather than an assumed oddness of a cap.

The right side of (8) is integral, independently of any possible denominator in \(F_2\). Applying the new finite coefficients (6), and using the known integral \(F_1\), gives
\[
\boxed{
2F_3(0,b)\equiv(4b+6b^4)\partial_bF_0(0,b)
\pmod{8,b^7}.
}
\tag{9}
\]
This congruence is first a statement about \(2F_3\); no reduction of a potentially fractional \(F_3\) was taken.

In the retained original elliptic frame,
\[
F_0(0,b)\equiv
a_n^2\left(1+5n b^3+\binom n2b^6\right)
\pmod{8,b^7}.
\tag{10}
\]
Indeed \(c_4(E_b)=b^4-24b\), so its third power contributes no term of degree at most six modulo eight; \(\Delta(E_b)=b^3-27\) and \((-27)^{2n}\equiv1\pmod8\). Hence every coefficient through \(b^6\) on the right side of (9) is divisible by two. Equation (8) then shows that the corresponding actual coefficients of \(F_3(0,b)\) are integral at two, and
\[
\boxed{
[b^3]F_3(0,b)\equiv2n a_n^2,\qquad
[b^6]F_3(0,b)\equiv n a_n^2
\pmod4.
}
\tag{11}
\]
These are bounded scalar vacuum coefficients. They are not assertions that \(F_3\) is zero, that the entire genus-two form is integral, or that a scalar evaluator exists on the full physical current source.

## The remaining physical comparison

The artifact supplies the actual integral projective and node-frame input for opposite-mark transport through normal degree six. Any physical comparison must use the moved \(a'\), the \(2Q_i\) terms, the projective denominator, and \(M^{12n}\) together. The finite ring is the stable maximal-ideal quotient, not the unchanged rank-sixty-four residue algebra.

The original two-input current and divided-cap construction remains a separate comparison. Equations (4) and (11) supply nonzero actual geometric contacts to retain in that comparison; they do not make the selected residue vanish.
