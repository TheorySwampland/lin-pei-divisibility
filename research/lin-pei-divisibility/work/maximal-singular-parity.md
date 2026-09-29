# Maximal singular parity

The full [entry](../ENTRY.md), fixed problem, current status, and Markdown skill were read on 2026-09-29. This note uses the actual mixed block extension space and module coordinates already independently reviewed in [mixed-block-filtration.md](mixed-block-filtration.md). It studies the sum over a maximal singular space, rather than trying to improve a local polynomial on every smaller singular subspace.

## Result

Let $U_8=V_{\sqrt2E_8}^{+}$ and $U_{16}=V_{\sqrt2D_{16}^{+}}^{+}$. Suppose $M+2N=3n>0$, and let $V$ be any holomorphic simple-current extension of $U_8^{\otimes M}\otimes U_{16}^{\otimes N}$. Then

\[
\boxed{N\le n+1\quad\Longrightarrow\quad6\mid\dim V_n.}
\tag{1}
\]

The new power of two comes from an exact reduction of the full character coefficient to a count of module ground spaces, followed by a Boolean degree argument using both total singularity and maximal dimension. This increases the previous mixed-block parity range from $N\le n-1$ to $N\le n+1$.

The same ground-space reduction is in fact valid modulo four for every $M,N,n$ in the family, as proved below. The degree argument establishes evenness of that count in the stated range; four-divisibility of the count remains a separate question.

At $n=2$, every possible pair $(M,N)=(6,0),(4,1),(2,2),(0,3)$ satisfies (1). Thus the full Lin–Pei target holds for every holomorphic extension of $U_{16}^{\otimes3}$, and indeed for every mixed extension of central charge 48. More generally, (1) proves the full target when $n\equiv2\pmod4$ and $N\le n+1$. It supplies evenness, rather than the required factor four, in the odd-$n$ cases not already covered by other results.

## Actual character modulo two

The extension is specified by a maximal totally singular subspace

\[
L\subset A_8^M\oplus A_{16}^N,
\qquad\dim L=5M+9N=15n-N.
\tag{2}
\]

The actual module correspondence, positivity, and extension existence follow from [Lam–Shimakura, Section 3 and Table 3](https://arxiv.org/html/1010.5303) and [van Ekeren–Möller–Scheithauer, Theorem 4.2](https://arxiv.org/html/1507.08142), with their exact scope checked in the preceding mixed-block note.

Normalize the individual characters by removing their vacuum-energy shifts: $\widetilde\chi_8=q^{1/3}\chi_8$ and $\widetilde\chi_{16}=q^{2/3}\chi_{16}$. Write

\[
P(q)=\prod_{r\ge1}(1-q^r)^{-1},\qquad p=P(q^4)\in\mathbb F_2[[q]].
\]

The only module types whose normalized characters survive modulo two are:

| Block | Module type | Indicator | Normalized character modulo two |
| --- | --- | --- | --- |
| $U_8$ | Vacuum | $Z_8$ | $p^2$ |
| $U_8$ | Nonsingular module, lowest weight $1/2$ | $B_8$ | $q^{1/2}p^{-1}$ |
| $U_{16}$ | Vacuum | $Z_{16}$ | $p^4$ |
| $U_{16}$ | Singular module outside $E=P_0^\perp$, lowest weight $1$ and top dimension one | $S_{16}$ | $qp^{-2}$ |
| $U_{16}$ | Integer-coset module of binary weight two modulo complement, lowest weight $1/2$ | $B_{16}$ | $q^{1/2}p$ |

Here $P_0$ is the distinguished singular plane in $A_{16}$; this notation separates it from the partition product $P(q)$. Every omitted module has an even character coefficient in every grade.

These full-series identities follow directly from the lattice and twisted oscillator products, not merely their leading terms. The details are as follows.

* For the minus lattice module in ranks eight and sixteen, odd oscillator occupation has coefficients divisible respectively by eight and sixteen. Indeed, an odd total occupation has at least one odd occupation number $a$ in a level, and $\binom{d+a-1}{a}=\frac da\binom{d+a-1}{a-1}$ is divisible by $d=8$ or $16$. The nonzero lattice contribution divided by two has the same divisibility, from $E_4(q^2)-1\in16\mathbb Z[[q]]$ or $E_4(q^2)^2-1\in32\mathbb Z[[q]]$. This gives the vacuum congruences $P(q)^8=P(q^8)=p^2$ and $P(q)^{16}=P(q^{16})=p^4$.
* Put $H(q)=\prod_{r\text{ odd}}(1-q^r)^{-1}$. The rank-eight twisted even-oscillator character is $q^{1/2}H(q^4)$ modulo two; the rank-sixteen version is $qH(q^8)$. Since $H(q)=P(q)/P(q^2)=P(q)^{-1}$ in characteristic two, these give the two displayed negative powers of $p$. The rank-sixteen odd-oscillator character is coefficientwise even.
* For the $U_{16}$ integer cosets, the character is $(A^{16-w}B^w+A^wB^{16-w})/(4\eta^{16})$, with $A=\theta_3(2\tau)$ and $B=\theta_2(2\tau)$. For $w=4,6,8$, the factors of two in $B$ make every coefficient even. At $w=2$, its normalized reduction is $q^{1/2}\psi(q^4)P(q^{16})$, where $\psi(t)=\sum_{r\ge0}t^{r(r+1)/2}$. The product identity $\psi(t)=P(t)/P(t^2)^2$ gives $\psi(q^4)P(q^{16})=P(q^4)$ modulo two. This yields the last row.

The orthogonal and lattice-module orbits in the cited source identify all remaining modules with these representatives.

## Exact ground-space reduction

For a module tuple contributing to the character modulo two, let

\[
a=\#S_{16},\qquad b=\#B_{16},\qquad c=\#B_8,
\qquad w=a+(b+c)/2.
\]

Total singularity makes $b+c$ even, hence $w$ is an integer. The table gives its entire normalized character modulo two as

\[
q^w p^{2(M-c)+4(N-a-b)-2a+b-c}
=q^w p^{6(n-w)}.
\tag{3}
\]

If $w>n$, it cannot contribute at grade $n$. If $t=n-w>0$, then

\[
[q^t]p^{6t}=0\quad\text{in }\mathbb F_2.
\tag{4}
\]

Indeed, write $t=2^vu$ with $u$ odd. Frobenius makes $p^{6t}$ a series in $q^{2^{v+3}}$, while $t$ has two-adic valuation $v$. If $w=n$, the coefficient is one. Consequently the following is an exact all-$n$ reduction:

\[
\boxed{
\dim V_n\equiv
\#\{v\in L:\text{every coordinate has a type in the table, and }w(v)=n\}
\pmod2.}
\tag{5}
\]

Every counted ground space is one-dimensional. The higher coefficients cancel within each module tuple separately at the critical grade. No averaging over different extensions is involved.

## Boolean indicator

All polynomial degrees in this section are over $\mathbb F_2$, with $z_i^2=z_i$. A binary-linear substitution does not increase such a degree.

The vacuum indicators have degrees ten and eighteen. For $U_8$, $B_8=q_8$ has degree two. For $U_{16}$, use the reviewed coordinates

\[
A_{16}=R\perp H\perp H,
\quad R=\mathcal E_{16}/\langle\mathbf1\rangle,
\quad E=\{x=y=0\},
\]

with $R$ represented by $c=(z_1,\ldots,z_{14},\sum_jz_j,0)$. Put $\Delta=(1+x)(1+y)=\mathbf1_E$, and write $e_j$ for the elementary symmetric polynomial of degree $j$ in the fourteen $z$ variables. Then

\[
q_R=e_1+e_2,\qquad
\kappa=1+e_4+e_8.
\tag{6}
\]

The indicator $\nu$ of binary weight two modulo complement is

\[
\boxed{\nu=q_R\kappa.}
\tag{7}
\]

To verify (7), put $r=|z|\in\{0,\ldots,14\}$. The value of $e_{2^j}$ is the $j$th binary digit of $r$, by the characteristic-two binomial identity. Thus $(e_1+e_2)(1+e_4+e_8)$ is one exactly for $r=1,2,13,14$, precisely when the representative has weight two or fourteen.

The two relevant module indicators are therefore

\[
S_{16}=(1+\Delta)(1+q_{16}),\qquad
B_{16}=\Delta q_{16}\kappa.
\tag{8}
\]

The first has degree at most four and the second at most twelve. In the second identity, $q_{16}=q_R$ on $E$, and the factor $\Delta$ kills its additional hyperbolic terms. Both formulas are identities of the actual module-type indicators.

## Maximal-singular sum

Fix a type pattern counted by (5). Its counts satisfy

\[
2a+b+c=2n,\qquad a+b\le N,\qquad c\le M.
\tag{9}
\]

Multiplying the type indicators gives a Boolean polynomial of degree at most

\[
10(M-c)+18(N-a-b)+4a+12b+2c
=18n-2N-2(a+c).
\tag{10}
\]

Because $a+c=2n-(a+b)\ge2n-N$, this is at most $14n$.

Total singularity saves a further two degrees. Select any positive-weight coordinate in the pattern; one exists because $n>0$. Its indicator has a factor $1+q_i$ for type $S_{16}$, or $q_i$ for either nonsingular type. The remaining factors prescribe the other local quadratic values: zero on vacua and singular types, one on nonsingular types. Since their total is zero on $L$, they force exactly the prescribed value of the selected $q_i$. Hence that quadratic factor may be replaced by one on $L$, leaving the same type-pattern function there and decreasing the displayed degree by two. For $B_{16}$, the remaining factor is $\Delta\kappa$, of degree at most ten.

Thus every type pattern in (5), after restriction to $L$, has a representative of degree at most

\[
14n-2.
\tag{11}
\]

The sum of a polynomial of degree less than $m$ over $\mathbb F_2^m$ is zero: every monomial misses a variable and occurs an even number of times. Applying this with $m=\dim L=15n-N$, condition $N\le n+1$ gives $14n-2<m$. Every pattern count is therefore even. This proves the factor two in (1). The previously proved framed trace supplies the factor three.

At charge 48, the four mixed families have maximal singular dimensions $30,29,28,27$, while the common degree bound is $26$. In particular, the pure $U_{16}^{\otimes3}$ case uses the strict inequality $26<27$. Maximality supplies this final dimension; the argument makes no claim that the corresponding function vanishes on every smaller singular subspace.

## Modulo-four strengthening

Retain $p=P(q^4)$, now as an integral power series, and put

\[
A(q)=\frac{P(q^2)^2}{P(q^4)}\in1+2\mathbb Z[[q]].
\tag{12}
\]

The actual normalized local characters satisfy the stronger congruences:

| Block and type | Character modulo four |
| --- | --- |
| $U_8$ vacuum | $p^2$ |
| $U_8$ nonsingular | $q^{1/2}A/p$ |
| $U_{16}$ vacuum | $p^4$ |
| $U_{16}$ type $S_{16}$ | $q/p^2$ |
| $U_{16}$ type $B_{16}$ | $q^{1/2}Ap$ |

All omitted module characters are coefficientwise divisible by four. For the minus and twisted odd-oscillator modules this follows from the stronger divisibilities already used above; for integer cosets of binary weights four, six, and eight it follows from the powers of two in $\theta_2$.

The displayed congruences can be derived without truncation. The identity $(1-x)^4\equiv(1-x^2)^2\pmod4$ gives

\[
P(q)^8\equiv P(q^4)^2,\qquad
P(q)^{16}\equiv P(q^8)^2\equiv p^4\pmod4.
\]

The rank-eight twisted even-oscillator factor is $H(q^2)^2=P(q^2)^2/p^2=A/p$ modulo four. The rank-sixteen factor is $H(q^4)^2=p^2/P(q^8)^2\equiv p^{-2}$. For the weight-two integer coset, $\theta_3(2\tau)^{14}\equiv1\pmod4$, while the second theta summand is divisible by $4096$. Its surviving factor is

\[
q^{1/2}\psi(q^2)^2P(q)^{16}
\equiv q^{1/2}\frac{P(q^2)^2P(q^8)^2}{p^4}
\equiv q^{1/2}Ap\pmod4.
\]

For any surviving tuple, total singularity makes $b+c$ even. Since $A^2\equiv1\pmod4$, the product of its local characters is again

\[
q^w p^{6(n-w)}\pmod4.
\tag{13}
\]

For $t=n-w>0$, its critical coefficient vanishes unless $4\mid t$. Write $t=4\ell$. The remaining coefficient is

\[
[q^\ell]P(q)^{24\ell}\in24\mathbb Z.
\tag{14}
\]

For completeness, write $P(q)^{24\ell}=\sum_j a_jq^j$. Logarithmic differentiation gives

\[
\ell a_\ell
=24\ell\sum_{r=1}^{\ell}\sigma_1(r)a_{\ell-r}.
\]

Cancelling the positive integer $\ell$ proves (14). Hence the precise strengthening of (5) is

\[
\boxed{
\dim V_n\equiv
\#\{v\in L:\text{every coordinate has a type in the table, and }w(v)=n\}
\pmod4.}
\tag{15}
\]

This applies for all block counts, without $N\le n+1$. It does not assert that the displayed count is divisible by four. The remaining odd-$n$ target is exactly that additional finite-geometric assertion.

## Scope and verification

The exact reduction (15) is valid for all $M,N,n$ in the stated family, without $N\le n+1$. Beyond that range, the degree comparison alone does not force evenness. Even within that range it supplies only one power of two. The unresolved count retains only actual module types and actual maximal singular subspaces, substantially narrowing the global arithmetic question.

The new [exact check](maximal_singular_parity_check.py) verifies the indicator identity on all fourteen-variable weights, the finite coefficient versions of the full-series parity identities, the critical-grade Frobenius cancellation, and the symbolic degree inequality across mixed block counts. These checks support the formulas; the displayed product and degree arguments prove the arbitrary-$n$ statements.

The `reed_muller_review` agent independently checked the complete local character identities and coefficientwise evenness of every omitted orbit, expanding the actual theta and oscillator characters through $q^{128}$. It also verified the all-$n$ critical-grade reduction, the binary indicator identity, the quadratic-factor removal on $L$, the strict degree inequality, and the full mixed charge-48 conclusion. The exact script passed for all 163470 type patterns in its finite check. No substantive objection or required correction was found.

The same focused reviewer separately audited the modulo-four strengthening (12)–(15), including coefficientwise four-divisibility of every omitted orbit, and independently expanded the actual characters modulo four through $q^{128}$. It confirmed the cancellation of $A^{b+c}$ using total singularity and the exact logarithmic-derivative proof of (14). This stronger reduction also passed without correction. No new odd-$n$ four-divisibility theorem is claimed.
