# Determinant state rescaling

Research date: 2026-10-27, continuing from clean commit `de5b177`. The [entry](../ENTRY.md) and current next step were read in full. This note replaces the coefficientwise test in [primitive witness rescaling](primitive-witness-rescaling.md) by exact membership in finite lattices of actual states. It retains all cancellations among strong words and among actual negative products. For fixed generators and fixed primitive powers, the complete finite test is a finite union of closed rational polyhedra. A rational feasible point is realized after finite ramification.

The criterion constructs an ordinary strongly generated, positive-coordinate-stable conformal model with finite integral full \(C_2\). Full negative-coordinate stability remains a separate condition. An actual example in \(V_{E_8^{\oplus3}}\) shows strict improvement over one prescribed coefficientwise system: that system is infeasible even after ramification, while the exact membership system has the unscaled standard lattice order as a solution.

## Finite actual input

Let \(R\) be a characteristic-zero discrete valuation ring with fraction field \(F\), uniformizer \(\pi\), and valuation \(v(\pi)=1\). Fix homogeneous generic strong generators

\[
S=\{x_0=\omega,x_1,\ldots,x_t\},
\qquad h_i=\operatorname{wt}(x_i)>0,
\qquad \lambda_0=0.
\tag{1}
\]

The original conformal vector is fixed. No projection onto a quasiprimary space is performed. For a right-nested strong word \(w\) with negative mode indices, let \(m(w)\in\mathbb Z_{\ge0}^{t+1}\) record its generator multiplicities. The empty word is the vacuum, with multiplicity zero. At integral rescaling parameters \(\lambda\), put

\[
\widetilde x_i=\pi^{\lambda_i}x_i,
\qquad
\widetilde w=\pi^{m(w)\cdot\lambda}w,
\qquad
M_\lambda=\operatorname{span}_R\{\widetilde w\}.
\tag{2}
\]

Negative parameters are allowed. At a fixed weight \(h\), the complete list \(\mathcal W_h\) of strong words is finite: every generator has positive weight, and

\[
\operatorname{wt}
\bigl((x_{i_1})_{-n_1}\cdots(x_{i_s})_{-n_s}\mathbf1\bigr)
=\sum_{j=1}^s(h_{i_j}+n_j-1),
\qquad n_j\ge1.
\tag{3}
\]

Choose any fixed rational basis of the full actual space \((V_F)_h\), and compute the coordinate columns of all words in \(\mathcal W_h\). Their scaled columns are exactly a fixed vector times \(\pi^{m(w)\cdot\lambda}\). The rational basis is only a coordinate system for the entire state space; it is not a projection or a claimed integral basis of the desired order.

For the negative-product test at weight \(h\), use the complete finite column list

\[
\mathcal Z_h=
\{u_{-r}v:
u\in\mathcal W_a,\ v\in\mathcal W_b,
\ r\ge2,\ a+b+r-1=h\}.
\tag{4}
\]

The column \(u_{-r}v\) carries exponent vector \(m(u)+m(v)\). Zero columns may be discarded. Since \(a+b\le h-1\), this is a finite calculation in strictly lower input weights. Bilinearity gives, without choosing any particular witness,

\[
\operatorname{span}_R
\{\pi^{(m(u)+m(v))\cdot\lambda}u_{-r}v:(u,v,r)\text{ as in (4)}\}
=\operatorname{span}_R
\{a'_{-r}b':a',b'\in M_\lambda,\ r\ge2\}_h.
\tag{5}
\]

When \(M_\lambda\) is a vertex order, the right side is exactly \(C_2(M_\lambda)_h\). Its rational span can have smaller dimension than \((V_F)_h\); the criterion below does not assume otherwise.

The finite output list consists of the following actual states, with their indicated exponent vectors:

* Every possibly nonzero singular generator product \((x_i)_n x_j\), \(n\ge0\), has exponent \(e_i+e_j\) and is tested against \(\mathcal W_{h_i+h_j-n-1}\).
* Every generator image \(D x_i\) for a basis of the supplied positive-coordinate distributions of degrees through \(h_i\) has exponent \(e_i\) and is tested against the word list at its output weight. Higher positive degrees kill \(x_i\).
* For chosen integers \(L_i\ge1\), the actual power \(q_i=x_i^{(-1)L_i}\) has exponent \(L_i e_i\) and is tested against \(\mathcal Z_{L_i h_i}\).
* Any finitely many requested state-membership conditions can be added in the same way; an unscaled requested state has exponent zero.

Generic \(C_2\)-cofiniteness permits choosing the \(L_i\) so that each \(q_i\) belongs to the rational span of its product columns. No chosen expansion of \(q_i\) is retained as part of the test.

## Exact minor criterion

Consider one finite test in a fixed actual state space with coordinate dimension \(d\). Let

\[
A=(a_1\ \cdots\ a_s)\in F^{d\times s},
\qquad \operatorname{rank}_F A=r,
\tag{6}
\]

and attach integer exponent vectors \(\alpha_j\) to its columns. The candidate lattice and target are

\[
L_\lambda=\sum_{j=1}^sR\pi^{\alpha_j\cdot\lambda}a_j,
\qquad
z_\lambda=\pi^{\beta\cdot\lambda}b.
\tag{7}
\]

First test \(b\in\operatorname{span}_F\{a_j\}\). If this fails, membership fails for every parameter. If \(r=0\), membership holds exactly when \(b=0\). These tests are independent of \(\lambda\). Henceforth assume \(r>0\) and the rational-span condition.

For every nonzero rank-\(r\) minor of \(A\), with row set \(I\) and column set \(J\), define the affine function

\[
\ell_{I,J}(\lambda)
=v(\det A_{I,J})+
\sum_{j\in J}\alpha_j\cdot\lambda.
\tag{8}
\]

Let \(\mathcal L\) be the nonempty finite set of these functions. For every nonzero rank-\(r\) minor using the target column, with \(r-1\) old columns \(J\), define

\[
n_{I,J}(\lambda)
=v\bigl(\det[A_{I,J}\ b_I]\bigr)
+\left(\beta+\sum_{j\in J}\alpha_j\right)\cdot\lambda.
\tag{9}
\]

Let \(\mathcal N\) be their finite set; it is empty for a zero target. All constant determinants in (8)–(9) are evaluated on the actual rational state vectors. Cancellations inside them, including exact vanishing, are retained before their valuations are taken.

**Membership lemma.** For integral \(\lambda\),

\[
\boxed{
z_\lambda\in L_\lambda
\iff
\min_{\ell\in\mathcal L}\ell(\lambda)
\le n(\lambda)
\quad\text{for every }n\in\mathcal N.}
\tag{10}
\]

Equivalently, adjoining the target column leaves the minimum valuation of all nonzero rank-\(r\) minors unchanged.

**Proof.** The scalings in (7) do not change the rational column span or its rank. A minor factors by one scalar from each chosen column, so its valuation is exactly (8) or (9), with no parameter-dependent cancellation left over.

Write \(L'=L_\lambda+Rz_\lambda\). The rational-span test ensures that \(L_\lambda\) and \(L'\) have the same rank and rational span. Multiply both by a common power of \(\pi\) to make their columns integral. This adds the same constant to both rank-\(r\) minor minima. Over a DVR, Smith reduction identifies the old minimum minus the augmented minimum with

\[
\operatorname{length}_R(L'/L_\lambda).
\tag{11}
\]

For completeness, the saturation of their common rational span in \(R^d\) is a free direct summand of rank \(r\). An integral ambient basis change places it in the first \(r\) coordinates; the determinant of each full lattice in that summand then has valuation equal to the sum of its Smith exponents. Their difference is (11). Thus equality of the two minor minima is equivalent to \(L'=L_\lambda\), which is exactly (10). \(\square\)

Using all rank-\(r\) minors in the full ambient coordinates avoids any full-row-rank assumption. One may instead choose a rational basis of the common rank-\(r\) span and use its full minors; this changes the two determinant valuations by the same constant and gives the same condition. A target that increases the rational rank is never accepted merely because some old-sized minor minima happen to agree.

The span test is essential: the single old column \((1,0)^{\mathsf T}\) and the target \((0,1)^{\mathsf T}\) have the same minimum valuation of nonzero one-by-one minors before and after adjunction, although the target is outside the old rational span. Their augmented rank is two, so the first step correctly rejects this case.

## Finite polyhedral construction

For one test, (10) is equivalent to

\[
\bigcup_{\ell\in\mathcal L}
\bigcap_{n\in\mathcal N}
\{\lambda:\ell(\lambda)\le n(\lambda)\}.
\tag{12}
\]

Indeed, if (10) holds, choose an old minor attaining its minimum. Conversely, any one old minor lying below every new minor makes the old minimum lie below all of them. It is unnecessary to add inequalities asserting that the chosen old minor is itself minimal.

Each set in the union is a closed rational polyhedron. Intersecting the finitely many tests and imposing \(\lambda_0=0\) therefore gives a finite union

\[
\boxed{\mathcal F=\bigcup_{\sigma\in\Sigma}P_\sigma}
\tag{13}
\]

of closed rational polyhedra, with a finite explicitly determined index set \(\Sigma\). A failed rational-span test makes \(\mathcal F\) empty. Extra restrictions such as \(\lambda_i\ge0\) can be imposed without changing this conclusion.

For integer parameters, membership in \(\mathcal F\) is necessary and sufficient for all the specified finite actual-state checks. By the accepted integral strong-word commutator-and-iterate induction, the singular-product checks are equivalent to all-mode closure of (2). The finite positive-coordinate checks extend from the generators to every strong word by the accepted integral covariance identities. The primitive checks in (5) give

\[
\widetilde x_i^{(-1)L_i}\in C_2(M_\lambda)
\quad(0\le i\le t).
\tag{14}
\]

Consequently an integer point of (13) constructs an actual normalized ordinary strongly generated conformal vertex order, stable under Hasse translation and the supplied positive coordinates, with

\[
\boxed{
M_\lambda/C_2(M_\lambda)
\text{ a quotient of }
R[y_0,\ldots,y_t]/(y_0^{L_0},\ldots,y_t^{L_t}).}
\tag{15}
\]

Its graded pieces are finite free and full. In particular,

\[
\operatorname{gen}_R(M_\lambda/C_2(M_\lambda))
\le\prod_{i=0}^tL_i,
\qquad
(M_\lambda/C_2(M_\lambda))_h=0
\quad\left(h>\sum_i(L_i-1)h_i\right).
\tag{16}
\]

The normalized invariant form is integral by the same actual opposite-field and vacuum-coefficient argument as in the primitive-witness theorem. No perfect pairing or uniform dual conductor is asserted by this finite construction alone.

The exactness concerns the fixed generators, the chosen exponents \(L_i\), and any requested states. Empty \(\mathcal F\) excludes this specified diagonal construction. It does not exclude different generators, different primitive powers, or a non-diagonal change of the integral lattice. Unlike the earlier coefficientwise test, however, it does exclude every possible expression of these specific outputs in the complete actual column lattices, rather than only one chosen expression.

The finite union can be tested branch by branch by rational linear programming. Infeasibility has one ordinary Farkas certificate for each branch. There is no claim that all branch failures combine into one balanced product of the coefficients of a prescribed state expansion.

The polyhedral conclusion uses the fact that each whole column is one fixed actual state multiplied by one monomial rescaling factor. It does not cover a parameter-dependent non-diagonal mixture whose different state components carry different rescaling exponents inside one column.

## Ramification

Every nonempty rational polyhedron contains a rational point. Choose \(\lambda\in\mathcal F\cap\mathbb Q^{t+1}\), and let \(e\) clear its denominators. After a finite totally ramified extension with \(\pi=u\varpi^e\), use the integer exponents \(e\lambda_i\) on the original states over the new DVR. Every constant determinant valuation is multiplied by \(e\), and every exponent term in (8)–(9) is multiplied by the same \(e\). Thus every minor comparison is preserved, and \(\omega\) remains unscaled.

Conversely, a diagonal rescaling over any finite valued extension, with integer exponents \(k_i\) and ramification index \(e\), gives the rational parameter \(\lambda_i=k_i/e\) satisfying the original comparisons. Multiplying a generator by a valuation unit only multiplies each of its word columns and each corresponding output by units, so it does not alter the criterion. Therefore

\[
\boxed{
\text{the finite exact diagonal construction is realizable after finite ramification}
\iff \mathcal F\ne\varnothing.}
\tag{17}
\]

This also accounts for all cancellations: the determinants are fixed elements of the original field, whose valuations under extension are exactly multiplied by the ramification index.

## Actual cancellation at two

Work at \(R=\mathbb Z_{(2)}\) in the actual strongly rational holomorphic target \(V_{E_8^{\oplus3}}\). Its standard self-dual full coordinate order \(L\) and finite integral full \(C_2\)-quotient are the accepted input from the [primitive lattice construction](primitive-lattice-c2-model.md). The original conformal vector will remain fixed throughout.

First consider one root pair \(a,b\) with Gram matrix

\[
\begin{pmatrix}2&-1\\-1&2\end{pmatrix}.
\tag{18}
\]

Write

\[
Q=a(-1)^2\mathbf1+a(-1)b(-1)\mathbf1+b(-1)^2\mathbf1,
\qquad \Omega=Q/3.
\tag{19}
\]

This is the rank-two Heisenberg conformal vector, since the inverse Gram matrix is \(\frac13\left(\begin{smallmatrix}2&1\\1&2\end{smallmatrix}\right)\). For each \(\rho\in\{a,b,a+b\}\), choose the standard root states \(E_\rho,F_\rho\) normalized by

\[
(E_\rho)_1F_\rho=\mathbf1.
\tag{20}
\]

The actual lattice exponential formula gives

\[
(E_\rho)_{-1}F_\rho
=\frac{\rho(-1)^2\mathbf1+\rho(-2)\mathbf1}{2},
\qquad
(F_\rho)_{-1}E_\rho
=\frac{\rho(-1)^2\mathbf1-\rho(-2)\mathbf1}{2}.
\tag{21}
\]

Their sum over the three positive roots is \(2Q\). Thus the actual current Casimir expression

\[
\mathcal C
=\frac23Q+
\sum_{\rho\in\{a,b,a+b\}}
\bigl((E_\rho)_{-1}F_\rho+(F_\rho)_{-1}E_\rho\bigr)
=\frac83Q=8\Omega
\tag{22}
\]

is a literal identity of states. It is the level-one \(A_2\) Sugawara formula, here verified directly by (21).

There are four orthogonal pairs of type (18) in one \(E_8\). In the standard Euclidean model, take

\[
\begin{aligned}
a_1&=e_1-e_2,& b_1&=e_2-e_3,\\
a_2&=e_4-e_5,& b_2&=e_5-e_6,\\
a_3&=e_7-e_8,&
b_3&=\tfrac12(-e_1-e_2-e_3+e_4+e_5+e_6-e_7+e_8),\\
a_4&=e_7+e_8,&
b_4&=\tfrac12(e_1+e_2+e_3+e_4+e_5+e_6-e_7-e_8).
\end{aligned}
\tag{23}
\]

All eight vectors belong to \(E_8\). Their Gram matrix is the orthogonal sum of four copies of (18), with determinant \(3^4=81\); their Euclidean basis determinant is \(9\), so they span an index-nine sublattice of \(E_8\). Taking all three copies gives twelve orthogonal \(A_2\) blocks spanning the full Heisenberg space. Consequently the original conformal vector is

\[
\omega=\sum_{\nu=1}^{12}\Omega_\nu
=\frac13\sum_{\nu=1}^{12}Q_\nu.
\tag{24}
\]

Choose a finite integral strong generating set for the accepted standard order \(L\), and enlarge it by \(\omega\), the currents in (23), and the root states in (20). Such a finite generating set exists by finite integral full \(C_2\) and the accepted weight induction. Its unscaled strong-word span is still exactly \(L\).

Now prescribe the following valid but coefficientwise bad expansion for one singular generator product:

\[
\omega_1\omega=2\omega
=\frac14\sum_{\nu=1}^{12}\mathcal C_\nu
=\frac16\sum_\nu Q_\nu+
\frac14\sum_{\nu,\rho}
\bigl((E_\rho)_{-1}F_\rho+(F_\rho)_{-1}E_\rho\bigr).
\tag{25}
\]

Because \(\lambda_0=0\), the coefficientwise test for any root-pair term in (25) requires

\[
\lambda_{E_\rho}+\lambda_{F_\rho}\le-2.
\tag{26}
\]

But the simultaneous actual singular product (20) requires

\[
\lambda_{E_\rho}+\lambda_{F_\rho}\ge0.
\tag{27}
\]

Hence the chosen coefficientwise system is infeasible, independently of its other rows and even after ramification.

The exact state-membership test instead uses the equality

\[
\boxed{\omega_1\omega=\frac23\sum_{\nu=1}^{12}Q_\nu.}
\tag{28}
\]

At \(\lambda=0\), every coefficient on this right side is in \(R\), and all its terms are actual strong words in the retained currents. Thus membership holds even without using the redundant column \(\omega\) itself. Since \(M_0=L\), all remaining exact singular and positive-coordinate tests hold too. Choose the \(L_i\) large enough to kill the finitely many positive-weight generator classes in the accepted finite graded quotient \(L/C_2(L)\); their exact primitive tests then hold as well. Therefore the complete exact system has \(\lambda=0\) as a solution, while the coefficientwise system retaining (25) has none.

The cancellation is visible in a small actual determinant block. In the five-dimensional neutral weight-two space of one \(A_2\) factor, use coordinates

\[
\bigl(a(-1)^2\mathbf1, a(-1)b(-1)\mathbf1,
b(-1)^2\mathbf1, a(-2)\mathbf1, b(-2)\mathbf1\bigr).
\tag{29}
\]

Take the five coordinate-word columns and the six product columns from (21). A basis of their \(R\)-span is

\[
(E_a)_{-1}F_a,\quad (E_b)_{-1}F_b,\quad
a(-1)b(-1)\mathbf1,\quad a(-2)\mathbf1,\quad b(-2)\mathbf1.
\tag{30}
\]

Its determinant in (29) has valuation \(-2\), and every listed column is an integral combination of this basis. The actual target \(2\Omega\) has coordinates \((2/3,2/3,2/3,0,0)\) in (29), or

\[
\left(\frac43,\frac43,\frac23,-\frac23,-\frac23\right)
\tag{31}
\]

in (30), all integral at two. The old and augmented rank-five minor minima are therefore both \(-2\), exactly as (10) requires. Exact rational arithmetic also directly checks (23) and all these minors: the old matrix has 240 nonzero rank-five minors, and the augmented matrix has 456, with the same minimum valuation \(-2\). This calculation concerns actual state coordinates and the original current products, not an abstract numerical substitute.

This example shows strict improvement over the particular expansion (25). Choosing the better expression (28) would also repair the earlier coefficientwise test; the determinant criterion finds membership without requiring that better expression to be supplied in advance. The existence of the endpoint \(L\) was supplied input: the example demonstrates presentation dependence and exact membership, rather than a new existence theorem for that lattice model.

## Remaining coordinate condition

The finite theorem (13)–(17) is exact for the stated finite checks and gives the ordinary model (15). It does not establish that every negative coordinate distribution preserves that strong-word lattice. Finite ordinary \(C_2\), finitely many positive-coordinate identities, and finitely many additional coordinate-state memberships do not fill that gap; the [local nilpotence boundary](integral-local-nilpotence.md) remains applicable.

The example has full coordinate closure because its endpoint is the separately supplied standard lattice order \(L\). That additional fact is not inferred from the determinant criterion and does not extend automatically to its other feasible points. A universal application still needs feasibility for suitable actual data and an all-height proof that the chosen strong-word lattice retains the full negative-coordinate action.
