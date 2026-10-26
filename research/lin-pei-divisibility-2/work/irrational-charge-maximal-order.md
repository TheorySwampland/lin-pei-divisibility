# Irrational charge maximal order

Research date: 2026-10-27, continuing from clean commit `5d22ba2`. The [entry](../ENTRY.md) was read in full. This note constructs an actual maximal normalized fully coordinate-stable order in one fixed strongly rational holomorphic VOA for which the nonlinear failed-return degrees are unbounded and the reduced full \(C_2\)-quotient is infinite-dimensional. Its pairing conductor is nevertheless exactly one.

The construction uses the standard lattice VOA \(V_{E_8^{\oplus3}}\), not a formal character or a replacement multiplication. Charge sectors are rescaled by the ceilings of one irrational additive real functional. The real number only chooses integer powers of the coefficient uniformizer; every state and every vertex product remains in the original rational VOA. Maximality is proved against arbitrary graded coordinate overorders, including those initially allowed to mix charge sectors.

The same target also has its standard good self-dual maximal order. Both orders contain one allowed finite-seed coordinate hull. Thus maximality does not force finite ordinary strong generation, finite special-fiber \(C_2\), or uniformly bounded failed-return degree. This does not obstruct choosing a different good model, and it is not a counterexample to Lin–Pei divisibility.

## Standard actual input

Fix any prime \(p\), in particular two or three, and take

\[
R=\mathbb Z_{(p)},\qquad \pi=p,\qquad F=\mathbb Q,
\qquad k=\mathbb F_p,
\qquad \Lambda=E_8^{\oplus3}.
\tag{1}
\]

Let \(V_F=V_{\Lambda,F}\) and let \(L\) be its standard integral vertex order localized at \(p\). We use the accepted lattice input from the [minimal coordinate countermodel](minimal-coordinate-countermodel.md#the-actual-lattice-and-every-integer-primary-weight) and [primitive lattice construction](primitive-lattice-c2-model.md#integral-input-and-statement): finite free grades, original conformal vector, normalized self-dual invariant form, and preservation by every supplied positive and negative coordinate distribution. Its generic complex VOA is strongly rational and holomorphic, of central charge \(24\).

The standard charge decomposition is

\[
L=\bigoplus_{\gamma\in\Lambda}L_\gamma,
\qquad L_\gamma=H e^\gamma,
\qquad H=L_0.
\tag{2}
\]

Here \(H\) is the integral neutral Heisenberg space, with the usual symmetric-function lattice. The charge sector \(L_\gamma\) has absolute bottom

\[
h_\gamma=\frac{(\gamma,\gamma)}2,
\tag{3}
\]

with primitive one-dimensional bottom \(Re^\gamma\). Charges add under every mode product, while all conformal coordinate distributions preserve charge. The invariant form pairs \(L_\gamma\) perfectly with \(L_{-\gamma}\), grade by grade, and pairs different opposite-charge blocks by zero. In particular its restriction to \(H\) is perfect in every grade. These conclusions follow from the self-duality and charge orthogonality of the standard form.

For \(\alpha\in\Lambda\), write

\[
S_\alpha(t)
=\exp\left(\sum_{n\ge1}\frac{\alpha(-n)}n t^n\right)
=\sum_{m\ge0}h_m(\alpha)t^m.
\tag{4}
\]

Coefficients of finite products of such series span \(H\) integrally; one may take \(\alpha\) from a lattice basis. This is the standard Schur integral form, also described in Huang–Jing, [*Lattice structure of modular vertex algebras*, §2–3](https://arxiv.org/abs/2104.05223). Rational formulas in (4) name actual integral states and do not divide arbitrary states.

## The charge rescaling

Choose a surjective homomorphism

\[
\ell:\Lambda\longrightarrow\mathbb Z
\]

and an irrational real number \(\theta\), for example \(\theta=\sqrt2\). Set

\[
\lambda(\gamma)=\theta\ell(\gamma),
\qquad f(\gamma)=\lceil\lambda(\gamma)\rceil,
\qquad
\boxed{A=A_\lambda=\bigoplus_{\gamma\in\Lambda}\pi^{f(\gamma)}L_\gamma.}
\tag{5}
\]

The exponents are ordinary integers; they may be negative. Only finitely many charges occur in each conformal grade, so every grade of (5) is a finite free full \(R\)-lattice in the original rational grade.

For every \(\gamma,\eta\),

\[
f(\gamma)+f(\eta)\ge f(\gamma+\eta).
\tag{6}
\]

Since the standard products are integral and add charges, (6) gives

\[
(\pi^{f(\gamma)}L_\gamma)_m
(\pi^{f(\eta)}L_\eta)
\subseteq\pi^{f(\gamma+\eta)}L_{\gamma+\eta}
\quad(m\in\mathbb Z).
\tag{7}
\]

Every coordinate distribution preserves each summand up to its unchanged scalar factor. The vacuum and original conformal vector lie in \(H\), where \(f(0)=0\); the weight-zero lattice is exactly \(R\mathbf1\). Thus \(A\) is an actual normalized fully coordinate-stable vertex order with the prescribed generic target.

Charge-perfectness gives its form dual explicitly:

\[
\boxed{
U=A^\#
=\bigoplus_{\gamma\in\Lambda}
\pi^{-f(-\gamma)}L_\gamma
=\bigoplus_{\gamma\in\Lambda}
\pi^{\lfloor\lambda(\gamma)\rfloor}L_\gamma.
}
\tag{8}
\]

The exponent difference is

\[
f(\gamma)+f(-\gamma)
=\begin{cases}
0,&\ell(\gamma)=0,\\
1,&\ell(\gamma)\ne0.
\end{cases}
\tag{9}
\]

Consequently \(B(A,A)\subseteq R\),

\[
\boxed{\pi U\subseteq A\subsetneq U,
\qquad\operatorname{Ann}_R(U/A)=\pi R.}
\tag{10}
\]

This is a uniform conductor for every grade. The construction therefore does not seek an unbounded pairing conductor; it will separate that bound from the stronger return-degree and residual-finiteness conditions.

## Integral neutral Fock transport

We first prove that noncharge gluing cannot produce a larger order. Identify the underlying integral space \(L_\gamma\) with \(H\) by \(a e^\gamma\leftrightarrow a\). Let \(Y_\gamma(a,z)\) denote the neutral-state action under this identification, and let \(Y_0\) be the vacuum action on \(H\).

On the neutral Heisenberg space define

\[
\Delta_\gamma(z)
=\exp\left(\sum_{n\ge1}
\frac{(-1)^{n-1}\gamma(n)}n z^{-n}\right)
=\sum_{j\ge0}\Delta_{\gamma,j}z^{-j}.
\tag{11}
\]

Its coefficients lower oscillator weight, so only finitely many act nontrivially on any fixed state. The Heisenberg commutator applied to (4) gives

\[
\Delta_\gamma(z)
\prod_aS_{\alpha_a}(t_a)
=\prod_a(1+t_a/z)^{(\gamma,\alpha_a)}
\prod_aS_{\alpha_a}(t_a).
\tag{12}
\]

All exponents in the scalar factors are integers, including when they are negative. Equation (12) and the integral spanning property prove

\[
\Delta_{\gamma,j}H\subseteq H,
\qquad \Delta_\gamma(z)^{-1}=\Delta_{-\gamma}(z)
\text{ has the same integrality property.}
\tag{13}
\]

The exact module-field identity is

\[
\boxed{Y_\gamma(a,z)=Y_0(\Delta_\gamma(z)a,z).}
\tag{14}
\]

One can derive it directly in the rational Heisenberg construction. On the charge-\(\gamma\) Fock space, the current \(\alpha(z)\) differs from its neutral action by \((\alpha,\gamma)z^{-1}\). The field of \(\alpha(-n)\mathbf1\) therefore differs by \((-1)^{n-1}(\alpha,\gamma)z^{-n}\). The operator (11) makes exactly this scalar substitution in the creation variables of each normally ordered Heisenberg monomial. This proves (14) on their rational spanning set. Equation (13) makes its coefficient comparison integral on the full symmetric-function lattice.

Taking a coefficient in (14), and then using its inverse, gives

\[
\begin{aligned}
a_m^{(\gamma)}
&=\sum_{j\ge0}(\Delta_{\gamma,j}a)_{m-j}^{(0)},\\
a_m^{(0)}
&=\sum_{j\ge0}(\Delta_{-\gamma,j}a)_{m-j}^{(\gamma)}.
\end{aligned}
\tag{15}
\]

The sums are finite for each label \(a\), and every label belongs to \(H\). Thus the associative operator algebras generated by the neutral modes on the two underlying integral Fock spaces are equal under this vector-space identification. This is equality of their operator images, not an assertion that their representations of the labelled neutral-state algebra are the same.

## Residual Fock sector is simple and distinct

Let \(\mathscr T\) be the associative algebra generated by all neutral \(H\)-modes and the absolute grading projections, acting on the direct sum of the residual charge sectors. Write

\[
M_\gamma=L_\gamma/\pi L_\gamma.
\tag{16}
\]

**Simplicity.** First consider \(M_0=H/\pi H\). A nonzero \(\mathscr T\)-submodule contains a nonzero homogeneous vector \(x\), by the grading projections. The perfect form on that grade supplies an integral homogeneous \(a\in H\) with \(B(a,x)\ne0\) in \(k\). The accepted actual annihilation formula

\[
q_a=(-1)^{\mathrm{wt}(a)}
\sum_{j\ge0}(L_1^{[j]}a)_{2\mathrm{wt}(a)-j-1},
\qquad q_ax=B(a,x)\mathbf1,
\tag{17}
\]

uses only neutral integral labels. It puts the vacuum into that submodule. Creation by \(b_{-1}\mathbf1=b\) then gives all of \(M_0\). Thus \(M_0\) is simple. This argument concerns the full symmetric-function Heisenberg lattice, not only the ordinary current-generated modular Heisenberg algebra.

Equations (13)–(15) transfer the same operator-image argument to every \(M_\gamma\). The grading projections are shifted by the integer \(h_\gamma\), and all of them are included. Hence

\[
\boxed{M_\gamma\text{ is a simple }\mathscr T\text{-module for every }\gamma.}
\tag{18}
\]

**Distinctness.** Modules with different absolute bottoms \(h_\gamma\) cannot be isomorphic as \(\mathscr T\)-modules. At equal bottoms, their bottom spaces are one-dimensional. The zero mode of the integral neutral state \(h_m(\alpha)\) acts there by

\[
o(h_m(\alpha))e^\gamma
=\binom{(\alpha,\gamma)}m e^\gamma.
\tag{19}
\]

This follows from the coefficient of the vacuum in (12)–(14), equivalently the top coefficient of the standard exponential field.

For distinct charges \(\gamma\ne\eta\), choose \(\alpha\in\Lambda\) with \(N=(\alpha,\gamma-\eta)\ne0\). The two sequences in (19) are different modulo \(p\). Indeed, equality of every coefficient would give \((1+t)^N=1\) in \(k[[t]]\). Writing \(N=p^ru\), \(p\nmid u\), its first nonconstant coefficient is \(u t^{p^r}\), also for negative \(N\); it is nonzero. Therefore

\[
\boxed{M_\gamma\not\cong M_\eta\quad(\gamma\ne\eta).}
\tag{20}
\]

The reduction of (5), as a neutral module, is consequently a multiplicity-free direct sum of simple modules:

\[
A/\pi A\cong\bigoplus_{\gamma\in\Lambda}M_\gamma.
\tag{21}
\]

Every \(\mathscr T\)-submodule of (21) is the direct sum of a subset of its charge factors. This is the elementary submodule property of a multiplicity-free semisimple module: a simple summand of a submodule can project nontrivially only to its one isomorphic ambient factor. Each vector has finite support, so the same assertion applies to this infinite direct sum.

No completed limit or integral projection onto a rational Virasoro summand has been used. The charge separation in (21) is forced by actual integral neutral modes and the grading of any proposed overorder.

## Maximality against arbitrary overorders

Let \(B\supseteq A\) be any normalized fully coordinate-stable vertex overorder. The accepted vacuum-pairing bound puts it inside \(U=A^\#\), hence by (10)

\[
A\subseteq B\subseteq\pi^{-1}A.
\tag{22}
\]

Put \(J=\pi B\). It is a graded \(A\)-submodule, so \(J/\pi A\) is a \(\mathscr T\)-submodule of (21). If \(B\ne A\), the last conclusion of the preceding section gives a charge \(\gamma\) whose entire factor occurs in \(J/\pi A\). Lifting and using \(\pi A\subseteq J\) gives

\[
\pi^{f(\gamma)}L_\gamma\subseteq J,
\qquad
\pi^{f(\gamma)-1}L_\gamma\subseteq B.
\tag{23}
\]

Equation (8) excludes \(\ell(\gamma)=0\), so \(x=\lambda(\gamma)\notin\mathbb Z\). Write \(x=k+\beta\), with \(k=\lfloor x\rfloor\) and \(0<\beta<1\). The overorder would contain

\[
y=\pi^k e^\gamma.
\tag{24}
\]

The unit leading coefficient in the lattice exponential product produces, from \(r\) copies of \(y\),

\[
\pm\pi^{rk}e^{r\gamma}.
\tag{25}
\]

Explicitly, at its \(j\)-th step the mode of \(e^\gamma\) acting on \(e^{(j-1)\gamma}\) is \(-(j-1)(\gamma,\gamma)-1\). The old state

\[
\pi^{f(-r\gamma)}e^{-r\gamma}
=\pi^{-\lfloor rx\rfloor}e^{-r\gamma}\in A
\]

then has a unit leading vacuum contraction with (25). Its scalar return is

\[
\boxed{\pm\pi^{rk-\lfloor rx\rfloor}
=\pm\pi^{-\lfloor r\beta\rfloor}.}
\tag{26}
\]

For \(r\beta\ge1\), this lies outside \(R\), contradicting the vacuum normalization of \(B\). Thus no proper \(B\) exists:

\[
\boxed{A_\lambda\text{ is maximal among all normalized fully coordinate-stable vertex overorders.}}
\tag{27}
\]

In particular, maximality was not restricted in advance to charge-graded candidates. The neutral residual decomposition excluded the possible charge mixing before the pure exponential obstruction was applied.

The maximality conclusion itself does not require irrationality. For any additive real functional \(\lambda\) on \(\Lambda\), the same ceiling construction, dual formula (8), neutral-module argument and vacuum return (26) apply. The dual quotient is supported precisely on charges with \(\lambda(\gamma)\notin\mathbb Z\); those are exactly the charges to which the contradiction applies. Thus every such ceiling order is maximal, with conductor at most one, and with conductor zero exactly when \(\lambda(\Lambda)\subseteq\mathbb Z\). Irrationality enters the unbounded-degree and nonfinite-generation conclusions below.

## Exact failed-return degree

For the missing dual seed (24), let \(\nu_A(y)\) be the least number of occurrences of \(y\) in an actual negative-valuation vacuum-return tree using arbitrary old states of \(A\), actual modes, coordinate distributions, and grading projections. The upper bound from (26) is exact.

To see this, take a tree with \(r\) seed occurrences and expand each old state into its finitely many charge components. For one nonzero vacuum term, let the old input charges be \(\eta_1,\ldots,\eta_s\), repeated with their actual occurrences. Charge conservation requires

\[
r\gamma+\eta_1+\cdots+\eta_s=0.
\tag{28}
\]

After removing the scalar factors \(\pi^{rk+\sum_i f(\eta_i)}\), every input belongs to the standard integral form \(L\). All intermediate operations preserve \(L\), so the vacuum coefficient left over is integral. By the ceiling inequality,

\[
rk+\sum_i f(\eta_i)
\ge rk+\left\lceil\lambda\left(\sum_i\eta_i\right)\right\rceil
=rk-\lfloor rx\rfloor
=-\lfloor r\beta\rfloor.
\tag{29}
\]

Thus every such return is integral when \(r\beta<1\). Finite sums of trees do not evade this bound. Combining (26) and (29),

\[
\boxed{\nu_A(\pi^{\lfloor\lambda(\gamma)\rfloor}e^\gamma)
=\left\lceil\frac1{\{\lambda(\gamma)\}}\right\rceil
\qquad(\ell(\gamma)\ne0).}
\tag{30}
\]

This estimate includes arbitrary newly generated field labels, since expanding their expression trees only counts the original seed occurrences. It is not a bound limited to the repeated leading-product witness (25).

There is an explicit unbounded sequence in the one fixed order with \(\theta=\sqrt2\). Choose \(\gamma_0\in\Lambda\) with \(\ell(\gamma_0)=1\), and define positive integers \(a_j,b_j\) by

\[
a_j+b_j\sqrt2=(1+\sqrt2)^{2j+1},
\qquad a_j^2-2b_j^2=-1.
\tag{31}
\]

Then

\[
\beta_j=b_j\sqrt2-a_j
=\frac1{a_j+b_j\sqrt2}\in(0,1),
\qquad\beta_j\longrightarrow0.
\tag{32}
\]

For \(\gamma_j=b_j\gamma_0\) and \(y_j=\pi^{a_j}e^{\gamma_j}\in U\setminus A\), formula (30) gives

\[
\boxed{\nu_A(y_j)=2a_j+1\longrightarrow\infty.}
\tag{33}
\]

The equality follows because \(1/\beta_j=a_j+b_j\sqrt2=2a_j+\beta_j\). Thus one actual maximal order with exact pairing conductor one has no global nonlinear failed-return degree bound. This disproves a converse to the [return-degree conductor implication](maximal-return-compactness.md#return-degree-controls-the-dual-conductor), while respecting that implication itself.

## No finite vertex or ordinary strong generation

Define the ceiling deficit

\[
\epsilon(\gamma)=f(\gamma)-\lambda(\gamma).
\tag{34}
\]

It is zero exactly when \(\ell(\gamma)=0\), and lies strictly between zero and one otherwise.

Take any finite set of states of \(A\). Expand it into homogeneous charge components and enlarge the proposed generating set to include those finitely many components. This only enlarges the generated vertex-coordinate subalgebra. Let \(S\) be its finite charge support. If \(\ell\) vanishes on \(S\), no generated state can have nonzero \(\ell\)-charge. Otherwise put

\[
\epsilon_*=
\min_{\gamma\in S,\,\ell(\gamma)\ne0}\epsilon(\gamma)>0,
\qquad
M=\max_{\gamma\in S}|\ell(\gamma)|>0.
\tag{35}
\]

A tree in these generators with total charge \(\gamma\) needs at least \(|\ell(\gamma)|/M\) occurrences of generators with nonzero \(\ell\)-charge. Factoring their prescribed powers of \(\pi\) leaves an integral standard-lattice expression. The excess exponent relative to \(A_\gamma\) is bounded below by

\[
\sum_i f(\gamma_i)-f(\gamma)
=\sum_i\epsilon(\gamma_i)-\epsilon(\gamma)
\ge\frac{|\ell(\gamma)|}{M}\epsilon_*-1.
\tag{36}
\]

The exponent on the left is an integer. If \(|\ell(\gamma)|>M/\epsilon_*\), it is positive, and every generated state in that charge lies in \(\pi A_\gamma\). All supplied coordinate operations preserve charge and the standard lattice, so allowing them at arbitrary vertices of the tree does not alter the estimate. Neutral inputs, including the vacuum, contribute zero deficit and cannot change \(\ell\)-charge.

The primitive state \(\pi^{f(\gamma)}e^\gamma\in A_\gamma\) is not in \(\pi A_\gamma\). Since charges with arbitrarily large \(|\ell(\gamma)|\) occur, no finite set generates \(A\), even when every supplied coordinate operation is allowed:

\[
\boxed{A_\lambda\text{ is not finitely vertex-generated over }R,
\text{ and in particular is not finitely ordinarily strongly generated.}}
\tag{37}
\]

The same proof applies directly after reduction: the subalgebra of \(A/\pi A\) generated by finitely many states has bounded \(\ell\)-charge support. Hence \(A/\pi A\) is not finitely vertex-generated over \(k\).

For a nonnegative graded vertex algebra with finite-dimensional grades, a finite-dimensional full \(C_2\)-quotient would imply finite vertex generation. Choose finitely many homogeneous lifts of a quotient basis. Beyond their weights, each state is a sum of \(a_{-j}b\), \(j\ge2\), whose nonzero inputs have strictly smaller weights; induction then puts the state in the generated vertex algebra. This argument uses the full negative-product span and no division. Therefore

\[
\boxed{
\dim_k\left((A_\lambda/C_2(A_\lambda))\otimes_R k\right)=\infty.
}
\tag{38}
\]

The full negative-product quotient commutes with reduction because its defining span is bilinear. In particular the integral quotient is not finite over \(R\). No assertion about a rationally projected relation space is involved in (38).

## Two maximal orders above one allowed hull

The order (5) lies within the actual model-selection scope. Choose the finite rational homogeneous strong generating set from the accepted local-model construction, including the original conformal vector. Rescale its finitely many nonconformal generators \(x_i\), of weights \(h_i\), as

\[
y_i=\pi^{Nh_i}x_i.
\tag{39}
\]

There are only finitely many charge components and denominators in these generators. Taking \(N\) sufficiently large puts every \(y_i\) in both \(A_\lambda\) and \(L\), while retaining all finite mode, positive-coordinate and integral nilpotence-witness inequalities of the accepted rescaled-generator construction. The conformal vector remains unscaled and belongs to both orders already.

Let \(H_{\mathrm{seed}}\) be the resulting allowed minimal full coordinate hull. Since both containing orders are mode-closed and fully coordinate-stable,

\[
\boxed{H_{\mathrm{seed}}\subseteq A_\lambda\cap L.}
\tag{40}
\]

The standard \(L\) is itself maximal, because it is self-dual, and it has finite integral full \(C_2\) by the [primitive lattice theorem](primitive-lattice-c2-model.md). Thus the same allowed supplied hull has a good self-dual maximal overorder and the maximal infinite-\(C_2\) overorder (5). They are distinct and therefore incomparable.

There is no uniform conductor from \(A_\lambda\) down to \(H_{\mathrm{seed}}\). Indeed, \(H_{\mathrm{seed}}\subseteq L\), while \(A_\lambda\) contains pure exponentials with arbitrarily negative standard-lattice exponents \(f(\gamma)\), by taking \(\ell(\gamma)\to-\infty\). Consequently

\[
\boxed{\pi^dA_\lambda\not\subseteq H_{\mathrm{seed}}
\quad\text{for every }d\ge0.}
\tag{41}
\]

This supplies an actual target example of the unbounded overorder inclusion used in the [canonical interpolation theorem](maximal-return-compactness.md#canonical-interpolation-of-actual-overorders). Its intermediate orders agree with \(H_{\mathrm{seed}}\) through any prescribed finite weight for sufficiently small positive interpolation parameter, while remaining proper overorders.

## Scope of successive grade maximization

Maximality in (27) means inclusion-maximality. For the displayed \(E_8^{\oplus3}\) example, it does not by itself imply that the particular successive grade-index maximizing construction selects this order. In fact, some root has nonzero \(\ell\)-charge because the roots generate \(\Lambda\). Its opposite root pair contributes a nontrivial discriminant block in \(A_1\), whereas \(L_1\) is self-dual. Thus \(L\) has strictly greater grade-one index over the common seed hull than this \(A\), excluding this \(A\) as the first maximizing choice.

There is a direct rootless specialization for the nondeterministic existence construction. The preceding proofs use only a positive-definite even unimodular lattice, its standard integral form and its charge decomposition, so they apply unchanged to the rank-24 Leech lattice. Its rootlessness is the accepted lattice input recorded in the [earlier Leech construction](../../lin-pei-divisibility/work/lattice-order-four-shift.md#actual-example-without-an-odd-minus-one-pairing). All weight-one states are neutral Heisenberg currents. Consequently, for every irrational ceiling functional,

\[
(A_\lambda)_1=L_1=(L_1)^\#.
\tag{42}
\]

Choose a common allowed seed hull as in (39)–(40). The normalized-pairing index bound of the [maximal-overorder theorem](maximal-coordinate-overorder.md#normalization-and-the-fixed-dual-bound) shows that the self-dual block (42) attains the largest possible grade-one index over that hull. Thus choosing the entire maximal order \(A_\lambda\) at the first step is an allowed maximizing choice. Since it is already maximal, all later steps remain equal to it.

This proves that the successive-maximizer existence construction can select a maximal order with the failures above. It does not assert that every maximizing choice does so, or refute an additional canonical selection condition based on more structure. The standard good maximal order remains available in this specialization too.

## Consequence for the universal route

The new countermodel disproves three automatic implications for maximal normalized fully coordinate-stable orders: finite ordinary strong generation, finite reduced full \(C_2\), and a global bound on nonlinear failed-return degree. It also separates a uniform pairing conductor, here exactly one, from all three conclusions. The [companion residual-filtration construction](irrational-charge-residual-bottom.md) gives actual discriminant submodules with unbounded absolute bottom, so the weak residual-bottom hypothesis fails for this maximal order as well.

These are model-selection counterexamples in an actual target VOA; the rootless specialization also addresses the freedom in the earlier existence construction. The same target has the good maximal order \(L\), and both orders contain an allowed supplied finite-seed hull. Thus the construction does not show that good models fail to exist for any target. A universal positive construction must impose more than maximality, or select maximal orders by additional finite-generation or residual criteria that exclude (5). The universal Lin–Pei proposition remains unresolved.
