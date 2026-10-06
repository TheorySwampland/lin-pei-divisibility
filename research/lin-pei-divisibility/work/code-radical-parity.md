# Critical parity from the doubly even radical

The full [entry](../ENTRY.md), [problem](../input/problem.md), and Markdown style skill were read. Applying the [proper-supercode parity theorem](code-nonmaximal-parity.md) to the actual tensor square gives a stronger code criterion. It requires no new extension theorem or character calculation.

## Result

Let $V$ be an actual strongly rational holomorphic framed VOA of central charge $24n$, with support code $D\subset\mathbb F_2^{48n}$. Define its doubly even radical by

\[
\operatorname{rad}_2(D)
=\{x\in\mathbb F_2^{48n}:|xd|\equiv0\pmod4\text{ for every }d\in D\}.
\tag{1}
\]

Here $xd$ is coordinatewise multiplication. Then

\[
\boxed{\operatorname{rad}_2(D)\ne D
\quad\Longrightarrow\quad6\mid\dim V_n.}
\tag{2}
\]

The condition need hold for only one frame. In particular, any remaining odd critical dimension would require $\operatorname{rad}_2(D)=D$ in every frame. This is stronger than maximality among triply even codes. As before, six-divisibility proves the full Lin–Pei target for even $n$, while odd $n$ still requires one more factor of two.

## Radical and maximality

The definition in (1) agrees with the doubly even radical of [Betsumiya–Munemasa, *On triply even binary codes*, Section 2](https://arxiv.org/html/1012.4134). It is a set; linearity is not assumed. The condition in (1) already implies $x\in D^\perp$. Since $\mathbf1\in D$, it also gives $|x|\equiv0\pmod4$. Triply evenness gives $|de|\equiv0\pmod4$ for all $d,e\in D$, so

\[
D\subseteq\operatorname{rad}_2(D).
\tag{3}
\]

A word $x$ generates a triply even enlargement $D+\langle x\rangle$ exactly when

\[
x\in\operatorname{rad}_2(D),
\qquad |x|\equiv0\pmod8.
\tag{4}
\]

This follows directly from $|d+x|=|d|+|x|-2|dx|$. Consequently equality in (3) implies maximality. A maximal $D$ could still have a radical word outside $D$ of weight four modulo eight; the proof below covers that possibility too. No assertion of its existence for an arbitrary maximal code is made.

## Tensor square

Choose $x\in\operatorname{rad}_2(D)\setminus D$. The word $\widehat x=(x,x)$ of length $96n$ has weight divisible by eight. For every $(d,e)\in D\oplus D$,

\[
|\widehat x(d,e)|=|xd|+|xe|\equiv0\pmod4.
\]

Equation (4), applied at this doubled length, shows that

\[
\widehat D=(D\oplus D)+\langle(x,x)\rangle
\tag{5}
\]

is triply even. The enlargement is proper because $x\notin D$.

The actual tensor VOA $V\otimes V$ is strongly rational, holomorphic, and framed, with central charge $48n$ and support code $D\oplus D$. The nonmaximal-code theorem applied to (5) therefore gives

\[
\dim(V\otimes V)_{2n}\equiv0\pmod2.
\tag{6}
\]

The critical grade is $2n$, since the tensor VOA has central charge $24(2n)$. Put $d_j=\dim V_j$. Its ordinary tensor grading gives

\[
\begin{aligned}
\dim(V\otimes V)_{2n}
&=\sum_{j=0}^{2n}d_jd_{2n-j}\\
&=d_n^2+2\sum_{j=0}^{n-1}d_jd_{2n-j}\\
&\equiv d_n\pmod2.
\end{aligned}
\tag{7}
\]

Combining (6)–(7) proves evenness of $d_n$. The framed factor of three then proves (2). Every VOA used in this argument is actual: the only new object is the ordinary tensor product, and the supercode anchor theorem already supplies the comparison extension.

There is an exact code interpretation of the criterion:

\[
\boxed{D\oplus D\text{ is maximal triply even}
\quad\Longleftrightarrow\quad\operatorname{rad}_2(D)=D.}
\tag{8}
\]

One direction is (5). For the other, if a word $(x,y)$ belongs to any triply even supercode of $D\oplus D$, its intersections with $(d,0)$ and $(0,d)$ have weights divisible by four. Hence $x,y\in\operatorname{rad}_2(D)$. If this radical equals $D$, the word already lies in $D\oplus D$, ruling out a proper enlargement.

## Boundary and review

Equation (7) is a parity identity. Evenness of its left side gives no divisibility by four for $d_n$, since its paired off-diagonal terms carry only a factor of two. This note therefore supplies no missing odd-parameter factor and no family-wide residue modulo four.

An independent derivation audit passed the radical definition, proper diagonal enlargement, actual tensor scope, critical grade, and parity extraction. The same reader then passed the complete saved file and independently reconstructed both directions of the exact code equivalence (8), including exclusion of arbitrary proper supercodes. The supervising reader checked the full argument and its parity-only scope. Final review status: **PASS**. No finite computation or classification assertion is needed.
