# Charged four-top crossing

Author derivation, 2026-10-27, batch 42. The [entry](../ENTRY.md) was reread in full. The actual Borcherds iterate gives a mixed-channel four-top identity: a neutral fused action equals a charge-two top pairing plus an explicit sum of neutral nonvacuum returns. Contracting with the original reflection coevaluation identifies the entire lowest-weight component of the same-charge Casimir in [the integral normal form](charged-integral-casimir-normal-form.md).

That component vanishes as a state when the charged top weight is odd. For even top weight, its selected trace is an explicit pairing of charge-two top Casimirs, and the four-top identity expresses that pairing using the retained neutral action and all its correction terms. Its literal vacuum contraction also saves one of the generic two top-dual conductor costs under a full magnetic model. This is a boundary component of the full charged comparison; it does not cancel its higher components or its Ward endpoint.

## Actual top product

Use the actual magnetic extension and reflection

\[
A=\bigoplus_{c\in\mathbb Z/m}P^c,\qquad
P^0=U,\qquad \sigma P^c=P^{-c},\qquad
\sigma^2=1,\qquad h=nm,\quad N=2h.
\tag{1}
\]

Here \(m>3\) is odd, and every nonzero magnetic sector has no weight below \(h\). All its weight-\(h\) vectors are primary. Write \(B\) for the normalized invariant bilinear form, and choose the original dual bases

\[
u_i\in P^+_h,
\qquad v^i\in P^-_h,
\qquad B(u_i,v^j)=\delta_{ij},
\qquad D=\dim P^+_h.
\tag{2}
\]

For weight-\(h\) inputs define the literal degree-preserving product

\[
a\star b=a_{h-1}b.
\tag{3}
\]

When its output charge is nonzero, its value is again a charged top state. This finite product is not asserted to be associative. Whenever the sum of the two input charges is nonzero, skew symmetry and the nonzero-charge gap give

\[
a\star b=(-1)^h b\star a.
\tag{4}
\]

Every derivative term in that skew formula would start from a state of weight below \(h\), so no omitted descendant survives in (4).

## Four-top iterate

Let \(a,d\in P^+_h\) and \(b,c\in P^-_h\). The following identity is multilinear in these four actual states:

\[
\boxed{
\begin{aligned}
B\bigl((a\star b)\star c,d\bigr)
={}&(-1)^h B(b\star c,a\star d)\\
&+\sum_{j=0}^{h-1}(-1)^j\binom{h-1}{j}
B(a_jc,b_jd).
\end{aligned}}
\tag{5}
\]

The first term on the right pairs the actual \(P^{-2}_h\) and \(P^2_h\) products. Every state in the last line is neutral and has weight

\[
\operatorname{wt}(a_jc)
=\operatorname{wt}(b_jd)
=2h-j-1\in\{h,h+1,\ldots,2h-1\}.
\tag{6}
\]

Thus the correction is entirely nonvacuum. It has not been replaced by the vacuum coefficient of a commutator.

**Proof.** The actual mode iterate gives

\[
\begin{aligned}
(a_{h-1}b)_{h-1}c
={}&\sum_{j=0}^{h-1}(-1)^j\binom{h-1}{j}
a_{h-1-j}b_{h-1+j}c\\
&+(-1)^h\sum_{j=0}^{h-1}(-1)^j\binom{h-1}{j}
b_{2h-2-j}a_jc.
\end{aligned}
\tag{7}
\]

For \(j>0\), the first line's rightmost product is in \(P^{-2}_{h-j}=0\). Its only surviving term is \(a_{h-1}b_{h-1}c\). For a primary vector \(x\) of weight \(h\), the invariant adjoint is

\[
(x_s)^\dagger=(-1)^h x_{2h-s-2}.
\tag{8}
\]

Pair the surviving first term with \(d\) and move \(a_{h-1}\) across the pairing. This gives \((-1)^h B(b\star c,a\star d)\). In the second line of (7), moving \(b_{2h-2-j}\) across produces another \((-1)^h\), canceling its prefactor and leaving precisely the last line of (5). No other term or coordinate denominator is introduced. \(\square\)

The left side contains the actual action of the neutral state \(a\star b\in U_h\). That state need not be primary. The proof does not apply a primary adjoint formula to it; it only uses (8) for the original charged top inputs.

## Original reflection contraction

Define the actual charge-two top states

\[
\kappa_+=\sum_i u_i\star\sigma v^i\in P^2_h,
\qquad
\kappa_-=\sum_i v^i\star\sigma u_i\in P^{-2}_h.
\tag{9}
\]

These definitions use the original invariant-form dual basis, not an independent dual basis in charge two. Define the neutral crossed action and its finite return by

\[
\begin{aligned}
\mathcal L_h
&=\sum_{i,k}
B\bigl((u_i\star v^k)\star\sigma u_k,\sigma v^i\bigr),\\
\mathcal P_{h,j}
&=\sum_{i,k}
B\bigl((u_i)_j\sigma u_k,(v^k)_j\sigma v^i\bigr),
\qquad 0\leq j<h,\\
\mathcal P_h
&=\sum_{j=0}^{h-1}(-1)^j\binom{h-1}{j}\mathcal P_{h,j}.
\end{aligned}
\tag{10}
\]

Substitute \(a=u_i\), \(b=v^k\), \(c=\sigma u_k\), and \(d=\sigma v^i\) into (5), and sum. The same-charge term factors into the two states in (9). Therefore

\[
\boxed{
\mathcal L_h=(-1)^h B(\kappa_-,\kappa_+)+\mathcal P_h,
\qquad
B(\kappa_-,\kappa_+)=(-1)^h(\mathcal L_h-\mathcal P_h).}
\tag{11}
\]

This is a genuine four-top crossing relation between a neutral fused action, a nonopposite charged product, and every neutral correction in (6). It is not a symmetry statement about an arbitrary formal Casimir series.

The form \(\beta(x,y)=B(x,\sigma y)\) on \(P^+_h\) is symmetric, so \(\sum_i u_i\otimes\sigma v^i\) is its symmetric coevaluation. The same holds for the negative charged top. Applying (4) to these tensors proves the exact state cancellation

\[
\boxed{
h\text{ odd}\quad\Longrightarrow\quad
\kappa_+=\kappa_-=0,
\qquad \mathcal L_h=\mathcal P_h.}
\tag{12}
\]

This argument is over the characteristic-zero actual VOA. In particular, it does not divide an integral reflection projector by two. The neutral action and correction in (12) need not vanish individually.

## Lowest same-charge Casimir component

On \(A\otimes A\), retain the original notation

\[
r=1\otimes\sigma,
\qquad
Q=(\sigma\otimes1)s,
\qquad
\mathcal M_N=P^+_h\otimes P^-_h,
\tag{13}
\]

where \(s\) interchanges the factors. The original tensor-top bases and their \(Q\)-transforms are

\[
x_{ik}=u_i\otimes\sigma u_k,
\qquad y^{ik}=v^i\otimes\sigma v^k,
\qquad Qx_{ik}=u_k\otimes u_i.
\tag{14}
\]

Use the **weight-indexed** state coefficient from the [integral normal form](charged-integral-casimir-normal-form.md#actual-casimir-series):

\[
c_{Q,d}=\sum_{i,k}(Qx_{ik})_{4h-d-1}y^{ik}.
\tag{15}
\]

In particular, the mode index for \(c_{Q,h}\) is \(3h-1\). The total charge is \((0,2)\), so no component below weight \(h\) exists. At weight \(h\), its first factor must be the vacuum, and its second factor must be in \(P^2_h\). The tensor mode formula and the actual top OPE pairing give

\[
\begin{aligned}
c_{Q,h}
&=\sum_{i,k}
\bigl((u_k)_{2h-1}v^i\bigr)
\otimes\bigl((u_i)_{h-1}\sigma v^k\bigr)\\
&=\boxed{(-1)^h\mathbf1\otimes\kappa_+.}
\end{aligned}
\tag{16}
\]

The sign comes from \((u_k)_{2h-1}v^i=(-1)^h\delta_{ki}\mathbf1\), since these factor states have weight \(h\). The tensor-top weight \(N=2h\) is even, as required by the original coevaluation normalization.

The selected trace of (16) is particularly simple:

\[
\boxed{
\lambda_+(c_{Q,h})
:=\operatorname{Tr}_{\mathcal M_N}(r\,o(c_{Q,h}))
=D\,B(\kappa_-,\kappa_+).}
\tag{17}
\]

To check the signs, the trace on the negative charged top, with basis \(\sigma u_i\) and dual \(\sigma v^i\), is

\[
\operatorname{Tr}_{P^-_h}\sigma o(\kappa_+)
=\sum_i B(\kappa_+\star\sigma u_i,v^i)
=(-1)^h B(\kappa_+,\kappa_-).
\tag{18}
\]

For the last equality, the invariant form and (4) imply the cyclic identity \(B(a\star b,c)=B(a,b\star c)\) whenever the three nonzero charges sum to zero. Then reverse the two negative-charge inputs in \((\sigma u_i)\star v^i\), contributing \((-1)^h\). Multiplication by the sign in (16) gives (17). The first tensor factor contributes its dimension \(D\).

Combining (11) and (17) gives an actual neutral-channel formula for this selected same-charge component:

\[
\boxed{
\lambda_+(c_{Q,h})
=(-1)^h D\bigl(\mathcal L_h-\mathcal P_h\bigr).}
\tag{19}
\]

The other selector \(P^-_h\otimes P^-_h\) has the same value in (17), because the first factor of (16) is the vacuum and both charged tops have dimension \(D\).

## Coefficient and parity boundary

In the original state \(Z_2\), the entire weight-\(h\) contribution is

\[
\binom{4h-1}{3h-1}c_{Q,h}
=\binom{4h-1}{h}c_{Q,h}.
\tag{20}
\]

Its selected trace is consequently

\[
\boxed{
\binom{4h-1}{h}D\,B(\kappa_-,\kappa_+)
=(-1)^h\binom{4h-1}{h}D
\left(\mathcal L_h-
\sum_{j=0}^{h-1}(-1)^j\binom{h-1}{j}\mathcal P_{h,j}\right).}
\tag{21}
\]

This is the same-charge return that occurs with a minus sign in \(E_0/m=\lambda_0(Z_0)-\lambda_+(Z_2)\). The integer coefficient in (21) has not been suppressed in a residue estimate. If \(s_p(a)\) denotes the sum of the base-\(p\) digits of \(a\), the identity

\[
\binom{4h-1}{h}=\frac34\binom{4h}{h}
\tag{22}
\]

and the factorial valuation formula give

\[
\boxed{
\begin{aligned}
v_2\binom{4h-1}{h}&=s_2(3h)-2,\\
v_3\binom{4h-1}{h}&=1+\frac{2s_3(h)-s_3(4h)}2.
\end{aligned}}
\tag{23}
\]

The second valuation is at least one, while the first can be zero. These statements concern the displayed combinatorial coefficient; they do not control the conductor of its actual state pairing.

In the notation \(H_+(z)=\mathcal A(w)+z\mathcal B(w)\), \(w=z^2/(1+z)\), of the [normal form](charged-integral-casimir-normal-form.md#integral-normal-form), the boundary has the exact coefficient interpretation

\[
\boxed{
\begin{cases}
a_{h/2}=D\,B(\kappa_-,\kappa_+),&h\text{ even},\\
c_{Q,h}=0,\quad b_{(h-1)/2}=0,&h\text{ odd}.
\end{cases}}
\tag{24}
\]

The lower coefficients are already zero by the charged gap, so the leading terms of \(w^a\) and \(zw^a\) identify the indicated coefficients without a further change of basis. For odd \(h\), the actual state support improves from \(d\geq h\) to \(d\geq h+1\). No vanishing of the later \(b_{N-1}\), which represents the full Ward residual, follows from this first boundary cancellation.

## Original conductor and remaining component

For an arithmetic application, supply the full magnetic model stable under \(\sigma\), with integral normalized form, used in [the charge-averaged state return](charged-average-state-return.md#conductor-and-selected-scope). Choose \(u_i\) as a basis of its positive top lattice and retain \(c=\pi^{\delta_{\mathrm{top}}}\) such that \(cv^i\) is in the opposite top lattice. Then

\[
c\kappa_+,\quad c\kappa_-
\quad\text{are integral},
\tag{25}
\]

and every scalar term in (10) contains precisely two original dual insertions. Hence

\[
\boxed{
c^2\mathcal L_h,\quad c^2\mathcal P_{h,j},\quad
c^2 B(\kappa_-,\kappa_+)\in R.}
\tag{26}
\]

The four-top crossing therefore preserves the original two-dual conductor. Its selected boundary has a sharper bound. The operator \(\sigma o(c\kappa_+)\) preserves the negative charged top lattice, so its ordinary trace is integral. Equation (18), and then (16), prove

\[
\boxed{
c\,B(\kappa_-,\kappa_+)\in R,
\qquad c\,c_{Q,h}\text{ is integral},
\qquad c\,\lambda_+(c_{Q,h})\in R.}
\tag{27}
\]

The literal vacuum contraction in (16) has removed one of the two generic dual insertions. By (11), the same improved bound applies to the **difference** \(c(\mathcal L_h-\mathcal P_h)\), without asserting that either summand separately has that smaller conductor. This is an actual cancellation inside the specified neutral combination.

These bounds add no neutral or charge-two Gram inverse, no integral orthogonal basis, and no projector denominator. The stronger full magnetic map premise matters here: the same-charge products and actions in (9), (18), and (27) are not supplied merely by bounds for the old neutral composed return matrices, or by the literal three-sector maps alone. The sharper boundary bound does not replace the original clearing scalar for the complete defect. It also gives no uniform bound for \(\delta_{\mathrm{top}}(m)\), and no extra arithmetic factor when that conductor is already zero.

The new input is the actual mixed tensor identity (5), its reflection contraction (11), and the precise boundary return (17)–(24). Every neutral correction \(\mathcal P_{h,j}\) remains. Higher same-charge Casimir components, the complete neutral state \(Z_0\), and the Ward return \(S_2-S_0=-b_{N-1}\) still require a further relation. Nothing here discards the stress-square term, \(\Xi\), \(2\Omega\), or the elementary-symmetric correction when this boundary calculation is inserted into the full selected identity. The universal Lin–Pei assertion remains unresolved.
