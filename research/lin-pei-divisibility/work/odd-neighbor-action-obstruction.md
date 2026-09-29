# Odd neighbor action obstruction

The full [entry](../ENTRY.md), [fixed problem](../input/problem.md), current [status](status.md), and the residual order-four kernel results were read. The Markdown skill is applied. This note closes a proposed actual construction route from the known rank-120 seed with the wrong constant parity. It uses the action at two, so removing the original root system by odd neighbors does not remove the obstruction.

## Result

Let \(m\ge5\) be odd, with \(m^2-1=24n\), and put

\[
L_m=A_{m^2-1}+\mathbb Z\lambda_m,
\qquad
\lambda_m=\sum_{i=1}^m e_i-\frac1m\sum_{i=1}^{m^2}e_i.
\tag{1}
\]

This is the actual positive definite even unimodular lattice constructed in the [seed note](seed-theta-obstruction.md#actual-lattice). Let \(\nu\in O(L_m)\) have order four. Let \(L'\) be any positive definite even unimodular lattice in the same rational quadratic space such that

\[
\nu L'=L',\qquad L'\otimes\mathbb Z_2=L_m\otimes\mathbb Z_2.
\tag{2}
\]

For every actual order-four, type-zero shifted lift

\[
g=\widehat\nu e^{2\pi i h_0}\in\operatorname{Aut}(V_{L'}),
\qquad h\in (L'^{\nu})\otimes\mathbb Q,
\]

the canonical holomorphic orbifold \(W=V_{L'}^{\operatorname{orb}(g)}\) satisfies

\[
\boxed{12\mid n\dim W_n.}
\tag{3}
\]

For odd \(n\), the stronger conclusion \(12\mid\dim W_n\) holds. Standard lifts of order eight whose doubling is cancelled by the shift are included. No preservation of roots in \(L'\), and no congruence for \(P_{L'}(0)\), is assumed.

In particular, (3) holds after any finite chain of \(\nu\)-stable odd-prime neighbors of \(L_m\), retaining the same rational isometry \(\nu\). The new lattice may be indecomposable and its displayed \(\nu\) may acquire genuine outer order four. Neither possibility evades this result.

## Local datum preserved by an odd neighbor

An odd-prime \(p\)-neighbor shares an index-\(p\) intersection with the original lattice. Tensoring the two inclusions with \(\mathbb Z_2\) therefore gives equality inside the rational 2-adic space. This also follows from [Chenevier's neighbor construction, Section 1.3, equations (1.2)–(1.3)](https://arxiv.org/html/2104.06846#S1.SS3). A finite chain preserves the same equality; at every step the isometry is required to stabilize the new lattice.

For a fixed rational isometry, taking the kernel of \(\nu-1\), or of \(\nu+1\), commutes with extension from \(\mathbb Z\) to the flat module \(\mathbb Z_2\). Hence (2) preserves the complete 2-adic fixed and minus-one lattices, not merely their ranks. In particular it preserves their pairing valuations, fixed determinant valuation, and the existence of a vector with norm congruent to two modulo four. The last assertion follows also by approximating a 2-adic vector modulo \(4\) by a vector of the integral lattice.

The glue index \([L_m:A_{m^2-1}]=m\) is odd, so

\[
L_m\otimes\mathbb Z_2=A_{m^2-1}\otimes\mathbb Z_2.
\tag{4}
\]

The roots of \(L_m\) are exactly \(A_{m^2-1}\) when \(m\ge5\). The root automorphism description in [Elkies, pages 5–6](https://people.math.harvard.edu/~elkies/M272.19/sep30.pdf#page=5) thus gives

\[
\nu=\varepsilon\sigma,\qquad \varepsilon\in\{1,-1\},
\qquad \sigma\in S_{m^2}.
\tag{5}
\]

Let \(f,b,c\) count the cycles of \(\sigma\) of lengths one, two, and four. They obey

\[
f+2b+4c=m^2\equiv1\pmod8,
\qquad f>0\text{ odd},\qquad c>0.
\tag{6}
\]

The last inequality uses the exact order four of \(\nu\). These cycle numbers describe its rational action on every lattice in (2).

## Existing current and lift reduction

Write \(K=L'^\nu\), \(N=L'\cap\ker(\nu+1)\), and

\[
\chi(k)=e^{2\pi i(h,k)},\qquad K_0=\ker\chi.
\]

The general order-four theorem already proves (3) for even \(n\). Suppose henceforth that \(n\) is odd. Both signs in (5) have \(K\ne0\), since \(c>0\).

The following reviewed results reduce the proof to very restrictive local data.

* If the surviving pairing content of \(K_0\) is at most two, the integral-current theorem gives \(12\mid\dim W_n\). The contents in question are powers of two: \(K\) has discriminant exponent dividing four, and \([K:K_0]\) divides four.
* If all pairings on \(K_0\) are divisible by four, [the weakened multiplicity theorem](lattice-square-current.md#reduction-of-the-remaining-odd-parameter-case) gives \(D\ge4\). An odd pairing in \(N\) then proves the desired conclusion by the minus-one projection theorem.
* In the remaining branch, assume that all pairings on \(K_0\) are divisible by four and all pairings on \(N\) are even. If \(K\) has content one, [the kernel classification](lattice-kernel-jump.md#local-classification), with [its weakening](lattice-square-current.md#divisible-kernel-content), requires

    \[
    \delta:=2\operatorname{rank}K-v_2(\det K)=4.
    \tag{7}
    \]

    If \(K\) has even pairings and has a norm congruent to two modulo four, [the square-current theorem](lattice-square-current.md#result) already proves the conclusion.
* If every pairing on \(K\) is divisible by four, [the characteristic-shift theorem](lattice-order-four-shift.md#type-congruence) gives the exact necessary type-zero condition

    \[
    2t+3s+r\equiv0\pmod8,
    \tag{8}
    \]

    where the multiplicities of \(1,-1,i,-i\) are \((r,t,s,s)\).

These statements use actual order four, not merely an order-four lattice isometry. Their common lift input is [Gemünden–Keller, Theorem 3.3, equation (11)](https://arxiv.org/html/1802.10581v1#S3.SS2). In particular the exact condition \(g^4=1\) is retained in (7) and (8), including possible cancellation of lift doubling. Fixed rational shifts are therefore not omitted.

## Positive sign

Suppose \(\nu=\sigma\). A fixed vector in \(A_{m^2-1}\) is constant on each coordinate cycle, and its coordinates satisfy the cycle-length-weighted sum-zero condition. Eliminate one coordinate belonging to a one-cycle. If \(\ell\) is the list of the remaining cycle lengths, a basis has Gram matrix

\[
G=\operatorname{diag}(\ell)+\ell\ell^T.
\]

The determinant lemma gives

\[
\det G=\left(\prod_j\ell_j\right)
\left(1+\sum_j\ell_j\right)
=2^{b+2c}m^2.
\]

Together with (2) and (4), this yields

\[
r=f+b+c-1,\qquad
v_2(\det K)=b+2c,\qquad
\delta=2f+b-2.
\tag{9}
\]

If \(f\ge3\), the differences of three fixed coordinate vectors have an odd pairing. Thus \(K\) has content one. Condition (7) would force

\[
2f+b-2=4.
\]

Since \(f\ge3\) is odd and \(b\ge0\), the only possibility is \(f=3,b=0\). This contradicts \(m^2=f+2b+4c\equiv1\pmod4\). Consequently every positive-sign case with at least three fixed coordinates was already disposed of by the current reduction.

It remains to take \(f=1\). If \(b>0\), put coefficient \(-2\) on the fixed coordinate and coefficient \(1\) on both coordinates of one two-cycle. This fixed vector has norm six. The displayed Gram matrix has only even entries, so the local fixed lattice has even pairings and a norm congruent to two modulo four. Both properties transfer to \(K\), and the square-current theorem applies.

If \(f=1,b=0\), the Gram matrix is \(4I_c+16\mathbf1\mathbf1^T\). Thus all pairings on \(K\) are divisible by four, and the eigenvalue multiplicities are

\[
r=t=s=c=\frac{m^2-1}{4}=6n.
\tag{10}
\]

The left side of (8) is \(6c=36n\equiv4\pmod8\), contradicting type zero for odd \(n\). This finishes the positive sign.

## Negative sign

Suppose \(\nu=-\sigma\). Its fixed vectors are the anti-invariant vectors of the coordinate permutation. Each two-cycle contributes \((a,-a)\), and each four-cycle contributes \((a,-a,a,-a)\). These vectors automatically have sum zero. Equations (2) and (4) give the exact local form

\[
K\otimes\mathbb Z_2\cong
2I_b\perp4I_c.
\tag{11}
\]

If \(b>0\), this has even pairings and a vector of norm two. The norm-two vector need not remain an integral root in \(L'\); its norm class modulo four does remain represented by \(K\), which suffices for the square-current theorem.

If \(b=0\), all pairings on \(K\) are divisible by four. The minus-one lattice now has the positive-sign fixed-lattice form studied above. If \(f\ge3\), it has an odd pairing, already covered by the projection reduction. Thus only \(f=1\) remains. The multiplicities are again (10), and (8) again contradicts type zero. This proves (3).

## Consequence and scope

The actual lattice \(A_{120}[11]\) has

\[
P_{A_{120}[11]}(0)=36558611902824\equiv24\pmod{48}.
\]

Its own order-four automorphisms were already covered by the small outer quotient of its root system. The present result adds an obstruction after odd neighbors remove that root system: for every retained signed-permutation isometry, the local action at two still forces the orbifold into a proved case. No shell enumeration, preservation of the bad constant parity, or classification of the neighbor's new outer group is needed.

This does not exclude a different order-four isometry appearing only on the new lattice. It also does not treat a two-neighbor, which may change the embedded local action at two. More generally, equality of the ordinary 2-adic genera without compatibility with the chosen action is insufficient for the argument. No claim is made that every equivariant neighbor has \(48\mid P_{L'}(0)\).

## Independent review

The focused `odd_neighbor_exclusion_review` agent independently passed the proof and the complete assembled note. Its separate fixed-lattice reviewer passed the determinant computation, fixed-kernel base change, exact content inference, and local-to-global norm-class transfer. The focused review checked the signed-permutation description directly in Elkies, the odd-neighbor definition directly in Chenevier, and the actual lift-power formula directly in Gemünden–Keller. It also checked the retained-isometry restriction, finite-chain scope, rational shifts, lift-doubling cancellation, and the direct contradiction in (8)–(10). Final review status: **PASS**. Local file links and paired math delimiters passed a separate mechanical check.
