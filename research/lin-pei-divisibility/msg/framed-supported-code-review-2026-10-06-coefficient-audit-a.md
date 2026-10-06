# Supported-code independent review

This is an independent review of [the supported-code reply](framed-supported-code-reply-2026-10-06-a.md), with the passed [fourfold-intersection result](../work/code-fourfold-parity.md), [code-product certificate](../work/code-product-parity.md), and [exact parity count](../work/framed-critical-parity-count.md) treated as established input. The verdict is **PASS**: equations (1)–(6), both numerical examples, and the stated restriction on their consequences are correct. No correction to the reviewed reply is required. This review does not establish cancellation of the exact count.

## Supported code

For the fixed nonzero support $\beta$ with multiplicity one, write $I=\operatorname{supp}\beta$, $t=|I|=8k$, and $\pi_I:D\to\mathbb F_2^I$ for restriction. Then $R=\pi_I(D)=\beta D$ has dimension $t/2$.

Triply evenness of $D$ implies that $|\beta a|$ is divisible by four for $a\in D$. Thus $R$ is doubly even, hence self-orthogonal, and its dimension makes it self-dual. The shortening identity gives

\[
C_I=(\pi_I D)^\perp=R^\perp=R,
\]

where supported words are identified with their restrictions to $I$. Also $\pi_I(\beta)=\mathbf1_I$.

If two columns of $R$ were equal, their pair word would lie in $R^\perp=R$, contradicting double evenness. Because restriction to $I$ preserves the coordinate evaluation functions on $D$, this also rules out equal global columns at two positions of $I$. A global equal-column class meeting $I$ is contained in $I$, since $\beta$ itself takes the value one throughout that class. Consequently every global class meeting $I$ is a singleton, as claimed.

The preliminary reduction of the unresolved parity problem to globally distinct columns is valid independently: a pair word at equal columns lies in $(D^{(2)})^\perp$ and has weight two, so the passed code-product certificate applies. Equivalently, every sector containing either position has even multiplicity, and the individual Ising trace gives even critical dimension. Neither argument discards the ordinary sector without justification.

## Stabilizer and decomposition

Define

\[
K_R=\{x\in\mathbb F_2^I:xR\subseteq R\}.
\]

The all-one word makes $K_R\subseteq R$, because $x=x\mathbf1_I$. For $x\in R$, self-duality gives

\[
\begin{aligned}
x\in\operatorname{rad}(\tau_R)
&\iff \langle xy,z\rangle=0
\quad\text{for every }y,z\in R\\
&\iff xy\in R^\perp=R
\quad\text{for every }y\in R\\
&\iff x\in K_R.
\end{aligned}
\]

This proves the radical identity without a dimension estimate or an assumption about a phase representative.

The stabilizer contains $\mathbf1_I$ and is closed under addition and coordinate multiplication: if $x,y\in K_R$, then $(xy)r=x(yr)\in R$. It is therefore a unital binary coordinate algebra. Declare two positions equivalent when every member of $K_R$ has equal values at those positions. For a fixed equivalence class, products of separating functions or their complements construct its indicator in $K_R$. Thus $K_R$ is exactly the algebra of functions constant on the resulting partition blocks.

Let those indicators be $e_1,\ldots,e_c$. They are independent and span $K_R$, and

\[
R=\bigoplus_{j=1}^c e_jR,
\qquad
e_jR=R\cap\mathbb F_2^{\operatorname{supp}e_j}.
\]

Each summand is doubly even. A word supported on its block and orthogonal to that summand is orthogonal to all of $R$, so self-duality puts it back in the same summand. Each summand is therefore Type II self-dual. Any further coordinate direct-sum decomposition would produce a new block indicator in $K_R$, contradicting the partition atom property. Conversely, every coordinate direct-sum decomposition supplies such stabilizer indicators. The decomposition is consequently canonical up to ordering, and its number of indecomposable components is exactly $\dim K_R=c$.

For completeness, the elementary length estimate used in the reply suffices. Every component contains its block's all-one word, so its positive length is divisible by four. Length four cannot support a doubly even self-dual code: the only nonzero doubly even word would be the all-one word, giving dimension at most one instead of two. Hence every component has length at least eight and $c\le t/8=k$. A classification of Type II codes is not needed.

## Radical dimension and cutoff

The restriction map $\pi_I:D\to R$ is surjective, and

\[
T_\beta(a,b,c)=\tau_R(\pi_Ia,\pi_Ib,\pi_Ic).
\]

Surjectivity in the last two arguments gives the exact preimage identity

\[
\operatorname{rad}(T_\beta)=\pi_I^{-1}(K_R).
\]

Writing $s=\dim D$, its dimension is $s-t/2+c$, so

\[
\operatorname{codim}_D\operatorname{rad}(T_\beta)
=t/2-c=4k-c\ge3k.
\]

Let $R_4=\operatorname{rad}(T)$ and $h=\dim(D/R_4)$. Alternation gives $\beta\in\operatorname{rad}(T_\beta)$; the defining property of $R_4$ gives $R_4\subseteq\operatorname{rad}(T_\beta)$. The passed fourfold result excludes $\beta\in R_4$ for this nonzero multiplicity-one support. Hence

\[
\dim(R_4+\langle\beta\rangle)=s-h+1
\le s-4k+c,
\]

which proves exactly

\[
3k\le4k-c\le h-1.
\]

Combining this with the original critical support bound $k\le2n$ is legitimate and gives the stated cutoff. It is applied only to nonzero supports; it imposes no restriction on the support-zero term. The two examples also follow: $h\le6$ permits no positive $k$ other than one, while $h=7$ and $k=2$ force $c=2$. Two nonempty components of total length sixteen, each of length at least eight, both have length eight.

## Overlap criterion

Take any $\delta\in D$ and put $J=\operatorname{supp}\delta$. The overlap indicator is $x=\pi_I\delta=\beta\delta\in R$. For $a,b\in D$,

\[
T(\beta,\delta,a,b)
=\tau_R(x,\pi_Ia,\pi_Ib).
\]

Again using surjectivity, the double contraction vanishes exactly when $x\in\operatorname{rad}(\tau_R)=K_R$. Elements of $K_R$ are precisely the indicators of unions of its partition atoms. This proves equation (6) for every $\delta\in D$; multiplicity one for $\delta$ is not needed for this direction or its converse.

If $\delta$ also has multiplicity one, the same reasoning applies with $I$ and $J$ exchanged. The resulting compatibility can be stated precisely. Under zero double contraction,

\[
C_{I\cap J}
=\bigoplus_{\operatorname{supp}R_j\subseteq I\cap J}R_j.
\]

If $C_J=\delta D$ is also Type II self-dual, it gives the same shortening as the sum of its components contained in the overlap. Uniqueness of the coordinate decomposition identifies the common components on that overlap.

The distinction from the global support code is essential and is correctly retained. Since $\beta\delta\in C_I$ and its support lies in $J$, it belongs to $C_I\cap C_J$ even when $\delta$ does not have multiplicity one. This does not imply membership in $D$, and no such implication is needed above. Nor does a decomposition of the shortened code imply that the whole code $D$ splits across the same blocks. A separate independent spot-check of the overlap argument reached the same conclusion and found no hidden hypothesis.

## Code example

The distinction between the overlap shortening and $D$ already occurs for a triply even code of length forty-eight containing the all-one word. Let $H$ be the length-eight code of affine functions on $\mathbb F_2^3$, evaluated at its eight points. It has dimension four and weights zero, four, and eight, so it is Type II self-dual. It is indecomposable by the minimum component length proved above.

Use six length-eight blocks and set

\[
\begin{aligned}
D_0&=\{(a,b,c;a,b,c):a,b,c\in H\},\\
\beta&=(\mathbf1,\mathbf1,0;0,0,0),\\
\delta&=(\mathbf1,0,\mathbf1;0,0,0),\\
D&=D_0+\langle\beta,\delta\rangle.
\end{aligned}
\]

The code $D_0$ is triply even. Every nonzero member of $\langle\beta,\delta\rangle$ has weight sixteen, and its intersection with a member of $D_0$ has weight divisible by four. The weight-addition identity therefore proves that $D$ is triply even. It contains the global all-one word from $D_0$.

Both supported restrictions $\beta D$ and $\delta D$ are $H\oplus H$, so both supports have multiplicity one. Their overlap is the first length-eight block. It is a whole component for both restrictions, so $T(\beta,\delta,-,-)=0$.

Nevertheless,

\[
\beta\delta=(\mathbf1,0,0;0,0,0)\notin D.
\]

Indeed, zero entries in the last three blocks force the $D_0$ contribution to be zero. The remaining first-three block patterns in $\langle\beta,\delta\rangle$ have even block weight and do not include $(1,0,0)$. Since the global all-one word belongs to $D$, this also prevents a direct-sum decomposition of $D$ separating the overlap block from all other coordinates. This example concerns the binary-code implication only; it supplies no claim about an actual phase or a value of the critical parity count.

## Exact-count boundary

The structural cutoff removes only nonzero support sectors already incapable of having multiplicity one. For every surviving support, the actual outside coset and its phase equations remain unchanged, as do the weight bound and binary digit condition in the passed exact parity count. The support-zero coset remains $C$. Thus the review confirms a supported-code decomposition and a necessary support bound, with no unproved involution, phase replacement, or parity cancellation inserted into the argument.
