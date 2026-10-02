# Order-nine fixed-part trace

The full [entry](../ENTRY.md) governs this continuation. The Markdown style skill is applied. This note determines the local commuting trace obstruction when fixed vectors are present, and supplies a sufficient condition for an operator annihilating the fixed space. Its examples are counterexamples to a universal trace-unit assertion, not to Lin–Pei divisibility.

## Result

Put $R=\mathbb Z_3$ and $A=R[C_9]$. Let $M\ne0$ be finite free over $R$, with an automorphism $\nu$ satisfying $\nu^9=1$. Write

\[
\chi_\nu=\Phi_1^r\Phi_3^s\Phi_9^t,
\qquad M\otimes\mathbb Q_3=V_1\oplus V_3\oplus V_9.
\]

No exact-order or bilinear-form assumption is needed for the first statement. Define the ordinary trace ideal

\[
\mathcal T(M)=\operatorname{Tr}_{\mathbb Q_3}
\operatorname{End}_{A}(M)\subset R.
\]

For any decomposition into indecomposable $A$-lattices,

\[
\boxed{
\mathcal T(M)=
\begin{cases}
R,&\text{some summand has rank prime to three},\\
9R,&M\text{ is free over }A,\\
3R,&\text{otherwise}.
\end{cases}}
\tag{1}
\]

In particular,

\[
\boxed{r\ne s\ \Longrightarrow\ \mathcal T(M)=R.}
\tag{2}
\]

There is a stronger conclusion when $s>r$: an integral commuting idempotent $P$ exists with

\[
\boxed{P|_{V_1}=0,\qquad
(\operatorname{Tr}_{V_1}P,\operatorname{Tr}_{V_3}P,
\operatorname{Tr}_{V_9}P)=(0,2,0)\ \text{or}\ (0,2,6).}
\tag{3}
\]

It has trace one on each primitive third-root eigenspace, and trace zero or one on each primitive ninth-root eigenspace. More exactly, a commuting trace-unit endomorphism annihilating $V_1$ exists if and only if an indecomposable decomposition contains a summand of profile $(0,1,0)$ or $(0,1,1)$.

If $M$ has a perfect symmetric $R$-valued pairing preserved by $\nu$, all these trace conclusions also hold for self-adjoint endomorphisms. Symmetrization need not preserve idempotence. For an actual rational lattice, the operators can also be chosen rational and integral over $\mathbb Z_{(3)}$, preserving the displayed traces and fixed-space annihilation.

The condition $r\ne s$ is sufficient, not necessary. In contrast, trace units fail even for genuine type-zero outer order-nine actions on positive-definite even unimodular lattices: an explicit example on $E_8^{30}$ is given below.

## Indecomposable input

The external classification input is the list of $4p+1$ indecomposable $\mathbb Z_p[C_{p^2}]$-lattices. [Grime, *Fitting ideals and module structure*, §4.2, printed page 46](https://etheses.durham.ac.uk/id/eprint/3946/1/3946_1462.pdf#page=53) states the complete list, attributing it to Heller–Reiner and Curtis–Reiner. The completed $p$-adic setting is explicit in [Elder, introduction and §2, equations (3)–(5)](https://www.numdam.org/item/10.5802/aif.1468.pdf#page=2), which independently lists these modules and their presentations. For $p=3$, write $O_3=R[\zeta_3]$, $O_9=R[\zeta_9]$, and $A_3=R[C_3]$ inflated to $C_9$. Let $E(B)$ denote the listed nonsplit extensions $0\to B\to E\to O_9\to0$.

| Module family | Number of types | Profile $(r,s,t)$ | $R$-rank |
| --- | ---: | --- | ---: |
| $R$ | 1 | $(1,0,0)$ | 1 |
| $O_3$ | 1 | $(0,1,0)$ | 2 |
| $A_3$ | 1 | $(1,1,0)$ | 3 |
| $O_9$ | 1 | $(0,0,1)$ | 6 |
| $E(R)$ | 1 | $(1,0,1)$ | 7 |
| $E(A_3)$ | 3 | $(1,1,1)$ | 9 |
| $E(O_3)$ | 2 | $(0,1,1)$ | 8 |
| $E(R\oplus A_3)$ | 1 | $(2,1,1)$ | 10 |
| $E(R\oplus O_3)$ | 2 | $(1,1,1)$ | 9 |

For the three $E(A_3)$ types, [Grime, Theorem 4.4, printed page 49](https://etheses.durham.ac.uk/id/eprint/3946/1/3946_1462.pdf#page=56) gives the ideal representatives

\[
I_j=(\Phi_9(\nu),(\nu-1)^j)A,
\qquad j=0,1,2.
\tag{4}
\]

Here $I_0=A$. The table and (4) were inspected in the rendered primary thesis. The trace calculations below are derived directly from these module descriptions.

## Trace calculation

An elementary bound is available without classification. Averaging any $R$-linear endomorphism $T$ gives the commuting integral endomorphism

\[
\sum_{j=0}^8\nu^jT\nu^{-j},
\]

of trace $9\operatorname{Tr}T$. Hence $9R\subseteq\mathcal T(M)\subseteq R$, so only the three ideals in (1) can occur.

For an indecomposable of rank prime to three, its identity already has unit trace. For $A_3$, a commuting endomorphism is multiplication by a group-ring element; its ordinary trace is three times the identity coefficient. Thus its trace ideal is $3R$. For $O_9$, every commuting endomorphism is multiplication by an element of $O_9$, and

\[
\operatorname{Tr}_{\mathbb Q_3(\zeta_9)/\mathbb Q_3}(O_9)=3R.
\tag{5}
\]

Indeed the traces on the integral basis $1,\zeta_9,\ldots,\zeta_9^5$ are $6,0,0,-3,0,0$.

Consider any rank-nine indecomposable in the table. Its rational commuting algebra is $\mathbb Q_3\times\mathbb Q_3(\zeta_3)\times\mathbb Q_3(\zeta_9)$. For an integral endomorphism $T$, the three scalar components are integral over $R$, hence belong to $R,O_3,O_9$. If their reductions had two distinct eigenvalues in $\mathbb F_3$, Hensel factorization of the characteristic polynomial would give a nontrivial spectral idempotent in $R[T]$, splitting the $A$-module. Indecomposability excludes this. Thus the reduced characteristic polynomial is $(X-a)^9$ for one $a\in\mathbb F_3$, and

\[
\operatorname{Tr}T\equiv9a=0\pmod3.
\tag{6}
\]

For $I_0=A$, the trace ideal is $9R$, again by the identity coefficient of a group-ring multiplier. For $I_1,I_2$, let $e_1=(1+\nu+\cdots+\nu^8)/9$ be rational projection onto $V_1$. The operator $3e_1$ preserves these ideals: it kills $(\nu-1)^j$, and

\[
3e_1\Phi_9(\nu)=1+\nu+\cdots+\nu^8
=\Phi_3(\nu)\Phi_9(\nu)\in I_j.
\]

It has trace three, so both ideals have trace ideal $3R$.

For either $E(R\oplus O_3)$ type, put $B=R\oplus O_3\subset M$. Since $\Phi_9$ kills the quotient $O_9$,

\[
\Phi_9(\nu)M\subset B.
\]

On the rational lower-order part, $\Phi_9(\nu)=3$, and $e_1$ preserves $B$. Therefore

\[
3e_1M=e_1\Phi_9(\nu)M\subset e_1B\subset B\subset M.
\]

This again supplies trace three. Together with (6), this completes the trace calculation for every indecomposable.

Every finite-rank module can be split recursively into indecomposables. The trace of a block endomorphism is the sum of its diagonal-block traces; off-diagonal homomorphisms contribute zero. Summing the ideals just computed proves (1). In particular, an ideal $9R$ means that all summands are copies of $A$, and conversely a free $A$-module has trace ideal $9R$.

Every rank divisible by three in the table has $r=s$. Hence $r\ne s$ forces a summand of unit rank and proves (2). If $s>r$, at least one summand must have $s_i>r_i$. The table shows that it is $O_3$ or an $E(O_3)$ type. Projection onto that summand proves (3), including the individual cyclotomic eigenspace traces.

## Annihilating the fixed space

The last argument gives sufficiency in the exact criterion following (3). For necessity, let $T$ commute with $\nu$ and annihilate $V_1$. Relative to an indecomposable decomposition, each diagonal block also annihilates its own fixed part. On an indecomposable with nonzero fixed part, its characteristic polynomial has the root zero. If the reduced characteristic polynomial had any other irreducible factor besides $X$, Hensel spectral decomposition would split that module. Therefore it is a power of $X$, and its trace is divisible by three.

The only indecomposables without fixed vectors are $O_3$, $O_9$, and the two $E(O_3)$ types. Equation (5) excludes a trace unit on $O_9$. Thus a trace unit annihilating $V_1$ can occur only when one of the two profiles specified in the criterion occurs. This proves necessity without a uniqueness assumption on the chosen indecomposable decomposition.

Now assume a perfect invariant symmetric pairing. If $T$ is integral and commuting, its adjoint $T^*$ has the same properties and the same trace. Since two is a unit,

\[
S_3=(T+T^*)/2
\tag{7}
\]

is self-adjoint and preserves trace. If $T|_{V_1}=0$, then $T^*|_{V_1}=0$: the rational cyclotomic constituents are orthogonal, and adjoint preserves the zero restriction on $V_1$. Thus all existence and nonexistence assertions survive the self-adjoint restriction.

For an actual rational lattice, the conditions of self-adjointness, commutation, prescribed values of $\operatorname{Tr}(S\nu^k)$ for $0\le k\le8$, and $S|_{V_1}=0$ when imposed are rational linear equations. For the projectors from the table, the prescribed traces are rational integers, determined by their constituent multiplicities. Adjoint sends $k$ to $-k$, which preserves these traces. Their affine solution space therefore contains $S_3$ and has dense rational points in its three-adic points. Approximation sufficiently close to $S_3$ gives

\[
S\in\operatorname{End}_{\mathbb Z_{(3)}}(L\otimes\mathbb Z_{(3)}),
\quad S^*=S,\quad S\nu=\nu S,
\tag{8}
\]

with all the same trace and annihilation conditions. This is the affine rational replacement used in [the fixed-free quadratic argument](lattice-order-nine-quadratic.md#local-projector-and-rational-replacement).

## Regular splitting criterion

A useful classification-free special case uses the fixed lattice $K=M^\nu$. Suppose $M$ has a perfect $\nu$-invariant symmetric $R$-valued pairing and an integral basis of $K$ has Gram matrix $9C$ with $C\in\operatorname{GL}_r(R)$. Then

\[
M\cong A^r\perp N,
\qquad \chi_{\nu|N}=\Phi_3^{s-r}\Phi_9^{t-r}.
\tag{9}
\]

In particular $s,t\ge r$. This is the order-nine version of [the reviewed regular-splitting argument](order-eight-local-trace.md#local-splitting).

Here are the details. Primitivity of $K$ and self-duality give $\pi_KM=K^*$. The norm map $\mathcal N=1+\nu+\cdots+\nu^8=9\pi_K$ therefore has image $9K^*=K$. Choose orbit lifts $x_i$ with $\mathcal Nx_i=k_i$ for a basis $k_i$ of $K$. Their group-Gram matrix over $A$ has entries $\sum_jB(x_i,\nu^jx_l)\nu^j$ and augmentation

\[
B(x_i,k_l)=B(k_i,k_l)/9=C_{il}.
\]

The ring $A$ is local with maximal ideal $(3,\nu-1)$, so this group-Gram matrix is invertible. The orbit span is consequently a free unimodular $A$-module of rank $r$. It splits orthogonally; its fixed lattice is already $K$, making the complement fixed-free. This proves (9).

Combining (9) with the [elementary fixed-free projector lemma](order-nine-local-projector.md), or with the trace calculation above, gives

\[
\mathcal T(M)=
\begin{cases}
R,&s>r,\\
3R,&s=r<t,\\
9R,&s=r=t.
\end{cases}
\tag{10}
\]

The same ideals hold even when both self-adjointness and annihilation of $V_1$ are required. For $N\ne0$, extend its projector or trace-three operator by zero and symmetrize. If $N=0$, take an $A$-module projection $P$ onto one regular summand and use $(1-\nu)P$, which kills the fixed space and has trace nine; then symmetrize. These assertions concern trace ideals and do not assert orthogonal idempotents after symmetrization.

## Genuine outer example

Take $L=E_8^{30}$ and let $\nu$ permute its factors in three nine-cycles and one three-cycle. It preserves a simple-root system formed from identical choices in the 30 factors, and its induced permutation of irreducible root components has exact order nine. Thus it is a genuine order-nine representative in the chamber-preserving normal-form group; it is not a Weyl-group coordinate permutation compressed to the identity.

Its profile and central-charge parameter are

\[
(r,s,t)=(32,32,24),\qquad n=10.
\]

The standard lift has exact order nine. The oscillator formula of [Gemünden–Keller, Theorem 3.8](https://arxiv.org/html/1802.10581v1) gives

\[
\rho_g=\frac{3s+7t}{27}=\frac{88}{9},
\qquad 9\rho_g=88.
\]

It is therefore type zero with zero shift, and its nonidentity twisted modules are positive. Its local module is

\[
L\otimes R\cong A^{24}\oplus A_3^8.
\tag{11}
\]

Every commuting integral endomorphism consequently has trace in $3R$, and the image is exactly $3R$. Symmetrization shows the same for self-adjoint endomorphisms. The factor three is relevant to the Lin–Pei divisor here, since $24/\gcd(24,2n)=6$; nevertheless this is only an obstruction to the proposed quadratic trace-unit mechanism, not a failure of that divisibility statement.

The obstruction persists if the operator must annihilate the fixed space. On a self-adjoint circulant three-cycle block with zero augmentation, the nonfixed trace is $-6a$. On a nine-cycle block, write its coefficients as

\[
a_0,a_1,a_2,a_3,a_4,a_4,a_3,a_2,a_1.
\]

Zero augmentation gives $a_0=-2(A_0+a_3)$, where $A_0=a_1+a_2+a_4$. The pair of nonfixed traces is

\[
(\operatorname{Tr}_{V_3},\operatorname{Tr}_{V_9})
=(-6A_0,-12A_0-18a_3).
\tag{12}
\]

With both cycle lengths present, (12) and the three-cycle contribution generate exactly $3R\times3R$. Multiplicity eight in each $E_8$ coordinate family does not change this ideal, since eight is a unit. Thus neither a unit total trace nor the pair $(2,0)$ or $(2,6)$ can be recovered by imposing fixed-space annihilation on this example.

For the matching upper bound, an arbitrary diagonal nine-cycle group-ring entry $\sum_jc_j\nu^j$ with zero augmentation has constituent traces $3(c_0+c_3+c_6)$ and $3(2c_0-c_3-c_6)$. A three-cycle entry has nonfixed trace $3c_0$. For $E_8$-valued coefficients, replace each $c_j$ by its ordinary matrix trace. Off-diagonal blocks contribute no constituent trace. Thus the upper bound applies to every commuting endomorphism annihilating the fixed space, not only to the displayed scalar circulants.

## Smaller auxiliary example

For comparison, $D_{48}^+=D_{48}+\mathbb Z(1/2,\ldots,1/2)$ with coordinate cycle shape $9^3 3^7$ is an actual even unimodular rank-48 example with the same trace ideal $3R$. Its profile is $(10,10,3)$ and its standard lift has type zero, with $\rho_g=17/9$. At three, the lattice is simply $R^{48}$, since the $D$-lattice and spinor glue indices are powers of two. The construction of $D_m^+$ is recorded in [Elkies, equations (8)–(10), printed page 4](https://people.math.harvard.edu/~elkies/aws09.pdf#page=4).

This smaller example is deliberately auxiliary: its coordinate permutation lies in the Weyl group of $D_{48}$ and compresses to the identity isometry in the chamber-preserving normal form. It does not replace the genuine outer example (11).

## Review

The classification table and ideal representatives were independently inspected by the author, `cutoff_scope_check`, and its local-algebra reviewer. The completed $p$-adic convention was separately checked in Elder's primary paper. The complete saved note passed independent review by `cutoff_scope_check`, its local-algebra reviewer, and the supervising literature agent, including the Hensel trace argument, exact annihilation criterion, and rational replacement preserving all inserted traces. The regular-splitting argument and its trace ideals were separately checked by the arithmetic route; `borcherds_refinement` passed the complete saved regular-splitting and actual-example sections, including the explicit invariant-pairing hypothesis, genuine outer order, both type calculations, and the circulant trace-pair image. Final review status: **PASS**.
