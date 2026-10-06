# D16 pair contraction and cusp conversion

Author: Lacia, `geometry/nodal_gluing`. Date: 2026-10-06. This independently treats the actual momentum contraction and critical-to-opposite-cusp conversion in the [D16 pair prospect](root-d16-pair-cusp-prospect-2026-10-06.md), under the complete [entry](../ENTRY.md). The frozen residue and exceptional-factor proofs are not changed or rerun.

## Result and actual scope

Retain all hypotheses of the [ordinary even residue](../work/order-eight-even-fourth-residue.md), and assume the additional global isometry

\[
(P_F,\sigma)\cong(U\perp U,\mathrm{swap}),
\qquad U=D_{16}^{+}.
\]

Then $r=16$, $n=m+4$, and the actual range is every positive odd $m\geq3$. The lattice $J$ is even unimodular of rank $24m$, has an actual isometry $\iota^2=-1$, and has the equivariant finite orthogonal decomposition

\[
J/2J=H\perp E_1\perp E_2,
\qquad E_i\cong U/2U,
\]

with $\bar\iota$ exchanging the two displayed sixteen-spaces. The exact original dual graph, not an independently chosen discriminant extension, is used throughout.

Let $R\subset U/2U$ be the 240 root classes, and let

\[
v=[2e_1],\qquad
S=\{a:q(a)=0,\ b(v,a)=1\}.
\]

Embed each label set in $E_1$ with its other two components zero, and put

\[
F_X(\tau)=\sum_{a\in X}\vartheta_{J,f(a,0)}(\tau),
\qquad \beta_X=F_X/2,
\qquad X=R,S.
\tag{1}
\]

The candidate contraction is correct:

\[
\boxed{
\Theta_{Q^*}-\Theta_J
\equiv4\mathcal A(\tau/4)F_R(\tau/4)
+4B(\tau/4)^2F_S(\tau/4)\pmod{16}.
}
\tag{2}
\]

Its critical parity is exactly

\[
\frac{\mathcal D}{8}
\equiv b_{R,4m-1}+b_{S,4m-2}\pmod2.
\tag{3}
\]

The root coefficient $b_{R,4m-1}$ is even. Below, the remaining singular coefficient is converted to the exact condition

\[
\boxed{[z^{m+1}]G_S(z)\equiv0\pmod{128},}
\tag{4}
\]

where that integer coefficient is already known to lie in $64\mathbb Z$, and $G_S$ is the normalized actual signed theta series defined in (19). No proof of the additional factor two in (4) is claimed. The conversion is valid for all algebraic indices $m\geq1$, hence throughout the actual odd range $m\geq3$.

## Exact momentum set and coset input

The frozen ordinary-residue proof establishes that the fourth-twisted shift lies in $Q^*$, so its translated momentum set equals $Q^*$ itself. This is the reason an unshifted graph may be used here; no arbitrary affine shift is discarded. With $P=U\perp U$, that exact graph is

\[
Q^*=\{(x/2,y/2):x\in P,\ y\in J,\ \bar y=f(\bar x)\}.
\]

Consequently

\[
\Theta_{Q^*}(\tau)
=\sum_{a,b\in U/2U}
\theta_a(\tau/4)\theta_b(\tau/4)
\vartheta_{J,f(a,b)}(\tau/4).
\tag{5}
\]

The label in (5) specifies the **whole** class in $J/2J$: its $H$ component is zero. There is no additional sum over $H$. The arguments $\tau/4$ arise from dividing the actual vectors by two.

The independently proved [full D16 coset calculation](2026-10-06-triangle-d16-full-coset-proof.md) gives $\theta_0(\tau/4)=E_4(\tau)^2$ and

\[
\theta_a\equiv
\begin{cases}
2CB,&a\in R,\\
2B^2,&a\in S,\\
8B^2,&a\text{ an integer four-support norm-four class},\\
0,&\text{every other nonzero class}
\end{cases}
\pmod{16}.
\tag{6}
\]

These are reductions of full modular identities, not finite shell fits. Every nonzero coset theta series has even integer coefficients independently of (6): $x\mapsto-x$ preserves a class modulo $2U$ and has no fixed vector in a nonzero class. Also $C\equiv1\pmod8$, hence $C^2\equiv1\pmod{16}$, as used in (6).

## Weighted four-orbit contraction

For the zero-zero label, (5) gives exactly

\[
E_4(\tau)^4\Theta_J(\tau)
\equiv\Theta_J(\tau)\pmod{16}.
\]

Consider all terms with $a,b\ne0$. For each actual $y\in J$ in such a class, give it the formal theta weight $\theta_a\theta_b$. That weight belongs to $4\mathbb Z[[q]]$. Under $\iota$, the two labels are exchanged, so the product weight is unchanged. The norm of $y$ is also unchanged. The set contains no zero vector, and every nonzero vector has a free four-element orbit

\[
\{y,\iota y,-y,-\iota y\}.
\]

Thus each weighted orbit contributes a multiple of $4\cdot4=16$. This also covers $a=b$: a label can be fixed while its nonzero momenta still form free four-orbits. No individual coset is assumed invariant when its labels differ.

The one-nonzero-label families are paired by $\iota$. The two root families therefore contribute $4\mathcal A(\tau/4)E_4(\tau)^2F_R(\tau/4)$ modulo sixteen; the two $S$ families contribute $4B(\tau/4)^2E_4(\tau)^2F_S(\tau/4)$. A paired integer four-support family has the scalar factor $2\cdot8=16$ and vanishes. All other single classes vanish by (6). Finally $E_4^2\equiv1\pmod{16}$ removes the common zero-class factor and proves (2).

All congruences are coefficientwise in the common integral fractional-power ring. The weighted orbit argument treats the theta factors as series constant along the orbit, so it does not require an extra isometry of individual cosets of $U$.

## Critical parity with both supports

Antipodal pairing makes both series $\beta_X$ integral. The root classes are anisotropic, so $\beta_R$ has only positive odd exponents. The set $S$ is nonzero singular, so $\beta_S$ has only positive even exponents. Both are weight-$12m$ forms on $\Gamma_0(4)$, with integral triangular expansions

\[
\begin{aligned}
\beta_R&=\sum_{\substack{1\leq j\leq6m-1\\j\text{ odd}}}
b_{R,j}C^{6m-j}B^j,\\
\beta_S&=\sum_{\substack{2\leq j\leq6m\\j\text{ even}}}
b_{S,j}C^{6m-j}B^j.
\end{aligned}
\tag{7}
\]

The absence of the $j=0$ term in the second line uses the zero constant coefficient. It must not be replaced by the odd support of the first line.

Multiplying (2) by $\eta^{-24m}$ and taking the constant coefficient shows $\mathcal D\in8\mathbb Z$. The substitution $\tau\mapsto4\tau$ preserves the constant coefficient and gives

\[
\frac{\mathcal D}{8}
\equiv\operatorname{CT}\left[
\Delta(4\tau)^{-m}(CB\,\beta_R+B^2\beta_S)
\right]\pmod2.
\tag{8}
\]

In particular the oscillator factor here is $\Delta(4\tau)^{-m}$, not $\Delta(\tau)^{-m}$. The frozen congruences $C\equiv1$, $B\equiv\Delta$, and $\Delta(4\tau)\equiv\Delta(\tau)^4$ modulo two turn the two summands into powers $\Delta^{j+1-4m}$ and $\Delta^{j+2-4m}$, respectively. Positive powers have zero constant coefficient, while for $t>0$ the exact identity

\[
\operatorname{CT}\Delta^{-t}
=24\sum_{u=1}^{t}\sigma_1(u)
[q^{t-u}]\prod_{r\geq1}(1-q^r)^{-24t}
\in24\mathbb Z
\]

eliminates negative powers modulo two. Only exponent zero remains, proving (3). Both indicated indices lie in (7) for every $m\geq1$.

## Finite Fourier normalization

For a function $g$ on $E_1$, define its actual signed lattice theta series by

\[
T_g(t)=\sum_{y\in J}
g(\operatorname{pr}_{E_1}\bar y)e^{2\pi it\,y^2/2}.
\]

Here the opposite-cusp sum runs over **all** $J$, including all $H$ and $E_2$ components. They are not restricted to zero after Fourier transformation.

Write $\widehat X(y)=\sum_{a\in X}(-1)^{b(a,y)}$. For a representative $y\in U$, the exact root transform is

\[
\widehat R(y)=
\begin{cases}
(\sum_{i=1}^{16}(-1)^{y_i})^2-16,&y\in D_{16},\\
0,&y\text{ half-integral}.
\end{cases}
\tag{9}
\]

Indeed it is half the character sum over the 480 roots. For integer $y$, grouping $\pm e_i\pm e_j$ gives the displayed square; for half-integral $y$, the corresponding cosine factors vanish. The number of odd integer coordinates is even, so the sum in (9) is divisible by four. Therefore

\[
f_R:=\widehat R/16\text{ is integer-valued},
\qquad f_R(0)=15.
\tag{10}
\]

For $S$, use its indicator $(1+(-1)^q)(1-(-1)^{b(v,\cdot)})/4$ and the plus-type Gauss sum $\sum_a(-1)^{q(a)+b(a,y)}=256(-1)^{q(y)}$. Since $q(v)=0$, this gives

\[
\begin{aligned}
\widehat S(y)
&=16384(\delta_{y,0}-\delta_{y,v})
+128(-1)^{q(y)}\mathbf1_{b(v,y)=1},\\
f_S:=\widehat S/128
&=128(\delta_{y,0}-\delta_{y,v})
+(-1)^{q(y)}\mathbf1_{b(v,y)=1},
\qquad f_S(0)=128.
\end{aligned}
\tag{11}
\]

Both transforms are intrinsic functions on $U/2U$. In (9), adding an even vector from $2U$ preserves the coordinate signs and adding an odd vector from $2U$ reverses them all; the square is unchanged. Integer and half-integral types are preserved.

Poisson summation for a coset of $2J$ has reciprocal covolume $2^{-24m}$ and dual $J/2$. The signature phase is $(-i)^{12m}=1$. Including the factor one half in $\beta_X$ yields

\[
(\beta_X|_{12m}S)(\tau)
=2^{-24m-1}T_{\widehat X}(\tau/4).
\tag{12}
\]

Thus the useful **different** normalizations are

\[
2^{24m-3}(\beta_R|S)=T_{f_R}(\tau/4),
\qquad
2^{24m-6}(\beta_S|S)=T_{f_S}(\tau/4).
\tag{13}
\]

## Integral cusp coordinate

Put $K_0=C^2-64B^2$. The appropriate integral bases for the two supports in (7) are

\[
\begin{aligned}
\beta_R&=\sum_{a=0}^{3m-1}
c_{R,a}\,CB^{2a+1}K_0^{3m-1-a},\\
\beta_S&=\sum_{a=1}^{3m}
c_{S,a}\,B^{2a}K_0^{3m-a}.
\end{aligned}
\tag{14}
\]

The changes of basis are unit triangular over the integers, with off-diagonal entries divisible by 64. In particular

\[
c_{R,a}\equiv b_{R,2a+1},\qquad
c_{S,a}\equiv b_{S,2a}\pmod2.
\tag{15}
\]

Write $t=\tau/4$, $x=e^{2\pi it}$, $C'=C(t)$, and $B'=B(t)$. The exact transformations are

\[
C|_2S=-\frac{C'+24B'}8,
\qquad B|_2S=-\frac{C'-8B'}{64},
\qquad K_0|_4S=B'(C'+8B').
\tag{16}
\]

Define

\[
W=C'-8B',\qquad
z=\frac{B'(C'+8B')}{W^2}=x+O(x^2).
\tag{17}
\]

All these series are integral, $W\equiv1\pmod8$, and the coordinate $z$ has an integral compositional inverse. A coefficient in $z$ below means the coefficient after this exact change from $x$, not a coefficient at the unaltered $q$-parameter.

All signs in the transformed basis elements (14) are positive. Substitution of (13)–(17), with $k=3m-1-a$ in the first line and $k=3m-a$ in the second, gives

\[
\begin{aligned}
G_R(z)
&:=\frac{T_{f_R}(t)}{(C'+24B')W^{6m-1}}
=\sum_{k=0}^{3m-1}d_{R,k}z^k,\\
d_{R,k}&=2^{12(k-m)}c_{R,3m-1-k},
\end{aligned}
\tag{18}
\]

\[
\begin{aligned}
G_S(z)
&:=\frac{T_{f_S}(t)}{W^{6m}}
=\sum_{k=0}^{3m-1}d_{S,k}z^k,\\
d_{S,k}&=2^{12(k-m)-6}c_{S,3m-k}.
\end{aligned}
\tag{19}
\]

The initially rational $d$-coefficients are integral: the theta numerators are integral, the denominators are integral units, and coefficient comparison in the monic coordinate $z$ proves integrality successively. This is an argument, not an assumption about negative powers of two in (18)–(19).

## Root parity and singular remainder

Antipodes on actual $J$ give

\[
T_{f_R}(t)\in15+2x\mathbb Z[[x]].
\]

The root denominator in (18) is one modulo eight. Its inverse and the monic integral coordinate change therefore give $d_{R,k}\in2\mathbb Z$ for every $k>0$. The critical root index is $k=m$, and

\[
d_{R,m}=c_{R,2m-1}\in2\mathbb Z.
\tag{20}
\]

Equations (15) and (20) prove the root parity claimed after (3). This step needs only the integrality of $f_R$ and antipodal pairing; no four-orbit divisibility is inserted here.

The singular critical index is instead $k=m+1$, and

\[
d_{S,m+1}=64c_{S,2m-1}\in64\mathbb Z.
\tag{21}
\]

Thus (3), (15), and (20) are exactly equivalent to (4). The shifted index $m+1$ and the factor 64 in (21) cannot be replaced by their root counterparts. The indices $m$, $m+1$, and $2m-1$ belong to all the displayed ranges for every $m\geq1$, including their endpoints at $m=1$; the actual hypotheses only use odd $m\geq3$.

## Combined weight and exact coefficient

The natural combined form is

\[
\Psi=CB\,\beta_R+B^2\beta_S,
\qquad\operatorname{wt}(\Psi)=12m+4.
\]

It has positive even support and a basis expansion

\[
\Psi=\sum_{a=1}^{3m+1}e_a B^{2a}K_0^{3m+1-a},
\qquad
e_{2m}\equiv b_{R,4m-1}+b_{S,4m-2}\pmod2.
\]

Poisson normalization and the extra weight-four factors give

\[
\mathcal T(\tau):=2^{24m+6}(\Psi|_{12m+4}S)(\tau)
=(C'+24B')W\,T_{f_R}(t)+W^2T_{f_S}(t).
\tag{22}
\]

Its constant coefficient is $15+128=143$. The scalar exponent $24m+6$ includes the transformations of $CB$ and $B^2$; it is not the normalization of either $\beta$ alone.

The exact identity

\[
\left(\frac{C'+24B'}W\right)^2=1+64z
\]

then proves

\[
\boxed{
\frac{\mathcal T}{W^{6m+2}}
=G_S(z)+(1+64z)G_R(z).
}
\tag{23}
\]

Its critical coefficient is exactly

\[
\begin{aligned}
[z^{m+1}]\frac{\mathcal T}{W^{6m+2}}
&=64\bigl(c_{R,2m-1}+c_{S,2m-1}\bigr)
+4096c_{R,2m-2}.
\end{aligned}
\tag{24}
\]

The same coefficient from the $\Psi$ basis is $64e_{2m}$. Equation (20) shows that its root part is divisible by 128, so the combined mod-128 condition is exactly the singular condition (4). This checks the differing odd/even basis supports and the shifted critical index in one common-weight calculation.

## What four-orbits alone do not prove

For any integer-valued function $f$ on $E_1$, an actual nonzero four-orbit contributes

\[
2\bigl(f(\operatorname{pr}_{E_1}\bar y)
+f(\operatorname{pr}_{E_2}\bar y)\bigr)
\]

to $T_f$, with the two spaces identified by the original swap. This need not be divisible by 128 for $f_S$. In fact, choose any $a\in S$. Surjectivity $J\to J/2J$ gives an actual vector with class $(0,a,0)$ in $H\perp E_1\perp E_2$. Along its four-orbit the $f_S$ values are $1,128,1,128$, so that orbit contributes $258\equiv2\pmod{128}$. Its norm exponent is even because $q(a)=0$.

This observation only blocks a termwise four-orbit proof of the stronger congruence. Other orbits can cancel, and the critical coefficient also includes the unit division and the coordinate change in (19). It is not a counterexample to (4), to the lattice residue, or to the VOA conjecture. The additional factor two in the specific coefficient (21) remains the precise open step of this audit.

## Formal test of the established cusp condition

For every $m\geq1$, consider the explicit form

\[
\beta_S^{*}
=2^{12m+13}B^{6m}
+B^{4m-2}K_0^{m+1}.
\tag{25}
\]

It has weight $12m$, integral Fourier coefficients, positive even exponent support, and zero constant coefficient. Here positive support refers to the exponents, not to coefficient positivity. Its original $CB$-basis critical coefficient is exactly

\[
b^{*}_{S,4m-2}=1:
\]

the second summand in (25) starts with $C^{2m+2}B^{4m-2}$, and every other term has a strictly larger $B$ exponent. Applying the exact transform (19) gives

\[
G_S^{*}(z)=128+64z^{m+1},
\qquad
T^{*}(t)=W^{6m}\bigl(128+64z^{m+1}\bigr).
\tag{26}
\]

In particular $T^{*}$ is integral with constant coefficient $128$ and every positive coefficient divisible by $64$. To see integrality directly, its second term is

\[
64W^{4m-2}\bigl(B'(C'+8B')\bigr)^{m+1},
\]

whose exponent $4m-2$ is nonnegative. Nevertheless $[z^{m+1}]G_S^{*}=64$ fails (4). The first summand in (25) maps to the constant $128$ because $2^{-12m-6}2^{12m+13}=128$; the second maps to $64z^{m+1}$ because its index is $k=m+1$.

Thus weight, support, ordinary integrality, the normalized opposite-cusp constant, and even the displayed stronger positive-coefficient divisibility of that cusp series do not alone force the desired parity. This is a formal modular-form test, not an assertion that $T^{*}=T_{f_S}$ for any actual $J$ or that $\beta_S^{*}$ has nonnegative coefficients. It leaves any additional constraint supplied by the actual lattice and its order-four isometry open.

## Review

The author has reread the complete assembled note, including the formal test (25)–(26). Parent geometry's complete independent read and the separate [whole-file audit](nodal-d16-pair-contraction-cusp-whole-review-2026-10-06.md) both returned **PASS without correction**. The complete D16 coset input passed the [independent full assembly review](2026-10-06-triangle-cc-d16-full-coset-assembly-review.md). The earlier [symbolic cusp review](nodal-d16-pair-cusp-algebra-review-2026-10-06.md) and [finite Fourier review](d16-finite-fourier-independent-review-2026-10-06.md) agree with the displayed normalizations and critical indices. The mathematical content is frozen after these complete reads; no final parity cancellation is asserted.
