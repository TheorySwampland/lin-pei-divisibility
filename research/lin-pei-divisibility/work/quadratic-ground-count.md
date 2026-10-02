# Quadratic ground count

The later [mixed-block completion](mixed-block-completion.md) proves $12\mid\dim V_n$ for every actual mixed $U_8/U_{16}$ extension, with no block-count or parity restriction. The scope and intermediate gaps described below belong to this earlier argument; they are no longer gaps in mixed-family divisibility.

The [entry](../ENTRY.md), fixed problem, current status, and Markdown skill were read before this note. The reviewed [ground-count reduction](maximal-singular-parity.md) and [global parity theorem](ground-count-cancellation.md) remain unchanged. This note proves an additional divisibility theorem for an entire class of ground-space patterns and gives an exact finite computation for specified maximal singular extension spaces. It does not settle four-divisibility for every mixed extension.

## Reviewed pattern theorem

Let $L$ be a maximal totally singular subspace for a holomorphic extension of

\[
U_8^{\otimes M}\otimes U_{16}^{\otimes N},\qquad M+2N=3n,
\qquad\dim L=15n-N.
\]

Use the actual module types $Z_8,B_8,Z_{16},S_{16},B_{16}$ from the reviewed character table. Fix a ground-weight-$n$ type pattern containing **no** $B_{16}$ coordinate. Let $a$ count its $S_{16}$ coordinates and $c$ its $B_8$ coordinates. Then $2a+c=2n$. Its exact number $C$ of vectors in $L$ satisfies

\[
\boxed{
2^{\max\{0,\lceil(n+N-2a+2)/2\rceil\}}\mid C.
}
\tag{1}
\]

This is a statement about every specified pattern and every actual maximal singular space, with no restriction such as $N\le n+2$. It uses a bound for simultaneous quadratic equations, instead of the degree of their product indicator.

Since $a\le\min(n,N)$, the exponent in (1) is at least $\lceil(|n-N|+2)/2\rceil$. Consequently:

* If $N\ne n$, the complete contribution of all patterns without a $B_{16}$ coordinate vanishes modulo four. The remaining ground-count obstruction is supported on patterns containing at least one $B_{16}$ coordinate.
* If $N=n$, the same conclusion holds except possibly for the one type assignment in which every $U_{16}$ coordinate has type $S_{16}$ and every $U_8$ coordinate is vacuum. Indeed, the exponent in (1) is then $n-a+1$, which is at least two unless $a=n$.

These reductions hold for all block counts and all maximal singular extensions. They do not assert that the patterns containing $B_{16}$ have vanishing total modulo four.

## Quadratic zero count

Suppose $Q_1,\ldots,Q_s$ are polynomials of degree at most two on $\mathbb F_2^r$, with prescribed values $\epsilon_1,\ldots,\epsilon_s$. The number of simultaneous solutions is divisible by

\[
2^{\max\{0,\lceil r/2\rceil-s\}}.
\tag{2}
\]

Indeed, Fourier expansion of the equations gives

\[
\#\{Q_i=\epsilon_i\}
=2^{-s}\sum_{\lambda\in\mathbb F_2^s}
(-1)^{\lambda\cdot\epsilon}
\sum_{x\in\mathbb F_2^r}(-1)^{\sum_i\lambda_iQ_i(x)}.
\]

For any quadratic polynomial, its polar form has even rank $2t\le r$. Its Gauss sum is either zero or has magnitude $2^{r-t}$, by symplectic normal form and summation over the radical. Every inner sum is therefore divisible by $2^{\lceil r/2\rceil}$, including the zero polynomial. Dividing by $2^s$ proves (2) whenever that exponent is nonnegative; integrality gives the remaining cases. Constants and linear terms are allowed throughout.

## Proof of the pattern theorem

First restrict to the subspace where all vacuum coordinates vanish. Only $a$ factors of dimension eighteen and $c$ factors of dimension ten remain active. The dimension of this subspace is at least

\[
(15n-N)-\bigl(18(N-a)+10(M-c)\bigr)
=18a+10c-(15n-N)
=5n+N-2a.
\tag{3}
\]

For an active $U_{16}$ coordinate, the type $S_{16}$ conditions are $q_i=0$ and $(x_i,y_i)\ne(0,0)$. Apply inclusion–exclusion to these $a$ exclusions. A term indexed by a subset of the active coordinates imposes at most $2a$ additional linear equations. Its underlying linear subspace has dimension at least

\[
r_0=5n+N-4a.
\tag{4}
\]

There remain $a$ prescribed zero values for the $S_{16}$ quadratic forms and $c$ prescribed one values for the $B_8$ forms. Their sum is zero on $L$, and $c=2n-2a$ is even. Hence one equation is redundant. There is at least one active coordinate since $n>0$, so at most

\[
s=a+c-1=2n-a-1
\tag{5}
\]

quadratic equations remain. Apply (2) to each inclusion–exclusion term. Equations (4)–(5) give the exponent

\[
\left\lceil\frac{r_0}{2}\right\rceil-s
=\left\lceil\frac{n+N-2a+2}{2}\right\rceil.
\]

Every term has the divisibility in (1), and therefore so does their signed sum. This proves the theorem. If the displayed exponent is positive then the dimension lower bound used in (2) is automatically sufficient; when it is nonpositive, the assertion is simply integrality.

## Charge-72 consequence

For $(n,M,N)=(3,1,4)$, the exact modulo-four ground count has precisely four type-count families:

| $(a,b,c)$ | Pattern description | Number of choices of positions |
| --- | --- | --- |
| $(2,2,0)$ | $Z_8$, two $S_{16}$ and two $B_{16}$ | $6$ |
| $(3,0,0)$ | $Z_8$, three $S_{16}$ and one $Z_{16}$ | $4$ |
| $(1,3,1)$ | $B_8$, one $S_{16}$ and three $B_{16}$ | $4$ |
| $(2,1,1)$ | $B_8$, two $S_{16}$, one $B_{16}$ and one $Z_{16}$ | $12$ |

Here $a,b,c$ count $S_{16},B_{16},B_8$ as before. Formula (1) proves that **each** of the four position patterns in the second row contributes a multiple of four. Equivalently, the remaining obstruction is exactly

\[
\boxed{
\dim V_3\equiv C_{220}+C_{131}+C_{211}\pmod4,
}
\tag{6}
\]

where each $C$ is the sum over all choices of positions in that row. No claim is made that any of the three remaining sums vanishes modulo four for arbitrary $L$.

The original Boolean product estimate supplied only parity for the second row. In the present proof the vacuum restrictions leave dimension at least thirteen; after the three possible pairs of linear equations in inclusion–exclusion, at least seven variables remain, with only two independent quadratic equations. Their solution count is divisible by four by (2).

## Realized balanced exception

The exceptional type assignment when $N=n$ cannot be removed from the theorem. At $(n,M,N)=(3,3,3)$ there is an actual maximal singular extension for which its count is

\[
\boxed{594\equiv2\pmod4.}
\tag{7}
\]

This is an individual pattern count, not the full constant coefficient of the VOA character.

Let $F=\mathbb F_8$, choose $\alpha\in F\setminus\mathbb F_2$, and write $\operatorname{Tr}:F\to\mathbb F_2$ for the field trace. On the six-dimensional space $F^2$ consider

\[
q_1(u,v)=\operatorname{Tr}(uv),\qquad
q_2(u,v)=\operatorname{Tr}(\alpha uv),\qquad
q_3(u,v)=\operatorname{Tr}((1+\alpha)uv).
\tag{8}
\]

Each is a nondegenerate hyperbolic form: its polar pairing is nondegenerate, and $F\oplus0$ is a three-dimensional totally singular subspace. Their sum is zero. Each therefore admits an isometric embedding $\phi_i$ into the plus-type residual space $R_i$ of dimension fourteen. The diagonal image

\[
W_0=\{(\phi_1(u,v),\phi_2(u,v),\phi_3(u,v)):(u,v)\in F^2\}
\subset R_1\oplus R_2\oplus R_3
\]

is a six-dimensional totally singular subspace. Inside $A_{16}^3$, enlarge it by the six $x_i,y_i$ coordinate directions, leaving every $p_i$ coordinate zero. This gives a totally singular subspace $W$ of dimension twelve.

The quotient $W^\perp/W$ is a nondegenerate plus-type quadratic space of dimension $54-24=30$, hence isometric to $A_8^3$. Diagonal gluing along an isometry produces a maximal totally singular

\[
L\subset A_8^3\oplus A_{16}^3,\qquad
\dim L=42,\qquad L\cap A_{16}^3=W.
\tag{9}
\]

The audited simple-current correspondence therefore realizes $L$ by an actual strongly rational holomorphic framed VOA at central charge 72.

For the type assignment in question, all $U_8$ coordinates vanish, so only $W$ contributes. Each $U_{16}$ coordinate has type $S_{16}$ exactly when its local quadratic value is zero and $(x_i,y_i)\ne(0,0)$. The latter choices give $3^3$. The first two trace conditions in (8) imply the third. If $u=0$, all eight values of $v$ work; for each of the seven nonzero values of $u$, two independent trace equations leave two values of $v$. Thus the exact count is

\[
3^3(8+7\cdot2)=594,
\]

as asserted. The [explicit construction check](balanced_ground_example.py) supplies the embeddings, extends $W$ to a full rank-42 singular basis, and checks the pattern count by enumerating all 4096 vectors of $W$. No claim is made about failure of the full count for this VOA. The example establishes the need to retain cancellation between type patterns.

## Exact extension computation

The new [exact count program](ground_count_exact.py) computes all four rows for a specified maximal singular $L\subset A_8\oplus A_{16}^4$. Its steps are finite and exhaustive for that $L$:

* Construct a Witt basis of the actual quadratic module space. A symmetric matrix with zero diagonal specifies a singular graph of dimension 41. Orthogonal transvections can move it out of this graph chart. The program checks every basis vector and every pair for singularity.
* Use the actual coordinates $q_R(z)=\lceil\operatorname{wt}(z)/2\rceil\bmod2$ on each fourteen-dimensional residual space and $q_{16}=q_R+p_1x+p_2y$. The $B_{16}$ labels are exactly $x=y=0$, arbitrary $(p_1,p_2)$, and residual weights $1,2,13,14$, giving 480 labels. The other two surviving local predicates are evaluated directly.
* For each type pattern, fix its vacuum coordinates and its $B_{16}$ labels. Linear elimination yields either no vector of $L$ or the complete affine fiber. With three $B_{16}$ positions, a table of pair syndromes avoids looping over inconsistent triples. Every vector in each surviving fiber is tested for its remaining $S_{16}$ and $B_8$ conditions.

The maximal-singular extension correspondence and positivity of the actual modules are the previously audited hypotheses in [mixed-block-filtration.md](mixed-block-filtration.md), based on [Lam–Shimakura](https://arxiv.org/html/1010.5303) and [van Ekeren–Möller–Scheithauer](https://arxiv.org/html/1507.08142). Thus a failing count from this program, after independent verification of its specified $L$, would give an actual VOA counterexample, not merely a formal character. None has been found in the computations recorded here.

For the deterministic default construction, including twenty transvections, the first three specified spaces have counts

| Seed | $C_{220}$ | $C_{300}$ | $C_{131}$ | $C_{211}$ | Total |
| --- | --- | --- | --- | --- | --- |
| $0$ | $12228$ | $3452$ | $19644$ | $25048$ | $60372$ |
| $1$ | $12240$ | $3488$ | $19452$ | $25340$ | $60520$ |
| $2$ | $12076$ | $3492$ | $19500$ | $25352$ | $60420$ |

These are exact counts for those spaces; they are not evidence sufficient to infer a universal theorem. Position-pattern counts can be two modulo four in the first row, so a proof cannot require every individual pattern to have four-divisibility.

The program also compares its elimination algorithm with direct enumeration on a smaller totally singular test space, where the answer is 90. This smaller space is not maximal and is not a holomorphic extension. It verifies that the counting procedure does not assume the desired divisibility. A further check evaluates simultaneous affine quadratic equations in seven variables and confirms the elementary Gauss-sum lemma in its first relevant dimension.

## Remaining issue

The new theorem removes the second row from the first unresolved mixed odd-$n$ case, but equation (6) is still open for arbitrary maximal singular $L$. The script gives an exact way to investigate individual extension spaces; it cannot replace a universal argument.

A separate provisional translation argument was discarded: adding an element of the distinguished plane subgroup preserves the total quadratic value, but can change individual $S_{16}$ quadratic values. Treating all those types as individually invariant would give an unjustified four-divisibility criterion. No such criterion is asserted here.

The focused independent reviewer passed the quadratic Gauss-sum bound, the uniform corollary, and the exact computation algorithm. It reproduced the three specified maximal-space totals, checked the rank and singularity of their bases, independently recovered the smaller test count 90, and used a separate coordinate-kernel elimination to obtain the four seed-zero $C_{300}$ position counts $876,864,852,860$. It also independently constructed the $\mathbb F_8$ embeddings, checked all 4096 vectors of $W$ for singularity, and verified the realized exceptional count 594. No correction was required.
