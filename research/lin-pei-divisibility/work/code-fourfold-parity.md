# A fourfold-intersection parity certificate

The full [entry](../ENTRY.md), [problem](../input/problem.md), and Markdown style skill were read. This note extracts an arithmetic consequence of the fourfold-intersection tensor in the [actual Clifford phase](framed-clifford-phase.md). Its main proof uses the support multiplicity and binary coordinate algebra, without a character approximation or a phase-degree bound.

## Result

Let $V$ be an actual strongly rational holomorphic framed VOA of central charge $24n$, with support code $D\subseteq\mathbb F_2^r$, where $r=48n$, and $C=D^\perp$. Define

\[
T(a,b,c,d)=|abcd|\pmod2,
\qquad
R_4=\{\beta\in D:T(\beta,a,b,c)=0\text{ for all }a,b,c\in D\}.
\tag{1}
\]

Products of codewords are coordinatewise. Triply evenness makes $T$ an alternating four-linear form: repeating an argument reduces the intersection to at most three codewords, whose intersection has even cardinality. In particular $\mathbf1\in R_4$.

For a nonzero support $\beta\in D$, write $I=\operatorname{supp}\beta$ and

\[
\mu_\beta=\frac{|I|}{2}-\dim(\beta D)
=\frac{|I|}{2}-\operatorname{rank}(D\longrightarrow\mathbb F_2^I).
\tag{2}
\]

Then

\[
\boxed{\beta\in R_4\setminus\{0\}\quad\Longrightarrow\quad\mu_\beta\ge1.}
\tag{3}
\]

The exact Ising constituent multiplicity of $V^\beta$ is $2^{\mu_\beta}$. Thus every graded coefficient of a nonzero support sector in $R_4$ is even. A classification of the case $\mu_\beta=1$, together with actual lattice recognition in the fully paired case, gives

\[
\boxed{T=0\quad\Longrightarrow\quad12\mid\dim V_n.}
\tag{4}
\]

This proves the full Lin–Pei divisor for every $n\ge1$ under the stated code condition. When $T=0$, the critical dimensions of all actual holomorphic extensions with the same structure codes are also congruent modulo four, directly from their sector multiplicities.

## Supported coordinate algebra

Fix $\beta\in R_4\setminus\{0\}$ and regard $R=\beta D$ as a code of length $t=|I|$. It contains the all-one word of $I$. For $a\in D$, triply evenness gives $|\beta a|\equiv0\pmod4$, so $R$ is doubly even and therefore self-orthogonal. In particular, $\mu_\beta\ge0$.

Suppose $\mu_\beta=0$. Then $\dim R=t/2$, hence $R=R^\perp$. For $a,b,c\in D$, equation (1) gives

\[
\langle(\beta a)(\beta b),\beta c\rangle
=|\beta abc|=0\pmod2.
\tag{5}
\]

It follows that $R$ is closed under coordinatewise multiplication. Together with its all-one word, this makes $R$ a unital subalgebra of $\mathbb F_2^I$.

Such a subalgebra consists of the functions constant on the blocks of a partition of $I$. Indeed, declare two coordinates equivalent when every element of $R$ has the same value on them. For any one equivalence class, products of separating functions, using their complements when necessary, construct its indicator in $R$. These class indicators form a basis of $R$.

Each class indicator is a nonzero word of the doubly even code $R$, so every class has size at least four. Therefore

\[
\dim R\le\frac t4<\frac t2,
\]

contradicting self-duality. This proves (3). The argument applies to the given support code itself and to every actual extension with that code.

## Multiplicity two

Keep $\beta\in R_4\setminus\{0\}$ and $R=\beta D$, but now suppose $\mu_\beta=1$. Then $\dim R=t/2-1$. Besides being doubly even, $R$ has even triple intersections by (1). Since $R$ contains its all-one word, $R^\perp$ is even. The quotient

\[
Q=R^\perp/R
\]

is therefore a nondegenerate alternating plane. Products $ab$, for $a,b\in R$, belong to $R^\perp$, because $\langle ab,c\rangle=0$ for every $c\in R$. Two products with a common factor pair trivially in $Q$.

In fact, all product classes pair trivially. Otherwise choose $ab,cd$ with classes $u,v$ satisfying $\langle u,v\rangle=1$. The class of $ac$ is orthogonal to both $u$ and $v$, by the common-factor observation, and hence is zero in the plane $Q$. The same holds for $ad,bc,bd$. But then $(a+c)b$ has class $u$ and $(a+c)d$ has class $v$, contradicting the same common-factor observation.

Let $H=R^{(2)}$ be the span of these products. It contains $R$, because $a^2=a$, and the preceding argument makes $H$ self-orthogonal. Thus $\dim H\le t/2$. Equality $H=R$ would make $R$ a unital coordinate algebra with doubly even atoms, forcing $\dim R\le t/4$. This contradicts $\dim R=t/2-1$, since $t\ge8$. Consequently

\[
H=R+\langle h\rangle,
\qquad \dim H=t/2,
\qquad H=H^\perp.
\]

For $x,y\in R$, one has

\[
\langle xh,y\rangle=\langle h,xy\rangle=0,
\qquad
\langle xh,h\rangle=\langle x,h^2\rangle
=\langle x,h\rangle=0.
\]

Therefore $xh\in H^\perp=H$. Together with $R^{(2)}\subseteq H$ and $h^2=h$, this makes $H$ a unital coordinate algebra. Its partition atoms are even, by self-orthogonality. There are $t/2$ atoms on $t$ coordinates, so all atoms have size two. The doubly even codimension-one subcode $R$ is then exactly

\[
\boxed{R=d(\operatorname{Even}_{t/2}),}
\tag{3a}
\]

where $d$ repeats each coordinate twice.

These pairs are the exact equal-column classes of a generator matrix for the full code $D$ on the coordinates of $I$. Indeed, the coordinate functions of $\operatorname{Even}_m$ are distinct for $m=t/2\ge4$, so (3a) has classes of size exactly two. A global equal-column class meeting $I$ is wholly contained in $I$, because $\beta\in D$ takes the value one throughout that class. Thus

\[
\boxed{\beta\in R_4,\ \mu_\beta=1
\quad\Longrightarrow\quad
\operatorname{supp}\beta\text{ is a union of global column classes of size two}.}
\tag{3b}
\]

## Critical consequence

The [exact sector multiplicity](framed-arithmetic.md#sector-multiplicity) is

\[
m_\beta=2^{\mu_\beta}.
\tag{6}
\]

Every Ising constituent in $V^\beta$ occurs with this multiplicity, so (3) makes its entire graded character even. If $T=0$, this applies to every nonzero support.

For a frame coordinate $i$, let

\[
a_i=\sum_{\beta_i=1}\dim(V^\beta)_n.
\]

Every support in this sum is nonzero. Thus $a_i$ is even when $T=0$, and the individual [Ising trace congruence](framed-arithmetic.md#ising-trace),

\[
\dim V_n\equiv3a_i\pmod{24},
\tag{7}
\]

first proves $6\mid\dim V_n$. The support-zero sector may have odd coefficients; it is absent from $a_i$. No coefficientwise evenness of the full VOA character is claimed.

To obtain (4), partition all frame coordinates by equality of their evaluation columns on $D$. If one class has size different from two, choose $i$ in that class. Every support containing $i$ has $\mu_\beta\ge1$ by (3), and (3b) excludes equality. Hence all sectors entering $a_i$ have multiplicity divisible by four. Equation (7) gives $12\mid\dim V_n$.

If every column class has size two, pair its coordinates. Then $D=d(E)$ for a doubly even code $E$ of length $24n$. Every pair word belongs to $C$, so the actual $V$ contains the conformal lattice subalgebra $(V_{2\mathbb Z})^{\otimes24n}$. The [full-rank current argument](extended-doubling.md#pair-code-and-its-heisenberg-space) identifies the given $V$ as a positive-definite even unimodular lattice VOA: these currents are toral, their rank equals the central charge, and the Dong–Mason lattice-recognition theorem applies. The already proved lattice divisibility theorem gives $12\mid\dim V_n$. This proves (4) in the remaining case without changing the actual extension.

There is also a consequence for the [relative obstruction modulo four](code-relative-parity.md#exact-obstruction-modulo-four). Its bilinear form is

\[
B_{V,n}(\delta,\epsilon)
=\sum_{\beta\in D}\dim(V^\beta)_n
\langle\beta,\delta\rangle\langle\beta,\epsilon\rangle
\quad\text{in }\mathbb F_2.
\tag{8}
\]

When $T=0$, all nonzero-support coefficients in (8) are even, while the zero-support term has zero pairing. Hence $B_{V,n}=0$ on all of $D^*$, for every actual member of the fixed-code family. The exact triangle-move criterion then proves that the entire family has one critical residue modulo four. The every-member hypothesis is satisfied by the same code calculation; no propagation assumption is needed.

## Exact phase degree

The tensor also determines when the degree-four absolute phase can be reduced. This statement uses the actual labels and fusion law of [the Clifford construction](framed-clifford-phase.md), not just the partial relations on disjoint pairs.

Put $H=D^{(2)}=\operatorname{span}\{ab:a,b\in D\}$. Each generator $ab$ has weight divisible by four, and

\[
\langle ab,cd\rangle=T(a,b,c,d).
\]

Therefore $T=0$ is equivalent to $H$ being doubly even. In that case the ordered-coordinate cocycle $E$ restricts to a symmetric alternating bilinear form on $H$. Choose a quadratic function $k:H\to\mathbb F_2$, with $k(0)=0$, whose polar form is $E|_H$, and set

\[
p_\beta(u)=t_\beta(u)+k(\beta u).
\tag{9}
\]

This reparametrization preserves every disjoint-pair sign because $\beta u=0$ there. The row polarization of $t_\beta$ cancels the polarization of $k(\beta u)$, so $p_\beta$ is linear in $u$. Its fusion identity becomes

\[
p_{a+b}(u)+p_a(u)+p_b(u)
=C_3(a,b,u),
\qquad
C_3(a,b,u)=\frac{|abu|}{2}\pmod2.
\tag{10}
\]

Under $T=0$, the function $C_3$ is alternating and trilinear. Additivity follows because its defect in any argument is the corresponding fourfold-intersection parity; a repeated argument gives $|ab|/2\equiv0\pmod2$. Thus, on a basis $d_i$ and with $\beta=\sum_i x_i d_i$,

\[
p_\beta(u)=\sum_i x_i p_{d_i}(u)
+\sum_{i<j}x_ix_j C_3(d_i,d_j,u).
\tag{11}
\]

This is a representative of the actual disjoint phase of total degree at most three. If every triple intersection has cardinality divisible by four, then $C_3=0$ and (11) is bilinear, of total degree at most two. That triple-intersection condition itself implies $T=0$ by taking an additivity defect.

Both criteria are necessary. Any polynomial representing the actual phase on disjoint pairs restricts, after the affine substitution $u=\mathbf1+\beta$, to

\[
\phi(\beta)=\frac{|\beta|}{8}\pmod2
\tag{12}
\]

by integrality of the section. The fourth finite difference of $\phi$ is $T$. Its third finite difference at zero is $C_3$. Hence

\[
\boxed{
\begin{aligned}
\text{a representative of degree at most three exists}
&\iff T=0,\\
\text{a representative of degree at most two exists}
&\iff |abc|\equiv0\pmod4\text{ for all }a,b,c\in D.
\end{aligned}}
\tag{13}
\]

These equivalences hold for every actual extension with the given code. A change of extension adds a bilinear phase and does not affect them. They do not evaluate the weighted disjoint-pair sum by a quadratic Gauss formula when the indicated condition fails.

## Scope and review

The condition $T=0$ is a sufficient code certificate, not a statement about all triply even codes. It is compatible with the [code-product certificate](code-product-parity.md): when $T=0$, the code $D^{(2)}$ is self-orthogonal and has dimension at most $r/2$. The strict inequality already gives six-divisibility by that earlier criterion. The present proof strengthens the divisor to twelve and also handles equality, where $(D^{(2)})^\perp=D^{(2)}$ is doubly even and the earlier certificate gives no conclusion.

The supported-algebra contradiction, the multiplicity-two classification, and the phase reparametrization were independently derived. An independent full review of the saved note passed, including the exact global column classes, the twelve-divisibility dichotomy for the given VOA, the support-zero exception, the every-member bilinear obstruction, and both phase-degree criteria. No finite sample is used to infer the arithmetic statements.
