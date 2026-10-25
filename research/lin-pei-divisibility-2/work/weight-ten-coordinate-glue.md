# Weight-ten coordinate glue

Author derivation, 2026-10-25, continuing from clean commit f44c147. The [entry](../ENTRY.md) and current next step were read in full. Weight ten has exactly two discriminant directions, both descending from the weight-eight vector and carrying the same actual exponent. A nonzero lowering return corrects the expected descendant Gram matrix. The correction does not introduce a further discriminant factor above three.

The accepted inputs are the [ordered coordinate-distribution basis](cubic-coordinate-distribution.md), [weight-eight lattice and actual exponent](weight-eight-coordinate-glue.md), and [projected translation theorem](projected-translation-glue.md). The companion [certificate](weight-ten-coordinate-glue.py) computes this one new grade symbolically; it does not execute a previous certificate or enumerate target VOAs.

## Setting

Work over the coefficient DVR \(S\) above three, with fraction field \(F\), uniformizer \(\varpi\), and

\[
c=24n=2\kappa,\qquad 3\nmid n,\qquad a=40n+1=\frac{10\kappa+3}{3}.
\tag{1}
\]

Keep the actual rows \(A\subseteq L=L^\#\subseteq U=A^\#\), \(I=A\cap3U\), \(C=L\cap3U\), the rational vacuum summand \(\mathcal W\), its orthogonal projection \(\pi\), and \(\mathcal K=\pi(A+C)_{>0}\). Write \(\mathcal B=(\mathcal B_c)_{>0}\) for the actual coordinate vacuum lattice. The standing conformal-line branch has \(V_2=F\omega\).

Put

\[
R=4200\kappa^2+6610\kappa-251,
\qquad
u_8=\frac{(3\kappa+23)(4\kappa-1)(5\kappa+11)(7\kappa+34)}{8R}.
\tag{2}
\]

The accepted weight-eight split is

\[
\mathcal B[8]=\Lambda_8^0\perp Sz,
\qquad
\mathcal K[8]=\Lambda_8^0\perp\varpi^{-r}Sz,
\tag{3}
\]

\[
N=B(z,z)=\kappa a u_8,
\qquad L_1z=0,
\qquad L_jz=0\ (j\ge3),
\qquad 0\le r\le v_\varpi(a).
\tag{4}
\]

The actual exponent \(r\) and arbitrary ramification are retained throughout. In particular, \(L_2z\) is not zero.

## Coordinate basis and actual row bound

Let \(M\) have the following ten ordinary PBW basis vectors:

\[
\begin{aligned}
j_1&=L_{-10}\mathbf1,&j_2&=L_{-8}L_{-2}\mathbf1,\\
j_3&=L_{-7}L_{-3}\mathbf1,&j_4&=L_{-6}L_{-4}\mathbf1,\\
j_5&=L_{-6}L_{-2}^2\mathbf1,&j_6&=L_{-5}^2\mathbf1,\\
j_7&=L_{-5}L_{-3}L_{-2}\mathbf1,&j_8&=L_{-4}^2L_{-2}\mathbf1,\\
j_9&=L_{-4}L_{-3}^2\mathbf1,&j_{10}&=L_{-3}^2L_{-2}^2\mathbf1.
\end{aligned}
\tag{5}
\]

The exact coordinate basis in weight ten is

\[
\boxed{
\mathcal B[10]=M\oplus Su\oplus Sw,
\qquad
u=\frac{L_{-4}L_{-2}^3\mathbf1}{6},
\quad
w=\frac{L_{-2}^5\mathbf1}{120}.
}
\tag{6}
\]

For completeness, use the integral \(L_{-2}\) flow, the literal family \(z+s z^{-2}\) for mode three, and the higher-mode flows in descending operator order, with translation rightmost. The \(L_{-2}\) flow remains integral through its fifth coefficient; every higher-mode flow used here has parameter power at most two. The triangular coordinate substitution has diagonal one and an integral inverse. The third coefficient of the mode-three family has weight nine and cannot contribute at weight ten after the rightmost translation fixes the vacuum. Thus its essential cubic correction is respected, while the only nonordinary basis factors in this grade are precisely \(u,w\). This proves equality in (6), rather than only their membership.

Since ten is a unit in \(S\) and \(I\) is the actual vertex ideal containing \(\omega\),

\[
10b=\omega_1b\in I[10]\quad(b\in A[10]),
\qquad A[10]=I[10]\subseteq C[10].
\tag{7}
\]

Consequently \(\mathcal K[10]=\pi C[10]\). Pairing the actual coordinate states against \(C\subseteq3U\) gives the actual row bound

\[
\boxed{
\mathcal B[10]\subseteq\mathcal K[10]
\subseteq\kappa\mathcal B[10]^\#.
}
\tag{8}
\]

This argument uses actual membership and does not assume that \(\pi\) preserves either lattice row.

## Integral discriminant split

Set \(H=\kappa^{-1}\operatorname{Gram}(j_1,\ldots,j_{10})\), and put

\[
S_{10}=38808000\kappa^4+293008800\kappa^3
+273418780\kappa^2+41147948\kappa-508973.
\tag{9}
\]

The certificate gives

\[
\det H=10485760(4\kappa-1)^3(5\kappa+11)^6
(7\kappa+34)^2S_{10}\in S^\times.
\tag{10}
\]

Its reduction modulo three is two. Thus the ten-dimensional ordinary block is uniformly \(\kappa\)-unimodular.

Define the actual descendants

\[
d=L_{-2}z,\qquad t=T^{[2]}z=\frac{T^2z}{2}.
\tag{11}
\]

Their \((u,w)\)-coefficients are respectively

\[
\left(-\frac{3(2520\kappa^2+6942\kappa-557)}{2R},5\right),
\qquad (1,0).
\tag{12}
\]

The determinant is \(-5\), a unit, so \(j_1,\ldots,j_{10},d,t\) is another integral basis of \(\mathcal B[10]\). Exact adjoint calculations give

\[
B(j_i,d)=0,\qquad B(j_i,t)=384N\delta_{i,10}.
\tag{13}
\]

For example, \(L_2j_i\) has no \(L_{-2}^4\mathbf1\) coefficient, so it lies in \(\Lambda_8^0\). Only \(L_1^{[2]}j_{10}\) has such a coefficient; it is sixteen, or \(384\) times the coefficient of \(w_4=L_{-2}^4\mathbf1/24\).

Let \(h=(H^{-1})_{10,10}\) and orthogonalize only the translation descendant:

\[
t_0=t-384\frac{N}{\kappa}
\sum_{i=1}^{10}(H^{-1})_{i,10}j_i.
\tag{14}
\]

The correction lies in \(3aM\). It follows that

\[
\boxed{\mathcal B[10]=M\perp D,\qquad D=Sd\oplus St_0.}
\tag{15}
\]

The raw norm of \(d\) includes a return that cannot be omitted:

\[
B(d,d)=(\kappa+32)N+B(L_2z,L_2z),
\]
\[
\frac{B(L_2z,L_2z)}{N}
=\frac{4(3\kappa+23)(10\kappa+3)(140\kappa+29)}R.
\tag{16}
\]

The residual Gram matrix is \(\operatorname{Gram}(d,t_0)=NG\), where

\[
G=\begin{pmatrix}
\displaystyle\kappa+32+
\frac{4(3\kappa+23)(10\kappa+3)(140\kappa+29)}R&24\\[4pt]
24&\displaystyle136-384^2\frac N\kappa h
\end{pmatrix}.
\tag{17}
\]

Both corrections in (17) are divisible by three. Therefore

\[
G\equiv\begin{pmatrix}2&0\\0&1\end{pmatrix}\pmod{3S},
\qquad
G\in\operatorname{GL}_2(S).
\tag{18}
\]

The full coordinate determinant and the residual determinant are

\[
\det\bigl(\kappa^{-1}\operatorname{Gram}\mathcal B[10]\bigr)
=\frac{262144}{9}(3\kappa+23)^2(4\kappa-1)^5
(5\kappa+11)^8(7\kappa+34)^4(10\kappa+3)^2(11\kappa+116),
\tag{19}
\]

\[
\boxed{\det G=\frac{40R^2(11\kappa+116)}{S_{10}}\in S^\times.}
\tag{20}
\]

In particular the new factor \(11\kappa+116\) is a unit above three. Equations (15) and (18) identify the full scaled discriminant module:

\[
\boxed{
\kappa\mathcal B[10]^\#/\mathcal B[10]
\simeq(S/aS)^2.
}
\tag{21}
\]

## Actual exponent

Take \(x\in\mathcal K[10]\). The actual row bound (8) and the unimodularity of \(H\) force its \(M\)-coordinates to be integral. Subtracting that actual coordinate component leaves

\[
x_0=\alpha d+\beta t_0\in\mathcal K[10],
\qquad \alpha,\beta\in F.
\tag{22}
\]

Both \(L_2\) and \(L_1^{[2]}\) are actual integral lowering operations. Take their \(z\)-coordinates using (3). The coordinate row for \(L_2\) is the first row of \(G\), by adjunction against \(L_{-2}z=d\). The row for \(L_1^{[2]}\) is its second row: its adjoint sends \(z\) to \(t\), and \(t-t_0\in M\) is orthogonal to \(x_0\). Thus

\[
G\begin{pmatrix}\alpha\\\beta\end{pmatrix}
\in(\varpi^{-r}S)^2.
\tag{23}
\]

Since \(G\) is invertible over \(S\), both \(\alpha,\beta\) lie in \(\varpi^{-r}S\).

Conversely, applying the actual operators in (11) to \(\varpi^{-r}z\) produces \(\varpi^{-r}d\) and \(\varpi^{-r}t\) in \(\mathcal K[10]\). Since \(r\le v_\varpi(a)\), equation (14) gives \(\varpi^{-r}(t-t_0)\in M\). Hence \(\varpi^{-r}t_0\) is actual too. This proves

\[
\boxed{
\mathcal K[10]=M\perp\varpi^{-r}D,
\qquad
\mathcal K[10]/\mathcal B[10]\simeq(S/\varpi^rS)^2.
}
\tag{24}
\]

Equivalently,

\[
\mathcal K[10]=\mathcal B[10]
+\varpi^{-r}S L_{-2}z+\varpi^{-r}S T^{[2]}z.
\tag{25}
\]

The second descendant in (25) is a divided translation; the remaining displayed direction is the \(L_{-2}\) descendant of the original glue. Weight ten introduces no independent exponent or new discriminant prime above three. The unrestricted higher-grade projection quotient and its actual secondary-triple image remain outside this calculation.
