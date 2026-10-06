# Rank-sixteen involution exchange audit

This independent bounded audit answers the lattice question in [the rank-seventy-two coupling request](root-rank72-coupling-next-2026-10-06.md). No shell enumeration is used. Only this new message is written; the canonical and frozen files are unchanged.

## Claim

Let $P$ be a positive definite even unimodular lattice of rank sixteen, and let $\rho\in O(P)$ be an involution. Suppose its integral eigensublattices

\[
P^+=P\cap\ker(\rho-1),\qquad P^-=P\cap\ker(\rho+1)
\]

are both isometric to $\sqrt2 E_8$, where this notation multiplies the $E_8$ bilinear form by two. Then there is an integral isometry of pairs

\[
(P,\rho)\cong\bigl(E_8\perp E_8,\ (x,y)\longmapsto(y,x)\bigr).
\]

Conversely, exchange on $E_8\perp E_8$ has precisely the two required eigensublattices. Thus there is exactly one conjugacy class of the lattice and involution under the stated hypothesis.

The rank-sixteen classification $P\cong E_8\perp E_8$ or $D_{16}^+$ is the input specified in the request. The argument below determines which integral involution can occur. In fact, exclusion of the other cases uses only that both eigensublattices contain no norm-two vector.

## Root lemma

Every involution of $E_8$ has a root that it fixes or negates. More strongly, every nonidentity involution negates a root.

To prove this, let $g\in O(E_8)$ satisfy $g^2=1$ and decompose its real space as $V=V^+\perp V^-$. Suppose that $V^-$ contains no root. For each root $r$, its hyperplane $r^\perp$ then does not contain $V^+$: containment would say $r\in(V^+)^\perp=V^-$. The finite union of these proper hyperplanes cannot cover $V^+$, so choose a regular vector $v\in V^+$, meaning one on no root hyperplane.

There is a unique open Weyl chamber $C$ containing $v$. Since $g$ fixes $v$ and permutes root hyperplanes, it preserves $C$. Consequently it permutes the simple roots determined by $C$ and induces an automorphism of their Dynkin diagram. The $E_8$ diagram has no nonidentity automorphism: its unique trivalent vertex has arms of lengths one, two, and four. Thus $g$ fixes every simple root. They span $V$, so $g=1$.

This proves the stronger statement by contraposition. The identity fixes every root. The argument requires neither an involution classification nor a list of conjugacy classes. The chamber argument was also independently checked by a second reviewer.

## Exclusion of $D_{16}^+$

Use the usual realization

\[
D_{16}=\{z\in\mathbf Z^{16}:\textstyle\sum_i z_i\equiv0\pmod2\},
\qquad
D_{16}^+=D_{16}\cup\left(\tfrac12(1,\ldots,1)+D_{16}\right).
\]

Its norm-two vectors are exactly the $D_{16}$ roots $\pm e_i\pm e_j$, with $i\ne j$: a vector in the half-integral coset has norm at least $16/4=4$. Every integral lattice isometry therefore preserves this root system.

The full automorphism group of the $D_{16}$ root system consists of signed coordinate permutations. This is the elementary root-system description $W(D_{16})\rtimes\operatorname{Aut}(\text{Dynkin diagram})$: the Weyl group gives permutations with an even number of sign changes, and the nontrivial diagram symmetry gives one further sign change.

In fact the exact integral automorphism group is $O(D_{16}^+)=W(D_{16})$. Put $s=\tfrac12(1,\ldots,1)$. A permutation fixes $s$, while changing the signs in a coordinate set $S$ sends it to $s-\sum_{i\in S}e_i$. This lies in $s+D_{16}$ exactly when $|S|$ is even. Odd sign changes exchange the two half-integral spinor cosets and do not preserve the chosen overlattice. There are no further isometries, because every isometry has already been seen to preserve the $D_{16}$ root system. For the following direct exclusion, even the larger signed-permutation group is harmless.

Write the putative involution as a signed coordinate permutation. Its permutation part has only cycles of lengths one and two. If it has a two-cycle on $i,j$, involutivity forces

\[
\rho e_i=a e_j,\qquad \rho e_j=a e_i,
\qquad a\in\{1,-1\}.
\]

Then the two roots

\[
e_i+a e_j\in P^+,
\qquad
e_i-a e_j\in P^-
\]

have norm two. This contradicts the minimum norm four of $\sqrt2 E_8$.

If there is no two-cycle, the involution is diagonal with signs. Its two eigenspaces both have dimension eight, so there are eight coordinates of each sign. Two coordinates with the same sign again give a norm-two root in that eigensublattice. This also contradicts the hypothesis. Hence $D_{16}^+$ cannot occur.

## Integral exchange normal form

It remains to consider $P=E_8\perp E_8$. Its norm-two root system has exactly two irreducible components, and an integral lattice isometry must permute them. Because each component generates its $E_8$ lattice, preserving the two root components is equivalent to preserving the two integral summands.

If $\rho$ preserved both summands, it would restrict to an involution on each $E_8$. The root lemma supplies a root in a plus or minus eigensublattice of a restriction. That root also lies in $P^+$ or $P^-$, which is impossible. Therefore $\rho$ exchanges the two summands.

There are integral $E_8$ isometries $a,b$ with

\[
\rho(x,y)=(a y,b x).
\]

The equation $\rho^2=1$ gives $ab=ba=1$, hence $b=a^{-1}$. The integral lattice isometry

\[
h(x,y)=(x,a y)
\]

then satisfies

\[
h\rho h^{-1}(x,y)=(y,x).
\]

This is conjugacy by an actual automorphism of the integral lattice, not merely an identification of rational eigenspaces or finite discriminant forms.

For exchange, the integral eigensublattices are

\[
P^+=\{(x,x):x\in E_8\},\qquad
P^-=\{(x,-x):x\in E_8\}.
\]

The pairing on either is twice the $E_8$ pairing. Both are therefore $\sqrt2 E_8$, as required.

## Integral glue and residue action

The normal form also retains the concrete glue between the two eigensublattices. Put $K=E_8$ and identify each eigensublattice with $K$ carrying the doubled form. Its dual is then identified with $\tfrac12 K$. The decomposition

\[
(u,v)=\left(\frac{u+v}{2},\frac{u+v}{2}\right)
+\left(\frac{u-v}{2},-\frac{u-v}{2}\right)
\]

shows that the glue subgroup in the two discriminant groups is

\[
\left\{(\bar c,\bar c):\bar c\in K/2K\right\}.
\]

In particular $[P:P^+\perp P^-]=2^8$. On

\[
P/2P\cong(K/2K)\oplus(K/2K),
\]

the actual induced involution is exchange, and

\[
\ker(\bar\rho-1)=\operatorname{im}(\bar\rho-1)
=\{(\bar x,\bar x):\bar x\in K/2K\}.
\]

This common subspace has dimension eight and is totally singular for $q_P(\bar u)=u^2/2\pmod2$: for a diagonal vector the value is $x^2\equiv0\pmod2$, because $K$ is even.

The result fixes the rank-sixteen lattice, its integral involution, and its internal eigensublattice glue. Admissibility of a coupling to the Niemeier lattice still requires the actual equivariant quadratic coupling and extension hypotheses from the parent investigation; no arbitrary finite isometry has been promoted to such an extension here.
