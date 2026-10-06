# Even fixed-neighbor endpoint assessment

This is a bounded response to the [even fixed-form neighbor question](2026-10-06-arithmetic-even-fixed-neighbor.md). It records no new divisor theorem. The Markdown style skill is applied. The candidate neighbor exists with the stated improved fixed kernel, but it supplies neither a known odd-parameter target case nor the trace matching used by the order-nine endpoint proof. The gate is closed at that limitation.

## Actual neighbor

Retain $K=(P,8C)$ with $P$ even unimodular, $h=u/8$, and a primitive $v\in K$ with $C(u,v)$ even. Such a $v$ can be chosen by lifting a nonzero vector of the hyperplane $\overline u^\perp\subset P/2P$ using basis coordinates zero or one. The lift is primitive. Since $K$ is primitive in $L$, $v$ is also primitive in $L$.

Consequently

\[
L_0=\{x\in L:B(v,x)\in2\mathbb Z\},\qquad
L'=L_0+\mathbb Z v/2
\]

is an actual two-neighbor. Indeed $[L:L_0]=2$, $v/2\notin L$, $B(v/2,L_0)\subset\mathbb Z$, and

\[
B(v/2,v/2)=2C(v,v)\in4\mathbb Z.
\]

Thus $L'$ is even and unimodular. It is $\nu$-stable, and

\[
K'=(L')^\nu=K+\mathbb Z v/2.
\tag{1}
\]

For the reverse inclusion in (1), a fixed vector $x+av/2$ with $x\in L_0$ has $\nu x=x$, hence $x\in K$.

All pairings on $K'$ are divisible by four. Primitivity of $v$ and unimodularity of $C$ supply $k\in K$ with $C(v,k)$ odd, so $B(v/2,k)=4C(v,k)$ proves that its content is exactly four.

The original even-$P$ standard lift has order eight. This follows from the [eighth-power sign calculation](../work/order-eight-odd-defect-one.md#actual-companion): the sign is the characteristic parity on $P$, which is zero here. The standard lift on $L'$ also has order eight. For $x\in L_0$,

\[
B(x+av/2,\nu^4(x+av/2))
=B(x,\nu^4x)+aB(x,v)+a^2B(v,v)/4
\]

is even. Each term on the right is even, using the original power sign, the definition of $L_0$, and $B(v,v)/4=2C(v,v)$.

Moreover $8h=u\in K\subset L'$ and

\[
B(h,v/2)=C(u,v)/2\in\mathbb Z.
\]

Thus the same shift gives actual order eight, and its phase is trivial on the whole $K'$. The surviving fixed lattice is exactly $K'$. The primitive oscillator profile is unchanged, and the momentum cosets below both contain zero, so the primitive conformal weights and type agree. This proves the candidate's actual-lift and type-zero assertions.

## Divisor supplied by the kernel

The [integral-current criterion](../work/trace-review.md#integral-current-extension) applied to a surviving lattice of content four gives only

\[
24\mid4\dim(W')_n,
\qquad\text{equivalently}\qquad
6\mid\dim(W')_n.
\tag{2}
\]

At odd $n$, Lin–Pei requires a factor four. Together with the already established order-eight divisor three, the desired conclusion is twelve-divisibility. Therefore the content improvement does not place the neighbor in a completed odd-parameter case. A further factor two would first be needed on the neighbor itself, independently of any transfer back to $W$.

## Standard-shift obstruction to the partition

There is a second obstruction to reusing the [order-nine neighbor partition](../work/order-nine-defect-one-neighbor.md#exact-primitive-partition). Here

\[
h\in K^*,\qquad h\in(K')^*.
\tag{3}
\]

The first inclusion uses $K^*=K/8$; the second is exactly the imposed even pairing with $v$. The [torus normalization argument](../work/order-nine-defect-one-standard.md#torus-normalization) is independent of the order: unimodularity gives $\pi_KL=K^*$, and the moving operator $\nu^{-1}-1$ is invertible. Hence both actual actions can be conjugated to standard lifts with zero fixed shift.

Writing a dual vector as $z/8$, one has

\[
(K')^*=\{z/8\in K^*:C(z,v)\in2\mathbb Z\},
\qquad [K^*:(K')^*]=2.
\tag{4}
\]

All four primitive powers of the original normalized action have momentum lattice $K^*$. All four primitive powers of the neighbor have the single momentum lattice $(K')^*$. The different powers do not visit both cosets in (4). Meanwhile the primitive defect doubles:

\[
D'=2D,
\tag{5}
\]

because $\det K'=\det K/4$ and the moving profile is unchanged. Thus the neighbor contributes twice the multiplicity on one dual coset; this is not the original sum over both cosets.

The missing contribution can be written explicitly. Let

\[
\epsilon(\lambda)=(-1)^{B(v,\lambda)},\qquad
\Theta_\epsilon=\sum_{\lambda\in K^*}\epsilon(\lambda)q^{Q(\lambda)},
\qquad Q(\lambda)=B(\lambda,\lambda)/2.
\]

Then

\[
\Theta_{K^*}-2\Theta_{(K')^*}=-\Theta_\epsilon.
\tag{6}
\]

For a rational self-adjoint operator $S$ commuting with $\nu$ and used in both lattices, the same identity holds for the theta series weighted by $q_S(\lambda)=B(\lambda,S\lambda)/2$. If $\mathcal O(q)$ is the common primitive oscillator character, including its ground power, and $E_a(S;q)$ is its insertion ratio including the anomaly in the $a$th primitive power, the exact difference of the four full primitive insertion sums is

\[
-D\mathcal O(q)
\left(4\Theta_{\epsilon,S}
+\Theta_\epsilon\sum_{a\in(\mathbb Z/8)^\times}E_a(S;q)\right).
\tag{7}
\]

Equation (7) is a signed dual-lattice moment requiring its own critical estimate. It is not zero by the coset argument. The unweighted signed theta series has constant term one. This observation does not assert failure of a critical congruence; it identifies the term that a new argument would have to control.

## Endpoint comparison

The [order-nine endpoint transfer](../work/order-nine-fixed-plane-endpoint.md#common-insertion-and-modular-comparison) used equal primitive untwisted twining functions to match the nontrivial inserted traces in the cube twist. That equality is absent here. In the normalized standard lifts, for an odd insertion power the old fixed theta series is $\Theta_K$ and the new one is $\Theta_{K'}$. The difference $\Theta_{K'}-\Theta_K$ is the nonzero theta series of the added coset $K+v/2$, with the common oscillator factor.

Consequently primitive-pair modular covariance transports a nonzero difference. It does not make the odd insertion powers in the square or fourth twists equal. The selection average therefore cannot be reduced to the difference of the two full twisted traces in the way used at the order-nine endpoint.

The commuting inner involution $e^{\pi i v_0}$ is a useful description of the seed neighbor. Even if compatible abelian-orbifold choices identify $W'$ as an inner neighbor of $W$, write the resulting extensions as $W=W^+\oplus W^-$ and $W'=W^+\oplus T^+$. Their dimension difference is then

\[
\dim W_n-\dim(W')_n
=\dim(W^-)_n-\dim(T^+)_n.
\tag{8}
\]

The required congruence for the right side is an additional condition. No cited result transfers odd-parameter twelve-divisibility backwards across that neighbor. Here there are two separate missing inputs: the extra factor two in (2), and a critical estimate for the changed character or insertion terms such as (7)–(8). The candidate by itself supplies neither.

## Review

The normal-form reviewer checked the complete construction, the torus normalization, defect change, signed-coset identity, and the limits of the endpoint comparison. The rank-120 reviewer independently passed the actual-neighbor, lift, phase, and fixed-content calculation; its focused shift reader agreed. The root-comparison reviewer and its independent reader separately obtained the signed-coset and commuting-orbifold obstructions. This is a negative assessment of the proposed reduction with the currently established inputs, not a counterexample and not a claim that all neighbor methods fail. No canonical or `work/` file was changed.
