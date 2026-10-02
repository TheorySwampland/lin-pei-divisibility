# Minimal pole for the first intrinsic primary family

Status: conditional on an actual extremal charge-48 VOA in the fixed class. The family consisting of all weight-three primaries and their first bracket Virasoro descendants admits a normalized multiplier matrix with cusp pole at most two, but none with pole at most one. At pole two its separate grade profiles fill one explicit affine line. The nonintegral total of that line is the already-known constant-term obstruction of the hypothetical character, not a new nonexistence theorem. Independent whole-note review passed.

Write

\[
f=Z_V=J^2-393767=j^2-1488j+159769,
\qquad P=P_3,
\qquad d(a)=L[-2]a.
\]

The state family in this note is precisely the bracket-weight-three and bracket-weight-five family

\[
\mathcal W=P\oplus d(P).
\tag{1}
\]

The statement permits arbitrary finite selections from these two summands. Mixed states may be included by resolving them into their two bracket-homogeneous components. Higher descendants and other primary spaces are outside its scope.

## The polarized contraction

The [primary moment](extremal-primary-moment.md) and [descendant moment](extremal-descendant-moment.md) give the following polarized one-point traces, for \(a,b\in P\):

\[
\begin{aligned}
Z_V(a[1]b)&=-\frac{B(a,b)}{30}E_4P_4(j),\\
Z_V(a[1]d(b))&=\frac{5B(a,b)}{56}E_6P_6(j),\\
Z_V(d(a)[1]d(b))&=-\frac{65B(a,b)}{224}E_4^2P_8(j),
\end{aligned}
\tag{2}
\]

where

\[
\begin{aligned}
P_4(j)&=j^2-1728j+393779,\\
P_6(j)&=j^2-984j+55420,\\
P_8(j)&=j^2-1968j+685389.
\end{aligned}
\tag{3}
\]

The first and third lines follow by ordinary quadratic polarization. For the middle line, symmetry in the two VOA inputs alone would not suffice: the underlying primary arguments must be symmetric. The descendant Ward derivation gives directly

\[
Z_V(a[1]d(b))
=D_qA_4(a,b)+7\mathcal G_2A_4(a,b)
+8\mathcal G_4A_2(a,b)+12\mathcal G_6A_0(a,b)
+3T_{aa}(a,b),
\]

where \(D_q=q\,d/dq\), \((\mathcal G_2,\mathcal G_4,\mathcal G_6)=(-E_2/12,E_4/720,-E_6/30240)\), \(A_r(a,b)=Z_V(a[5-r]b)\) for \(r=0,2,4\), and \(T_{aa}(a,b)=\operatorname{Tr}_V o(a)o(b)q^{L(0)-2}\). These inputs are symmetric bilinear forms and multiples of \(B(a,b)\), by the reviewed primary moment and bracket skew symmetry modulo bracket derivatives. The polarized descendant-moment Ward formula similarly gives the mixed zero-mode trace used below. This proves the full cross-block formulas, including pairs with \(B(a,b)=0\).

For a symmetric multiplier matrix \(C\), the normalization in the [mixed bracket criterion](mixed-bracket-moment.md) is

\[
\sum_{i,j}C_{ij}Z_V(w_i[1]w_j)=4f.
\tag{4}
\]

Each entry is weakly holomorphic on the modular curve, with no pole in the upper half-plane, and has weight \(2-\operatorname{wt}[w_i]-\operatorname{wt}[w_j]\). In (1) the three entry weights are therefore \(-4,-6,-8\).

In any finite selection, summing the pairings \(B(a,b)\) against the corresponding matrix blocks reduces (4) to the same three scalar contractions in (2). Consequently adding further primary directions does not enlarge the scalar polynomial span used below. Conversely, choose a nonisotropic \(a\in P\) with \(N=B(a,a)\ne0\). The two states \(a,d(a)\) already realize every member of that span. No integral form or preferred normalization of \(N\) is used.

## No normalization at pole one

The spaces of weakly holomorphic forms with the required weights and cusp pole at most one are

\[
M_{-4}^{!,\le1}=\mathbb C\frac{E_4^2}{\Delta},\quad
M_{-6}^{!,\le1}=\mathbb C\frac{E_6}{\Delta},\quad
M_{-8}^{!,\le1}=\mathbb C\frac{E_4}{\Delta}.
\tag{5}
\]

Indeed, multiplication by \(\Delta\) identifies them with the one-dimensional spaces of holomorphic modular forms of weights eight, six, and four. Absorb the nonzero rational factors in (2), and use

\[
\frac{E_4^3}{\Delta}=j,
\qquad \frac{E_6^2}{\Delta}=j-1728.
\]

The contraction span in (4) is exactly the span of

\[
p_1=jP_4(j),\qquad
p_2=(j-1728)P_6(j),\qquad
p_3=jP_8(j).
\tag{6}
\]

In coefficient order \((j^3,j^2,j,1)\), their matrix and the target are

\[
A_1=
\begin{pmatrix}
1&1&1\\
-1728&-2712&-1968\\
393779&1755772&685389\\
0&-95765760&0
\end{pmatrix},
\qquad
b_1=\begin{pmatrix}0\\4\\-5952\\639076\end{pmatrix}.
\tag{7}
\]

This is an exact polynomial calculation. The integer row

\[
\ell=(2268867755040,\ 1616102620,\ 1330080,\ 2311)
\]

satisfies

\[
\ell A_1=0,
\qquad \ell b_1=24678956\ne0.
\tag{8}
\]

The top three rows also have determinant \(39934080\ne0\). Thus \(A_1\) has rank three, adjoining the target raises the rank to four, and (4) is impossible. This excludes every finite selection from (1), including any choice of complex primary normalization.

## Normalization and profile at pole two

At pole two, each space in (5) is multiplied by an arbitrary polynomial in \(j\) of degree at most one. For the two-state realization with \(N\ne0\), write

\[
\begin{aligned}
C_{aa}&=-\frac{30}{N}\frac{E_4^2}{\Delta}(A+Bj),\\
C_{ad}=C_{da}&=\frac{28}{5N}\frac{E_6}{\Delta}(C+Dj),\\
C_{dd}&=-\frac{224}{65N}\frac{E_4}{\Delta}(E+Fj).
\end{aligned}
\tag{9}
\]

Then normalization is precisely

\[
(A+Bj)p_1+(C+Dj)p_2+(E+Fj)p_3=4f.
\tag{10}
\]

For \(v=(A,B,C,D,E,F)^t\), its coefficient system in order \((j^4,j^3,j^2,j,1)\) is

\[
A_2v=b_2,
\quad
A_2=
\begin{pmatrix}
0&1&0&1&0&1\\
1&-1728&1&-2712&1&-1968\\
-1728&393779&-2712&1755772&-1968&685389\\
393779&0&1755772&-95765760&685389&0\\
0&0&-95765760&0&0&0
\end{pmatrix},
\quad
b_2=\begin{pmatrix}0\\0\\4\\-5952\\639076\end{pmatrix}.
\tag{11}
\]

The separate grade contribution is

\[
\beta_s=\sum_{i,j}[q^{2-s}]C_{ij}\,
\operatorname{Tr}_{V_s}o(w_i)o(w_j).
\tag{12}
\]

Both state types vanish on grades zero, one, and two. Pole two means no grades above four contribute. The exact quadratic traces, divided by \(N\), are

| Pair | Grade three | Grade four |
| --- | --- | --- |
| \((a,a)\) | \(-26182\) | \(-158525172\) |
| \((a,d)\) | \(-19650\) | \(-283729050\) |
| \((d,d)\) | \(-119925/8\) | \(-2106008775/4\) |

Using the leading coefficients of the multipliers in (9), these give

\[
\begin{aligned}
\beta_3&=r_3v,
& r_3&=(785460,\ 980254080,\ -220080,\ -58101120,\ 51660,\ 52073280),\\
\beta_4&=r_4v,
& r_4&=(0,\ 4755755160,\ 0,\ -3177765360,\ 0,\ 1814407560).
\end{aligned}
\tag{13}
\]

All dependence on \(N\) has canceled. The same aggregation by \(B(a,b)\) proves that (11)–(13) describe the full finite state family (1), not merely a single primary direction.

The square matrix obtained by adjoining \(r_3\) as the last row of \(A_2\) has

\[
\det\begin{pmatrix}A_2\\r_3\end{pmatrix}
=1970493745734637440675840000\ne0.
\tag{14}
\]

Thus \(A_2\) has rank five, and for every prescribed \(t\in\mathbb C\) there is a unique vector satisfying (11) and \(\beta_3=t\). In particular, there is a rational vector for every rational \(t\). Formula (14), together with this right-hand side, is an explicit finite recipe for a normalized multiplier matrix.

The exact row identity

\[
r_3+r_4=
(163170169200,\ 108417600,\ 75960,\ 60,\ 1/12)A_2
\tag{15}
\]

then gives the complete profile image

\[
\boxed{(\beta_3,\beta_4)=(t,-71/3-t),\qquad t\in\mathbb C.}
\tag{16}
\]

Consequently pole two is minimal for this family. Its one-dimensional normalization freedom can move the entire separate contribution between the two grades. For example, either \((0,-71/3)\) or \((-71/3,0)\) occurs by a rational choice of multipliers.

## What the arithmetic statement does not add

No profile in (16) has both entries integral. This is already forced for every normalized family by the general constant-term identity

\[
\sum_s\beta_s=\frac{2}{6}\operatorname{CT}(E_2f)
=\frac13(1-72)=-\frac{71}{3}.
\tag{17}
\]

Thus (16) is a consistency check on that known obstruction. It does not independently rule out an actual VOA with character \(f\), and the arithmetic premise of the multiplier criterion is not automatic.

The new bounded conclusion is the minimal pole and complete profile image for (1). In particular, the [intrinsic rank-two seed](extremal-grade-four-arithmetic.md) cannot avoid the fourth grade by normalizing this same state family at pole one. At pole two a vanishing fourth-grade scalar contribution is possible, but the third-grade contribution is then the nonintegral number \(-71/3\). Neither choosing another primary norm nor adding more directions inside (1) changes this conclusion. Larger descendant families remain outside the calculation.

## Verification

Run `uv run research/lin-pei-divisibility/work/extremal_intrinsic_normalization_check.py`. The exact script constructs both polynomial coefficient matrices, verifies the left-null obstruction and full-profile determinant, checks the relevant low Fourier coefficients against the reviewed moments, and verifies (15). No finite Fourier agreement is used as a substitute for polynomial equality in (8) or (11).

## Review

Independent whole-note review passed after one proof clarification: the mixed primary/descendant block now uses the explicit bilinear Ward identity rather than relying on diagonal polarization alone. The reviewer independently checked both pole spaces, full-family aggregation, all polynomial and determinant certificates, the off-diagonal factor two, Fourier indexing, and both profile rows. The grade-four mixed moments were also rederived directly from the reviewed block ratios, and the exact script passed. The review retained the distinction between the new minimal-pole calculation and the old constant-term obstruction.
