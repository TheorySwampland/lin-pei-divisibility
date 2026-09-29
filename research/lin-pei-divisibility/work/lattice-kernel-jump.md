# Cyclic kernel content jump

The full [entry](../ENTRY.md) and [fixed problem](../input/problem.md) were read, and the Markdown skill is applied. This note treats the shift-kernel case omitted from [the characteristic-shift theorem](lattice-order-four-shift.md). It does not remove the odd-pair hypothesis from the projection theorem.

## Result

Let \(L\) be positive definite, even and unimodular of rank \(24n\). Let \(\nu\) have order four and let

\[
g=\widehat\nu e^{2\pi i h_0},\qquad h\in K\otimes\mathbb Q,\qquad K=L^\nu,
\]

have actual order four and type zero. The standard lift may have order eight. Write

\[
\chi(v)=e^{2\pi i B(h,v)},\qquad K_0=\ker(\chi:K\longrightarrow\mathbb C^*).
\]

Assume that the pairing content of \(K_0\) is four and the pairing content of \(K\) is one or two. Put

\[
r=\operatorname{rank}K,\quad \det K=2^a,\quad
\delta=2r-a,\quad P=(K_0,C),\quad C=B/4,
\quad \kappa=16B(h,h)\pmod8.
\]

The following list is exhaustive. Here a characteristic vector \(u\) of an integral unimodular lattice satisfies \(C(u,v)\equiv C(v,v)\pmod2\) for every \(v\).

| Content of \(K\) | \([K:K_0]\) | \(\delta\) | Scaled kernel and shift constraint | Rank and norm congruence | If \(n\) is odd |
| --- | ---: | ---: | --- | --- | --- |
| 2 | 2 | 1 | \(P\) is even of determinant 2 | \(r\equiv\pm1\pmod8\), \(\kappa\equiv2r\pmod8\) | \(8\mid D\) |
| 2 | 2 | 2 | \(P\) is unimodular; it is even, or its extension vector \(u\) is characteristic | \(r\) even; \(\kappa=0\) in the even case and \(4\) in the odd case | \(4\mid D\) |
| 1 | 4 | 4 | \(P\) is unimodular; it is even, or its extension vector \(u\) is characteristic | \(8\mid r\); \(\kappa=0\) in the even case and \(4\) in the odd case | \(16\mid D\) |

Here the eigenvalue multiplicities of \(\nu\) are \((r,t,s,s)\), and

\[
D=2^{(t+s-a)/2}
\]

is the integral twisted-module multiplicity from [the order-four note](lattice-order-four.md#projection-in-the-minus-one-eigenspace). The \(\kappa\) values in the table are residues modulo eight. They depend only on the twisted momentum coset \(K^*-h\), not on the chosen representative \(h\).

In particular every content jump has \(D\ge4\) for odd \(n\). Together with the existing full-content-four theorem, the surviving-kernel condition \(\operatorname{content}(K_0)=4\) always implies \(D\ge4\) for odd \(n\). Thus the existing projection theorem gives \(12\mid\dim V_L^{\operatorname{orb}(g)}{}_n\) in these cases whenever the minus-one eigenlattice contains an odd pairing. No conclusion without that pairing is asserted here.

## Exact order condition

Let

\[
T=1+\nu+\nu^2+\nu^3,\qquad J=T(L)=4K^*.
\]

Primitivity and unimodularity give the displayed equality and \(J\subset K\). For \(u=T\lambda\),

\[
\frac{B(u,u)}4
=B(\lambda,\lambda)+2B(\lambda,\nu\lambda)
+B(\lambda,\nu^2\lambda).
\]

The first two terms are even. The exact standard-lift fourth-power formula in [Gemünden–Keller, Theorem 3.3, equation (11)](https://arxiv.org/html/1802.10581v1#S3.SS2) therefore makes \(g^4=1\) equivalent to

\[
\boxed{\chi(u)=(-1)^{B(u,u)/4}\qquad(u\in J).}
\tag{1}
\]

This includes cancellation of an order-eight standard lift. It imposes more than the condition that \(\chi\) has order at most four.

If \(v\in K\) satisfies \(B(v,K)\subset2\mathbb Z\), then \(2v\in4K^*=J\). Applying (1) gives

\[
\chi(v)^2=\chi(2v)=(-1)^{B(v,v)}=1.
\tag{2}
\]

Thus \(\chi^2\) annihilates the radical of the pairing on \(K/2K\). In particular, if \(K\) has content two then \(\chi\) has order at most two. Since the content changes, its order is exactly two. A content-two fixed lattice with an index-four surviving kernel is impossible for an actual order-four \(g\).

There is also a useful matrix formulation. Choose a basis with \(K_0=\langle q e_1,e_2,\ldots,e_r\rangle\), where \(q=[K:K_0]\), and normalize \(\chi(e_1)=e^{2\pi i/q}\). Let \(G\) be the Gram matrix and \(H=4G^{-1}\), which is integral because the fixed discriminant exponent divides four. Taking \(h=G^{-1}e_1/q\) modulo \(K^*\), condition (1) becomes

\[
2H_{i1}\equiv qH_{ii}\pmod{2q}\qquad(1\le i\le r).
\tag{3}
\]

For \(q=2\), this reads \(H_{i1}\equiv H_{ii}\pmod2\); for \(q=4\), it reads \(H_{i1}\equiv2H_{ii}\pmod4\).

## Local classification

The following decompositions are over \(\mathbb Z_2\). All determinants of \(K\) are powers of two, so their local valuations determine their global determinants.

Suppose first that \(K\) has content two. By (2), \(q=2\). In a basis adapted to its cyclic kernel the Gram matrix has the form

\[
G=\begin{pmatrix}2\alpha&2w^T\\2w&4A\end{pmatrix}.
\]

If every component of \(w\) is even, then \(\alpha\) is odd. Splitting off the first vector gives the marked decomposition

\[
(K,K_0)\cong
(2\langle\alpha\rangle,8\langle\alpha\rangle)
\perp(4R,4R),
\tag{4}
\]

where \(R\) is unimodular. The orthogonalizing coefficients of the first vector are even, so the complement stays in \(K_0\). Its pairings are divisible by four, and the discriminant exponent bound makes its scaling by four unimodular. Consequently \(\delta=1\).

If some component of \(w\) is odd, split off the corresponding binary block

\[
2\begin{pmatrix}\alpha&b\\b&2\gamma\end{pmatrix},
\qquad b\text{ odd}.
\tag{5}
\]

The coefficient of the first basis vector in the orthogonal projection of any remaining basis vector is even. Again the complement lies in \(K_0\) and has the form \(4R\), with \(R\) unimodular. The exceptional part of \(K_0\) uses basis \((2e_1,e_2)\), whose Gram matrix divided by four is

\[
\begin{pmatrix}2\alpha&b\\b&\gamma\end{pmatrix}.
\tag{6}
\]

This case has \(\delta=2\). Thus the discriminant groups in the two cases are

\[
A_K\cong(\mathbb Z/2\mathbb Z)^\delta
\oplus(\mathbb Z/4\mathbb Z)^{r-\delta},
\qquad \delta=1,2.
\tag{7}
\]

Now suppose \(K\) has content one. Index two is impossible: in an adapted basis, the even diagonal, the lower block divisible by four, and the cross pairings forced even would make every pairing even. Thus \(q=4\). An odd cross pairing splits off a binary block

\[
\begin{pmatrix}2\alpha&b\\b&4\gamma\end{pmatrix},
\qquad b\text{ odd}.
\]

It is even unimodular and has determinant \(8\alpha\gamma-b^2\equiv-1\pmod8\), hence is the hyperbolic binary plane \(H\) over \(\mathbb Z_2\). Orthogonal projection has first coefficient divisible by four, so the complement lies in \(K_0\) and is \(4R\), with \(R\) unimodular. Therefore

\[
K\cong H\perp4R,\qquad
A_K\cong(\mathbb Z/4\mathbb Z)^{r-2},\qquad
\delta=4.
\tag{8}
\]

The determinant of the scaled kernel is

\[
\det P=2^{a+2\log_2q-2r}=2^{2\log_2q-\delta}.
\tag{9}
\]

It is two in (4), and one in (5) and (8).

## Scaled-kernel parity and shift norm

The form \(C=B/4\) is integral on \(P=K_0\), and its dual of \(K\) is \(J=4K^*\). In all three cases \(J\subset K_0\), so \(\chi\) is trivial on \(J\). Equation (1) says precisely that \((J,C)\) is even.

### Determinant two

In (4), the local marked decomposition gives \(J=K_0\). Equality is global because both lattices have index two in \(K\), and their localizations agree at two and at every odd prime. Thus \(P\) is even of determinant two and

\[
K=P_C^*.
\]

Write \(K=P+\mathbb Z(u/2)\). The kernel condition gives \(h=z/4\) with \(z\in P_C^*=K\) and \(C(z,u)\) odd. This forces \(z\notin P\), since \(C(P,u)\subset2\mathbb Z\). Therefore \(z\) represents the nontrivial discriminant class of the even determinant-two lattice \(P\).

The two-term Milgram sum is

\[
e^{2\pi i r/8}
=\frac{1+e^{\pi i C(z,z)}}{\sqrt2}.
\tag{10}
\]

See [Taylor, Gauss Sums in Algebra and Topology, equation (2.1)](https://arxiv.org/pdf/2208.06319). Its evaluation gives

\[
r\equiv\pm1\pmod8,\qquad
4C(z,z)\equiv2r\pmod8.
\]

Since \(h=z/4\), one has \(16B(h,h)=4C(z,z)\), proving the first row of the result.

### Unimodular kernel of index two

In (5), \(P\) is unimodular and

\[
K=P+\mathbb Z(u/2),\qquad C(u,u)\in2\mathbb Z.
\]

The even norm follows from the evenness of \(K\) in the original form \(B\). Unimodularity gives

\[
J=\{v\in P:C(u,v)\equiv0\pmod2\}.
\tag{11}
\]

The norm parity on \(P\) vanishes on this hyperplane exactly when \(P\) is even or \(u\) is characteristic in the odd lattice \(P\). In the even case \(8\mid r\). In the odd case the characteristic norm congruence \(C(u,u)\equiv r\pmod8\) and the even norm of \(u\) imply that \(r\) is even. The characteristic congruence follows, for example, from [Elkies, equation (18)](https://arxiv.org/pdf/math/9906019).

The kernel condition gives \(h=z/4\), \(z\in P\), with \(C(z,u)\) odd. Consequently

\[
\kappa=4C(z,z)\equiv
\begin{cases}
0\pmod8,&P\text{ even},\\
4\pmod8,&P\text{ odd and }u\text{ characteristic}.
\end{cases}
\tag{12}
\]

### Unimodular kernel of index four

In (8), \(P\) is unimodular and

\[
K=P+\mathbb Z(u/4),\qquad C(u,u)\in8\mathbb Z.
\]

Here evenness of \(K\) says \(B(u/4,u/4)=C(u,u)/4\in2\mathbb Z\). Again,

\[
J=\{v\in P:C(u,v)\equiv0\pmod4\}.
\tag{13}
\]

Norm parity vanishes on this kernel exactly when it is zero or equals \(C(u,\cdot)\pmod2\). To see that no extra possibility arises from the modulus four, choose \(y\in P\) with \(C(u,y)\) odd. If \(C(u,v)\equiv2\pmod4\), then \(v-2y\in J\), and \(v\) and \(v-2y\) have the same norm parity. Thus the entire kernel modulo two has even norm. Accordingly \(P\) is even or \(u\) is characteristic. In both cases \(8\mid r\), using \(C(u,u)\equiv r\pmod8\) in the odd case.

The phase condition gives \(h=z/4\), \(z\in P\), with \(C(z,u)\) odd. Therefore (12) applies unchanged. This proves the third row.

## Type and defect

For \(x\in K^*\), equation (1) applied to \(4x\) gives

\[
2B(x,x)-4B(h,x)\in\mathbb Z.
\]

Hence every momentum energy in the actual coset \(K^*-h\) is congruent to \(B(h,h)/2\) modulo \(1/4\). Oscillator increments lie in \((1/4)\mathbb Z\), while their vacuum anomaly is \((2t+3s)/32\). Thus the exact type-zero criterion is

\[
\boxed{2t+3s+\kappa\equiv0\pmod8.}
\tag{14}
\]

Changing \(h\) by a vector in \(K^*\) leaves its momentum coset unchanged; the same calculation shows that it changes \(16B(h,h)\) by a multiple of eight. The shift norm used above is therefore well defined for this purpose, even when its shortest vector is nonzero.

Let \(D=2^v\), \(v\ge0\), and let \(b_4\) be the number of order-four invariant factors of \(A_K\). The reviewed [discriminant bound](lattice-order-four.md#small-defect-for-an-unshifted-standard-lift) gives \(b_4\le\min(t,s)\) without requiring an unshifted lift. Put

\[
t=b_4+x,\qquad s=b_4+y,\qquad x,y\ge0.
\]

The discriminant descriptions (7) and (8), the defect formula and the rank equation give the following table. In every row \(y=2z\) is even.

| \(\delta\) | \(b_4\) | \(x+y\) | Rank equation | Range of \(z\) |
| ---: | ---: | ---: | --- | --- |
| 1 | \(r-1\) | \(2v+1\) | \(r=6n+(1-v-z)/2\) | \(0\le z\le v\) |
| 2 | \(r-2\) | \(2v+2\) | \(r=6n+1-(v+z)/2\) | \(0\le z\le v+1\) |
| 4 | \(r-2\) | \(2v\) | \(r=6n+(3-v-z)/2\) | \(0\le z\le v\) |

For \(\delta=1\), the odd rank forces \(v+z\equiv3\pmod4\), excluding \(v=0,1\). If \(v=2\), necessarily \(z=1\), \(r=6n-1\), \(t=r+2\) and \(s=r+1\). Since \(\kappa\equiv2r\pmod8\), the left side of (14) is \(42n\pmod8\), nonzero for odd \(n\). Thus \(v\ge3\).

For \(\delta=2\), the even rank forces \(v+z\equiv2\pmod4\), excluding \(v=0\). If \(v=1\), necessarily \(z=1\), \(r=6n\) and \(t=s=r\). The left side of (14) is \(30n+\kappa\pmod8\), which cannot vanish for odd \(n\) and \(\kappa\in\{0,4\}\). Thus \(v\ge2\).

For \(\delta=4\), the condition \(8\mid r\) first forces \(v+z\equiv3\pmod4\). Values \(v=0,1\) are impossible. For \(v=2\), the only remaining value is \(z=1\), and for \(v=3\) it is \(z=0\); both give \(r=6n\), which is not divisible by eight for odd \(n\). Thus \(v\ge4\).

These prove all three multiplicity bounds. They are necessary arithmetic conditions; no assertion is made that every tuple satisfying them is realized by an actual fixed lattice.

## Independent review

The `local_smith` agent independently derived the local and marked decompositions (4)–(8), the determinant restrictions, and the determinant-one parity and norm calculation. The fresh `kernel_jump_review` agent independently derived the whole theorem, checked the lift formula and both norm-congruence sources directly, and passed every case without a mathematical gap. Its separate arithmetic reviewer also confirmed the defect deductions. Finite arithmetic checks through odd \(n\le31\) and independently through odd \(n\le501\) reproduced the lower bounds \(v\ge3,2,4\); the proofs above do not depend on those finite checks.
