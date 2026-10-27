# Model finite source cut

Research date: 2026-10-27, bounded batch 46 from local commit `ccba9f2`. The [entry](../ENTRY.md) and current next step were reread. A finite condition on the complete original source tensor can control all of its subsequent integral mode and coordinate returns, even when the selected full model has infinite \(C_2\) or unbounded dual conductor. The condition concerns the same selected model and the original scalar normalization. It does not follow merely from ordinary cofiniteness.

The point is to keep every original dual leg in one finite tensor before testing membership, and to retain the primal or dual input type of every later operation. A dual state used as a field label requires an actual integral map; its membership in a dual lattice alone is insufficient. This gives a weaker source criterion after the [residual-bottom counterexample](model-residual-bottom-counterexample.md), without repeating the disproved saturation implication.

## Actual source and model

Let \(R\) be a DVR with uniformizer \(\pi\) and fraction field \(F\). Let \(H\) be an actual normalized graded full coordinate-stable vertex order with finite free grades and the original integral invariant form \(B\). No full \(C_2\)-finiteness or uniform bound on \(H^\#/H\) is assumed.

Fix finite sets of conformal grades \(E_1,\ldots,E_r\), and put

\[
H_{E_i}=\bigoplus_{h\in E_i}H_h,
\qquad
\mathcal L_H=\bigotimes_{i=1}^r H_{E_i}.
\tag{1}
\]

Let \(T\in\mathcal L_H\otimes_R F\) be the **complete original tensor** at a chosen finite stage of a source construction. All old inverse-Gram coefficients, source sums and nonconformal state outputs occurring at that stage are included in \(T\) before its lattice membership is tested. The lattice in (1) does not replace the tensor's original coefficient basis or normalize its scalar.

For a prescribed original scalar \(\xi\in F\), the finite sufficient condition is

\[
\boxed{\xi T\in\mathcal L_H.}
\tag{2}
\]

This condition permits cancellations among the entire original tensor. It is stronger than knowing that a selected final scalar is integral, and can be weaker than separately clearing every displayed old-dual leg.

## Uniform return from one source occurrence

Consider actual multilinear constructions formed from the following operations:

* all vertex modes \(a_m b\) on states of \(H\), with arbitrary integer \(m\);
* the supplied positive and negative coordinate distributions, Hasse translations and grade projections;
* the original pairing \(B:H\otimes H\to R\), vacuum inclusion and vacuum extraction;
* integral linear combinations, tensor products and contractions of these operations, with fixed additional labels in \(H\).

Each construction uses exactly one occurrence of \(T\). It may use arbitrarily large intermediate grades and arbitrarily many of the listed integral operations. It defines an actual \(R\)-linear map on the lattice (1), possibly with a tensor or scalar output lattice \(\mathcal K\):

\[
\Phi:\mathcal L_H\longrightarrow\mathcal K.
\tag{3}
\]

**Finite source theorem.** Under (2), every such construction satisfies

\[
\boxed{\xi\Phi(T)\in\mathcal K.}
\tag{4}
\]

Indeed, every listed operation preserves its stated integral domain and target. Composition therefore gives (3), and \(F\)-linearity gives \(\xi\Phi(T)=\Phi(\xi T)\). The proof uses no bound on intermediate weights and no residual module-generation theorem. Nonconformal modes are included in the actual mode closure of \(H\).

The same assertion holds for a formal family \(\Phi(t)\), provided each coefficient is a finite sum of such actual constructions with integral scalar coefficients. It then proves

\[
\xi\Phi(t)(T)\in\mathcal K[[t]]
\tag{5}
\]

coefficientwise, with one scalar valid at every height. This does not license a non-coefficient-finite endpoint sum, an analytic limit, or division by a nonunit.

Define the finite tensor conductor by

\[
c_H(T)=\min\{d\ge0:\pi^dT\in\mathcal L_H\}.
\tag{6}
\]

If the family of permitted outputs includes the identity output \(T\) itself, its exact uniform state-source conductor is \(c_H(T)\): (4) gives the upper bound, and the identity gives the lower bound. A chosen smaller family of scalar returns can have a smaller conductor through additional actual cancellation. If a construction uses \(q\) copies of \(T\), the same argument gives the bound \(q\,c_H(T)\); the number of copies cannot be silently ignored.

## Primal and dual input

One can use mixed tensors as well, but every operation must retain its input type. Full coordinate stability supplies integral coordinate actions on both \(H\) and its actual contragredient \(H^\#\). The following maps are integral:

\[
\begin{aligned}
H\otimes H&\xrightarrow{\ a_m b\ }H,\\
H\otimes H^\#&\xrightarrow{\ a_m u\ }H^\#,\\
H^\#\otimes H&\xrightarrow{\ B\ }R.
\end{aligned}
\tag{7}
\]

In each fixed grade, the canonical coevaluation is also integral in its actual mixed target:

\[
\operatorname{coev}_{H_h}:R\longrightarrow H_h\otimes H_h^\#.
\tag{8}
\]

Thus the proof of (4) applies verbatim to a finite tensor lattice with specified primal and dual factors, using operations (7)–(8) and the corresponding coordinate actions.

There is no automatic integral conversion \(H^\#\to H\). In particular, the maps

\[
H^\#\otimes H^\#\xrightarrow{\ B\ }F,
\qquad
H^\#\otimes H^\#\xrightarrow{\ u_m v\ }V_F
\tag{9}
\]

are not among the automatic integral operations. A source using them must either include the relevant old-dual states in the finite primal tensor condition (2), or supply an actual integral restriction of that operation to the precise retained input lattice. The latter can be a finite nonconformal channel certificate; it is not implied by generic associativity or by a new model's cofiniteness.

The distinction is witnessed by the accepted [charged source calculation](ramified-charge-source-growth.md): in its actual full hull, \(u_n,v_n\in H^\#\) have \(B(u_n,v_n)=\epsilon_n\varpi^{-2n}\). Its canonical mixed coevaluation is integral as in (8), while the same rational tensor in two primal factors has clearing cost at least \(2n\). Reclassifying a dual factor as primal would discard precisely this original source cost.

## Finite constraint on the same model

For an actual diagonally rescaled ordinary model \(M_\lambda\), let \(H_\lambda=H(M_\lambda)\) be its least full coordinate hull. In a fixed grade \(h\), its complete lattice is generated by finitely many actual columns

\[
D w,
\qquad
\operatorname{wt}(w)+\deg D=h,
\tag{10}
\]

where \(w\) runs through the complete ordinary strong-word lists and \(D\) through an integral basis of the bounded-degree negative-coordinate distributions. The column has the same monomial scaling factor as \(w\), because the coordinate operator is fixed and linear. Thus the finite tensor condition (2), or its mixed version, can be tested in actual finite state coordinates using these complete hull columns.

The simultaneous feasibility construction in [the source constraint criterion](model-source-joint-feasibility.md) retains those columns, the original tensor and any actual source relation rows in one finite system. Its denominator bound concerns the **same** scaling point satisfying the model and source conditions. Once (2) is established for that model, theorem (4) supplies the all-height control for the specified integral return operations. Separate feasible models for separate source coefficients would not establish it.

This certificate controls a prescribed original source family. It does not prove \(C_2(H_\lambda)\) finite, a uniform dual bound over all grades, or the availability of (2) at a desired smaller scalar. It also does not establish a new physical circle relation: a relation used to rewrite the original source must retain its complete state and source records before (2) is applied. The useful gain is that a genuine finite tensor or channel constraint can supply a uniform return bound without the false residual-composition premise.
