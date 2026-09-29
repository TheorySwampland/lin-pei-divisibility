# Singular ground Gauss sum

The [entry](../ENTRY.md), [problem](../input/problem.md), [ground-count reduction](maximal-singular-parity.md), [circulant realization](circulant-ground-count.md), and Markdown style skill were read for this investigation. This note isolates the all-$S_{16}$ contribution modulo four. It does not prove four-divisibility of the full critical ground count.

## Result

Let $k\ge1$, and let $L$ be any maximal totally singular subspace specifying a holomorphic extension of $U_8^{\otimes k}\otimes U_{16}^{\otimes k}$. Its dimension is $14k$, and its central charge is $24k$. Write $E_i=P_i^\perp\subset A_{16,i}$ for the distinguished codimension-two space, and set

\[
K=L\cap(0\oplus A_{16}^{k}),\qquad
H=K\cap\prod_{i=1}^{k}E_i.
\]

Thus $\dim K\ge4k$ and $\dim H\ge2k$. Let $q_i$ be the quadratic form of the $i$th $A_{16}$ block, restricted when needed to $K$ or $H$. The all-$S_{16}$ ground contribution is

\[
C_S=\#\{v\in K:q_i(v)=0\text{ and }v_i\notin E_i\text{ for every }i\}.
\]

Then

\[
\boxed{C_S\equiv-\#\{v\in H:q_1(v)=\cdots=q_k(v)=0\}\pmod4.}
\tag{1}
\]

Both counts in (1) are even, so the sign may also be replaced by plus. In particular, $4\mid C_S$ whenever $\dim H>2k$.

This sufficient condition holds if $\dim K>4k$. It also holds when $\dim K=4k$ and the $2k$ linear equations imposing membership in all the $E_i$ are dependent on $K$. Thus the exceptional case requires both the smallest possible supported dimension and independence of every distinguished-plane constraint.

When $\dim H=2k$, let $b_i$ denote the polar form of $q_i|_H$, and let $\nu$ be the number of subsets $I\subseteq\{1,\ldots,k-1\}$ for which $\sum_{i\in I}b_i$ is nondegenerate on $H$. The empty subset contributes zero to $\nu$. Then

\[
\boxed{C_S\equiv2\nu\pmod4.}
\tag{2}
\]

These statements require neither $V_1=0$ nor an assumption about supported intersections of $L$.

At $k=3$, $q_1+q_2+q_3=0$ on $H$, so the three nonempty subset forms in (2) are precisely $b_1,b_2,b_3$. Consequently the only potentially nonzero residue is determined by whether an odd number of these three forms have rank six. For the specified circulant realization their ranks are $(4,6,4)$; this explains its contribution $C_{300}=450\equiv2\pmod4$ without computing the other five ground-type families.

## Gauss lemma

Let $Q$ be a quadratic form on a $d$-dimensional binary vector space, let $b$ be its polar form, and put

\[
G(Q)=\sum_x(-1)^{Q(x)}.
\]

The rank $r$ of $b$ is even. If $Q$ is nonzero on the radical of $b$, translating by a radical vector of quadratic value one shows $G(Q)=0$. Otherwise $Q$ descends to a nondegenerate quadratic form on the $r$-dimensional quotient. For a nondegenerate quadratic form, squaring the Gauss sum gives

\[
G(Q)^2=\sum_z(-1)^{Q(z)}\sum_x(-1)^{b(x,z)}=2^r.
\]

It follows that

\[
G(Q)\in\{0,\ \pm2^{d-r/2}\},\qquad
2^{\lceil d/2\rceil}\mid G(Q).
\tag{3}
\]

If $d=2k$, the residue $G(Q)/2^{k-1}$ is two modulo four exactly when $b$ is nondegenerate, and zero otherwise. If $d\ge2k+1$, this quotient is always zero modulo four.

## Inclusion and cancellation

For $T\subseteq\{1,\ldots,k\}$ define

\[
K_T=K\cap\{v_i\in E_i\text{ for every }i\in T\},\qquad
D_T=\#\{v\in K_T:q_1(v)=\cdots=q_k(v)=0\}.
\]

We have $d_T=\dim K_T\ge4k-2|T|$. Since $K$ is totally singular, $q_1+\cdots+q_k=0$ there. Orthogonality of the $k-1$ binary sign characters gives the exact identity

\[
D_T=\frac{1}{2^{k-1}}\sum_{I\subseteq\{1,\ldots,k-1\}}
G\!\left(\left.\sum_{i\in I}q_i\right|_{K_T}\right).
\tag{4}
\]

This formula is valid even when the $q_i$ are linearly dependent. For proper $T$, $d_T\ge2k+2$, so (3) makes every summand in (4) divisible by $2^{k+1}$. Hence $4\mid D_T$ for every proper $T$.

Inclusion-exclusion now gives

\[
C_S=\sum_T(-1)^{|T|}D_T\equiv(-1)^kD_{\{1,\ldots,k\}}\pmod4.
\tag{5}
\]

At $T=\{1,\ldots,k\}$, the dimension is at least $2k$. Equations (3) and (4) show that $D_T$ is even; therefore its sign in (5) is immaterial modulo four. This proves (1). If its dimension exceeds $2k$, every term is divisible by four. At dimension exactly $2k$, the zero-form term is $2^{2k}/2^{k-1}=2^{k+1}$, and (3) gives precisely the nondegeneracy rule (2).

## Circulant check

The [exact check](singular_ground_gauss_check.py) reconstructs the already specified $L$, finds $K$ by binary elimination, and enumerates its $2^{12}$ elements. It evaluates all eight spaces $K_T$ directly, without using the existing ground-count routine.

| $T$ | $\dim K_T$ | Polar rank of $(q_1,q_2,q_3)$ | Gauss sum of $(q_1,q_2,q_3)$ | $D_T$ |
| --- | --- | --- | --- | --- |
| $\varnothing$ | $12$ | $(12,10,12)$ | $(64,128,64)$ | $1088$ |
| $\{1\}$ | $10$ | $(8,8,10)$ | $(64,64,-32)$ | $280$ |
| $\{2\}$ | $10$ | $(8,10,10)$ | $(0,32,32)$ | $272$ |
| $\{3\}$ | $10$ | $(8,8,8)$ | $(64,64,64)$ | $304$ |
| $\{1,2\}$ | $8$ | $(8,6,8)$ | $(16,0,16)$ | $72$ |
| $\{1,3\}$ | $8$ | $(4,8,8)$ | $(64,16,16)$ | $88$ |
| $\{2,3\}$ | $8$ | $(8,6,6)$ | $(16,32,32)$ | $84$ |
| $\{1,2,3\}$ | $6$ | $(4,6,4)$ | $(16,8,16)$ | $26$ |

Thus

\[
C_{300}=1088-280-272-304+72+88+84-26=450,
\]

and the last row alone determines its residue two modulo four. The script also checks the Gauss lemma for every binary quadratic form in dimensions zero through four. Run it with

```sh
uv run research/lin-pei-divisibility/work/singular_ground_gauss_check.py
```

The companion contribution $C_{122}$ is also two modulo four in this realization, but the present argument does not establish its general equality with $C_{300}$ modulo four. That coupled cancellation remains open.

The independent `/root/modular/pair_block_replacement` agent reviewed the complete arbitrary-$k$ proof, including the $k=1$ boundary case, the dimension bounds, formula (4) with dependent quadratic forms, the sign removal, and the nondegeneracy criterion. It also ran the exact check and confirmed all 1099 quadratic forms and all eight circulant subspaces. No correction was required.
