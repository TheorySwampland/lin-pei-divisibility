# Universal complex character normalization

Status: an exact polynomial certificate proves \(Z_V\in I_{\mathrm{odd}}(V)\) for every VOA in the fixed problem. Ten actual odd vacuum Virasoro states give a rational modular multiplier matrix normalizing \(2nZ_V\), with cusp pole at most four. This resolves the complex normalization question without proving that the contraction ideal is the unit ideal or is closed under differentiation. The [later finite-profile audit](virasoro-profile.md) shows that this fixed matrix fails the stronger finite-grade arithmetic condition already for actual characters \(J\) and \(J^2\). Explicit corrections repair those classes; universal corrected arithmetic and Lin–Pei divisibility remain unproved.

The full [entry](../ENTRY.md) and [problem](../input/problem.md) were read. This note follows the [uniform first-derivative certificate](virasoro-parameter-membership.md) in new files. It obtains the character directly, rather than iterating the derivative identity.

## Actual contraction identity

For square-bracket vacuum states, put

\[
w_\lambda=L[-\lambda_1]\cdots L[-\lambda_r]\mathbf1,\qquad
p=w_{(3,2,2,2)},\qquad
A_i=Z_V(p[1]b_i).
\tag{1}
\]

The ten states \(b_i=w_{\lambda_i}\) have partitions

\[
\begin{aligned}
\lambda_1,\ldots,\lambda_{10}={}&
(3,2,2,2),\ (3,3,3,2),\ (3,2,2,2,2),\\
& (4,3,2,2,2),\ (3,3,3,2,2),\ (3,2,2,2,2,2),\\
& (4,4,4,3),\ (4,4,3,2,2),\ (4,3,3,3,2),\
(3,3,3,3,3).
\end{aligned}
\tag{2}
\]

In particular, \(b_1=p\). Their odd bracket weights are \(9,11,11,13,13,13,15,15,15,15\). Let

\[
k_i=\operatorname{wt}[b_i],\qquad
w_i=9+k_i-2\in\{16,18,20,22\},\qquad
x=E_4,\quad y=E_6,\quad S=x^3-y^2=1728\Delta.
\]

**Theorem, with an exact polynomial certificate.** There are explicit integer polynomials \(N_i(c,x,y)\) and \(D(c)\), with \(D(24n)>0\) for every \(n\geq1\), such that every target VOA satisfies

\[
\boxed{\sum_{i=1}^{10}N_i(c,E_4,E_6)\,A_i
=D(c)(1728\Delta)^4Z_V.}
\tag{3}
\]

The [fixed coefficient file](virasoro_character_certificate.json) records all twenty-four nonzero monomials in \(x,y\); their coefficients are integer polynomials in \(c\) of degree at most eight. Each \(N_i\) has modular weight \(48-w_i\), with \(c\) assigned weight zero. The denominator is

\[
D(c)=10973837875\,c(2c-1)(5c+3)(5c+22)Q(c),
\tag{4}
\]

where

\[
\begin{aligned}
Q(c)={}&612728928000c^7+33743678732400c^6\\
&+714804183993610c^5+7646000444508952c^4\\
&+44466439002885993c^3+108373123678511160c^2\\
&-108499041523305171c+520179994207644048.
\end{aligned}
\tag{5}
\]

For \(c\geq2\), the quadratic and linear terms grouped together are strictly positive, since

\[
108373123678511160c^2-108499041523305171c
=c(108373123678511160c-108499041523305171)>0.
\]

Every remaining coefficient in (5) is positive. Thus \(Q(c)>0\) for \(c\geq2\); all other factors in (4) are positive at \(c=24n\). No target charge is excluded.

Consequently the actual modular multipliers

\[
M_i=\frac{N_i(c,E_4,E_6)}{D(c)(1728\Delta)^4}
\in M_{-w_i}^!
\tag{6}
\]

are rational and holomorphic in the upper half-plane, have cusp pole at most four, and obey

\[
\boxed{\sum_iM_iA_i=Z_V.}
\tag{7}
\]

This proves character membership in the actual odd-contraction ideal over \(\mathbb C[E_4,E_6,\Delta^{-1}]\). It does not assert that \(1\) belongs to that ideal.

## Exact verification

The state calculation retains \(c\) as an indeterminate and uses the independently audited Virasoro PBW and Zhu trace recurrences from the [preceding certificate](virasoro-derivative-membership.md#exact-trace-reduction). The primary inputs are [Dong–Mason's one-point Ward identity](https://arxiv.org/pdf/math/9803116v1) and [quadratic recursion, equation (3.7)](https://arxiv.org/html/math/0201318). The polynomial calculation uses independent formal symbols \(f_r\) for the Serre derivatives \(\delta^rZ_V\), with

\[
\delta f_r=f_{r+1},\qquad
\delta E_4=-E_6/3,\qquad
\delta E_6=-E_4^2/2.
\]

Let \(\Phi_c(v)\) be the resulting universal trace operator. The [verification script](virasoro_character_check.py) reads the fixed coefficient data and recomputes the ten actual products. It checks

\[
\sum_iN_i(c,x,y)\Phi_c(p[1]b_i)
-D(c)(x^3-y^2)^4 f_0=0
\tag{8}
\]

coefficient by coefficient over \(\mathbb Q[c,x,y]\) in the independent \(f_r\). It does not fit the coefficients, assume relations between the jets, specialize the character, or use the numerical value \(c=24\). Substitution \(c=24n\) and \(f_r=\delta^rZ_V\) therefore proves (3) for every target VOA.

The verifier also checks each modular weight and the absence of exceptional target charges. For the latter, it substitutes \(c=24(t+1)\) into every denominator factor and verifies nonnegative coefficients in \(t\) with a strictly positive constant term.

Run the complete check with

    uv run --with sympy python research/lin-pei-divisibility/work/virasoro_character_check.py

The search used a polynomial system with twenty-four equations and twenty-six possible modular monomials, solved over \(\mathbb Q(c)\). The final checker needs only the exact identity (8), not a rank assumption or the search process. The construction makes no assumption on \(V_1\), rational conformal factors, a frame, or unitarity of the full VOA.

## A universal multiplier matrix

Use the ten states \(b_1,\ldots,b_{10}\), with \(b_1=p\), in the [mixed bracket moment criterion](mixed-bracket-moment.md#a-finite-matrix-criterion-preserving-combined-arithmetic). Their odd bracket weights make each zero mode skew for the invariant bilinear form. Define a symmetric matrix by

\[
C_{11}=2nM_1,\qquad
C_{1i}=C_{i1}=nM_i\quad(2\leq i\leq10),
\qquad
C_{ij}=0\quad(i,j\geq2).
\tag{9}
\]

Contraction traces are symmetric, so (7) gives the required complex normalization

\[
\boxed{
C_{ij}\in M_{2-k_i-k_j}^!,\qquad
\sum_{i,j}C_{ij}Z_V(b_i[1]b_j)=2nZ_V.
}
\tag{10}
\]

Every entry has cusp pole at most four. In particular, there is an actual universal quasimodular moment

\[
\mathcal B=
2n\sum_iM_i\,
\operatorname{Tr}_V\!\left(o(p)o(b_i)q^{L_0-n}\right),
\qquad
\mathcal B-\frac n6E_2Z_V\in M_2^!.
\tag{11}
\]

Equation (11) follows directly from the quadratic recursion and (7). It contains genuine zero modes of fixed, finite vacuum states.

Neither (10) nor (11) asserts evenness of the constant coefficient of \(\mathcal B\). The remaining mixed-moment condition concerns the coefficient matrices \([q^{n-s}]C\), for \(0\leq s\leq n+4\), and integral characteristic polynomials of their prescribed combined skew operators. Rationality of the multipliers does not establish that condition. The [finite-profile audit](virasoro-profile.md) proves that the denominators do not cancel separately on the active grades for actual \(J\) and \(J^2\). It gives anomaly-free corrections within these ten states for those classes, without a universal correction or parity claim.

## Why direct normalization avoids a finite-family obstruction

The same exact trace calculation gives the differential orders of the ten \(A_i\):

\[
3,\ 4,\ 4,\ 5,\ 5,\ 5,\ 3,\ 5,\ 4,\ 4.
\tag{12}
\]

Thus every linear combination of these trace operators with modular coefficients has formal-jet order at most five, regardless of its cusp poles.

For the previously constructed state \(a=w_{(2,2)}[0]w_{(5,5)}\), the order-three coefficient of \(\Phi_c(a[1]a)\) is

\[
g(x,y)=\frac{56y(18319x^3+2750y^2)}{366795}.
\tag{13}
\]

It is nonzero and independent of \(c\). Therefore \(\delta^3\Phi_c(a[1]a)\) has nonzero coefficient \(g\) at \(f_6\), and cannot belong to the span of these ten operators when the jets are kept independent. The checker verifies (12) and (13) from the actual PBW state products.

This is an obstruction to a universal independent-jet identity using that fixed family; it is not a nonmembership assertion after specializing to a particular actual character, whose derivatives can obey relations. More importantly, it does not obstruct (8): the character itself has order zero. The direct certificate completes the required complex normalization without establishing differential closure or passing through higher derivatives.

## Review

A focused independent review ran the documented verifier from scratch and recomputed all ten actual symbolic contractions. The full character identity, all coefficient and modular-weight checks, denominator positivity, and the fixed-family sixth-jet obstruction passed. The reviewer separately checked the coefficient file's ten rows and twenty-four integer-polynomial monomials, actual trace substitution, the distinction between character membership and the unit ideal, the symmetric matrix factors, the sign and normalization in (11), and the finite arithmetic range \(0\leq s\leq n+4\). That original review left arithmetic compatibility and differential closure unproved. The later profile audit disproves compatibility for this fixed matrix on actual examples; universal corrected arithmetic and differential closure remain open. No correction was required.
