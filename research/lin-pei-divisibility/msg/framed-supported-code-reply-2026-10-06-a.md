# Supported-code structure

This reply addresses the supported-code task in [the resumption message](framed-arithmetic-start-2026-10-06.md). The passed character-count and Clifford calculations are reused. No canonical file or completed theorem has been changed. The [independent full review](framed-supported-code-review-2026-10-06-coefficient-audit-a.md) passed; it also gives a concrete overlap example confirming the stated boundary. The structural calculation does not yet prove cancellation of the remaining count.

## Existing reduction

The unresolved parity problem can be restricted to support codes with distinct coordinate columns. If two columns of $D$ are equal, their weight-two pair word lies in $(D^{(2)})^\perp$: every coordinate product also takes equal values at those positions. The passed [code-product certificate](../work/code-product-parity.md) already gives six-divisibility. Equivalently, a multiplicity-one support cannot meet that equal-column class, and the individual Ising trace at either coordinate gives the same parity conclusion.

For a nonzero multiplicity-one support $\beta$, put $I=\operatorname{supp}\beta$, $t=|I|=8k$, and

\[
R=\beta D=C_I\subseteq\mathbb F_2^I.
\]

Thus $R$ is a Type II self-dual code of dimension $t/2$. Its coordinate columns are distinct: equal columns would put a weight-two word in $R^\perp=R$. Since $\beta\in D$, a global equal-column class meeting $I$ lies wholly in $I$, so all such global classes have size one. The support-zero term in the critical count is unaffected and remains present.

## Contracted tensor

Let

\[
T(a,b,c,d)=|abcd|\pmod2,
\qquad
\tau_R(x,y,z)=|xyz|\pmod2.
\]

The contraction $T_\beta=T(\beta,-,-,-)$ is the pullback of $\tau_R$ along the surjection $D\to R$, $a\mapsto\beta a$.

There is a concrete description of its radical. Define the coordinatewise stabilizer

\[
K_R=\{x\in\mathbb F_2^I:xR\subseteq R\}.
\]

Because $\mathbf1_I\in R$, this stabilizer is contained in $R$. Self-duality then gives

\[
\boxed{K_R=\operatorname{rad}(\tau_R).}
\tag{1}
\]

Indeed, for $x\in R$, the equation $\tau_R(x,y,z)=0$ for all $y,z\in R$ is equivalent to $xy\in R^\perp=R$ for every $y\in R$.

The stabilizer is a unital coordinate algebra, closed under addition and coordinatewise multiplication. Its partition atoms give the canonical decomposition of $R$ into indecomposable codes on disjoint coordinate blocks:

\[
R=R_1\oplus\cdots\oplus R_c.
\tag{2}
\]

Each $R_j$ is Type II self-dual. To see self-duality directly, a word supported on its block and orthogonal to $R_j$ is orthogonal to every other summand, hence belongs to $R^\perp=R$ and therefore to $R_j$. Any further coordinate decomposition of an $R_j$ would supply another stabilizer idempotent, contradicting the atom partition. Conversely each atom indicator lies in $K_R$, so $\dim K_R=c$.

Every nonempty Type II self-dual component has length at least eight. Its all-one word forces its length to be divisible by four; length four is impossible because there is only one nonzero word of weight divisible by four, whereas a self-dual length-four code has dimension two. Hence $c\le t/8=k$.

Writing $s=\dim D$, the pullback radical and its codimension are consequently

\[
\dim\operatorname{rad}(T_\beta)=s-t/2+c,
\qquad
\boxed{\operatorname{codim}_D\operatorname{rad}(T_\beta)=4k-c\ge3k.}
\tag{3}
\]

This identifies the radical with actual supported-code decomposition, not with a chosen phase representative.

## Additional support cutoff

Put $R_4=\operatorname{rad}(T)$ and $h=\dim(D/R_4)$. The passed fourfold theorem says that a nonzero multiplicity-one support cannot belong to $R_4$. Moreover

\[
R_4+\langle\beta\rangle\subseteq\operatorname{rad}(T_\beta).
\]

Combining this inclusion with (3) yields the exact necessary bound

\[
\boxed{3k\le4k-c\le h-1.}
\tag{4}
\]

Thus the nonzero supports in the parity count can additionally be restricted to

\[
k\le\min\left\{2n,\left\lfloor\frac{h-1}{3}\right\rfloor\right\}.
\tag{5}
\]

For example, $h\le6$ allows only weight-eight multiplicity-one supports. If $h=7$ and a weight-sixteen support occurs, (4) forces $c=2$, so its supported Type II code splits into two length-eight components. These are structural cutoffs only; the actual outside cosets and the support-zero count still have to be retained.

## Overlap criterion

For another support $\delta\in D$, with $J=\operatorname{supp}\delta$, equation (1) also gives

\[
\boxed{T(\beta,\delta,-,-)=0
\quad\Longleftrightarrow\quad
I\cap J\text{ is a union of the coordinate blocks in (2)}.}
\tag{6}
\]

Here the word $\beta\delta\in R$ is exactly the indicator of $I\cap J$. Membership in $K_R$ means that this indicator selects whole stabilizer atoms. If $\delta$ is also multiplicity one, the same statement holds for the indecomposable components of $\delta D=C_J$. Thus zero double contraction forces a genuine compatible decomposition on the overlap.

Equation (6) does not imply that $\beta\delta\in D$, nor that the global support code splits. The overlap indicator belongs to $C_I\cap C_J$, but replacing that fact by membership in $D$ would discard the outside gluing. No such replacement is used here.

## Remaining interaction

The structural result does not identify an involution on the counted outside words. The other active reader is studying the double-contraction quotient on a nontrivial overlap and the exact fusion correction, with all outside cosets retained. The useful completed reduction at this stage is (3)–(6); any cancellation claim still requires the actual phase and the support-zero term.
