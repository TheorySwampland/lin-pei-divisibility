# Supported-code radical and critical parity

The coordinate decomposition of a multiplicity-one support determines the radical of its contracted fourfold tensor. This gives a support cutoff in terms of the tensor rank. Combining that cutoff with the [proper-supercode anchor](code-nonmaximal-parity.md) and the actual [Hamming frame reduction](framed-hamming-reduction.md) proves six-divisibility whenever the tensor has radical quotient dimension at most seven.

The initial structural derivation and its independent review are recorded in [the supported-code reply](../msg/framed-supported-code-reply-2026-10-06-a.md) and [its audit](../msg/framed-supported-code-review-2026-10-06-coefficient-audit-a.md). The combined saved note passed the [independent full-file review](../msg/framed-supported-radical-review-2026-10-06-coefficient-audit-a.md) and [supervising review](../msg/framed-structural-saved-supervisor-review-2026-10-06.md) on 2026-10-06.

## Result

Let $V$ be an actual strongly rational holomorphic framed VOA of central charge $24n$, with frame length $N=48n$ and structure codes $C=D^\perp$. Coordinate products are written by juxtaposition. Define

\[
T(a,b,c,d)=|abcd|\pmod2,
\qquad
R_4=\operatorname{rad}(T),
\qquad
h=\dim(D/R_4).
\tag{1}
\]

For a nonzero support $\beta\in D$, put $I=\operatorname{supp}\beta$, $|I|=8k$, and

\[
\mu_\beta=|I|/2-\dim(\beta D).
\]

Here $\beta D$ is identified with the restriction of $D$ to $I$, and $C_I$ denotes the shortening of $C$ to $I$. The passed [sector multiplicity formula](framed-arithmetic.md#sector-multiplicity) gives multiplicity $2^{\mu_\beta}$ for every actual Ising constituent of $V^\beta$.

If $\mu_\beta=0$, then $R=\beta D=C_I$ is Type II self-dual. Write its canonical coordinate decomposition into indecomposable components as

\[
R=R_1\oplus\cdots\oplus R_c.
\]

For $T_\beta=T(\beta,-,-,-)$, the exact radical formula and its consequence are

\[
\boxed{
\operatorname{codim}_D\operatorname{rad}(T_\beta)=4k-c,
\qquad
3k\le4k-c\le h-1.}
\tag{2}
\]

These are structural statements about each nonzero multiplicity-one support. The separate arithmetic conclusion, using the additional VOA theorems above, is

\[
\boxed{h\le7\quad\Longrightarrow\quad6\mid\dim V_n.}
\tag{3}
\]

The condition need hold for only one frame of the given $V$. It concerns $h$, not the full dimension of $D$. Equation (3) proves the Lin–Pei target for these VOAs when $n$ is even. It supplies no additional factor of two at odd $n$.

## Supported self-duality

Triply evenness gives

\[
2|\beta a|=|\beta|+|a|-|\beta+a|\in8\mathbb Z
\qquad(a\in D).
\]

Thus $\beta D$ is doubly even and hence self-orthogonal. When $\mu_\beta=0$, it has dimension $|I|/2$, so it is self-dual. Shortening–puncturing duality then gives

\[
C_I=(D|_I)^\perp=\beta D=R.
\tag{4}
\]

In particular $\mathbf1_I\in R$. The coordinate columns of $R$ are distinct: equal columns would put a weight-two pair word in $R^\perp=R$, contradicting double evenness. A global equal-column class of $D$ meeting $I$ lies wholly in $I$, since $\beta$ is constant on that class. Therefore every global class meeting a multiplicity-one support is a singleton.

If two global columns coincide anywhere, all sectors containing either position have even multiplicity. The individual Ising trace then already forces even critical dimension. Equivalently, the corresponding pair word is a weight-two certificate for the passed [code-product criterion](code-product-parity.md). This preliminary reduction does not remove the support-zero character from the count.

## Coordinate stabilizer

On $R$, set

\[
\tau_R(x,y,z)=|xyz|\pmod2,
\qquad
K_R=\{x\in\mathbb F_2^I:xR\subseteq R\}.
\]

The all-one word gives $K_R\subseteq R$. For $x\in R$, self-duality proves

\[
\begin{aligned}
x\in\operatorname{rad}(\tau_R)
&\iff \langle xy,z\rangle=0\quad(y,z\in R)\\
&\iff xy\in R\quad(y\in R)\\
&\iff x\in K_R.
\end{aligned}
\tag{5}
\]

The stabilizer is a unital algebra under addition and coordinate multiplication. Declare two positions equivalent when every member of $K_R$ has equal values at those positions. Products of separating members of $K_R$, or their complements, construct the indicator of every equivalence class. Hence $K_R$ is exactly the algebra of functions constant on those classes.

Let the class indicators be $e_1,\ldots,e_c$. They form a basis of $K_R$ and give

\[
R=\bigoplus_{j=1}^c e_jR
=\bigoplus_{j=1}^c R_j.
\tag{6}
\]

Each summand is Type II self-dual on its coordinate block. Indeed, a word on that block orthogonal to $R_j$ is orthogonal to all of $R$, so self-duality places it back in $R_j$. A further coordinate decomposition of $R_j$ would supply another stabilizer idempotent, contradicting the class construction. Conversely every coordinate decomposition gives stabilizer indicators. Thus (6) is the canonical indecomposable decomposition, up to ordering, and

\[
\dim K_R=c.
\]

## Component length

Every nonempty Type II self-dual binary code has length a positive multiple of eight. An elementary Gauss-sum proof records the exact divisibility needed below.

Let $A\subseteq\mathbb F_2^m$ be such a code and let $\mathrm i^2=-1$. For $a\in A$,

\[
\mathrm i^{|x+a|}=\mathrm i^{|x|}(-1)^{\langle x,a\rangle},
\]

because $|a|$ is divisible by four. Translation invariance and character orthogonality give

\[
\begin{aligned}
(1+\mathrm i)^m
&=\sum_x\mathrm i^{|x|}\\
&=\frac1{|A|}\sum_{a\in A}\sum_x
\mathrm i^{|x|}(-1)^{\langle x,a\rangle}\\
&=\sum_{x\in A^\perp}\mathrm i^{|x|}
=|A|=2^{m/2}.
\end{aligned}
\]

Since $(1+\mathrm i)^m=2^{m/2}e^{\pi\mathrm i m/4}$, this forces $8\mid m$. Consequently every component in (6) has length at least eight and $c\le k$. No classification beyond the uniqueness of the length-eight Type II code, when the Hamming theorem is applied, is required.

## Radical and cutoff

The map $\pi_I:D\to R$, $a\mapsto\beta a$, is surjective, and $T_\beta$ is the pullback of $\tau_R$. Equation (5) therefore gives

\[
\operatorname{rad}(T_\beta)=\pi_I^{-1}(K_R),
\qquad
\dim\operatorname{rad}(T_\beta)=\dim D-4k+c.
\tag{7}
\]

This proves the exact codimension in (2). It is positive because $k\ge1$ and $c\le k$, so $T_\beta\ne0$ and $\beta\notin R_4$.

Triply evenness also makes every triple intersection even. Hence $T$ is alternating, and

\[
R_4+\langle\beta\rangle\subseteq\operatorname{rad}(T_\beta).
\]

The space on the left has dimension $\dim D-h+1$. Comparing with (7) proves

\[
3k\le4k-c\le h-1,
\]

as claimed. This derives the exclusion of $\beta\in R_4$ directly from the supported decomposition.

In the [exact critical-parity count](framed-critical-parity-count.md), only $k\le2n$ can contribute. Its nonzero supports can therefore be restricted further to

\[
k\le\min\left\{2n,\left\lfloor\frac{h-1}{3}\right\rfloor\right\}.
\tag{8}
\]

For example, $h\le6$ permits only weight-eight multiplicity-one supports. If $h=7$ and such a support has weight sixteen, (2) forces $c=2$, so its supported code has two length-eight components. These observations alone are support restrictions; they do not assert cancellation of any surviving outside words.

## Overlap criterion

For $\delta\in D$, put $J=\operatorname{supp}\delta$. The word $\beta\delta\in R$ is the indicator of $I\cap J$. Surjectivity of $\pi_I$ and (5) give

\[
\boxed{T(\beta,\delta,-,-)=0
\quad\Longleftrightarrow\quad
I\cap J\text{ is a union of the component blocks in (6)}.}
\tag{9}
\]

If $\delta$ also has multiplicity one and $T(\beta,\delta,-,-)=0$, the two supported self-dual codes have the same indecomposable components on this overlap: both descriptions give the shortening $C_{I\cap J}$.

Without a further hypothesis, this concerns the coordinate shortening only. The overlap indicator belongs to $C_I\cap C_J$, but need not belong to $D$, and (9) does not split the global support code. The [independent structural audit](../msg/framed-supported-code-review-2026-10-06-coefficient-audit-a.md#code-example) gives a triply even code demonstrating that distinction.

## Maximal support code

Assume now that $D$ is maximal among triply even codes of the same length. For a component $R_j$ in (6), extend its indicator to a length-$N$ word $\alpha_j$ supported on its coordinate block $I_j$.

The component-length result gives $|\alpha_j|\in8\mathbb Z$. For every $d\in D$, its restriction to $I_j$ belongs to $R_j$ and has weight divisible by four. Therefore

\[
|d+\alpha_j|
=|d|+|\alpha_j|-2|\alpha_jd|
\in8\mathbb Z.
\]

Thus $D+\langle\alpha_j\rangle$ is triply even. Maximality forces

\[
\alpha_j\in D.
\tag{10}
\]

Moreover $\alpha_jD=R_j$: restriction of $D$ to $I$ surjects onto $R$, and projection onto this component surjects onto $R_j$. Since $R_j$ is self-dual on $I_j$, the new support has

\[
\mu_{\alpha_j}=|I_j|/2-\dim R_j=0.
\tag{11}
\]

This is the precise additional hypothesis under which the component indicators become global support words. It does not claim that every octad in $D$ has multiplicity one.

## Hamming consequence

Suppose any frame of the given $V$ has a multiplicity-one octad $\alpha$. The actual [Hamming frame reduction](framed-hamming-reduction.md) gives another frame of the same VOA, with support code

\[
D'=D\cap\delta^\perp\subsetneq D
\]

after its specified coordinate ordering. The old $D$ is a proper triply even supercode of this new $D'$. The [proper-supercode anchor](code-nonmaximal-parity.md) applies to the given $V$ in its new frame and gives $6\mid\dim V_n$.

This uses the actual changed frame supplied by the Hamming theorem. It does not assert that an arbitrary abstract hyperplane gives a frame, or that maximality is preserved under the change. Only the multiplicity-one case of Hamming reduction is needed here.

Consequently, if the critical dimension is odd and the original $D$ is maximal, no component of any multiplicity-one support can have length eight: (10)–(11) would produce such an octad and settle parity. Every component must then have length at least sixteen. Thus $c\le k/2$, and (2) improves in this remaining case to

\[
\boxed{7k\le2(h-1).}
\tag{12}
\]

The inequality (12) assumes that $D$ is maximal and has no multiplicity-one octad; in particular, these conditions hold if the critical dimension is odd. The unconditional structural inequality remains (2).

## Critical consequence

Assume $h\le7$ for the given frame and suppose, for a contradiction, that $d=\dim V_n$ is odd. If $D$ is nonmaximal, the proper-supercode anchor immediately contradicts this. We may therefore assume $D$ is maximal.

For every nonzero multiplicity-one support, the preceding argument forces all components to have length at least sixteen. In particular $k\ge2$, whereas (12) gives

\[
7k\le2(h-1)\le12,
\]

which is impossible. Hence there is no nonzero multiplicity-one support in this original frame. All nonzero sectors have even constituent multiplicity and therefore even coefficients throughout their graded characters.

For any frame coordinate $i$, set

\[
a_i=\sum_{\substack{\beta\in D\\\beta_i=1}}\dim(V^\beta)_n.
\]

Every term is from a nonzero support sector, so $a_i$ is even. The passed [individual Ising trace](framed-arithmetic.md#ising-trace) gives

\[
d\equiv3a_i\pmod{24}.
\tag{13}
\]

Thus $d$ is even, a contradiction. The same trace already gives $3\mid d$, proving (3).

The ordinary sector is not omitted: its contribution is part of $d$ in (13). The trace controls it using the evenness of the nonzero support sectors. No involution on the exact counted words, replacement of an actual outside coset, or choice of a different phase representative is required.

## Boundary and review

The radical formula, component decomposition, and overlap criterion apply to every nonzero multiplicity-one support, regardless of whether its ground weight can reach the critical grade. The maximality argument is a separate global-code step. The six-divisibility conclusion combines those code statements with the already proved actual Hamming theorem and proper-supercode anchor.

For $h\ge8$, the inequalities allow a multiplicity-one weight-sixteen support with one indecomposable Type II component. This note neither settles such cases nor supplies the additional power of two needed at odd $n$. It also does not infer membership of a shortening word in $D$ without the maximality argument above.

The full saved-file review passed the component-length proof, exact radical formula, maximality step, and final contradiction. It required the zero-double-contraction hypothesis to be stated explicitly in the overlap paragraph. The supervising review also passed and requested an exact hypothesis sentence after (12). Both clarifications were applied and the complete corrected file was reread independently. Final review status: **PASS**. No computation is needed for this result.
