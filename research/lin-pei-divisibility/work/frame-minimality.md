# Local frame reduction and its limit

The full entry, the fixed framed-VOA setting, and the Markdown skill were read on 2026-09-29. This note changes actual Ising vectors inside the given VOA. It proves a weight-eight reduction and separately identifies the limit of the corresponding two-block move.

## Weight-eight reduction

Let \(V\) be an actual strongly rational holomorphic framed VOA, with frame \(F\), structure codes \((C,D)\), \(C=D^\perp\), and \(s=\dim D\). Suppose \(I\in D\) satisfies

\[
|I|=8,\qquad u_I:=\dim(D|_I)=4.
\tag{1}
\]

Then the eight Ising vectors on \(I\) lie in a local Hamming-code subVOA \(V_{H_8}\). Of its two alternative frames, exactly one gives a global frame of \(V\) whose support-code dimension is \(s-1\); the other gives dimension \(s\).

Consequently, a frame minimizing \(\dim D\) has

\[
\boxed{u_I\le3\quad\text{for every }I\in D\text{ of weight eight}.}
\tag{2}
\]

Every such sector therefore has even Ising multiplicity \(2^{4-u_I}\). This eliminates odd multiplicity at weight eight in a minimal frame. It does not yet eliminate odd multiplicity on larger supports.

## Primary module input

The directly inspected primary source is Dong–Griess–Lam, [arXiv:math/0506321v1, Lemma 5.12, Theorem 5.13, and Lemma 5.8](https://arxiv.org/html/math/0506321). Its local Hamming results apply to \(V_{H_8}\) itself; the central-charge-24 hypotheses of that paper's main moonshine theorem are not used.

Write the three Hamming frames as \(e,d,f\). Their module data have the following form:

| Module family | Number | Ground-weight type | Frame without \(1/16\) labels |
| --- | ---: | --- | --- |
| \(A\) | 8 | Integral | Every one of \(e,d,f\) |
| \(B_e\) | 8 | Half-integral | \(e\) |
| \(B_d\) | 8 | Half-integral | \(d\) |
| \(B_f\) | 8 | Half-integral | \(f\) |

A module with no \(1/16\) labels is a Hamming coset module and has 16 distinct Ising constituents, each with multiplicity one. A module in \(B_d\) or \(B_f\), when viewed in frame \(e\), is one copy of \(L(1/2,1/16)^{\otimes8}\).

For completeness, the eight integral modules form an intrinsic set because the theorem exhausts the integral-weight modules. The two sets of new-frame odd cosets exhaust the 16 full-spin modules of the old frame: Lemma 5.8 gives exactly 16 distinct modules with this support, parametrized by \(\mathbb F_2^8/H_8\). Thus the three half-integral families in the table are disjoint. This is actual module branching, not an assumed action on codewords.

## Proof of the reduction

Since \(D\) is triply even and \(I\in D\), each word of \(D|_I\) has weight divisible by four. Under (1), this is a self-dual doubly even code of length eight, hence the Hamming code. Shortening and projection duality give

\[
C_I=(D|_I)^\perp\cong H_8.
\]

The corresponding code subVOA \(U=V_{C_I}\) has conformal vector \(\sum_{i\in I}e_i\) and commutes with all the outside Ising factors. Replacing its local frame by \(d\) or \(f\) therefore gives an actual global frame with the same total conformal vector. There is no requirement that a local triality automorphism extend to an automorphism of \(V\).

Let \(J=I^c\) and \(E=\operatorname{proj}_J C\). The kernel of this projection is \(C_I\), so

\[
|C|=16|E|.
\tag{3}
\]

Since \(I\in C^\perp\), every codeword of \(C\) has even weight on \(I\); since \(C\) is even, \(E\) is even too. For each outside label \(\gamma\in E\), the corresponding local part of \(V^0\) is one even Hamming coset module, hence belongs to \(A\). Under either replacement it still contributes 16 constituents with no \(1/16\) label.

Only \(V^0\) and \(V^I\) can contribute to the new global code: the outside frame is unchanged, and the only words of \(D\) supported inside an octad are zero and \(I\). The exact [sector multiplicity](framed-arithmetic.md) in \(V^I\) is

\[
m_I=2^{|I|/2-u_I}=1.
\]

Its outside labels form one coset \(\gamma_0+E\). Every label is odd, because the eight spin factors have ground weight \(1/2\) and \(V^I\) has integral weights. For each of these \(|E|\) outside labels, the local module is one full-spin Hamming module. It belongs to exactly one of \(B_d,B_f\). Let their counts be \(N_d,N_f\), so

\[
N_d+N_f=|E|.
\tag{4}
\]

Such a module contributes 16 new code constituents under its indicated replacement and none under the other. The even outside labels from \(V^0\) and odd outside labels from \(V^I\) are disjoint, so no constituents collide. If \(C_d,C_f\) denote the two new global codes, then

\[
|C_d|=16(|E|+N_d),\qquad
|C_f|=16(|E|+N_f).
\tag{5}
\]

Each cardinality is at least \(|C|\), and their sum is \(3|C|\). All three codes are binary linear codes, so their cardinalities are powers of two. The only possibility is

\[
\boxed{\{|C_d|,|C_f|\}=\{|C|,2|C|\}.}
\tag{6}
\]

Holomorphicity gives \(\dim D=N-\dim C\) for every frame. Equation (6) proves the asserted reduction on the same VOA. It also forces all \(|E|\) full-spin outside fibers to belong to the same one of \(B_d,B_f\), although this was not assumed in the count.

## Two Hamming blocks

The analogous local move need not lower the code dimension on a support of weight 16. Suppose

\[
I=I_1\sqcup I_2\in D,\qquad |I_1|=|I_2|=8,
\qquad C_I\cong H_8\oplus H_8,
\qquad I_1,I_2\notin D.
\tag{7}
\]

The two Hamming summands in (7) are required to be supported on the specified blocks \(I_1\) and \(I_2\), respectively.

All nine choices of the three local Hamming frames on these two blocks are actual global frames. None has a smaller support-code dimension than the original frame. Thus changing these two Hamming frames alone does not extend the weight-eight reduction to (7).

First, \(D|_I=H_8\oplus H_8\). A weight-eight word of \(D\) supported on \(I\) could only have block weights \((8,0),(0,8)\), or \((4,4)\). The first two are excluded by (7). The third is impossible: a weight-four Hamming word has intersection two with another Hamming word, and surjectivity of \(D\to H_8\oplus H_8\) then gives a word of \(D\) whose intersection with the proposed support has weight two, contradicting triply evenness. Therefore the shortened support code on \(I\) is exactly \(\{0,I\}\).

Put \(E=\operatorname{proj}_{I^c}C\) and \(h=|E|\), so \(|C|=256h\). Projection of \(C\) onto \(I\) is the even code of length 16, dual to the shortened support code. The parity on the first block descends to a nonzero linear functional on \(E\): the kernel of the outside projection is \(H_8\oplus H_8\), and projection onto \(I\) includes words odd on each block. Thus the \(h\) outside fibers of \(V^0\) split equally into local module types

\[
A\otimes A\quad\text{and}\quad B_e\otimes B_e.
\tag{8}
\]

Only \(V^0\) and \(V^I\) have zero outside spin support. Since \(u_I=8\), the latter again has multiplicity one and \(h\) outside label fibers. Their local module types belong to \(B_j\otimes B_k\), with \(j,k\in\{d,f\}\). Denote their counts by \(N_{jk}\); then \(\sum_{j,k}N_{jk}=h\).

The \(A\otimes A\) fibers contribute 256 code constituents for every frame choice. The \(B_e\otimes B_e\) fibers contribute only for the original pair \((e,e)\), while a \(B_j\otimes B_k\) fiber contributes only for the corresponding pair \((j,k)\). There is no collision: for a fully replaced pair the first class has even local cosets on both blocks, and the second has odd local cosets on both. Consequently

\[
|C_{e,e}|=256h=|C|,
\qquad |C_{e,j}|=|C_{j,e}|=128h=|C|/2,
\]

and

\[
|C_{j,k}|=256(h/2+N_{jk}),\qquad j,k\in\{d,f\}.
\tag{9}
\]

The last quantity lies between \(|C|/2\) and \(3|C|/2\). Since it is a power of two, it is either \(|C|/2\) or \(|C|\). Hence each \(N_{jk}\) is zero or \(h/2\), with exactly two of the four counts nonzero. Three of the nine frames have the original support-code dimension, and six have dimension one larger. In particular, none lowers it.

This does not show that the starting frame is globally minimal. An equal-dimension move could change other supports and enable a reduction elsewhere. It proves only that the direct two-block replacement has the stated limit.

### Actual realization of the two-block case

The hypothesis (7) occurs in actual holomorphic framed VOAs. Let \(B=H_8\oplus H_8\subset\mathbb F_2^{16}\), put \(\mathbf1=\mathbf1_{16}\), and define the length-48 code

\[
D=\{(x+\epsilon\mathbf1,\ x,\ \delta\mathbf1):
x\in B,\ \epsilon,\delta\in\mathbb F_2\}.
\tag{10}
\]

It has dimension ten and contains the full all-one word. If \(\epsilon=0\), its word weight is \(2|x|+16\delta\); if \(\epsilon=1\), it is \(16+16\delta\). Since \(B\) is doubly even, \(D\) is triply even. For \(I\) equal to the first block of length 16, projection onto \(I\) is \(B\), while shortening onto \(I\) gives precisely \(\{0,I\}\). Thus \(I\in D\), neither Hamming half belongs to \(D\), and \((D^\perp)_I=B\).

[Lam–Yamauchi, Remark 5.13 and Theorem 5.17](https://arxiv.org/html/math/0605176), constructs a holomorphic framed VOA with these structure codes. Therefore the nonreduction in (7)–(9) applies to an actual central-charge-24 VOA and its given frame. This is a counterexample to an unconditional claim that the two-block replacement must reduce the code dimension. It is not a counterexample to a statement assuming the original frame is globally minimal, nor to Lin–Pei divisibility. The binary-code assertions in (10) were also checked directly on its 1024 words using \(\texttt{uv run python}\).

## Scope of the next step

The weight-eight theorem may be iterated whenever its hypothesis occurs; the support-code dimension strictly decreases at each selected move, so the process terminates. It yields a frame with no weight-eight sector of odd Ising multiplicity. A globally minimal frame necessarily has this property.

For larger maximal-rank supports, the self-dual doubly even restriction code can have very different local frame geometry. Neither an arbitrary Type II code nor its code VOA has been shown here to admit an analogue of the Hamming branching table. In particular, no conclusion is drawn merely from the existence of a self-dual restriction or from a formal change of code generators.

## Review

The focused reviewer independently checked the primary Hamming-module classification, the actual replacement of local Ising vectors, the outside-label decomposition, every multiplicity in (3)–(5), and the power-of-two argument (6). The weight-eight theorem and its minimal-frame corollary passed review on 2026-09-29. The reviewer also independently verified the two-block count (7)–(9), including its shortening claim, parity split, and noncollision of the branching constituents; the blockwise meaning of the two Hamming summands was made explicit following that review. The code calculation and the primary realization theorem used for (10) also passed the focused review.
