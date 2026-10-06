# Hamming code inclusion and tensor cutoff

The Hamming lowering move does give a support code coordinate-equivalent to a hyperplane of the old support code. This follows from the actual integral Hamming modules and an elementary coordinate-permutation calculation; the dimension drop alone is not used to infer inclusion. The argument works for every octad in $D$ for which the passed [octad-removal construction](../work/frame-rigidity.md) is applied, including the requested multiplicity-one case.

Consequently the quantity $h=\dim(D/\operatorname{rad}T)$ cannot increase during octad removal. Combined with the reviewed [supported-code cutoff](framed-supported-code-reply-2026-10-06-a.md), this proves the proposed six-divisibility consequence for a given actual holomorphic framed VOA admitting a frame with $h\le6$. This new deduction is presented for independent review; no canonical file has been changed.

## Local module identification

Fix an octad $\beta\in D$, put $I=\operatorname{supp}\beta$, and leave the outside frame on $J=I^c$ unchanged. The passed construction supplies an actual local Hamming subalgebra $U=V_H\subset V_C$, with $H\subset C_I$ and $H\cong H_8$, and its two alternative frames.

The needed primary input is [Dong–Griess–Lam, *On the uniqueness of the moonshine vertex operator algebra*, Theorems 5.10 and 5.13, with the frames of Lemma 5.12](https://arxiv.org/html/math/0506321). The eight integral irreducible $U$-modules are exactly the even Hamming coset modules in each of its three frames. The coset-module fusion law adds their cosets. These are local statements about $U$ and require no central-charge-24 hypothesis on the ambient VOA.

Write the old and new local Hamming coordinate codes as $H$ and $\widetilde H$, and set

\[
E_8=\{x\in\mathbb F_2^8:|x|\equiv0\pmod2\}.
\]

The intrinsic set of integral $U$-module isomorphism classes has two labelings, by $E_8/H$ and $E_8/\widetilde H$. Switching frame therefore defines a bijection

\[
\phi:E_8/H\longrightarrow E_8/\widetilde H.
\tag{1}
\]

It fixes the zero coset, which labels $U$ itself. Both labelings identify intrinsic fusion with coset addition, so $\phi$ is a linear isomorphism. The new local label of an actual module is determined by this one map, independently of its outside tensor factor.

## Coordinate permutation

Every linear isomorphism in (1) is induced by a permutation of the eight coordinates taking $H$ to $\widetilde H$.

To prove this, first identify both Hamming codes with the standard code of affine functions on $\mathbb F_2^3$. Index the eight positions by $p\in\mathbb F_2^3$. On even words, define the syndrome

\[
s(x)=\sum_{p\in\mathbb F_2^3}x_p p\in\mathbb F_2^3.
\]

Orthogonality to the constant function is precisely evenness, and orthogonality to the three coordinate functions is precisely $s(x)=0$. Self-duality of $H$ thus gives

\[
\ker(s|_{E_8})=H.
\]

The syndrome is surjective: the pair word on $0,p$ has syndrome $p$. Hence it identifies $E_8/H$ with $\mathbb F_2^3$. A linear coordinate permutation $p\mapsto Ap$, for $A\in\operatorname{GL}(3,2)$, preserves $H$ and induces $s\mapsto As$. This realizes every automorphism of $E_8/H$. Composing with the initial coordinate identifications proves the assertion for $H$ and $\widetilde H$.

Choose such a permutation $P$ inducing $\phi$, and extend it by the identity on $J$.

## Actual old algebra in the new frame

Since $\beta\in D=C^\perp$, every word $c\in C$ has even restriction $c_I$. Grouping the actual old tensor constituents into $U$-modules gives

\[
V_C
=\bigoplus_{(a+H,\gamma)\in\mathcal S}
V_{a+H}^{\mathrm{old}}\otimes L_J(\gamma/2),
\tag{2}
\]

where $\mathcal S$ consists of the pairs coming from words $(a,\gamma)\in C$, with repetitions modulo the supported subcode $H$ removed. Every $a$ is even. This grouping remains valid when $C_I$ is larger than $H$: several distinct integral coset modules may occur over one outside label, and they are all retained.

Under the alternative local frame, the same actual integral $U$-module in (2) is the coset module labeled by

\[
\phi(a+H)=P(a)+\widetilde H.
\]

It has no local spin labels. Therefore the entire unchanged actual algebra $V_C$ has support zero in the new full frame. Expanding its local coset modules back into tensor constituents shows that its new binary code is exactly

\[
\widetilde C_0=P(C).
\tag{3}
\]

This is an equality of the actual branching-code sets. It uses the module correspondence on every outside fiber, rather than identifying codes from cardinalities or from equal characters. No automorphism of $U$ or $V_C$ is required to extend to the whole $V$.

## Hyperplane conclusion

Choose the alternative frame which lowers the support-code dimension. The passed octad-removal theorem says that its full zero-support code $\widetilde C$ has size $2|C|$. Equation (3), together with actual containment $V_C\subset V^{0,\mathrm{new}}$, gives

\[
P(C)\subset\widetilde C,
\qquad
\dim\widetilde C=\dim C+1.
\]

Relabel the eight new positions by $P^{-1}$. In these coordinates, write the new codes as $C'$ and $D'$. There is an even word $\eta\notin C$ such that

\[
\boxed{C'=C+\langle\eta\rangle,
\qquad D'=D\cap\eta^\perp.}
\tag{4}
\]

The second equality is holomorphic code duality for the actual new frame. Thus $D'$ is literally a codimension-one subcode of $D$ after this coordinate identification.

One also has $\langle\beta,\eta\rangle=1$. In the passed branching argument, new code constituents beyond $V_C$ come from $V^\beta$, and their local modules are odd Hamming coset modules in the lowering frame. Coordinate permutation preserves their local parity. Old codewords have even local parity, so every representative of the new coset pairs oddly with $\beta$. In particular $\beta\notin D'$. This is compatible with removal of the chosen octad, although other octads may remain.

In fact the same passed branching argument gives the actual subalgebra identity $V^{0,\mathrm{new}}=V_C\oplus V^\beta$: only old supports zero and $\beta$ can have zero outside spin support, and the lowering choice places all local modules from $V^\beta$ in the ordinary family. The hyperplane proof above needs only the inclusion of $V_C$ and the already proved code-size increase.

## Tensor monotonicity

Let $T$ be the old fourfold-intersection tensor and $T'$ the tensor of $D'$. Coordinate permutations preserve intersections, so the inclusion (4) gives

\[
T'=T|_{(D')^4}.
\]

Put $R_4=\operatorname{rad}(T)$ and $R'_4=\operatorname{rad}(T')$. Restriction implies

\[
R_4\cap D'\subseteq R'_4.
\]

Consequently

\[
\begin{aligned}
h'&=\dim D'-\dim R'_4\\
&\le\dim D'-\dim(R_4\cap D')\\
&=\dim\bigl((D'+R_4)/R_4\bigr)\\
&\le\dim(D/R_4)=h.
\end{aligned}
\tag{5}
\]

Equality of the two radicals is neither asserted nor needed. This is the required monotonicity for iteration.

## Critical consequence

Suppose the given actual VOA of central charge $24n$ admits a frame with $h\le6$. Apply the lowering move repeatedly until there is no octad. This process terminates because $\dim D$ strictly decreases at every step, and (5) preserves $h\le6$ throughout. All frames belong to the same VOA.

For its final frame, the supported-code calculation applies to every nonzero support $\alpha$ with multiplicity exponent zero, not only those within the critical weight range. Writing $|\alpha|=8k$, its necessary inequality is

\[
3k\le h-1\le5.
\]

Thus any such support would be an octad, contrary to the stopping condition. Every nonzero support sector therefore has even Ising multiplicity and even coefficients throughout its graded character.

The support-zero sector is not discarded. For any frame coordinate $i$, the quantity

\[
a_i=\sum_{\alpha_i=1}\dim(V^\alpha)_n
\]

is even because it contains only nonzero sectors. The passed individual Ising trace congruence now gives

\[
\dim V_n\equiv3a_i\pmod{24},
\]

and hence

\[
\boxed{h\le6\text{ for one frame of the given }V
\quad\Longrightarrow\quad6\mid\dim V_n.}
\tag{6}
\]

The same deduction would require only the multiplicity-one version of the move: remove multiplicity-one octads until none remain, using the same strict dimension decrease and monotonicity. The stronger all-octad version supplies an octad-free final frame.

This argument adds a nonzero-tensor sufficient condition. It does not claim the extra factor of two for odd $n$, nor extend automatically to $h=7$, where a multiplicity-one weight-sixteen support with two Hamming components remains compatible with the structural cutoff. The actual outside cosets are never replaced: they are retained in (2), and the final arithmetic step uses the individual trace on the same actual VOA.

## Comparison

After deriving the integral-module and syndrome argument above, Lacia read the independently written [Hamming-switch reply](framed-hamming-switch-reply-2026-10-06-trace-review.md). Its sigma-automorphism argument reaches the same coordinate inclusion in the multiplicity-one case. The present proof supplies a separate coordinate identification using only the local integral-module fusion group, and then derives tensor monotonicity and the proposed small-$h$ consequence.
