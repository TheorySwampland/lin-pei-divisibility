# Charge envelope normalization

Research date: 2026-10-27. The [entry](../ENTRY.md) was read in full. This note gives an actual normalization mechanism for scalar charge orders: every integer subadditive charge cost on a finite-rank charge group has an additive real minorant, and its ceiling defines a containing normalized fully coordinate-stable order with dual conductor at most one relative to a self-dual base. A finite word-cost presentation makes the construction a finite rational linear program. More generally, a supplied charge-graded base of conductor at most \(\delta_0\) gives a containing order of conductor at most \(\delta_0+1\).

This is a conditional construction inside a supplied charge-graded vertex order, with every original mode and every supplied coordinate distribution. It neither replaces the multiplication nor asserts that an arbitrary target has such a base. Its final example shows why an all-height containing order can exist even though no elementary enlargement, and no containing order of finite conductor over the starting order, exists.

## Supplied charge base

Let \(R\) be a discrete valuation ring with uniformizer \(\pi\), fraction field \(F\), and residue field \(k\). Let

\[
\Gamma\cong\mathbb Z^d,
\qquad
L=\bigoplus_{\gamma\in\Gamma}L_\gamma
\subseteq V_F
\tag{1}
\]

be a supplied normalized graded vertex order. Every conformal grade is a finite free full lattice, only finitely many charges occur in a fixed grade, the vacuum and original conformal vector have charge zero, every mode adds charges, and every supplied coordinate distribution preserves charge. Assume the nondegenerate invariant form is charge-orthogonal except between opposite charges and satisfies

\[
B(L,L)\subseteq R,
\qquad
\pi^{\delta_0}L^\#\subseteq L
\quad\text{for some fixed }\delta_0\ge0.
\tag{2}
\]

In particular, the standard self-dual integral form of a positive-definite even unimodular lattice VOA has these properties with \(\delta_0=0\). The actual lattice input, the charge-perfect form, and the integral neutral-mode action used below are recorded in the [irrational charge order](irrational-charge-maximal-order.md).

For an integer function \(f:\Gamma\to\mathbb Z\) with

\[
f(0)=0,
\qquad
f(\gamma+\eta)\le f(\gamma)+f(\eta),
\tag{3}
\]

set

\[
A_f=\bigoplus_{\gamma\in\Gamma}\pi^{f(\gamma)}L_\gamma.
\tag{4}
\]

Negative exponents are allowed. Finite charge support in each conformal grade makes (4) a full grade-wise lattice. Charge addition and (3) prove closure under every original mode, while charge preservation proves stability under every supplied coordinate distribution. The charge-zero lattice is unchanged, so the vacuum, original conformal vector, and weight-zero normalization are retained. Subadditivity gives \(f(\gamma)+f(-\gamma)\ge0\), hence the invariant form remains integral. Thus (4) is an actual normalized fully coordinate-stable vertex order.

## Additive minorant

**Lemma.** Every function satisfying (3) has an additive real minorant

\[
\lambda:\Gamma\longrightarrow\mathbb R,
\qquad
\lambda(\gamma)\le f(\gamma)
\quad(\gamma\in\Gamma).
\tag{5}
\]

**Proof.** Fix a basis \(e_1,\ldots,e_d\) of \(\Gamma\). An additive real function is determined by a vector \(x\in\mathbb R^d\). Consider the system of closed half-space constraints

\[
\langle x,\gamma\rangle\le f(\gamma).
\tag{6}
\]

Every finite subsystem is feasible. Indeed, if the subsystem on \(\gamma_1,\ldots,\gamma_s\) were infeasible, the finite-dimensional Farkas alternative would give nonnegative real numbers \(a_i\) with

\[
\sum_i a_i\gamma_i=0,
\qquad
\sum_i a_i f(\gamma_i)<0.
\tag{7}
\]

All coefficients of the equalities and objective are integers. The nonnegative kernel cone is therefore a rational polyhedral cone, so a witness in (7) can be chosen rational. Clearing denominators gives nonnegative integers \(n_i\) with the same properties. But repeated subadditivity gives

\[
0=f(0)
=f\!\left(\sum_i n_i\gamma_i\right)
\le\sum_i n_i f(\gamma_i)<0,
\tag{8}
\]

a contradiction.

The constraints for \(e_j\) and \(-e_j\) put \(x\) in the compact box

\[
K=\prod_{j=1}^d[-f(-e_j),f(e_j)].
\tag{9}
\]

Each interval is nonempty by (3). Intersect all constraints (6) with \(K\). Every finite collection still has nonempty intersection, since the finitely many box constraints can be included in the subsystem just considered. Compactness of \(K\) now gives a point satisfying all constraints. It defines (5). \(\square\)

Since \(f\) is integer-valued, the stronger rounded inequality follows immediately:

\[
\boxed{g(\gamma):=\lceil\lambda(\gamma)\rceil\le f(\gamma).}
\tag{10}
\]

There need not be a rational solution to the full infinite system. For instance, the costs \(f(n)=\lceil\theta n\rceil\) on \(\mathbb Z\), with irrational \(\theta\), force \(\lambda(n)=\theta n\). The finite rational construction below therefore uses an actual finite cost presentation, not a finite truncation of an arbitrary function.

## Actual containing order

**Theorem.** Under (1)–(3), choose \(\lambda\) from the lemma and put

\[
C_\lambda
=\bigoplus_{\gamma\in\Gamma}
\pi^{\lceil\lambda(\gamma)\rceil}L_\gamma.
\tag{11}
\]

Then

\[
\boxed{A_f\subseteq C_\lambda,
\qquad
\pi^{\delta_0+1}C_\lambda^\#\subseteq C_\lambda.}
\tag{12}
\]

The order \(C_\lambda\) is normalized and fully coordinate-stable, and uses all the original fields and modes of \(V_F\).

**Proof.** The ceiling of an additive real function is subadditive:

\[
\lceil\lambda(\gamma+\eta)\rceil
\le\lceil\lambda(\gamma)\rceil+
\lceil\lambda(\eta)\rceil.
\tag{13}
\]

The argument for (4) therefore proves every closure and normalization assertion for (11). Equation (10) proves the inclusion. Charge orthogonality gives the exact dual formula

\[
(C_\lambda^\#)_\gamma
=\pi^{-\lceil\lambda(-\gamma)\rceil}(L^\#)_\gamma
=\pi^{\lfloor\lambda(\gamma)\rfloor}(L^\#)_\gamma.
\tag{14}
\]

Using (2) and \(1+\lfloor t\rfloor\ge\lceil t\rceil\), one obtains

\[
\pi^{\delta_0+1}(C_\lambda^\#)_\gamma
\subseteq
\pi^{1+\lfloor\lambda(\gamma)\rfloor}L_\gamma
\subseteq
\pi^{\lceil\lambda(\gamma)\rceil}L_\gamma.
\tag{15}
\]

This is uniform over every charge and every conformal grade. \(\square\)

If \(\lambda(\Gamma)\subseteq\mathbb Z\), the extra one in (12) is unnecessary: (14) uses the same additive exponent as (11), and the containing order has conductor at most \(\delta_0\). In particular an integer character rescaling of a self-dual base is self-dual.

For the unprojected scalar channel of the [dual-product collapse](dual-product-return-collapse.md), define

\[
\mathfrak i(C)
=\operatorname{span}_R\{B(u,v):u,v\in C^\#\}\subset F.
\tag{15a}
\]

Equation (12) implies

\[
\boxed{R\subseteq\mathfrak i(C_\lambda)
\subseteq\pi^{-(\delta_0+1)}R.}
\tag{15b}
\]

Indeed, \(\pi^{\delta_0+1}C_\lambda^\#\subseteq C_\lambda\) and \(B(C_\lambda,C_\lambda^\#)\subseteq R\). This controls the original full-state pairing channel itself, with no quasiprimary or other rational projection.

The construction preserves every prescribed seed hull already contained in \(A_f\). If (10) is strict on an occupied charge, then (12) is a strict inclusion. There is a least conformal grade where the orders differ. They agree below that grade, and the index of the containing lattice over any common supplied full lattice is strictly larger at that grade. Thus this is also a genuine competitor improving the first differing grade index; no bounded conductor for \(C_\lambda/A_f\) is required.

## Finite charge cost certificate

Suppose finitely many charges \(\gamma_1,\ldots,\gamma_s\) generate \(\Gamma\) as an additive monoid and carry integer costs \(c_1,\ldots,c_s\). Suppose \(f\) is their finite-valued word-cost function:

\[
f(\gamma)
=\inf\left\{
\sum_{i=1}^s n_i c_i:
n_i\in\mathbb Z_{\ge0},
\ \sum_i n_i\gamma_i=\gamma
\right\},
\qquad f(0)=0.
\tag{16}
\]

The infimum is a minimum, since the costs are integers and the values are finite. Concatenation of words gives (3). The infinitely many inequalities (5) are then equivalent to the finite system

\[
\boxed{\lambda(\gamma_i)\le c_i
\quad(1\le i\le s).}
\tag{17}
\]

Indeed, (5) implies (17) because \(f(\gamma_i)\le c_i\). Conversely, any solution to (17) satisfies

\[
\lambda(\gamma)
=\sum_i n_i\lambda(\gamma_i)
\le\sum_i n_i c_i
\tag{18}
\]

for every word representing \(\gamma\); taking the infimum gives (5).

The finite system is feasible by the lemma, or directly by the same Farkas argument: an infeasibility certificate would be a zero-charge word of negative total cost, contradicting \(f(0)=0\). It has integer coefficients, so it has a rational solution. Consequently one finite rational linear feasibility problem produces a certificate valid for every charge and every conformal grade, and (11) is the corresponding actual containing order.

There is also a ramified version with no rounding loss. Choose a positive integer \(q\) with \(q\lambda(\Gamma)\subseteq\mathbb Z\), and make a finite totally ramified scalar extension \(R\subseteq R'\) with uniformizer \(\varpi\) and \(\pi=u\varpi^q\), \(u\in(R')^\times\). Writing \(L'=R'\otimes_RL\), the order

\[
C'
=\bigoplus_{\gamma\in\Gamma}
\varpi^{q\lambda(\gamma)}L'_\gamma
\tag{19}
\]

contains \(R'\otimes_R A_f\), since \(q\lambda\le qf\). Its exponent is an additive integer character. Base change turns (2) into \(\varpi^{q\delta_0}(L')^\#\subseteq L'\), up to a unit, so the dual conductor of (19) is at most \(q\delta_0\) measured in \(\varpi\). It is self-dual when the supplied base is self-dual. This step clears an actual finite rational certificate; it does not apply to an arbitrary irrational minorant without further input.

A finite word-cost presentation is a hypothesis about the entire scalar charge function. Finite generation of a vertex order by arbitrary states does not by itself establish (16).

There is, however, an exact actual-hull realization of this finite certificate in the standard lattice VOA. Supply the whole neutral order \(H=L_0\) and finitely many pure exponential seeds

\[
y_i=\pi^{c_i}e^{\gamma_i},
\qquad 1\le i\le s,
\tag{19a}
\]

whose charges generate \(\Lambda\) as a monoid. Let \(\mathscr H\) be their full mode and coordinate hull together with \(H\). Then the following conditions are equivalent:

* Every zero-charge word in the seeds has nonnegative total cost.
* The finite rational system (17) is feasible.
* The actual hull \(\mathscr H\) is normalized at weight zero.

The equivalence of the first two conditions is the same rational Farkas argument. In the feasible case, \(\lambda(\gamma)\) is a lower bound on every word cost at charge \(\gamma\), so the function (16) is finite-valued, integer-valued, and has \(f(0)=0\). Every tree in the seeds and neutral states has a total seed charge \(\gamma\) and total seed cost at least \(f(\gamma)\). After its powers of \(\pi\) are removed, it is an actual integral tree in \(L\). Coordinate distributions preserve charge and the same integral lattice. This proves

\[
\mathscr H\subseteq A_f.
\tag{19b}
\]

Conversely, choose a word attaining \(f(\gamma)\). Repeated unit leading products of pure lattice exponentials give \(\pi^{f(\gamma)}e^\gamma\in\mathscr H\). The [integral neutral Fock transport](irrational-charge-maximal-order.md#integral-neutral-fock-transport) identifies the operator algebra generated by all neutral modes on \(L_\gamma\) with its operator algebra on \(H\), under \(ae^\gamma\leftrightarrow a\). Since the vacuum in \(H\) generates every state by \(a_{-1}\mathbf1=a\), its charge counterpart \(e^\gamma\) integrally generates the full sector \(L_\gamma\) under those neutral modes. Thus \(\pi^{f(\gamma)}L_\gamma\subseteq\mathscr H\), and

\[
\boxed{\mathscr H=A_f.}
\tag{19c}
\]

This proves normalized weight zero under either of the first two conditions. If instead some zero-charge word has negative total cost, repeated leading products of its seeds put a negative power of \(\pi\) times \(\mathbf1\) into \(\mathscr H\), so normalization fails. This proves the remaining implication.

Consequently the finite rational certificate produces (11), and after ramification (19), for an explicitly supplied full vertex hull, not only for abstract scalar data. The finite seed set is relative to the entire supplied neutral order \(H\); this statement does not replace that input by finitely many neutral current generators.

## Consequence for scalar lattice order

Specialize to the standard self-dual lattice order \(L=V_{\Lambda,R}\), where \(\Lambda\) is a positive-definite even unimodular lattice. Every charge occurs, and its bottom contains a primitive exponential \(e^\gamma\). The leading product is

\[
(e^\gamma)_{-(\gamma,\eta)-1}e^\eta
=\varepsilon(\gamma,\eta)e^{\gamma+\eta},
\qquad \varepsilon(\gamma,\eta)\in R^\times.
\tag{20}
\]

Therefore a scalar lattice (4) with \(f(0)=0\) is closed under every mode if and only if \(f\) is subadditive: sufficiency was proved above, and necessity follows from (20). There is no hidden condition on high oscillator states in this equivalence.

Charge-perfectness gives

\[
(A_f^\#)_\gamma=\pi^{-f(-\gamma)}L_\gamma,
\qquad
d_f(\gamma):=f(\gamma)+f(-\gamma)\ge0.
\tag{21}
\]

Each opposite-charge block has pairing defect \(d_f(\gamma)\), and the uniform dual conductor is \(\sup_\gamma d_f(\gamma)\), if this supremum is finite. For (11),

\[
d_g(\gamma)
=\lceil\lambda(\gamma)\rceil+
\lceil-\lambda(\gamma)\rceil
\in\{0,1\}.
\tag{22}
\]

More precisely, write \(\epsilon_\gamma=d_g(\gamma)\). Opposite dual charges in (14) have exponent sum

\[
\lfloor\lambda(\gamma)\rfloor+
\lfloor-\lambda(\gamma)\rfloor
=-\epsilon_\gamma.
\tag{22a}
\]

Their underlying lattice pairing is perfect. Therefore the original unprojected ideal (15a) is exactly

\[
\boxed{
\mathfrak i(C_\lambda)
=\begin{cases}
R,&\lambda(\Lambda)\subseteq\mathbb Z,\\
\pi^{-1}R,&\lambda(\Lambda)\not\subseteq\mathbb Z.
\end{cases}}
\tag{22b}
\]

This computes the fixed scalar return source after the accepted collapse, in addition to bounding \(C_\lambda^\#/C_\lambda\).

In particular, if \(d_f(\gamma)\ge2\) for any charge, then (10) must be strict on that charge or its opposite. Such an order has a genuine strict normalized coordinate overorder with uniform dual conductor at most one.

It follows that every scalar lattice order maximal even just among scalar charge orders has

\[
\boxed{f=\lceil\lambda\rceil
\text{ for an additive real }\lambda.}
\tag{23}
\]

Conversely, the [ceiling-order maximality theorem](irrational-charge-maximal-order.md#maximality-against-arbitrary-overorders) proves that every order in (23) is maximal against arbitrary normalized fully coordinate-stable graded overorders, including those initially allowed to mix charges. Thus (23) classifies the maximal scalar charge orders, and every one has dual conductor at most one. This conclusion does not assert finite full \(C_2\) or finite ordinary strong generation: the irrational ceiling examples have neither property.

## Deep discriminant without elementary enlargement

The preceding construction need not be achievable through elementary enlargements. Fix a surjective additive map \(\ell:\Lambda\to\mathbb Z\) and an integer \(N\ge1\), and put

\[
f_N(\gamma)=N|\ell(\gamma)|,
\qquad
A_N=A_{f_N}.
\tag{24}
\]

This is an actual normalized fully coordinate-stable order, and

\[
d_{f_N}(\gamma)=2N|\ell(\gamma)|
\tag{25}
\]

is unbounded, so \(\mathfrak i(A_N)=F\). The additive minorant \(\lambda=0\) supplies the strict self-dual containing order \(L\), for which \(\mathfrak i(L)=R\). Its conductor over \(A_N\) is unbounded: on a charge with \(|\ell(\gamma)|>a/N\), one has \(\pi^aL_\gamma\not\subseteq(A_N)_\gamma\).

Nevertheless there is no proper normalized coordinate order \(B\) with

\[
A_N\subsetneq B\subseteq\pi^{-1}A_N.
\tag{26}
\]

To prove this, use the full neutral lattice \(H=L_0\subseteq A_N\). The [integral neutral-mode argument](irrational-charge-maximal-order.md#residual-fock-sector-is-simple-and-distinct) proves that, under all neutral modes and the absolute grading projections, every residual Fock sector \(M_\gamma=L_\gamma/\pi L_\gamma\) is simple and distinct from every other sector. Scalar charge rescaling does not change this statement. Thus

\[
A_N/\pi A_N\cong\bigoplus_{\gamma\in\Lambda}M_\gamma
\tag{27}
\]

is a multiplicity-free semisimple neutral module. If (26) held, \(J=\pi B\) would give a nonzero submodule \(J/\pi A_N\). It contains an entire charge factor, and lifting its bottom vector gives

\[
y=\pi^{f_N(\gamma)-1}e^\gamma\in B
\tag{28}
\]

for some charge \(\gamma\). If \(\ell(\gamma)=0\), the leading vacuum contraction with the old state \(e^{-\gamma}\in A_N\) is a unit times \(\pi^{-1}\mathbf1\), contradicting normalization. If \(\ell(\gamma)\ne0\), the leading self-product of (28) is a unit times

\[
\pi^{2f_N(\gamma)-2}e^{2\gamma},
\tag{29}
\]

whereas \(f_N(2\gamma)=2f_N(\gamma)\). It therefore lies outside \(\pi^{-1}A_N\), contradicting (26). This proves the claim.

In fact, no proper overorder has finite conductor over \(A_N\). For any proper overorder \(B\) satisfying \(\pi^aB\subseteq A_N\), take the smallest such \(a\ge1\). Then

\[
C=A_N+\pi^{a-1}B
\tag{30}
\]

is a normalized fully coordinate-stable order: mixed products lie in \(\pi^{a-1}B\), and products of two new summands lie in \(\pi^{2a-2}B\subseteq\pi^{a-1}B\). Minimality of \(a\) makes \(C\) proper, while \(\pi C\subseteq A_N\). This contradicts the elementary case just proved.

Finally, the high discriminant ideals are explicit. For any scalar lattice order,

\[
(D_k)_\gamma
:=(A_f\cap\pi^kA_f^\#)_\gamma
=\pi^{f(\gamma)+\max\{0,k-d_f(\gamma)\}}L_\gamma.
\tag{31}
\]

For (24), choose a nonzero charge with \(2N|\ell(\gamma)|\ge k\). Both the charge \(\gamma\) and charge \(2\gamma\) components of \(D_k\) equal their components of \(A_N\). Consequently the primitive leading product (20) gives

\[
(\pi A_N+D_k)_m(\pi A_N+D_k)
\not\subseteq\pi(\pi A_N+D_k)
\tag{32}
\]

for the self-product mode \(m=-(\gamma,\gamma)-1\). Thus no depth \(k\) makes the canonical candidate \(\pi^{-1}(\pi A_N+D_k)\) an order. The argument survives every finite ramified scalar extension: up to unit factors, (24) simply replaces \(N\) by the ramification index times \(N\).

This example separates the actual positive conclusion (12) from a local division argument. The containing self-dual order exists and strictly improves a first grade index, while every elementary candidate fails and every proper containing order has unbounded conductor over the starting order. High pairing depth alone does not provide the multiplicative divisibility needed for elementary adjunction.
