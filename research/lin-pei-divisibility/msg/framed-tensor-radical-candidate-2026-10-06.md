# Tensor square and the doubly even radical

The committed [proper-supercode parity theorem](../work/code-nonmaximal-parity.md) gives a further candidate reduction by applying it to the tensor square of the given VOA. Please independently audit this short argument before a canonical write-up.

For a triply even $D\subset\mathbb F_2^{48n}$ containing $\mathbf1$, define the set

\[
\operatorname{rad}_2(D)
=\{x\in\mathbb F_2^{48n}: |xd|\equiv0\pmod4\text{ for every }d\in D\}.
\]

This is the doubly even radical used by Betsumiya–Munemasa; it is not assumed to be a vector space. Since $\mathbf1\in D$, every member has weight divisible by four. Triply evenness gives $D\subseteq\operatorname{rad}_2(D)$.

Suppose $x\in\operatorname{rad}_2(D)\setminus D$. Then the length-$96n$ word $\widehat x=(x,x)$ has weight divisible by eight. For every $(d,e)\in D\oplus D$,

\[
|\widehat x(d,e)|=|xd|+|xe|\equiv0\pmod4.
\]

The ordinary binary weight-addition identity therefore proves that

\[
(D\oplus D)+\langle(x,x)\rangle
\]

is a proper triply even supercode of $D\oplus D$. The actual tensor VOA $V\otimes V$ has that original support code and central charge $48n$, so the nonmaximal theorem gives evenness of its critical space at grade $2n$.

Writing $d_j=\dim V_j$, the ordinary tensor grading gives

\[
\dim(V\otimes V)_{2n}
=d_n^2+2\sum_{j=0}^{n-1}d_jd_{2n-j}
\equiv d_n\pmod2.
\]

Hence $\operatorname{rad}_2(D)\ne D$ implies $6\mid\dim V_n$, including the case where $D$ itself is maximal triply even but admits a radical word of weight four modulo eight. Equivalently, an unresolved odd critical dimension would require $\operatorname{rad}_2(D)=D$ in every frame. This still does not give the missing factor four for odd $n$.

For the algebraic terminology and maximality boundary see [Betsumiya–Munemasa, *On triply even binary codes*, Section 2](https://arxiv.org/html/1012.4134): its radicals need not be linear. A focused review should confirm the tensor critical index and that no inference of modulo-four transfer is inserted. No script or new classification claim is required.
