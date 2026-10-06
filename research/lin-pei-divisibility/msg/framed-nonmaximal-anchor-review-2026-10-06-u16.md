# Nonmaximal-code anchor review

The proposed [proper-supercode anchor](framed-nonmaximal-anchor-2026-10-06.md) passes independent review. The direction of the actual orbifold and its resulting structure codes are correct. This review reuses the passed realization, even-coset enlargement, involution congruence, and unrestricted relative-parity theorems; no existing proof has been reopened or changed.

## Actual construction

Let $D$ be a proper subcode of some triply even code of the same length. Choose $\alpha$ in the larger code but outside $D$. Then $D^+=D+\langle\alpha\rangle$ is itself triply even and has codimension one over $D$. It still contains $\mathbf1$ and has length $48n$, so the passed realization theorem applies and produces an actual strongly rational holomorphic framed VOA $X$ with

\[
C^+=(D^+)^\perp,
\qquad \text{support code }D^+.
\]

Choose $\delta$ annihilating $D$ and pairing to one with $\alpha$. Binary duality supplies such a word. It lies outside $C^+$, so $g=\tau_\delta$ is nontrivial on $X$. Since $\mathbf1\in D$, it has even weight. In particular,

\[
D^+\cap\delta^\perp=D,
\qquad C^++\langle\delta\rangle=D^\perp=:C.
\tag{1}
\]

The second equality follows both by containment and by dimensions: its left side is contained in $D^\perp$ and has dimension $\dim C^++1=48n-\dim D$.

Apply the passed [actual even-coset enlargement](../work/framed-orbifold.md#one-reduction-step) to this particular $X$. Its fixed algebra is

\[
A=X^g=\bigoplus_{\beta\in D}X^\beta.
\]

With $J_\delta=M_{C^+}(0,\delta)$, the resulting actual VOA is

\[
\boxed{
W=\bigoplus_{\beta\in D}
\left(X^\beta\oplus J_\delta\boxtimes_{V_{C^+}}X^\beta\right).}
\tag{2}
\]

This is induction from $V_{C^+}$ to $V_C$. Its structure codes are exactly $(C,D)$ by the code-enlargement theorem and (1). In particular the support code drops to $D$; it does not remain $D^+$ as in the different odd-coset transvection construction.

For clarity, the entire induced $g$-twisted module has summands $J_\delta\boxtimes X^\beta$ for $\beta\in D^+$. Since $\delta$ is even, their conformal weights lie in

\[
\mathbb Z+\frac{\langle\delta,\beta\rangle}{2}.
\]

Thus the integral part is indexed precisely by $D$, and (2) is the ordinary type-zero orbifold $A\oplus X(g)_{\mathbb Z}$. Positivity also holds in the required direction. Every nonzero-support summand has positive Ising ground weight; the support-zero summand is the nontrivial even coset $\delta+C^+$, which does not contain zero. Hence the twisted module has positive lowest weight. The passed extension theorem gives strong rationality, holomorphicity, and central charge $24n$ for $W$.

## Arithmetic direction

Put $d_X=\dim X_n$ and $e_\delta=\dim(X_n)^{g=-1}$. The individual Ising congruence gives

\[
e_\delta\equiv\operatorname{wt}(\delta)\,d_X/3=0\pmod2,
\]

where the division by three is legitimate by the already proved framed factor of three. This is used only at the critical grade $n$.

The actual involution congruence applies to the forward construction (2):

\[
\dim W_n\equiv2d_X-3e_\delta\pmod{24}.
\]

Its reduction modulo two proves that $W$ is an even critical anchor. No parity assumption on $d_X$ is required. There is no reversal of the congruence or cancellation of a factor of two.

Now identify the code algebra of $W$ with that of any given actual holomorphic framed VOA $V$ having support code $D$. Both are copies of the code VOA $V_C$ with $C=D^\perp$; the actual code algebra is determined by this code up to the standard rescaling equivalence already used in the passed Clifford construction. The [unrestricted fixed-code relative-parity theorem](../work/code-relative-parity.md#result) then gives

\[
\dim V_n\equiv\dim W_n\equiv0\pmod2.
\]

Combining with the framed factor of three proves the proposed six-divisibility conclusion.

## Verdict and boundary

The claim is valid: the unproved even-critical-dimension question reduces to maximal triply even support codes of length $48n$ containing $\mathbf1$. The construction needs only one realized extension for $D^+$ and one even anchor for $D$. It does not assert that the given $V$ embeds in $X$, extends to $D^+$, or equals the constructed $W$.

The argument establishes parity and six-divisibility. It supplies no critical residue modulo four for the anchor, so the stated limitation for odd $n$ is necessary. No correction to the proposed proof is required.
