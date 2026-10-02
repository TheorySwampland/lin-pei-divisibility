# Weighted quotient transfer

The later [mixed-block completion](mixed-block-completion.md) proves $12\mid\dim V_n$ for every actual mixed $U_8/U_{16}$ extension, with no block-count or parity restriction. The scope and intermediate gaps described below belong to this earlier argument; they are no longer gaps in mixed-family divisibility.

The full [entry](../ENTRY.md), fixed problem, actual module coordinates, and Markdown skill were read for this note. This isolates the common geometric argument in the [balanced charge-72 theorem](unrestricted-pair-count.md) and [four-U16 theorem](four-u16-extension.md). The transfer is uniform in the block counts; proving that a critical character coefficient has a suitable weighted representation remains a separate arithmetic task.

## Exact transfer

Let $M,N\ge0$, and put

\[
A=A_8^M\perp A_{16}^N,\qquad d=5M+9N.
\]

Use the fixed actual local coordinates

\[
A_{16,i}=R_i\perp(P_i\oplus P_i^*),\qquad
q_i(z,p,x)=q_{R_i}(z)+p_1x_1+p_2x_2,
\]

where $\dim R_i=14$ and $P_i,P_i^*$ are totally singular dual planes. Define

\[
\begin{aligned}
P&=\bigoplus_{i=1}^N P_i,& P^*&=\bigoplus_{i=1}^N P_i^*,\\
W&=A_8^M\perp\bigperp_{i=1}^N R_i,&
\mathcal E&=P^\perp=W\oplus P.
\end{aligned}
\]

Thus $\mathcal E$ consists of the labels whose every $U_{16}$ coordinate lies in $E_i=P_i^\perp$, with the $U_8$ coordinates unrestricted.

Let $L\subset A$ be maximal totally singular, set $t=\dim(L\cap P)$, and let $\overline S\subset W$ be the projection of $L\cap\mathcal E$ along $P$. Then

\[
\dim\overline S=5M+7N,\qquad
L_0=\overline S\oplus P^*
\tag{1}
\]

is another maximal totally singular subspace of the same actual module space.

For any integer-valued function $F:A\to\mathbb Z$ satisfying

\[
F(v)=0\quad(v\notin\mathcal E),\qquad
F(v+p)=F(v)\quad(p\in P),
\tag{2}
\]

write $S_F(L)=\sum_{v\in L}F(v)$. The exact identity is

\[
\boxed{S_F(L)=2^t S_F(L_0).}
\tag{3}
\]

No factorization of $F$ into local functions is required. The same identity holds coefficientwise for an integer polynomial-valued function, such as a weighted orbit enumerator. Invariance in (2) includes translation of the vacuum label by a nonzero element of $P$.

To prove the assertions, use $L=L^\perp$. The pairing map $L\to P^\vee$ has rank $2N-t$, because its transpose has kernel $P\cap L^\perp=P\cap L$. Consequently

\[
\dim(L\cap\mathcal E)=d-2N+t=5M+7N+t.
\]

Projection along $P$ has kernel $L\cap P$. Its image therefore has dimension $5M+7N$, half the dimension of the nondegenerate space $W$. The quadratic form descends through the projection, so $\overline S$ is maximal totally singular in $W$. The orthogonal sum in (1) is totally singular and has dimension $d$, proving maximality of $L_0$.

Only $L\cap\mathcal E$ contributes to $S_F(L)$. Every projected label in $\overline S$ has exactly $2^t$ preimages, all with the same $F$ value by (2). Also $L_0\cap\mathcal E=\overline S$. This proves (3).

## Actual comparison extension

For $M+N>0$, every maximal singular space above specifies an actual strongly rational holomorphic simple-current extension of $U_8^{\otimes M}\otimes U_{16}^{\otimes N}$, with each indicated module occurring once. The local module positivity and pointed extension input are those of [Lam–Shimakura, Section 3 and Table 3](https://arxiv.org/html/1010.5303) and [van Ekeren–Möller–Scheithauer, Theorem 4.2](https://arxiv.org/html/1507.08142), already checked in the linked charge-72 proofs.

If $N\ge1$, $L_0$ contains each actual local transverse singular plane $P_i^*$. When

\[
M+2N=3n,\qquad n\in\mathbb Z_{\ge1},
\tag{4}
\]

the [transverse-plane theorem](transverse-plane.md) gives

\[
12\mid\dim V(L_0)_n.
\tag{5}
\]

The construction uses fixed module coordinates, without an asserted VOA lift of an arbitrary orthogonal map. It need not preserve the original extension's current algebra or local-support conditions.

If $N=0$, then $P=P^*=0$, $t=0$, and $L_0=L$. Formula (3) is still valid, but it creates no local transverse plane and supplies no new divisor. A divisor at $N=0$ requires a separate result. The zero-dimensional case $M=N=0$ is only a trivial instance of the linear-algebra identity and is outside (4).

## Critical-residue criterion

Assume (4) and $N\ge1$. Fix functions $F_1,\ldots,F_r$ satisfying (2), integers $a_1,\ldots,a_r$, and positive integers $D_1,\ldots,D_r$. They may depend on $M,N,n$, but the same functions and coefficients must be used for $L$ and its comparison $L_0$.

Suppose, for every maximal singular extension space $K\subset A$, the divisibilities

\[
D_i\mid S_{F_i}(K)
\tag{6}
\]

have been established separately, and one has a universal congruence

\[
\dim V(K)_n\equiv
\Psi(K):=\sum_{i=1}^r a_i\frac{S_{F_i}(K)}{D_i}
\pmod m
\tag{7}
\]

for a positive integer $m$. Then the exact identities (3) imply

\[
\Psi(L)=2^t\Psi(L_0),\qquad
\boxed{\dim V(L)_n\equiv2^t\dim V(L_0)_n\pmod m.}
\tag{8}
\]

This division uses exact equalities between integers, not inversion of $D_i$ modulo $m$. In particular, even denominators are allowed when (6) has been proved. The congruence (7) must also apply to $L_0$, which has local support; a formula established only under absence of local support is insufficient for this criterion.

If $m\mid12$, equations (5) and (8) prove $m\mid\dim V(L)_n$ for every such extension. Taking $m=4$ and combining with the established [framed factor-three theorem](framed-route.md) gives the stronger divisor twelve. For the exact Lin–Pei target it suffices to take

\[
m=2^{\max\{0,2-v_2(n)\}},
\]

because the framed factor three already supplies the required three-primary component. When $4\mid n$, this $m$ is one and no further two-primary argument is needed.

One may instead combine the numerators first and prove a common-denominator statement: if $H=\sum_i a_iF_i$, $D\mid S_H(K)$ for every $K$, and (7) holds with $\Psi(K)=S_H(K)/D$, the same proof applies. Individual divisibility in (6) is a convenient sufficient hypothesis, not a necessary condition on every rational representation. An additional constant term does not automatically satisfy (8); its contribution would be $(1-2^t)$ times that constant and must be controlled separately.

## Scope and review

This lemma gives a sufficient arithmetic criterion for all mixed block counts. It does not establish the weighted representation (7) in general. The [balanced triple](unrestricted-pair-count.md) uses an integral combination of two enumerator coefficients, one divided by 64. The [one-plus-four case](four-u16-extension.md) uses an integer weighted marginal with no denominator. Each proof establishes its own universal critical-residue formula before applying the comparison.

The `pair_block_replacement` and `macwilliams_relation` agents independently passed the completed note, including the general dimension formula, the $M=N=0$ and $N=0$ boundaries, actual-extension existence, universal applicability to $L_0$, separate and common denominator criteria, and the two-primary Lin–Pei specialization. No mathematical correction was needed. The arbitrary-block conclusion rests on the dimension and fiber proof, not finite sampling.
