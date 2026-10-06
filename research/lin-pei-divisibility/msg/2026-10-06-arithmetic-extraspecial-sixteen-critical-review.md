# Sixteen-dimensional critical arithmetic review

The full [entry](../ENTRY.md) and [arithmetic assignment](root-extraspecial-sixteen-arithmetic-task-2026-10-06.md) govern this independent review. The Markdown style skill is applied. Lacia read the complete [actual critical-character derivation](geometry-extraspecial-sixteen-critical-character-2026-10-06.md), initially equations (1)–(18), and checked the final exact total (19) and strengthened equation (3). The [untwisted derivation](duality-extraspecial-sixteen-untwisted-character-2026-10-06.md) was read in full. The explicit actual-intertwiner and self-insertion paragraphs in the [physical extension proof](fusion-extraspecial-sixteen-anomaly-and-extension-2026-10-06.md#actual-magnetic-extension) were also read. Verdict: **PASS** for the nineteen-equation character calculation and the conclusion for every actual coherent extension at \(n=6\).

The result is stronger than parity invariance:

\[
\boxed{\dim(W_c)_6
=2142418604476683264+14928N_+(c),
\quad 0\le N_+(c)\le120,\quad
48\mid\dim(W_c)_6.}
\tag{1}
\]

No value of the actual ground character or realizability of an arbitrary collection of signs is assumed.

## Actual phase and Fock space

The positive quarter-angle chart has exactly two ground charges, \(\pm(1/4)^{144}\), at weight \(9/2\). Each ground line has dimension one. The second charge belongs to the spinor branch because \((1/2)^{144}+(1/4)^{144}\) differs from \(-(1/4)^{144}\) by \((1)^{144}\in D_{144}\).

For anisotropic \(v\), the subgroup \(H=v^\perp\) has order \(128\). Its actual insertions preserve the current of the complex structure defined by the lift of \(v\), and preserve both ground lines. Insertions outside \(H\) reverse that current and exchange the lines. The actual coherent centralizer action is an ordinary linear representation of the abelian group \(A\). Consequently the two ground-line characters on \(H\) agree. Denote this actual character by \(\lambda_v\); the independently established self-insertion normalization gives

\[
\lambda_v(v)=e^{2\pi i(9/2)}=-1.
\tag{2}
\]

This is sufficient phase information. In particular the calculation never identifies \(\lambda_v\) with an unevaluated Spin phase.

In one branch, the creation energies through excess \(3/2\) are \(1/4,3/4,5/4\), with representations \(S,S^*,S\), where \(\dim S=144\). Their four possible occupation patterns give exactly

\[
\mathcal F=\Lambda^6S
\oplus(\Lambda^3S\otimes S^*)
\oplus\Lambda^2S^*
\oplus(S\otimes S).
\tag{3}
\]

All terms have even creation number; the two modes in the final tensor product have different energies. Bosonization identifies the even Fock branch with the actual shifted irreducible module for \(V_{D_{144}}\). Second quantization implements the correct automorphism on its generating bilinear currents, so Schur's lemma identifies the actual insertion up to the scalar (2). Even creation parity kills the central Pauli element and makes the excitation representation descend to \(H\). These points justify the representation calculation on the actual module.

The two branches have current charges in \([30,42]\) and \([-42,-30]\) at weight six. An insertion outside \(H\) reverses those charges and has zero trace. This conclusion is independent of its scalar normalization. No modular \(S\)-transformation or equality of expansions at different cusps is used.

## Exact projection

For \(w\in H\setminus\{0,v\}\), both its real Pauli trace and the real trace of its product with the lift of \(v\) vanish. Hence its complex trace on \(S\) is zero. Its eigenvalues are equally many \(1,-1\) or equally many \(i,-i\), according to \(q(w)=0\) or \(1\). Thus

\[
\det(1+uw|_S)=(1-(-1)^{q(w)}u^2)^{72}.
\tag{4}
\]

Applying (4) to (3) gives

\[
\begin{aligned}
D&=\dim\mathcal F
=\binom{144}{6}+144\binom{144}{3}+\binom{144}{2}+144^2
=11213572800,\\
M&=\binom{72}{3}+72=59712,\\
\operatorname{Tr}_{\mathcal F}(w)&=-(-1)^{q(w)}M.
\end{aligned}
\tag{5}
\]

The dual branch has the same real trace. The full inserted trace is therefore the displayed three-case formula in the candidate: \(2D\) at \(0,v\), \(-2M(-1)^{q(w)}\lambda_v(w)\) at the other labels of \(H\), and zero outside \(H\). At \(v\), the value follows from the actual equality \(T_v(v)=e^{2\pi iL_0}\) on weight six.

For every selected magnetic character \(\chi\), alternation gives \(\chi(v)=1\). Write \(\lambda_v\chi^{-1}=(-1)^\ell\) on \(H\). Then \(\ell\) is linear and \(\ell(v)=1\). The function \(q+\ell\) vanishes on the radical \(\langle v\rangle\) of \(B|_H\), and descends to a nonsingular quadratic form on the six-dimensional quotient. Its Gauss sum \(g\) satisfies

\[
g^2
=\sum_{z}(-1)^{Q(z)}\sum_x(-1)^{B(x,z)}
=64.
\]

Therefore the sum on \(H\) is \(2g=\pm16\). The terms at \(0,v\) are both one. Retaining the entire \(1/256\) projection denominator gives

\[
d_v(\chi)
=\frac{4D-2M(\pm16-2)}{256}
=\frac{D+M}{64}\mp\frac M8
=175213008\mp7464.
\tag{6}
\]

These are precisely \(24\cdot7300231\) and \(24\cdot7300853\), both odd multiples of twenty-four. For a relative alternating bicharacter, replacing \(\chi\) by \(\chi b_c(v,-)\) adds a linear function vanishing on \(v\) to \(\ell\). The descended form remains nonsingular and its Gauss sum remains one of the same two signs. This proves the conclusion for all coherent choices while retaining their actual phase reference.

## Untwisted arithmetic and total

The untwisted Reynolds denominator is \(512\), since central parity must also be averaged. At integer grade six, both sign pairs have equal coefficients. If \(A=[x^{12}]\prod_{s\text{ odd}>0}(1+x^s)^{288}\), then the fifteen odd-part occupations give, with \(C_j=\binom{288}{j}\),

\[
\begin{aligned}
A={}&C_{12}+288(C_9+C_7+C_5+C_3)
+C_2C_6+C_3^2+C_4\\
&+288^2C_4+2\cdot288^2C_2+C_2^2+3\cdot288^2\\
={}&548459154504255539904.
\end{aligned}
\tag{7}
\]

The second trace coefficient is exactly \(D\) in (5). Direct integer evaluation of these independently checked finite formulas gives

\[
d_6^{\mathrm{untw}}=\frac{A+255D}{256}
=2142418583452017984
=48\cdot44633720488583708.
\tag{8}
\]

The divisions have zero remainder. This arithmetic uses complete finite occupation formulas, not a numerical extrapolation or a discarded group denominator.

There are \(120\) anisotropic labels; all nonzero singular sectors have minimum nine and are absent at grade six. Let \(N_+(c)\) count the larger values in (6). Adding (8) to the \(120\) selected contributions proves (1). Explicitly, its base is \(48\cdot44633720926597568\), and its step is \(14928=48\cdot311\). Every difference between two actual coherent critical dimensions is divisible by \(14928\). The exact numerical vacuum characters and the attainable values of \(N_+(c)\) remain undetermined, and are unnecessary for the divisor forty-eight.

## Review

All nineteen formulas and all intervening arguments in the final candidate have been checked, including the strengthened untwisted quotient and exact total. The actual phase, character projection, six-dimensional quadratic sum, finite Fock occupation, and arithmetic denominator are retained explicitly. The separate finite-form reviewer independently derived the same Gauss magnitude and the two sector dimensions. This review proves no statement at a different parameter. The author read back this complete saved review.
