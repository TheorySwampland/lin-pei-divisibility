# Primitive witness rescaling

Research date: 2026-10-25. The [entry](../ENTRY.md) and current next step were read in full. This note gives a finite arithmetic test for making a specified set of actual operator-product formulas and primitive \(C_2\) witnesses integral while keeping the conformal vector fixed. A feasible test constructs an ordinary strongly generated conformal model with finite full \(C_2\). An infeasible test has an exact certificate: a balanced product of the specified coefficients has negative valuation and cannot be repaired by diagonal rescaling, even after ramification.

The test concerns the specified expressions. It does not rule out different expressions, non-diagonal changes of states, or a different model. Full negative-coordinate stability remains a separate condition. The companion [local nilpotence theorem](integral-local-nilpotence.md) explains why finitely many nilpotence witnesses alone cannot control the entire coordinate hull.

## Finite actual input

Let \(V_K\) be the fixed rational target over a characteristic-zero discretely valued field \(K\), with valuation ring \(R\), uniformizer \(\pi\), and \(v(\pi)=1\). Choose a finite homogeneous quasiprimary strong generating set

\[
S=\{s_0=\omega,s_1,\ldots,s_t\},
\qquad h_i=\operatorname{wt}(s_i)>0.
\tag{1}
\]

The original conformal vector is \(s_0\). The vacuum is the empty word. For a strong word \(w\) in \(S\), let

\[
\mathbf m(w)=(m_0(w),\ldots,m_t(w))
\tag{2}
\]

record its generator multiplicities. Its negative mode indices do not enter this vector.

Supply the following finite actual expressions in \(V_K\).

For every ordered generator pair and every possibly nonzero singular index, choose a finite strong-word expansion

\[
(s_i)_n s_j=\sum_w c_{ijn,w}w,\qquad n\ge0.
\tag{3}
\]

Choose the finite positive-coordinate coefficient expansions on the generators:

\[
D s_i=\sum_w c_{Di,w}w.
\tag{4}
\]

Here \(D\) runs over a basis of the positive unipotent coordinate distributions of degrees through \(h_i\). Higher positive degrees kill \(s_i\), and scaling acts by its integer weight.

For each \(0\le i\le t\), choose an integer \(L_i\ge1\) and an actual generic nilpotence witness

\[
s_i^{(-1)L_i}
=\sum_\lambda c_{i,\lambda}
     (a_{i,\lambda})_{-r_{i,\lambda}}b_{i,\lambda},
\qquad r_{i,\lambda}\ge2,
\tag{5}
\]

The two inputs have been expanded as individual strong words in \(S\).

Generic \(C_2\)-cofiniteness supplies witnesses (5), including one for \(\omega\), but does not make their coefficients integral. Every displayed expression is a literal finite identity; coefficients of zero terms are omitted.

It is also possible to include finitely many requested state-membership expressions in the same test. For example, a specified unscaled state \(q\) with chosen expansion \(q=\sum_w d_w w\) contributes its own coefficient conditions. This does not certify membership of an infinite family of coordinate states.

## The valuation system

Introduce rational rescaling variables

\[
\boldsymbol\lambda=(\lambda_0,\ldots,\lambda_t),
\qquad \lambda_0=0.
\tag{6}
\]

For integral variables, set \(\widetilde s_i=\pi^{\lambda_i}s_i\). Negative values are allowed: they mean adjoining a divided generator. A word transforms by

\[
\widetilde w=\pi^{\mathbf m(w)\cdot\boldsymbol\lambda}w.
\tag{7}
\]

Consequently the coefficientwise integrality conditions are exactly

\[
\begin{aligned}
v(c_{ijn,w})+\lambda_i+\lambda_j
  -\mathbf m(w)\cdot\boldsymbol\lambda&\ge0,\\
v(c_{Di,w})+\lambda_i
  -\mathbf m(w)\cdot\boldsymbol\lambda&\ge0,\\
v(c_{i,\lambda})+L_i\lambda_i
  -\bigl(\mathbf m(a_{i,\lambda})+\mathbf m(b_{i,\lambda})\bigr)
      \cdot\boldsymbol\lambda&\ge0.
\end{aligned}
\tag{8}
\]

For \(q=\sum_w d_w w\) required unscaled, the additional inequalities are

\[
v(d_w)-\mathbf m(w)\cdot\boldsymbol\lambda\ge0.
\tag{9}
\]

These are finite affine linear inequalities with integer coefficients and integer right sides. In particular, they retain the conformal witness in (5) with no scaling on its left. Dropping that row would recover only the nonconformal construction in the [rescaled-generator theorem](rescaled-strong-generator.md).

**Construction theorem.** If (8), together with any requested conditions (9), has an integral solution, the strong-word span in the \(\widetilde s_i\) is a graded conformal vertex \(R\)-algebra \(M\), with finite free pieces and generic fiber \(V_K\). It is Hasse-translation-stable and positive-coordinate-stable. Its full integral \(C_2\)-quotient satisfies

\[
\boxed{
\mathcal R(M)
\text{ is a quotient of }
R[y_0,\ldots,y_t]/(y_0^{L_0},\ldots,y_t^{L_t}).
}
\tag{10}
\]

In particular,

\[
\operatorname{gen}_R\mathcal R(M)\le\prod_{i=0}^{t}L_i,
\qquad
\mathcal R(M)_h=0
\quad\left(h>\sum_{i=0}^{t}(L_i-1)h_i\right).
\tag{11}
\]

To prove the construction, the first line of (8) makes every chosen singular generator product integral. The accepted integral commutator-and-iterate induction then closes the strong-word span under all modes. Each fixed grade has finitely many spanning words, hence is finite free inside the rational space. Hasse translation preserves strong words by its integer binomial identity. The second line of (8), together with coefficientwise positive-coordinate covariance, gives the positive coordinate coaction on all words. The third line puts the entire right side of each rescaled (5) into the actual full \(C_2(M)\), with coefficient one on the left. This proves (10), and its monomial span gives (11).

The normalized invariant form is integral by the accepted opposite-field/vacuum-coefficient argument. No perfect pairing is asserted.

## Ramification and an exact finite obstruction

Remove the fixed coordinate \(\lambda_0=0\), and write the system as

\[
A\lambda\ge b.
\tag{12}
\]

A rational solution suffices after a finite ramified extension. Indeed choose \(e\) clearing its denominators, extend by an \(e\)-th root \(\varpi\) of \(\pi\), and normalize the new valuation by \(v'(\varpi)=1\). The coefficient valuations become \(e\,v(c)\), while the integral generator exponents become \(e\lambda_i\). Thus the same inequalities hold over the extended DVR, with \(\omega\) still unscaled.

Conversely, a diagonal rescaling over any finite valued extension that makes these specific expressions coefficientwise integral gives a rational solution to (12), by dividing its exponents by the ramification index. Multiplication of generators by valuation units changes none of the inequalities. Therefore

\[
\boxed{
\text{the specified diagonal certificate is realizable after finite ramification}
\iff
\{\,\lambda\in\mathbb Q^t:A\lambda\ge b\,\}\ne\varnothing.
}
\tag{13}
\]

The finite linear alternative makes failure explicit. Infeasibility is equivalent to the existence of a vector of nonnegative rational row weights \(q\) such that

\[
q^{\mathsf T}A=0,\qquad q^{\mathsf T}b>0.
\tag{14}
\]

After clearing denominators, take integral row weights \(n_\alpha\ge0\). Write each original inequality as

\[
\alpha_\nu\cdot\lambda+v(c_\nu)\ge0,
\tag{15}
\]

where \(\alpha_\nu\) is its rescaling margin after fixing the conformal exponent. Then (14) becomes

\[
\sum_\nu n_\nu\alpha_\nu=0,\qquad
v\left(\prod_\nu c_\nu^{\,n_\nu}\right)<0.
\tag{16}
\]

Thus the actual coefficient product

\[
C=\prod_\nu c_\nu^{\,n_\nu}
\tag{17}
\]

is invariant in valuation under every allowed diagonal rescaling. If all selected transformed coefficients were integral, their product would be integral, contradicting (16). Ramification multiplies the negative valuation by a positive integer and cannot repair it.

This coefficient product is a certificate attached to the chosen actual expressions. The balancing in (16) is balancing of generator multiplicities. It is not asserted that \(C\) is itself a vacuum correlation coefficient or an invariant of the VOA independent of its chosen presentation.

## An actual vacuum-return obstruction for one witness

There is a useful direct test before forming the complete system. Suppose a specified witness has a nonzero term

\[
q=\sum_\nu c_\nu(a_\nu)_{-r_\nu}b_\nu,
\qquad r_\nu\ge2.
\tag{18}
\]

Fix a test state \(\ell\) that the desired model must contain, and write

\[
\beta_\nu=B\bigl((a_\nu)_{-r_\nu}b_\nu,\ell\bigr)\in K.
\tag{19}
\]

These are actual finite products and the actual invariant pairing. Attempt to realize this particular witness term by term using input states \(\pi^{a_\nu'}a_\nu\) and \(\pi^{b_\nu'}b_\nu\). Set \(s_\nu=a_\nu'+b_\nu'\).

The coefficient in (18) becomes \(c_\nu\pi^{-s_\nu}\), so termwise integrality requires

\[
s_\nu\le v(c_\nu).
\tag{20}
\]

If the resulting mode-closed, positive-coordinate-stable model contains \(\ell\), its invariant pairing is integral. Pairing the actual product of the two scaled inputs with \(\ell\) therefore requires

\[
s_\nu\ge-v(\beta_\nu)
\qquad(\beta_\nu\ne0).
\tag{21}
\]

Combining these necessary conditions gives the finite obstruction

\[
\boxed{
v(c_\nu\beta_\nu)<0
\ \Longrightarrow\
\text{this termwise witness cannot be made integral with }\ell\text{ retained}.
}
\tag{22}
\]

This is already a two-row balanced coefficient obstruction. It uses the actual vacuum-return functional, not an arbitrary norm assigned to a symbol.

The total pairing can nevertheless be integral:

\[
B(q,\ell)=\sum_\nu c_\nu\beta_\nu\in R
\tag{23}
\]

may hold by cancellation. Thus (22) does not exclude an integral model containing \(q\), or a different primitive witness for \(q\). It excludes preserving the specified decomposition by separately rescaling its two inputs. A correction mechanism that depends on cancellation must retain the corresponding linear combinations of states or products.

## The coordinate boundary

The model furnished by (10) is ordinarily strongly generated and cofinite before taking its full negative-coordinate hull. These properties do not establish that every negative coordinate distribution preserves that same lattice.

In particular, adjoining finitely many coordinate states through (9), and adjoining primitive power witnesses for them, is not a sufficient replacement for all-height control. The [integral local nilpotence theorem](integral-local-nilpotence.md) proves that every fixed positive coordinate class is already integrally nilpotent in the accepted full hull. Even its explicit bad minimal hull has this property while its full \(C_2\)-quotient remains infinite. The finite witnesses can require inputs at progressively greater coordinate heights.

For the accepted rescaled hulls, that theorem gives an exact remaining condition: the full coordinate hull has finite full \(C_2\) if and only if it is ordinarily finitely strongly generated over \(R\). Therefore a successful finite correction must do two things: make a primitive finite presentation such as (8) integral, and prove that its strong-word span retains the full coordinate action. The second assertion requires a genuine uniform rewriting mechanism or additional actual structure; it is not supplied by feasibility of the first finite system.

The contribution here is a finite constructive test and a finite obstruction for prescribed primitive witnesses, with ramification and the fixed conformal vector accounted for exactly. Universal feasibility, a universal choice of better witnesses, and ordinary finite strong generation of the resulting full coordinate hull remain open.
