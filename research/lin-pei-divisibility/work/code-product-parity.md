# A code-product certificate for critical parity

The full [entry](../ENTRY.md), [problem](../input/problem.md), and Markdown skill were read. This note gives a sufficient condition for even critical dimension that is computable from the support code. It specializes the [weighted Ising trace criterion](framed-arithmetic.md#local-criterion); it does not supply an even member for every fixed-code family.

## Result

Let $V$ be an actual strongly rational holomorphic framed VOA of central charge $24n$, let $D$ be its support code of length $r=48n$, and put $C=D^\perp$. Write $\alpha\cdot\beta$ for coordinatewise multiplication and define

\[
D^{(2)}=\operatorname{span}_{\mathbb F_2}
\{\alpha\cdot\beta:\alpha,\beta\in D\},
\qquad P=(D^{(2)})^\perp.
\tag{1}
\]

Then

\[
\boxed{P\text{ not doubly even}\quad\Longrightarrow\quad
6\mid\dim V_n.}
\tag{2}
\]

There is no restriction on $\dim D$. In particular, (2) holds whenever

\[
\dim D^{(2)}<24n.
\tag{3}
\]

This proves the full Lin–Pei divisor when $n$ is even. For odd $n$, the further factor of two is not proved here.

## Direct sector proof

Since $\mathbf1\in D$, one has $D\subseteq D^{(2)}$ and hence $P\subseteq C$. In particular, $P$ is even. If it is not doubly even, choose $\xi\in P$ with $\operatorname{wt}\xi\equiv2\pmod4$. For every $\beta\in D$ the integer $\operatorname{wt}(\beta\cdot\xi)$ is even, and

\[
q_\xi(\beta)=\frac{\operatorname{wt}(\beta\cdot\xi)}2\pmod2
\tag{4}
\]

is a linear functional on $D$. Indeed, its additivity defect on $\beta,\gamma$ is $\operatorname{wt}(\beta\cdot\gamma\cdot\xi)$ modulo two, which vanishes by (1). Moreover,

\[
q_\xi(\mathbf1)=1.
\tag{5}
\]

For a nonzero support $\beta$, put $I=\operatorname{supp}\beta$ and

\[
\mu_\beta=|I|/2-\operatorname{rank}(D\longrightarrow\mathbb F_2^I),
\qquad d_\beta=\dim(V^\beta)_n.
\]

The [actual sector multiplicity](framed-arithmetic.md#sector-multiplicity) is $2^{\mu_\beta}$. Thus $d_\beta$ is even whenever $\mu_\beta\ge1$. When $\mu_\beta=0$, the supported code $C_I$ has dimension $|I|/2$ and contains a doubly even self-dual subcode; it is therefore itself that doubly even self-dual code. For each $\gamma\in D$,

\[
\langle\beta\cdot\xi,\gamma\rangle
=\langle\xi,\beta\cdot\gamma\rangle=0.
\]

Consequently $\beta\cdot\xi\in C_I$, so $q_\xi(\beta)=0$ in this remaining case as well. Therefore

\[
q_\xi(\beta)d_\beta=0\quad\text{in }\mathbb F_2
\qquad\text{for every }\beta\in D.
\tag{6}
\]

The support-zero case of (6) uses $q_\xi(0)=0$ and needs no multiplicity assertion. Write $d=\dim V_n$. The individual Ising congruences $3a_i\equiv d\pmod{24}$ imply the vector identity

\[
\sum_{\beta\in D}(d_\beta\bmod2)\,\beta
=(d\bmod2)\mathbf1.
\tag{7}
\]

Apply $q_\xi$ to (7). Equations (5)–(6) give $d\equiv0\pmod2$. The already proved framed factor of three proves (2).

## Actual automorphism proof

There is an independent interpretation through the pointwise frame stabilizer. Equation (1) says exactly that $\beta\cdot\xi\in C$ for every $\beta\in D$. Since $D$ is triply even and $\operatorname{wt}\xi\equiv2\pmod4$, the vector $\xi$ is not in $D=C^\perp$. [Lam–Yamauchi, Theorem 6.7 and its proof](https://arxiv.org/html/math/0605176) therefore construct an actual automorphism $\theta_\xi$ fixing the frame pointwise and satisfying

\[
\theta_\xi^2|_{V^\beta}=(-1)^{q_\xi(\beta)}.
\tag{8}
\]

The proof explicitly uses eigenvalues $\pm1$ on the sectors where (4) is zero and $\pm i$ on the other sectors. Choose a word $\delta$ representing $q_\xi\in D^*$ under the perfect pairing $D\times(\mathbb F_2^r/C)$. Equation (5) says that $\delta$ has odd weight, and (8) identifies $\theta_\xi^2$ with the actual Miyamoto product $\tau_\delta$.

Every automorphism preserves the normalized invariant bilinear form on $V$. Its restriction to $V_n$ is nondegenerate. The $i$- and $-i$-eigenspaces of $\theta_\xi$ therefore pair nondegenerately with one another, so the negative eigenspace of $\theta_\xi^2$ has even dimension. The [Ising product parity identity](framed-arithmetic.md#ising-trace), applied to the odd word $\delta$, identifies the parity of that dimension with $d\bmod2$. This proves (2) again.

## Finite criterion and limit

If $b_1,\ldots,b_s$ is a generator basis of $D$, the products $b_i\cdot b_j$ for $i\le j$ generate $D^{(2)}$. Binary row reduction computes $P$. An even code with basis $p_1,\ldots,p_k$ is doubly even exactly when every $p_i$ has weight divisible by four and every $\langle p_i,p_j\rangle$ is zero. A failure yields an explicit certificate $\xi$: either a basis vector of weight two modulo four or the sum of two basis vectors with odd pairing.

A doubly even code is self-orthogonal and has dimension at most $r/2$. Since $\dim P=r-\dim D^{(2)}$, this proves the sufficient dimension bound (3).

The direct proof identifies the precise relationship to the earlier criterion: $q_\xi$ separates $\mathbf1$ from the span of all supports having multiplicity one. Thus (2) is an efficient certificate for that established mechanism. If $P$ is doubly even, this certificate gives no conclusion; neither the existence of another even extension nor the vanishing of the [relative obstruction modulo four](code-relative-parity.md#exact-obstruction-modulo-four) follows.

## Review

An independent reader checked the primary-source construction and the sectorwise square formula (8). A second reader checked the complete saved note, independently deriving the direct sector proof, the automorphism proof from the primary source, the finite basis test, and the dimension bound. Both reviews passed. No finite sample is used to infer the criterion.
