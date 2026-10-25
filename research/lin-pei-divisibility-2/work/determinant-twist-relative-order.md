# Determinant twist and the relative reflection order

Research date: 2026-10-25. The [entry](../ENTRY.md) was reread in full. The [trace reflection](selected-reflection-obstruction.md) is not multiplicative on the physical critical order. It does have an actual representation-theoretic realization: tensor the critical module with its determinant line and use the diagonal action of actual tensor-product states. This gives a common associative enveloping source for the original and reflected actions, while retaining their multiplication defect as a relative ideal.

Under the existing actual circle-witness hypothesis, that ideal maps onto an entire second physical corner. The simultaneous image is the product of two copies of the original order, integrally. An explicit determinant-state creation and annihilation channel then couples the corners with return scalar \(d!\det B_P\). Its energy-weighted trace preserves the selected phase. Replacing this channel by a unit evaluator while preserving that weighted trace would impose precisely the missing dyadic divisibility. No such replacement or arithmetic cancellation is proved.

## The determinant-line action

Retain the dyadic setting over the supplied DVR \(R\), and put

\[
P=A_n,\qquad d=\operatorname{rank}_R P\in2\mathbb Z_{>0},
\qquad C=C_n\subseteq\operatorname{End}_R(P),
\qquad L=\bigwedge^d_RP,\qquad\nu=n/12.
\tag{1}
\]

The rank-even condition is a branch assumption. The actual physical order \(C\) has its integral critical identity. Regard its underlying module as a Lie algebra \(\mathfrak c=C^-\), with bracket \([a,b]=ab-ba\).

The usual diagonal tensor action of \(a\in\mathfrak c\) on the determinant line is

\[
a\cdot(p_1\wedge\cdots\wedge p_d)
=\sum_i p_1\wedge\cdots\wedge ap_i\wedge\cdots\wedge p_d
=\operatorname{Tr}_P(a)(p_1\wedge\cdots\wedge p_d).
\tag{2}
\]

Hence the tensor module \(P\otimes_RL\) has action

\[
\boxed{\rho_1(a)=a+\operatorname{Tr}_P(a)I_P.}
\tag{3}
\]

Here \(\operatorname{End}(P\otimes L)\cong\operatorname{End}(P)\) is canonical, since \(L\) is an invertible module; no orientation is needed for this identification. The original action is \(\rho_0(a)=a\).

Both are Lie actions, because traces of commutators vanish. Thus the reflection has been realized by changing the module, rather than by declaring a nonmultiplicative map on \(C\) to be an algebra automorphism. At residue two, the same map also respects squares:

\[
\overline\rho_1(a^2)=\overline\rho_1(a)^2,
\tag{4}
\]

since \(\operatorname{Tr}(a^2)=(\operatorname{Tr}a)^2\) in characteristic two. This additional identity is not needed for the integral construction below.

## An actual tensor-state realization

The action (3) can be realized with the original state lattice. For an operator \(a\in C\), choose an integral state representative and apply the accepted energy filter and common-cutoff projector from [the exterior construction](selected-exterior-comparison.md#an-integral-energy-filter-for-actual-states). With cutoff at least

\[
N=(d+1)n,
\tag{5}
\]

this gives a finite integral state \(\alpha_a\) whose only field block inside the cutoff is its grade-\(n\) diagonal block, equal to \(a\). In particular its vacuum action is zero.

In the actual tensor vertex algebra \(A^{\otimes(d+1)}\), form

\[
\boxed{
\mathsf D(\alpha_a)
=\sum_{i=0}^{d}
\mathbf1^{\otimes i}\otimes\alpha_a\otimes
\mathbf1^{\otimes(d-i)}.
}
\tag{6}
\]

Its zero mode acts diagonally on the tensor factors. The integral alternating-tensor image in the last \(d\) factors is the determinant line \(L\); its basis tensor is

\[
\operatorname{Alt}(p_1\otimes\cdots\otimes p_d)
=\sum_{\pi\in S_d}\operatorname{sgn}(\pi)
p_{\pi(1)}\otimes\cdots\otimes p_{\pi(d)}.
\tag{7}
\]

This is a primitive integral tensor. No division by \(d!\) is used. The diagonal action (6) preserves it and gives exactly (2).

Consequently the two finite actual sectors

\[
P_0=P\otimes\mathbf1^{\otimes d},\qquad
P_1=P\otimes L
\tag{8}
\]

are preserved by every chosen zero mode (6), with actions \(\rho_0(a)\) and \(\rho_1(a)\). The action is independent of the chosen state representative, because its restriction to each relevant factor depends only on \(a\).

Their original conformal grades are \(n\) and \(N=(d+1)n\). The tensor VOA has central charge \(24N\), so \(P_1\) lies in its critical grade. It is a selected rank-\(d\) sector of that grade, not the entire critical space. No divisibility theorem for the full tensor character is being applied to an insertion trace on this sector.

If \(T=\mathcal K_n^\circ\), the known characteristic identity gives \(\operatorname{Tr}T\equiv d\pmod4\). For even \(d\), one therefore has

\[
\operatorname{Tr}\rho_1(T)\equiv d\pmod4,
\qquad
\operatorname{Tr}(\rho_1(T)^2)\equiv d\pmod4.
\tag{9}
\]

In the residual branch \(d\equiv2\pmod4\), reduction of (3) is the quadratic isometry already constructed in the reflection note, and it fixes \(\overline T\). With the new critical normalization \(\nu_1=N/12=(d+1)\nu\), both the identity and selected squared-trace value on \(P_1\) satisfy

\[
\boxed{
\nu_1d=\nu d\pmod R,
\qquad
\nu_1\operatorname{Tr}(\rho_1(T)^2)=\nu d\pmod R.
}
\tag{10}
\]

The first equality uses \(\nu d^2\in R\), since \(d\) is even. Thus the change in central charge and critical grade does not silently multiply away the selected residual half-phase.

## The common associative source and its relative ideal

Let

\[
\mathsf U=U_R(\mathfrak c)
\tag{11}
\]

be the associative enveloping presentation, and write \(\iota(a)\) for the generator associated with \(a\in\mathfrak c\). The two actual tensor actions give unital algebra maps

\[
\psi_0,\psi_1:\mathsf U\longrightarrow C,
\qquad
\psi_0(\iota(a))=a,
\quad
\psi_1(\iota(a))=a+\operatorname{Tr}(a)I.
\tag{12}
\]

The enveloping unit acts as the identity in both sectors. The separate Lie generator \(\iota(I)\) acts as \(I\) and \((d+1)I\). It is not identified with the enveloping unit integrally. After reduction modulo two, both actions permit that additional identification because \(d\) is even.

For the physical multiplication relation

\[
r(a,b)=\iota(a)\iota(b)-\iota(ab),
\tag{13}
\]

one has

\[
\psi_0r(a,b)=0,
\qquad
\psi_1r(a,b)
=\rho_1(a)\rho_1(b)-\rho_1(ab).
\tag{14}
\]

In particular, if \(a,b\) have integral trace zero,

\[
\boxed{\psi_1r(a,b)=-\operatorname{Tr}(ab)I.}
\tag{15}
\]

This retains the actual central defect as the image of the physical relation ideal \(\ker\psi_0\). The unit has not been killed, and no square-zero central extension has been imposed.

Assume now the existing conformal-line circle-witness premise: \(n\ge3\), \(V_2=K\omega\), and the normalized form \(S=\nu B|_P\) has residue-field rank at least two. The [actual circle construction](selected-reflection-obstruction.md#a-witness-in-the-actual-circle-order) supplies literal integral circle operators \(x,y\in C\) with

\[
\operatorname{Tr}x=\operatorname{Tr}y=0,
\qquad\operatorname{Tr}(xy)=1.
\tag{16}
\]

Equation (15) then sends \(-r(x,y)\) to \((0,I)\) under the paired map \((\psi_0,\psi_1)\). Moreover \(\rho_1\) is an invertible \(R\)-linear map on \(C\): its inverse is

\[
a\longmapsto a-\frac{\operatorname{Tr}a}{d+1}I,
\tag{17}
\]

and \(d+1\) is an odd unit. Multiplying the element \((0,I)\) by the paired images and subtracting it from the common unit gives both independent corners. Hence

\[
\boxed{
\operatorname{im}(\psi_0,\psi_1)=C\times C
\quad\text{integrally over }R.
}
\tag{18}
\]

Equivalently, \(\ker\psi_0+\ker\psi_1=\mathsf U\). In the simultaneous physical image, the original relation ideal maps onto the whole second corner, whose identity is the actual operator \((0,I)\).

Thus retaining the defect in this natural associative source does not produce a small nilpotent central correction. It creates a complete additional physical block. Any proposed central or square-zero kernel that is still represented by these two physical actions would contain an element acting as the identity on \(P_1\); its powers remain nonzero, so that represented kernel cannot be nilpotent. This is a new obstruction to repairing the reflection by a nilpotent central thickening while retaining both actual actions.

The determinant twist itself is a positive actual construction. Formula (18) describes its cost; it does not assert that the two corner classes cancel.

## An actual evaluator between the two sectors

Choose an orientation \(p_1\wedge\cdots\wedge p_d\) of \(L\), and let \(\ell\) be its tensor (7). Creation by the actual determinant state in the last \(d\) factors gives

\[
\alpha:P_0\longrightarrow P_1,
\qquad p\longmapsto p\otimes\ell.
\tag{19}
\]

The opposite determinant-state contraction gives an integral reverse map \(\beta:P_1\to P_0\). If \(G=(B(p_i,p_j))\), its return scalar is

\[
\boxed{
h=B^{\otimes d}(\ell,\ell)=d!\det G,
\qquad
\beta\alpha=hI_{P_0},\quad
\alpha\beta=hI_{P_1}.
}
\tag{20}
\]

The norm formula follows by expanding both alternating sums: for each permutation in the first sum, the second sum is the same Gram determinant, and there are \(d!\) first permutations. Generic nondegeneracy makes \(h\ne0\). Changing orientation multiplies \(h\) by a square of a unit and changes neither the channel ideal nor the conclusions below.

To regard these maps as actual operators on the direct sum (8), put the common-cutoff grade-\(n\) projector on the input of the creation mode and the grade-\(N\) projector on the input of the annihilation mode. The former then kills \(P_1\), and the latter kills \(P_0\). Their indicated outputs are exactly \(P_1\) and \(P_0\), respectively, so every composition preserves this direct sum without an excursion to a discarded higher grade. These projectors are the actual integral zero-mode operators of the accepted coordinate construction.

Thus these are actual creation and opposite-annihilation operations in the tensor VOA, with specified projector insertions. The full opposite-coordinate contraction, rather than an uncorrected highest OPE coefficient of \(\ell\), is used for (20).

The canonical quotient dual of the alternating line would instead evaluate on \(\ell\) with coefficient one, without the factor \(d!\). That quotient dual belongs to the dual-state module. As in the prior exterior comparison, identifying its vacuum output with the original vacuum is not automatically a module-intertwining sewing map. Therefore it does not replace the actual same-lattice return scalar (20).

Under the actual product-image premise (18), the independent corner operators together with \(\alpha,\beta\) generate, after choosing the displayed orientation, exactly the two-object operator order

\[
\boxed{
\mathcal L_h(C)=
\begin{pmatrix}C&hC\\C&C\end{pmatrix}
\subseteq\operatorname{End}_R(P_0\oplus P_1).
}
\tag{21}
\]

Every entry here is realized by composition of the established actual operators. This is an actual two-sector coupling, without a perfect integral dual assumption.

## The energy-weighted cyclic comparison

Assign the original energy weights to the two corner traces:

\[
\tau_0(a)=\nu\operatorname{Tr}_P(a)\pmod R,
\qquad
\tau_1(a)=\nu_1\operatorname{Tr}_P(a)\pmod R,
\qquad\nu_1=(d+1)\nu.
\tag{22}
\]

The two-object composition relation in (21) identifies \((hab)_1\) with \((hba)_0\). Thus (22) is a cyclic trace on this category exactly when

\[
(\nu_1-\nu)h\operatorname{Tr}(C)\subseteq R.
\tag{23}
\]

Under (16), \(xy\in C\) has trace one, so the trace ideal is \(R\). The criterion is then exactly

\[
\boxed{h\nu d\in R.}
\tag{24}
\]

In the standing conformal-line channel, \(B(P,P)\subseteq12R\). Consequently \(h\in d!12^dR\), and (24) holds. The evaluator therefore supplies an actual cyclic identification with the energy shift retained. Its values on the two identity corners agree by (10), and each is the original selected phase \(\nu d\bmod R\).

This identification is not cancellation: the two corners carry the same phase. Their sum doubles that phase and loses it in the residual half-valued branch. Keeping the marked single corner is essential.

There is also a legitimate source-relative trace. Set the entire \(P_0\)-corner to zero and use \(\tau_1\) on the second corner. It is cyclic precisely when \(\nu_1h\operatorname{Tr}(C)\subseteq R\), which again holds for the actual scalar (20). The relative degree-zero cocenter is

\[
\boxed{
HH_0(\mathcal L_h(C),\{P_0\})
\cong C/([C,C]+hC).
}
\tag{25}
\]

The second identity is an actual relative negative cyclic zero-cycle in the normalized category, and this source-relative trace evaluates it to \(\nu_1d=\nu d\bmod R\). These statements use the same category-level normalization as [the linking-order construction](linking-order-cyclic.md). They identify the phase after coupling; they do not make it zero.

Finally, suppose one replaced (20) by a unit evaluator while demanding the same two energy-weighted traces (22). The exact cyclic criterion (23), still with the actual trace-one witness, would become

\[
\boxed{\nu_1-\nu=\nu d\in R.}
\tag{26}
\]

For odd \(n\), this is precisely \(4\mid d\). In the branch \(d\equiv2\pmod4\), such an energy-normalization-preserving unit comparison is therefore unavailable. The obstruction is the original marked phase, not merely the factorial in (20).

A unit evaluator with the stronger source-relative normalization of (25) would require \(\nu_1\in R\), which fails regardless of the selected rank divisibility in this odd-\(n\) branch. That stronger full-corner collapse is not the desired theorem. The absolute weighted comparison (26), the selected marked equality, and the full source-relative collapse must remain distinct.

## The remaining relative construction

The reflection now has an actual determinant-line representation, an integral common enveloping source, a completely identified relative ideal under (16), and an actual same-lattice evaluator between its two physical sectors. The evaluator transports the marked phase with its changed critical energy and central charge explicitly accounted for.

The central multiplication defect has not become zero. In the simultaneous physical order it is the identity of an additional corner; coupling that corner through the determinant state gives the nonunit scalar (20). A normalization-preserving unit comparison would already establish the missing dyadic divisibility through (26), while arbitrary doubling would erase the selected signal.

Thus this relative construction retains the defect without killing the unit or losing the phase. The remaining problem is a native quadratic or secondary relation that controls the selected marked class beyond this coupled order, with the actual evaluator and its arithmetic normalization retained. No universal divisibility, no unit evaluator, and no cancellation of (25) is asserted.
