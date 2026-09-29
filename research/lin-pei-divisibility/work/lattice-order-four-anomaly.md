# Order-four anomaly diagnostic

The full [entry](../ENTRY.md) and [fixed problem](../input/problem.md) were read, and the Markdown skill is applied. This example tests a stronger intermediate divisibility statement arising in the order-four investigation. It is not a counterexample to Lin–Pei.

## Result

There is an explicit positive definite even unimodular lattice \(L\) of rank 24 with root system \(A_2^{12}\) and a fixed-point-free fourvolution \(\nu\), meaning \(\nu^2=-1\). Its standard lift \(g\) has order four and type two. The square \(\sigma=g^2\) has order two and type zero, and its actual canonical holomorphic orbifold \(U\) satisfies

\[
\boxed{\dim U_1=36.}
\]

Thus the stronger statement \(24\mid\dim U_1\) fails if the type-zero assumption on the order-four automorphism \(g\) is omitted. The original Lin–Pei requirement is \(12\mid\dim U_1\), which holds.

In the notation of the residual parity investigation,

\[
z=\operatorname{CT}Z_L=96,\qquad
b=\operatorname{CT}T(0,\sigma)=-24,\qquad
z+b=72\equiv8\pmod{16}.
\tag{1}
\]

Every construction and sign below is explicit; no assertion about a lift in the abstract group \(2.M_{12}\) is needed.

## Explicit glue code

Let

\[
C=\begin{pmatrix}
0&1&1&1&1&1\\
1&0&1&-1&-1&1\\
1&1&0&1&-1&-1\\
1&-1&1&0&1&-1\\
1&-1&-1&1&0&1\\
1&1&-1&-1&1&0
\end{pmatrix}.
\]

Direct multiplication gives \(C^T=C\) and \(C^2=5I_6\). Over \(\mathbb F_3\), define

\[
\mathcal C=\{(a,aC):a\in\mathbb F_3^6\}\subset\mathbb F_3^{12}.
\]

The generator matrix \([I_6\mid C]\) has rank six and

\[
[I_6\mid C][I_6\mid C]^T=I_6+C^2\equiv0\pmod3.
\]

Hence \(\mathcal C\) is self-dual. Its exact Hamming-weight distribution is

\[
1+264X^6+440X^9+24X^{12}.
\tag{2}
\]

The following standard-library Python calculation verifies the matrix identity, exhausts all \(3^6=729\) words, checks (2), and verifies the required signed permutation. It can be executed with \(\texttt{uv run python}\); no coding-theory library or convention is used.

```python
from collections import Counter
from itertools import product

C = [
    [0, 1, 1, 1, 1, 1],
    [1, 0, 1, -1, -1, 1],
    [1, 1, 0, 1, -1, -1],
    [1, -1, 1, 0, 1, -1],
    [1, -1, -1, 1, 0, 1],
    [1, 1, -1, -1, 1, 0],
]
assert all(C[i][j] == C[j][i] for i in range(6) for j in range(6))
assert all(
    sum(C[i][k] * C[k][j] for k in range(6)) == (5 if i == j else 0)
    for i in range(6) for j in range(6)
)
code = {
    a + tuple(sum(a[i] * C[i][j] for i in range(6)) % 3 for j in range(6))
    for a in product(range(3), repeat=6)
}
assert len(code) == 729
weight = Counter(sum(x != 0 for x in word) for word in code)
assert weight == {0: 1, 6: 264, 9: 440, 12: 24}
assert all(tuple(-x % 3 for x in word[6:]) + word[:6] in code for word in code)
print(dict(sorted(weight.items())))
```

## Even unimodular lattice and fourvolution

Realize \(A_2\) as \(\{(x_1,x_2,x_3)\in\mathbb Z^3:x_1+x_2+x_3=0\}\) with its ordinary Euclidean form. Its discriminant group is \(\mathbb Z/3\mathbb Z\), and each nonzero discriminant class has minimum norm \(2/3\), represented by a permutation of \((2,-1,-1)/3\) or its negative. The norm modulo \(2\mathbb Z\) is \(2/3\) in either nonzero class.

Define

\[
L=\{x\in(A_2^*)^{12}:x\bmod A_2^{12}\in\mathcal C\}.
\]

Self-orthogonality of the code makes this an integral lattice. Every codeword has weight divisible by three, so its discriminant norm \(2\operatorname{wt}(c)/3\) is even; thus \(L\) is even. Its index over \(A_2^{12}\) is \(3^6\), giving

\[
\det L=\frac{3^{12}}{(3^6)^2}=1.
\]

It is positive definite of rank 24. Every nontrivial glue word has weight at least six, so every new vector has norm at least

\[
6\cdot\frac23=4.
\]

Consequently all roots already belong to \(A_2^{12}\), and their number is \(12\cdot6=72\).

Write the twelve factors in two blocks of six and define

\[
\nu(x,y)=(-y,x).
\tag{3}
\]

This is an isometry of \((A_2^*)^{12}\). On codewords it acts as

\[
(a,aC)\longmapsto(-aC,a).
\]

Since \(C^2\equiv-I\pmod3\), the latter word is \((a',a'C)\) with \(a'=-aC\). Thus \(\nu\) preserves the glue and restricts to an isometry of \(L\). Equation (3) gives \(\nu^2=-1\), so it is a fixed-point-free isometry of exact order four. Its eigenvalue multiplicities are \((r,t,s,s)=(0,0,12,12)\).

## Lift order and type

For a standard lift, [Gemünden–Keller, Theorem 3.3, equation (11)](https://arxiv.org/html/1802.10581v1#S3.SS2) gives

\[
\widehat\nu^{\,4}e^\lambda
=(-1)^{B(\lambda,\nu^2\lambda)}e^\lambda
=(-1)^{-B(\lambda,\lambda)}e^\lambda
=e^\lambda.
\]

Its image on the Heisenberg space has order four, so \(g=\widehat\nu\) has exact order four. There is no fixed momentum space. The oscillator anomaly, equivalently the conformal-weight formula in the same source's Theorem 3.8, gives

\[
\rho_g=\frac{3s}{32}=\frac98,
\qquad
\operatorname{type}(g)=16\rho_g\pmod4=2.
\tag{4}
\]

Accordingly this example cannot be used as a type-zero order-four input.

Its square \(\sigma=g^2\) lifts lattice inversion. Since inversion has no fixed lattice, this is a standard lift; alternatively every lift of inversion is standard by the definition. It has order two and

\[
\rho_\sigma=\frac{24}{16}=\frac32,
\qquad
\operatorname{type}(\sigma)=4\rho_\sigma\pmod2=0.
\tag{5}
\]

All nonvacuum untwisted sectors and the nontrivial twisted sector have positive conformal weight. Therefore [EMS, Theorem 5.16](https://arxiv.org/html/1507.08142v3#S5) constructs the actual canonical extension \(U=V_L^{\operatorname{orb}(\sigma)}\), strongly rational and holomorphic of central charge 24.

## Exact weight-one dimension

The weight-one space of \(V_L\) consists of 24 Heisenberg currents and 72 root states. Thus

\[
z=\dim(V_L)_1=24+72=96.
\]

Inversion acts as minus the identity on the Heisenberg space. It exchanges the two root states for each pair \(\{\alpha,-\alpha\}\), so every such pair contributes zero to the trace and one to the invariant dimension. This is independent of the choice of signs in the lift: its square is the identity on each exchanged pair. Therefore

\[
b=\operatorname{Tr}_{(V_L)_1}\sigma=-24,
\qquad
\dim((V_L)_1)^\sigma=\frac{z+b}{2}=36.
\]

By (5), the full twisted module has no weight-one states, so its character constant coefficient is zero. The canonical extension adds none at this grade, giving \(\dim U_1=36\) exactly.

This verifies (1) and the claimed diagnostic. The failure concerns a strengthened intermediate divisibility statement without the order-four type-zero condition; the actual VOA \(U\) obeys the original conjecture.

## Independent review

The conference matrix, all 729 codewords and the block-swap action were checked by exact integer and mod-three computation. The `local_smith` agent independently verified the same code and a different signed permutation whose square is minus the identity. The `kernel_jump_review` agent executed the embedded code and independently checked the complete lattice construction, absence of new roots, both lift orders and types, positivity, and the weight-one calculation. Its focused review passed. The parent agent also independently read and passed the full construction.
