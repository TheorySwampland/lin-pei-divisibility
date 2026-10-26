# Maximal coordinate overorder and radical adjunction

Research date: 2026-10-27, continuing from `a49dd72`. The [entry](../ENTRY.md) and current checkpoint were reread. Maximal normalized fully coordinate-stable vertex overorders exist without the residual bottom bound. More concretely, adjoining any finite set of actual rational states has an exact dichotomy: its mode and coordinate closure is either the least normalized overorder containing those states, or the whole generic VOA. Inadmissibility therefore has a finite actual vacuum-return certificate, although no uniform bound on that certificate is supplied.

For an elementary enlargement, there is an exact residual criterion. A coordinate-stable ideal \(J\), with \(\pi A\subseteq J\subseteq A\), can be divided by \(\pi\) precisely when every actual mode product satisfies \(J_mJ\subseteq\pi J\). This is a square-zero condition modulo \(\pi\), followed by a well-defined divided-product obstruction. Every uniformly commensurable overorder factors into such elementary steps. The missing uniform conductor is therefore precisely where this local test stops short of a general finite maximality test.

Maximality does not force the residual invariant-form radical to vanish or to be nilpotent under all modes: the accepted actual conformal-line target supplies a counterexample to both implications. This is not a counterexample to maximality implying full \(C_2\)-finiteness. The finite-bottom and cofiniteness questions remain open.

## Normalization and the fixed dual bound

Let \(R\) be the supplied characteristic-zero DVR, with uniformizer \(\pi\), fraction field \(F\), and residue field \(k\). Let \(A\subset V_F\) be an actual normalized fully coordinate-stable vertex order of the target. Thus its grades are finite free, its generic fiber is \(V_F\), its vacuum grade is \(R\mathbf1\), and it contains the original conformal vector. Write \(B\) for the normalized invariant pairing and put

\[
U=A^\#.
\tag{1}
\]

A normalized overorder means a graded vertex order \(A'\supseteq A\) retaining these coordinate operations, the original conformal vector, and \(A'_0=R\mathbf1\). Pairing integrality follows from these requirements rather than constituting an additional selection hypothesis. For homogeneous \(a\) of weight \(h\), define the actual finite annihilation operator

\[
q_a=(-1)^h\sum_{j\ge0}
\left(L_1^{[j]}a\right)_{2h-j-1},
\qquad L_1^{[j]}=\frac{L_1^j}{j!}.
\tag{2}
\]

Invariance gives, for \(x\in(V_F)_h\),

\[
q_ax=B(a,x)\mathbf1.
\tag{3}
\]

If \(a,x\in A'\), all labels in (2) belong to \(A'\), and its vacuum normalization makes (3) integral. In particular,

\[
\boxed{B(A',A')\subseteq R,
\qquad A\subseteq A'\subseteq U.}
\tag{4}
\]

The second inclusion can also be tested using only the old labels \(a\in A\) in (2). It retains the full actual state; rational vacuum-Virasoro projection is not used.

Let

\[
d_h=v_\pi\det\operatorname{Gram}(A_h).
\tag{5}
\]

For any overorder, the lattice-index identity gives

\[
v_\pi\det\operatorname{Gram}(A'_h)
=d_h-2\operatorname{length}_R(A'_h/A_h)\ge0.
\]

Consequently

\[
\boxed{\operatorname{length}_R(A'_h/A_h)
\le\left\lfloor\frac{d_h}{2}\right\rfloor.}
\tag{6}
\]

This grade-wise bound requires neither a bound on all \(d_h\) nor a congruence diagonalization of the pairing, and applies at two as well as three.

## Maximal existence without a bottom bound

**Theorem.** Every supplied order \(A\) has a maximal normalized fully coordinate-stable vertex overorder.

For a direct graded construction, let \(A^{(0)}=A\). At stage \(h\ge1\), choose an overorder \(A^{(h)}\supseteq A^{(h-1)}\) maximizing

\[
\operatorname{length}_R(A^{(h)}_h/A_h)
\tag{7}
\]

among all normalized overorders of \(A^{(h-1)}\). The admissible set is nonempty, and its possible lengths are integers bounded by (6), so a maximum is attained. A later enlargement cannot alter any previously maximized grade. Define

\[
A^{\max}=\bigcup_{h\ge0}A^{(h)}.
\tag{8}
\]

Each fixed grade stabilizes after it has been maximized; equivalently, the union in that grade is a submodule of the fixed finite lattice \(U_h\). Thus every grade of (8) is finite free of full rank. Any finite pair of its states belongs to one stage, so all their mode products lie in the union. Coordinate stability and normalized vacuum follow in the same way. Hence (8) is an actual normalized overorder.

If \(A''\supsetneq A^{\max}\) were another overorder, some grade \(h\) would have a strictly greater index than \(A^{(h)}_h\). But \(A''\) was an admissible competitor over \(A^{(h-1)}\) in (7), a contradiction. This proves maximality.

Alternatively, every chain has the same kind of bounded grade-wise union, so Zorn's lemma applies inside the set of graded submodules of \(U\). The graded proof shows what existence does and does not provide: every finite initial block eventually stabilizes, but no finite stage is proved globally maximal. Choosing the maximizer in (7) is not asserted to be an effective finite calculation. In particular, this does not replace the [finite-bottom hypothesis](bounded-bottom-overorder.md#exact-residual-hypothesis) by an algorithm.

## Actual seed closure and finite failure

Let \(Y\) be a finite set of homogeneous rational states of \(V_F\). Denote by

\[
\mathcal G(A;Y)
\tag{9}
\]

the graded \(R\)-span generated by \(A\cup Y\) under all actual state modes and all supplied coordinate distributions. Each element of this span is obtained using finitely many operations. No rational projection or quotient relation is included among those operations.

**Seed dichotomy.** Exactly one of the following holds:

\[
\boxed{
\begin{aligned}
\mathcal G(A;Y)\subseteq U
&\Longrightarrow\mathcal G(A;Y)
\text{ is the least normalized coordinate overorder containing }Y;\\
\mathcal G(A;Y)\not\subseteq U
&\Longrightarrow\mathcal G(A;Y)=V_F.
\end{aligned}}
\tag{10}
\]

For the first assertion, every grade lies in the finite free \(U_h\) and contains \(A_h\). The closure is therefore a finite free full lattice in each grade. Its vacuum grade lies between \(A_0=R\mathbf1\) and \(U_0=R\mathbf1\), so it is normalized. All other requirements hold by construction, and every proposed overorder containing \(Y\) contains this closure.

For the second assertion, take a homogeneous generated state \(x\notin U\). Some old homogeneous \(a\in A\) satisfies

\[
\lambda=B(a,x)\notin R.
\tag{11}
\]

The finite operator (2), whose labels already lie in \(A\), gives \(\lambda\mathbf1\in\mathcal G(A;Y)\). Since \(v_\pi(\lambda)<0\), scalar multiplication by an element of \(R\) first produces \(\pi^{-1}\mathbf1\). Repeated \((-1)\)-products then give \(F\mathbf1\). Applying those scalar vacua to \(A\) gives \(FA=V_F\), proving (10).

Thus absence of a normalized overorder containing \(Y\) always has a finite certificate: an actual finite mode/coordinate expression in the old states and \(Y\) returning a vacuum scalar of negative valuation. Conversely such a return rules out every normalized overorder containing the seeds. The weight, length, and intermediate states of that expression are not bounded here.

For a maximal order the criterion becomes

\[
\boxed{
A\text{ maximal}
\iff
\mathcal G(A;\{y\})=V_F
\text{ for every homogeneous }y\in U\setminus A.
}
\tag{12}
\]

Indeed, an admissible missing seed would supply a proper overorder by (10); conversely, any proper graded overorder has such a homogeneous seed by (4). Maximality therefore forces pointwise finite actual vacuum-return obstructions. It does not supply a common finite return table or a bound on the absolute lowest weights of residual modules.

There is a precise distinction from the linear module problem. If \(y\in U\), every word using only old \(A\)-modes and the supplied coordinates stays in \(U\), whose vacuum grade is \(R\mathbf1\). Its vacuum return is therefore integral. At the first exit from \(U\), a mode product must have two inputs outside \(A\): an old \(A\)-input preserves \(U\) on either side, using its module structure and integral skew symmetry. A negative-vacuum certificate for such a seed therefore uses genuinely new state multiplication. Maximality's nonlinear certificate is not itself a bounded annihilation path for a residual \(A\)-module.

The same closure argument gives a least normalized overorder for every admissible seed set without the bottom hypothesis. The stronger [finite saturation theorem](coordinate-digit-overorder.md#terminating-product-saturation) remains different: its supplied finite tables make successful saturation terminate after a globally bounded number of strict steps. The present union argument does not give that termination.

## Exact elementary adjunction

Let \(J\) be a graded \(R\)-submodule satisfying

\[
\pi A\subseteq J\subseteq A,
\qquad A_J=\pi^{-1}J.
\tag{13}
\]

This is the general form of an intermediate lattice \(A\subseteq A_J\subseteq\pi^{-1}A\). For an expression \(A+\pi^{-1}K\), use \(J=\pi A+K\).

**Elementary criterion.** The lattice \(A_J\) is a normalized fully coordinate-stable vertex overorder if and only if

\[
\boxed{
J_0=\pi R\mathbf1,\qquad
J\text{ is stable under the supplied coordinates},\qquad
J_mJ\subseteq\pi J\quad(m\in\mathbb Z).
}
\tag{14}
\]

The last condition is literal mode closure after multiplying both inputs by \(\pi\):

\[
(j/\pi)_m(k/\pi)=j_mk/\pi^2\in\pi^{-1}J
\iff j_mk\in\pi J.
\tag{15}
\]

The other two conditions are exactly vacuum normalization and coordinate stability. Finite free full grades and the original conformal vector follow from (13). Pairing integrality then follows from (2)–(3).

The product condition also makes \(J\) an actual two-sided \(A\)-ideal: for \(a\in A\), \(j\in J\), apply it to \(\pi a,j\) and cancel \(\pi\). In particular every elementary overorder supplies such an ideal; ideal stability is not an omitted extra premise. The enlargement is strict precisely when \(J/\pi A\ne0\).

## Residual ideal and divided product

Write \(\overline A=A/\pi A\), and define

\[
D=A\cap\pi U,
\qquad \overline D=D/\pi A.
\tag{16}
\]

The row \(D\) is a coordinate-stable \(A\)-ideal. Its reduction \(\overline D\) is the radical of the induced invariant form on \(\overline A\). It is also the unique maximal proper graded ideal stable under the supplied coordinates. Indeed, any such ideal \(\overline J\) has zero vacuum grade. For its inverse image \(J\), apply (2)–(3) with \(a\in J\), \(x\in A\): every vacuum return belongs to \(J_0=\pi R\mathbf1\). Thus

\[
B(J,A)\subseteq\pi R,
\qquad J\subseteq D.
\tag{17}
\]

Since \(D_0=\pi R\mathbf1\), the form radical itself is proper. This observation holds for every normalized order, without maximality.

Now let \(\overline J\subseteq\overline A\) be a graded coordinate-stable ideal with zero vacuum grade, and let \(J\) be its inverse image. The first condition for (14) is that it be square zero under every mode:

\[
\overline J_m\overline J=0\quad(m\in\mathbb Z),
\qquad\text{equivalently }J_mJ\subseteq\pi A.
\tag{18}
\]

When (18) holds, define the actual divided-product maps

\[
\boxed{
\mu_m:\overline J\otimes_k\overline J\longrightarrow A/J,
\qquad
\mu_m(\overline j,\overline k)=\frac{j_mk}{\pi}+J.
}
\tag{19}
\]

They are well-defined. Replacing \(j,k\) by \(j+\pi a,k+\pi b\) changes the displayed state by

\[
a_mk+j_mb+\pi a_mb\in J,
\tag{20}
\]

using the two-sided ideal property. The target is a \(k\)-module because \(\pi A\subseteq J\).

Equations (14), (18), and (19) give the exact residual test

\[
\boxed{
A_J\text{ is an overorder}
\iff
\overline J\text{ is square zero under all modes and }
\mu_m=0\text{ for every }m.
}
\tag{21}
\]

Here the stated grading, coordinate stability, ideal, and vacuum hypotheses on \(\overline J\) are retained. Its containment in the form radical follows from (17). The maps (19) retain all lowering and vacuum returns; they cannot be tested from the \((-1)\)-product in a \(C_2\)-quotient alone. Their vacuum components include the second pairing divisibility required for dividing both inputs.

In particular, maximality excludes every nonzero ideal satisfying (21). It does not exclude a square-zero ideal whose divided-product map is nonzero, nor does it force the entire form radical to be square zero. Failure of (21) excludes the specified elementary lattice, not every possible larger overorder containing some of its seeds; the latter question is governed by the full closure (10).

## The full radical criterion

For the particular ideal \(D\) in (16), the divided-product condition has an equivalent pairing form:

\[
\boxed{
\pi^{-1}D\text{ is a normalized coordinate overorder}
\iff
D_mD\subseteq\pi A\text{ for all }m
\quad\text{and}\quad
B(D,D)\subseteq\pi^2R.
}
\tag{22}
\]

Necessity follows from (14) and pairing integrality of \(\pi^{-1}D\). For sufficiency, take \(x,y\in D\) and test \(x_my\) against \(a\in A\). The integral adjoint formula gives

\[
B(x_my,a)=B(y,(x_m)^\dagger a)\in\pi^2R,
\tag{23}
\]

because the adjoint labels are positive divided-coordinate transforms of \(x\), all in \(D\), and \(D\) is a two-sided ideal. Hence \(D_mD\subseteq\pi^2U\). Combining this with the first condition on the right of (22) gives

\[
D_mD\subseteq\pi A\cap\pi^2U
=\pi(A\cap\pi U)=\pi D,
\tag{24}
\]

which is (14). Thus, when a nonzero residual form radical cannot be divided at a maximal order, either its actual residual products are not all zero, or its pairing has a nonzero first residue at the next division. For smaller subideals of \(D\), the full maps (19), not merely their pairing components, remain necessary.

## A bounded extension factors into elementary steps

Suppose \(A'\supseteq A\) is a normalized coordinate overorder with one uniform conductor

\[
\pi^dA'\subseteq A,
\qquad d\ge0.
\tag{25}
\]

For \(0\le i\le d\), put

\[
A_i=A+\pi^{d-i}A'.
\tag{26}
\]

These are actual normalized coordinate overorders: mixed products remain in the scaled \(A'\)-summand, and products of two scaled states have at least the same scalar factor. They satisfy

\[
\boxed{
A_0=A,\qquad A_d=A',\qquad
A_{i-1}\subseteq A_i\subseteq\pi^{-1}A_{i-1}.
}
\tag{27}
\]

Every nontrivial step is therefore of the form (13)–(14), with \(J_i=\pi A_i\subseteq A_{i-1}\). It follows that

\[
\boxed{
\text{No proper elementary overorder of }A
\iff
\text{No proper normalized overorder uniformly commensurable with }A.
}
\tag{28}
\]

The forward implication uses the first strict step of (27); the reverse implication uses conductor one for an elementary extension. The assertion does not silently quantify over extensions with unbounded grade-wise conductors.

Under the accepted bottom hypothesis, \(\pi^\delta U\subseteq A\), so every overorder in (4) satisfies (25) and (28) becomes an absolute maximality criterion. Without that hypothesis or another uniform conductor theorem, (28) is its exact scope. Maximal existence in (8) does not provide such a conductor.

## An actual residual boundary

Consider the accepted actual target with

\[
V_2=F\omega,\qquad c=24n,\qquad 3\nmid n.
\tag{29}
\]

This branch is nonempty: the inherited [one-dimensional weight-two construction](../../lin-pei-divisibility/work/one-dimensional-weight-two-voa.md#result) supplies \(n=2^{10414}\). Only its already established existence is used here.

Work at three. The accepted [conformal-line saturation](module-multiplication-descent.md#the-conformal-line-branch-retains-a-proper-critical-ideal) applies to every normalized coordinate vertex order of this target, including every maximal order constructed above:

\[
A_2=R\omega,\qquad B(\omega,\omega)=12n\in3R.
\tag{30}
\]

Hence \(\overline\omega\ne0\) belongs to the residual form radical \(\overline D\). Nevertheless its literal mode product is

\[
\boxed{\overline\omega_1\overline\omega
=2\overline\omega\ne0.}
\tag{31}
\]

Repeated use of this mode returns \(2^{r-1}\overline\omega\ne0\) from \(r\) copies. Thus the radical at these actual maximal orders is neither zero nor nilpotent when ideal powers include all vertex modes. This does not concern nilpotence for the commutative \((-1)\)-product in the full \(C_2\)-quotient; (31) uses the positive mode \(1\).

There is also a concrete separation between coordinate/pairing admissibility and vertex closure. Choose the coefficient DVR so that \(e=v_\pi(3)\ge2\), for example by the permitted quadratic ramification, and then choose a maximal overorder over that DVR. Put

\[
I=A\cap3U,\qquad J=\pi A+I,
\qquad E=\pi^{-1}J=A+\pi^{-1}I.
\tag{32}
\]

The lattice \(E\) is a normalized fully coordinate-stable \(A\)-module. Its pairing is integral: the three contributions to \(B(J,J)\) lie in \(\pi^2R\), \(3\pi R\), and \(3R\), respectively, all contained in \(\pi^2R\). But \(\omega\in I\), and (30) gives \(E_2=\pi^{-1}R\omega\). Therefore

\[
\boxed{
(\omega/\pi)_1(\omega/\pi)=2\omega/\pi^2\notin E_2.
}
\tag{33}
\]

This candidate passes the whole pairing test and all supplied coordinate operations, but fails actual mode closure already in weight two. Its failure is the first condition of (21), not a missing choice of self-dual midpoint. No midpoint is assumed to be a vertex algebra anywhere in the argument.

The separate [mixed-primary calculation](mixed-primary-coordinate-boundary.md#exact-binomial-polynomial-conductor) supplies another actual boundary: a standard self-dual lattice model is already maximal and cofinite, yet its rational vacuum-Virasoro projection sends an actual mixed negative product outside every vertex lattice. Thus maximality does not provide integral projection either. Full mixed products and their complementary states must remain in any proposed use of (14), (19), or (12).

## Remaining uniform step

The positive result is existence of maximal models and an exact pointwise admissibility mechanism using actual multiplication. Every inadmissible seed has a finite vacuum-return certificate, and every bounded-conductor improvement decomposes into the explicit radical-ideal tests above. Neither statement provides a uniform degree or path-length bound on all missing seeds.

The residual bottom route needs such additional information in its stated category, for example a bound on absolute bottom weights or finite span of the coordinate states in the actual linear level-zero presentation. Surviving coordinate \(C_2\)-classes do not automatically supply an ideal satisfying (21). Even abundant unit-paired nonconformal states do not suffice, as shown by the independent mixed-primary note. Conversely, no example above proves that a maximal normalized coordinate order has an infinite full \(C_2\)-quotient. That implication and the universal arithmetic target remain unresolved.
