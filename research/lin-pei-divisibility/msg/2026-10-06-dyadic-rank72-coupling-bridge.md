# Rank-seventy-two exchange coupling bridge

This bounded audit continues the [rank-seventy-two coupling request](root-rank72-coupling-next-2026-10-06.md). It independently checks the actual rank-sixteen involution and reduces its mixed norm-six contribution to one explicit root-incidence parity. No arbitrary finite isometry is treated as an actual extension, and no lattice inventory is run.

Subsequent resolution: the [rank-forty neighbor proof](2026-10-06-arithmetic-rank40-neighbor-cancellation.md), independently checked in [the complete cancellation review](2026-10-06-dyadic-rank40-cancellation-review.md), closes this actual rank-seventy-two branch. The remaining incidence parity displayed below records the earlier intermediate reduction; it is no longer an open obstruction for this branch.

## Actual integral factor

At the stated rank-seventy-two parameters, write \(P=P_F\), and let \(\rho\) be its induced involution. The actual fixed and negative eigensublattices, with the form on \(P\), are \(\sqrt2E_8\). The [independent rank-sixteen audit](2026-10-06-rank16-involution-exchange-audit.md) proves

\[
(P,\rho)\cong\bigl(E_8\perp E_8,\ (x,y)\longmapsto(y,x)\bigr).
\tag{1}
\]

Here is a separate check of its essential exclusion. Every automorphism of the \(D_{16}\) root system is a signed coordinate permutation. A two-cycle of an involution supplies a fixed root and a negated root, while a diagonal involution with eight signs of either kind supplies a root on each side. Thus \(D_{16}^+\) cannot have the two required rootless eigensublattices. For \(E_8\perp E_8\), an involution preserving both root components restricts to an involution of each \(E_8\). Every nonidentity \(E_8\) involution negates a root: otherwise its fixed space contains a regular vector, and the chamber containing that vector is preserved; the absence of a diagram automorphism for \(E_8\) forces the isometry to be the identity. The identity fixes roots. Component preservation is therefore impossible. An involutory component exchange has the form \((x,y)\mapsto(a y,a^{-1}x)\), and the integral isometry \((x,y)\mapsto(x,a y)\) conjugates it to exchange.

The complete saved rank-sixteen audit has been read independently, including its exact calculation \(O(D_{16}^+)=W(D_{16})\), conjugating map, diagonal discriminant glue and finite kernel/image. That whole-file review passes.

This normalization transports the existing coupling. More precisely, if \(h:P\to E_8\perp E_8\) is the integral isometry in (1), replace the original map \(f:P/2P\to E\) by \(f\bar h^{-1}\). This changes coordinates on the actual fiber product; it does not select a new finite coupling or assert any new extension.

## Finite decomposition

Put \(U=E_8/2E_8\), with quadratic form \(q(u)=u^2/2\bmod2\). This is the nondegenerate plus space of dimension eight, with 120 anisotropic and 135 nonzero singular vectors. The [actual quadratic coupling](2026-10-06-even-fourth-finite-coupling.md) now has the form

\[
f:U\perp U\xrightarrow{\sim}E,
\qquad f(v,u)=\bar\iota f(u,v).
\]

Define

\[
S=f(U\oplus0),\qquad S'=f(0\oplus U).
\]

Then the actual Niemeier reduction has an orthogonal decomposition

\[
J/2J=H\perp S\perp S',
\qquad \bar\iota S=S',\quad \bar\iota S'=S,
\tag{2}
\]

in which all three summands have dimension eight and plus type. The isometry \(\bar\iota\) restricts to exchange on \(E=S\perp S'\). In particular,

\[
\ker(\bar\iota-1)|_E
=\operatorname{im}(\bar\iota-1)|_E
=f\{(u,u):u\in U\},
\tag{3}
\]

a totally singular eight-space.

There is also a restriction on \(H\). Put \(N=1+\bar\iota\) on \(J/2J\). Because \(\iota^2=-1\), the determinant of \(1-\iota\) on the real rank-24 space is \(2^{12}\), and \(2J\subset(1-\iota)J\). Thus

\[
\operatorname{rank}N=12,\qquad N^2=0.
\]

Moreover

\[
q(N\bar y)=q(\bar y+\bar\iota\bar y)
=b(\bar y,\bar\iota\bar y)=0,
\]

since \(B(y,\iota y)=0\) over the lattice. Hence \(\ker N=\operatorname{im}N\) is a totally singular twelve-space. Subtracting the rank eight in (3) gives

\[
\operatorname{rank}(N|_H)=4,\qquad
\ker(N|_H)=\operatorname{im}(N|_H),
\tag{4}
\]

with a totally singular four-dimensional image. These are consequences of the actual fourvolution and the transported coupling, not sufficient conditions for an order-eight extension.

## Low coset coefficient

For \(a=(u,v)\in U\perp U\), retain the notation

\[
\theta_a=\sum_{x\in a+2P}q^{x^2/2},
\qquad
\Gamma_a=\sum_{\substack{y\in J\\\bar y\in f(a)+H}}q^{y^2/2}.
\]

Exchange equivariance gives \(\Gamma_{(u,v)}=\Gamma_{(v,u)}\). Every positive coefficient of every \(\Gamma_a\) is even by antipodal pairing. Write \(\Gamma_a[j]=[q^j]\Gamma_a\).

In \(E_8/2E_8\), every anisotropic class contains exactly one opposite root pair, while every nonzero singular class contains sixteen norm-four vectors. The first statement follows from the 240 roots and the fact that distinct root sign classes cannot agree modulo \(2E_8\). For the second, the norm-four argument in [the frozen coset-geometry proof](../work/niemeier-coset-parity.md#norm-four-geometry) applies within \(E_8\): a norm-four class has eight opposite pairs. There are 2160 norm-four vectors and 135 nonzero singular classes, so all of those classes occur. The zero class has no vector of norm two or four.

It follows by multiplying the two \(E_8\) coset series that the only nonzero coefficients needed from \(P\) are

| Type of \(a=(u,v)\), including the exchanged type | \([q]\theta_a\) | \([q^2]\theta_a\) |
| --- | ---: | ---: |
| \(q(u)=1,\ v=0\) | 2 | 0 |
| \(u\ne0,\ q(u)=0,\ v=0\) | 0 | 16 |
| \(q(u)=q(v)=1\) | 0 | 4 |

All other classes have both coefficients zero. In particular, the mixed contribution \(M\) to the norm-six shell of \(Q\) is

\[
M=\sum_{a\ne0}
\bigl([q]\theta_a\,\Gamma_a[2]
+[q^2]\theta_a\,\Gamma_a[1]\bigr).
\]

The contribution with coefficient sixteen vanishes modulo sixteen. The set \(\{(u,v):q(u)=q(v)=1\}\) is exchange-stable, so the union of its root fibers is \(\iota\)-stable. All root orbits of \(\iota\) have length four, because \(\iota^2=-1\). Its total root count is therefore divisible by four; multiplication by the coefficient four makes that contribution vanish modulo sixteen too. Combining the two root types by exchange yields

\[
\boxed{M\equiv4\sum_{q(u)=1}\Gamma_{(u,0)}[2]\pmod{16}.}
\tag{5}
\]

Define the integer

\[
A_2=\sum_{q(u)=1}\frac{\Gamma_{(u,0)}[2]}2.
\tag{6}
\]

Thus \(M\equiv8A_2\pmod{16}\). Geometrically, \(A_2\) counts opposite pairs of norm-four vectors of \(J\) whose \(S'\)-projection is zero and whose \(S\)-projection is anisotropic. Their \(H\)-projection is then also anisotropic, because their total quadratic value is zero.

## Remaining incidence parity

Let \(R_1\) be the number of roots \(\alpha\in J\) such that \(q_E(\operatorname{pr}_E\bar\alpha)=1\). This set is \(\iota\)-stable, so

\[
B_1=R_1/4
\tag{7}
\]

is the number of its four-element root orbits. If the Niemeier root number is \(24h\), the pure \(A\)-space count supplied in the request is

\[
\#A_6\equiv\sum_{\alpha\in J_2}
(-1)^{q_E(\operatorname{pr}_E\bar\alpha)}
=24h-2R_1\pmod{16}.
\tag{8}
\]

The Fourier calculation in (8) is correct. On the eight-dimensional plus space \(H\), the anisotropic Fourier sum is 120 at zero and \(-8(-1)^{q_H(v)}\) at a nonzero vector \(v\). After division by eight its zero value is \(15\equiv-1\pmod{16}\). Applying the frozen identity \(j_b(3)=2-4j_b(1)+R_b/8\), the constant sum \(2\cdot120\) vanishes modulo sixteen, and the root-count term is divisible by sixteen by the fourvolution. The remaining root contribution is \((-1)^{q_E}\), since root classes satisfy \(q_H+q_E=1\).

There are no pure \(P\)-space vectors of norm six, because that slice is \(2P\) and has minimum norm eight. Consequently (5)–(8) give the exact remaining bit

\[
\boxed{
N_3-8h\equiv8(A_2-B_1)\pmod{16}.
}
\tag{9}
\]

The requested congruence is therefore equivalent, for the actual coupling, to

\[
\boxed{A_2\equiv B_1\pmod2.}
\tag{10}
\]

The integral classification removes the \(D_{16}^+\) branch and supplies the exchanged pair of plus eight-spaces in (2). It does not by itself establish (10). The remaining task is an incidence statement about the actual Niemeier fourvolution and its actual subspaces; no cancellation or counterexample is asserted here.

## Review

The rank-sixteen audit was independently derived by its author, with a second check of the root lemma, and the complete saved file passed the present author's independent review. The present author checked all finite-space dimensions, both low coset coefficients, the orbit divisions, and the full reduction (5)–(10). This bridge note is ready for independent whole-file review.
