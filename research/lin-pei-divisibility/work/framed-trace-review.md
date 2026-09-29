# Framed trace review

The proposed claim passes independent review: every strongly rational holomorphic framed VOA \(V\) of central charge \(24n\), with \(n\geq1\), satisfies

\[
\boxed{3\mid\dim V_n.}
\]

This assertion holds for all \(n\), including multiples of 3. It does not by itself establish the 2-primary part of Lin–Pei divisibility. Neither global unitarity nor a transitive group of frame symmetries is required.

## Frame hypothesis

Write \(r=48n\) for the number of Ising factors and

\[
\omega=e_1+\cdots+e_r,
\qquad
Y(e_i,z)=\sum_{m\in\mathbb Z}L_i(m)z^{-m-2}.
\]

The definition of a frame requires that each factor generate the simple Ising VOA \(L(1/2,0)\), that the factor Virasoro algebras commute, and that their conformal vectors sum to the ambient conformal vector. The resulting restriction of \(V\) to the frame is a sum of tensor products of Ising modules with lowest weights \(0,1/2,1/16\). These are Definition 2.1 and Theorem 2.3(3)–(4) of [Dong–Griess–Höhn, Framed vertex operator algebras, codes and the moonshine module](https://arxiv.org/html/q-alg/9707008).

It follows directly from this module decomposition that every eigenvalue of \(L_i(0)\) on \(V\) belongs to \((1/16)\mathbb Z\). In particular, on every finite-dimensional ordinary grade \(V_m\),

\[
16\operatorname{Tr}_{V_m}L_i(0)\in\mathbb Z.
\tag{1}
\]

The cited decomposition is a statement about modules for the simple Ising VOA. It is not an assumption that the entire VOA \(V\) carries a positive definite invariant Hermitian form. Having arbitrary Virasoro vectors of central charge \(1/2\), without the simple Ising module condition, would not suffice.

## Primary insertion

Let \(L(m)=\sum_jL_j(m)\). Commutativity of the factors and the vacuum identities give

\[
L(0)e_i=2e_i,\qquad
L(1)e_i=0,\qquad
L(2)e_i=\frac14\mathbf1,\qquad
L(m)e_i=0\quad(m\geq3).
\]

For example, \(e_i=L_i(-2)\mathbf1\), and the only nonzero contribution to \(L(2)e_i\) is the central term in \([L_i(2),L_i(-2)]\mathbf1\). The analogous identities for the total conformal vector include \(L(2)\omega=12n\mathbf1\). Consequently

\[
v_i=e_i-\frac{\omega}{48n}
\]

is an ordinary Virasoro-primary vector of weight 2. In particular it is homogeneous of weight 2 for Zhu's square-bracket grading.

The one-point modularity needed here is Zhu modularity for a state of square-bracket weight 2, as recorded in Proposition 3.1 and equation (3.4) of [Dong–Mason, Rational Vertex Operator Algebras and the Effective Central Charge](https://arxiv.org/html/math/0201318). Strong rationality in the problem supplies its finiteness and semisimplicity hypotheses. Holomorphicity makes the modular representation one-dimensional. The integral normalized exponents \(m-n\) give \(T=1\); the group relation \(S^2=(ST)^3\) then gives \(S=1\). Thus

\[
Z(v_i,\tau)=
\operatorname{Tr}_V\left(L_i(0)-\frac{L(0)}{48n}\right)q^{L(0)-n}
\]

is a scalar weakly holomorphic modular form of weight 2 for the full modular group.

Such a form has zero constant coefficient: its product with \(d\tau\) is a meromorphic differential on the compact modular curve, with its only possible pole at the unique cusp, and its residue there is its constant coefficient divided by \(2\pi i\). There are no extra poles at elliptic points because a holomorphic invariant differential descends holomorphically there. The residue theorem gives

\[
0=[q^0]Z(v_i,\tau)
=\operatorname{Tr}_{V_n}L_i(0)-\frac{\dim V_n}{48}.
\tag{2}
\]

Multiplying (2) by 16 and using (1) yields

\[
\frac{\dim V_n}{3}
=16\operatorname{Tr}_{V_n}L_i(0)\in\mathbb Z,
\]

which proves the claim.

This argument does not assert that the unshifted trace of \(L_i(0)\) is itself modular of weight 2. The primary insertion provides the necessary subtraction.

## Conformal factor generalization

The following precise spectral statement is established by the same proof. Suppose \(\omega=e+f\) is a decomposition into commuting Virasoro conformal vectors, with \(e\in V_2\) of central charge \(c_e\). Define \(L_e(m)\) by its Virasoro field. If \(M\) is a positive integer for which every eigenvalue of \(L_e(0)\) on \(V_n\) lies in \((1/M)\mathbb Z\), then

\[
\boxed{\operatorname{Tr}_{V_n}L_e(0)=\frac{c_e}{24}\dim V_n,}
\qquad
\boxed{\frac{M c_e}{24}\dim V_n\in\mathbb Z.}
\tag{3}
\]

Indeed \(e-(c_e/(24n))\omega\) is total-primary of weight 2, and the previous residue argument applies. Diagonalizability is not needed just for the second assertion: the trace is the sum of eigenvalues with algebraic multiplicities. A regular rational conformal factor with known module weights supplies the spectral condition on every \(V_m\); the explicit common denominator remains part of the hypothesis.

For \(c_e=a/b\) in lowest terms with \(b>0\), the second part of (3) can be written without rational divisibility notation as

\[
24b\mid Ma\,\dim V_n.
\]

If \(M c_e=A\in\mathbb Z\), this is equivalent to

\[
\frac{24}{\gcd(24,A)}\mid\dim V_n.
\]

For an Ising factor \(c_e=1/2\), \(M=16\), and \(A=8\), this recovers divisibility by 3. The framing assumption guarantees a commuting complement. A single vector that is merely called a Virasoro vector should not be silently assumed to have such a complement.

## Independent normalization check

There is an equivalent square-bracket calculation. On a vector \(e\) satisfying the conformal-factor identities above,

\[
L[0]e=
\left(L(0)+\frac12L(1)-\frac16L(2)+\cdots\right)e
=2e-\frac{c_e}{12}\mathbf1.
\]

Hence \(e-(c_e/24)\mathbf1\) itself has square-bracket weight 2. Its one-point function is

\[
\operatorname{Tr}_V\left(L_e(0)-\frac{c_e}{24}\right)q^{L(0)-n},
\]

whose zero constant coefficient gives (3) directly. For an Ising factor the vacuum subtraction is \(1/48\), confirming the denominator in (2).

As arithmetic checks, the formula gives \(\operatorname{Tr}_{V_1}L_i(0)=744/48=31/2\) for \(V_{E_8}^{\otimes3}\), and \(\operatorname{Tr}_{V_2}L_i(0)=947304/48=39471/2\) for \(V_{E_8}^{\otimes6}\). Multiplication by 16 gives the integers 248 and 315768, respectively. These checks confirm normalization; the primary and spectral arguments establish the universal statement.

## Code-dimension audit

The subsequent theorem in [framed-arithmetic.md](framed-arithmetic.md) also passes independent review. Let \(D\) be the actual frame's \(1/16\)-support code, \(s=\dim_{\mathbb F_2}D\), and \(d=\dim V_n\). Its dimension-only conclusions are

\[
s\le6\Longrightarrow24\mid d,\qquad
s\le7\Longrightarrow12\mid d,\qquad
s\le8\Longrightarrow6\mid d.
\tag{4}
\]

These conclusions apply for every \(n\geq1\). The following verification records the multiplicity normalization, the exceptional weight-eight support, and the low-dimensional boundary cases.

### Trace congruence

Let \(a_i\) be the dimension of the negative eigenspace of the \(i\)-th Miyamoto involution on \(V_n\). The trace identity proved above says \(d=48\operatorname{Tr}_{V_n}L_i(0)\). On Ising factors of highest weights \(0,1/2,1/16\), respectively, the integer \(48L_i(0)\) has eigenvalues congruent to \(0,0,3\) modulo 24. Therefore

\[
d\equiv3a_i\pmod{24}.
\tag{5}
\]

The already established \(3\mid d\) permits division of this congruence by 3, giving \(a_i\equiv d/3\pmod8\). This is stronger than the integrality statement alone and is the exact bridge from sector divisibility to (4).

For a product indexed by a binary word \(\delta\), its negative-eigenspace dimension \(a_\delta\) satisfies \(a_\delta\equiv\sum_i\delta_i a_i\pmod2\), by evaluating both sides on each simultaneous eigenspace. Thus \(a_\delta\equiv\operatorname{wt}(\delta)d/3\pmod2\). This parity statement is about the distinguished grade \(n\); this audit does not extend it to arbitrary grades.

### Multiplicity and support

For a support \(I\in D\), put \(t=|I|\), \(C=D^\perp\), \(C_I=\{c\in C:\operatorname{supp}(c)\subseteq I\}\), and \(u_I=\operatorname{rank}(D\to\mathbb F_2^I)\). The constituent multiplicity is

\[
m_I=2^{\dim C_I-t/2}=2^{t/2-u_I}.
\tag{6}
\]

The source inputs were checked against [Dong–Griess–Höhn](https://arxiv.org/html/q-alg/9707008), Proposition 2.5 and the conformal-block proof of Theorem 2.19. Each support sector is irreducible over the code VOA; its constituents form one orbit under the projected code and have equal multiplicity. The proof of Theorem 2.19, before taking supports, gives total constituent multiplicity \(|C|/2^{t/2}\). The orbit has \(|C|/|C_I|\) distinct constituents, which gives (6) upon division. The relation \(\dim C_I=t-u_I\) follows by binary linear duality.

This uses the actual module decomposition, including its unsymmetrized multiplicities. It is not a deduction from equality of scalar specialized characters.

The code \(C\) is even and \(D\) is triply even. Since \(D=C^\perp\), the evenness of \(C\) also gives \(\mathbf1\in D\), so \(s\geq1\). If \(d_I=\dim(V^I)_n\neq0\), then \(t/16\leq n\). The full support has \(t=48n\), hence lowest possible total weight \(3n>n\), and contributes nothing. Every contributing nonzero \(I\) is proper; its nonzero complement \(\mathbf1+I\) lies in the kernel of restriction to \(I\). Consequently

\[
u_I\leq s-1,\qquad
m_I\text{ is divisible by }2^{\max(0,t/2-s+1)}.
\tag{7}
\]

For \(t\geq16\), this gives \(2^{\max(0,9-s)}\mid d_I\). Triply evenness leaves only \(t=8\) as a possible smaller nonzero support.

### Weight-eight support

Fix \(t=8\), put \(u=u_I\), and let \(H\) be the shortening of \(D\) to \(I^c\). Its dimension is \(k=s-u\). The complement \(\mathbf1+I\) shows that \(k\geq1\) and that \(H\) contains the all-one word on \(I^c\). Its length is \(L=48n-8\), which is divisible by 8.

Restriction of \(D\) to \(I\) is doubly even: for every \(x\in D\),

\[
\operatorname{wt}(x|_I)
=\frac{\operatorname{wt}(x)+\operatorname{wt}(I)-\operatorname{wt}(x+I)}2
\in4\mathbb Z.
\]

A binary doubly even code is self-orthogonal, so \(u\leq4\). Since \(I|_I=\mathbf1_I\), one also has \(u\geq1\). In particular the exponent \(4-u\) in (6) is nonnegative.

By duality, the outside labels of the support sector form one coset \(x+H^\perp\). Its words all have odd weight: the inside factors contribute ground weight \(8/16=1/2\), and the outside factors contribute half the Hamming weight; their sum must be an integer.

Choose a basis of \(H\) beginning with its all-one word and partition the outside coordinates by their complete generator-matrix columns. Every column has first entry 1. If \(\ell\) is the size of any column class, then

\[
2^{b(k)}\mid\ell,\qquad
b(k)=\max(0,\min(3,5-k)).
\tag{8}
\]

Here is a direct verification covering the low-dimensional cases:

| \(k\) | Column-class expression | Guaranteed divisor |
|---:|---|---:|
| 1 | The single class has size \(L\). | 8 |
| 2 | Each class is a row support or its complement. | 8 |
| 3 | Inclusion–exclusion uses intersections of at most two row supports. | 4 |
| 4 | Inclusion–exclusion uses intersections of at most three row supports. | 2 |
| \(\geq5\) | No extra divisibility is asserted. | 1 |

Indeed every support in \(H\) has weight divisible by 8. For two such codewords, the identity \(\operatorname{wt}(x+y)=\operatorname{wt}(x)+\operatorname{wt}(y)-2|\operatorname{supp}(x)\cap\operatorname{supp}(y)|\) makes each pairwise intersection divisible by 4. The corresponding three-word identity has an additional \(4\) times the triple intersection; its other terms are multiples of 8, so triple intersections are even. Inclusion–exclusion also uses the total length \(L\), which is divisible by 8. This proves every row of the table, including classes of size zero.

Membership in \(x+H^\perp\) depends only on the parity of the selected labels in each column class. Its weight enumerator therefore sums products of the even or odd binomial enumerator of each class. Since all words in the coset are odd, each product includes at least one odd class. For odd \(j\),

\[
j\binom{\ell}{j}=\ell\binom{\ell-1}{j-1}
\]

shows \(2^{b(k)}\mid\binom{\ell}{j}\). Thus every coefficient of the entire outside coset enumerator is divisible by \(2^{b(k)}\).

Multiplying this enumerator by the eight Ising \(1/16\) characters and by the common multiplicity \(2^{4-u}\) yields the actual sector character. Each Ising character has integral coefficients after extracting its leading fractional power, and each constituent here has integral total conformal weight. Coefficientwise divisibility therefore survives specialization:

\[
2^{4-u+b(s-u)}\mid d_I.
\tag{9}
\]

This step does not require an unproved congruence for the Ising character coefficients.

### Dimension bound

Set \(e(s,u)=4-u+b(s-u)\), with \(1\leq u\leq4\) and \(s-u\geq1\). If \(s-u\leq2\), then \(b=3\) and \(e\geq3\). If \(s-u=3,4\), then \(e=9-s\). If \(s-u\geq5\), then \(e=4-u\geq9-s\). In all cases,

\[
e(s,u)\geq\max(0,\min(3,9-s)).
\tag{10}
\]

As a finite arithmetic check of this inequality, the minimum allowed \(e(s,u)\) for \(s=2,3,\ldots,9\) is respectively \(6,5,4,3,3,2,1,0\). When \(s=1\), no weight-eight support can occur: \(D=\{0,\mathbf1\}\) at length \(48n\). These checks agree with the preceding general inequality; they are not the proof of it.

Combine (7), (9), and (10). Every nonzero sector contributing at grade \(n\) has dimension divisible by 8 when \(s\leq6\), by 4 when \(s\leq7\), and by 2 when \(s\leq8\). Because

\[
a_i=\sum_{\substack{I\in D\\i\in I}}d_I,
\]

the same divisibility holds for \(a_i\). Equation (5) proves the three implications (4). This covers all positive \(n\), including \(n=1\), and does not use the full-support sector or any uniform classification of frames.

### Local criterion and scope

The coordinate criterion in the arithmetic note is valid: for \(a\in\{1,2,3\}\), if one coordinate \(i\) belongs only to contributing sectors whose grade-\(n\) dimensions are divisible by \(2^a\), then \(3\cdot2^a\mid d\). Supports of size greater than \(16n\) can be discarded before checking this condition. Formula (6), the general estimate (7), and the weight-eight estimate (9) can provide the necessary factors even when \(s>8\).

The integer-linear-combination criterion is valid as well. For \(\lambda_i\in\mathbb Z\), summing (5) gives

\[
d\sum_i\lambda_i
\equiv
3\sum_I\left(\sum_{i\in I}\lambda_i\right)d_I
\pmod{24}.
\]

If \(\sum_i\lambda_i\) is odd and each summand on the right is divisible by \(3\cdot2^a\), reduction modulo \(2^a\) makes \(2^a\mid d\); the separately proved \(3\mid d\) gives the combined divisor. No invertibility modulo 3 of \(\sum_i\lambda_i\) is needed. The restriction \(a\leq3\) is essential for this inference from a congruence modulo 24.

Accordingly, frames with \(s\leq7\) satisfy the complete Lin–Pei target for every \(n\); those with \(s\leq8\) do so when \(n\) is even. The estimates do not establish the missing 2-primary divisor for every frame. For \(s\geq9\), an admissible pair \(u=4\), \(k\geq5\) leaves zero power of two in (9). This is a limit of the present bound, not evidence that the corresponding hypothetical sector can occur in every genuine holomorphic extension.
