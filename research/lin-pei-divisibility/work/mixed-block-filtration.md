# Mixed block filtration

The later [mixed-block completion](mixed-block-completion.md) proves $12\mid\dim V_n$ for every actual mixed $U_8/U_{16}$ extension, with no block-count or parity restriction. The scope and intermediate gaps described below belong to this earlier argument; they are no longer gaps in mixed-family divisibility.

The full [entry](../ENTRY.md), the new [incidence](isotropic-incidence.md) and [cutoff](isotropic-cutoff.md) records, and the Markdown skill were read on 2026-09-29. This note extends the reviewed [Reed–Muller block theorem](reed-muller-extension.md) to an additional standard framed block. It also gives an actual quadratic-module obstruction to strengthening the same filtration merely by imposing total singularity. The exact VOA class remains that in [the problem](../input/problem.md).

## Result

Put

\[
U_8=V_{\sqrt2E_8}^{+},\qquad U_{16}=V_{\sqrt2D_{16}^{+}}^{+}.
\]

Let $M,N\ge0$, $M+2N=3n>0$, and let $V$ be any holomorphic simple-current extension of $U_8^{\otimes M}\otimes U_{16}^{\otimes N}$. Write $Z_V=P_V(j)$. Then

\[
\boxed{v_2(P_V(0))\ge\max\{0,\lceil(n-N)/2\rceil\}.}
\tag{1}
\]

Therefore, with $b=\min\{3,\max\{0,\lceil(n-N)/2\rceil\}\}$,

\[
3\cdot2^b\mid\dim V_n.
\tag{2}
\]

In particular, the full Lin–Pei target holds when $n$ is odd and $N\le n-3$, or when $n\equiv2\pmod4$ and $N\le n-1$. For $4\mid n$, the framed factor three already suffices without a restriction on $N$. The established $n=1$ theorem applies separately. This covers mixed extensions coupling the two types of block, rather than only tensor products of satisfying holomorphic VOAs.

When $N\le n-5$, the stronger divisor in (2) is 24.

The extra factor two in every individual $U_{16}$ elliptic character cannot simply be extracted before applying the Boolean filtration. This extraction fails even after restricting the product to a totally singular subspace of the actual mixed module group. Thus adding a multiple of the total quadratic form to a polynomial representative cannot repair that particular strengthening. This is a limitation of the filtration method, not a failure of divisibility of an actual VOA.

## Actual module space

The module spaces of $U_8$ and $U_{16}$ are nonsingular plus-type quadratic spaces $A_8,A_{16}$ over $\mathbb F_2$, of dimensions ten and eighteen. Their modules are self-dual simple currents. The needed module information is in [Lam–Shimakura, Proposition 3.1, Lemmas 3.3 and 3.6, and Table 3](https://arxiv.org/html/1010.5303). All nonvacuum modules have positive lowest weight.

The actual mixed extension is therefore specified by a maximal totally singular subspace

\[
L\subset A_8^M\oplus A_{16}^N,
\qquad \dim L=5M+9N.
\tag{3}
\]

Conversely every such subspace gives an actual strongly rational holomorphic extension, by the positive pointed isotropic-extension theorem [van Ekeren–Möller–Scheithauer, Theorem 4.2](https://arxiv.org/html/1507.08142). Both constituents are framed, so all these extensions are framed. The arbitrary multiplicities in a formal incidence test are absent: each module of $L$ occurs once, with its actual character.

## Local elliptic character

Let $\omega=(-1+\sqrt{-3})/2$, put $u=1+2\omega=\sqrt{-3}$, and evaluate at $\tau=\omega$. Let $\beta$ denote the nonzero singular $U_8$ character at this point. The preceding block theorem gives

\[
\beta^3=2^{-7},\qquad
\chi_{U_8,v}(\omega)=\beta f_8(v),\qquad
f_8(v)=1+2\omega q_8(v)-32\mathbf1_{v=0}.
\tag{4}
\]

For $U_{16}$, the corresponding normalization is

\[
\chi_{U_{16},v}(\omega)=\beta^2 f_{16}(v).
\]

The eight module orbits from Table 3 give the following values. In the integer-coset rows, $w$ is the weight of the even binary coset word, taken modulo its complement.

| Module type | $q_{16}$ | $f_{16}$ |
| --- | --- | --- |
| Vacuum | $0$ | $962$ |
| Three nonzero vectors in the distinguished singular plane | $0$ | $-62$ |
| Integer coset, $w=2$ | $1$ | $-30u$ |
| Integer coset, $w=4$ | $0$ | $-14$ |
| Integer coset, $w=6$ | $1$ | $2u$ |
| Integer coset, $w=8$ | $0$ | $2$ |
| Remaining singular module | $0$ | $-2$ |
| Remaining nonsingular module | $1$ | $2u$ |

Here is a derivation of the numerical values, including the phase. Set $A=\theta_3(2\tau)$, $B=\theta_2(2\tau)$, $C=\theta_4(2\tau)$, and $G=\eta(\tau)^8/\eta(2\tau)^8$. At $\omega$,

\[
\frac{C^8}{\eta^8}=G,\qquad
\frac{A^4+B^4}{C^4}=\frac{\sqrt3}{2},\qquad
\frac{A^4B^4}{C^8}=-\frac1{16},\qquad
\frac{A^2B^2}{C^4}=-\frac i4.
\tag{5}
\]

The first identity is the standard theta–eta product, and the middle two follow from $A^4=B^4+C^4$ and $E_4(2\omega)/\eta(\omega)^8=15G/16$. The last sign is fixed by $2\omega=-1+i\sqrt3$: $A,C$ are positive real, while $B=e^{-\pi i/4}\theta_2(i\sqrt3)$. It is essential to keep this phase.

For $0<w<16$, an integer-coset character is

\[
\frac{A^{16-w}B^w+A^wB^{16-w}}{4\eta^{16}}.
\tag{6}
\]

Since $\beta^2=G^2/1024$, substituting (5) in (6) gives $-30u,-14,2u,2$ for $w=2,4,6,8$. For the vacuum and minus modules, the lattice trace is

\[
\frac12\left(\frac{E_4(2\tau)^2}{\eta^{16}}\pm G^2\right),
\]

which gives $962$ and $-62$. The other two vectors of the distinguished plane have the minus-module character by the stated orbit table. Finally the rank-sixteen twisted oscillator characters are the even and odd products of the rank-eight twisted oscillator characters, giving $\beta^2+u^2\beta^2=-2\beta^2$ and $2u\beta^2$. Table 3 identifies the remaining untwisted half-integer-coset characters with these orbits.

## Boolean representative

There is a distinguished totally singular plane $P\subset A_{16}$ consisting of the vacuum and the three modules in the second row. Its perpendicular space $E=P^\perp$ consists of the integer-coset modules. The quotient $E/P$ identifies with the fourteen-dimensional quadratic space

\[
R=\mathcal E_{16}/\langle\mathbf1\rangle,
\qquad q_R(c)=|c|/2\pmod2,
\tag{7}
\]

where $\mathcal E_{16}$ is the binary even-weight code. This follows directly from the lattice representatives and pairings in Lam–Shimakura, equations (3.1), Proposition 3.1, and Lemma 3.2. The integer lattice cosets give $E$; the quotient removes the sign and the integer-offset labels.

Choose an orthogonal decomposition $A_{16}=R\perp H\perp H$ with coordinates $z_1,\ldots,z_{14},p_1,p_2,x,y$, where $E$ is defined by $x=y=0$ and $P$ is spanned by $p_1,p_2$. A representative of $c\in R$ is

\[
c=(z_1,\ldots,z_{14},\textstyle\sum_jz_j,0),
\]

where the penultimate coordinate is the binary parity. Thus its weight is $2\lceil |z|/2\rceil$, and

\[
q_{16}=q_R(z)+p_1x+p_2y,\qquad
q_R(z)=\lceil|z|/2\rceil\pmod2.
\tag{8}
\]

Define the function $h:R\to\mathbb Z[\omega]$ by its value on a representative of weight $2r$:

\[
(h_0,h_1,\ldots,h_8)=(-15,-8u,-3,0,1,0,-3,-8u,-15).
\tag{9}
\]

The symmetry under $r\mapsto8-r$ makes this well-defined on the quotient. The local character table is exactly the Boolean-function identity

\[
\boxed{
f_{16}=-2+4(1+\omega)q_{16}
+4\mathbf1_Eh+1024\mathbf1_{\{0\}}.
}
\tag{10}
\]

Here $q_{16}$ is its zero-or-one integer lift. Formula (10) retains all eight actual module characters.

## Filtration calculation

Use the condition from the preceding block proof: a multilinear Boolean polynomial satisfies $\mathcal F$ if its degree-$d$ coefficient is in $2^{\lceil d/2\rceil}\mathbb Z[\omega]$. Products and arbitrary binary-linear substitutions preserve $\mathcal F$. A sum over $m$ independent Boolean variables is then divisible by $2^{\lceil m/2\rceil}$.

The function $2h$ satisfies $\mathcal F$ on its fourteen variables. Because it is symmetric in the $z_j$, the coefficient of a degree-$d$ monomial of $h$ is

\[
H_d=\sum_{j=0}^d(-1)^{d-j}\binom dj h_{\lceil j/2\rceil}.
\tag{11}
\]

The exact coefficient pairs in the basis $(1,\omega)$ are:

| $d$ | $H_d$ | $v_2(H_d)$ |
| --- | --- | --- |
| $0$ | $-15$ | $0$ |
| $1$ | $7-16\omega$ | $0$ |
| $2$ | $-7+16\omega$ | $0$ |
| $3$ | $12$ | $2$ |
| $4$ | $-22-32\omega$ | $1$ |
| $5$ | $40+80\omega$ | $3$ |
| $6$ | $-72-144\omega$ | $3$ |
| $7$ | $128+224\omega$ | $5$ |
| $8$ | $-224-320\omega$ | $5$ |
| $9$ | $384+432\omega$ | $4$ |
| $10$ | $-640-560\omega$ | $4$ |
| $11$ | $1024+704\omega$ | $6$ |
| $12$ | $-1536-864\omega$ | $5$ |
| $13$ | $2048+1024\omega$ | $10$ |
| $14$ | $-2048-1024\omega$ | $10$ |

In every row $1+v_2(H_d)\ge\lceil d/2\rceil$, proving the claim for $2h$. Consequently $4\mathbf1_Eh=(2\mathbf1_E)(2h)$ satisfies $\mathcal F$: the factor $2\mathbf1_E=2(1-x)(1-y)$ has degree at most two. The quadratic term in (10) satisfies $\mathcal F$ by the Boolean lift of a quadratic polynomial, and $1024\mathbf1_{\{0\}}$ has degree at most eighteen with every coefficient divisible by $2^{10}$. Thus

\[
\boxed{f_{16}\in\mathcal F.}
\tag{12}
\]

For an actual mixed extension (3), its elliptic specialization is

\[
P_V(0)=2^{-7n}\sum_{v\in L}
\prod_{i=1}^Mf_8(v_i)\prod_{j=1}^Nf_{16}(v_j).
\tag{13}
\]

Restricting the product to the $5M+9N=15n-N$ variables of $L$ and summing gives valuation at least $\lceil(15n-N)/2\rceil-7n=\lceil(n-N)/2\rceil$. The sum is an integer in $\mathbb Z[\omega]$, and $P_V(0)$ is an ordinary integer. The integral intersection and the already established constant-term congruence modulo 24 now prove (1)–(2).

## What local singularity repairs

The function $g_{16}=f_{16}/2$ does not satisfy $\mathcal F$ on $A_{16}$. For example, the coefficient of $xyz_1$ in (10), after division by two, is $-498-32\omega$, divisible by two but not four. Degree three requires divisibility by four. The quadratic term has no such monomial; the displayed coefficient combines $2H_1$ and the degree-three term of $512\mathbf1_{\{0\}}$.

Nevertheless $g_{16}$ does satisfy $\mathcal F$ after restriction to any totally singular subspace of $A_{16}$. To prove this, extend that subspace to a maximal singular $J$, of dimension nine, and put $r=\dim(J\cap P)$. Then $J_0=J\cap E$ has codimension $2-r$ in $J$, and its image in $R$ is a maximal singular subspace of dimension seven.

The inverse image of this seven-dimensional subspace in $\mathcal E_{16}$ is a doubly even self-dual binary code $B$ of length sixteen. On $B/\langle\mathbf1\rangle$,

\[
h=1-4\left(\frac{|c|}{4}\pmod2\right)-16\mathbf1_{c=0}.
\tag{14}
\]

The weight-divided-by-four function on a doubly even code has Boolean degree at most three: its successive polarizations are the intersection size divided by two and the triple-intersection parity. An integer lift of a Boolean polynomial of degree at most three has degree-$d$ coefficient divisible by $2^{\lceil d/3\rceil-1}$ for $d>0$. For $1\le d\le7$, multiplication by four gives the required $2^{\lceil d/2\rceil}$. The last term in (14) also has the required divisibility. Thus $h|_{J_0}$ satisfies $\mathcal F$.

On $J$, the quadratic term vanishes and

\[
g_{16}|_J=-1+2\mathbf1_{J_0}h+512\mathbf1_{\{0\}}.
\]

Extend $h|_{J_0}$ to $J$ by ignoring complementary coordinates. Since $J_0$ has codimension at most two, $2\mathbf1_{J_0}$ satisfies $\mathcal F$. This proves the claimed local restoration, and linear restriction gives it on every smaller singular subspace.

## Total singularity does not restore the product filtration

The projections of the actual global $L$ to its individual factors need not be totally singular. This distinction is essential, even for one block of each type.

In $A_{16}$ choose the three-dimensional subspace with coordinates $x,y,z_1=z$ free and all other coordinates zero. Its quadratic form is $q_{16}=z$. In $A_8$ choose a nonsingular vector $a$ and independent singular vectors $b,c$, all mutually orthogonal, with $b,c$ perpendicular to $a$. Such vectors exist in the plus-type ten-dimensional space: take $a=e_1+f_1$, $b=e_2$, $c=e_3$ in hyperbolic coordinates. Then

\[
T=\{(v_{16}(x,y,z),\ za+xb+yc):x,y,z\in\mathbb F_2\}
\subset A_{16}\oplus A_8
\tag{15}
\]

is totally singular, since both local quadratic values are $z$.

Restrict $g_{16}f_8$ to $T$. The actual local character table gives:

| $(x,y,z)$ | $g_{16}f_8$ |
| --- | --- |
| $(0,0,0)$ | $481(-31)=-14911$ |
| $(x,y,0)$ with $(x,y)\ne(0,0)$ | $-1$ |
| $(0,0,1)$ | $(-15u)u=45$ |
| $(x,y,1)$ with $(x,y)\ne(0,0)$ | $u^2=-3$ |

The degree-three coefficient is therefore

\[
\boxed{14958\equiv2\pmod4.}
\tag{16}
\]

Thus the normalized product fails $\mathcal F$ on a totally singular subspace. Every such $T$ extends to a maximal totally singular $L\subset A_{16}\oplus A_8$, and this $L$ gives an actual central-charge-24 extension by (3). If the product satisfied $\mathcal F$ on every actual maximal extension, its restriction to $T$ would do so, contradicting (16).

The same argument excludes repairing this product by adding a Boolean polynomial vanishing on the total singular locus, including a multiple of the total quadratic form. Its values on $T$ would remain unchanged, and a Boolean function has a unique multilinear representative. This does not exclude stronger divisibility after summing over $L$, a different filtration, or a different reorganization of the character. In fact these actual central-charge-24 extensions satisfy the full target by the established theorem.

## Verification

The new [exact check](mixed_block_check.py) reconstructs all fifteen coefficients (11), checks all $2^{18}$ multilinear coefficients of (10), and verifies the local and globally singular obstruction coefficients. The fixed finite table certifies a local identity; the arbitrary-$M,N$ extension theorem follows from filtration stability and (13), not from a search over extensions.

An initial exploratory choice of the sign in the last identity of (5) gave incorrect signs for the $w=2,6$ characters. Direct theta evaluation and the transformation of $\theta_2$ at $2\omega=-1+i\sqrt3$ fixed the phase before the theorem or obstruction entered independent review. All formulas and computations in this note use the corrected values.

The `reed_muller_review` agent independently audited the final version and found no substantive objection. It checked all eight local character values and phases by direct theta and twisted-oscillator products at eighty-digit precision, with discrepancy below $7\cdot10^{-76}$. It verified the fusion-linear coordinates from the primary lattice representatives and pairings, the arbitrary mixed extension scope of the EMS theorem, the local filtration and its exact check, the singular-restriction restoration, and the totally singular mixed obstruction. The complete exact script passed in the independent run. The result and the method limitation above are therefore both independently reviewed.
