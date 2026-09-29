# Full character stabilizer of the mixed module space

The [entry](../ENTRY.md) and [problem](../input/problem.md) determine the research scope. This note determines all orthogonal maps preserving every individual product character in the mixed block construction. It also records why odd-rank symmetries do not by themselves improve the earlier singular-plane incidence argument. The Markdown skill was read before preparing the note.

## Result

Put $U_8=V_{\sqrt2E_8}^+$ and $U_{16}=V_{\sqrt2D_{16}^+}^+$, with module spaces $A_8,A_{16}$ of dimensions ten and eighteen. For any $M,N\ge0$, let

\[
A=A_8^M\perp A_{16}^N,
\qquad
\chi_v=\prod_i\chi_{8,v_i}\prod_j\chi_{16,v_j}.
\]

Define the group by equality of the full ordinary graded characters, rather than their elliptic values:

\[
G_\chi(A)=\{g\in O(A):\chi_{gv}=\chi_v\text{ for every }v\in A\}.
\]

Then

\[
\boxed{
G_\chi(A)=
\bigl(O_{10}^+(2)\wr S_M\bigr)
\times
\bigl(G_{16}\wr S_N\bigr),
\qquad
G_{16}=2_+^{1+28}\rtimes\bigl(\mathrm{GL}(2,2)\times S_{16}\bigr).
}
\tag{1}
\]

The statement concerns the action on module labels. It does not require proving that every displayed map lifts to a VOA automorphism. The order of $G_{16}$ agrees with the automorphism-group shape stated in Lam–Shimakura immediately before Lemma 3.6, but the proof below is a direct linear argument.

In particular, there are character-preserving involutions of rank one. There are no additional orthogonal character symmetries that mix distinct blocks beyond permutations of equal blocks. The dimensions $\dim(L\cap A_i)$ for a maximal singular extension label $L$ are consequently preserved up to those permutations. Such symmetries cannot turn an extension having no local intersection into one containing a local module label.

This classifies the proposed symmetry mechanism; it is not a twelve-divisibility theorem for the remaining extension family.

## Local input

The source input is [Lam–Shimakura, Lemma 3.3, Lemma 3.6 and Table 3](https://arxiv.org/html/1010.5303). The $U_8$ nonsingular labels have lowest weight $1/2$, and every nonzero singular label has lowest weight one. The full orthogonal group acts by automorphisms. For $U_{16}$, the three nonzero labels of a distinguished singular plane $P$ are exactly the modules of lowest weight one and ground dimension sixteen. Set $E=P^\perp$. Its quotient is

\[
R=E/P=\mathcal E_{16}/\langle\mathbf1\rangle,
\qquad q_R(c)=|c|/2\pmod2.
\]

In $E$, each nonzero residual word class has four lifts, all with the same character, determined by its word weight modulo complement. The weight-two class has lowest weight $1/2$ and ground dimension one. Outside $E$, the singular and nonsingular labels form two automorphism orbits, with lowest weights one and $3/2$. All nonvacuum module weights are positive. These facts suffice for the proof; possible equalities between other orbit characters do not need to be resolved.

Use the coordinates from [mixed-block-filtration.md](mixed-block-filtration.md):

\[
A_{16}=R\perp H\perp H,
\quad v=(z,p,x),
\quad q(v)=q_R(z)+p_1x_1+p_2x_2,
\quad P=\{(0,p,0)\}.
\tag{2}
\]

## Local classification

The lowest-weight and ground-dimension characterization recovers $P$ from full characters, so $G_{16}$ is contained in its orthogonal stabilizer. Every such map induces a member of $\mathrm{GL}(P)\times O(R)$.

Inside $E$, the residual weight-two classes are distinguished by lowest weight $1/2$. There are $\binom{16}{2}=120$ of them. Regard each as a pair of coordinates. Two distinct classes have their sum in the same class exactly when their pairs share one coordinate. The resulting graph is the triangular graph on the edges of the complete graph on sixteen vertices. Its maximal cliques of size fifteen are precisely the sixteen stars: a pairwise intersecting family of edges without a common vertex has at most three members. A graph automorphism therefore permutes the stars and is induced by a unique coordinate permutation. Since these weight-two classes span $R$, the induced residual isometry group is exactly $S_{16}$.

It remains to identify the kernel and establish the converse. Write $b=b_R$. The unipotent radical consists of the maps

\[
\begin{aligned}
z'&=z+rx_1+sx_2,\\
p'&=p+(b(z,r),b(z,s))+Bx,\\
x'&=x,
\end{aligned}
\qquad r,s\in R,
\tag{3}
\]

where

\[
B_{11}=q_R(r),\qquad
B_{22}=q_R(s),\qquad
B_{12}+B_{21}=b(r,s).
\tag{4}
\]

Expanding (2) verifies orthogonality exactly when (4) holds. There are $2^{14+14+1}=2^{29}$ choices. Conversely, any kernel element fixes $P$ pointwise, acts identically on $E/P$, and induces the identity on the dual quotient $A_{16}/E$; pairing with $R$ and imposing the quadratic form give (3)–(4).

On $E$, these maps retain $z$ and change only its $P$ lift; when $z=0$ they fix the label. Outside $E$, they preserve $q$. Thus they preserve full characters. The natural block-diagonal lifts of $\mathrm{GL}(2,2)$ and $S_{16}$ also preserve full characters, proving the asserted semidirect product.

For completeness, the radical has one-dimensional center, generated by $p\mapsto p+(x_2,x_1)$. Modulo its center it identifies with $R\oplus R$. Its commutator pairing is

\[
((r,s),(r',s'))\longmapsto b(r,s')+b(s,r'),
\]

and its square form is $(r,s)\mapsto b(r,s)$. The pairing is nondegenerate and the square form vanishes on the fourteen-dimensional subspace $R\oplus0$, giving the extraspecial plus group $2_+^{1+28}$ in (1).

## Rank-one symmetry

Let $a\in R$ be the class of a word supported on two coordinates. Then $q_R(a)=1$, and the corresponding coordinate transposition is

\[
t_a(v)=v+b(v,a)a.
\tag{5}
\]

It preserves full characters and satisfies $\operatorname{rank}(1+t_a)=1$. For every maximal singular $L$ of dimension $d$, the functional $b(-,a)|_L$ is nonzero: otherwise $a\in L^\perp=L$, contradicting $q(a)=1$. Moreover $t_av\in L$ for $v\in L$ precisely when $b(v,a)=0$. Hence

\[
\dim(L\cap t_aL)=d-1.
\tag{6}
\]

The radical in (3) is generated by the one-column maps $(r,0)$ and $(0,s)$ and the central shear; each nonidentity such generator has even rank. The block-diagonal $\mathrm{GL}(2,2)$ lift also has even rank, because its actions on $P$ and its dual have equal rank. Thus the Dickson invariant $\operatorname{rank}(1+g)\bmod2$ of a member of $G_{16}$ is exactly the sign of its residual permutation in $S_{16}$.

## Recovery of the tensor factor

The following argument proves that the product in (1) is the full group. Let $C$ be the set of global module labels having lowest weight $1/2$, and join $u,v\in C$ when $u+v\in C$. Positivity of all nonvacuum weights shows that every member of $C$ is supported in exactly one block. Addition produces no edges between different blocks.

For a $U_8$ block, $C$ consists of its 496 nonsingular vectors. Adjacency is $b(u,v)=1$. This graph is connected. Indeed, for distinct orthogonal nonsingular $u,v$, the affine space

\[
b(w,u)=b(w,v)=1
\]

has direction $\langle u,v\rangle^\perp$, whose restricted polar form has rank six. Therefore the restriction of $q$ to that affine space is not constant, and some nonsingular $w$ joins both vertices. This class also spans $A_8$: for a nonzero singular $v$, choose a nonsingular $w\in v^\perp$, and write $v=w+(w+v)$.

For a $U_{16}$ block, $C$ has 480 members. Its graph replaces each vertex of the 120-vertex triangular graph by four independent vertices, with all possible edges between adjacent fibers. It is connected and spans $E$: residual word pairs span $R$, and differences inside any four-element fiber span $P$.

The connected components of $C$ therefore recover every full $A_8$ factor and every subspace $E_i$ of an $A_{16}$ factor. Their unequal sizes distinguish the two kinds. After permuting equal blocks, any member $g\in G_\chi(A)$ fixes each of these subspaces, and hence fixes $P_i=\operatorname{rad}(E_i)$.

Take a local singular label $v\in A_{16,i}\setminus E_i$. It has lowest weight one. The vector $gv$ is orthogonal to every other $E_j$ and every $A_8$ block, so its other $A_{16}$ components lie in $P_j$, and its $A_8$ components vanish. Its pairing with $P_i$ is nonzero, so its own $i$th component remains outside $E_i$ and already has lowest weight at least one. Preservation of total lowest weight and positivity now force all other components to vanish. Thus $gv\in A_{16,i}$.

The two local labels $(0,0,(1,0))$ and $(0,0,(0,1))$ are singular outside $E_i$, and together with $E_i$ span $A_{16,i}$. Therefore $g$ fixes every full block. Its restriction preserves that block's character, by applying the product-character equality to labels supported there and canceling the nonzero vacuum-character factors. The local classification completes the proof of (1).

## Limit of the singular-plane argument

This paragraph isolates a limitation of using only neighbors that meet the distinguished plane $P$. It does not address the stronger local-intersection theorem developed separately, and must not be used as an obstruction to that theorem or to Lin–Pei itself.

In a plus space of dimension $2d$, $d\ge3$, containing a fixed singular plane $P$, define a function on module labels by

\[
f(v)=\mathbf1_{\{q(v)=0,\ v\in P^\perp\setminus P\}}.
\]

It is invariant under the entire $P$ stabilizer. If $L$ is maximal singular and $j=\dim(L\cap P)$, the pairing with $P$ has rank $2-j$, so

\[
\sum_{v\in L}f(v)
=2^{d-2+j}-2^j
=2^j(2^{d-2}-1).
\tag{7}
\]

The artificial coefficient function $6f$ therefore has extension sums divisible by twelve for $j=1$, divisible by twenty-four for $j=2$, and congruent to six modulo twelve for $j=0$. It obeys every pointwise integer incidence identity and every character-symmetry equality arising from the full $P$ stabilizer. Consequently those identities and the two stated neighbor divisors alone cannot force twelve on the $P$-disjoint case. The function is not a VOA character, and no positivity, modularity or realization claim is made for it.

There is a small explicit quotient displaying how odd-rank symmetry fits this obstruction. Let $a$ be as in (5), put $W=P+\langle a\rangle$, and suppose $L\cap P=0$. Then $W\cap L=0$ since every member of $W\setminus P$ is nonsingular. Set $K=L\cap W^\perp$, of codimension three in $L$. The quotient $K^\perp/K$ is a six-dimensional plus space. Writing $y=(b(v,p_1),b(v,p_2),b(v,a))$, the sixteen maps

\[
v\longmapsto v+(p_1,p_2,a)Sy,
\qquad
S=\begin{pmatrix}r&s&r\\s&t&t\\r&t&e\end{pmatrix},
\quad r,s,t,e\in\mathbb F_2,
\tag{8}
\]

are orthogonal, preserve full local characters, and fix $W^\perp$ pointwise. On $E$ their residual action is either the identity or $t_a$; outside $E$ they preserve the quadratic value, which verifies the full-character assertion. They act regularly on the sixteen quotient generators disjoint from $P$: the map from a disjoint generator to $W^*$ is an isomorphism, so distinct matrices in (8) give distinct image generators. Formula (7) takes the exact values one, two and four on generators whose intersection with $P$ has dimensions zero, one and two. Even this larger equal-character orbit therefore leaves the indicated obstruction intact.

## One-block neighbor average

For $M+2N=3n$, write the holomorphic extension character as $Z_L=P_L(j)$. An odd $n$ forces $M$ to be odd, so at least one $U_8$ block is available. Suppose $L$ has zero intersection with that block. Maximal singularity then makes its projection onto $A_8$ surjective. Let $F_v$ be the sum of external module characters in the fiber over $v\in A_8$, and write the three local characters as $a$ for zero, $b$ for nonzero singular labels, and $c$ for nonsingular labels. Thus

\[
Z_L=aF_0+b\sum_{s\ne0,\ q(s)=0}F_s+c\sum_{q(v)=1}F_v.
\]

For each of the 527 nonzero singular local vectors $x$, let

\[
L_x=(L\cap x^\perp)+\langle x\rangle.
\]

These are actual maximal singular extension labels with a local line. There are 527, 271 and 255 nonzero singular $x$ orthogonal to $v$ when $v$ is respectively zero, nonzero singular and nonsingular. Summing $\chi_v+\chi_{v+x}$ over those $x$ gives the exact identity

\[
\boxed{
\sum_x Z_{L_x}
=510Z_L+(a+31b)\left(17F_0+\sum_{s\ne0,\ q(s)=0}F_s\right).
}
\tag{9}
\]

The factor $a+31b$ is the character of the holomorphic $E_8$ lattice extension, $E_4/\eta^8$, and vanishes at the cubic elliptic point. Equation (9) then has coefficient 510 on the original elliptic value. Its two-adic valuation is one, so the known twelve-divisibility of all these line neighbors proves only evenness of $P_L(0)$. The constant-term congruence modulo 24 and the existing framed factor three then recover six-divisibility of the original critical dimension. The fact that $M$ is odd supplies the block needed for this calculation, but does not remove that factor two. This is an explicit failed average, rather than a general impossibility claim about arguments using $U_8$.

## Verification

The source table was checked directly in the primary HTML. The `parabolic_dickson` agent independently derived the local group, rank-one symmetry and invariant witness, and independently audited the tensor-factor recovery proof. The separate `/root/modular/stabilizer_review` agent reviewed the assembled note and passed the full group classification, the order-sixteen quotient action, the witness formula, the line-neighbor identity and the complete script. The route lead also read the assembled proof and reran the script successfully. The exact command is

```bash
uv run research/lin-pei-divisibility/work/character_stabilizer_check.py
```

It checks connectivity and span of both minimal-weight graphs; all 1024 coefficient identities in the $U_8$ line-neighbor average; orthogonality and module-orbit preservation for the residual transposition and three radical elements on every one of the $2^{18}$ local labels; and all thirty generators in the six-dimensional quotient, including the order-sixteen action and the witness values. The finite checks support the displayed formulas; the arbitrary-block classification rests on the proof above, not sampling or enumeration of extensions.
