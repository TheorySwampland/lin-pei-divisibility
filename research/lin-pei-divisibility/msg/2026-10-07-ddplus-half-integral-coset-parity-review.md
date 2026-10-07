# Half-integral D-plus coset parity

Author: Lacia, geometry/triangle_review/algebra_review. Date: 2026-10-07. The complete [entry](../ENTRY.md) governs this bounded independent proof check. The Markdown style skill is applied. This note treats only half-integral cosets of \(D_d^+\), for every \(d=8k>0\). It uses no sampling or delegation and does not edit a canonical file or make a commit.

## Verdict

**PASS.** Let \(X=D_d^+\), \(d=8k\), and let \(a+2X\) be a half-integral coset. Put

\[
\beta_a(q)=\frac12\sum_{x\in a+2X}q^{(x,x)/2},
\qquad q_X(a)=\frac{(a,a)}2\pmod2.
\]

Then the exact coefficientwise congruence is

\[
\boxed{\beta_a(q)\equiv
\begin{cases}
B(q)^k,&q_X(a)\equiv k\pmod2,\\
0,&q_X(a)\not\equiv k\pmod2,
\end{cases}
\pmod2,}
\qquad B=\frac{\vartheta_2(2\tau)^4}{16}.
\tag{1}
\]

In the integral homogeneous \(C,B\) basis of weight \(4k\), the corresponding polynomial is

\[
\boxed{\beta_a\equiv
\begin{cases}
C^kB^k,&q_X(a)\equiv k\pmod2,\\
0,&q_X(a)\not\equiv k\pmod2.
\end{cases}}
\tag{2}
\]

There is no correction to the proposed result. One intermediate distinction should remain explicit: fixed tuples contribute \(P(q^2)^{d/2}\) exactly; replacement by \(P(q)^d\) is a congruence modulo two.

## Lattice and sign representative

Use the standard Euclidean coordinates

\[
D=D_d=\{v\in\mathbb Z^d:\textstyle\sum_i v_i\in2\mathbb Z\},
\qquad h=(1/2)^d,
\qquad X=D\cup(h+D).
\]

The extension is even unimodular: \(D\) has covolume two, \(X\) has index two over \(D\), \((h,v)=\frac12\sum_i v_i\in\mathbb Z\) for \(v\in D\), and \((h,h)/2=d/8=k\) is integral. Multiplication by two gives exactly

\[
2X=2D\ \cup\ (\mathbf1_d+2D),\qquad \mathbf1_d=(1,\ldots,1).
\tag{3}
\]

Take any half-integral representative \(a=h+v\), \(v\in D\). Choose \(\varepsilon_i=1\) when \(v_i\) is even and \(\varepsilon_i=-1\) when \(v_i\) is odd. There is then an integer vector \(u\) such that

\[
a=\varepsilon/2+2u.
\tag{4}
\]

The number of negative \(\varepsilon_i\) is even, because it has the parity of \(\sum_i v_i\). Conversely, every expression (4) with an even number of negative signs belongs to \(h+D\): the coordinate sum of \(a-h=(\varepsilon-\mathbf1_d)/2+2u\) is even. Thus (4) imposes neither a missing restriction nor an extra family of vectors.

Set \(\delta=\sum_i u_i\bmod2\). Directly,

\[
\frac{(a,a)}2
=k+\sum_i\varepsilon_i u_i+2\sum_i u_i^2,
\qquad
\boxed{\delta=q_X(a)+k\quad\text{in }\mathbb F_2.}
\tag{5}
\]

This also proves independence of the representative and sign expression: \(q_X(a)\) is well defined on \(X/2X\), since replacing \(a\) by \(a+2x\) changes its half-norm by \(2(a,x)+2(x,x)\), an even integer. Addition of an element of \(2X\) preserves the half-integral type because \(2X\subset\mathbb Z^d\).

## Exact division by two

The two sets in

\[
a+2X=(a+2D)\ \sqcup\ (a+\mathbf1_d+2D)
\]

are disjoint. Negation exchanges them. Indeed,

\[
-a-(a+\mathbf1_d)
=2\left(-\frac{\varepsilon+\mathbf1_d}{2}-2u\right)\in2D,
\]

because the coordinate sum in parentheses has the parity of the number of positive signs, which is even. Negation preserves norm, so the two theta series agree over the integers. Consequently

\[
\boxed{\beta_a=\theta_{a+2D}}
\tag{6}
\]

is an exact equality of integral series, before any reduction. A half-integral coset contains no zero vector.

The coordinate sign change \(x_i\mapsto\varepsilon_i x_i\) is an isometry preserving \(D\). It also preserves \(X\), since its change to \(h\) is an integer vector with even coordinate sum. On (6) it gives the explicit bijection

\[
a+2D\longrightarrow
\left\{(2n_i+1/2)_{i=1}^d:
n\in\mathbb Z^d,\ \sum_i n_i\equiv\delta\pmod2\right\}.
\tag{7}
\]

For example, writing an input as \(a+2v\), \(v\in D\), the new integer coordinates are \(n_i=\varepsilon_i(u_i+v_i)\). Their sum has parity \(\delta\); conversely \(v_i=\varepsilon_i n_i-u_i\) has even coordinate sum whenever \(n\) satisfies (7).

## Formal series and the half-swap

Introduce the formal variable \(t=q^{1/8}\), and define

\[
P(q)=\sum_{n\in\mathbb Z}q^{(2n+1/2)^2/2}
=\sum_{n\in\mathbb Z}t^{(4n+1)^2}
=q^{1/8}\sum_{n\in\mathbb Z}q^{2n^2+n}.
\tag{8}
\]

This is an element of \(t\mathbb Z[[t]]\). Every bounded exponent receives finitely many contributions, so products, coefficientwise involutions, and reduction modulo two are well defined. In particular \(P(q)^d\in\mathbb Z[[q]]\), since \(d/8=k\). For a tuple in (7), its exponent is

\[
\sum_i\frac{(2n_i+1/2)^2}{2}
=k+\sum_i(2n_i^2+n_i)\in\mathbb Z_{\ge0},
\]

with parity \(k+\delta=q_X(a)\). Thus the original half-theta series has no unresolved fractional exponent.

Swap the first \(d/2\) entries of \(n\) with the last \(d/2\). This involution preserves both the total exponent and the parity condition in (7). Its fixed tuples have two identical halves, so their coordinate sum is even. Therefore \(\delta=1\) has no fixed tuple and every coefficient of \(\beta_a\) is even.

For \(\delta=0\), every fixed tuple is allowed. The fixed-tuple series is exactly

\[
\left(\sum_{n\in\mathbb Z}q^{2(2n+1/2)^2/2}\right)^{d/2}
=P(q^2)^{d/2}.
\]

All other tuples cancel in pairs modulo two. Frobenius in \(\mathbb F_2[[t]]\) gives \(P(q^2)=P(q)^2\) modulo two, so altogether

\[
\beta_a\equiv
\begin{cases}
P(q)^d,&\delta=0,\\
0,&\delta=1
\end{cases}
\pmod2.
\tag{9}
\]

The fixed-tuple series itself has integral \(q\)-exponents: \(P(q^2)^{d/2}=q^k(\sum_nq^{2(2n^2+n)})^{4k}\).

## The eighth power and its normalization

Applying Frobenius three times in \(\mathbb F_2[[t]]\) yields

\[
P(q)^8\equiv\sum_{n\in\mathbb Z}q^{(4n+1)^2}
=\sum_{\substack{r>0\\r\ {m odd}}}q^{r^2}.
\tag{10}
\]

The last equality has coefficient one, not two. For every positive odd \(r\), exactly one of \(r,-r\) is congruent to one modulo four. It equals \(4n+1\) for exactly one integer \(n\).

The theta definition independently fixes the normalization of \(B\):

\[
\vartheta_2(2\tau)
=2q^{1/4}\sum_{r\ge0}q^{r(r+1)},
\qquad
B=q\left(\sum_{r\ge0}q^{r(r+1)}\right)^4.
\]

Therefore

\[
B\equiv\sum_{r\ge0}q^{1+4r(r+1)}
=\sum_{r\ge0}q^{(2r+1)^2}
\pmod2.
\tag{11}
\]

Equations (10)–(11) prove \(P^8\equiv B\). Since \(d=8k\), one has \(P^d\equiv B^k\) for every positive integer \(k\), with no power-of-two restriction on \(k\). Combining this with (5) and (9) proves (1).

## Homogeneous conclusion

The established [integral coset basis](../work/order-eight-even-component-degree.md#integral-coset-polynomial) applies to \(X\): \(\beta_a\) is an integral modular form of weight \(d/2=4k\) on \(\Gamma_0(4)\). Its unique homogeneous polynomial has degree \(2k\) in \(C,B\), with basis \(C^{2k-j}B^j\). The leading terms \(q^j\) give a unit triangular coefficient matrix, so Fourier divisibility by two is equivalent to divisibility of every polynomial coefficient at this fixed weight.

For \(\delta=0\), the form \(C^kB^k\) has the same weight \(4k\), and \(C\equiv1\pmod2\) gives \(C^kB^k\equiv B^k\) as Fourier series. Subtracting it from \(\beta_a\) and applying fixed-weight saturation proves (2). For \(\delta=1\), the same saturation gives the zero homogeneous polynomial.

The surviving polynomial has \(B\)-degree exactly \(k\); its leading coefficient is one. The integer-coset classification, any coupling to another lattice, and the whole D16 orbifold consequence are outside this proof.

## Review status

All representative, sign, parity, division, and formal-series steps have been proved for arbitrary \(k\ge1\). The argument uses only coefficientwise finite involutions and formal power-series identities. No computational samples, extra subagent, canonical edit, or commit were used.

The supervising reviewer's complete independent read returned mathematical **PASS**. The only correction was a missing LaTeX backslash in display (3); no mathematical change was required. This note is frozen.
