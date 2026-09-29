# Reed–Muller extension

The full [entry](../ENTRY.md), the current [status](status.md), and the Markdown skill were read for this investigation on 2026-09-29. This note uses the exact VOA class and normalization in [the problem](../input/problem.md). It concerns actual holomorphic extensions of tensor powers of $U=V_{\sqrt2E_8}^{+}$, including every realized relative twist with support code $\operatorname{RM}(1,4)^{\oplus3n}$ from [the sign-family note](framed-sign.md).

## Result

Let $V$ be any holomorphic simple-current extension of $U^{\otimes3n}$, and write $Z_V=P_V(j)$. Then

\[
\boxed{2^{\lceil n/2\rceil}\mid P_V(0).}
\tag{1}
\]

Consequently,

\[
3\cdot2^{\min\{3,\lceil n/2\rceil\}}\mid\dim V_n.
\tag{2}
\]

For every $n\ge2$, this proves the full Lin–Pei target. The case $n=1$ is supplied by the established central-charge-24 theorem, so every VOA in this extension family satisfies the target. In particular, every realized bilinear twist for $D=\operatorname{RM}(1,4)^{\oplus3n}$ satisfies it. The result also covers extensions with support codes properly contained in that code.

The new input is an elementary divisibility lemma for Boolean polynomials, applied to the actual finite quadratic module space. No classification of its maximal singular subspaces or averaging over the twist family is needed.

## Actual extension parameter

The irreducible $U$-modules form a nonsingular quadratic space $(A,q)$ of plus type and dimension ten over $\mathbb F_2$. The automorphism group acts as the full orthogonal group. Thus there are three module characters: $a$ for the vacuum, $b$ for a nonzero singular vector, and $c$ for a nonsingular vector. Their lowest weights and top dimensions are respectively $(0,1),(1,8),(1/2,1)$. These facts and the extension statement below are [Lam–Shimakura, Lemma 3.3 and Proposition 4.2](https://arxiv.org/html/1010.5303).

For arbitrary $k$, every maximal totally singular subspace $L\subset A^k$ gives an actual holomorphic extension, with

\[
\dim L=5k,\qquad
Z_L=\sum_{v\in L}\prod_{i=1}^k\chi_{v_i},
\qquad
\chi_0=a,\quad\chi_{v\ne0,q(v)=0}=b,\quad\chi_{q(v)=1}=c.
\tag{3}
\]

The proposition explicitly allows arbitrary $k$. The constituent $U$ is framed, so every extension in (3) is framed. The fixed Reed–Muller family has code VOA $U^{\otimes k}$, and its graph extensions are among these maximal singular subspaces.

## Elliptic specialization

Let $\rho=(-1+\sqrt{-3})/2$ and let $\omega=\rho$, viewed as an algebraic integer. At $\tau=\rho$, the three local characters satisfy

\[
a=-31b,\qquad c=(1+2\omega)b,\qquad b^3=2^{-7}.
\tag{4}
\]

Here is a derivation retaining the normalization. Put

\[
F=\frac{E_4(2\tau)}{\eta(\tau)^8},\qquad
G=\frac{\eta(\tau)^8}{\eta(2\tau)^8}.
\]

The lattice involution trace gives $a=(F+G)/2$ and $b=(F-G)/2$. A maximal singular five-dimensional subspace of $A$ gives the central-charge-eight $E_8$ extension, so

\[
a+31b=\frac{E_4(\tau)}{\eta(\tau)^8}.
\tag{5}
\]

At $\rho$ this vanishes, hence $F=15G/16$ and $b=-G/32$. The usual level-two identity

\[
t=\left(\frac{\eta(\tau)}{\eta(2\tau)}\right)^{24},
\qquad j=\frac{(t+256)^3}{t^2}
\tag{6}
\]

gives $G^3=t(\rho)=-256$, and therefore $b^3=1/128$. Identity (6) can also be verified directly: both sides are level-two modular functions with the same principal parts at the two cusps; their constant terms agree at infinity.

The collapsed $S$-matrix and the non-scalar part of $T$ are

\[
S=\frac1{32}
\begin{pmatrix}
1&527&496\\
1&15&-16\\
1&-17&16
\end{pmatrix},
\qquad T=e^{-2\pi i/3}\operatorname{diag}(1,1,-1).
\tag{7}
\]

The entries follow by summing $32^{-1}(-1)^{\langle v,w\rangle}$ over the three orthogonal orbits. Since $ST$ fixes $\rho$, its second row gives $(-b+c)/2=\omega b$, proving the middle identity in (4). Choosing the other elliptic point replaces $\omega$ by its conjugate and does not affect the argument.

For $k=3n$, define the integral orbit enumerator

\[
W_L(X,Y,Z)=\sum_{v\in L}X^{\#\{i:v_i=0\}}
Y^{\#\{i:v_i\ne0,q(v_i)=0\}}
Z^{\#\{i:q(v_i)=1\}}.
\]

Then (3)–(4) give the exact formula

\[
P_L(0)=2^{-7n}W_L(-31,1,1+2\omega).
\tag{8}
\]

The numerator is an ordinary integer: total singularity implies that the number of nonsingular coordinates is even, and $(1+2\omega)^2=-3$.

## Boolean divisibility lemma

Work in the ring of Boolean polynomials

\[
R_m=\mathbb Z[\omega][z_1,\ldots,z_m]/(z_i^2-z_i).
\]

Every element has a unique multilinear representative $\sum_S c_Sz_S$. Say it satisfies condition $(\ast)$ if

\[
c_S\in2^{\lceil|S|/2\rceil}\mathbb Z[\omega]
\quad\text{for every }S.
\tag{9}
\]

The following three properties hold.

* Sums and products of polynomials satisfying $(\ast)$ again satisfy $(\ast)$. For products, the degree of a reduced monomial is at most the sum of the original degrees.
* Substitution of arbitrary $\mathbb F_2$-linear forms for the variables preserves $(\ast)$, where a linear form is evaluated as its $\{0,1\}$-valued parity polynomial. Indeed, the degree-$e$ term of a parity polynomial has coefficient divisible by $2^{e-1}$. A substituted degree-$d$ monomial therefore has each term of unreduced total degree $E\ge d$ divisible by $2^{\lceil d/2\rceil+E-d}$, which is divisible by $2^{\lceil E/2\rceil}$. Boolean reduction can only lower the degree. Zero forms simply remove the term.
* If $f\in R_m$ satisfies $(\ast)$, then

    \[
    \boxed{\sum_{z\in\mathbb F_2^m}f(z)
    \in2^{\lceil m/2\rceil}\mathbb Z[\omega].}
    \tag{10}
    \]

    To prove this, sum each monomial separately. A degree-$d$ monomial has sum $2^{m-d}$, so its contribution is divisible by $2^{m-d+\lceil d/2\rceil}=2^{m-\lfloor d/2\rfloor}$, and this exponent is at least $\lceil m/2\rceil$.

These are exact polynomial statements, valid for arbitrarily many variables. They are not estimates from a finite enumeration.

## Quadratic-module application

Choose hyperbolic coordinates on $A$:

\[
q(x_1,y_1,\ldots,x_5,y_5)=\sum_{j=1}^5x_jy_j\pmod2.
\]

The local elliptic weight, as a function on the ten Boolean coordinates, is

\[
f(v)=
\begin{cases}
-31,&v=0,\\
1,&v\ne0,\ q(v)=0,\\
1+2\omega,&q(v)=1,
\end{cases}
\qquad
f=1+2\omega q-32\mathbf1_{\{0\}}.
\tag{11}
\]

This polynomial satisfies $(\ast)$. Indeed, the Boolean integer lift of $q$ is

\[
q=\sum_{\varnothing\ne J\subset\{1,\ldots,5\}}
(-2)^{|J|-1}\prod_{j\in J}x_jy_j.
\tag{12}
\]

After multiplication by $2\omega$, a degree-$2|J|$ term is divisible by $2^{|J|}$. Also

\[
32\mathbf1_{\{0\}}=32\prod_{j=1}^5(1-x_j)(1-y_j)
\]

has degree at most ten and every coefficient divisible by $2^5$, which is sufficient for (9).

The product $\prod_{i=1}^k f(v_i)$ satisfies $(\ast)$ in $10k$ variables. Parametrize the actual maximal singular subspace $L$ linearly by $5k$ independent Boolean variables. Linear-substitution stability and (10) now give

\[
\boxed{
W_L(-31,1,1+2\omega)
\in2^{\lceil5k/2\rceil}\mathbb Z[\omega].}
\tag{13}
\]

Because this value is an integer, its divisibility holds in $\mathbb Z$: $\mathbb Z\cap2^a\mathbb Z[\omega]=2^a\mathbb Z$. For $k=3n$, substitute (13) into (8):

\[
v_2(P_L(0))\ge\lceil15n/2\rceil-7n=\lceil n/2\rceil.
\]

This proves (1), including the convention that the valuation of zero is infinite. The previous [framed trace result](framed-arithmetic.md) gives $3\mid\dim V_n$, and [constant-term reduction](modular-route.md) gives $\dim V_n\equiv P_V(0)\pmod{24}$. Together these prove (2).

## Scope

For odd $n\ge3$, the exponent in (1) is at least two; for $n\equiv2\pmod4$, it is at least one. When $4\mid n$, the framed factor three was already sufficient. The remaining $n=1$ case is covered by the unconditional theorem recorded in [the literature audit](literature-audit.md). Thus the full target holds for every member of this actual family at every central charge $24n$.

For $n\ge5$, (2) gives the stronger divisor $24$. At $n=3,4$, it gives $12$, and at $n=2$ it gives $6$. The valuation proof itself gives only $6$ at $n=1$; the separate central-charge-24 theorem supplies the required extra factor two there.

This does not prove the target for arbitrary triply even support codes: the ten-dimensional local pointed module space, its three-character collapse, and its local Boolean polynomial are specific structural inputs. It proves all twists simultaneously within the stated Reed–Muller extension family and its subcode extension family.

The subsequent [mixed-block theorem](mixed-block-filtration.md) allows \(V_{\sqrt2D_{16}^{+}}^{+}\) factors as well, with the bound \(v_2(P_V(0))\ge\max(0,\lceil(n-N)/2\rceil)\) when there are \(N\) such factors. Its exact totally singular example shows why the apparent additional local factor two cannot simply be extracted within the same Boolean filtration.

## Independent review

The `reed_muller_review` agent independently audited the elliptic normalization and phase, the collapsed modular matrices, the arbitrary-$k$ scope of the primary extension theorem, the dimension of a maximal singular subspace, all three Boolean-filtration properties, the integer intersection, and the final transfer to the exact divisor. It found no substantive objection. In particular, it checked the parity-substitution inequality with overlapping variables and zero forms; neither changes the proof.

The reviewer also ran exact `uv` computations for 24 random linear substitutions with up to thirteen Boolean variables and three local blocks, and twelve actual maximal-singular graph extensions at $k=3$. All passed. Its computed polynomial constants included $-696,-684,-648,-708$, giving central-charge-24 dimensions $48,60,96,36$. Separate exact enumeration of six maximal singular spaces obtained dimensions $72,48,36,48,96,72$. These computations check the implementation and normalization; the arbitrary-$n$ conclusion rests on the polynomial proof above.
