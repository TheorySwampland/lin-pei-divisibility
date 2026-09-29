# Current in the square orbifold

The full [entry](../ENTRY.md) and [fixed problem](../input/problem.md) were read, and the Markdown skill is applied. The arguments below passed focused independent review before this note was written. This note extends the scope of the [kernel classification](lattice-kernel-jump.md) and proves a further family of genuine order-four lattice orbifolds.

## Result

Let \(L\) be positive definite, even and unimodular of rank \(24n\). Let \(\nu\) have order four, and suppose

\[
g=\widehat\nu e^{2\pi i h_0},\qquad h\in K\otimes\mathbb Q,
\qquad K=L^\nu,
\]

has actual order four and type zero. The standard lift is allowed to have order eight. Define

\[
\chi(k)=e^{2\pi i B(h,k)},\qquad K_0=\ker\chi.
\]

Assume

\[
B(K,K)\subset2\mathbb Z,
\qquad B(K_0,K_0)\subset4\mathbb Z,
\qquad B(u,u)\equiv2\pmod4\text{ for some }u\in K.
\tag{1}
\]

Then the actual canonical square orbifold

\[
U=V_L^{\operatorname{orb}(g^2)}
\]

satisfies \(24\mid\dim U_n\). If \(n\) is odd, the actual canonical order-four orbifold \(W=V_L^{\operatorname{orb}(g)}\) satisfies

\[
\boxed{12\mid\dim W_n.}
\tag{2}
\]

This covers the entire \(\delta=1\) kernel-jump case and the \(\delta=2\) case with odd \(\alpha\) in its exceptional block \(2\left(\begin{smallmatrix}\alpha&b\\b&2\gamma\end{smallmatrix}\right)\). There is no condition on pairings in the minus-one eigenlattice. The remaining content-two case in which every norm is divisible by four is outside hypothesis (1).

## Divisible kernel content

The [three-case kernel theorem](lattice-kernel-jump.md) remains valid when its hypothesis \(\operatorname{content}(K_0)=4\) is weakened to

\[
4\mid\operatorname{content}(K_0),
\qquad \operatorname{content}(K)\in\{1,2\}.
\tag{3}
\]

Indeed every local splitting in that proof uses only that the lower Gram block is divisible by four. The exact-order condition, determinant computation, global scaled-kernel parity, shift norm, type congruence and defect bound then apply unchanged.

There is only one additional case. Put \(P=(K_0,B/4)\). The proof gives \(\det P\in\{1,2\}\). If \(K_0\) has content greater than four, then \(P\) has even pairing content, so \(2^{\operatorname{rank}P}\mid\det P\). Consequently \(P=\langle2\rangle\), \(K=\langle2\rangle\) in the original form, and \(K_0=\langle8\rangle\). This is the rank-one \(\delta=1\) case. It satisfies the same theorem; in fact, for odd \(n\), its multiplicity has the stronger lower bound \(v_2(D)\ge6n+1\).

For the last assertion, take a generator \(u\) of \(K\) with \(B(u,u)=2\). The shift is \(h\equiv u/4\pmod{K^*}\), giving \(\kappa=16B(h,h)\equiv2\pmod8\). Rank and type zero give

\[
t+2s=24n-1,\qquad s\equiv0\pmod8.
\]

For odd \(n\), therefore \(s\le12n-4\), and

\[
v_2(D)=\frac{t+s-1}{2}
=\frac{24n-2-s}{2}\ge6n+1.
\]

In particular (3) gives the same three odd-\(n\) conclusions as before:

| Content of \(K\) | \([K:K_0]\) | \(\delta=2r-v_2(\det K)\) | Multiplicity |
| --- | ---: | ---: | --- |
| 2 | 2 | 1 | \(8\mid D\) |
| 2 | 2 | 2 | \(4\mid D\) |
| 1 | 4 | 4 | \(16\mid D\) |

## The square fixes the full fixed lattice

Let \(F=L^{\nu^2}\), and let \(f\in F\). Put \(k=f+\nu f\in K\). The standard-lift square formula [Gemünden–Keller, Theorem 3.3, equation (11)](https://arxiv.org/html/1802.10581v1#S3.SS2), together with the commuting fixed shift, gives the scalar on the lattice state \(e^f\):

\[
\begin{aligned}
\psi(f)
&=(-1)^{B(f,\nu f)}e^{4\pi i B(h,f)}\\
&=(-1)^{B(k,k)/2}\chi(k).
\end{aligned}
\tag{4}
\]

The second equality uses \(B(k,k)/2=B(f,f)+B(f,\nu f)\), the evenness of \(F\), and \(B(h,k)=2B(h,f)\).

Because \(K\) has even pairings, the exact fourth-power condition in [the kernel theorem](lattice-kernel-jump.md#exact-order-condition) gives \(\chi^2=1\). Under (1), \(K_0\ne K\), so \(\chi\) is nontrivial and \([K:K_0]=2\).

The function

\[
Q(k)=B(k,k)/2\pmod2
\]

is linear on \(K\): its cross term is \(B(k,l)\), which is even. It is nonzero by the last condition in (1), and vanishes on \(K_0\). Its kernel and \(K_0\) both have index two. Thus

\[
\chi(k)=(-1)^{Q(k)}\qquad(k\in K).
\]

Equation (4) gives \(\psi(f)=1\) for every \(f\in F\). The square also fixes the Heisenberg space of \(F\), so

\[
\boxed{g^2\text{ fixes }V_F\text{ pointwise}.}
\tag{5}
\]

## An odd pairing in the square fixed lattice

Let \(M=L\cap F_{\mathbb Q}^{\perp}\). On this rational space, \(\nu^2=-1\), so

\[
B(y,\nu y)=0\qquad(y\in M\otimes\mathbb Q).
\tag{6}
\]

Primitivity of \(F\) and unimodularity of \(L\) give \(\pi_F L=F^*\). Hence every \(x\in F^*\) has a completion \(x+y\in L\) with \(y\in M^*\). Pairing that lattice vector with its \(\nu\)-image and using (6) gives

\[
B(x,\nu x)=B(x+y,\nu(x+y))\in\mathbb Z.
\tag{7}
\]

If every pairing on \(F\) were even, the vector \(x=u/2\) from (1) would belong to \(F^*\). Since \(\nu u=u\), equation (7) would require

\[
B(x,\nu x)=B(u,u)/4\in\mathbb Z,
\]

contradicting \(B(u,u)\equiv2\pmod4\). Thus \(F\) contains an odd pairing. The discriminant of the fixed lattice of an involution is a power of two; consequently its pairing content is one.

By (5), \(V_F\) embeds in the canonical square orbifold \(U\). Positive-definite lattice regularity gives integral semisimple current charges on \(U\), and the [integral-current trace criterion](trace-review.md#integral-current-extension) with content one proves

\[
\boxed{24\mid d_U:=\dim U_n.}
\tag{8}
\]

The canonical extension and its positivity are those already verified in [the order-four tower](lattice-order-four.md#canonical-extension-and-its-intermediate-involution). No identification of \(U\) with a lattice VOA is required.

## Reduction of the remaining odd-parameter case

There is a useful general consequence of the weakened multiplicity theorem. For any genuine order-four type-zero lattice automorphism with odd \(n\), suppose either \(K=0\), or \(K\ne0\) and \(\operatorname{content}(K_0)\ge4\). Then

\[
\boxed{D\ge4.}
\tag{9}
\]

For nonzero \(K\), its discriminant exponent divides four, so its pairing content is one, two or four. The first two cases follow from (3); the third follows from the [full-content-four characteristic-shift theorem](lattice-order-four-shift.md), which gives \(16\mid D\). If \(K=0\), then

\[
D=2^{(t+s)/2},\qquad t+2s=24n,
\qquad D\ge2^{6n}\ge4.
\]

Use the canonical \(\mathbb Z_4^2\)-labelled modules \(X_{ij}\) from the order-four tower, and set

\[
E=\dim(X_{10})_n=\dim(X_{30})_n.
\]

The odd-twisted character divided by \(D\) has integral coefficients. At an integer conformal grade its whole coefficient belongs to the canonical module \(X_{10}\); the inverse sector has the same dimension. Therefore (9) implies \(4\mid E\).

Let \(k\) be the canonical type-zero involution of \(U\) whose orbifold is \(W\). Its full twisted module has integer-grade dimension \(2E\). The [internal involution trace congruence](involution-route.md) gives

\[
\operatorname{Tr}_{U_n}k\equiv2E\pmod{24}.
\]

The canonical extension also gives

\[
d_W=\frac{d_U+\operatorname{Tr}_{U_n}k}{2}+2E.
\]

Consequently

\[
\boxed{2d_W-d_U\equiv6E\equiv0\pmod{24}.}
\tag{10}
\]

Thus every case covered by (9) satisfies the exact equivalence

\[
\boxed{12\mid d_W\quad\Longleftrightarrow\quad24\mid d_U.}
\tag{11}
\]

Equation (8) establishes the right side under hypothesis (1), proving (2). Equation (11) by itself does not assert that the right side always holds. Surviving kernel content at most two is already handled by integral currents in \(W\); the remaining odd-\(n\) cases therefore reduce to the strengthened square-orbifold divisibility in (11).

## Independent review

The `kernel_jump_review` agent and a separate audit independently passed the weakening from exact content four to divisibility by four, including the rank-one additional case. The same focused reviewer independently derived the square phase, norm character, current argument and tower congruence. Its dedicated glue reviewer checked (7) and supplied the direct contradiction with \(u/2\), eliminating an unnecessary intermediate scaled-lattice classification. The `local_smith` agent independently checked the same glue obstruction. These reviews passed. The theorem deliberately excludes the content-two case with all norms divisible by four; that case admits local data with even pairing content in \(F\).
