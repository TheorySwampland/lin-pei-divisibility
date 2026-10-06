# Tensor-square radical parity audit

Verdict: **PASS**. The [candidate](framed-tensor-radical-candidate-2026-10-06.md) correctly proves that an actual strongly rational holomorphic framed VOA $V$ of central charge $24n$ satisfies

\[
\operatorname{rad}_2(D)\ne D
\quad\Longrightarrow\quad
6\mid\dim V_n.
\tag{1}
\]

The audit reuses the committed [proper-supercode parity theorem](../work/code-nonmaximal-parity.md) in its stated scope. It checks the actual tensor VOA, the doubled critical index, the code extension, and the parity transfer separately. No computation was needed, and no canonical file was changed.

## Radical identification

The candidate defines the set

\[
\operatorname{rad}_2(D)
=\{x:|xd|\equiv0\pmod4\text{ for every }d\in D\}.
\tag{2}
\]

In [Betsumiya–Munemasa, Definition 2](https://arxiv.org/html/1012.4134), the doubly even radical consists of $x\in D^\perp$ for which $B(d,x)=|dx|/2\bmod2$ vanishes for all $d\in D$. These conditions are exactly (2): divisibility by four already implies membership in $D^\perp$. Their statement that the radical need not be linear is relevant here; the proof uses only an individual member of this set.

Since $\mathbf1\in D$, equation (2) implies $4\mid|x|$. Also, for $a,d\in D$,

\[
2|ad|=|a|+|d|-|a+d|\equiv0\pmod8,
\]

so $D\subseteq\operatorname{rad}_2(D)$. Consequently inequality in (1) really supplies an element outside $D$; no unstated inclusion is required.

## Proper code extension

Choose $x\in\operatorname{rad}_2(D)\setminus D$ and set $\widehat x=(x,x)$. Then $|\widehat x|=2|x|$ is divisible by eight. For $y=(d,e)\in D\oplus D$,

\[
|y\widehat x|=|dx|+|ex|\equiv0\pmod4.
\]

It follows directly that

\[
|y+\widehat x|
=|y|+|\widehat x|-2|y\widehat x|
\equiv0\pmod8.
\tag{3}
\]

The binary linear span

\[
D^+=(D\oplus D)+\langle\widehat x\rangle
\]

is the union of the two cosets covered by (3), so every word has weight divisible by eight. Moreover, $\widehat x\notin D\oplus D$ because $x\notin D$. Thus $D^+$ is a proper triply even supercode of the required same length $96n$. No linearity of $\operatorname{rad}_2(D)$, and no claim that all its elements can be adjoined simultaneously, enters this argument.

The verification uses the radical condition for every word of $D$, not merely for a chosen generator set. This is why no separate triple-intersection hypothesis is missing from (3).

## Actual tensor application

The tensor product $W=V\otimes V$ is an actual strongly rational holomorphic framed VOA. The concatenated tensor frame has structure codes

\[
(D^\perp\oplus D^\perp,\ D\oplus D).
\]

Indeed its support sector at $(d,e)$ is the nonzero tensor product $V^d\otimes V^e$, and these are exactly its support sectors. Its central charge and frame length are

\[
c_W=48n=24(2n),\qquad r_W=96n=48(2n).
\tag{4}
\]

Therefore the critical grade for the committed nonmaximal theorem is $2n$, not $n$. Applying that theorem to $W$ and the proper supercode from (3) gives

\[
6\mid\dim W_{2n}.
\tag{5}
\]

This application does not require the actual $W$ to extend to $D^+$ or its extension datum to extend. The committed theorem explicitly removes those requirements by its actual-anchor and relative-parity argument.

## Critical coefficient transfer

Write $d_j=\dim V_j$. CFT type gives the usual grading by nonnegative integers, so

\[
\dim W_{2n}
=\sum_{j=0}^{2n}d_jd_{2n-j}
=d_n^2+2\sum_{j=0}^{n-1}d_jd_{2n-j}.
\tag{6}
\]

The only fixed index under $j\mapsto2n-j$ is $j=n$. Reducing (6) modulo two gives $\dim W_{2n}\equiv d_n^2\equiv d_n\pmod2$. Equation (5) therefore proves $2\mid d_n$. The already established framed factor of three applies to the original $V$, giving (1).

No superdimension, signed tensor permutation, or orbifold of the tensor product is being used: (6) is an identity of ordinary graded dimensions.

## Maximality and scope

Ordinary maximality of a triply even code is equality with its *triply even* radical, as stated in [Betsumiya–Munemasa, Lemma 8](https://arxiv.org/html/1012.4134). Under the all-one hypothesis that radical is

\[
\{x\in\operatorname{rad}_2(D):|x|\equiv0\pmod8\}.
\]

If $D$ is maximal and $x\in\operatorname{rad}_2(D)\setminus D$, then $|x|\equiv4\pmod8$: weight zero modulo eight would make $D+\langle x\rangle$ a proper triply even supercode by the same weight identity. Doubling $x$ removes precisely this weight obstruction. Thus the candidate includes the advertised maximal-code case, without asserting that such a radical word exists for every maximal code.

For any actual $V$ with odd $\dim V_n$, applying (1) to each frame separately would force $\operatorname{rad}_2(D)=D$ in every frame. This is a necessary condition, not a construction of an odd example or a sufficiency assertion.

The conclusion is six-divisibility. It proves the Lin–Pei target when $n$ is even, using the same parameter convention as the committed theorem. For odd $n$, it leaves the extra factor of two unresolved. Formula (6) is not a modulo-four transfer of $\dim V_n$: its off-diagonal sum can contribute two modulo four, and even the square $d_n^2\bmod4$ distinguishes only the parity of $d_n$.

No correction to the candidate is required. The result is ready for a canonical write-up with these scope boundaries retained.
