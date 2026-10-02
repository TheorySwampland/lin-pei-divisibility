# The quadratic moment of the intrinsic descendant

Status: conditional on an actual extremal charge-48 VOA in the fixed class. The complete quadratic trace of the intrinsic mixed state is determined explicitly. Through grade eighty-two, its second characteristic coefficients impose precisely the already-known norm condition \(N\in24\mathbb Z\). That finite calculation does not prove that the same condition suffices for every quadratic coefficient, or for any complete characteristic polynomial.

The full [entry](../ENTRY.md) and [fixed problem](../input/problem.md) were read. Use the normalized invariant form from [the primary moment](extremal-primary-moment.md), put \(N=B(a,a)\), and let

\[
a\in P_3,\qquad d=L[-2]a,\qquad Q=o(a),\qquad R=o(d),\qquad X=\frac R{18}-\frac Q{24}.
\tag{1}
\]

Write \(D=q\,d/dq\), \(j=q^{-1}+744+\cdots\), and \(f=(j-744)^2-393767\). Set \(T_{uv}=\operatorname{Tr}_V o(u)o(v)q^{L(0)-2}\) and \(A_{uv}=Z(u[1]v)\). All displayed divisions by \(N\) abbreviate identities linear in \(N\), so the identities also hold at \(N=0\).

## The closed formula

Together with the reviewed primary formula, the full mixed family is

\[
\begin{aligned}
\frac{A_{aa}}N&=-\frac{E_4}{30}(j^2-1728j+393779),\\
\frac{A_{ad}}N&=\frac{5E_6}{56}(j^2-984j+55420),\\
\frac{A_{dd}}N&=-\frac{65E_4^2}{224}(j^2-1968j+685389),
\end{aligned}
\tag{2}
\]

and

\[
\begin{aligned}
\frac{T_{aa}}N={}&\frac1{360}\left[E_6(j^2-1008j+61139)-E_2E_4(j^2-1728j+393779)\right],\\
\frac{T_{ad}}N={}&\frac5{672}\left[E_2E_6(j^2-984j+55420)-E_4^2(j^2-1992j+714652)\right],\\
\frac{T_{dd}}N={}&\frac{65}{2688}\left[E_4E_6(j^2-1248j+179949)-E_2E_4^2(j^2-1968j+685389)\right].
\end{aligned}
\tag{3}
\]

Consequently the requested all-grade identity is

\[
\boxed{\operatorname{Tr}_V X^2q^{L(0)-2}
=\frac{T_{dd}}{324}-\frac{T_{ad}}{216}+\frac{T_{aa}}{576}.}
\tag{4}
\]

The formulas also hold with two different primaries and \(N\) replaced by their pairing. For the mixed entry this follows directly from the bilinear recursion below, in addition to polarization of the diagonal entries. No higher-primary OPE parameter occurs in this quadratic family.

## The recursion calculation

Use

\[
G_2=-E_2/12,\quad G_4=E_4/720,\quad G_6=-E_6/30240,\quad G_8=E_4^2/1209600,
\]

and write \(A_4=A_{aa}\), \(A_2=Z(a[3]a)=-NDf/8\), and \(A_0=Z(a[5]a)=-Nf\). The signs and scaling agree with [Dong–Mason, equation (3.7)](https://arxiv.org/html/math/0201318#S3), whose quadratic recursion is

\[
T_{uv}=Z(u[-1]v)-\sum_{k\geq1}G_{2k}Z(u[2k-1]v).
\tag{5}
\]

The primary commutator \([L[m],a[r]]=(2m+2-r)a[m+r]\) gives \(a[1]d=L[-2](a[1]a)+3a[-1]a\). Applying (5) and the Virasoro descendant recursion yields

\[
A_{ad}=DA_4+7G_2A_4+8G_4A_2+12G_6A_0+3T_{aa}.
\tag{6}
\]

More precisely, for any \(a,b\in P_3\), the same calculation starts from \(a[1]L[-2]b=L[-2](a[1]b)+3a[-1]b\). Thus (6) and (7) hold with \(A_{ad}=Z(a[1]L[-2]b)\), \(T_{aa}=T_{ab}\), and \(A_r=Z(a[5-r]b)\) for \(r=0,2,4\). The reviewed primary formulas replace every occurrence of \(N\) by \(B(a,b)\), proving the bilinear mixed identities without inferring them from a diagonal quadratic form.

Likewise, \(a[-1]d=L[-2](a[-1]a)+a[-3]a\), with

\[
Z(a[-3]a)=3G_4A_4+10G_6A_2+21G_8A_0.
\]

After Ramanujan's differential identities, this gives

\[
T_{ad}=(D+3G_2)T_{aa}+2(DG_2)A_4+2(DG_4)A_2+2(DG_6)A_0.
\tag{7}
\]

For the remaining contraction put \(B_r=Z(a[r]d)\). Then

\[
B_1=A_{ad},\quad B_3=DA_2+2G_2A_2+3G_4A_0+5A_4,\quad
B_5=DA_0+7A_2,\quad B_7=9A_0.
\tag{8}
\]

Normal ordering for \(d=L[-2]a\) gives

\[
A_{dd}=\sum_{m=2}^{8}Z(L[-m]a[m-1]d)+5Z(a[-1]d)+30Z(a[-3]a).
\tag{9}
\]

Here \(L[1]d=3L[-1]a\), \(L[2]d=36a\), and \(L[m]d=0\) for \(m\geq3\). The two nontrivial positive-mode terms in (9) contribute \(-6Z(a[-3]a)+36Z(a[-3]a)\); the \(a[0]\) term has zero trace. The negative-mode descendant recursion reduces (9) to

\[
\begin{aligned}
A_{dd}={}&(D+11G_2)B_1+16G_4B_3+24G_6B_5+32G_8B_7+5T_{ad}\\
&+108G_4A_4+540G_6A_2+1512G_8A_0.
\end{aligned}
\tag{10}
\]

Substitution proves (2) and the first two identities of (3). Finally, \(T_{dd}-E_2A_{dd}/12\) has weight ten and cusp pole at most two, so lies in \(E_4E_6\operatorname{span}\{j^2,j,1\}\). Since \(R\) is skew and grades zero and two are one-dimensional, \(T_{dd}=O(q)\). Cancellation of \(q^{-2},q^{-1},q^0\) therefore determines the last identity of (3). This argument uses no unknown trace beyond the displayed recursion.

## The finite arithmetic check

Let \(C=-\operatorname{Tr}_V X^2q^{L(0)-2}/(2N)\). Formula (4) gives

\[
C=\frac38q+\frac{1759991}{6}q^2+\frac{9242828561}{12}q^3+\frac{1093263111101}{3}q^4+\cdots.
\tag{11}
\]

The first two coefficients independently reproduce [the grade-four arithmetic calculation](extremal-grade-four-arithmetic.md). Their rational gcd is \(1/24\), since

\[
5\cdot\frac{1759991}{6}-3911091\cdot\frac38=\frac1{24}.
\tag{12}
\]

The exact coefficient calculation through \(q^{80}\), corresponding to grade eighty-two, gives the same gcd \(1/24\); every checked coefficient of \(24C\) is integral. Thus these quadratic tests are equivalent to \(N\in24\mathbb Z\), with the same statement over \(\mathbb Z_{(p)}\). No all-coefficient integrality certificate for \(24C\) is asserted here. Even such a certificate would address only the second characteristic coefficient of this state family, and freely choosing a larger primary norm does not provide the required modular-normalization compatibility.

## Verification

Run `uv run research/lin-pei-divisibility/work/extremal_descendant_moment_check.py`. The script checks (6)–(10) by exact symbolic differentiation and the identity \(E_6^2=E_4^3(1-1728/j)\), independently expands (3) through \(q^{80}\), verifies the low-grade trace and the coefficient gcd, and checks the vacuum-cylinder coefficient \(-65N/224\) for \(A_{dd}\).

## Review

Independent whole-note and script review passed. The reviewer rederived both mixed recursions, the normal-order coefficients, the closed polynomials, the bilinear mixed identity, and the vacuum-cylinder coefficient, and confirmed the exact grade range and finite arithmetic conclusion. No correction remained; no all-coefficient integrality certificate is claimed.
