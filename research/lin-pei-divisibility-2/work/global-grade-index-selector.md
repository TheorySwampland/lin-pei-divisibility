# Global grade-index selector

Research date: 2026-10-27, continuing from clean commit `3f2ace2`. The [entry](../ENTRY.md) and current next step were read in full. Over a DVR with finite residue field, the normalized fully coordinate-stable overorders of one fixed supplied hull form a compact space. There is therefore a lexicographically greatest complete sequence of grade indices, and at least one actual order attains it.

This construction retains every order whose **index profile** has the selected prefix. It does not choose an entire order at an early stage and restrict all later competitors to its overorders. The distinction excludes the known irrational charge models: a rational charge model above the same finite-seed hull improves their indices in every grade and strictly improves a later one. No general cofiniteness theorem for the new selector is proved.

There is a second exact selection statement. The smallest achievable global pairing conductor equals the supremum of the smallest achievable finite-horizon conductors. If that supremum is finite, an actual maximal order realizes it; one can then maximize its full index profile within that conductor bound. These are existence and optimization statements, not effective finite closure tests.

## Fixed actual order space

Let \(R\) be a characteristic-zero DVR with uniformizer \(\pi\), fraction field \(F\), and residue field \(k\). Let \(H\subset V_F\) be a supplied normalized fully coordinate-stable vertex order with finite free grades, the original conformal vector, and \(H_0=R\mathbf1\). Use the original normalized nondegenerate invariant pairing and put

\[
U=H^\#.
\tag{1}
\]

The [actual vacuum-pairing bound](maximal-coordinate-overorder.md#normalization-and-the-fixed-dual-bound) puts every normalized coordinate overorder \(A\supseteq H\) inside \(U\). Write

\[
\mathcal O_R(H)
=\{A:H\subseteq A\subseteq U,
\ A\text{ is a normalized fully coordinate-stable vertex order}\}.
\tag{2}
\]

The order \(H\) itself belongs to this set. No residual bottom, full \(C_2\), or uniform conductor hypothesis is imposed.

For each grade, let

\[
\mathscr L_h
=\{M_h:H_h\subseteq M_h\subseteq U_h,
\ M_h\text{ an }R\text{-submodule}\},
\qquad
X=\prod_{h\ge0}\mathscr L_h.
\tag{3}
\]

Every member of \(\mathscr L_h\) is automatically a finite free full lattice. It is the inverse image of a submodule of the finite-length module \(U_h/H_h\).

Assume for now that \(k\) has finite cardinality \(q\). If \(d_h=\operatorname{length}_R(U_h/H_h)\), this quotient has \(q^{d_h}\) elements. Thus each \(\mathscr L_h\) is a finite set. Give it the discrete topology and give \(X\) the product topology. Then \(X\) is compact. This uses finite quotient rings of \(R\), not completeness of \(R\).

## Actual product closure is closed

A point of \(X\) defines the graded lattice \(M=\bigoplus_hM_h\). Its generic fiber, original conformal vector and normalized vacuum grade are already fixed by (3).

For fixed homogeneous grades \(a,b\) and a mode \(m\), its output grade is \(c=a+b-m-1\). When \(c\ge0\), the condition

\[
(M_a)_mM_b\subseteq M_c
\tag{4}
\]

depends on only the three finite lattice coordinates \(M_a,M_b,M_c\). It therefore defines a clopen cylinder in \(X\). If \(c<0\), the generic nonnegative grading makes the output zero.

Likewise, each supplied homogeneous coordinate distribution \(D\), with a fixed weight shift, gives conditions

\[
DM_a\subseteq M_{a+\deg D}
\tag{5}
\]

depending on finitely many coordinates. One can impose the homogeneous coefficients separately; a fixed coefficient acting on a fixed finite grade has finite output support. Intersecting (4) and (5) for all actual modes and coordinate coefficients gives exactly (2). Hence

\[
\boxed{\mathcal O_R(H)\text{ is a nonempty closed, and therefore compact, subspace of }X.}
\tag{6}
\]

There is no restriction on how high intermediate grades in a mode word may be. Every individual failure is visible in finitely many grade coordinates, so its complement is open; imposing all those conditions retains the full algebraic structure. The topology does not replace it by an internally truncated multiplication table.

Equivalently, a sequence of orders that eventually has a fixed lattice in each grade has an actual order as its grade-wise limit. For any pair of states and any one operation, all input and output grades have stabilized at a sufficiently late term, proving closure in the limit. No state is an infinite sum across grades.

## A complete optimal profile is attained

For \(A\in\mathcal O_R(H)\), define its index in grade \(h\) by

\[
i_h(A)=\operatorname{length}_R(A_h/H_h).
\tag{7}
\]

It is a continuous integer-valued function of one finite coordinate. The integral pairing gives the familiar finite bound

\[
0\le i_h(A)\le\left\lfloor\frac{d_h}{2}\right\rfloor.
\tag{8}
\]

Set \(\mathcal F_0=\mathcal O_R(H)\). Recursively, for \(h\ge1\), put

\[
\begin{aligned}
I_h&=\max\{i_h(A):A\in\mathcal F_{h-1}\},\\
\mathcal F_h&=\{A\in\mathcal F_{h-1}:i_h(A)=I_h\}.
\end{aligned}
\tag{9}
\]

Each maximum exists because the possible indices form a finite nonempty set. Each \(\mathcal F_h\) is nonempty and compact, and the sets are nested. Compactness supplies

\[
\boxed{\mathcal F_\infty=\bigcap_{h\ge0}\mathcal F_h\ne\varnothing.}
\tag{10}
\]

Every order in (10) has the same entire profile \(I=(I_1,I_2,\ldots)\). For any competing order \(B\), either its profile is \(I\), or at the first grade \(h\) where they differ, \(B\in\mathcal F_{h-1}\) and \(i_h(B)<I_h\). Thus

\[
\boxed{I\text{ is the lexicographically greatest complete index profile, and actual orders attain it.}}
\tag{11}
\]

The optimal profile is unique. The attaining order need not be unique; its full fiber \(\mathcal F_\infty\) is a nonempty compact set.

A direct diagonal construction gives the same conclusion. Choose one order attaining each finite prefix in (9). Pass successively to subsequences on which grades one, two and so forth have fixed lattices, using the finiteness of each \(\mathscr L_h\). The resulting grade-wise limit is actual by (4)–(6) and attains every selected index. This description emphasizes why no completion of the coefficient ring is needed.

## Consequence and limit of the index optimum

Every attainer is inclusion-maximal. Indeed, a proper normalized overorder of an attainer still contains \(H\); it increases the index in at least one grade and never decreases it in any grade, contradicting (11).

More generally, no attainer is strictly dominated in all-grade index comparison:

\[
\boxed{
A\in\mathcal F_\infty,\quad
i_h(B)\ge i_h(A)\ \forall h
\quad\Longrightarrow\quad
i_h(B)=i_h(A)\ \forall h.
}
\tag{12}
\]

The competing \(B\) need not contain \(A\). The first strict increase in (12), if it existed, would contradict lexicographic optimality. This is precisely the type of comparison unavailable after an entire incompatible maximal order has already been selected.

The determinant-index identity reads

\[
v_\pi\det\operatorname{Gram}(A_h)
=d_h-2i_h(A).
\tag{13}
\]

Thus (11) equivalently minimizes the complete sequence of Gram determinant valuations lexicographically. It does not minimize each grade independently unless all those independent minima are simultaneously attainable. Nor does minimizing total determinant valuation in a grade automatically minimize its largest Smith exponent.

One useful strong consequence is unconditional once a perfect competitor exists. If some \(L\in\mathcal O_R(H)\) is self-dual in every grade, it realizes the upper bound \(i_h(L)=d_h/2\) simultaneously. Formula (11) then forces every optimal attainer to realize the same upper bound in every grade. Therefore

\[
\boxed{
\mathcal O_R(H)\text{ contains a self-dual order}
\Longrightarrow\text{every global index attainer is self-dual.}
}
\tag{14}
\]

This does not construct a perfect order for a target where none has been supplied. The conformal-line obstruction in the earlier record still excludes that premise for its stated actual targets and coefficient rings. Likewise, no general full \(C_2\)-finiteness or residual bottom theorem follows from (11) alone.

## Why the earlier whole-order choice differs

The [earlier maximal-order existence proof](maximal-coordinate-overorder.md#maximal-existence-without-a-bottom-bound) chooses an entire overorder at one stage and restricts the next stage to its overorders. An early choice therefore fixes every one of its high-weight states, even though the immediate objective concerned only one low grade. An inclusion-maximal early choice can end every future improvement.

In (9), the fixed base is always \(H\). Only the previously optimized **numbers** \(I_1,\ldots,I_{h-1}\) are retained. Both the low-grade lattices and the entire higher part of a representative order may change when a new competitor is selected. All orders with that numerical prefix remain available until the next optimization.

Consequently the rootless irrational example, which can be selected by the earlier nondeterministic whole-order construction, is not a counterexample to existence of (11). It is excluded by the stronger comparison below. This is a different selection rule, not a retrospective claim about what a previously fixed order contains.

## Irrational charge orders are excluded

Let \(H\) be any fixed allowed finite-seed hull contained in the irrational charge order \(A_\theta\) of the [actual countermodel](irrational-charge-maximal-order.md). The [rational approximation theorem](rational-charge-model-approximation.md#good-maximal-orders-approximate-every-finite-bad-block) supplies a reduced rational slope \(a/q\), with \(p\nmid q\), whose cofinite maximal order \(A_{a/q}\) contains the same finite seeds and hence the same \(H\).

Its all-grade Gram comparison is

\[
v_\pi\det\operatorname{Gram}((A_{a/q})_h)
\le v_\pi\det\operatorname{Gram}((A_\theta)_h)
\quad\text{for every }h,
\tag{15}
\]

with strict inequality in some grade. The difference comes from charges with \(\ell(\gamma)\in q\mathbb Z\setminus\{0\}\): their rational-model pairing exponent is zero, while the irrational-model exponent is one. Applying (13) relative to the common \(H\) gives

\[
\boxed{
i_h(A_{a/q})\ge i_h(A_\theta)\ \forall h,
\quad\text{strictly for some }h.
}
\tag{16}
\]

Hence \(A_\theta\notin\mathcal F_\infty\). This exclusion uses actual normalized orders and all their original products. It does not attempt to enlarge the already inclusion-maximal \(A_\theta\).

For the root coordinate in the [residual layer calculation](irrational-charge-residual-bottom.md#an-explicit-residual-layer-for-every-nonzero-integer),

\[
\min_{\ell(\gamma)=r}\frac{(\gamma,\gamma)}2
=\left\lceil\frac{r^2}{4}\right\rceil.
\tag{17}
\]

In this specialization the first strict index improvement in (16) occurs exactly at

\[
b_q=\left\lceil\frac{q^2}{4}\right\rceil:
\quad i_h(A_{a/q})=i_h(A_\theta)\ (h<b_q),
\quad i_{b_q}(A_{a/q})>i_{b_q}(A_\theta).
\tag{18}
\]

Only multiples of \(q\) change their pairing exponent, and their first nonzero charge top is precisely (17) with \(|r|=q\). Thus the replacement may first improve a very high grade, while agreeing with every prescribed earlier block.

The known good approximants can converge grade by grade to the bad irrational order. There is no conflict with compactness of the optimal fiber: those approximants need not be globally optimal. The property of being a cofinite order is not closed in this order space, whereas the fixed optimal profile fiber (10) is closed. No passage from a limit of good models to a good limit is made.

## Exact selection of the smallest global conductor

For any \(A\in\mathcal O_R(H)\), let

\[
\delta_h(A)=\min\{d\ge0:\pi^dA_h^\#\subseteq A_h\},
\qquad
\delta(A)=\sup_{h\ge0}\delta_h(A)
\in\mathbb Z_{\ge0}\cup\{\infty\}.
\tag{19}
\]

The first quantity is the largest Gram Smith exponent of that finite grade. It depends only on the lattice coordinate \(A_h\), so it is continuous on the finite factor. For \(b\ge0\), define the best finite-horizon conductor among the full actual orders by

\[
d_b^*=\min_{A\in\mathcal O_R(H)}\max_{0\le h\le b}\delta_h(A).
\tag{20}
\]

These finite minima exist. The sequence is nondecreasing, so put \(d^*=\sup_bd_b^*\), allowing infinity. If \(d^*<\infty\), the compact sets

\[
\mathcal C_b
=\{A\in\mathcal O_R(H):\delta_h(A)\le d^*
\text{ for }0\le h\le b\}
\tag{21}
\]

are nonempty and nested. Their intersection gives an actual order with \(\delta(A)\le d^*\). Conversely, every global conductor bounds each number in (20). If \(d^*=\infty\), no order can have finite global conductor. Thus the extended minimum is attained and

\[
\boxed{
\min_{A\in\mathcal O_R(H)}\sup_h\delta_h(A)
=\sup_b\min_{A\in\mathcal O_R(H)}
\max_{h\le b}\delta_h(A).
}
\tag{22}
\]

In particular, uniformly bounded optimal conductors on arbitrarily long finite horizons suffice for one actual order with that uniform all-grade bound, even when the finite-horizon optimizers are different and incomparable orders.

When \(d^*<\infty\), one can apply (9)–(11) inside the nonempty compact subset \(\{A:\delta(A)\le d^*\}\). Its attainers are still inclusion-maximal among **all** orders above \(H\). To see this, for an inclusion \(A\subseteq B\), duality gives \(B^\#\subseteq A^\#\), so

\[
\pi^dA^\#\subseteq A
\quad\Longrightarrow\quad
\pi^dB^\#\subseteq A\subseteq B.
\tag{23}
\]

The conductor bound is preserved by enlarging an integral order. A proper overorder would therefore remain in the constrained compact family and improve its index profile, which is impossible.

This supplies a legitimate stronger rule: first minimize the actual global conductor when a finite one is achievable, then maximize the full index profile within that bound. The irrational example shows that conductor control alone is insufficient for residual finiteness. No universal bound on the right side of (22), and no cofiniteness conclusion for this strengthened selector, is asserted.

## Finite consistency and its exact meaning

The compactness statements also identify their finite logical content. A prescribed finite index prefix, or a prescribed finite set of conductor caps, is a clopen condition on finitely many lattice coordinates. It extends to an actual order if and only if it is compatible with every finite collection of the actual product and coordinate constraints (4)–(5). The forward implication is immediate; for the reverse implication, compactness gives a common point of all the closed constraints.

Equivalently, if such prescribed data cannot extend to an actual order, finitely many of the actual closure conditions already witness failure. Each finite constraint collection involves finitely many finite lattice intervals, so its consistency is a finite lattice problem once those operations are supplied.

This does not make a chosen finite weight cutoff a sufficient test. A single partial table may omit the constraint that ultimately fails, and temporary stabilization does not prove that all constraints have been included. The maxima in (9) and minima in (20) are taken among full actual orders; replacing them by internally truncated candidate lattices requires a separate extension argument. No effective bound on the first obstruction or on the computation of the optimal profile is proved.

## Completion preserves the entire order space

The preceding compactness theorem needs a finite residue field, but completeness is unnecessary for a stronger reason as well. Let \(\widehat R\) be the \(\pi\)-adic completion, with fraction field \(\widehat F\), and put \(\widehat H=H\otimes_R\widehat R\). This is coefficient extension grade by grade; every vertex space remains a direct sum of its grades, with no infinite conformal-weight state added. For this section the residue field may be infinite.

In each finite grade, duality commutes with completion, so \(\widehat H^\#=U\otimes_R\widehat R\). Choose an exponent \(n_h\) annihilating \(U_h/H_h\). The canonical isomorphism

\[
R/\pi^{n_h}R\cong
\widehat R/\pi^{n_h}\widehat R
\tag{24}
\]

identifies the finite-length modules \(U_h/H_h\) and \(\widehat U_h/\widehat H_h\), together with all their submodules. Therefore completion gives a bijection of their intermediate lattice intervals.

Take any actual normalized coordinate overorder \(\widehat A\supseteq\widehat H\). Its pairing bound puts it inside \(\widehat U\). The preceding interval correspondence uniquely supplies lattices \(A_h\), with \(H_h\subseteq A_h\subseteq U_h\), whose completions are \(\widehat A_h\). These lattices have the original rational generic fiber. For any full lattice in a finite-dimensional \(F\)-space,

\[
(A_h\otimes_R\widehat R)\cap(V_F)_h=A_h,
\tag{25}
\]

because \(\widehat R\cap F=R\) inside \(\widehat F\). Thus product closure and every coordinate closure condition descend from \(\widehat A\) to \(A=\bigoplus_hA_h\). The normalized vacuum and conformal vector descend as well. Conversely, completion of an actual order preserves all these identities.

We obtain a poset bijection

\[
\boxed{
\mathcal O_R(H)\xrightarrow{\ \sim\ }
\mathcal O_{\widehat R}(\widehat H),
\qquad A\longmapsto A\otimes_R\widehat R.
}
\tag{26}
\]

It preserves every grade index, Gram Smith exponent, uniform conductor, and inclusion-maximality. When the residue field is finite, it also identifies the compact order spaces and their optimal fibers. The descent uses the fixed dual bounds grade by grade; no uniform bound on \(n_h\) is needed.

This is completion descent only. Extending the residue field can create new submodules of the truncated lattice quotients, so (24) has no analogous interpretation for an arbitrary residue-field extension. In particular, completing an infinite-residue DVR does not make its lattice intervals finite, and this note does not claim the compact-selector theorem over such a DVR. A suitable additional parameter-space or arithmetic descent argument would be required there.

## Remaining universal step

The global index rule is an actual attained selector over finite-residue DVRs, and the known irrational maximal countermodels fail its defining optimum. A perfect competitor forces perfect output, while the conductor variant has the exact finite-horizon existence criterion (22). Completion neither adds nor removes eligible overorders of the fixed base.

These conclusions do not supply a good competitor for every target or bound the optimal discriminants universally. The remaining substantive question is whether actual generic finiteness or multiplication forces a useful all-grade property of the globally selected order, or gives a uniform bound in (22). The former maximality counterexamples do not decide that stronger question. The universal Lin–Pei proposition remains unresolved.
