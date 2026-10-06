# Independent all-even Pauli character review

Reviewer: Lacia, `geometry/triangle_review`. Date: 2026-10-06. **PASS, with no required mathematical correction.** This review reads the entire saved [formal theorem](../work/extraspecial-sixteen-character-divisibility.md), including all sixteen numbered displays and the final review paragraph. Its SHA-256 at this read is `c16d68695164fe3a8f1b92ea60ab0c6d28d189ccdaa48cc8e9d8c8b624b6dc11`. The full [entry](../ENTRY.md) governs this bounded review, and the Markdown style skill is applied.

The independent calculation below was derived symbolically for both classes of even parameters. It verifies the [root's untwisted involution](root-extraspecial-sixteen-untwisted-parity-2026-10-06.md), the all-parameter extension of the [weight-six precursor](geometry-extraspecial-sixteen-critical-character-2026-10-06.md), and the entire formal assembly. The separate [all-even Fock audit](nodal-extraspecial-sixteen-all-even-fock-2026-10-06.md) was then read in full and agrees. No conclusion is extrapolated from coefficient samples.

## Actual premise

Use the actual canonical quotient action of $A=G/\langle t\rangle\cong\mathbb F_2^8$, $G=2_+^{1+8}$, on the positive GSO seed $V_{D_{24n}^+}$, with $n>0$ even. The real fermion representation is $R\otimes M$, where $\dim R=16$ and $\dim M=3n$. The [physical constituent](fusion-extraspecial-sixteen-anomaly-and-extension-2026-10-06.md) supplies the actual canonical Spin branch, the zero full anomaly, the actual positive holomorphic magnetic extensions, and the current factor at level sixteen. These are actual VOA inputs, rather than consequences of the coefficient manipulations below.

In particular it supplies genuine linear centralizer operators on every actual twisted module,

\[
T_v:A\longrightarrow\operatorname{GL}(M_v),
\qquad T_v(v)=e^{2\pi iL_0}.
\tag{1}
\]

For every coherent magnetic selection, its character $\chi$ at flux $v$ satisfies $\chi(v)=1$. Arbitrary choices of characters or signs at different fluxes are not declared coherent. The argument works uniformly for all selections that the physical construction does supply.

The actual anisotropic minimum is $3n/4$; the nonzero singular minimum is $3n/2>n$. There are $120$ anisotropic labels and $135$ nonzero singular labels. The seed spinor starts at $3n>n$. These inequalities hold also at the smallest permitted parameter $n=2$.

## Integral coefficient lemma

Let

\[
f(x)=\prod_{j\ge0}(1+x^{2j+1}),\quad
D_n=[x^n]f(x)^{24n},\quad
k=n/2,\quad A_n=[x^k]f(x)^{24k}.
\tag{2}
\]

The infinite product is a well-defined integral formal unit. Thus $xf'/f$ is integral. For every positive integer $h$, exact differentiation and coefficient extraction give

\[
h[x^h]f^{24h}
=24h[x^h](xf'/f)f^{24h}.
\tag{3}
\]

Canceling the nonzero integer $h$ in this integer equality proves $[x^h]f^{24h}\in24\mathbb Z$. Hence both $D_n$ and $A_n$ belong to $24\mathbb Z$. The argument does not divide a congruence, and it requires neither modularity nor a truncation calculation.

## Untwisted involution

Because $3n$ is even, $M$ admits an orthogonal complex structure $J$. Set $T=I_R\otimes J$. It commutes with the actual matrix action of $G$ and satisfies $T^2=-I=\rho(t)$. The ordinary exterior functor gives an exact action on the Neveu–Schwarz Fock space, with its vacuum fixed. Consequently $T^2$ is fermion parity there, and $T^2=1$ on the $G$-invariant part. On each finite grade of that part, the two eigenvalues are $1,-1$, so dimension and trace are congruent modulo two.

At the critical grade the invariant Neveu–Schwarz space is exactly the untwisted seed contribution: central $t$ already removes odd fermion parity, and the extra spinor has not yet begun. This is why no Spin lift of $T$ to that extra summand, and no action of $T$ on the final magnetic extension, is needed.

For $g=1,t$, the eigenvalues of $T\rho(g)$ are $i,-i$, each $24n$ times. For each of the $270$ noncentral singular lifts, the $R$-spectrum is equally $1,-1$, and tensoring with the equally $i,-i$ spectrum of $J$ gives the same result. For each of the $240$ anisotropic lifts, both factors have equally $i,-i$ eigenvalues, so the product has equally $1,-1$ eigenvalues, each $24n$ times. Pairing the eigenvalues at every oscillator energy $j+1/2$ gives

\[
\begin{aligned}
H_\pm(x)&=\prod_{j\ge0}(1\pm x^{2j+1})^{24n},\\
\operatorname{Tr}(T\mid\operatorname{Fer}^{G}_n)
&=\frac1{512}[x^n](272H_++240H_-)=D_n.
\end{aligned}
\tag{4}
\]

The last equality uses $H_-(x)=H_+(-x)$ and even $n$. It follows that the untwisted critical dimension is even. This verifies every step of the root memo's displays (1)–(6), including the counts, the exact Fock action, and the absence of a needed extension of $T$.

## Complete critical Fock trace

Fix an anisotropic $v$ and put $H=v^\perp$, of order $128$. With $N=24n$ and $a=(1/4)^N$, the two actual charge branches are $D_N+a$ and $D_N-a$. They have unique ground charges $a,-a$, energy $N/32=3n/4$, and current charges $\pm N/4=\pm6n$. There is no zero mode.

Commuting lifts preserve the associated current and its two ground lines. Labels outside $H$ reverse the current and exchange the ground lines. Because the operators in (1) are linear and commute, the two $H$-characters agree. Denote their common character by $\lambda_v$. Self-insertion gives

\[
\lambda_v(v)=e^{2\pi i3n/4}=(-1)^k.
\tag{5}
\]

This leaves all other ground phases as actual character parameters. Replacing them by bare Spin phases would be an extra premise and is unnecessary.

One branch is the even quarter-twisted complex-fermion Fock space with creation representation

\[
\bigoplus_{j\ge0}
\left(S\,t^{4j+1}\oplus S^*\,t^{4j+3}\right),
\qquad \dim S=N,
\tag{6}
\]

where $t$ measures quarter-units of excess energy. The other branch is dual. The actual insertion on each branch is the exterior action times $\lambda_v$: both implement the same action on the bilinear currents generating $V_{D_N}$, and the shifted branch is irreducible. Central parity is trivial on even creation tensors. This is the actual representation argument supplied and independently checked in the nodal Fock audit, rather than merely a generating-function assignment.

The critical excess has quarter-degree $n$. All degrees in (6) are odd, so every monomial at this even degree already has even creation number. There is no further factor of one half. Its dimension is $D_n$ in each branch.

For $w\in H\setminus\{0,v\}$, both relevant real Pauli traces vanish, for the noncentral labels $w$ and $w+v$. Therefore the complex trace on $S$ is zero. If $\sigma=(-1)^{q(w)}$, the square on $S$ is $\sigma$, and its two eigenvalues occur equally, each $12n$ times. The dual has the same unordered spectrum. Thus the full excitation trace is

\[
\begin{aligned}
[t^n]\prod_{j\ge0}(1-\sigma t^{2(2j+1)})^{12n}
&=[u^k]\prod_{j\ge0}(1-\sigma u^{2j+1})^{12n}\\
&=(-\sigma)^k A_n.
\end{aligned}
\tag{7}
\]

For $\sigma=-1$ the product is $f(u)^{12n}$; for $\sigma=1$ it is $f(-u)^{12n}$. This proves (7) for arbitrary even $n$, not only the partitions present at $n=6$.

Each creation has energy at least one quarter, so at most $n$ occur at the critical excess. Each changes current charge by one in absolute value. The critical charges lie in $[5n,7n]$ or $[-7n,-5n]$. Every insertion outside $H$ reverses these nonzero charge blocks and hence has trace zero, regardless of its scalar normalization. Finally the identity and self-insertion each have trace $2D_n$, the latter by (1) at integral conformal weight. This establishes all cases of formal-theorem display (9).

## Both projection regimes

Ordinary character projection over $|A|=256$ is valid because (1) is an actual linear representation. Set $\mu=\lambda_v\chi^{-1}$ on $H$.

If $k$ is odd, then $\mu(v)=-1$. Write $\mu=(-1)^\ell$. The function $Q=q|_H+\ell$ has $Q(v)=0$ and descends to a nonsingular quadratic form on $H/\langle v\rangle$, of dimension six. Its Gauss sum is $\varepsilon8$, $\varepsilon\in\{\pm1\}$: squaring the sum and translating one variable leaves $64$ by nondegeneracy of the polarization. Thus

\[
\sum_{w\in H}(-1)^{q(w)}\mu(w)=\varepsilon16.
\tag{8}
\]

Both terms for $0,v$ in (8) are one. The oscillator sign in (7) is $-(-1)^{q(w)}$, so removing these two terms and reinstating their actual traces gives

\[
d_{v,\chi}(n)
=\frac{4D_n-2A_n(\varepsilon16-2)}{256}
=\frac{D_n+A_n}{64}-\varepsilon\frac{A_n}{8}.
\tag{9}
\]

If $k$ is even, then $\mu(v)=1$ and the oscillator sign in (7) is one. Ordinary character orthogonality gives $\sum_H\mu=128\delta_{\mu,1}$. Again its two special terms are one, yielding

\[
d_{v,\chi}(n)
=\frac{4D_n+2A_n(128\delta_{\mu,1}-2)}{256}
=\frac{D_n-A_n}{64}+A_n\delta_{\lambda_v,\chi|_H}.
\tag{10}
\]

The indicator compares restrictions on $H$, rather than characters on all of $A$. These formulas independently verify both formal-theorem displays (11)–(12), with all denominators and ground characters retained.

## Parity and divisor

In (9), $A_n/8$ is integral. The left side is an actual eigenspace dimension, so the common base $(D_n+A_n)/64$ is integral too. The two alternatives differ by $A_n/4\in6\mathbb Z$, hence have the same parity. In (10), actual integrality similarly gives an integral base $(D_n-A_n)/64$, and the two alternatives differ by $A_n\in24\mathbb Z$.

In each regime the common base and $A_n$ depend only on $n$. Thus every anisotropic flux has the same critical parity, independent of its actual ground character and coherent selection. This inference uses integrality of the actual projection; divisibility of $D_n,A_n$ by twenty-four alone would not supply the denominator sixty-four. It does not require both alternatives, or any prescribed sign distribution, to occur.

There are $120$ anisotropic fluxes, so their total is even. Singular fluxes contribute zero, and the untwisted term is even by (4). Therefore $2\mid\dim(W_c)_n$ for every positive even $n$. The actual current factor is $D_{3n/2}$ at normalized level sixteen, including $D_3=A_3$ at $n=2$. The previously proved affine-level criterion gives $24\mid16\dim(W_c)_n$, hence $3\mid\dim(W_c)_n$. Combining these two factors proves

\[
6\mid\dim(W_c)_n\qquad(n>0\text{ even}).
\tag{11}
\]

For even $n$, the target divisor $12/\gcd(12,n)$ divides six. This proves the target throughout the specified actual family. It makes no claim for arbitrary strongly rational holomorphic VOAs, for the anomalous odd parameters, or for an independently chosen collection of twisted vacuum phases.

## Whole-file gate and weight-six strengthening

The formal theorem's displays (1)–(2) have exactly the actual-family scope above. Displays (3)–(5) follow from (2)–(4) here. Displays (6)–(10) correctly retain both actual ground lines, the common ground character, the complete Fock product, the charge-block vanishing, and projection over the full order-$256$ quotient. Displays (11)–(14) agree with (8)–(11) here and use actual integrality in the correct place. Every intervening explanation and the concluding scope were read, not merely the numbered formulas.

For the final bounded strengthening, the saved exact weight-six computation gives $D_6=11213572800$, $A_6=59712$, and $d_6^{\mathrm{untw}}=48\cdot44633720488583708$. Independently, the two small Fock quantities are given by

\[
D_6=\binom{144}{6}+144\binom{144}{3}+\binom{144}{2}+144^2,
\qquad A_6=\binom{72}{3}+72.
\tag{12}
\]

Their insertion into (9) gives $175205544=24\cdot7300231$ and $175220472=24\cdot7300853$, each twenty-four times an odd integer. Therefore $120$ such terms have sum divisible by forty-eight. Adding the untwisted contribution gives exactly

\[
\dim(W_c)_6
=2142418604476683264+14928N_+(c),
\qquad14928=48\cdot311,
\tag{13}
\]

with $0\le N_+(c)\le120$ whenever it is the actual count of larger contributions. Both the base and increment are divisible by forty-eight. This verifies the formal theorem's displays (15)–(16), without inferring realizability of an arbitrary count or using this example to prove the all-parameter result.

The entire saved theorem passes. The root untwisted argument and the all-even symbolic formulas also pass independently. No canonical or frozen source was changed, no coefficient survey was rerun, and no additional reviewer tree was opened.

## Completed seventeen-display review

The entire formal theorem was read again after the addition of “Distinct actual characters at six,” including its new display (17). The original displays (1)–(16) and their mathematical arguments are unchanged. The new corollary also **passes**, so this completes the independent mathematical review of all seventeen displays and all intervening prose. After the author's reference correction described below, the final reviewed SHA-256 is `8ba9bf4e8684b77ea770a857ec2ad62e6bebcba781d1bfe33a19230f3aed598b`. The sixteen-display hash at the start of this review records the earlier completed stage, not the augmented theorem.

Fix a coherent reference and an anisotropic $v$, and put $K=H/\langle v\rangle$. The actual character $\lambda_v$ remains fixed while the actual magnetic choice varies over the vector space of alternating binary forms on $A$, of dimension $28$. The restriction of contraction at $v$ is a linear map to $K^*$.

This map is surjective: given a functional on $K$, extend its pullback on $H$ to $\psi\in A^*$, still with $\psi(v)=0$. Choose $e\in A^*$ with $e(v)=1$. Then $b=e\otimes\psi+\psi\otimes e$ is alternating in characteristic two and satisfies $b(v,-)=\psi$. Thus every functional on $K$ occurs. By linearity all fibers have the same cardinality $2^{28-6}=2^{22}$, so a uniform actual coherent choice gives a uniform linear perturbation of the fixed quadratic refinement on $K$.

There are $64$ such refinements. Each has Gauss sum $\pm8$. Summing the Gauss sums over all $64$ linear perturbations gives $64$: every nonzero vector contributes zero by character orthogonality, while the zero vector contributes $64$. If $a,b$ are the numbers with positive and negative sum, then $a+b=64$ and $8(a-b)=64$, giving $a=36$ and $b=28$ independently of the reference refinement.

Formula (9) of this review fixes the sign direction: the larger weight-six multiplicity corresponds to the negative Gauss sum. Therefore each anisotropic flux has probability $28/64$ of the larger value when the actual coherent choice is uniformly distributed. Linearity of expectation does not require independence of the fluxes and gives exactly $120\cdot28/64=105/2$ for the actual integer count $N_+(c)$.

An integer-valued constant cannot have this nonintegral mean. Thus at least two actual coherent choices have different $N_+$, and formal-theorem display (16), whose coefficient $14928$ is nonzero, gives different weight-six dimensions. Their central charges are the same, so their VOA characters differ. No arbitrary sign pattern or count is claimed realizable, and no pairwise distinctness claim is made for all $2^{28}$ choices.

The only editorial point reported to the author was that the phrase “larger sector dimension in (15)” should refer to the larger value obtained from (11) and (15); (15) itself lists the two Fock coefficients and the untwisted dimension. The author made that exact correction, and its saved text was verified. No mathematical correction was required or made. The new corollary requires no further phase normalization, extension theorem, numerical calculation, or physical premise beyond the already reviewed actual family. The complete seventeen-display gate is PASS with no outstanding correction; this review is frozen after its final full read.
