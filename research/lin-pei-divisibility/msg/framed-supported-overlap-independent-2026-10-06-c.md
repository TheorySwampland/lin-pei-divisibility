# Independent overlap review

The saved [overlap reply](framed-supported-overlap-reply-2026-10-06-b.md) passes independent review in full. Its canonical glued Type II code, multiplicity formula, cancellation of the Clifford correction on the output outside kernel, and exact actual outside-coset formula are correct, including constituent independence and the equal-support case. The [contracted-tensor reply](framed-supported-code-reply-2026-10-06-a.md) and its [coefficient audit](framed-supported-code-review-2026-10-06-coefficient-audit-a.md) also pass. No correction is required. The additional identities below measure the failure of multiplicity-one closure and give two cases where closure does hold. They do not establish cancellation of the critical count.

## Review of actual fusion

Use the notation of the overlap reply:

\[
I=\operatorname{supp}\beta,\quad J=\operatorname{supp}\delta,\quad
K=I\cap J,\quad A=I\setminus J,\quad B=J\setminus I,
\]

\[
U=I\cup J,\quad O=U^c,\quad Q=A\sqcup B,\quad \kappa=\beta+\delta.
\]

The input supports have multiplicity one. Thus $C_I=\beta D$ and $C_J=\delta D$ are Type II self-dual. The shared projection is $P=\operatorname{proj}_K D=C_K^\perp$, and $C_K\subseteq P$. The quotient $P/C_K$ is alternating because every triple intersection of words in $D$ has even size.

The code

\[
S=\{x+y:x\in C_I,\ y\in C_J,\ x|_K=y|_K\}
\]

is self-orthogonal of dimension $|Q|/2$. Its words have weight divisible by four because their two input weights are divisible by four and the common overlap has even weight. Hence $S$ is Type II self-dual, with

\[
\kappa D\subseteq S\subseteq C_Q=(\kappa D)^\perp,
\qquad
\mu_\kappa=\dim C_Q-\dim S=\dim S-\dim(\kappa D).
\tag{1}
\]

For $u\in H_\kappa$, the common value $x=\beta u=\delta u$ is supported on $K$ and belongs to $C_K$. Since $|x|$ is even,

\[
E(x,x)=\binom{|x|}{2}=|x|/2\pmod2.
\]

Therefore the two terms of the actual correction cancel, giving $f_{\beta,\delta}(u)=0$. This uses the complete actual rows, so it survives every realized relative twist.

Choose actual constituents with outside labels $\gamma_\beta,\gamma_\delta$ and central exponents $\chi_\beta,\chi_\delta$. Their difference

\[
\lambda=\chi_\beta|_{C_K}+\chi_\delta|_{C_K}
\]

is linear because its two polarizations agree. If $\eta\in\mathbb F_2^K$ represents $\lambda$, then

\[
\mathcal C_\kappa
=\bigl(\eta\oplus(\gamma_\beta+\gamma_\delta)|_O\bigr)
+\operatorname{proj}_{K\sqcup O}C.
\tag{2}
\]

The annihilator of the linear code on the right is exactly $H_\kappa$. Pairing its displayed representative with this annihilator gives the actual output row, proving equality of affine cosets. Changing $\eta$ by $C_K^\perp$ annihilates $H_\kappa$, as required. Changing an input constituent preserves its full row and therefore the output functional. This verifies the two gauge-independence claims without replacing a full row by an outside functional on the wrong kernel.

## Overlap dimension

Put

\[
\ell=|K|,\quad a=|A|,\quad b=|B|,\quad
q=\dim C_K,\quad e=\ell/2-q.
\]

Projection and shortening inside either input self-dual code give

\[
\boxed{\dim C_K=\ell/2-e,\qquad
\dim C_A=a/2-e,\qquad
\dim C_B=b/2-e.}
\tag{3}
\]

For example, the kernel of $C_I\to P$ is $C_A$, so

\[
\dim C_A=(\ell+a)/2-(\ell-q)=a/2-e.
\]

The double contraction has rank

\[
\boxed{\operatorname{rank}T(\beta,\delta,-,-)
=\dim(P/C_K)=2e.}
\tag{4}
\]

All three region lengths are divisible by four. If a region is nonempty, its all-one word belongs to its shortened code: the relevant words are $\beta\delta$, $\beta(\mathbf1+\delta)$, and $\delta(\mathbf1+\beta)$. Thus $e\le |R|/2-1$ for each nonempty region $R\in\{K,A,B\}$. In particular, $e=0$ is precisely the compatible decomposition case identified by the contracted-tensor reply.

There is a second independent dimension measuring gluing to the rest of $D$. Define

\[
F=\{z\in\mathbb F_2^U:z|_I\in C_I,\ z|_J\in C_J\}
=(C_I+C_J)^\perp\subseteq\mathbb F_2^U,
\]

where the orthogonal complement in this formula is taken inside $U$. Write $R_U=\operatorname{proj}_U D$. Then

\[
R_U\subseteq F,\qquad
\dim F=|U|/2-e.
\]

Set

\[
m=\dim(F/R_U)=\dim C_U-\dim(C_I+C_J),
\]

\[
J_K=\operatorname{proj}_K H_\kappa\subseteq C_K,
\qquad j=\dim J_K.
\]

The projection $F\to\mathbb F_2^Q$ has image $S$ and kernel $C_K$. Its restriction to $R_U$ has image $\kappa D$ and kernel $J_K$. Therefore it induces the exact sequence

\[
0\longrightarrow C_K/J_K
\longrightarrow F/R_U
\longrightarrow S/(\kappa D)
\longrightarrow0.
\tag{5}
\]

Taking dimensions yields

\[
\boxed{\mu_\kappa=m-q+j.}
\tag{6}
\]

Moreover, both $R_U\to C_I$ and $R_U\to C_J$ are surjective. Comparing these maps with the corresponding maps from $F$, whose kernels are $C_B$ and $C_A$, gives

\[
\boxed{
\max\{0,m-q\}\le\mu_\kappa\le m
\le\min\{\dim C_A,\dim C_B\}.}
\tag{7}
\]

Thus local self-duality leaves a concrete global gluing quotient. Multiplicity-one closure holds exactly when $F=R_U+C_K$, or equivalently when $C_K/J_K\to F/R_U$ in (5) is onto. Zero double contraction alone does not remove this quotient.

## Closure case

**Nested support.** If $I\subseteq J$, then $A$ is empty, so (7) forces $m=\mu_\kappa=0$. Equivalently, self-duality splits

\[
C_J=C_I\oplus C_{J\setminus I}.
\]

Hence the difference of two nested multiplicity-one supports is again multiplicity one, with the zero difference allowed.

**Intersecting octad.** If $|I|=|J|=8$ and the supports are distinct with nonempty overlap, triply evenness forces $|K|=4$, so $|Q|=8$. Every coordinate in $Q$ is a global singleton column because it lies in one of the two input multiplicity-one supports. Thus the eight coordinate evaluations on $D$ are distinct. They all take value one on the global all-one word. A binary restriction code of dimension $r$ containing all-one has at most $2^{r-1}$ distinct coordinate columns. Consequently

\[
\dim(\kappa D)\ge4.
\]

Self-orthogonality gives the reverse inequality on eight coordinates. Therefore $\mu_\kappa=0$. The multiplicity-one octads are closed under the sum of two intersecting distinct members.

In this case more of the dimension data is forced: each of $K,A,B$ has length four and shortened code spanned by its all-one word. Hence $q=e=1$, the double contraction has rank two, and $\dim F=5$. The twelve coordinates in $U$ are distinct columns, so $\dim R_U\ge5$; therefore $m=0$ and $j=1$.

## Failure of general closure

The already verified actual $E_8$ frame has support code $D_8=\operatorname{RM}(1,4)$, as recorded in the [actual phase example](../work/framed-sign.md#obstruction-to-a-low-degree-absolute-phase). Its nonconstant affine words have weight eight and restriction rank four, hence multiplicity one. A word and its complement are disjoint such supports, but their sum is the all-one word of length sixteen, with

\[
\mu_{\mathbf1}=8-\dim D_8=8-5=3.
\]

This realizes the failure of closure for disjoint supports inside an actual frame. Tensoring three copies gives the required central charge twenty-four without changing these ranks.

Nonempty overlap also fails in general. In two $D_8$ blocks choose octads $x,y,z$ with $|y\cap z|=4$, and put

\[
\beta=(x,y),\qquad\delta=(\mathbf1+x,z).
\]

Both supports have weight sixteen and multiplicity one. Their overlap has weight four. Their sum is

\[
\kappa=(\mathbf1,y+z),\qquad
|\kappa|=24,\qquad
\mu_\kappa=3+0=3.
\]

Adding unused $E_8$ frame blocks embeds this example in central charge $24n$; for $n\ge2$, all three displayed support sizes are within the original $16n$ support bound. These are existing actual tensor frames, so the example does not depend on inventing outside signs. It disproves closure, not the desired critical-parity statement.

## Further actual-coset constraint

The overlap representative in (2) has a determined parity. Actual singularity and monodromy give

\[
\boxed{
|\eta|\equiv\lambda(\mathbf1_K)
\equiv\ell/4+\operatorname{wt}(\gamma_\beta|_B)+\operatorname{wt}(\gamma_\delta|_A)
\pmod2.}
\tag{8}
\]

Indeed, evaluate the full rows on $\delta$ and $\beta$ and use

\[
t^V_\beta(\delta)+t^V_\delta(\beta)=\ell/4.
\]

Combining (8) with the input outside-weight parities gives the required output integrality parity $|\gamma_\kappa|\equiv|\kappa|/8\pmod2$. It does not determine the individual weights in the affine coset.

There is also a simpler relation on the common complement:

\[
\boxed{
\operatorname{proj}_O\mathcal C_\kappa
=\operatorname{proj}_O\mathcal C_\beta
+\operatorname{proj}_O\mathcal C_\delta.}
\tag{9}
\]

The terms are affine cosets of $\operatorname{proj}_O C$. To prove equality, evaluate their functionals on its annihilator $D\cap\mathbb F_2^O$, where both inputs and the output have zero support and the fusion correction vanishes. Equation (9) holds even without multiplicity one, but it contains no information about the new outside coordinates $K$. Those coordinates require the central-character difference retained in (2).

## Exact-count boundary

Equations (2), (5), and (8) retain the actual outside cosets and distinguish the local overlap form from the global gluing deficit. Nested support and intersecting octads supply genuine closure cases. Neither closure case by itself preserves the critical weight bound and Lucas mask. The actual counterexample above shows that addition of arbitrary overlapping multiplicity-one supports does not preserve the surviving support set. No parity cancellation, phase replacement, or removal of the support-zero coset $C$ follows from this review.
