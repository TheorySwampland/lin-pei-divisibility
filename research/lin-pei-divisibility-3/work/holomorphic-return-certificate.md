# A primitive for the holomorphic return seam

There is an actual integral cyclic primitive for the zero-mode seam between the two Zhu product orders in the full differentiated witness. It keeps the physical propagator at its original cut and leaves a specified branch OPE contact. That contact can move the selected leg from the node to the branch, so its comparison with the original fixed-node current source retains a concrete coefficient-domain quotient.

The complete four-row witness does not yet have the primitive required for the selected trace. Its new right-product simplification is exactly an Euler/translation identity and preserves the original clearing scalar. In particular, it supplies no literal division of the full chain when that scalar is a nonunit.

This fifteenth-batch author derivation awaits independent review. The [entry](../ENTRY.md) was reread in full. The [completed marked trace](marked-return-trace.md), [differentiated full witness](marked-return-holomorphic-witness.md), and [actual current correction](holomorphic-marked-return.md) are inputs. Their unchanged calculations are not repeated. The companion [translated witness primitive](translated-witness-primitive.md) gives the new bounded derivation. The original upper and lower returns, nonvacuum channels, physical pairing, coordinate coefficients, propagator cut and both preceding integration-domain corrections remain.

## The actual selected state

Keep the full state witness over the original DVR \(R\) above three,
\[
\gamma\omega=\sum_a u_a\circ v_a,\qquad 0\ne\gamma\in R.
\tag{1}
\]
Every original component and the same \(\gamma\) remain. For a homogeneous primal \(u\) of weight \(h\), both intrinsic maps
\[
\delta u=Tu/12,\qquad
\boxed{H_u=L_0u/12=hu/12\in L_e}
\tag{2}
\]
have their stated domain: \(T=\omega_0\) and \(L_0=\omega_1\) send \(S\) into \(I_\omega\). Thus (2) does not require the scalar \(h/12\) to be integral.

Write \(U_s=u_{h-1-s}\), so \(U_s\) raises physical degree by \(s\). The selected zero-energy mode is
\[
(H_u)_0=\frac h{12}U_0=-(\delta u)_0.
\tag{3}
\]
The two rightmost modes in (3) are energy-indexed in their respective state weights. The preceding full-state differentiation reaches \(\gamma Te\), \(e=\omega/12\), with one selected input in each summand.

## The exact right-product reduction

For primal \(u,v\) of weights \(h,k\), let \(C_t\) be the energy-minus-\(t\) mode of the entire inhomogeneous circle \(u\circ v\). Define
\[
u\star^-v
=\operatorname{Res}_z\frac{(1+z)^{h-1}}zY(u,z)v,
\tag{4}
\]
and let \(N_t\) be its energy-minus-\(t\) mode, applied linearly to every homogeneous component. Its actual iterate is
\[
N_t=\sum_{r\ge1}
\left(U_rV_{-t-r}+V_{-t+r}U_{-r}\right)
+V_{-t}U_0.
\tag{5}
\]
At a fixed input grade the full original mode returns are finite. All intermediate grades remain.

Combining the two selected derivative placements in the four-row witness yields exactly
\[
\boxed{\frac{hN_t-(h+k+t+1)C_t}{12}.}
\tag{6}
\]
The coefficient on \(U_rV_{-t-r}\), \(r\ge1\), is
\((h-r(h+k+t+1))/12\); the coefficient on
\(V_{-t+r}U_{-r}\), \(r\ge0\), is
\((h+r(h+k+t+1))/12\). The zero-shift endpoint is therefore retained.

The complete state identity behind this reduction is
\[
\boxed{h(u\star^-v)=(h+k+1-L_0)(u\circ v).}
\tag{7}
\]
Indeed, \(u_{j-2}v\) has weight \(h+k+1-j\), and
\(j\binom hj=h\binom{h-1}{j-1}\). Summing (7) over the literal witness makes (6) precisely
\[
-\frac{t+2}{12}\gamma L_t
=\gamma(Te)_{t+2}.
\tag{8}
\]
Thus the reindexing is a genuine source simplification but supplies no arithmetic cancellation. It reproduces the same selected mode and the same clearing scalar.

## A genuine primitive for the product-order seam

Let \(Z_t\) be the energy-minus-\(t\) mode of the ordinary Zhu product. Its zero-shift term is \(U_0V_{-t}\), whereas (5) has \(V_{-t}U_0\). Hence
\[
\boxed{\frac h{12}(N_t-Z_t)
=-[(H_u)_0,V_{-t}].}
\tag{9}
\]

Retain one homogeneous branch mode \(B_t\) of the complete primal state \(b_i=W_i\mathcal B_i\), and the original propagator \(Q_m=q^m I_{S_m}\) at its physical cut. The literal marked Hochschild boundary is
\[
\boxed{
\begin{aligned}
b_{\rm cyc}\bigl((H_u)_0\otimes Q_mB_tV_{-t}\bigr)
={}&Q_mB_t[(H_u)_0,V_{-t}]\\
&-Q_m[B_t,(H_u)_0]V_{-t}.
\end{aligned}}
\tag{10}
\]
Both factors are actual mode words, with exactly one \(L_e\) insertion. The internal grade \(m-t\), the physical \(Q_m\), every branch and every original coordinate coefficient remain when the rows are summed.

The branch contribution of the seam therefore has the exact decomposition
\[
\boxed{
\begin{aligned}
-Q_mB_t[(H_u)_0,V_{-t}]
={}&-b_{\rm cyc}\bigl((H_u)_0\otimes Q_mB_tV_{-t}\bigr)\\
&-Q_m[B_t,(H_u)_0]V_{-t}.
\end{aligned}}
\tag{11}
\]
This is a bounded integral primitive for the first term, with its surviving contact retained. It is not a primitive for the complete four-row return.

## The contact and its selected domain

If the branch state \(b\) has weight \(g\), the complete contact is
\[
\boxed{
[B_t,(H_u)_0]
=\sum_{j\ge0}\binom{g-1-t}{j}
(b_jH_u)_{g+h-2-t-j}.
}
\tag{12}
\]
Each state \(b_jH_u\) lies in \(L_e\). The actual nonvacuum witness state \(u\), all nonzero singular products and the subsequent mode of \(v\) remain. A commutator label does not make these states primal.

The selected insertion in (12) is naturally at the branch, while \(v\) is primal at the node. The original source had its selected leg at the node. The precise difference is the concrete quotient
\[
\boxed{
\frac{L_{e,i}\otimes S_O+S_i\otimes L_{e,O}}
{S_i\otimes L_{e,O}}.
}
\tag{13}
\]
The displayed term has actual numerator
\[
\frac{h(b_j u)\otimes v}{12}.
\tag{14}
\]
In the common numerator lattice, the exact fixed-node membership condition is membership of
\(h(b_j u)\otimes v\) in
\(S_i\otimes(12S_O+I_{\omega,O})\), with all sums retained. A sufficient direct factorwise transfer condition is
\[
hv\in12S+I_\omega.
\tag{15}
\]
It is not asserted necessary for a nonprimitive branch numerator or a sum: branch divisibility and cancellations can also affect the exact tensor membership. No tensor injection over a possibly ramified \(R/3R\) is assumed.

When \(3\mid h\), \(H_u\) is primal above three, so this particular seam/contact is primal. When \(3\nmid\operatorname{wt}v\), the original weight action puts \(v\) in \(I_\omega\), so (15) holds. Neither observation removes the remaining four-row return, its elliptic period or its clearing scalar. The right weights divisible by three and the unit-left-weight contact retain the displayed domain question.

The earlier integration quotients
\(E_{e,\rm br}\otimes L_{e,O}\) and
\(L_{e,\rm br}\otimes Q_\omega\)
also remain in the current comparison. The new relocation quotient (13) does not replace them.

## The full chain still has its conductor

The accepted actual chains obey
\[
b_{\rm cyc}\mathsf C_\gamma
=\gamma\mathsf J_{\rm RET}^{\rm mode}-\mathsf L_\gamma,
\tag{16}
\]
where \(\mathsf L_\gamma\) contains the complete four-row return, every intermediate grade, nonvacuum state and original frame. Formula (10) removes its product-order seam only together with (12)–(14). Its coefficients come from the witness; they have not been shown divisible by \(\gamma\).

Consequently, the new integral homotopy cannot simply be divided by a nonunit \(\gamma\). The full primitive certificate would still require an actual remainder homotopy and literal \(\gamma\)-divisibility of the aggregate chain, including the branch contact, its selected-leg domain class, both prior integration corrections and the original current completion. A scalar trace equality after multiplication by \(\gamma\) does not supply that statement.

The coordinated arithmetic branch pursues a weaker original-trace certificate at the fixed conductor. It retains the complete \(C_\gamma-P_\gamma-X_\gamma\) column, normal \(k/3\) component and actual coefficient connecting maps. No identification of a cyclic primitive with the fixed-node current source is inferred here. Ordinary bar augmentation, zero supertrace and acyclicity are not substituted for the marked coefficient observation.

The new unconditional result is the seam primitive (10)–(11) and its explicit remaining OPE/domain contact. The right-product identity (7) proves the precise limitation of Euler simplification. No primitive of the complete return, no literal division of its full chain by a nonunit \(\gamma\), and no new original-trace vanishing are established.
