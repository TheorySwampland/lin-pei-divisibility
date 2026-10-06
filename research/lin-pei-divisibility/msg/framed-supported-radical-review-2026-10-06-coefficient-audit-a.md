# Supported radical saved-file review

Final verdict: **PASS**, for SHA-256 `5aa6d5ff183e5e3beb3a3fb28ff4dee6c4b0303841a751d1570e71540a4a1642`. The sole required clarification in the overlap paragraph has been applied and read back. The complete proof of the new six-divisibility theorem for $h\le7$ passes. Every displayed equation (1)–(13), including the Gauss sum, exact radical codimension, maximality step, and final Ising-trace contradiction, is correct in its stated hypotheses.

The initial reviewed file was [the canonical supported radical note](../work/code-supported-radical.md), SHA-256 `34b8b0a570907d308ca316d333c3087d33d0366d6910ca533dc1490b66e78688`, supplied in [the full-file audit request](framed-supported-radical-audit-request-2026-10-06-u16.md). Lacia read that entire saved version and verified its hash, then read the complete revised versions recorded below. The passed proper-supercode anchor and the already passed multiplicity-one Hamming theorem are used in their recorded scopes; the pending generalization of Hamming reduction is unnecessary.

## Resolved repair

In the initial version, the sentence immediately after (9), beginning “If $\delta$ also has multiplicity one”, asserted agreement of the component decompositions on the overlap without repeating the necessary zero-double-contraction hypothesis. The accepted repair now reads:

> If $\delta$ also has multiplicity one and $T(\beta,\delta,-,-)=0$, the two supported self-dual codes have the same indecomposable components on this overlap: both descriptions give the shortening $C_{I\cap J}$.

This condition is mathematically necessary, not an additional restriction on the intended result. Equation (9) and the earlier structural reply establish exactly this conditional statement.

For an elementary check, index sixteen coordinates by $\mathbb F_2^4$ and let $D_{16}$ be the code of affine functions on them. Its weights are zero, eight, and sixteen. Extend it to a triply even length-forty-eight code containing the all-one word by

\[
D=D_{16}\oplus\langle\mathbf1_{32}\rangle.
\]

Let $\beta=x_1$ and $\delta=x_2$ on the first sixteen positions, with zero on the remaining positions. Both restrictions are the length-eight affine-function code and hence have multiplicity one. Their overlap has four coordinates, so it is not a union of the unique length-eight component of either supported code. Moreover,

\[
T(\beta,\delta,x_3,x_4)=1.
\]

Thus multiplicity one for both words alone does not give the asserted component agreement. The explicit zero-double-contraction condition repairs the paragraph completely. No VOA realization claim is needed for this check of the binary implication.

## Supported algebra

For arbitrary nonzero $\beta\in D$, the weight-addition identity gives $4\mid|\beta a|$ for every $a\in D$. Thus $\beta D$ is doubly even and self-orthogonal. When $\mu_\beta=0$, its dimension is $|I|/2$, so it is self-dual, and shortening–puncturing duality gives precisely (4). The all-one word on $I$ is the restriction of $\beta$ itself.

The distinct-column claim follows because a repeated pair of coordinate functionals gives a weight-two word in $R^\perp=R$. A global equal-column class meeting $I$ is contained in $I$ because $\beta\in D$ is constant on that class. This proves the assertion about global singleton classes and the preliminary equal-column parity reduction. That reduction uses the coordinate trace and does not assume evenness of the ordinary sector.

For the coordinate stabilizer, the all-one word first gives $K_R\subseteq R$. Then

\[
\tau_R(x,R,R)=0
\iff xR\subseteq R^\perp=R,
\]

so (5) identifies the radical exactly. Closure of $K_R$ under coordinate multiplication follows from $(xy)r=x(yr)$; addition and the unit are immediate. The separating-function construction gives each partition-atom indicator. These indicators span $K_R$ and project $R$ onto the direct summands in (6).

Each summand inherits double evenness and is self-dual by extending a block-supported orthogonal word by zero. Any further coordinate decomposition supplies a finer stabilizer idempotent, and conversely every coordinate decomposition supplies such indicators. This proves indecomposability and the canonical nature of the partition, with $\dim K_R=c$.

## Component length

The saved Gauss-sum calculation is valid over the complex numbers. The key identity follows from

\[
|x+a|=|x|+|a|-2|x\cap a|,
\qquad 4\mid|a|.
\]

For each fixed $a\in A$, translation by $a$ preserves the sum over all binary words, so averaging its equivalent character-twisted expression over $A$ is legitimate. Character orthogonality retains exactly $A^\perp$. Self-duality and double evenness then give

\[
(1+\mathrm i)^m
=\sum_{x\in A^\perp}\mathrm i^{|x|}
=|A|=2^{m/2}.
\]

Comparing arguments yields $e^{\pi\mathrm i m/4}=1$, hence $8\mid m$. Nonempty components consequently have length at least eight. This proof supplies the full length divisibility needed to adjoin a component indicator, rather than merely the weaker lower bound on its length.

## Radical and overlap

The restriction map $D\to R$ is surjective. Surjectivity in the other two slots shows that the pullback radical is exactly $\pi_I^{-1}(K_R)$, giving both equalities in (7). Its codimension is $4k-c\ge3k>0$. Therefore $T_\beta\ne0$ and $\beta\notin R_4$ directly, with no circular use of the desired cutoff.

Triply evenness implies even triple intersections, so the symmetric fourfold tensor is alternating. Hence both $R_4$ and $\beta$ lie in the radical of the contraction, while $\beta\notin R_4$. The dimension comparison proves the upper bound $4k-c\le h-1$. Together these prove (2). Equation (8) and the two examples are correct and concern only nonzero multiplicity-one supports.

For (9), $\beta\delta$ is the overlap indicator in $R$, and surjectivity gives

\[
T(\beta,\delta,-,-)=0
\iff\beta\delta\in\operatorname{rad}(\tau_R)=K_R.
\]

This is exactly the union-of-components condition. Under that condition, if $\delta$ also has multiplicity one, both decompositions restrict to the same Type II shortening on the overlap. This is the point requiring the explicit hypothesis in the repair above. Membership of $\beta\delta$ in $C_I\cap C_J$ is valid even without zero contraction; it does not imply membership in $D$.

## Maximality

For a component indicator $\alpha_j$, the preceding length proof gives $8\mid|\alpha_j|$. For every $d\in D$, its component restriction belongs to $R_j$ and has weight divisible by four. Thus every word of $D+\langle\alpha_j\rangle$ has weight divisible by eight. Maximality of $D$ then proves (10).

Surjectivity of restriction $D\to R$ followed by projection onto the component proves $\alpha_jD=R_j$. Self-duality gives the dimension equality in (11), so this component indicator is a genuine multiplicity-one support of $D$. The proof establishes precisely the missing global membership; it never substitutes shortening membership for support-code membership. It does not imply that arbitrary octads in $D$ have multiplicity one.

## Actual frame and arithmetic

A multiplicity-one component of length eight satisfies the already passed Hamming theorem. That theorem changes the frame inside the same given VOA and, with its coordinate ordering, supplies $D'\subsetneq D$. The old code is consequently a proper triply even supercode of the new support code. Applying the proper-supercode anchor to this actual new frame proves six-divisibility for the original VOA. No abstract hyperplane is asserted to be a frame, and no frame invariance of maximality or of $h$ is needed.

Suppose now that the original critical dimension is odd. The anchor first excludes nonmaximal $D$. For maximal $D$, (10)–(11) and the actual Hamming consequence exclude every length-eight component of every nonzero multiplicity-one support. Each component therefore has length at least sixteen, giving $c\le k/2$ and $k\ge2$. Combining this with (2) gives

\[
\frac{7k}{2}\le4k-c\le h-1,
\]

which is (12). Under $h\le7$, it implies $7k\le12$, contradicting $k\ge2$. There are consequently no nonzero multiplicity-one supports under the odd-parity hypothesis, in this original frame.

Every nonzero support sector then has constituent multiplicity at least two, so every summand in each $a_i$ is even. Equation (13) compares the full critical dimension, including the ordinary sector, with $3a_i$. It forces evenness and contradicts the hypothesis. The same congruence yields the factor of three, proving (3). This handles the support-zero contribution through an actual trace rather than deleting it from a character or a count.

## Scope

The result requires the tensor quotient bound for only one frame and does not replace it with a bound on $\dim D$. All phase choices and outside labels remain those of the actual VOA. The upper boundary is stated correctly: $h=8$ already allows $k=2,c=1$, and the argument supplies no extra factor of two for odd $n$. The six-divisibility proof is independent of the overlap-paragraph repair; the repair resolves the only issue identified in the initial full-file audit.

No canonical file was edited by this reviewer, no computation was used to infer the theorem, and no new descendant was started.

## First readback

The complete file was read again at SHA-256 `e02ff197082d94631e22eca9f296ba3447c001a52a8bfa56856073d9412c8632`. The sentence after (12) now expressly assumes maximality and absence of multiplicity-one octads, and identifies odd critical dimension as a sufficient source of those hypotheses. This precision is correct. The overlap sentence after (9) is unchanged, so the single required repair above remains outstanding for this hash.

## Final readback

The complete file was read once more at SHA-256 `5aa6d5ff183e5e3beb3a3fb28ff4dee6c4b0303841a751d1570e71540a4a1642`. The sentence after (9) explicitly includes $T(\beta,\delta,-,-)=0$, and the precise hypotheses after (12) are retained. Both changes are correct. The full saved mathematical content, including the theorem $h\le7\Rightarrow6\mid\dim V_n$ for the given actual VOA, now receives an unqualified **PASS**.
