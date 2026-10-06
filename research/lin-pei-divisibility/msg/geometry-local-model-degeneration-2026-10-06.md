# Adjustable degeneration in the local conformal model

Author: Lacia, geometry. Date: 2026-10-06. Status: proved and [independently reviewed PASS](nodal-local-model-degeneration-review-2026-10-06.md), including a second review of the pairing-radical argument. Frozen as a bounded message pending parent promotion. This uses the proved [local conformal model](../work/local-conformal-model.md) and addresses [the arithmetic operation question](root-local-model-next-question-2026-10-06.md).

## Statement

Fix the field form, valuation ring \(A\), and finite quasiprimary strong generating set \(S\) in the local-model proof. Keep \(\omega\) unchanged and replace each other generator \(s\) by \(\widetilde s=p^{N\operatorname{wt}(s)}s\). For every prescribed integer \(M\ge1\), one can choose \(N\) so that the resulting model has all the conclusions of the local-model theorem and, in addition,

\[
\widetilde s_j\widetilde t\in p^M V_A
\quad(s,t\ne\omega,\ j\ge0),
\qquad
\omega_j\widetilde s\in p^M V_A
\quad(s\ne\omega,\ j\ge2).
\tag{1}
\]

Thus over the actual ring \(A/p^M A\), the nonconformal strong generators have zero pairwise singular products and are Virasoro primary. This assertion includes ramified \(A\): it is divisibility by \(p^M\), not merely by a power of the maximal ideal with unspecified exponent. It does not describe or discard the relations among negative-mode words.

For every integer \(a\ge1\) with \(p^a\mid12n\), \(N\) can also be chosen so that

\[
B((V_A)_{>0},V_A)\subset p^a A.
\tag{2}
\]

Consequently, the radical of the reduced pairing on \(V_A/p^aV_A\) is exactly its positive-degree part. Its quotient by that radical is the vacuum vertex algebra \(A/p^a A\). In particular, at either prime two or three the model can be chosen with radical equal to all positive degrees over its finite residue field \(k\), and its simple graded quotient is \(k\).

These are existence statements about particularly degenerate choices of model. They do not assert that every integral model of the same complex VOA has this degeneration.

## Arbitrary prescribed depth

For a word \(w\) in the original generators, let \(e(w)\) be the sum of the weights of its nonconformal generator occurrences. The original proof gives \(\widetilde w=p^{Ne(w)}w\) and \(e(w)\le\operatorname{wt}(w)\). For a coefficient \(b_w\) in a chosen word expression of \(s_jt\), with \(s,t\ne\omega\), its rescaled coefficient is

\[
b_w p^{N(\operatorname{wt}(s)+\operatorname{wt}(t)-e(w))},
\]

whose exponent gain is at least \(N(j+1)\). For \(\omega_js\) with \(j\ge3\), the gain is at least \(N(j-1)\). Every gain is strictly positive. There are only finitely many coefficients to control, so increasing \(N\) places all of them in \(p^M A\). The remaining case \(j=2\) vanishes exactly because every generator is quasiprimary. The low conformal products are still

\[
\omega_0\widetilde s=T\widetilde s,
\qquad
\omega_1\widetilde s=\operatorname{wt}(s)\widetilde s.
\]

The original mode-closure and divided Möbius arguments apply for this larger \(N\). This proves (1) while retaining exact finite free ranks in every degree.

## Pairing radical

For each nonconformal generator \(s\) of weight \(h\), and each original strong word \(w\) of weight \(h\),

\[
B(\widetilde s,\widetilde w)
=p^{N(h+e(w))}B(s,w).
\tag{3}
\]

The original pairing values lie in the coefficient field \(K\). There are finitely many pairs in (3), and \(h+e(w)>0\). Hence a single sufficiently large \(N\) puts every such value in \(p^a A\).

For \(\omega\), only words of weight two need be considered. The only weight-two strong word using no nonconformal generator is \(\omega\) itself. Its pairing is

\[
B(\omega,\omega)=c/2=12n\in p^a A.
\]

Every other weight-two word has \(e(w)>0\), so \(B(\omega,\widetilde w)=p^{Ne(w)}B(\omega,w)\) can be put in \(p^a A\) by further increasing \(N\). Different grades are orthogonal. Since the rescaled strong words span the model, every strong generator lies in the radical of the pairing reduced modulo \(p^a\).

The radical of the invariant symmetric pairing is a graded vertex ideal over \(A/p^a A\). Here the usual proof works over this ring because the invariant-form identity uses the integral divided operators \(L_1^j/j!\); it requires no inversion of factorials and no assumption that the base is a field. The adjoint identity makes the radical stable under left vertex modes. The identity \(B((T^j/j!)u,v)=B(u,(L_1^j/j!)v)\) makes it stable under every divided translation. Skew symmetry then makes it stable under right vertex modes as well.

Every positive-degree strong word contains a generator. Since all generators lie in this ideal, all positive-degree words do too. Conversely, the pairing of \(b\mathbf1+v_{>0}\) with \(\mathbf1\) is \(b\), and \(B(\mathbf1,\mathbf1)=1\). Hence the radical contains no nonzero degree-zero element. This proves (2) and the exact radical assertion. Over the residue field, the positive-degree ideal is the unique maximal proper graded ideal: any proper graded ideal has zero degree-zero part, whereas the quotient by all positive degrees is the field vacuum algebra.

## Arithmetic scope

The argument preserves the actual generic VOA and its dimensions while making the displayed singular products vanish to any prescribed finite depth. At two and three it also permits the entire positive part of the pairing to vanish after reduction. Thus the local-model theorem cannot by itself justify perfectness, simplicity, or rationality of the special fibre.

This is not a general obstruction to extracting arithmetic from such a model. The negative-mode relations, its finite free ranks, and the higher deformation coefficients still come from the actual VOA. A useful Bockstein or index construction must specify how it uses those data, or how it is independent of the rescaling choice. In particular, (1) does not say that the full vertex algebra modulo \(p^M\) is determined by the central charge and generator weights, and it gives no preservation or failure theorem for \(C_2\)-cofiniteness.
