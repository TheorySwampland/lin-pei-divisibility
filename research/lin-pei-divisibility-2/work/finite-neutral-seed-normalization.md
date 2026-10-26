# Finite neutral seed normalization

Research date: 2026-10-27, continuing from clean commit `3f2ace2`. The [entry](../ENTRY.md) was reread in full. This note gives an exact finite normalization test for arbitrary finitely many rational states adjoined to the full standard neutral Fock order of a lattice VOA. The states may mix charges and contain arbitrary oscillator components. The test uses their actual integral coefficient valuations and a rational linear feasibility problem.

A feasible certificate constructs an actual containing coordinate order with uniform pairing conductor at most one, or a self-dual containing order after a finite explicitly determined ramification. An infeasible certificate constructs a literal negative-valuation vacuum return from the original states and neutral modes. Thus the test retains both the all-height products and their denominators. Its supplied full neutral order is essential; generic finite strong generation does not provide that input.

## Actual finite input

Fix the standard rational lattice VOA for a positive-definite even unimodular lattice \(\Lambda\), with \(R=\mathbb Z_{(p)}\), \(F=\mathbb Q\), and \(\pi=p\). In the target class one may take the fixed actual example \(\Lambda=E_8^{\oplus3}\). Let

\[
L=\bigoplus_{\gamma\in\Lambda}L_\gamma,
\qquad H=L_0,
\qquad L_\gamma=He^\gamma
\tag{1}
\]

be its standard fully coordinate-stable self-dual order. The [standard lattice input and integral neutral transport](irrational-charge-maximal-order.md#standard-actual-input) are used in their original full-state form.

Supply finitely many nonzero homogeneous rational states \(x_1,\ldots,x_s\). Write their charge decompositions as

\[
x_i=\sum_{\gamma\in S_i}x_{i,\gamma},
\qquad 0\ne x_{i,\gamma}\in (L_\gamma)_F.
\tag{2}
\]

Every \(S_i\) is finite. Choose an integral basis in the finite grade of each \(L_\gamma\) occurring here, and put

\[
c_{i,\gamma}
=\min\{v_\pi(a):a\text{ is a nonzero coefficient of }x_{i,\gamma}\}.
\tag{3}
\]

Equivalently, \(c_{i,\gamma}\) is the unique integer for which \(\pi^{-c_{i,\gamma}}x_{i,\gamma}\) is primitive in its standard lattice grade. It is independent of the chosen integral basis. These are finitely many exact valuations; no quasiprimary or other rational projection enters their definition.

Let \(\mathscr O\) be the smallest graded \(R\)-submodule containing the entire \(H\) and the \(x_i\), closed under every actual mode and every supplied conformal coordinate distribution. This hull is defined even if it fails normalization or has unbounded denominators in a grade. Assume the union of the \(S_i\) generates \(\Lambda\) as an additive monoid. This is necessary if the generic hull is the whole lattice VOA, because all products add charges.

## Exact neutral extraction

The [neutral Fock classification](neutral-fock-order-classification.md) proves the following finite-block fact: the projection onto any one charge on a supplied finite conformal grade is an actual integral linear combination of finite compositions of neutral modes and grading projections. Its construction has no rational projector denominator.

The arithmetic step is useful to record. Residual neutral density produces an integral charge-preserving matrix \(P\) on that finite grade which reduces to the desired charge projector modulo \(\pi\). Let \(\chi_1\) and \(\chi_0\) be the characteristic polynomials on the desired charge block and its complement. Then

\[
\overline{\chi_1}(t)=(t-1)^a,
\qquad
\overline{\chi_0}(t)=t^b.
\tag{4}
\]

Their resultant is a unit of \(R\). Integral polynomial Bézout therefore supplies \(q(t)\in R[t]\) satisfying

\[
q\equiv1\pmod{\chi_1},
\qquad q\equiv0\pmod{\chi_0}.
\tag{5}
\]

Cayley–Hamilton makes \(q(P)\) the exact projector on the finite grade. It remains a finite actual neutral operator expression. In particular this construction preserves every graded neutral-stable \(R\)-submodule, without assuming that the submodule is a finite lattice or is complete. Applying it to \(x_i\) gives

\[
x_{i,\gamma}\in\mathscr O.
\tag{6}
\]

Set \(z=\pi^{-c_{i,\gamma}}x_{i,\gamma}\in L_\gamma\), which is primitive. The [residual Fock simplicity theorem](irrational-charge-maximal-order.md#residual-fock-sector-is-simple-and-distinct), followed by projection onto the one-dimensional bottom, supplies a finite integral neutral operator expression \(T\) with

\[
Tz=u e^\gamma,
\qquad u\in R^\times.
\tag{7}
\]

Indeed, simplicity first gives the bottom vector modulo \(\pi\). The absolute bottom grade is exactly \(Re^\gamma\), so its lifted coefficient is a unit, which is the displayed \(u\). Applying \(u^{-1}T\) to (6) extracts

\[
y_{i,\gamma}:=\pi^{c_{i,\gamma}}e^\gamma\in\mathscr O.
\tag{8}
\]

Every operation in (6)–(8) is linear in the single original input \(x_i\), with only neutral labels and coefficients in \(R\). Dividing by \(u\) spends no valuation. Conversely, integral neutral transport makes \(e^\gamma\) cyclic for the entire \(L_\gamma\), so \(y_{i,\gamma}\) generates \(\pi^{c_{i,\gamma}}L_\gamma\), which contains \(x_{i,\gamma}\). Consequently

\[
\boxed{
\mathscr O
=\text{the full mode and coordinate hull of }
H\cup\{y_{i,\gamma}:\gamma\in S_i\}.}
\tag{9}
\]

This equality removes the pure-exponential premise from the finite actual-hull theorem. It does not replace the full neutral input by ordinary current modes. The symmetric-function neutral states used for residual simplicity and charge separation remain part of \(H\).

## Finite normalization alternative

Fix a lattice basis of \(\Lambda\), identify each charge with its integer column vector, and introduce one rational row vector \(\lambda\). Consider the finite system

\[
\boxed{\lambda(\gamma)\le c_{i,\gamma}
\quad(1\le i\le s,\ \gamma\in S_i).}
\tag{10}
\]

The [charge-envelope theorem](charge-envelope-normalization.md#finite-charge-cost-certificate), applied to (9), gives the exact equivalence

\[
\boxed{
\text{(10) is feasible}
\iff
\mathscr O_0=R\mathbf1.}
\tag{11}
\]

Here is the complete finite certificate in both directions.

If (10) is feasible, rational linear programming supplies a rational solution \(\lambda\). For every word in the finite pairs \((\gamma,c_{i,\gamma})\), additivity gives

\[
\lambda\!\left(\sum_j\gamma_j\right)
\le\sum_j c_j.
\tag{12}
\]

Thus zero-charge words have nonnegative cost. The minimum word-cost function

\[
f(\eta)
=\min\left\{\sum_j c_j:\sum_j\gamma_j=\eta\right\}
\tag{13}
\]

is finite and integer-valued, since the charges generate \(\Lambda\) as a monoid and (12) bounds every cost below. It is subadditive and has \(f(0)=0\). The actual unit leading exponential product and neutral cyclicity give

\[
\mathscr O=\bigoplus_{\eta\in\Lambda}\pi^{f(\eta)}L_\eta.
\tag{14}
\]

Every mode tree in the original seeds is covered by (14), including trees with newly generated labels and arbitrary intermediate weights.

If (10) is infeasible, rational Farkas supplies nonnegative integers \(n_{i,\gamma}\), not all zero, with

\[
\sum_{i,\gamma}n_{i,\gamma}\gamma=0,
\qquad
D:=\sum_{i,\gamma}n_{i,\gamma}c_{i,\gamma}<0.
\tag{15}
\]

Extract the corresponding states (8), and multiply them by repeated actual leading exponential modes. Their leading coefficients are units, so the resulting vacuum return is

\[
\boxed{u\pi^D\mathbf1\in\mathscr O_0,
\qquad u\in R^\times,
\qquad D<0.}
\tag{16}
\]

Expanding each extraction expression gives a finite integral sum of actual mode trees using the original \(x_i\) and neutral labels. Since (16) is nonintegral, at least one such tree has a nonintegral vacuum coefficient. The cost \(D\) is the exact valuation of the displayed aggregate return. No discarded oscillator denominator or limiting process is involved.

There is a finite support bound on this obstruction. Let \(r\) be the rank of the matrix of the finitely many charge columns. Normalize a nonnegative zero-charge relation to have coefficient sum one, and minimize its cost on the resulting compact rational polytope. A negative minimum is attained at a vertex with at most \(r+1\) nonzero coordinates. Clearing the vertex denominators gives (15) supported on at most \(r+1\) charge components. Its total number of original-seed occurrences is the finite integer \(\sum n_{i,\gamma}\); the distinct-component bound is not a bound on that multiplicity.

## Actual all-height repair

For a feasible \(\lambda\), define

\[
C_\lambda
=\bigoplus_{\eta\in\Lambda}
\pi^{\lceil\lambda(\eta)\rceil}L_\eta.
\tag{17}
\]

Since \(\lambda\le f\) and \(f\) is integer-valued, \(\lceil\lambda\rceil\le f\). The ceiling inequality and charge conservation make (17) an actual normalized fully coordinate-stable vertex order containing (14). In particular it contains the original mixed-charge seeds, without changing their state interpretation.

Let \(B\) be the original invariant form. Charge-perfectness gives

\[
(C_\lambda^\#)_\eta
=\pi^{\lfloor\lambda(\eta)\rfloor}L_\eta,
\qquad
\pi C_\lambda^\#\subseteq C_\lambda.
\tag{18}
\]

The original unprojected scalar channel is therefore exactly

\[
\boxed{
\mathfrak i(C_\lambda)
:=\operatorname{span}_R B(C_\lambda^\#,C_\lambda^\#)
=\begin{cases}
R,&\lambda(\Lambda)\subseteq\mathbb Z,\\
\pi^{-1}R,&\lambda(\Lambda)\not\subseteq\mathbb Z.
\end{cases}}
\tag{19}
\]

This is the all-height pairing ideal appearing in the [original dual-product return collapse](dual-product-return-collapse.md). It controls that fixed positive-output return channel with unrestricted dual input heights. It is not a bound for a projected row, nor is it obtained by declaring the dual-product span to be an order.

The finite rational solution also determines a positive integer \(q\) with \(q\lambda(\Lambda)\subseteq\mathbb Z\). After a finite totally ramified extension with \(\pi=u\varpi^q\), the containing order

\[
C'
=\bigoplus_{\eta\in\Lambda}
\varpi^{q\lambda(\eta)}(R'\otimes_RL_\eta)
\tag{20}
\]

is self-dual, because its exponent is an additive integer character. Thus the finite certificate specifies both the ramification and an actual zero-conductor overorder. The extension changes the coefficient DVR; statement (19) is the bound over the original \(R\).

## Scope of the finite test

The input consists of the supplied standard neutral order, finitely many actual seed coefficients, and their charge vectors. The success certificate is the rational vector in (10); the failure certificate is the integer relation (15), together with finitely many integral extraction expressions if an explicit mode-tree witness is required. Exact neutral extraction and the unit exponential products are what convert those finite arithmetic data into statements about every actual state and every mode.

The construction can repair an input hull whose own pairing conductor is unbounded. It does not claim that (14) already has bounded conductor. Nor does a finite generic generating family determine an arbitrary integral overorder containing it: the finite certificate controls its full hull with \(H\), and any additional integral states impose additional inequalities. The companion [classification theorem](neutral-fock-order-classification.md) and [additive-minorant argument](charge-envelope-normalization.md#additive-minorant) handle arbitrary orders already containing \(H\), without asserting a finite presentation for each one.

For a general strongly rational holomorphic VOA, neither this standard neutral order nor its multiplicity-free residual Fock transport has been constructed. Thus this is a genuine finite all-height mechanism in an explicitly supplied structural regime, not a universal proof from generic strong generation, generic \(C_2\)-finiteness, or holomorphicity alone. The universal Lin–Pei question remains unresolved.
