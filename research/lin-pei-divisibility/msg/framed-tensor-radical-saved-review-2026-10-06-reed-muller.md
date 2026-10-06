# Saved tensor-radical theorem audit

Verdict: **PASS** for the complete saved [code-radical-parity.md](../work/code-radical-parity.md), including the new exact maximality equivalence in equation (8). No mathematical correction is required.

The full file was read against the [passed derivation audit](framed-tensor-radical-review-2026-10-06-reed-muller.md) and the committed [proper-supercode parity theorem](../work/code-nonmaximal-parity.md). The primary radical definition and maximality distinction were checked in that derivation audit against [Betsumiya–Munemasa, Definition 2 and Lemma 8](https://arxiv.org/html/1012.4134).

## Exact code equivalence

Throughout, $D$ is triply even and contains the all-one word, as every support code in this theorem does. Thus $D\subseteq\operatorname{rad}_2(D)$ and every radical word has weight divisible by four.

Suppose first that $D\oplus D$ is maximal triply even. If $\operatorname{rad}_2(D)\ne D$, choose $x$ in the difference. The saved equation (5) constructs the proper triply even supercode

\[
(D\oplus D)+\langle(x,x)\rangle,
\]

contradicting maximality. Therefore $\operatorname{rad}_2(D)=D$.

Conversely, suppose $\operatorname{rad}_2(D)=D$ and let $E$ be any triply even supercode of $D\oplus D$. For every $(x,y)\in E$ and $d\in D$, the words $(x,y)$, $(d,0)$, and $(x+d,y)$ all belong to $E$. Their weights are divisible by eight, so the weight identity gives

\[
2|xd|=|(x,y)|+|(d,0)|-|(x+d,y)|\equiv0\pmod8.
\]

Hence $4\mid|xd|$. Using $(0,d)$ in the same way gives $4\mid|yd|$. These statements hold for every $d\in D$, so $x,y\in\operatorname{rad}_2(D)=D$. Thus every word of $E$ lies in $D\oplus D$, forcing equality. This proves maximality and establishes both directions of the saved equivalence.

This reverse argument does not require linearity of the radical, a choice of generators for $E$, or a decomposition of its new words. It excludes every proper triply even supercode.

## Full-file verification

* Equations (1)–(4) use the correct doubly even radical and the exact criterion for adjoining one triply even word. The all-one hypothesis supplies the weight-divisibility needed by diagonal doubling.
* The diagonal word is outside $D\oplus D$ exactly as required for the nonmaximal theorem. The constructed supercode has the same length as the tensor frame.
* The actual $V\otimes V$ is strongly rational, holomorphic, and framed, with support code $D\oplus D$, central charge $48n$, and critical grade $2n$. The committed theorem applies to this actual VOA without extending its chosen extension datum.
* Equation (7) pairs the summands at indices $j$ and $2n-j$, leaving only $d_n^2$ unpaired. Its parity is $d_n$, proving evenness of the original critical dimension. The original framed factor of three then supplies six-divisibility.
* The result needs the radical inequality in only one frame. Its contrapositive correctly forces radical equality in every frame of a hypothetical VOA with odd critical dimension.
* The discussion of maximal $D$ is conditional: any radical word outside such a $D$ must have weight four modulo eight. The saved note makes no universal existence claim for that case.
* The even-parameter Lin–Pei consequence and the remaining odd-parameter factor are stated correctly. Neither equation (7) nor equation (8) provides a modulo-four transfer.

The saved theorem preserves the actual-VOA scope and does not replace the original VOA with an arbitrary realization of its codes. The distinction between ordinary code maximality and maximality of its tensor-square support code is explicit and correct.

No script, finite enumeration, canonical edit, or new classification assertion was needed. The full saved file is ready to mark reviewed.
