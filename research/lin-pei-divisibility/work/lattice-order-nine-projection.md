# Order-nine projection

The later [quadratic trace theorem](lattice-order-nine-quadratic.md) completes Lin–Pei for every actual fixed-point-free type-zero order-nine lattice normal form, with the stronger divisor 24 when the primitive third-root multiplicity is positive. The reductions and additional formulas below remain valid; any remaining obstruction within that fixed-point-free target is superseded by the later theorem. Nonzero fixed spaces are not covered by that completion.

The full [entry](../ENTRY.md), [fixed problem](../input/problem.md), and the existing cyclic, shifted-lattice, and defect arguments were read for this continuation. The Markdown style skill is applied. This note gives a sufficient geometric condition for the missing three-primary part at genuine lattice-isometry order nine. It does not assert that the required subspace always exists.

## Result

Let $L$ be positive definite, even, and unimodular of rank $24n$, and let

\[
g=\widehat\nu e^{2\pi i h_0},\qquad
h\in K\otimes\mathbb Q,\qquad K=L^\nu,
\]

have actual order nine and type zero. Assume $\nu$ has order nine. Write its rational characteristic polynomial as

\[
\Phi_1^r\Phi_3^s\Phi_9^t,\qquad
r+2s+6t=24n,\qquad t>0.
\]

Put

\[
\det K=3^a,\qquad
D=3^{(s+t-a)/2},\qquad
M_3=L\cap\ker(\nu^2+\nu+1).
\tag{1}
\]

Use determinant one for the zero lattice. The quantity $D$ is a positive integer power of three, and is the common defect factor in the primitive twisted characters below.

**Proposition.** Suppose a $\nu$-invariant rational subspace $S\subset M_3\otimes\mathbb Q$ has dimension four and has a basis in $M_3$ whose integral Gram matrix $Q$ has determinant prime to three. If either

* $D\ge9$, or
* every primitive twist $V_L(g^j)$, $j\in\{1,2,4,5,7,8\}$, has zero weight-$n$ space,

then the canonical orbifold $W=V_L^{\operatorname{orb}(g)}$ satisfies

\[
\boxed{24\mid\dim W_n.}
\tag{2}
\]

A sufficient condition for the second alternative is

\[
\boxed{6s+2t>9r.}
\tag{3}
\]

In particular, (3) always holds if $K=0$. The existence of $S$ is still required in that case.

One concrete way to obtain the required $S$ is to find $u,v\in M_3$ with

\[
B\bigl(u,(\nu-\nu^2)v\bigr)\not\equiv0\pmod3.
\tag{4}
\]

Then $S=\operatorname{span}_{\mathbb Q}\{u,\nu u,v,\nu v\}$ works. If $s=0$, this condition is unavailable, and no conclusion from this proposition is implied.

## Actual power and sector

The normal form is valid for arbitrary positive-definite even lattices, including rooted lattices, by [Höhn–Möller, Theorem 2.13](https://arxiv.org/html/2010.00849v3). Its precise scope is recorded in [lattice-normal-form.md](lattice-normal-form.md). An odd-order standard lift has the same order as its isometry. In fact, every power of this standard lift is standard on its own fixed lattice: [Gemünden–Keller, Theorem 3.3, equation (11)](https://arxiv.org/html/1802.10581v1) makes its scalar on $\alpha\in L^{\nu^j}$ equal to the original standard-lift scalar on $\sum_{i=0}^{j-1}\nu^i\alpha\in L^\nu$, since the isometry order is odd. That scalar is one.

The two factors defining $g$ commute. Unimodularity and $g^9=1$ give $9h\in K$, and

\[
g^j=\widehat\nu^{\,j}e^{2\pi i(jh)_0}
\tag{5}
\]

is therefore a standard lift of $\nu^j$ followed by the displayed fixed shift. There is no additional shift in the primitive $\Phi_3$ space when passing to $g^3$ or $g^6$.

For every nonidentity power, its isometry is nontrivial and has positive oscillator vacuum energy. Its momentum energy is nonnegative. Thus every nontrivial twisted module has positive lowest weight; nonvacuum untwisted eigenspaces also have positive weight. [EMS, Theorems 5.13 and 5.16](https://arxiv.org/html/1507.08142v3) consequently supply the actual strongly rational holomorphic canonical orbifold and compatible modules

\[
X_{ij},\qquad i,j\in\mathbb Z/9,\qquad
q(i,j)=ij/9\pmod1,\qquad
W=\bigoplus_iX_{i0}.
\tag{6}
\]

For $i$ prime to nine, the entire integer-weight part of $V_L(g^i)$ is $X_{i0}$. For $i=3,6$, this is false: the integer-weight part also contains the constituents with second index three or six. The proof below handles each selected $X_{30}$ and $X_{60}$ by its spectrum, without dividing a full twisted trace by three.

## Primitive character and cutoff

Primitivity of $K$ and unimodularity of $L$ give $\pi_\nu L=K^*$ and $9K^*\subset K$. Thus its discriminant is three-primary. For $j$ prime to nine, $L^{\nu^j}=K$, the eigenvalue multiplicities are unchanged, and the twining character has denominator

\[
\eta(\tau)^{r-s}\eta(3\tau)^{s-t}\eta(9\tau)^t.
\]

The lattice character formula is [Gemünden–Keller, Theorem 3.7](https://arxiv.org/html/1802.10581v1). Poisson summation and the exact twining-to-twisted coefficient $+1$ from [EMS, Proposition 5.5](https://arxiv.org/html/1507.08142v3) give

\[
H_j(\tau)=\operatorname{ch}V_L(g^j)(\tau)
=D\,\frac{\theta_{K^*-jh}(\tau)}
{\eta(\tau)^{r-s}\eta(\tau/3)^{s-t}\eta(\tau/9)^t}.
\tag{7}
\]

The eta transforms contribute $3^{(s+t)/2}$ and the theta transform contributes $3^{-a/2}$, giving (1). For the unshifted standard lift, the remaining quotient in (7) has leading coefficient one, so $D$ is its positive integral ground multiplicity. This argument does not require the unshifted lift to have type zero. Equivalently, it is the positive integer defect in the general twisted-lattice construction of [Möller–Scheithauer, Section 2.2](https://www.mathematik.tu-darmstadt.de/media/algebra/homepages/scheithauer/publications/Geometric_classification.pdf). A shift may enlarge the number of shortest momenta; that number is not identified with $D$.

The quotient $H_j/D$ has integer coefficients, including when $r-s$ or $s-t$ is negative. Its exponents may be fractional; the coefficient assertion follows from the shifted theta series and integer powers of the factors $1-q^{m/9}$.

The primitive oscillator vacuum energy is

\[
\rho_{\mathrm{osc}}=\frac{s}{9}+\frac{7t}{27}
=\frac{3s+7t}{27}.
\tag{8}
\]

This follows from [Gemünden–Keller, Theorem 3.8](https://arxiv.org/html/1802.10581v1), or by summing the six primitive ninth-root oscillator contributions. Every shifted primitive lowest weight is at least (8). The rank equation gives

\[
\rho_{\mathrm{osc}}-n
=\frac{6s+2t-9r}{216}.
\tag{9}
\]

This proves (3), and proves the primitive-sector cutoff for $K=0$ without imposing any extra condition on a standard-lift type. In that case $h=0$ automatically.

## Integral spectrum in the selected nonprimitive sector

Let $e_S$ be the partial Heisenberg conformal vector of $S$, with zero mode $L_S(0)$ and central charge four. It is fixed by $g$: the isometry preserves $S$, and the torus shift acts trivially on Heisenberg oscillators. Its complementary Heisenberg conformal vector commutes with it.

Write $u_1,\ldots,u_4$ for the integral basis used to define $Q$. On an untwisted lattice momentum $\lambda\in L$, the $S$-momentum energy is

\[
\frac12\mathbf b^{\mathsf T}Q^{-1}\mathbf b,
\qquad \mathbf b_i=B(\lambda,u_i)\in\mathbb Z.
\tag{10}
\]

Its denominator divides $2\det Q$, and the $S$ oscillator energy is integral. Thus $L_S(0)$ is semisimple with eigenvalues in $\mathbb Z_{(3)}$ on the untwisted module, and on its selected invariant constituent $X_{00}$.

For the nonprimitive powers put $F=L^{\nu^3}=L^{\nu^6}$. Since $S$ is in the primitive $\Phi_3$ space, it is contained in $F\otimes\mathbb Q$, and every $u_i$ lies in $F$. By (5) and the shifted-lattice construction, the fixed momenta in the $g^j$-twisted module, for $j=3,6$, are

\[
\beta\in F^*-jh.
\tag{11}
\]

Orthogonality of the rational eigenspaces gives $B(h,S)=0$. Consequently

\[
B(\beta,u_i)\in\mathbb Z
\qquad(j=3,6;\ i=1,\ldots,4).
\tag{12}
\]

The $S$ momentum energy again has the form (10) with integral $\mathbf b$. The isometries $\nu^3$ and $\nu^6$ act trivially on $S$, so its oscillator modes are integer-moded and have zero twisted vacuum anomaly. The finite defect factor carries no additional Heisenberg energy. Therefore $L_S(0)$ is semisimple with $\mathbb Z_{(3)}$ eigenvalues on the whole $g^3$- and $g^6$-twisted modules.

The operator commutes with the canonical $g$ action, because $e_S\in V_L^g$. Restricting to the specified summands $(X_{30})_n$ and $(X_{60})_n$ preserves those eigenvalues. Their partial-energy traces consequently belong to $\mathbb Z_{(3)}$. This is a restriction of a semisimple spectrum, not an average of characters, and introduces no denominator through the nonprimitive projection.

## Primitive inserted trace

For each primitive power, $S$ consists of two conjugate pairs of third-root eigenspaces. Its momenta in (7) are orthogonal to $S$. The oscillator insertion is therefore exactly the rank-four order-three insertion already derived in [lattice-defect.md](lattice-defect.md#projection-when-the-multiplicity-is-large) and retained with shifts in [lattice-shift.md](lattice-shift.md#shifted-order-three-trace):

\[
\operatorname{Tr}_{V_L(g^j)}L_S(0)q^{L_0-n}
=H_j(\tau)\left(
\frac29-2\sum_{m\ge1}\sigma_1(m)q^m
+\frac23\sum_{m\ge1}\sigma_1(m)q^{m/3}
\right).
\tag{13}
\]

For clarity, its untwisted twining ratio for the square-bracket-weight-two state $e_S-\mathbf1/6$ is $(E_2(\tau)-3E_2(3\tau))/12$. The exact one-point $S$ transformation has the same coefficient $+1$ as the character transformation. Cancellation of the two $E_2$ anomaly terms gives (13), independently of the other moving eigenspaces. [EMS, Propositions 5.4–5.5](https://arxiv.org/html/1507.08142v3) and [Gemünden–Keller, Theorem 2.3](https://arxiv.org/html/1802.10581v1) provide these one-point transformation conventions.

Each coefficient of (13) is in $(D/9)\mathbb Z$. Thus $D\ge9$ makes its weight-$n$ trace integral. For primitive $j$, (6) identifies that entire weight-$n$ space with $(X_{j0})_n$, so there is no subsequent projection denominator. Alternatively, if all six primitive weight-$n$ spaces vanish, their traces are zero with no defect bound.

Combining this with the preceding selected-spectrum argument yields

\[
\operatorname{Tr}_{W_n}L_S(0)\in\mathbb Z_{(3)}.
\]

The [conformal projection trace identity](lattice-projection.md#projection-criterion) now gives

\[
\operatorname{Tr}_{W_n}L_S(0)
=\frac4{24}\dim W_n=\frac16\dim W_n,
\tag{14}
\]

and therefore $3\mid\dim W_n$.

Every actual type-zero order-nine lattice orbifold already has $8\mid\dim W_n$. Indeed, its canonical order-three intermediate $U=V_L^{\operatorname{orb}(g^3)}$ has $8\mid\dim U_n$ by [the shifted prime-order theorem](lattice-shift.md). The specific residual automorphism $k$ has order three, type zero, and canonical orbifold $W$ by [the cyclic factor lemma](lattice-mixed-order.md#canonical-cyclic-factor). The [internal order-three congruence](involution-route.md#odd-prime-complement) gives $\dim W_n\equiv3\dim U_n\pmod8$. Combining the divisors eight and three proves (2).

## Constructing the subspace

On $M_3$ one has $\nu^2+\nu+1=0$. Write

\[
B(u,u)=2\alpha,\quad B(v,v)=2\beta,\quad
x=B(u,v),\quad y=B(u,\nu v).
\]

The Gram determinant on $u,\nu u,v,\nu v$ is

\[
\det Q=(3\alpha\beta-x^2-xy-y^2)^2
\equiv(x-y)^4\pmod3.
\tag{15}
\]

Moreover $B(u,(\nu-\nu^2)v)=x+2y\equiv x-y\pmod3$. Thus (4) implies that the four vectors are linearly independent and their Gram determinant is prime to three. This is the same exact determinant calculation used in the reviewed order-three defect argument; no existence claim for such $u,v$ is inferred from the order-nine defect alone.

There is also a sufficient determinant condition:

\[
\boxed{v_3(\det M_3)<s\quad\Longrightarrow\quad\text{the required }S\text{ exists}.}
\tag{16}
\]

Indeed, on the rank-$2s$ lattice $M_3$ put $A=\nu-\nu^2$, so $A^2=-3$ and $|\det A|=3^s$. If (4) fails for all $u,v$, then $AM_3\subset3M_3^*$. The inclusion index, localized at three, has valuation

\[
v_3([3M_3^*:AM_3])=v_3(\det M_3)-s\ge0.
\]

This contradicts the hypothesis in (16). The proof does not require the determinant to be a pure power of three.

If $K=0$, then $M_3=F=L^{\nu^3}$. Its determinant is $3^{a_3}$, and the standard-lift defect of $\nu^3$ is $3^{(3t-a_3)/2}$, because each nontrivial third root has multiplicity $3t$. Integrality gives $a_3\le3t$. Hence $s>3t$ implies (16). The rank equation makes this equivalent to $t<2n$. Combining (3) and (16) therefore gives the numerical sufficient condition

\[
\boxed{K=0,\quad t<2n\quad\Longrightarrow\quad24\mid\dim W_n.}
\tag{17}
\]

## Actual current-free family

Let $\Lambda$ be the Leech lattice and let $\sigma$ be a fixed-point-free isometry of order three. Its actual use in the lattice and VOA construction is recorded in [Chen–Lam–Shimakura, Introduction](https://arxiv.org/html/1606.05961), with the order-three lattice construction also studied by [Tanabe–Yamada](https://arxiv.org/abs/math/0610013).

Choose integers $A,B\ge1$ and take $L=\Lambda^{3A+B}$. On each of $A$ disjoint triples use

\[
(x_1,x_2,x_3)\longmapsto(x_2,x_3,\sigma x_1),
\]

and on each of the remaining $B$ factors use $\sigma$. Denote the resulting lattice isometry by $\nu$. It has exact order nine, and the standard lift $g=\widehat\nu$ also has exact order nine. On a twisted triple, cubing applies $\sigma$ in all three coordinates. Since $\sigma$ has characteristic polynomial $\Phi_3^{12}$, that triple has characteristic polynomial $\Phi_9^{12}$. Therefore

\[
n=3A+B,\quad r=0,\quad s=12B,\quad t=12A,
\qquad D=3^{6(A+B)}.
\tag{18}
\]

The primitive and nonprimitive twisted lowest weights are exactly

\[
\rho_{g^j}=\frac{28A+12B}{9}
=n+\frac{A+3B}{9}>n\quad((j,9)=1),
\qquad
\rho_{g^3}=\rho_{g^6}=4A.
\tag{19}
\]

The standard lift is type zero because $9\rho_g=28A+12B\in\mathbb Z$. All nonidentity twists are positive. A standalone Leech factor lies in $M_3$, and its unimodularity gives (4) within that factor by the index argument above with $s=12$ and determinant one. Thus the proposition applies for every $A,B\ge1$, even when the cruder numerical condition (17) does not.

These orbifolds also satisfy $W_1=0$. The seed lattice is rootless and $\nu$ has no fixed Heisenberg vector, so its untwisted invariant space has no weight-one state. Both types of twisted lowest weight in (19) are greater than one. Since the seed lattice is rootless, its Weyl group is trivial; the isometry order nine is also its outer order, so this family is not covered by compression of an inner kernel to an order-three lattice action.

The first case $A=B=1$ has central charge 96, $(r,s,t)=(0,12,12)$, primitive lowest weight $40/9>4$, and nonprimitive lowest weight four. Thus the selected nonprimitive sectors cannot be discarded on the basis of their lowest weight. The proof gives $24\mid\dim W_4$ without calculating that dimension or replacing a selected nonprimitive sector by the entire twisted module. No claim that this family has a new isomorphism type is made.

## Boundary and review

If the normal-form isometry has order one or three instead, the [existing inner-kernel compression](lattice-order-eight.md#inner-kernel-compression) already completes Lin–Pei: $g^3$ is inner, its canonical orbifold is an actual positive-definite even unimodular lattice VOA, and the specific residual order-three action is covered by the prime-order theorem. That lattice identification is essential and is not assumed for a genuine order-nine isometry.

For genuine order nine, this note supplies neither universal existence of $S$ nor control of the case $D<9$ with nonempty primitive critical sectors. A large total defect does not by itself imply the required prime-to-three Gram determinant on the primitive $\Phi_3$ space. Nor is divisibility of a full $g^3$-twisted trace substituted for divisibility of its selected canonical constituent.

The focused independent reviewer `/root/literature/normal_form_check/rank120_review` passed the selected-spectrum and primitive-insertion argument, the cutoff, and the order-three tower supplying the divisor eight. The reviewer specifically checked that integer-grade selection is used only for primitive powers and that $K=0$ does not by itself imply existence of $S$. The same reviewer then passed the complete assembled note, independently checking the determinant index, the fixed-point-free numerical corollary, and every parameter, type, positivity, current-free, and subspace-existence assertion in the Leech family, and reopening its primary source. The supervising `/root/literature` agent independently passed the full assembled note, including the determinant and family calculations, and reopened Gemünden–Keller's exact lift-power formula. Final review status: **PASS**. No assertion about the full order-nine family or the universal VOA problem is made.
