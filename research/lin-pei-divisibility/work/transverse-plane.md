# Mixed extension from a singular plane

The later [mixed-block completion](mixed-block-completion.md) proves $12\mid\dim V_n$ for every actual mixed $U_8/U_{16}$ extension, with no block-count or parity restriction. The scope and intermediate gaps described below belong to this earlier argument; they are no longer gaps in mixed-family divisibility.

The [entry](../ENTRY.md) and [problem](../input/problem.md) determine the scope of this note. The preceding [quadratic ground-count theorem](quadratic-ground-count.md) remains unchanged. The result here uses full characters and actual lattice currents to remove every block-count restriction from six-divisibility, and to prove twelve-divisibility for two specified subfamilies. The Markdown skill was read before preparing this note.

## Result

Write

\[
U_8=V_{\sqrt2E_8}^{+},\qquad U_{16}=V_{\sqrt2D_{16}^{+}}^{+},
\qquad M,N\ge0,\qquad M+2N=3n>0.
\]

Let $\mathfrak V(L)$ be any holomorphic simple-current extension of $U_8^{\otimes M}\otimes U_{16}^{\otimes N}$, indexed by a maximal totally singular subspace

\[
L\subset A_8^M\oplus A_{16}^N,
\qquad d=\dim L=5M+9N.
\]

Then

\[
\boxed{6\mid\dim\mathfrak V(L)_n.}
\tag{1}
\]

There is no restriction on $N$. In particular, this proves the full Lin–Pei target for every even $n$ in this entire mixed family, including all $U_{16}^{\otimes9}$ extensions at charge 144.

In one $A_{16}$ coordinate, let $P$ denote the distinguished singular plane consisting of the vacuum and the three nonzero modules of lowest-space dimension sixteen. The stronger conclusion

\[
\boxed{12\mid\dim\mathfrak V(L)_n}
\tag{2}
\]

holds if either of the following conditions holds in any one such coordinate:

* $L\cap P\ne0$, where $P$ is embedded locally, with zero in every other coordinate.
* $L$ contains a local totally singular plane $X$ satisfying $X\cap P^\perp=0$.

For the second condition, projection $X\longrightarrow A_{16}/P^\perp$ is an isomorphism; every nonzero vector of $X$ is an $S_{16}$ label, with ground weight one and ground-space dimension one. The condition is stronger than merely $X\cap P=0$. Either condition proves Lin–Pei for all $n$ in its subfamily. The pure $U_8$ family, $N=0$, already satisfies (1) and the full target by the [Reed–Muller block theorem](reed-muller-extension.md); below assume $N>0$ and choose one $U_{16}$ coordinate.

## Actual extension and character

The spaces $A_8,A_{16}$ are nonsingular plus-type quadratic spaces over $\mathbb F_2$, of dimensions ten and eighteen. All their module labels are self-dual simple currents, and all nonvacuum modules have positive conformal weight. A maximal totally singular subspace gives an actual strongly rational holomorphic extension, with each of its modules occurring exactly once. These hypotheses and their arbitrary tensor-product scope were audited in [mixed-block-filtration.md](mixed-block-filtration.md), using [van Ekeren–Möller–Scheithauer, Theorem 4.2](https://arxiv.org/html/1507.08142).

Use the local coordinates

\[
A_{16}=R\perp H\perp H,
\qquad q(z,p,x)=q_R(z)+p_1x_1+p_2x_2,
\qquad P=\{(0,p,0)\}.
\]

Thus $E=P^\perp=\{x=0\}$. Define

\[
T(z,p,x_1,x_2)=(z,p+(x_2,x_1),x_1,x_2),
\tag{3}
\]

and extend it by the identity on every other coordinate. This is an orthogonal involution, since its change to $q$ is $x_1x_2+x_2x_1=0$. It fixes $E$ pointwise. Outside $E$, the singular labels form one automorphism orbit and the nonsingular labels form another. Hence

\[
\operatorname{ch}M_{Tv}=\operatorname{ch}M_v
\quad\text{for every actual local module label }v.
\tag{4}
\]

The orbit input is [Lam–Shimakura, Table 3 and Lemma 3.6](https://arxiv.org/html/1010.5303). Equality (4) concerns full graded characters, not only lowest terms or elliptic values. All characters use the ordinary normalization $\operatorname{Tr}q^{L_0-c/24}$, so no choice of intertwiner phase enters it. The argument does not require $T$ to lift to a VOA automorphism.

## A local line gives twelve

Let $L\cap P\ne0$. An automorphism of $U_{16}$ sends the chosen nonzero label to $[0]^-$, since the three nonzero labels of $P$ are in one orbit. After this conjugation, $\mathfrak V(L)$ contains the local lattice VOA $V_{L_0}$, where

\[
L_0=\sqrt2D_{16}^{+}
=\sum_{i,j}\mathbb Z(\alpha_i+\alpha_j)
+\mathbb Z\frac{\alpha_{(1^{16})}}2,
\qquad(\alpha_i,\alpha_j)=2\delta_{ij}.
\tag{5}
\]

The tensor product of $V_{L_0}$ with the remaining blocks is a full rational subVOA. Its ordinary module decomposition has lattice factors $V_{L_0+\mu}$ with $\mu\in L_0^*$. Thus every vector of $L_0$ has semisimple integral zero-mode charges on the entire extension, not merely on its local lattice subVOA.

Take

\[
h=\alpha_1+\alpha_2,\qquad h'=\alpha_1+\alpha_3.
\]

Both lie in $L_0$, their zero modes commute, and $B(h,h')=2$. The reviewed [integral-charge current criterion](voa-route.md) gives $24\mid B(h,h')\dim\mathfrak V(L)_n$, proving (2). This uses the explicit cross-pairing two; no assertion that these currents form an ideal of the full weight-one Lie algebra is needed.

## Six-plane character identity

Now suppose $L\cap P=0$ and put

\[
K=L\cap P^\perp.
\]

Maximal singularity gives $L=L^\perp$. The annihilator in $P$ of the pairing with $L$ is therefore $P\cap L=0$, so $L\longrightarrow P^*$ has rank two and $\dim K=d-2$. The quotient

\[
Q=K^\perp/K
\]

is a four-dimensional nonsingular plus-type quadratic space. It contains the singular planes $\overline L=L/K$ and $\overline P=(K+P)/K$, which intersect trivially.

The shear fixes $K$ pointwise. If $v\in L$ and $Tv\in L$, then $Tv-v=(0,(x_2,x_1),0)\in L\cap P$, so $x=0$ and $v\in K$. Therefore $L\cap TL=K$. The three planes

\[
\overline L,\quad\overline P,\quad\overline{TL}
\]

are pairwise disjoint except at zero and form one of the two families of maximal singular planes in $Q$. Write $\overline Y_1,\overline Y_2,\overline Y_3$ for the other family, and let $Y_i\subset K^\perp$ be their full preimages. Every $Y_i$ is maximal totally singular in the original module space.

Each $\overline Y_i$ meets $\overline P$ in a line. Because $P\cap K=0$, its nonzero vector has an actual local representative $p\in P$. Full preimage means $p\in Y_i$: this is a local $P$ line in the ambient space, not only a statement in the quotient. Consequently, the preceding current argument proves

\[
12\mid\dim\mathfrak V(Y_i)_n\qquad(1\le i\le3).
\tag{6}
\]

Every nonzero singular vector of $Q$ belongs to one plane in each family; zero belongs to three planes in each. The resulting pointwise integer incidence identity lifts to $K^\perp$. Summing the actual module characters gives

\[
\operatorname{ch}\mathfrak V(L)
+\operatorname{ch}\mathfrak V(K+P)
+\operatorname{ch}\mathfrak V(TL)
=\sum_{i=1}^3\operatorname{ch}\mathfrak V(Y_i).
\]

All six terms are actual holomorphic extensions by the audited extension theorem. Since (4) gives equality of the first and third characters, this becomes

\[
\boxed{
2\operatorname{ch}\mathfrak V(L)
=\sum_{i=1}^3\operatorname{ch}\mathfrak V(Y_i)
-\operatorname{ch}\mathfrak V(K+P).
}
\tag{7}
\]

The extension $\mathfrak V(K+P)$ also contains a local $P$ line, so twelve-divisibility of all four terms on the right proves $12\mid2\dim\mathfrak V(L)_n$, hence (1). In fact the distinguished neighbor is divisible by 24, as shown next. This proof uses an exact character identity; it does not assume a general orbifold closure or reverse transfer statement.

## A local transverse plane gives twelve

First, the extension supported on the local plane $P$ is a lattice VOA with a norm-two vector. Its labels are $[0]^+,[0]^-,[\alpha_1]^+,[\alpha_1]^-$, and their extension is $V_{L_0+\mathbb Z\alpha_1}$. Thus $\mathfrak V(K+P)$ contains an embedded affine $\mathfrak{sl}_2$ at level one.

For any holomorphic charge-$24n$ VOA $W$ with such an embedded algebra, let $H$ be its coroot, so $B(H,H)=2$. The invariant symmetric form on $W_n$ makes it an orthogonal finite-dimensional $\mathfrak{sl}_2$ representation, and therefore $\operatorname{Tr}_{W_n}H_0^2\in4\mathbb Z$. The exact current identity gives

\[
\operatorname{Tr}_{W_n}H_0^2
=2\left(\frac{\dim W_n}{12}-2S_n(W)\right),
\qquad S_n(W)\in\mathbb Z,
\tag{8}
\]

so $24\mid\dim W_n$. The argument in [voa-route.md](voa-route.md) applies to this embedded algebra whether or not it is an ideal of $W_1$. The stronger conclusion uses the orthogonal $\mathfrak{sl}_2$ representation, not merely an integral current of norm two.

Suppose now that $L$ contains a local totally singular plane $X$ with $X\cap P^\perp=0$. Then $L\cap P=0$, $P\oplus X$ is nondegenerate, and $K\subset(P\oplus X)^\perp$. Dimensions identify $Q$ with the local space $P\oplus X$, and $L=K\oplus X$. In this identification the other three planes are generated by a nonzero $p\in P$ and the unique nonzero $x\in X$ orthogonal to $p$. Each has one nonzero $P$ label and two $S_{16}$ labels. Their full preimages are the direct sums with $K$.

For each such local plane, send $p$ to $[0]^-$ by an automorphism of $U_{16}$. Its orthogonal $S_{16}$ label is then untwisted, by [Lam–Shimakura, Lemma 3.2](https://arxiv.org/html/1010.5303). It has a representative

\[
\lambda=\frac{\alpha_{(1^{16})}}4-\frac{\alpha_c}2,
\qquad c\in\mathcal E_{16},\qquad (\lambda,\lambda)=2,
\qquad 2\lambda\in L_0.
\]

The four labels are $[0]^+,[0]^-,[\lambda]^+,[\lambda]^-$. Their extension is $V_{L_0+\mathbb Z\lambda}$, with a norm-two vector. This identification uses the lattice module decomposition and uniqueness of the simple-current extension; compare [Lam–Shimakura, Lemma 5.4](https://arxiv.org/html/1010.5303) and the general uniqueness statement [Carnahan, Theorem 2.2.13(4)](https://arxiv.org/html/1408.5215).

Every one of the four neighbors on the right of (7) now contains an embedded level-one $\mathfrak{sl}_2$, so each critical dimension is divisible by 24. Equation (7) gives $24\mid2\dim\mathfrak V(L)_n$, proving (2) under the second condition.

## Balanced example and cancellation

The [balanced construction](balanced_ground_example.py) from the preceding note contains the local plane $\langle x_i,y_i\rangle$ in each $U_{16}$ coordinate, with zero $p$ and residual coordinates. It satisfies $X\cap P^\perp=0$. Hence every maximal singular gluing extending that fixed twelve-dimensional $W$ satisfies (2), regardless of the isometry used to glue $W^\perp/W$ to $A_8^3$.

For the particular explicit gluing in that program, the new [full ground-count computation](structured_ground_count.py) gives the following count, where $a,b,c$ are the numbers of $S_{16},B_{16},B_8$ labels:

| $(a,b,c)$ | Exact count | Residue modulo four |
| --- | --- | --- |
| $(0,3,3)$ | $5684$ | $0$ |
| $(1,1,3)$ | $55248$ | $0$ |
| $(1,2,2)$ | $546258$ | $2$ |
| $(2,0,2)$ | $539064$ | $0$ |
| $(2,1,1)$ | $156096$ | $0$ |
| $(3,0,0)$ | $594$ | $2$ |
| Total | $1302944$ | $0$ |

Thus the exceptional all-$S_{16}$ pattern is canceled by the $S_{16}B_{16}^2B_8^2$ family. These are exact ground counts, not the full integer value of $\dim\mathfrak V(L)_3$; equality to that dimension is modulo four, as established in the preceding [ground-count reduction](maximal-singular-parity.md). Equation (7) proves total divisibility throughout the gluing family without enumeration.

## Review and scope

The independent `reed_muller_review` agent audited both assembled conclusions. Its final review passed the actual extension hypotheses, preservation of full module characters, six-plane geometry and its ambient local representatives, lattice-charge integrality, and the embedded level-one $\mathfrak{sl}_2$ argument. The research lead separately checked the quotient geometry, current cross-pairing, and both programs.

The exact verification commands are

```bash
uv run research/lin-pei-divisibility/work/transverse_plane_check.py
uv run research/lin-pei-divisibility/work/structured_ground_count.py
```

Both passed. The first verifies the six planes and their pointwise integer incidence identity, and checks the shear against the quadratic form and module-orbit labels on all $2^{18}=262144$ local labels. The second exactly counts all six ground-pattern families for the specified balanced charge-72 extension and reproduces the table above. Neither program is a classification or sampling proof; the uniform theorem is the character and current argument (5)–(8).

The result removes the previously remaining mixed-block parity question for every even $n$, with no bound on $N$. For odd $n$, twelve-divisibility still requires an additional argument when neither local condition holds and the earlier block theorem does not apply. In particular, this note does not prove the full target for every $U_8\otimes U_{16}^{\otimes4}$ extension at charge 72, nor for arbitrary framed VOAs.
