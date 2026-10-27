# Charged reflection circle source

Author derivation, 2026-10-27, batch 44. The [entry](../ENTRY.md) and current next step were read in full. An actual neutral reflection difference has a literal paired permutation-circle source. Reorienting its reflected circles to the same selected twisted module produces a finite, explicit singular-state correction. Its leading scalar is a dyadic unit, and an actual current calculation shows that the correction can have nonzero selected action.

The same construction applies to a neutral state representative of every original two-mode block, including both coefficient extractions. It also gives an exact reflection-odd state lift of the physical square commutator without halving a Ward state. These statements provide a state-source interface for the complete reflection boundary. They do not turn it into a vanishing higher-circle source: the orientation correction, endpoint returns, physical square, and complete secondary term remain.

## Paired actual source

Let \(T_R=S^{\otimes m}\), \(U_R=T_R^{C_m}\), with the supplied coordinate-stable seed order and \(m\) invertible in \(R\). Let \(g\) be the cycle and \(r\) the physical reflection, so \(rgr=g^{-1}\). For a neutral tensor state \(t\) with an actual finite tensor presentation, the [occupied-slot normal form](permutation-tensor-normal-form.md) gives a literal identity

\[
t=\mathsf S(a)+\Xi_g,\qquad
\mathsf S(a)=\sum_j a^{(j)},
\tag{1}
\]

where \(\Xi_g\) is an explicit finite sum of ordinary twisted circles. Its scalar coefficients divide only by \(m\). Every nonprimary output remains.

Reflection fixes every single-slot sum. Consequently

\[
\boxed{(1-r)t=\Xi_g-r\Xi_g.}
\tag{2}
\]

There is no factor of two in (2). If an anti-necklace state is specified first, its primitive presentation \((1-r)t\) can be chosen integrally by selecting one member of each exchanged necklace pair.

The second source in (2), however, is a \(g^{-1}\)-circle source. On one fixed \(g\)-twisted selected module, it cannot be treated as another \(g\)-circle without changing its scalar kernel. This is the distinction addressed next.

## Complete orientation correction

For \(1\le s<m\), let \(a\in T^s_A\), \(b\in T^{-s}_B\) be actual homogeneous tensor states, where superscripts indicate the \(g\)-eigenlabel. Use the ordinary generalized circle

\[
\mathsf B^g_{s,q}(a,b)
=\operatorname{Res}_z
\frac{(1+z)^{A-1+s/m}}{z^{q+1}}Y(a,z)b,
\qquad q\ge0.
\tag{3}
\]

Set

\[
s'=m-s,\qquad a'=ra,\quad b'=rb,\qquad
\delta_s=\frac{2s}{m}-1.
\tag{4}
\]

The reflected fields have \(g\)-labels \(s',-s'\). Their correct \(g\)-circle exponent is \(A-s/m\), while reflection retains the old exponent \(A-1+s/m\). Expanding their difference gives the exact state identity

\[
\boxed{
r\mathsf B^g_{s,q}(a,b)
=\sum_{k=0}^{q}\binom{\delta_s}{k}
\mathsf B^g_{s',q-k}(a',b')
+\mathsf R_{s,q}(a',b'),}
\tag{5}
\]

with the finite actual correction

\[
\boxed{
\mathsf R_{s,q}(a',b')
=\sum_{\substack{k\ge q+1\\j\ge0}}
\binom{\delta_s}{k}
\binom{A-s/m}{j}
a'_{\,j+k-q-1}b'.}
\tag{6}
\]

Every mode in (6) is nonnegative. Thus the scalar kernel is regular, but the retained states are singular OPE products; they are not regular negative-mode products.

To prove (5), multiply the correct \(g\)-circle kernel by
\((1+z)^{\delta_s}=\sum_{k\ge0}\binom{\delta_s}{k}z^k\).
Terms \(k\le q\) are the displayed circles. For \(k\ge q+1\), expand the remaining numerator and take the residue, obtaining (6). Actual truncation of \(Y(a',z)b'\) makes the sum finite for each \(q\). All coefficients are integral at two and three because their upper binomial arguments lie in \(\mathbb Z_p\). No invariant form or additional dual basis is introduced.

There is a useful entire-family form. Put
\(\mathcal B_s(t)=\sum_{q\ge0}t^q\mathsf B^g_{s,q}\) and

\[
H_\delta(z,t)
=\frac{(1+z)^\delta-(1+t)^\delta}{z-t}
=\sum_{k\ge1}\binom{\delta}{k}
\sum_{j=0}^{k-1}z^{k-1-j}t^j.
\tag{7}
\]

Then

\[
\boxed{
\begin{aligned}
r\mathcal B_s(a,b;t)
={}&(1+t)^{\delta_s}\mathcal B_{s'}(a',b';t)\\
&+\operatorname{Res}_z
(1+z)^{A-s/m}H_{\delta_s}(z,t)Y(a',z)b'.
\end{aligned}}
\tag{8}
\]

Write \(\mathcal R_s(a,b;t)\) for the correction on the second line of (8). The complete orientation return has the exact involution relation

\[
\boxed{r\mathcal R_s(a,b;t)
=-(1+t)^{\delta_s}\mathcal R_{m-s}(ra,rb;t).}
\tag{8a}
\]

Indeed, \(H_{-\delta}(z,t)=-H_\delta(z,t)/[(1+z)^\delta(1+t)^\delta]\), which gives (8a) directly; applying reflection twice in (8) gives the same identity. Thus opposite labels pair by an integral invertible convolution. This keeps the complete reflected source consistent, but introduces no factor of two and does not make either correction act as zero.

The correction is coefficient-finite in \(t\) and uses only the actual nonnegative modes in (6). The factor \((1+t)^{\delta_s}\) has unit constant coefficient. At residue characteristic two,

\[
\delta_s=\frac{2s-m}{m}\in R^\times.
\tag{9}
\]

Thus the first correction coefficient is not supplied with a factor of two by the orientation change.

In the occupied-slot reduction, the first circle label is a single-slot Fourier field and the second is an orbit of an occupied tensor. A nonnegative mode on a different or vacuum slot is zero. Every state in (6) therefore contracts the new label with an already occupied slot, reducing the occupied-slot count by one. Its total label weight is also lower by at least one. This is an actual finite state reduction, not a claim of vanishing selected action.

## Fixed-orientation source and endpoint

Suppose the normal form (1) is written explicitly as
\(\Xi_g=\sum_\nu c_\nu\mathsf B^g_{s_\nu,q_\nu}(a_\nu,b_\nu)\).
The reduction of invariant tensors uses nonzero labels, so (5) gives

\[
\boxed{
\begin{aligned}
(1-r)t
={}&\sum_\nu c_\nu\left[
\mathsf B^g_{s_\nu,q_\nu}(a_\nu,b_\nu)
-\sum_{k=0}^{q_\nu}\binom{\delta_{s_\nu}}k
\mathsf B^g_{m-s_\nu,q_\nu-k}(ra_\nu,rb_\nu)
\right]\\
&-\sum_\nu c_\nu\mathsf R_{s_\nu,q_\nu}(ra_\nu,rb_\nu).
\end{aligned}}
\tag{10}
\]

Every circle in the first line now has the same \(g\) convention. The [literal higher-circle return](permutation-higher-circle-return.md#individual-circle-endpoint) reduces that line to its \(2n\) endpoint-label returns and an explicit higher-circle remainder. The entire second line remains.

In particular, it is incorrect to infer that a reflection-odd source has only lower-seed endpoint returns merely because the single-slot terms canceled in (2). Its fixed-orientation presentation contains the actual singular-state source (6). The complete relative witness applies to the first line of (10), and does not erase the second.

## Actual nonzero correction

The leading correction is visible in genuine VOA products. Let \(x,y\in V_1\) be currents, and take
\(a=U_s(x)\), \(b=U_{-s}(y)\), with the Fourier normalization of the tensor normal form. The reflected fields satisfy

\[
a'_0b'=\mathsf S([x,y]),\qquad
a'_1b'=mB(x,y)\mathbf1,\qquad
a'_j b'=0\quad(j\ge2).
\tag{11}
\]

For \(A=1,q=0\), the constant term of the regular correction kernel is \(\delta_s\), while its linear coefficient is

\[
\binom{s/m}{2}-\binom{1-s/m}{2}=0.
\]

Hence the exact state and selected action are

\[
\boxed{
\mathsf R_{s,0}(ra,rb)=\delta_s\mathsf S([x,y]),
\qquad
o_g(\mathsf R_{s,0})|_{V_n}=\delta_s[x,y]_0|_{V_n}.}
\tag{12}
\]

The second formula follows from the actual single-slot current normalization \(mD_mx=x\). Whenever this current has nonzero action on the selected space, (12) is a nonzero actual correction. For example, if some \(z\in V_1\) satisfies \([[x,y],z]\ne0\), the nonzero descendant \(T^{[n-1]}z\in V_n\) detects the action: current zero modes commute with translation. This is a state-product obstruction to discarding the orientation return, not a VOA-family divisibility calculation.

Its uninserted trace is zero because it is a current commutator. An intermediate mark cannot therefore be removed by invoking that trace; its actual commutator with the current must remain. No assertion is made that the particular original \(\mathcal R\)-insertion detects every such current.

There is also an exact conformal-vector comparison, independent of currents. For \(a=U_s(\omega)\), \(b=U_{-s}(\omega)\), the Virasoro OPE gives

\[
\boxed{\mathsf R_{s,0}(ra,rb)
=\delta_s(T+2)\mathsf S(\omega).}
\tag{13}
\]

The vacuum coefficient cancels, as does the absent third-order pole; the other two coefficients are \(\delta_s\). This correction is a literal translation Ward state. It vanishes after its full zero-mode action, but should be retained while transporting a state or a necklace projection. The [primitive cocycle](charged-primitive-mode-cocycle.md) specifies that transport error.

## State source for every original mode block

There is an actual neutral state representative for the complete two-mode family, not just the central block. Let \(h=nm\), \(N=2h\), and retain

\[
\mathcal T_{a,i}(B)
=\sum_{j,k}B_{kj}(v^j)_p(u_k)_q,
\qquad p=N-a+i-1,\quad q=a-i-1.
\tag{14}
\]

Set \(d=a-h-i\), so \(p=h-d-1\), \(q=h+d-1\). Let \(D_{a,r}(x,y)\) be the actual integral cross-level state in [the relative state witness](circle-relative-state-witness.md), whose zero mode on physical grades through \(a\) is
\(x_{\operatorname{wt}x-r-1}y_{\operatorname{wt}y+r-1}\).
For \(r=0\), use the actual higher-Zhu product \(x*_a y\).

For the indicated original charged inputs, define

\[
\mathsf L_{a,i}(v,u)=
\begin{cases}
D_{a,d}(v,u),&d>0,\\
v*_a u,&d=0,\\
\displaystyle
\mathbf1_{s\le a}D_{a,s}(u,v)
+\sum_{\ell=0}^{N-1}\binom{h+s-1}{\ell}v_\ell u,
&d=-s<0.
\end{cases}
\tag{15}
\]

For \(a=0\), the last line simply has no cross-level term. The actual state action is

\[
\boxed{o(\mathsf L_{a,i}(v,u))=(v)_p(u)_q
\quad\text{on every physical grade through }a.}
\tag{16}
\]

The first two cases are the exact cross-level or higher-Zhu action. In the third, reverse the two original modes and use their VOA commutator. The reversed rightmost mode lowers weight by \(s\), and is zero throughout the indicated range when \(s>a\). The remaining commutator is precisely the finite sum in (15), since \(p+q=N-2\). This proves (16) with all terms retained.

The finite compiler also bounds its actual output weights. In the cross-level kernel the lowest possible mode index is \(-2a-1\); the higher-Zhu product has the same bound. The singular terms in the last line of (15) have weight at most \(2h-1\). Thus every component of \(\mathsf L_{a,i}\) has weight at most \(2h+2a\). The original two coefficient extractions only use \(a\le2N=4h\), so these state sources require weights through at most \(10h\). This is a finite state requirement, but it exceeds the original external grade bound.

Define the weighted neutral state
\(\mathsf L_{a,i}(B)=\sum_{j,k}B_{kj}\mathsf L_{a,i}(v^j,u_k)\).
Then

\[
o(\mathsf L_{a,i}(B))=\mathcal T_{a,i}(B),\qquad
o(r\mathsf L_{a,i}(B)-\mathsf L_{a,i}(B))
=r\mathcal T_{a,i}(B)r-\mathcal T_{a,i}(B).
\tag{17}
\]

Thus every original reflected mode boundary has a literal anti-neutral state source. Formula (10) can be applied to each such state once its actual canonical tensor presentation is supplied.

For the complete exterior carrier \(K(x,y)\), retain the original extractor
\(\mathfrak e_N=[x^Ny^N]-[x^{2N}y^0]\).
If \(\Delta K=rKr-K\), the full boundary is

\[
\wedge^2(rKr)-\wedge^2K
=\wedge^2(K,\Delta K)+\wedge^2\Delta K.
\tag{18}
\]

Equations (15)–(17) supply the state sources of every entry of \(\Delta K\), with all \(a,i\) needed in both coefficient extractions. Inserting their fixed-orientation presentations into (18) retains the circle part, every cross term with (6), and its quadratic correction. No isolated boundary coefficient replaces the full \(\mathcal O\).

## Exact physical anti-state lift

The [selected-square state comparison](charged-selected-square-state.md) gives
\(F_0=(r\Phi)*_h\Phi\), with \(o(F_0)=o(r\Phi)o(\Phi)\) on physical grades through \(h\); its restriction to \(U_h\) is \(T_0^2\). Therefore

\[
\boxed{
\mathfrak J_h^{\mathrm{st}}=F_0-rF_0
=(r\Phi)*_h\Phi-\Phi*_h(r\Phi),\qquad
o(\mathfrak J_h^{\mathrm{st}})|_{U_h}
=T_0^2-rT_0^2r.}
\tag{19}
\]

This is exactly reflection odd as a state. It gives the physical Borcherds commutator without dividing its divided-translation Ward correction by two. Its paired tensor-circle source is (2), and its same-orientation source is the complete formula (10).

The equality in (19) is on the specified physical grades. It is not an equality of this state with the earlier Borcherds bracket on every module, nor does it identify the opposite-top square with the neutral primitive source \(F_h-X_h\). The opposite-top state, higher partners, and the secondary cocycle remain in their actual placements.

The same selected-square comparison supplies a finite neutral representative for the complete opposite-top state \(F_-\). Its two reflected coevaluation symmetries remove all charged reflection labels after the full four-term Borcherds crossing. Consequently both physical square states can be presented using only neutral and opposite-charge state products, with exactly the original two dual insertions. This is a literal state equality; it does not move a selected mark through any intermediate state. Its finite state-map premise, including the higher outputs through weight \(6h-2\), remains necessary before applying the canonical tensor normal form.

## Original cost and remaining return

The scalar identities (5)–(10) preserve any supplied canonical state coefficient conductor. They use no new inverse form; original top-coevaluation coefficients multiply them unchanged. Under a literal canonical three-sector state premise, the states (15) also carry just their original charged dual insertions, since their coefficients are integers and their products have opposite charge.

A bound only for the selected operators \(\mathcal T_{a,i}\), or for the traced matrices \(\mathcal C,\mathcal R\), does not supply that state premise or a canonical tensor presentation of (15). Their source weights can exceed the original external mode grades. Reconstructing the actual magnetic output in \(S^{\otimes m}\) may therefore require its actual output-dual numerator and Smith cost. This cost must be retained; it is not silently equated with the selected scalar \(c^2\). A different full magnetic order likewise needs an actual comparison with the canonical tensor order.

The [canonical neutral-state transpose](permutation-neutral-state-transpose.md#finite-actual-return-label) supplies this reconstruction for the complete two-mode state. It contracts the original top coevaluation to an actual trace before taking output valuations, then applies the finite integral correction matrix from (6) to the entire collected numerator. The top Gram inverse cancels inside that contraction; the exact output tensor-dual cost remains. The corresponding two-coevaluation physical square still requires its complete four-top numerator, including any intermediate seed duals. Neither construction by itself proves the numerator divisibility needed at a proposed smaller scalar.

At the complete operator level the target is still

\[
c^2E_0/m\equiv
\operatorname{Tr}\mathsf M_c+2\mathsf S_c
\equiv c^2(\mathcal P+\mathcal O+2\Psi)\pmod{4R}.
\tag{20}
\]

The primitive marked transport contributes its exact \(2H_D\) return when an actual reflection-invariant mode is moved through the quotient. A genuine exterior mode boundary has \(\mathcal O_Y+2\Psi_Y=0\), with both pieces retained. The orientation state (6) is not automatically such a boundary: (12) gives a concrete nonzero action, while (13) exhibits a genuine Ward piece.

The new source bridge covers all original reflection blocks through (15)–(18). It leaves the finite endpoint circles, the complete orientation singular return, both physical squares, \(\Omega\), \(e_2\), and the original coevaluation cost. No argument here makes their entire combined residue vanish or proves a uniform conductor. The universal Lin–Pei assertion remains unresolved.
