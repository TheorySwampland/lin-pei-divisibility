# D16 finite Fourier transform and root cusp parity

Author: Lacia, geometry/duality_scan. Date: 2026-10-06. This independently addresses [the D16 pair prospect](root-d16-pair-cusp-prospect-2026-10-06.md) after a complete read of [the entry](../ENTRY.md). The finite quadratic-space, shell, and Fourier calculations below are analytic proofs, not finite-shell extrapolations. No canonical or frozen proof is changed.

The proposed transforms of the root class set \(R\) and the half-integral singular set \(S\) are correct. The root transform divided by sixteen is integer valued. That fact, together with antipodal pairing on the actual lattice \(J\), proves

\[
\boxed{b_{R,4m-1}\equiv0\pmod2}
\tag{1}
\]

for every positive \(m\) for which the indicated finite embedding exists. In particular it applies throughout the prospect's allowed odd range \(m\ge3\). Thus the remaining combined parity is the \(S\)-coefficient alone. The final section records its exact opposite-cusp normalization and the additional factor still required.

## The lattice and its finite quadratic space

Use orthonormal coordinate vectors \(e_1,\ldots,e_{16}\), and put

\[
D=\{z\in\mathbb Z^{16}:\textstyle\sum_i z_i\in2\mathbb Z\},
\qquad
s=\tfrac12(1,\ldots,1),
\qquad U=D_{16}^{+}=D\cup(s+D).
\tag{2}
\]

The lattice \(D\) has determinant four, \([U:D]=2\), \(s^2=4\), and \((s,D)\subset\mathbb Z\). These facts make \(U\) even and unimodular. Consequently

\[
E=U/2U,\qquad
\mathfrak q(\bar y)=y^2/2\pmod2,\qquad
b(\bar x,\bar y)=(x,y)\pmod2
\tag{3}
\]

is a nondegenerate quadratic space of dimension sixteen over \(\mathbb F_2\). The definitions are invariant under adding \(2U\); nondegeneracy follows because a vector pairing evenly with all of \(U\) lies in \(2U^*=2U\).

Write \({\bf j}=(1,\ldots,1)\). Explicitly,

\[
2U=2D\cup({\bf j}+2D)
=\{z\in\mathbb Z^{16}:z_i\text{ all have the same parity},
\ \textstyle\sum_i z_i\equiv0\pmod4\}.
\tag{4}
\]

Thus changing a representative by \(2U\) preserves whether it is integral or half integral.

Here is a complete coordinate parametrization. Write

\[
y=\delta s+\epsilon+2z,
\qquad
\delta\in\{0,1\},\quad
\epsilon_i\in\{0,1\},\quad |\epsilon|\text{ even},
\qquad t=\sum_i z_i\pmod2.
\]

A class is determined by \(\delta\), the even parity vector \(\epsilon\) modulo \(\epsilon\sim\epsilon+{\bf j}\), and \(t\). There are \(2^{15}\) classes of each representative type. For equal parity vectors, equivalence is exactly equality of \(t\). For complementary parity vectors, subtracting \({\bf j}\) changes the half-coordinate sum by \(|\epsilon|\), which is even, so \(t\) again agrees. This proves the parametrization rather than merely counting its candidates.

Direct expansion of the norm gives

\[
\mathfrak q(y)=
\begin{cases}
|\epsilon|/2\pmod2,&\delta=0,\\
t,&\delta=1.
\end{cases}
\tag{5}
\]

The first formula is unchanged by complementing \(\epsilon\), since the length is sixteen. Put

\[
v=[2e_1]\ne0.
\]

Then \(\mathfrak q(v)=0\), and

\[
\boxed{b(v,\bar y)=2y_1\pmod2=\delta.}
\tag{6}
\]

In particular, the representative-type distinction is intrinsic. Adding \(v\) interchanges the two quadratic values on the half-integral half of \(E\).

The Gauss sum can be computed without a lattice inventory. The half-integral classes cancel in pairs under addition of \(v\). In the integral classes, the two choices of \(t\) cancel the two-to-one complement identification, so

\[
\sum_{a\in E}(-1)^{\mathfrak q(a)}
=\sum_{\substack{\epsilon\in\mathbb F_2^{16}\\|\epsilon|\text{ even}}}
(-1)^{|\epsilon|/2}
=\operatorname{Re}(1+i)^{16}
=256.
\tag{7}
\]

Thus \(E\) is of plus type. It has \(32896\) singular classes including zero and \(32640\) anisotropic classes. Exactly \(16384\) half-integral classes are singular.

## Root and norm-four class

All norm-two vectors of \(U\) are the \(480\) roots
\(\pm e_i\pm e_j\), \(i<j\); a half-integral vector has norm at least four. Two roots have the same class modulo \(2U\) exactly when they are equal or opposite. Indeed their difference divided by two cannot have all sixteen coordinates half integral, since its support has size at most four. If it is integral, their two-coordinate supports agree, and the condition that its coordinate sum be even identifies the simultaneous sign reversal only. Hence

\[
|R|=240,\qquad
j_1(a)=2\mathbf1_R(a),
\tag{8}
\]

where \(j_r(a)\) counts norm \(2r\) vectors in the full coset \(a+2U\).

There are exactly three shapes of norm-four vectors.

* The \(32\) vectors \(\pm2e_i\) all lie in the one class \(v\). Differences divided by two are in \(D\), and \(e_1\notin U\) shows that this class is nonzero.
* An integral vector with four entries \(\pm1\) and all other entries zero has a four-coordinate support. For each support, its sixteen sign choices split into two classes according to the parity of the number of negative signs. Each class has eight vectors. Different four-coordinate supports cannot be equivalent: a half-integral half-difference would require all sixteen coordinates to differ oddly. Thus there are \(2\binom{16}{4}=3640\) such classes, each with \(j_2=8\).
* A half-integral vector has norm four exactly when every coordinate is \(\pm1/2\), with an even number of negative signs. There are \(2^{15}\) such vectors. Two are congruent modulo \(2U\) exactly when equal or opposite: otherwise their half-difference has both zero and half-integral coordinates. They therefore give \(16384\) classes, each with \(j_2=2\).

The last collection consists of singular classes with \(b(v,a)=1\). Its count is the count already proved after (7), so intrinsically

\[
\boxed{S=\{a\in E:\mathfrak q(a)=0,\ b(v,a)=1\}.}
\tag{9}
\]

The zero class has no norm-four vector, since a vector \(2u\) of norm four would require \(u^2=1\) in the even lattice \(U\). All remaining nonzero singular classes have \(j_2=0\). There are \(12870\) of them; in (5) they are the integral parity classes of weight eight.

These cases are exhaustive because an integer vector of norm four has either one coordinate of absolute value two or four of absolute value one, and every half-integral coordinate has absolute value at least \(1/2\).

## Fourier transform of the root set

Use the unnormalized finite Fourier transform

\[
\widehat{\mathbf1_X}(y)
=\sum_{a\in X}(-1)^{b(a,y)}
\qquad(X\subset E).
\tag{10}
\]

Each root class contains exactly two opposite roots, whose characters agree. Therefore

\[
\widehat{\mathbf1_R}(y)
=\frac12\sum_{\alpha\text{ a root of }D_{16}}
(-1)^{(\alpha,y)}.
\tag{11}
\]

This factor \(1/2\) is essential: the transform at zero is \(240\), not \(480\).

For an integral representative, put \(\varepsilon_i=(-1)^{y_i}\). The four roots on each coordinate pair have the same sign \(\varepsilon_i\varepsilon_j\). Hence

\[
\boxed{
\widehat{\mathbf1_R}(y)
=
\left(\sum_{i=1}^{16}(-1)^{y_i}\right)^2-16
\quad(y\text{ integral}).
}
\tag{12}
\]

For a half-integral representative, the signs of \(e_i+e_j\) and \(e_i-e_j\) are opposite, since \(2y_j\) is odd. Each four-root sum vanishes, so

\[
\boxed{\widehat{\mathbf1_R}(y)=0
\quad(y\text{ half integral}).}
\tag{13}
\]

These coordinate formulas are independent of the representative. By (4), adding \(2U\) either changes all integral coordinates by even numbers or changes them all by odd numbers. Thus it either leaves all \(\varepsilon_i\) fixed or reverses all their signs, preserving (12). It never changes integral type into half-integral type. Intrinsically, the same invariance follows from
\((\alpha,2u)\in2\mathbb Z\).

If \(w\) is the even number of odd coordinates of an integral representative, the value is \((16-2w)^2-16\), unchanged under \(w\leftrightarrow16-w\). The complete list, including the norm-four relation, is:

| Class type | Number of classes | \(\widehat{\mathbf1_R}\) | \(j_1\) | \(j_2\) |
| --- | ---: | ---: | ---: | ---: |
| Zero | \(1\) | \(240\) | \(0\) | \(0\) |
| \(v\) | \(1\) | \(240\) | \(0\) | \(32\) |
| Integral \(w=2\) or \(14\) | \(240\) | \(128\) | \(2\) | \(0\) |
| Integral \(w=4\) or \(12\) | \(3640\) | \(48\) | \(0\) | \(8\) |
| Integral \(w=6\) or \(10\) | \(16016\) | \(0\) | \(0\) | \(0\) |
| Integral \(w=8\) | \(12870\) | \(-16\) | \(0\) | \(0\) |
| Half integral, \(\mathfrak q=0\) | \(16384\) | \(0\) | \(0\) | \(2\) |
| Half integral, \(\mathfrak q=1\) | \(16384\) | \(0\) | \(0\) | \(0\) |

In particular,

\[
\boxed{
\widehat{\mathbf1_R}(y)=
\begin{cases}
64j_1(y),&\mathfrak q(y)=1,\\
8j_2(y)-16+256\delta_{y,0},&\mathfrak q(y)=0.
\end{cases}
}
\tag{14}
\]

The half-integral singular classes fit the second line because \(j_2=2\). Thus (14) includes them and is not merely a formula on the integral classes. Equations (12)–(13), or the table, prove the pointwise divisibility

\[
\widehat{\mathbf1_R}(y)\in16\mathbb Z
\qquad(y\in E).
\tag{15}
\]

There is also the exact pointwise parity consequence

\[
\frac{\widehat{\mathbf1_R}(y)}{16}
\equiv
\mathbf1_{\{\mathfrak q(y)=0,\ b(v,y)=0\}}
\pmod2.
\tag{15a}
\]

For an integer representative, its left side is
\((4-w/2)^2-1\equiv1+\mathfrak q(y)\pmod2\); for a half-integral representative it is zero.

## Fourier transform of the singular half

The indicator in (9) is

\[
\mathbf1_S(a)=\tfrac14
\bigl(1+(-1)^{\mathfrak q(a)}\bigr)
\bigl(1-(-1)^{b(v,a)}\bigr).
\]

The shifted Gauss sum is

\[
\sum_{a\in E}(-1)^{\mathfrak q(a)+b(a,y)}
=256(-1)^{\mathfrak q(y)},
\]

by substituting \(a\mapsto a+y\) in (7). Since
\(\mathfrak q(y+v)=\mathfrak q(y)+b(v,y)\), expansion of the indicator gives the exact formula

\[
\boxed{
\widehat{\mathbf1_S}(y)
=16384(\delta_{y,0}-\delta_{y,v})
+128(-1)^{\mathfrak q(y)}
\mathbf1_{\{b(v,y)=1\}}.
}
\tag{16}
\]

All terms are intrinsic in the finite quadratic space. In coordinates, the normalized transform is \(128\) at zero, \(-128\) at \(v\), \(+1\) on \(S\), \(-1\) on the half-integral anisotropic classes, and zero on every other class:

\[
f_S:=\widehat{\mathbf1_S}/128.
\tag{17}
\]

No representative choice enters this description.

In particular,

\[
f_S(y)\equiv\mathbf1_{\{b(v,y)=1\}}\pmod2.
\tag{17a}
\]

## Actual Poisson normalization

Now use the prospect's actual even unimodular lattice \(J\) of rank \(24m\), and its prescribed nondegenerate copy \(E_1\cong U/2U\) in \(J/2J\). The sets \(R,S\) are transported through that specified identification. For \(X=R,S\), let

\[
F_X(\tau)=
\sum_{a\in X}\vartheta_{J,a}(\tau),
\qquad
\beta_X=F_X/2.
\]

The label \(a\) means the full \(J/2J\) class with all other finite components zero, as in the exact dual graph. Antipodal pairing makes \(\beta_X\) integral. Its support is positive odd for \(X=R\) and positive even for \(X=S\).

Define the actual signed theta series

\[
T_X(\tau)=
\sum_{y\in J}
\widehat{\mathbf1_X}
\bigl(\operatorname{pr}_{E_1}\bar y\bigr)
q^{y^2/2}.
\]

Coset Poisson summation has factor \(2^{-24m}\), since the covolume of \(2J\) is \(2^{24m}\). The dual points are \(y/2\), \(y\in J\), explaining the argument \(\tau/4\). The weight-\(12m\) signature phase is \((-i)^{12m}=1\). Thus

\[
\boxed{
2^{24m+1}(\beta_X|_{12m}S)(\tau)
=T_X(\tau/4).
}
\tag{18}
\]

The extra factor two comes from the definition \(\beta_X=F_X/2\).

For the root set, put \(f_R=\widehat{\mathbf1_R}/16\). Equations (15) and (18) give

\[
\mathcal R_R:=
2^{24m-3}(\beta_R|_{12m}S)
=T_R(\tau/4)/16.
\tag{19}
\]

Its constant is \(240/16=15\). For every nonzero \(y\in J\), the vectors \(y,-y\) have equal norm and the same finite class. Because \(f_R\) is integer valued, their weighted contribution is even. With \(q'=e^{2\pi i\tau/4}\),

\[
\boxed{\mathcal R_R\in15+2q'\mathbb Z[[q']].}
\tag{20}
\]

No fourvolution is needed for this particular estimate. In particular it does not assume that an individual root-labelled coset is fourvolution-stable.

## Complete root cusp argument

Use the frozen forms

\[
B=\vartheta_2(2\tau)^4/16,\qquad
C=\vartheta_3(2\tau)^4-8B,\qquad
K_0=C^2-64B^2.
\]

The coset modularity and integral triangular basis in [the proved cusp note](../work/order-eight-even-rank-eight.md#integral-basis-at-the-cusp) apply to every integral weight-\(12m\) odd coset sum. Thus

\[
\begin{aligned}
\beta_R
&=\sum_{\substack{1\le j\le6m-1\\j\text{ odd}}}
b_{R,j}C^{6m-j}B^j\\
&=\sum_{a=0}^{3m-1}
c_{R,a}\,CB^{2a+1}K_0^{3m-1-a},
\end{aligned}
\tag{21}
\]

with integral coefficients and
\(c_{R,a}\equiv b_{R,2a+1}\pmod2\).
The second transition is unit triangular; every off-diagonal term contains a factor \(64\).

Write \(C'=C(\tau/4)\), \(B'=B(\tau/4)\). The exact transformations already proved there are

\[
C|_2S=-\frac{C'+24B'}8,\qquad
B|_2S=-\frac{C'-8B'}{64},\qquad
K_0|_4S=B'(C'+8B').
\tag{22}
\]

Put

\[
\mathcal U_R=(C'+24B')(C'-8B')^{6m-1},
\qquad
z=\frac{B'(C'+8B')}{(C'-8B')^2}.
\]

Substitution into (19), with \(k=3m-1-a\), gives

\[
\mathcal R_R
=\mathcal U_R\sum_{k=0}^{3m-1}d_{R,k}z^k,
\qquad
\boxed{d_{R,k}=2^{12(k-m)}c_{R,3m-1-k}.}
\tag{23}
\]

The exponent is exactly
\(24m-3-3-6(2a+1)=12(k-m)\).
The transformed signs multiply to positive.

The series \(\mathcal U_R\) and its inverse are integral, with
\(\mathcal U_R\equiv1\pmod8\), and
\(z=q'+O(q'^2)\) is integral and has leading coefficient one.
Therefore (20) implies

\[
\sum_kd_{R,k}z^k
\in15+2q'\mathbb Z[[q']].
\]

Although the \(d_{R,k}\) in (23) are initially rational, successive comparison of coefficients proves

\[
d_{R,0}=15,\qquad d_{R,k}\in2\mathbb Z\quad(k>0).
\tag{24}
\]

This is an integrality argument, not an assumed cusp-integrality condition. Taking the allowed positive index \(k=m\) yields

\[
d_{R,m}=c_{R,2m-1}\in2\mathbb Z.
\]

Equation (21) now proves (1). Every index is valid for all \(m\ge1\); the original D16 paired branch has odd \(m\ge3\).

## Exact remaining singular coefficient

The same normalization calculation for \(S\) gives

\[
\mathcal R_S:=
2^{24m-6}(\beta_S|_{12m}S)
=T_S(\tau/4)/128
\in128+2q'\mathbb Z[[q']].
\tag{25}
\]

Here the integer-valued weights are (17), and the positive-coefficient evenness again follows from antipodal pairing. The actual fourvolution can be used to group larger orbits, but the weights on its exchanged projections need not coincide.

The even basis has the form

\[
\beta_S=\sum_{a=1}^{3m}
c_{S,a}B^{2a}K_0^{3m-a},
\qquad
c_{S,a}\equiv b_{S,2a}\pmod2.
\]

The term \(a=0\) vanishes because \(\beta_S\) has zero constant coefficient. With
\(\mathcal U_S=(C'-8B')^{6m}\), the exact opposite-cusp expression is

\[
\mathcal R_S
=\mathcal U_S\sum_{k=0}^{3m-1}d_{S,k}z^k,
\qquad
d_{S,k}=2^{12(k-m)-6}c_{S,3m-k}.
\tag{26}
\]

At the critical index,

\[
\boxed{
d_{S,m+1}=64c_{S,2m-1},
\qquad
c_{S,2m-1}\equiv b_{S,4m-2}\pmod2.
}
\tag{27}
\]

Thus the required singular parity is equivalent to divisibility of this particular cusp coefficient by \(128\), not merely by \(2\) or \(4\). The direct integer Fourier weights and antipodal estimate in (25) do not furnish that extra factor. This is the exact boundary of the present argument, not an actual-lattice or VOA counterexample.

Since the root parity (1) is proved, the prospect's target
\(b_{R,4m-1}+b_{S,4m-2}\equiv0\pmod2\)
reduces to the singular term in (27). Additional relations from the actual lattice or coupling may still establish it. The combined cusp series is being analyzed separately; no failure or success of that remaining implication is asserted here.

## Review

The finite quadratic-space, shell, and transform proof was derived independently of the prospect's candidate formulas. The complete frozen cusp-basis proof was read before reusing its established transformations. The author's complete saved-file read and hygiene check passed. The parent's complete read passed without correction. A separate [independent finite-space derivation and complete saved-file review](d16-finite-fourier-independent-review-2026-10-06.md#main-cusp-proof-review) also passed, including the actual Poisson factors, rational-to-integral cusp extraction, root parity, and precise remaining singular boundary. Its finite derivation received a separate [whole-file audit](duality-d16-finite-independent-audit-2026-10-06.md). This bounded record is frozen after both review gates. No numerical shell test is used as a substitute for a universal statement.
