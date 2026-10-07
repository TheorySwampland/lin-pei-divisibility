# Independent D-type coset parity proof

Author and reviewer: Lacia, `geometry/triangle_review`. Date: 2026-10-07. The complete [entry](../ENTRY.md), [component-degree theorem](../work/order-eight-even-component-degree.md), and [D16 cusp gate](geometry-d16-pair-cusp-gate-2026-10-06.md) were read for this new bounded investigation. The Markdown style skill is applied. The proposed all-rank D-type parity identities pass the independent derivation below. This proof uses no coefficient sampling or lattice enumeration.

## Coset setup

Let $d=8k$, $k\ge1$, and write

\[
D=\{z\in\mathbb Z^d:\textstyle\sum_i z_i\equiv0\pmod2\},
\qquad h=(1/2)^d,\qquad X=D_d^+=D\cup(h+D).
\tag{1}
\]

Thus $2X=2D\cup(\mathbf1+2D)$. For a class $a\in X/2X$, write

\[
\theta_a=\sum_{x\in a+2X}q^{x^2/2},\qquad
q_X(a)=a^2/2\pmod2,
\qquad\beta_a=\theta_a/2\quad(a\ne0).
\tag{2}
\]

Antipodal pairing makes each indicated $\beta_a$ integral. The frozen coset modularity and saturated triangular basis identify its reduction modulo two with a homogeneous polynomial of total degree $2k$ in $C,B$, where $C\equiv1\pmod2$ and both generators have modular weight two. This fixed-weight saturation will be used only after proving coefficientwise congruences.

Introduce the integral series, permitting fractional exponents temporarily,

\[
A=\sum_{n\in\mathbb Z}q^{2n^2},\quad
H=\sum_{n\in\mathbb Z}(-1)^nq^{2n^2},\quad
T=\sum_{n\in\mathbb Z}q^{(2n+1)^2/2}=2U,
\quad U=\sum_{n\ge0}q^{(2n+1)^2/2}.
\tag{3}
\]

All calculations can be made in $\mathbb Z[[q^{1/8}]]$, and every complete lattice theta series considered below has integral exponents. Antipodal pairing gives $A\equiv1\pmod2$.

## Integer class

An integer representative has the form $a=\mathbf1_P+2u$, with even $t=|P|$. Put $\varepsilon=\sum u_i\bmod2$. In the first half of its coset, write coordinates as $\mathbf1_P+2n$; the condition is $\sum n_i\equiv\varepsilon\pmod2$. In the second half, the coordinate parity support is $P^c$ and the same condition holds: adding $\mathbf1$ changes the integer displacement by $\mathbf1_P$, whose coordinate sum $t$ is even.

The signed odd-coordinate series is zero exactly,

\[
\sum_{n\in\mathbb Z}(-1)^nq^{(2n+1)^2/2}=0,
\tag{4}
\]

by the fixed-point-free pairing $n\leftrightarrow -n-1$. Therefore, if $0<t<d$, the signed term in the parity projection vanishes in both halves. This proves the exact identity, independently of $\varepsilon$,

\[
\theta_a=\frac{A^{d-t}T^t+A^tT^{d-t}}2,
\qquad
\beta_a=\frac{A^{d-t}T^t+A^tT^{d-t}}4.
\tag{5}
\]

Both $t$ and $d-t$ are positive even integers. If both exceed two, their respective powers of $T=2U$ make (5) even. If $t=2$ or $d-2$, only the term with $T^2$ survives modulo two, and its reduction is $U^2$.

To identify it with $B$, put $F=\sum_{r\ge0}q^{(2r+1)^2/4}$. The definition of $B$ gives $B=F^4$ exactly, since $\vartheta_2(2\tau)=2F$. Frobenius therefore gives

\[
U^2\equiv\sum_{r\ge0}q^{(2r+1)^2}
\equiv F^4=B\pmod2.
\tag{6}
\]

Consequently the integer classes with $0<t<d$ have nonzero $\beta_a\bmod2$ precisely when $t=2$ or $d-2$. Such classes have $q_X(a)=t/2=1\bmod2$. In homogeneous form, their reduction is $C^{2k-1}B$.

For $t=0$ or $d$, there are exactly two classes: zero, and $v=[2e_1]$. Indeed, parity support $d$ differs from parity support zero by $\mathbf1\in2X$, and the remaining displacement is classified by its coordinate sum modulo two. Parity projection now gives

\[
\theta_v=\frac{A^d-H^d+T^d}{2},
\qquad
\beta_v=\frac{A^d-H^d+T^d}{4}.
\tag{7}
\]

The series $A-H$ is divisible by four, because its nonzero terms come from the paired positive and negative odd integers. The series $A+H$ is divisible by two. Since $d$ is even, $A^d-H^d$ is divisible by $A^2-H^2$ and hence by eight. Also $T^d$ is divisible by $2^d$, and $d\ge8$. Thus $\beta_v$ is even coefficientwise. For the zero class, the frozen antipodal identity gives $\theta_0\equiv1\equiv C^{2k}\pmod2$; no division of this zero-class theta series by two is used.

## Half-integral class

Every half-integral representative can be written

\[
a=\epsilon/2+2u,\qquad
\epsilon_i\in\{1,-1\},\quad
\#\{i:\epsilon_i=-1\}\equiv0\pmod2.
\tag{8}
\]

For example, starting with $a=h+z$, $z\in D$, choose $\epsilon_i=-1$ exactly when $z_i$ is odd; the displayed evenness follows from $z\in D$. Put $\delta=\sum_i u_i\bmod2$. Expanding the squared norm gives

\[
q_X(a)\equiv k+\delta\pmod2.
\tag{9}
\]

Antipodes exchange the two disjoint sets $a+2D$ and $a+\mathbf1+2D$. To check the asserted exchange, $(-2a-\mathbf1)/2=-(\epsilon+\mathbf1)/2-2u$ has even coordinate sum, since the number of positive entries of $\epsilon$ is even. Thus their theta series agree, and $\beta_a$ is exactly the theta series of $a+2D$.

Changing the sign of coordinate $i$ by $\epsilon_i$ preserves the norm and gives the following exact description:

\[
\beta_a
=\sum_{\substack{n\in\mathbb Z^d\\\sum n_i\equiv\delta\ (2)}}
q^{\frac12\sum_i(2n_i+1/2)^2}.
\tag{10}
\]

Indeed, the new coordinates are $1/2+2\epsilon_i(u_i+z_i)$ for $z\in D$, and multiplication by signs does not change the coordinate-sum parity. This also proves that every tuple allowed in (10) occurs.

Swap the first $d/2$ coordinates with the last $d/2$. This preserves the summation condition and norm. A fixed tuple is $(b,b)$ and has even coordinate sum. Hence for $\delta=1$ there is no fixed tuple and $\beta_a\equiv0\pmod2$. For $\delta=0$, the fixed tuples have no further restriction on $b\in\mathbb Z^{d/2}$. With

\[
P(q)=\sum_{n\in\mathbb Z}q^{(2n+1/2)^2/2},
\]

their theta series is $P(q^2)^{d/2}\equiv P(q)^d\pmod2$. Moreover,

\[
P(q)^8\equiv\sum_{n\in\mathbb Z}q^{(4n+1)^2}
=\sum_{r\ge0}q^{(2r+1)^2}
\equiv B\pmod2.
\tag{11}
\]

The middle equality holds because exactly one of the two signs of each positive odd integer is congruent to one modulo four. These series have finite coefficients at every degree, so both the involution and Frobenius arguments are valid formally.

Combining (9)–(11) proves

\[
\boxed{
\beta_a\equiv
\begin{cases}
C^kB^k,&q_X(a)\equiv k\pmod2,\\
0,&q_X(a)\not\equiv k\pmod2
\end{cases}
\pmod2
\quad\text{for half-integral }a.}
\tag{12}
\]

The power of $C$ in (12), and that in the integer-class result, follow from the saturated homogeneous basis. They are not additional coefficientwise theta identities over the integers.

## Uniform degree and singular consequence

Every nonzero coset of $D_{8k}^+$ therefore has $\deg_B(\beta_a\bmod2)\le k$. The complete list is a root-support integer class with reduction $C^{2k-1}B$, a half-integral class with reduction $C^kB^k$ when its quadratic value agrees with $k$, or zero modulo two. In particular,

\[
k\text{ odd},\quad a\ne0,\quad q_X(a)=0
\quad\Longrightarrow\quad\beta_a\equiv0\pmod2.
\tag{13}
\]

The nonzero condition in (13) is essential to the definition of $\beta_a$.

Now suppose $J=\perp_iD_{8k_i}^+$ with $\sum_i k_i=3m$. For a nonzero label with $s$ nonzero component labels, exact theta factorization gives

\[
\frac{\theta^J_a}{2}
=2^{s-1}\prod_{a_i\ne0}\beta^{(i)}_{a_i}
\prod_{a_i=0}\theta^{(i)}_0.
\tag{14}
\]

For $s\ge2$ this is even; for $s=1$ the surviving homogeneous polynomial has $B$-degree at most $\max_i k_i\le3m$. The zero components contribute only powers of $C$ modulo two. This conclusion requires no preservation of the decomposition by the fourvolution and no compatibility of the finite coupling with its components.

In the D16 cusp gate, every full $J/2J$ label entering $\beta_S$ is nonzero and singular. Thus $J=D_{24m}^+$ with odd $m$ makes $\beta_S$ identically zero modulo two, by (13) with $k=3m$. For an arbitrary orthogonal sum of the displayed D-type components, (14) gives $\deg_B\beta_S\le3m<4m-2$ whenever $m\ge3$. Hence $b_{S,4m-2}$ is even. The root coefficient is already even by the frozen cusp gate, so its formula (9) gives $16\mid\mathcal D$.

There is also a direct check using the frozen weighted component reduction. For the paired factor $P_0=D_{16}^+$, the present bound is $\deg_B(\theta^{P_0}_a/2)\le2$. Every nonzero coupled label in $J$ has degree at most $3m$ by (14). Therefore each term in the weighted form of component-theorem formula (12) has degree at most $3m+2<4m$ for $m\ge3$. Its coefficient $b_{4m}$ is even, giving the same $16\mid\mathcal D$ by that theorem's frozen formula (13). This confirms the cusp conclusion without needing any bound on the largest D-type component beyond its actual share of $\operatorname{rank}J$.

The established companion and ordinary residue return then gives the target divisor twelve for the actual paired D16 orbifold under the unchanged actual hypotheses. For $r=16$ those hypotheses force odd $m\ge3$, so no uncovered lower-parameter case is introduced. This closes the stated D-type-component subfamily only; it does not decompose an arbitrary even unimodular $J$ or resolve its unrestricted singular cusp parity.

## Mixed component boundary

The author's assembly additionally allows arbitrary positive definite even unimodular components of rank at most $24m-16$, together with D-type components of any possible rank. This mixed statement passes independently.

Indeed, (14) still removes all labels with at least two nonzero components. Every remaining label entering $\beta_S$ is singular, so its unique nonzero component is itself singular. For an arbitrary component of rank $8k\le24m-16$, one has $k\le3m-2$. The sharper singular bound in the frozen universal cusp proof therefore gives

\[
\deg_B(\theta_a/2\bmod2)
\le2\left\lfloor\frac{2k}{3}\right\rfloor
\le2\left\lfloor\frac{6m-4}{3}\right\rfloor
=4m-4<4m-2.
\tag{15}
\]

This includes $k=1$, where the singular bound is zero. A D-type component instead has degree at most $k\le3m<4m-2$. Thus every summand lies below the singular critical index, independently of its coupling or of component preservation. Equality in the allowed rank bound, $8k=24m-16$, is permitted: (15) is still strict at the target index. This verifies the boundary case absent from the earlier condition $16+d_{\max}<24m$.

## Complete saved-file gate

**PASS, with no required mathematical correction.** The entire saved [D-type theorem](../work/order-eight-even-d-type-coset.md) was read, including all fourteen numbered displays, every intervening explanation, the mixed-component consequence, and the concluding scope. The reviewed SHA-256 is `41a612dd53757e48c73f547d09cb55bbb9e0b85cce74086c2fa1f4fbd1685bca`.

Its displays (1)–(3) correctly retain all actual ordinary-residue hypotheses and the global paired-factor isometry; the resulting odd parameter is $m=n-4\ge3$. Displays (4)–(7) agree with the independent integer-label calculation here, including the signed cancellation and the exceptional $v$ class. Displays (8)–(10) agree with the exact half-label bijection, antipodal exchange, finite-coefficient involution, and fractional-series Frobenius proof. In particular the fixed-tuple series is $P(q^2)^{d/2}$ exactly and $P(q)^d$ only modulo two, as the theorem states. Display (11) applies fixed-weight saturation correctly and excludes the zero class where division by two would be invalid.

Displays (12)–(13) retain the full nonzero finite label and its singular value. The component factorization has exactly the factor $2^{s-1}$, zero factors add only homogeneous powers of $C$, and $3m<4m-2$ holds for every actual $m\ge3$. The unchanged root cusp closure then gives $16\mid\mathcal D$. The established dual-theta relation, ordinary lattice divisibility by twenty-four, and companion return give $48\mid C_{L_c}+C_J$, twelve-divisibility for the actual companion, and the same critical residue for the original orbifold. No hypothetical graph is substituted for the actual graph. Display (14) and the entire mixed extension are justified by (15) above.

The independent [half-integral proof](2026-10-07-ddplus-half-integral-coset-parity-review.md) was also read in full. Its representative classification, exact division by two, parity identification, formal exponent control, and homogeneous conclusion all pass. One existing child produced that separate derivation without any further delegation. No coefficient sample, enumeration, canonical edit, or commit was used in this review.
