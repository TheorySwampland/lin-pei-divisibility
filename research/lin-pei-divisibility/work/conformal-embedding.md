# Conformal embedding

The sufficient \(3A\)-factor theorem in [conformal-factor.md](conformal-factor.md) cannot become a universal proof merely by forcing that factor to exist. There are actual strongly rational holomorphic VOAs in the target class with the following properties:

* At central charge 48, there is a VOA with \(V_1=0\) whose every weight-two Virasoro vector has integer central charge. It has no grading-preserving Ising, \(W(6/7)\), or \(U_{3A}\) subVOA.
* At central charge 192, there is a framed VOA with \(V_1=0\) and no grading-preserving \(U_{3A}\) subVOA. The argument does not exclude a standalone \(W(6/7)\) factor in this example.

These are counterexamples to proposed factor-existence statements, not counterexamples to Lin–Pei divisibility. Both constructions and the exclusion arguments passed a focused independent review. This note also records what Ising-pair classification and unitarity do supply, and why the code sector alone cannot produce \(3A\).

## Lattice obstruction

Choose a positive definite even unimodular lattice \(L\) of rank 48 and minimum squared norm 6. Such lattices actually exist: [Nebe, A fourth extremal even unimodular lattice of dimension 48](https://arxiv.org/html/1312.3780), Theorem 3.2, constructs one explicitly. Its introduction gives the extremal bound \(2+2\lfloor48/24\rfloor=6\).

Let \(\theta\) be the standard lift of the lattice isometry \(-1\), and take the canonical order-two orbifold

\[
W=V_L^+\oplus V_L(\theta)_{\mathbb Z},
\tag{1}
\]

where the second summand is the integral-weight part of the unique twisted module. Its twisted ground weight is

\[
\rho_\theta=\frac{48}{16}=3.
\tag{2}
\]

The lattice twisted-module formula and the cyclic extension theorem of [van Ekeren–Möller–Scheithauer, Construction and classification of holomorphic vertex operator algebras](https://arxiv.org/html/1507.08142), Theorems 7.6 and 5.16, apply. The lift has type zero. The three nonvacuum fixed-point modules have positive lowest weights: the untwisted odd part starts at 1, and the two twisted parts start at 3 and \(7/2\). Thus (1) is an actual strongly rational holomorphic VOA of central charge 48.

Put \(\mathfrak h=\mathbb C\otimes_{\mathbb Z}L\). No nonzero lattice momentum contributes below weight 3, because \((\alpha,\alpha)/2\geq3\). No twisted vector contributes below weight 3 either. Finally, the Heisenberg vectors \(h(-1)\mathbf1\) and \(h(-2)\mathbf1\) are odd under \(\theta\), whereas quadratic vectors \(h(-1)k(-1)\mathbf1\) are even. Therefore

\[
W_1=0,\qquad
W_2=\operatorname{Sym}^2(\mathfrak h),
\qquad
\dim W_2=\frac{48\cdot49}{2}=1176.
\tag{3}
\]

This completely determines all possible weight-two Virasoro vectors, not just those coming from a selected real form.

Choose an orthonormal complex basis \(h_1,\ldots,h_{48}\) of \(\mathfrak h\). For a symmetric complex matrix \(A\), define

\[
q(A)=\frac12\sum_{i,j}A_{ij}h_i(-1)h_j(-1)\mathbf1.
\tag{4}
\]

This identifies symmetric matrices with \(W_2\). The Heisenberg operator product, or a direct Wick calculation, gives

\[
q(A)_1q(B)=q(AB+BA),\qquad
q(A)_3q(B)=\frac12\operatorname{tr}(AB)\mathbf1.
\tag{5}
\]

Suppose \(e=q(P)\) is any Virasoro vector. Its required relation \(e_1e=2e\), together with injectivity of \(q\), implies \(P^2=P\). Hence

\[
\frac{c_e}{2}\mathbf1=e_3e
=\frac12\operatorname{tr}(P^2)\mathbf1,
\qquad
c_e=\operatorname{rank}P\in\{0,1,\ldots,48\}.
\tag{6}
\]

An idempotent matrix over \(\mathbb C\) is diagonalizable with eigenvalues zero and one, so no positivity assumption enters (6). This rules out central charges \(1/2\), \(4/5\), \(6/7\), and \(58/35\), among all other nonintegers. In particular, none of the corresponding factors in [conformal-factor.md](conformal-factor.md) can be grading-preservingly embedded in \(W\).

The example satisfies the required divisor: at \(n=2\), the target is 6, and \(1176=24\cdot49\). It is already covered by the lattice-orbifold route. Its role here is to establish that \(V_1=0\) does not force any of these small factors.

There is also a useful positive check within the trace method itself. For a rank-one projection \(P\), the operator \(q(P)_1\) on \(W_2\) has eigenvalues \(2,1,0\), with multiplicities \(1,47,1128\). Thus the grade-specific spectral criterion has \(M=1\), \(c_e=1\), and forces \(24\mid\dim W_2\). Its trace is \(2+47=49=1176/24\). The failure of a small-factor existence statement does not invalidate the broader grade-specific trace criterion.

The obstruction does not exclude every rational conformal factor. For any nonzero \(\alpha\in L\), the rank-one lattice fixed-point VOA \(V_{\mathbb Z\alpha}^+\) embeds in \(V_L^+\), with central charge 1 and its usual projection conformal vector. Its regularity follows, for example, from the finite-order fixed-point theorem of [Carnahan–Miyamoto, Regularity of fixed-point vertex operator subalgebras](https://arxiv.org/abs/1603.05645), applied to the regular lattice VOA. Thus even this example has rational conformal factors; their arithmetic usefulness requires a separate spectral analysis.

## Frame and unitarity

Global unitarity is not part of the problem's general hypotheses. It is, however, a theorem for framed VOAs. [Carpi–Gaudio–Giorgetti–Hillier, Haploid algebras in \(C^*\)-tensor categories and the Schellekens list](https://arxiv.org/html/2211.12790), Corollary 4.14, proves that every framed VOA is completely unitary. Their Theorem 4.7 gives a unitary extension of the chosen Ising tensor-product frame.

This removes a potential unitarity obstruction when working with a frame, but supplies no particular nonorthogonal pair. [Sakuma's 6-transposition theorem](https://arxiv.org/html/math/0608709) assumes a real VOA with a positive definite invariant bilinear form, \(V_0=\mathbb R\mathbf1\), and \(V_1=0\). For pairs in that real form it classifies the possible small dihedral Griess algebras; it does not assert that the \(3A\) case occurs. Standard frame vectors are mutually orthogonal and do not themselves form a \(3A\) pair.

In particular, the \(3A\) inner product is

\[
B(e,f)=\frac{13}{1024},
\tag{7}
\]

where \(B(e,e)=B(f,f)=1/4\). The alternative order-three case has inner product \(1/256\). Thus merely finding an order-three product of suitable involutions does not identify \(3A\); the distinction from \(3C\), and between \(\sigma\)- and \(\tau\)-involutions, matters.

## Code obstruction

Let \(C\) be an even binary code with minimum weight greater than two. There is a useful unconditional exclusion:

\[
\boxed{V_C\text{ has no grading-preserving }U_{3A}\text{ subVOA}.}
\tag{8}
\]

The necessary classification is [Lam–Sakuma–Yamauchi, Ising vectors and automorphism groups of commutant subalgebras related to root systems](https://arxiv.org/html/math/0507371), Proposition 3.8. Every Ising vector of \(V_C\) is either a coordinate frame vector \(e_i\), or lies in a Hamming subcode \(H\cong H_8\) and has the form

\[
t=\frac18\sum_{i\in S}e_i+
\frac18\sum_{\substack{\beta\in H\\\operatorname{wt}\beta=4}}
\epsilon_\beta x^\beta,
\qquad
\epsilon_\beta\in\{1,-1\},
\tag{9}
\]

with \(S=\operatorname{supp}H\); see their equation (3.6). Their normalization has \(B(e_i,e_j)=\delta_{ij}/4\), while the distinct code sectors are orthogonal and \(B(x^\beta,x^\beta)\in\{1,-1\}\), depending on the cocycle convention.

It follows that any two vectors of the form (9) satisfy

\[
B(t,t')
\in\frac{|S\cap S'|}{256}+\frac1{64}\mathbb Z
\subseteq\frac1{256}\mathbb Z.
\tag{10}
\]

Pairings with coordinate vectors are 0 or \(1/32\); pairings of coordinate vectors are 0 or \(1/4\). Thus every Ising pair in \(V_C\) has inner product in \((1/256)\mathbb Z\). The number \(13/1024\) does not belong to this group. An embedding of \(U_{3A}\) would preserve the vacuum and the third products of its distinguished Ising pair, contradicting (7). This proves (8).

This classification applies to every Ising vector of \(V_C\), not just its \(\sigma\)-type Ising vectors. No assertion that an Ising vector remains of \(\sigma\)-type after extension is being used.

Now let \(V=\bigoplus_{\alpha\in D}V^\alpha\) be a framed VOA with code sector \(V^0=V_C\), and suppose

\[
\min(C)>2,\qquad \min(D)>32.
\tag{11}
\]

Here the minimum of a nonzero code is the least nonzero Hamming weight. Every nonzero support sector has lowest weight at least \(\operatorname{wt}(\alpha)/16>2\). Hence \(V_2=(V_C)_2\). Any ambient Ising vector lies in \(V_C\), and its generated VOA lies there too. Consequently

\[
\boxed{\text{Condition (11) excludes }U_{3A}\text{ in }V.}
\tag{12}
\]

This is stronger than the observation that the selected frame contains only orthogonal pairs: it excludes all possible Ising pairs of \(3A\) type in the ambient VOA.

## Actual framed example

Let \(R=\operatorname{RM}(1,7)\) be the binary code obtained by evaluating all affine linear functions on \(\mathbb F_2^7\). It has length 128, dimension 8, and weights \(0,64,128\). Set

\[
D=R\oplus R\oplus R,\qquad C=D^\perp.
\tag{13}
\]

Then \(D\) has length 384, dimension 24, minimum 64, contains the all-one word, and is triply even. Moreover \(\min(C)=4\). To check the last claim directly, each block of \(R^\perp\) is even because \(R\) contains the all-one word. Its parity-check columns are the distinct vectors \((1,x)\), \(x\in\mathbb F_2^7\), so there is no weight-two word. The four points of an affine plane give a word of weight four.

These are realizable structure codes, not only formal code data. Remark 5.13 and Theorem 5.17 of [Lam–Yamauchi, On the structure of framed vertex operator algebras and their pointwise frame stabilizers](https://arxiv.org/html/math/0605176) say that a code of length divisible by 16, containing the all-one word and triply even, is the \(1/16\)-code of an actual holomorphic framed VOA with code sector its dual. Proposition 2.3(1) preserves rationality and \(C_2\)-cofiniteness through the simple-current extensions; the resulting holomorphic VOA is strongly rational.

Choose any such realization \(V\). It has

\[
c=\frac{384}{2}=192=24\cdot8,\qquad V_1=0.
\]

The code sector has no weight-one states and every nonzero support sector starts at weight at least 4. By (12), \(V\) contains no grading-preserving \(U_{3A}\). Therefore holomorphicity, framing, \(V_1=0\), and the available unitary structure together still do not force a \(3A\) factor.

This example is not a candidate counterexample to divisibility. The established framed theorem already gives the required factor 3 at \(n=8\). The present argument does not determine whether a \(W(6/7)\) factor embeds independently of \(U_{3A}\).

## Sigma-type limitation

An Ising vector genuinely of \(\sigma\)-type on the whole ambient VOA has only \(0\) and \(1/2\) sectors. The spectral criterion would then use \(M=2\), \(c_e=1/2\), and force \(24\mid\dim V_n\). This conditional observation cannot be applied merely because a vector is of \(\sigma\)-type in the code sector.

Indeed, in a holomorphic framed VOA the support code contains the all-one word. Its nonzero sector \(V^{\mathbf1}\) is of \(1/16\)-type in every coordinate. Every coordinate frame vector therefore has a nontrivial \(\tau\)-involution on the whole VOA, although it is of \(\sigma\)-type on \(V_C\). The missing sector can occur entirely above the distinguished grade, but that is a separate grade-specific condition already handled by the framed trace congruence.

## Remaining mechanism

The results identify two precise limits. Weight-one vanishing does not force any noninteger-charge conformal factor. Framing does not force \(3A\), even after unitarity has been established. Ising-pair classification restricts pairs that exist; it cannot bridge either existence gap.

The rank-48 example remains accessible through its lattice orbifold construction, while framed VOAs retain their code multiplicity and orbifold methods. A universal proof by conformal factors would therefore need a substantially broader arithmetic principle, including useful integer-charge factors, or a new connection to those other mechanisms. Neither universal factor existence nor a universal \(W(6/7)\)-embedding theorem is established here.
