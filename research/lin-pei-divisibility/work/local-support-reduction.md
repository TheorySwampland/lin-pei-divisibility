# Local support reduction

The later [mixed-block completion](mixed-block-completion.md) proves $12\mid\dim V_n$ for every actual mixed $U_8/U_{16}$ extension, with no block-count or parity restriction. The scope and intermediate gaps described below belong to this earlier argument; they are no longer gaps in mixed-family divisibility.

The [entry](../ENTRY.md), [problem](../input/problem.md), current status, and Markdown skill were read for this continuation. This note strengthens the reviewed [singular-plane theorem](transverse-plane.md). It uses its completed six-extension identity and leaves that proof unchanged.

## Result

Let

\[
U_8=V_{\sqrt2E_8}^{+},\qquad U_{16}=V_{\sqrt2D_{16}^{+}}^{+},
\qquad M+2N=3n>0,
\]

and let $\mathfrak V(L)$ be a holomorphic simple-current extension of $U_8^{\otimes M}\otimes U_{16}^{\otimes N}$, specified by a maximal totally singular subspace

\[
L\subset A_8^M\oplus A_{16}^N.
\]

Suppose $L$ contains a nonzero vector supported on just one tensor coordinate. Then

\[
\boxed{12\mid\dim\mathfrak V(L)_n.}
\tag{1}
\]

This holds for every positive $n$, with no bound on the number or type of blocks. The local vector is automatically singular. In particular, a single local $S_{16}$ line suffices; a two-dimensional transverse plane is no longer required.

Consequently, any counterexample within the mixed family must, in every such presentation, satisfy

\[
\boxed{L\cap A_i=0\quad\text{and}\quad\pi_i(L)=A_i
\quad\text{for every tensor coordinate }i.}
\tag{2}
\]

Here $A_i$ is the individual ten- or eighteen-dimensional local module space, embedded with zero in the other coordinates, and $\pi_i$ is its coordinate projection. These are necessary conditions for a counterexample, not an existence assertion. They require no minimization over presentations or block count.

## Input retained from the previous theorem

Use the local notation

\[
A_{16}=R\perp H\perp H,
\qquad q(z,p,x)=q_R(z)+p_1x_1+p_2x_2,
\qquad P=\{(0,p,0)\},\qquad E=P^\perp.
\]

Write $b$ for the polar form of $q$. If $L\cap P\ne0$, the preceding theorem already gives (1). Otherwise put $K=L\cap P^\perp$. The actual maximal-singular extensions in its six-plane identity satisfy

\[
2\operatorname{ch}\mathfrak V(L)
=\operatorname{ch}\mathfrak V(Y_0)
+\operatorname{ch}\mathfrak V(Y_1)
+\operatorname{ch}\mathfrak V(Y_2)
-\operatorname{ch}\mathfrak V(K+P).
\tag{3}
\]

Each $Y_j$ is the full preimage of an opposite-family plane in $K^\perp/K$. It contains $K$ and an actual local nonzero $p_j\in P$; these are the three distinct nonzero vectors of $P$. The previous theorem establishes

\[
12\mid\dim\mathfrak V(Y_j)_n,
\qquad24\mid\dim\mathfrak V(K+P)_n.
\tag{4}
\]

All extensions in (3) are actual strongly rational holomorphic VOAs, with each indicated module appearing once. There is no new extension-phase choice in the argument below.

The local module facts used here are in [Lam–Shimakura, Lemmas 3.2, 3.3 and 3.6 and Table 3](https://arxiv.org/html/1010.5303). Inside $E$, the vacuum and $P\setminus\{0\}$ are separate orbits. Every nonzero residual class in $E/P$ has the same full character for all four $P$ offsets; its orbit is determined by the binary weight, up to complement. Outside $E$, the two full characters are distinguished by $q$, and the singular orbit is $S_{16}$. These are automorphism-orbit statements, so they concern full characters, not only their initial terms.

## Local vector in the perpendicular space

Let $0\ne e\in L\cap E$. The case $e\in P$ is already covered, so suppose $e\notin P$. Since $e\in K$, every $Y_j$ contains the actual local singular plane $\langle e,p_j\rangle$.

Send $p_j$ to $[0]^-$ by a local automorphism. The vector $e$ remains in its original module orbit and is orthogonal to $[0]^-$, so it is untwisted. Since it is singular and outside $P$, its orbit has an integer-coset representative

\[
[\lambda]^{\varepsilon},\qquad
\lambda=\frac{\alpha_c}{2}-\delta\alpha_1,
\qquad |c|\in\{4,8\},\quad\delta\in\{0,1\},
\tag{5}
\]

where $(\alpha_i,\alpha_j)=2\delta_{ij}$. The local plane supplies both signs of this coset along with $[0]^\pm$. Its extension is the full lattice VOA $V_{L'}$, with

\[
L_0=\sqrt2D_{16}^{+}
=\sum_{i,j}\mathbb Z(\alpha_i+\alpha_j)
+\mathbb Z\frac{\alpha_{(1^{16})}}2,
\qquad L'=L_0+\mathbb Z\lambda.
\tag{6}
\]

Here $\lambda\in L_0^*$, $2\lambda\in L_0$, and $(\lambda,\lambda)$ is even, so $L'$ is an actual even lattice. The identification follows from the lattice module decomposition and uniqueness of its simple-current extension, as in the previous theorem; a general uniqueness reference is [Carnahan, Theorem 2.2.13(4)](https://arxiv.org/html/1408.5215).

Choose $i\in c\setminus\{1\}$ and $j\notin c\cup\{1\}$, and set $h=\alpha_i+\alpha_j\in L_0$. Such indices exist for both weights in (5). Then

\[
(\lambda,h)=1.
\tag{7}
\]

The full rational tensor subVOA consisting of this $V_{L'}$ and the remaining original blocks gives an ordinary module decomposition with local factors $V_{L'+\mu}$, $\mu\in(L')^*$. Thus the zero modes of the lattice vectors $\lambda,h\in L'$ are commuting, semisimple, and jointly integral on all of $\mathfrak V(Y_j)$. The [integral-charge current criterion](voa-route.md), applied to their pairing one, proves

\[
24\mid\dim\mathfrak V(Y_j)_n\qquad(j=0,1,2).
\]

Together with (3) and (4), this gives $24\mid2\dim\mathfrak V(L)_n$, hence (1). This includes weight-eight cosets of ground weight two: a norm-two root is not required for the cross-pairing-one argument.

## Local vector outside the perpendicular space

Let $e\in L\setminus E$ be local and singular, hence of type $S_{16}$. The case $L\cap P\ne0$ is again covered already. There is a unique nonzero vector

\[
p_0\in P\cap e^\perp.
\]

Define an endomorphism of the local module space by

\[
\boxed{g(v)=v+b(p_0,v)e+b(e,v)p_0.}
\tag{8}
\]

The two vectors $e,p_0$ are singular and orthogonal. The added term has square zero as an operator, and direct polarization gives $q(g(v))=q(v)$; thus $g$ is an orthogonal involution.

It preserves $P$, acting there as

\[
g(p)=p+b(e,p)p_0.
\]

This fixes $p_0$ and swaps the other two nonzero vectors of $P$. On $E$, it acts by

\[
g(v)=v+b(e,v)p_0,
\]

so it induces the identity on $E/P$. It preserves the vacuum and permutes $P\setminus\{0\}$, and for a nonzero residual class it only changes the $P$ offset. Outside $E$, it preserves both membership outside $E$ and $q$. The orbit information above therefore proves

\[
\operatorname{ch}M_{g(v)}=\operatorname{ch}M_v
\quad\text{for every local module }M_v.
\tag{9}
\]

No lift of $g$ to a VOA automorphism is assumed.

Since $e\in L$ and $L$ is totally singular, $b(e,L)=0$. Consequently $g$ preserves $L$ setwise. For $k\in K$, both $b(e,k)=0$ and $b(p_0,k)=0$, so $g$ fixes $K$ pointwise. Extend $g$ by the identity on every other tensor coordinate. It acts on the six-plane quotient and preserves the family in (3).

The opposite plane containing $p_0$ also contains $e$: their images are independent, singular, and orthogonal in $K^\perp/K$. Thus its full preimage, called $Y_0$, contains the actual local plane $\langle e,p_0\rangle$. After sending $p_0$ to $[0]^-$, its other label is an untwisted $S_{16}$ label of norm two. The corresponding full lattice subVOA has an embedded level-one $\mathfrak{sl}_2$, so the reviewed current argument gives

\[
24\mid\dim\mathfrak V(Y_0)_n.
\tag{10}
\]

The involution $g$ fixes $Y_0$ and swaps $Y_1,Y_2$, because it fixes the $P$-intersection of the first and swaps those of the other two. By (9), their full characters are equal. Hence (3) becomes

\[
2\operatorname{ch}\mathfrak V(L)
=\operatorname{ch}\mathfrak V(Y_0)
+2\operatorname{ch}\mathfrak V(Y_1)
-\operatorname{ch}\mathfrak V(K+P).
\tag{11}
\]

The first and last critical dimensions on the right are divisible by 24, and the middle one is twice a multiple of 12 by (4). Therefore $24\mid2\dim\mathfrak V(L)_n$, proving (1) for every local $S_{16}$ line.

## Local vector in a charge-eight block

A nonzero singular label of $A_8$ is conjugate to $[0]^-$ under $\operatorname{Aut}(U_8)$. Thus a local such label supplies the full lattice subVOA $V_{\sqrt2E_8}$ in that coordinate. Choose roots $r,s\in E_8$ with $(r,s)=1$. The lattice vectors $\sqrt2r,\sqrt2s$ have pairing two, and have jointly integral charges on the global extension by its full rational tensor-subVOA decomposition. The same current criterion gives (1).

These cases exhaust all possible nonzero local vectors. Finally, for any coordinate $A_i$,

\[
\pi_i(L)^\perp=L^\perp\cap A_i=L\cap A_i,
\]

because $L=L^\perp$. Nondegeneracy of the local form makes zero local intersection equivalent to surjectivity of the coordinate projection, proving (2).

## Check and remaining case

The new exact check is

```bash
uv run research/lin-pei-divisibility/work/local_support_check.py
```

It passes two finite audits:

* For the representative $e=x_1$, $p_0=p_2$, it checks (8) on all $262144$ local module labels, preserving the quadratic form and the full-character orbit label, and checks the exact permutation of all six quotient planes. The $S_{16}$ orbit is transitive; the general proof of (8)–(9) also applies without selecting a representative.
* For every binary word of weight four or eight and both integer offsets, it verifies the even-overlattice arithmetic and pairing (7), for $29380$ representatives.

The proof retains actual VOA extensions, module characters, and lattice-charge integrality. It does not use numerical samples to infer divisibility. The focused `reed_muller_review` audit passed the assembled theorem, including both offset/sign choices, the complete-character argument for (8), the actual neighboring lattice extensions, and the global integrality of their currents. The reviewer separately checked all $262144$ labels for each of three $S_{16}$ representatives with different quotient and residual components; all involution, quadratic-form, and character-orbit checks passed. The research lead independently checked the new involution and its quotient-plane action.

The uniform six-divisibility theorem still covers every even $n$. For odd $n$, the remaining mixed case has zero local intersection in every block, surjective projection to every local module space, and lies outside the previously established filtration range. Such maximal singular spaces do exist: in three copies of $A=\mathbb F_2^r\oplus\mathbb F_2^r$ with $q(x,y)=x\cdot y$, take the $3r$-dimensional space of tuples $((x_1,y),(x_2,y),(x_3,y))$ with $x_1+x_2+x_3=0$. Its local intersections vanish and every projection is surjective. Using $r=5$ and $r=9$ and taking their direct sum gives an actual mixed example at $(n,M,N)=(3,3,3)$. This is a demonstration that the necessary conditions are consistent, not a divisibility counterexample. The next arithmetic issue is cancellation for these spaces with only multi-coordinate support.
