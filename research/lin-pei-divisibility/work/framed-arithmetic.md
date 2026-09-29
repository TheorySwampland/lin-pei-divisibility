# Arithmetic from a genuine Ising frame

The full [entry](../ENTRY.md) and [fixed problem](../input/problem.md) were read on 2026-09-29. This note uses the genuine, unsymmetrized Ising decomposition of a strongly rational holomorphic VOA of central charge $24n$. It does not assume internal-orbifold closure or a TMF lift. The Markdown skill was read and applied.

## Result

Let $V$ be such a framed VOA, let $D$ be its binary $1/16$-support code, let $s=\dim D$, and put $d=\dim V_n$. Then

\[
\boxed{3\mid d.}
\]

This holds even when $3\mid n$. The following stronger statements also hold:

| Frame condition | Conclusion |
| --- | --- |
| $s\le6$ | $24\mid d$ |
| $s\le7$ | $12\mid d$ |
| $s\le8$ | $6\mid d$ |

Consequently the full Lin–Pei target holds for every framed VOA admitting a frame with $s\le7$, and for every framed VOA admitting a frame with $s\le8$ when $n$ is even. These are sufficient conditions on an actual frame; this note does not assert that every framed VOA admits one of these dimensions.

The proof gives a more local criterion below, including cases with larger $s$. The general framed $2$-primary question remains unresolved here.

## Ising trace

Write $r=48n$ and let $e_1,\ldots,e_r$ be the frame conformal vectors. Each generates $L(1/2,0)$, and $\omega=\sum_i e_i$. Set $L_i(0)=o(e_i)$. The vector

\[
v_i=e_i-\frac{\omega}{r}
\]

is a primary vector of weight two for the total Virasoro algebra: $L(2)e_i=\tfrac14\mathbf1$, $L(2)\omega=12n\mathbf1$, and every other positive Virasoro mode kills the indicated difference. It therefore also has square-bracket weight two.

Zhu modularity makes $Z_V(v_i,\tau)$ a scalar weakly holomorphic modular form of weight two. The scalar multiplier is trivial because holomorphicity makes the modular representation one-dimensional and $c=24n$ makes its $T$-multiplier one. The corresponding differential on $X(1)$ has no pole away from the unique cusp, so its residue is zero. Thus its constant coefficient vanishes. At the distinguished grade $n$ this gives

\[
\operatorname{Tr}_{V_n} L_i(0)=\frac{n}{48n}d=\frac d{48}.
\tag{1}
\]

The insertion-independent modular representation is stated in [Dong–Mason, Proposition 3.1 and equation (3.4)](https://arxiv.org/abs/math/0201318). The same weight-two residue argument was independently established for the [current-algebra trace](voa-route.md).

Let $\tau_i$ be the Miyamoto involution of $e_i$ and set

\[
a_i=\dim (V_n)^{-\tau_i}.
\]

The genuine tensor decomposition has $L_i(0)$-eigenvalues in

\[
\mathbb Z_{\ge0},\qquad
\tfrac12+\mathbb Z_{\ge0},\qquad
\tfrac1{16}+\mathbb Z_{\ge0}.
\]

The last summand is exactly the negative eigenspace of $\tau_i$. Multiplying (1) by 48 and reducing the eigenvalues modulo 24 gives

\[
\boxed{d\equiv3a_i\pmod{24}.}
\tag{2}
\]

In particular $3\mid d$ and $a_i\equiv d/3\pmod8$. The frame decomposition and these three highest weights are the content of [Dong–Griess–Höhn, Definition 2.1 and Theorem 2.3](https://arxiv.org/abs/q-alg/9707008). A symmetrized polynomial with merely integral coefficients does not supply the individual operators or integral unsymmetrized multiplicities used in (1)–(2).

For a binary word $\delta$, put $\tau_\delta=\prod_i\tau_i^{\delta_i}$ and $a_\delta=\dim(V_n)^{-\tau_\delta}$. Simultaneous eigenspaces show

\[
a_\delta\equiv\sum_i\delta_i a_i
\equiv\operatorname{wt}(\delta)\,d/3\pmod2.
\tag{3}
\]

Thus every even-weight product has even negative-eigenspace dimension **at grade $n$**. No assertion for all grades is intended.

## Sector multiplicity

Write $C=D^\perp$, and let $V^I$ be the code-VOA sector of support $I\in D$. For $I\ne0$ put $t=|I|$, $u_I=\operatorname{rank}(D\to\mathbb F_2^I)$, and $\mu_I=t/2-u_I$. The exact multiplicity proved and source-audited in the [framed route](framed-route.md) is

\[
m_I=2^{\dim C_I-t/2}=2^{t/2-u_I}=2^{\mu_I}.
\tag{4}
\]

Here $C_I$ consists of the codewords supported on $I$. Every Ising constituent in this sector has multiplicity $m_I$, and its outside $0,1/2$ labels form one coset of the projection of $C$ to $I^c$.

Let $d_I=\dim(V^I)_n$. Every coordinate satisfies

\[
a_i=\sum_{I\ni i}d_I.
\tag{5}
\]

Only supports $t\le16n$ can occur in this sum, since the $1/16$ factors alone have conformal weight $t/16$. In particular the full support, whose ground weight is $3n$, does not contribute. Every contributing nonzero support is therefore proper. Because $\mathbf1\in D$, its complement $\mathbf1+I$ is a nonzero word in the kernel of restriction to $I$. Hence

\[
u_I\le s-1,\qquad \mu_I\ge t/2-s+1.
\tag{6}
\]

The code $D$ is triply even, so its nonzero support sizes are at least eight. For $t\ge16$, (6) immediately gives

\[
2^{\max(0,9-s)}\mid d_I.
\tag{7}
\]

The weight-eight sector needs additional counting when (4) alone is too weak.

## Odd coset count

Fix $|I|=8$, and write $u=u_I$ and $k=s-u$. Let $H$ be the codewords of $D$ supported on $I^c$, viewed as a code of length $L=48n-8$. Then $\dim H=k\ge1$, $H$ is triply even, and $\mathbf1_{I^c}\in H$. Linear duality gives

\[
\operatorname{proj}_{I^c} C=H^\perp.
\tag{8}
\]

Choose a basis for $H$ whose first row is $\mathbf1_{I^c}$. Partition the coordinates of $I^c$ into classes having the same column in this basis. Every class size is divisible by $2^{b(k)}$, where

\[
b(k)=\max\{0,\min\{3,5-k\}\}.
\tag{9}
\]

For $k=1$ there is only one class, of length $L\equiv8\pmod{16}$. For $k\ge2$, inclusion–exclusion expresses each class size using intersections of at most $k-1$ supports. Triply evenness gives divisibility by eight for one support, by four for a pairwise intersection, and by two for a triple intersection. The pairwise assertion follows from the weight of a sum of two codewords; the triple assertion follows by the inclusion–exclusion expression for the weight of a sum of three. These are precisely the bounds in (9) for $k=2,3,4$; for $k\ge5$ the stated bound is tautological.

Let $a,b,c$ denote the Ising characters of highest weights $0,1/2,1/16$. The outside labels in $V^I$ form a coset $x+H^\perp$. Since $t/16=1/2$, integrality of the total conformal grading forces every word in this coset to have odd weight. Membership in the coset depends only on the parity of the number of chosen labels in each column class. Therefore its weight enumerator is a sum of products of even- and odd-weight enumerators on individual classes, with at least one odd class in every product.

If a class has length $\ell$ divisible by $2^{b(k)}$, then for odd $j$

\[
j\binom\ell j=\ell\binom{\ell-1}{j-1}
\]

shows $2^{b(k)}\mid\binom\ell j$. Thus every coefficient of the odd enumerator of that class has the indicated factor. It follows that every coefficient of the whole outside coset enumerator is divisible by $2^{b(k)}$.

The sector character is $2^{4-u}c^8$ times that enumerator. Consequently

\[
2^{4-u+b(s-u)}\mid d_I.
\tag{10}
\]

The integer exponent $4-u$ is nonnegative; alternatively, restriction of a triply even code to a support of one of its words is doubly even and self-orthogonal, so $u\le4$ here.

For $s\le6$, $s=7$, and $s=8$, the exponent in (10) is at least three, two, and one respectively. To check the general inequality, if $b(k)=3$ the claim follows from $u\le4$; otherwise $4-u+b(k)$ is at least $9-s$ whenever that number is positive. Combining this with (7), every nonzero contributing sector has dimension divisible by eight, four, or two in the respective cases. Equations (5) and (2) prove the result table.

## Local criterion

For $a\in\{1,2,3\}$ it suffices that one coordinate $i$ have $2^a\mid d_I$ for every contributing $I\ni i$; then (2) gives

\[
3\cdot2^a\mid d.
\tag{11}
\]

This can be certified from the actual code and module decomposition by (4), (7), (10), or by a stronger coset count. In particular, discard $|I|>16n$, compute the ranks of restriction maps for the remaining supports, and use the odd-coset count on weight-eight supports. This criterion can apply when $s>8$ and the dimension-only bound no longer helps. Its exponent is limited to three because (2) is a congruence modulo 24; an arbitrary higher power of two does not follow from the same argument.

One can also take an integral linear combination of the coordinate traces:

\[
d\sum_i\lambda_i\equiv
3\sum_I\left(\sum_{i\in I}\lambda_i\right)d_I
\pmod{24}.
\tag{12}
\]

If $\sum_i\lambda_i$ is odd and each summand on the right is divisible by $3\cdot2^a$, then $2^a\mid d$. This gives a finite linear congruence criterion using the actual support multiplicities without assuming an orbifold transfer theorem.

## Direction of an orbifold argument

The separate internal-involution calculation gives, under its stated hypotheses,

\[
d_W\equiv2d_V-3a_\delta\pmod{24}.
\]

Equation (3) controls the original VOA's even-weight Miyamoto products. It must not be used to propagate a $2$-primary theorem backward from $W$ to $V$: even $4\mid a_\delta$ and $4\mid d_W$ imply only $2\mid d_V$. Moreover the reverse orbifold's negative eigenspace is a different space. No full framed $2$-primary closure result is asserted from that congruence.

## Review

The `trace_review` agent independently checked (1)–(3) against the primary modularity and frame sources and found no gap. After the sector argument was proposed, the same agent independently derived the column-class estimate (9), the odd-coset divisibility, and the result table. The research lead independently obtained the same counting bound. These arguments use exact algebraic identities, not a finite sample of characters.

What remains for the entire framed subclass is the missing $2$-primary divisibility for frames not covered by the local criterion. At arbitrary $s$, the multiplicity bound permits $m_I=1$, and (9) permits odd column-class sizes. The present estimates therefore stop supplying a power of two; this observation does not establish that every permitted coset occurs in an actual holomorphic extension. Compatibility among different actual sectors, or a further invariant, is still needed in those cases.
