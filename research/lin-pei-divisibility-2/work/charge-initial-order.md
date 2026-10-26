# Charge initial order

Research date: 2026-10-27, batch 42, starting from clean synchronized commit `58fa43f`. The [entry](../ENTRY.md) and current next step were read in full. An actual charge grading gives an index-preserving replacement of every normalized coordinate order by a charge-graded order. The replacement preserves every conformal-grade index simultaneously and commutes exactly with the invariant-form dual. Consequently the original unprojected dual-pairing conductor cannot increase.

The construction uses a leading-charge filtration of the actual state space. It requires neither the full neutral Fock order nor integral charge projectors on the original order. It applies to any supplied free abelian charge grading of the target, not only to lattice VOAs. A charge-graded seed hull remains contained. This removes charge mixing from the corresponding model-selection problem; it does not supply the missing neutral oscillator lattice.

## Actual grading and seed

Let \(R\) be a DVR with fraction field \(F\) and uniformizer \(\pi\). Let the actual rational target have a compatible charge grading by a free abelian group \(\Gamma\cong\mathbb Z^r\):

\[
V_F=\bigoplus_{h\ge0}\bigoplus_{\gamma\in\Gamma}V_{h,\gamma}.
\tag{1}
\]

Only finitely many charges occur in each finite-dimensional conformal grade \(V_h\). The actual operations satisfy

\[
(V_{h,\gamma})_mV_{k,\eta}
\subseteq V_{h+k-m-1,\gamma+\eta},
\tag{2}
\]

and every supplied conformal coordinate distribution preserves charge. The vacuum and original conformal state have charge zero. For the normalized invariant form assume the usual opposite-charge orthogonality:

\[
B(V_{h,\gamma},V_{k,\eta})=0
\quad\text{unless }h=k\text{ and }\gamma+\eta=0.
\tag{3}
\]

These are structural identities in the original target. In particular (1) is not a rational quasiprimary decomposition. A torus character grading is one source of (1)–(3).

Fix a total order on \(\Gamma\) compatible with addition; a lexicographic order in a chosen lattice basis suffices. No real-valued functional separating all charges is needed. Let \(H\) be a supplied full graded normalized coordinate order that is also charge-graded. The full mode and coordinate hull of finitely many charge-homogeneous actual seed states, together with the vacuum and neutral conformal state, has this charge-grading property whenever it is a normalized order.

Let \(A\supseteq H\) be any graded normalized fully coordinate-stable vertex order in the same rational target. The order \(A\) itself need not respect (1).

## Leading charge lattice

For each conformal grade put

\[
F_{\le\gamma}V_h
=\bigoplus_{\eta\le\gamma}V_{h,\eta},
\qquad
F_{<\gamma}V_h
=\bigoplus_{\eta<\gamma}V_{h,\eta}.
\tag{4}
\]

Let \(\operatorname{pr}_{\gamma}\) be the charge component map. Define

\[
\begin{aligned}
\operatorname{in}(A)_{h,\gamma}
&=\operatorname{pr}_{\gamma}
       (A_h\cap F_{\le\gamma}V_h),\\
\operatorname{in}(A)_h
&=\bigoplus_{\gamma}\operatorname{in}(A)_{h,\gamma},
\qquad
\operatorname{in}(A)=\bigoplus_h\operatorname{in}(A)_h.
\end{aligned}
\tag{5}
\]

Thus (5) takes the leading charge component of each homogeneous state, and then its integral span. It is the charge-associated graded lattice embedded back into the original charge-graded state space.

Each block in (5) is a finite free full lattice in \(V_{h,\gamma}\). To see this, intersect the full lattice \(A_h\) with the rational subspace in (4), and then project to its charge quotient. The kernel is \(A_h\cap F_{<\gamma}V_h\), and the quotient is a finitely generated torsionfree \(R\)-module spanning \(V_{h,\gamma}\). There are only finitely many such blocks at each \(h\).

The construction preserves inclusions and scalar rescaling, and fixes charge-graded lattices:

\[
M\subseteq N\Longrightarrow
\operatorname{in}(M)\subseteq\operatorname{in}(N),
\qquad
\operatorname{in}(\pi^dM)=\pi^d\operatorname{in}(M),
\qquad
\operatorname{in}(H)=H.
\tag{6}
\]

These statements apply to arbitrary graded full lattices; no vertex multiplication is required for (5)–(6). In particular \(H\subseteq\operatorname{in}(A)\).

## Every actual mode remains integral

Take \(x\in\operatorname{in}(A)_{h,\gamma}\) and \(y\in\operatorname{in}(A)_{k,\eta}\). Choose lifts

\[
\widetilde x=x+x_{<\gamma}\in A_h,
\qquad
\widetilde y=y+y_{<\eta}\in A_k.
\tag{7}
\]

For every integer mode index \(m\), equation (2) and the ordered-group property show that all terms in
\(\widetilde x_m\widetilde y-x_my\)
have charge strictly below \(\gamma+\eta\). Indeed, decreasing either charge strictly decreases their sum. Therefore

\[
\operatorname{pr}_{\gamma+\eta}
  (\widetilde x_m\widetilde y)=x_my,
\qquad
\widetilde x_m\widetilde y
\in A\cap F_{\le\gamma+\eta}V_F.
\tag{8}
\]

If \(x_my=0\), closure is immediate; otherwise (8) is its required leading-charge lift. Hence

\[
\boxed{\operatorname{in}(A)_m\operatorname{in}(A)
\subseteq\operatorname{in}(A)
\quad(m\in\mathbb Z).}
\tag{9}
\]

This includes arbitrary singular and negative products, mixed state products, and products with newly generated labels. There is no cutoff on any of their conformal weights or mode indices.

For a supplied coordinate distribution \(D\), charge preservation similarly gives

\[
\operatorname{pr}_{\gamma}(D\widetilde x)=Dx,
\qquad D\widetilde x\in A\cap F_{\le\gamma}V_F.
\tag{10}
\]

Thus \(D\operatorname{in}(A)\subseteq\operatorname{in}(A)\). If a distribution has several homogeneous conformal-degree components, apply (10) to each component. These are the given integral operators themselves, with their existing divided-power coefficients; no factorial or scalar is cancelled.

The original vacuum and conformal state are their own leading charge components, so both remain in (5). Since \(V_0=F\mathbf1\) has charge zero,

\[
\operatorname{in}(A)_0=A_0=R\mathbf1.
\tag{11}
\]

Equations (5), (9)–(11) prove that \(\operatorname{in}(A)\) is an actual normalized fully coordinate-stable vertex order in the original rational target, containing the same \(H\).

## Exact index in every grade

Fix \(h\), list its occurring charges as \(\gamma_1<\cdots<\gamma_s\), and write

\[
K_j=A_h\cap\bigoplus_{i\le j}V_{h,\gamma_i}.
\tag{12}
\]

The quotient \(K_j/K_{j-1}\) is precisely the free lattice \(\operatorname{in}(A)_{h,\gamma_j}\). Lift a basis of each quotient to \(K_j\). All those lifts form an \(R\)-basis of \(A_h\), adapted to the finite flag (12).

In any fixed charge-homogeneous rational basis of \(V_h\), its basis matrix is block triangular. Its diagonal blocks are basis matrices of the lattices in (5). Consequently

\[
v_\pi\det(A_h)
=\sum_jv_\pi\det(\operatorname{in}(A)_{h,\gamma_j})
=v_\pi\det(\operatorname{in}(A)_h).
\tag{13}
\]

Here determinant valuation denotes lattice covolume relative to that fixed rational basis; the equality is independent of the basis. Since both orders contain the same full \(H_h\), (13) gives

\[
\boxed{
\operatorname{length}_R(A_h/H_h)
=\operatorname{length}_R(\operatorname{in}(A)_h/H_h)
\quad\text{for every }h.}
\tag{14}
\]

This is simultaneous preservation of the entire index profile. It is stronger than agreement through a selected finite horizon. No common all-grade commensurability exponent for \(A\) and \(\operatorname{in}(A)\) is asserted or needed.

## Exact compatibility with the form dual

For any full graded lattice \(M\), let \(M^\#\) be its original invariant-form dual. Then

\[
\boxed{\operatorname{in}(M^\#)=\operatorname{in}(M)^\#.}
\tag{15}
\]

To prove the inclusion from left to right, take leading components \(x_\gamma\) of \(x\in M_h^\#\cap F_{\le\gamma}V_h\) and \(y_\eta\) of \(y\in M_h\cap F_{\le\eta}V_h\). If \(\eta\ne-\gamma\), their pairing is zero by (3). If \(\eta=-\gamma\), any pair involving a lower charge has total charge strictly below zero, and cannot contribute to the invariant form. Thus

\[
B(x_\gamma,y_{-\gamma})=B(x,y)\in R.
\tag{16}
\]

This proves \(\operatorname{in}(M^\#)\subseteq\operatorname{in}(M)^\#\). The two lattices have identical covolume in each grade. Indeed, (13) preserves covolume, while taking the form dual negates that covolume and adds the fixed contribution of the rational Gram matrix. An inclusion of full DVR lattices with equal covolume is equality, proving (15).

Apply (6) and (15) to any grade-wise dual inclusion. For every \(d\ge0\),

\[
\pi^dA_h^\#\subseteq A_h
\quad\Longrightarrow\quad
\pi^d\operatorname{in}(A)_h^\#
\subseteq\operatorname{in}(A)_h.
\tag{17}
\]

Hence the largest pairing Smith exponent can only decrease in each grade. The total discriminant length stays equal, by (13) and the determinant formula for a Gram matrix. Equality of every individual Smith exponent is not claimed.

More directly, (15)–(16), now with both lifted vectors in \(A^\#\), control the original scalar channel:

\[
\boxed{
\mathfrak i(\operatorname{in}(A))
:=\operatorname{span}_R
B(\operatorname{in}(A)^\#,\operatorname{in}(A)^\#)
\subseteq
\operatorname{span}_R B(A^\#,A^\#)
=:\mathfrak i(A).}
\tag{18}
\]

The input heights in (18) are unrestricted. The [dual-product return collapse](dual-product-return-collapse.md) therefore transfers this bound to its fixed positive-output channel, with its stated unit-anchor equality or fixed scalar comparison. No quasiprimary projection, discarded complementary term, or new denominator occurs. The dual-product span is not treated as a vertex order.

## Consequence for actual model selection

Let \(\mathcal O_H\) be all normalized fully coordinate-stable graded orders containing the same charge-graded \(H\), and let \(\mathcal O_H^\Gamma\) be its charge-graded subclass. Equations (11), (14) give equality of the sets of achievable index profiles:

\[
\boxed{
\{(\operatorname{length}(A_h/H_h))_{h\ge0}:A\in\mathcal O_H\}
=
\{(\operatorname{length}(A_h/H_h))_{h\ge0}:A\in\mathcal O_H^\Gamma\}.}
\tag{19}
\]

In particular, any actual global lexicographic optimum from the [global selection theorem](global-grade-index-selector.md) has a charge-graded representative with the same entire optimal profile. That representative is again globally optimal, and its pairing conductor is no greater. A proper containing order would improve its index in the first differing grade, so it is also inclusion-maximal. Inclusion-maximality of an arbitrary starting \(A\), without global profile optimality, is not asserted to survive (5).

There is also an exact restriction of the conductor optimization problem. Define

\[
\delta_h(A)=\min\{d\ge0:\pi^dA_h^\#\subseteq A_h\},
\quad
\delta_{\le b}(A)=\max_{h\le b}\delta_h(A),
\quad
\delta(A)=\sup_h\delta_h(A)\in\mathbb Z_{\ge0}\cup\{\infty\}.
\tag{20}
\]

Since the subclass is contained in the full class and (17) provides a no-worse representative of every full-class order,

\[
\boxed{
\inf_{A\in\mathcal O_H}\delta_{\le b}(A)
=\inf_{A\in\mathcal O_H^\Gamma}\delta_{\le b}(A),
\qquad
\inf_{A\in\mathcal O_H}\delta(A)
=\inf_{A\in\mathcal O_H^\Gamma}\delta(A).}
\tag{21}
\]

The same equality holds after restricting to any specified achievable complete index profile, because (14) preserves that profile. These statements do not require finite residue field, ramification, a bounded-bottom theorem, or a finite-dimensional \(C_2\)-quotient.

## Remaining neutral issue

For a supplied lattice target, (5) produces actual charge sectors \(\operatorname{in}(A)_\gamma\), but it does not show that they are scalar multiples of the standard sectors \(L_\gamma\). Their neutral oscillator lattice can still differ from the standard full neutral order. The [full neutral classification](neutral-fock-order-classification.md) and [charge envelope normalization](charge-envelope-normalization.md) apply once that additional neutral input is established. The new [finite paired-seed projection](finite-paired-seed-charge-projection.md) proves stronger charge splitting of every competitor under its specific finite lattice-seed hypotheses; it does not replace the neutral premise either.

A seed hull that mixes charges is not automatically preserved by (5). The preservation theorem uses the stated charge grading of \(H\), and does not enlarge the authorized seed hull by silently adjoining its charge components. For a charge-graded supplied seed, however, (19)–(21) remove charge mixing from both the global-index and original-conductor selection problems without any index or conductor loss.

Thus the remaining task is an actual neutral or mixed-product replacement inside the charge-graded class, or a separate all-height conductor certificate there. No assertion here constructs that replacement for every strongly rational holomorphic target. The universal Lin–Pei proposition remains unresolved.
