# Fischer coset construction gate

Date: 2026-10-07. The [entry](../ENTRY.md), [fixed problem](../input/problem.md), relevant [coverage](../output/result.md), [construction route](../work/construction-route.md), [hypergroup source audit](hypergroup-coverage-source-2026-10-07.md), and [non-pointed Fibonacci note](2026-10-07-nonpointed-transfer-gate.md) were read. The Markdown style skill is applied. This is one construction gate, not a catalogue or a universal-connectivity claim.

**Finding.** The actual Fischer commutant in Moonshine cannot supply an uncovered example through a holomorphic extension that retains it. It contains two actual rational conformal subalgebras whose spectral denominators force

\[
12\mid\dim V_n
\tag{1}
\]

for every current-free strongly rational holomorphic target \(V\) of charge \(24n\) containing this commutant as a grading-preserving subVOA. This is stronger than the required divisor six at charge 48 and divisor four at charge 72. It does not require a frame, an affine current, or a group-orbifold description of the target.

No new actual current-free unframed holomorphic VOA outside the established coverage is obtained. In particular, an unproved categorical extension is not reported as an actual example.

## Candidate

Let \(V^\natural\) be the actual Moonshine VOA, and choose its standard Potts subalgebra

\[
P=W(4/5)=L(4/5,0)\oplus L(4/5,3).
\]

The Fischer VOA is the actual commutant

\[
F=\operatorname{Com}_{V^\natural}(P),\qquad c_F=116/5.
\tag{2}
\]

[Höhn–Lam–Yamauchi, Theorem 5.1 and Section 5.1](https://www.math.ksu.edu/~gerald/papers/e6Aug17_2011.pdf#page=29) construct the relevant Potts embedding and commutant. It inherits zero weight one from Moonshine. A natural charge-48 or charge-72 mirror-extension candidate would extend the actual common conformal subalgebra

\[
B_k=(P\otimes F)^{\otimes k}
\subset (V^\natural)^{\otimes k},\qquad k=2,3,
\tag{3}
\]

using different admissible branching or extension data. The supplied tensor endpoint is strongly rational, holomorphic and current-free, but it is already framed. A different endpoint's existence and lack of a frame cannot be inferred from the category or a character pairing alone.

The obstruction below is stronger than merely observing that (3) retains Potts: it applies to any actual target retaining just one grading-preserving copy of \(F\). No rationality assertion about the large commutant \(F\), and no classification of its possible extension algebras, is needed for this obstruction.

## Actual subalgebra

Choose a standard \(3A\) algebra \(A=U_{3A}\subset V^\natural\) whose Potts subalgebra is the \(P\) in (2). Its commuting extended Virasoro algebra is

\[
\operatorname{Com}_{A}(P)\cong W(6/7)
=L(6/7,0)\oplus L(6/7,5)\subset F.
\tag{4}
\]

This is the vacuum part of the actual decomposition in [Höhn–Lam–Yamauchi, equation (4.1), Theorem 4.4 and equation (4.5)](https://www.math.ksu.edu/~gerald/papers/e6Aug17_2011.pdf#page=22). In particular (4) is an extended Virasoro VOA, not merely the Virasoro vector of central charge \(6/7\).

There is also an actual simple Virasoro subalgebra

\[
L(25/28,0)\subset
\operatorname{Com}_{V^\natural}(A)\subset F.
\tag{5}
\]

For the precise source, [Lam–Yamauchi, Theorem 2.13(8), Theorem 4.17 and Section 5.1](https://arxiv.org/pdf/1604.04989) give a \(6A\) subalgebra containing \(A\), whose commuting factor is \(L(25/28,0)\). The actual occurrence inside Moonshine is verified in Proposition 5.4 and Theorem 5.8. The theorem states a unitary Virasoro frame, so simplicity in (5) is included; a central-charge calculation alone would not suffice.

Both embeddings inherit the ambient grading. The nested inclusion in (5) follows because \(P\subset A\). The factors in (4) and (5) commute, although their separate trace arguments below do not require this additional fact.

The closely related exceptional Fischer construction also fails this gate when its original base is retained. [Yamauchi's authored 2019 construction, slides 10–14 and 19](https://web.math.pmf.unizg.hr/~congress/Dubrovnik19/slides-VOA/Yamauchi-Dubrovnik-19.pdf#page=10), starts with \(X^{[0]}=\langle a,b\rangle\cong U_{3A}\) and constructs \(X^{[23]}\subset V^\natural\) of charge 24. Holomorphic extensions retaining a tensor copy of this base retain \(U_{3A}\) itself and are already covered by the [existing conformal-factor theorem](../work/conformal-factor.md). The announced exceptional mirror program is not used as an existence theorem for any charge-48 or charge-72 unframed endpoint.

## Critical trace test

Let \(V\) satisfy the fixed problem, have \(V_1=0\), and contain the actual graded subVOA \(F\). Put \(d=\dim V_n\). Let \(e\) and \(f\) be the conformal vectors of (4) and (5). Since \(e,f\in V_2\) and \(V_1=0\), both are quasiprimary for the ambient conformal structure.

The [reviewed conformal-factor trace identity](../work/conformal-factor.md#spectral-theorem) gives

\[
\operatorname{Tr}_{V_n}e_1=\frac{d}{28},
\qquad
\operatorname{Tr}_{V_n}f_1=\frac{25d}{672}.
\tag{6}
\]

The irreducible ordinary \(W(6/7)\)-module weights are

\[
0,\quad1/7,\quad5/7,\quad4/3,\quad1/21,\quad10/21,
\]

with repeated weights suppressed. Rationality and this list are [Sakuma–Yamauchi, Theorem 2.5](https://arxiv.org/html/math/0207117). Hence \(21e_1\) has integral eigenvalues on every finite ambient grade.

For \(L(25/28,0)\), the unitary minimal-model formula is

\[
h_{r,s}=\frac{(8r-7s)^2-1}{224},
\qquad1\le r\le6,\quad1\le s\le7.
\tag{7}
\]

The minimal-model rationality and classification used here are also recalled in [Lam–Yamauchi, Section 2.1](https://arxiv.org/pdf/1604.04989#page=8). Thus \(224f_1\) has integral eigenvalues on every finite ambient grade. Only these small algebras' rationality is used: the ambient grading makes \(V\) an admissible module for each, so their ordinary module lists control the spectra.

Equations (6) therefore yield two integral quantities

\[
T_e:=\operatorname{Tr}_{V_n}(21e_1)=\frac{3d}{4}\in\mathbb Z,
\qquad
T_f:=\operatorname{Tr}_{V_n}(224f_1)=\frac{25d}{3}\in\mathbb Z.
\tag{8}
\]

The first forces \(4\mid d\), and the second forces \(3\mid d\). This proves (1). It is a direct specialization of established trace arithmetic to source-verified embedded algebras, not a new common-base transfer theorem.

For a supplied actual branching computation, the finite diagnostic is correspondingly explicit: its critical dimension and the two critical inserted traces must obey (8), equivalently

\[
d=12q,\qquad (T_e,T_f)=(9q,100q)
\quad\text{for some integer }q.
\tag{9}
\]

A proposed branching character violating (9) cannot come from an actual target retaining this base. Merely satisfying (9) does not prove extension existence or lack of a frame.

## Boundary

This gate rules out the retained Fischer coset as a source of **new divisibility coverage**, whether or not a further endpoint is unframed. It does not classify all holomorphic extensions of (3), and it does not claim that no charge-48 or charge-72 non-group construction exists.

Taking a different commutant or a quotient that no longer contains (4) and (5) is a different construction problem. A future candidate must supply its actual strongly rational holomorphic extension, zero weight one, and an independent obstruction to a frame before being called an uncovered example. Changing a branching row formally or invoking a Lagrangian algebra without the VOA hypotheses does not pass that gate.

## Verification

The two primary PDFs were read directly at the specified construction, rationality, and module-classification statements. In particular, the \(25/28\) factor was checked to be simple and to lie in the actual Moonshine commutant, rather than being inferred from a formal central-charge difference. The arithmetic in (6)–(9) was checked exactly with rational numbers. Local file links, paired math delimiters, and Markdown bullet style also passed a mechanical check.

The supervising agent read the complete nine-display note and the established spectral theorem, then independently reopened Lam–Yamauchi. The review verified the actual simple \(25/28\) factor, its inclusion in the Fischer commutant, the ranges and denominator in (7), both integral traces, and the conclusion \(12\mid d\). It passed the restriction to an actual grading-preserving inclusion with \(V_1=0\), without assuming rationality of the large commutant or an extension classification. Final review status: **PASS**. No new review tree was opened and no canonical file was changed.
