# Parity from a proper triply even supercode

The full [entry](../ENTRY.md), [problem](../input/problem.md), and Markdown style skill were read. This note combines the passed [actual code realization](framed-clifford-phase.md#explicit-singular-section), [even-coset orbifold construction](framed-orbifold.md#one-reduction-step), and [fixed-code relative parity](code-relative-parity.md) in a new direction. It constructs an even critical anchor without requiring the given VOA to extend to a larger support code.

## Result

Let $V$ be an actual strongly rational holomorphic framed VOA of central charge $24n$, with support code $D\subset\mathbb F_2^{48n}$. If $D$ is properly contained in a triply even code of the same length, then

\[
\boxed{6\mid\dim V_n.}
\tag{1}
\]

There is no bound on $\dim D$. In particular, this proves the full Lin–Pei target for these codes when $n$ is even. For odd $n$, a further factor of two remains necessary. The general framed critical-evenness problem consequently reduces to maximal triply even support codes containing the all-one word.

## Actual anchor

Choose a word $\alpha\notin D$ such that

\[
D^+=D+\langle\alpha\rangle
\]

is triply even. Since $\mathbf1\in D$, the explicit Clifford realization applies to $D^+$ and supplies an actual strongly rational holomorphic framed VOA $X$ with structure codes

\[
(C^+,D^+),\qquad C^+=(D^+)^\perp.
\]

Choose $\delta\in\mathbb F_2^{48n}$ with

\[
\langle\delta,D\rangle=0,
\qquad \langle\delta,\alpha\rangle=1.
\tag{2}
\]

Binary duality supplies such a word. It is even because $\mathbf1\in D$, and it lies outside $C^+$. Hence $g=\tau_\delta$ is a nontrivial Miyamoto involution of $X$. Equation (2) gives

\[
D^+\cap\delta^\perp=D,
\qquad C^++\langle\delta\rangle=D^\perp=:C.
\tag{3}
\]

The second equality follows by containment and dimension. Apply the actual even-coset enlargement theorem to the fixed algebra

\[
A=X^g=\bigoplus_{\beta\in D}X^\beta.
\]

Writing $J_\delta=M_{C^+}(0,\delta)$, the resulting VOA is

\[
\boxed{
W=\bigoplus_{\beta\in D}
\left(X^\beta\oplus J_\delta\boxtimes_{V_{C^+}}X^\beta\right).}
\tag{4}
\]

Its structure codes are exactly $(C,D)$. More explicitly, the induced $g$-twisted module has the same fused summands indexed by all $\beta\in D^+$. Their conformal weights lie in $\mathbb Z+\langle\delta,\beta\rangle/2$ because $\delta$ is even. Its integral part is therefore indexed by $D$, so (4) is the ordinary type-zero orbifold $X^g\oplus X(g)_{\mathbb Z}$.

The twisted module has positive lowest weight. Every nonzero-support summand has positive Ising ground weight; the support-zero summand is the nontrivial even code coset $\delta+C^+$ and cannot contain the vacuum. The passed extension theorem therefore gives strong rationality, holomorphicity, and central charge $24n$ for $W$, with all hypotheses needed for the involution congruence.

## Critical parity

Put

\[
d_X=\dim X_n,
\qquad e_\delta=\dim(X_n)^{g=-1}.
\]

For coordinate $i$, let $a_i$ denote the critical dimension of the sectors whose support contains $i$. The [individual Ising trace](framed-arithmetic.md#ising-trace) gives

\[
3a_i\equiv d_X\pmod{24},
\qquad 3\mid d_X.
\]

The indicator of an odd number of negative signs is the sum of their indicators modulo two. Thus

\[
e_\delta
\equiv\sum_i\delta_i a_i
\equiv\operatorname{wt}(\delta)\,d_X/3
\equiv0\pmod2.
\tag{5}
\]

Apply the [actual involution congruence](involution-route.md) in the forward direction (4):

\[
\dim W_n\equiv2d_X-3e_\delta\equiv0\pmod2.
\tag{6}
\]

This produces an even critical anchor without any assumption on the parity of $d_X$. In particular, no reverse transfer or cancellation of a factor of two is used.

Both $W$ and the given $V$ have structure codes $(C,D)$. Identify their code algebras with the code VOA $V_C$; the standard rescaling equivalence of code-algebra multiplication is included in the passed Clifford construction. The unrestricted relative-parity theorem then gives

\[
\dim V_n\equiv\dim W_n\equiv0\pmod2.
\]

Together with the factor of three already proved for every framed VOA, this proves (1).

## Boundary

The construction realizes one extension for $D^+$ and one even anchor for $D$. It does not assert that the original $V$ embeds in $X$, that its chosen module section extends to $D^+$, or that it equals $W$. Relative parity is what removes those requirements.

Equation (6) provides no critical residue modulo four. A proper supercode therefore settles critical evenness, but by itself does not settle the extra factor required at odd $n$. Maximality is necessary for an unresolved parity example; it is not asserted to be sufficient for one.

## Review

An independent review of the derivation passed the forward orbifold direction, exact structure codes, positivity and type, and transfer to every actual extension with the original code. The supervising reader independently checked the same argument against the passed source theorems. A separate full saved-file review, with a second focused reader concurring, passed every step and both the even-parameter conclusion and the odd-parameter boundary. Final review status: **PASS**. The result uses the established theorems in their recorded scope and requires no finite computation.
