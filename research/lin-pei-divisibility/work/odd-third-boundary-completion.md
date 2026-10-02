# Odd third-boundary completion

The later [mixed-block completion](mixed-block-completion.md) proves $12\mid\dim V_n$ for every actual mixed $U_8/U_{16}$ extension, with no block-count or parity restriction. The scope and intermediate gaps described below belong to this earlier argument; they are no longer gaps in mixed-family divisibility.

The full [entry](../ENTRY.md), [problem](../input/problem.md), and Markdown skill were read. The actual comparison below completes the [odd third-boundary reduction](odd-third-boundary-mixed.md), including its minimal odd support.

For every odd $n$ and every actual holomorphic extension of $U_8^{\otimes M}\otimes U_{16}^{\otimes N}$ with $N=n+3$,

\[
\boxed{12\mid\dim V_n.}
\tag{1}
\]

Consequently the earlier uniform range extends to $N\le n+3$ for odd $n$, with $N=0$ covered separately by the pure-block theorem. The first formerly open case $U_8\otimes U_{16}^{10}$ at charge 168 is included. The proof compares exact integer numerator sums; it does not discard XOR or odd collision data.

## Frozen actual reduction

Write $m=M=n-6\ge1$ odd, $N=m+9$, $s=N-1=m+8$, $d=6m+23$, and $r_*=12m+47=2d+1$. For a maximal singular extension space $L$, the preceding theorem provides integer-valued numerators $A_f$ and supports

\[
K_f=L\cap\{x_f=0,\ x_i\in E_i\ (i\ne f)\}
\]

such that

\[
\dim V(L)_n\equiv\sum_f C_f(L)\pmod4,
\qquad
C_f(L)=-2^{-d}\sum_{x\in K_f}A_f(x).
\tag{2}
\]

The functions $A_f$ are exactly those of equation (5) in the preceding reduction, with its fixed original omission convention. They are the same functions for every actual extension with these block counts. All quotients in (2) are integers.

Put

\[
\mathcal D_f=A_{16,f}\oplus\bigoplus_{i\ne f}P_i.
\]

The already-proved support identity is

\[
\dim K_f=r_*+\dim(L\cap\mathcal D_f).
\tag{3}
\]

Every support larger than $r_*$ has zero correction modulo four, by the two polar identities and filtration. For support at least $r_*+2$, filtration alone gives that conclusion. It remains to settle $\dim K_f=r_*$.

## Exact residual projection

Fix such an $f$. Use the fixed actual coordinate decomposition

\[
A_{16,i}=R_i\perp(P_i\oplus P_i^*)\qquad(i\ne f),
\]

and put

\[
W=A_8^{\perp m}\perp\bigperp_{i\ne f}R_i,
\qquad P=\bigoplus_{i\ne f}P_i,
\qquad P^*=\bigoplus_{i\ne f}P_i^*.
\]

Then the ambient quadratic space is

\[
\mathcal A=A_{16,f}\perp W\perp(P\oplus P^*),
\]

and the space imposing the support conditions is $W\oplus P$. Minimality and (3) give $L\cap\mathcal D_f=0$, hence $K_f\cap P=0$. Projection along $P$ is therefore a bijection

\[
\pi:K_f\longrightarrow\overline K\subset W.
\tag{4}
\]

The image is totally singular and has dimension $r_*$. Every active charge-sixteen factor in $A_f$ is one of $2h_i,2v_i,32B_i$. Restricted to $E_i=R_i\oplus P_i$, each is the pullback of its actual function on $R_i$. This invariance includes translation of the vacuum label by $P_i$. The charge-eight factors are unchanged by (4). Thus the whole numerator descends to a fixed integer function $\overline A_f$ on $W$, and

\[
\sum_{x\in K_f}A_f(x)
=\sum_{z\in\overline K}\overline A_f(z).
\tag{5}
\]

This is an equality of complete integer sums, before any leading-symbol extraction or division by $2^d$.

## Actual comparison extension

The space $W$ has plus type, dimension $24m+112$, and Witt index $D=12m+56$. Since $\dim\overline K=D-9$, a Witt decomposition gives

\[
W=(\overline K\oplus\overline K^*)\perp T,
\qquad \dim T=18,
\]

where $T$ has plus type. The actual module space $A_{16,f}$ also has plus type and dimension eighteen. Choose a quadratic isometry $\varphi:A_{16,f}\longrightarrow T$ and define

\[
\Delta_\varphi=\{a+\varphi(a):a\in A_{16,f}\},
\qquad
L'=\overline K\oplus\Delta_\varphi\oplus P^*.
\tag{6}
\]

The diagonal is totally singular: its quadratic value is $q(a)+q(\varphi(a))=0$. The three summands in (6) are mutually orthogonal, and

\[
\dim L'=r_*+18+2s=14m+81=\tfrac12\dim\mathcal A.
\]

Hence $L'$ is maximal totally singular in the same actual module space. The established [actual comparison-extension theorem](weighted-quotient-transfer.md) supplies an actual strongly rational holomorphic extension $V(L')$ with these module labels. No lift of $\varphi$ to a VOA automorphism is required.

The construction retains $\overline K$ in the original block coordinates. The isometry in (6) is used only to complete it to a new extension space; no invariance of the numerator under that isometry is assumed.

Imposing the support conditions at $f$ kills the diagonal, since its $A_{16,f}$ component must be zero. It also kills $P^*$, since $P_i^*\cap E_i=0$. Therefore

\[
K_f(L')=\overline K
\quad\text{and}\quad
C_f(L')=C_f(L)
\tag{7}
\]

by the exact equality (5).

## Isolation of the shared correction

For every $g\ne f$, the new extension contains the actual local transverse plane $P_g^*$. In particular the [transverse-plane theorem](transverse-plane.md) gives

\[
12\mid\dim V(L')_n.
\tag{8}
\]

Moreover $P_g^*\subset L'\cap\mathcal D_g$, because $\mathcal D_g$ contains the complete local module space $A_{16,g}$. Applying (3) to $L'$ gives

\[
\dim K_g(L')\ge r_*+2\qquad(g\ne f).
\]

Every one of these other corrections is therefore divisible by four by filtration alone. The universal actual residue formula (2) for $L'$ now gives

\[
C_f(L)=C_f(L')
\equiv\dim V(L')_n-\sum_{g\ne f}C_g(L')
\equiv0\pmod4.
\tag{9}
\]

This kills the minimal-support correction for the original $L$. The comparison extension may depend on $f$; equation (9) proves each correction separately, so no common comparison extension is needed.

All supports are now covered. Equation (2) gives $4\mid\dim V(L)_n$, and the established framed divisor supplies the factor three. This proves (1).

In the notation of the preceding reduction, (9) also proves that the actual scalar $[X_1\cdots X_{r_*}]\mu(A_f)$ is zero on every minimal support. The statement follows from equality of full numerator sums; no phase-only identification of their odd parts is used.

## Coverage

Every mixed presentation of charge 168 now has divisor twelve: at $n=7$, feasibility gives $N\le10=n+3$. Combining the new odd range with the established even-parameter result proves the full Lin–Pei target at every charge for all feasible presentations with $N\le12$ or $N=14$. In the last case, $3n\ge28$ forces every feasible odd $n$ to be at least eleven, so $14\le n+3$.

The general remaining odd range begins at $N\ge n+4$. Feasibility then forces odd $n\ge9$, and the first remaining presentation is $(n,M,N)=(9,1,13)$ at charge 216. No conclusion for every framed VOA, or stronger twelve-divisibility throughout the even-parameter range, follows from this coverage statement.

## Review

The author and three independent readers checked the complete saved proof and coverage statement against the frozen actual reduction. The checks include residual invariance at zero, equality of complete numerator sums, exact support equality, every dimension and quadratic type, maximal-singular realization, and the two-dimensional support gain at every other coordinate. One reader also checked the extension theorem directly against its primary source, and two further independent readers checked the comparison construction. All reviews passed without a mathematical correction. No new finite certificate or numerical check is needed for this exact linear-algebra argument.
