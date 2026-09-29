# Module orbit Fourier transform

The [entry](../ENTRY.md), [problem](../input/problem.md), actual module coordinates, and Markdown skill were read before preparing this note. This gives the exact finite Fourier transforms of the actual local module-type indicators and isolates the resulting MacWilliams problem. It does not prove four-divisibility of the general mixed ground count.

## Local transform

For a binary quadratic module space $A$ with polar form $b$, define the unnormalized transform by

\[
\widehat f(v)=\sum_{u\in A}(-1)^{b(u,v)}f(u).
\]

Rows below index the orbit of the evaluation label $v$; columns index the orbit whose indicator is transformed. Thus $\widehat f=Ff$ on the column vector of values of an orbit-constant function. The orbit information is that of [Lam–Shimakura, Lemma 3.3 and Table 3](https://arxiv.org/html/1010.5303).

For $A_8$, use the order $(Z,S,B)$: vacuum, nonzero singular, nonsingular. Then

\[
F_8=
\begin{pmatrix}
1&527&496\\
1&15&-16\\
1&-17&16
\end{pmatrix},\qquad S_8=2^{-5}F_8.
\tag{1}
\]

For $A_{16}$ use the order

\[
(Z,P_\times,B_2,I_4,I_6,I_8,S_{16},N_{16}).
\]

Here $P_\times=P\setminus\{0\}$ for the distinguished plane, the integer-coset subscripts are binary weights modulo complement, and $S_{16},N_{16}$ are the singular and nonsingular orbits outside $E=P^\perp$. The exact matrix is

\[
F_{16}=\begin{pmatrix}
1&3&480&7280&32032&25740&98304&98304\\
1&3&480&7280&32032&25740&-32768&-32768\\
1&3&256&1456&0&-1716&0&0\\
1&3&96&-144&-352&396&0&0\\
1&3&0&-80&256&-180&0&0\\
1&3&-32&112&-224&140&0&0\\
1&-1&0&0&0&0&256&-256\\
1&-1&0&0&0&0&-256&256
\end{pmatrix},\qquad S_{16}^{\mathrm F}=2^{-9}F_{16}.
\tag{2}
\]

The superscript distinguishes the Fourier operator from the module orbit with the same subscript.

## Derivation

The first column is the transform of the vacuum indicator. On any nondegenerate plus quadratic space of dimension $2r$, writing $Q(v)=(-1)^{q(v)}$ gives $\widehat Q=2^rQ$ and $\widehat1=2^{2r}\mathbf1_0$. Resolving the zero, nonzero singular, and nonsingular indicators proves (1).

For (2), write $A_{16}=R\perp H\perp H$, with $E=P^\perp$ and $R=E/P$ identified with even binary words of length sixteen modulo complement. The polar form on $R$ is binary intersection parity. Define

\[
K_j(w;16)=\sum_{a=0}^j(-1)^a\binom wa\binom{16-w}{j-a}.
\tag{3}
\]

Every nonzero residual class has four lifts in $E$. Summing over $P$ makes the transform zero off $E$. For an evaluation label in $E$ represented by a word of weight $w$, the four integer-coset columns are

\[
4K_2(w;16),\quad4K_4(w;16),\quad4K_6(w;16),\quad2K_8(w;16).
\tag{4}
\]

The last coefficient divides by two because a weight-eight word and its complement represent the same residual class. For the other three weights, choosing the representative of weight below eight is unique. In particular,

\[
\widehat{\mathbf1_{B_2}}(v)=
\begin{cases}
8(w-8)^2-32,&v\in E,\\
0,&v\notin E.
\end{cases}
\tag{5}
\]

The plane column is $\widehat{\mathbf1_{P_\times}}=4\mathbf1_E-1$. Finally the quadratic Gauss sum on the fourteen-dimensional plus space $R$ gives

\[
\widehat{\mathbf1_EQ}=512\mathbf1_EQ,
\qquad \widehat{\mathbf1_E}=2^{16}\mathbf1_P.
\]

Using $\mathbf1_{S_{16}}=(1-\mathbf1_E)(1+Q)/2$ and $\mathbf1_{N_{16}}=(1-\mathbf1_E)(1-Q)/2$ yields the sparse identities

\[
\begin{aligned}
\widehat{\mathbf1_{S_{16}}}
&=2^{17}\mathbf1_0-2^{15}\mathbf1_P
  +256(1-\mathbf1_E)Q,\\
\widehat{\mathbf1_{N_{16}}}
&=2^{17}\mathbf1_0-2^{15}\mathbf1_P
  -256(1-\mathbf1_E)Q.
\end{aligned}
\tag{6}
\]

Substituting $w=0,2,4,6,8$ into (4) and combining these formulas gives every entry of (2).

## Actual MacWilliams identity

Let $W_L(X,Y)$ be the orbit enumerator of an actual maximal singular $L\subset A_8^M\perp A_{16}^N$: each vector contributes the product of the variables for its coordinate orbits. Its coefficients are the actual nonnegative integer orbit counts, with each module occurring once. Poisson summation and $L=L^\perp$ give

\[
W_L(X,Y)=W_L(S_8X,S_{16}^{\mathrm F}Y).
\tag{7}
\]

The normalization is exact: $|L|=2^{5M+9N}$, the product of the local square-root orders. Total singularity also gives

\[
W_L(X,Y)=W_L(T_8X,T_{16}Y),
\]

where

\[
T_8=\operatorname{diag}(1,1,-1),\quad
T_{16}=\operatorname{diag}(1,1,-1,1,-1,1,1,-1).
\tag{8}
\]

Both local pairs satisfy $S^2=T^2=(ST)^3=1$. Over characteristic zero, the three-dimensional representation is $\mathbf1\oplus\mathrm{Std}$ and the eight-dimensional one is $2\mathbf1\oplus3\mathrm{Std}$. For example, their traces on the identity, a transposition, and a three-cycle are $(3,1,0)$ and $(8,2,-1)$.

At $(M,N)=(3,3)$, the orbit-polynomial space has dimension $\binom52\binom{10}7=1200$. The traces on its symmetric-power tensor product are $(1200,20,3)$, so its rational $S_3$-invariant subspace has dimension

\[
\frac{1200+3\cdot20+2\cdot3}{6}=211.
\tag{9}
\]

This dimension is a normalization check, not an integral divisibility result. Integer and nonnegative invariant polynomials need not be actual extension enumerators.

The exact ground count from the [full-character reduction](maximal-singular-parity.md) is

\[
C_n=[t^{2n}]W_L\bigl((1,0,t),(1,0,t,0,0,0,t^2,0)\bigr),
\qquad \dim V_n\equiv C_n\pmod4.
\tag{10}
\]

Equations (7)–(8), the vacuum coefficient, and any proved support restrictions therefore give a finite integral system for the target functional. This note supplies that exact system's local data; it does not claim that these constraints alone force $C_n\equiv0\pmod4$.

## A quadratic description of the remaining bit

There is a separate exact way to express the modulo-four obstruction. Let $f:\mathbb F_2^d\to\{0,1\}$ have Boolean algebraic normal form

\[
f=\bigoplus_I c_Ix_I,\qquad c_I\in\{0,1\},\qquad
x_I=\prod_{i\in I}x_i,
\]

and suppose its degree is at most $d-2$. Then

\[
\boxed{
\sum_xf(x)\equiv
-2\sum_{I<J,\ I\cup J=\{1,\ldots,d\}}c_Ic_J
\pmod4.}
\tag{11}
\]

Indeed, the integer lift of the XOR expression is $\sum_Ic_Ix_I-2\sum_{I<J}c_Ic_Jx_{I\cup J}$ modulo four. Each single monomial has at least two missing variables and hence sum divisible by four. A paired term contributes modulo four only when its union includes every variable. Terms involving three or more monomials already have coefficient divisible by four.

For the ground-count indicator on a maximal singular space at $(n,M,N)=(3,3,3)$, the reviewed degree bound is $40=d-2$. Distinct allowed type patterns are disjoint as subsets of $L$, so their Boolean sum is precisely the indicator whose integer weight is $C_3$. Equation (11) therefore gives an exact quadratic expression for $C_3/2$ modulo two. It is invariant under an invertible change of coordinates on $L$ because its value is the actual indicator weight. No vanishing of this quadratic expression is proved here.

## Check

Run

```sh
uv run research/lin-pei-divisibility/work/module_orbit_fourier_check.py
```

The script computes the Fourier rows by complete summation over the actual label spaces, checks the analytic Krawtchouk formulas, both finite-group relations, the invariant dimension through symmetric-power traces of the actual matrices, and (11) against direct truth-table counts for every degree-at-most-two Boolean function on four variables. The analytic proofs establish the full identities; the finite checks do not infer a general cancellation theorem.

The `macwilliams_relation` agent independently reviewed every formula and scope statement and ran the exact check successfully. It separately computed the symmetric-cube traces $(2,2,1)$ and $(10,10,3)$ on $(S,T,ST)$, confirming (9), and checked that the ground indicator meets the hypothesis of (11). Its suggested trace calculation was then incorporated into the script.
