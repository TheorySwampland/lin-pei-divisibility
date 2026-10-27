# Charged primitive state source

Author derivation, 2026-10-27, batch 43. The [entry](../ENTRY.md) was reread in full. The primitive square in the complete Ward endpoint has an explicit neutral state source. A contracted four-top identity separates this source into a neutral singular commutator and an actual charge-two quartic return. An integer associator identity records the difference at the state level.

The primitive source and the neutral commutator source use only neutral and opposite-charge state products. Their difference therefore represents the selected quartic charge-two action at the original two-dual conductor under a literal three-sector state-map premise. This is stronger than a scalar trace rearrangement. It does not identify the remaining charge-two contraction, discard the exterior correction, or supply an integral physical circle witness.

## Finite product on the selected grade

Use the actual magnetic extension

\[
A=\bigoplus_{c\in\mathbb Z/m}P^c,\qquad P^0=U,
\qquad h=nm,\qquad H=P^+_h.
\]

Every nonzero charge has no weight below \(h\). Retain the original dual top bases \(u_i\in H\), \(v^i\in P^-_h\), with \(B(u_i,v^j)=\delta_{ij}\), and put \(\epsilon=(-1)^h\).

For a homogeneous state \(a\) of weight \(d\), define the actual finite product

\[
\boxed{
a*_h b
=\sum_{s=0}^{h}\sum_{\ell=0}^{d+h}
(-1)^s\binom{h+s}{s}\binom{d+h}{\ell}
a_{\ell-h-s-1}b.}
\tag{1}
\]

For an inhomogeneous first input, apply (1) to each homogeneous component. All coefficients are integers. This is the higher-Zhu product of [Dong–Li–Mason, equation (2.3), Theorem 3.2 and Proposition 3.4](https://arxiv.org/html/q-alg/9612010).

Let \(E_h=\bigoplus_{a=0}^{h}A_a\), and write \(\rho_h(a)=o(a)|_{E_h}\). The exact action formula is

\[
\boxed{\rho_h(a*_h b)=\rho_h(a)\rho_h(b).}
\tag{2}
\]

For clarity, its finite mode mechanism retains the lower-grade terms before cancellation. The Borcherds iterate on \(E_h\) gives

\[
\begin{aligned}
\rho_h(a*_h b)
={}&\sum_{r=0}^{h}(-1)^r
\left[
\sum_{s=0}^{r}
\binom{h+s}{s}
\binom{-h-s-1}{r-s}
\right]\\
&\hspace{30mm}\cdot
a_{d-1-r}b_{\operatorname{wt}b-1+r}\big|_{E_h}.
\end{aligned}
\tag{3}
\]

Terms whose rightmost mode lowers weight by more than \(h\) vanish by nonnegative grading. The bracketed coefficient is

\[
\binom{h+r}{r}
\sum_{s=0}^{r}(-1)^{r-s}\binom rs
=\delta_{r0}.
\tag{4}
\]

This proves (2) directly. It uses the actual nonnegative grading and all terms of (1), and applies to nonprimary states as well. No inference from a vanishing trace or a claimed integral circle membership is needed.

## Primitive neutral source

The [selected reflection calculation](charged-integral-casimir-normal-form.md#selected-reflection-commutator) contains

\[
M_h=\epsilon\sum_i(v^i)_{h-1}(u_i)_{h-1}\big|_{U_h},
\qquad
P_W=\operatorname{Tr}_{U_h}(r_0M_h^2).
\tag{5}
\]

Define the actual neutral states

\[
\boxed{
\theta_h=\epsilon\sum_i v^i*_h u_i,
\qquad
F_h=\theta_h*_h\theta_h.}
\tag{6}
\]

Equation (2) gives the operator and trace identities

\[
\boxed{
o(\theta_h)|_{U_h}=M_h,\qquad
o(F_h)|_{U_h}=M_h^2,\qquad
P_W=\operatorname{Tr}_{U_h}r_0o(F_h).}
\tag{7}
\]

The state \(\theta_h\) has ordinary weights between \(h\) and \(4h\), and \(F_h\) has weights between \(h\) and \(10h\). These bounds follow immediately from (1). Every homogeneous component is neutral. Their zero modes vanish on \(A_a=U_a\) for \(a<h\), since the rightmost charged zero mode lands in \(P^+_a=0\).

Thus (6) gives a finite state source for the primitive contribution at its specified grade. It is not a replacement of the entire Ward state by \(F_h\).

## Contracted four-top identity

Define the complete neutral singular states

\[
\boxed{
K_{ij}
=\sum_{\ell=0}^{h-1}\binom{h-1}{\ell}
(u_i)_\ell v^j,
\qquad
o(K_{ij})=[o(u_i),o(v^j)].}
\tag{8}
\]

Their components have weights \(h,\ldots,2h-1\). In particular, every term in (8) is nonvacuum. None is replaced by a central pairing.

Now form two literal neutral states

\[
\boxed{
\begin{aligned}
X_h&=\sum_{i,j}v^i*_h(K_{ij}*_h u_j),\\
Y_h&=\sum_{i,j}(v^i*_h v^j)*_h(u_i*_h u_j).
\end{aligned}}
\tag{9}
\]

All products with \(K_{ij}\) are evaluated componentwise by their actual weights. The first state uses a neutral fused action. The second has actual charge-\(-2\) and charge-\(+2\) intermediate states, without a separate coevaluation in either sector.

Equations (2) and (8), followed by the ordinary operator commutator, give the complete contracted identity

\[
\boxed{\rho_h(F_h)=\rho_h(X_h)+\rho_h(Y_h).}
\tag{10}
\]

Indeed, \(\epsilon^2=1\), and the corresponding four charged zero modes satisfy

\[
\begin{aligned}
\sum_{i,j}o(v^i)o(u_i)o(v^j)o(u_j)
={}&\sum_{i,j}o(v^i)[o(u_i),o(v^j)]o(u_j)\\
&+\sum_{i,j}o(v^i)o(v^j)o(u_i)o(u_j).
\end{aligned}
\tag{11}
\]

The last line acts on \(U_h\) through the literal path

\[
U_h\longrightarrow P^+_h\longrightarrow P^2_h
\longrightarrow P^+_h\longrightarrow U_h.
\tag{12}
\]

Thus the primitive square splits into an explicit neutral singular action and a nonopposite charged-top return. Both sides use the complete two copies of the original top coevaluation. No charge-two Gram inverse or additional top dual basis occurs.

The trace of the last line in (11) is a single quartic trace. It is not automatically the factorized scalar \(\operatorname{Tr}_H(\mathcal T_h\mathcal R_h)\) from the Ward kernel convolution. Those are different contractions, and (10) does not identify them.

## Explicit associator source

There is a literal state witness for the difference in (10). For the product (1), define

\[
\begin{aligned}
\mathfrak A_h(a,b,c)
&=(a*_h b)*_h c-a*_h(b*_h c),\\
\mathfrak Q_h(b,c)
&=b*_h c-c*_h b-K(b,c),\\
K(b,c)
&=\sum_{\ell\geq0}
\binom{\operatorname{wt}b-1}{\ell}b_\ell c
\end{aligned}
\tag{13}
\]

for homogeneous \(b\), extending linearly as needed. In the application \(b=u_i,c=v^j\), the last state is exactly \(K_{ij}\).

For any four actual inputs, the following identity is an exact equality of states:

\[
\boxed{
\begin{aligned}
&(a*_h b)*_h(c*_h d)
-a*_h(K(b,c)*_h d)
-(a*_h c)*_h(b*_h d)\\
={}&\mathfrak A_h(a,b,c*_h d)
-\mathfrak A_h(a,c,b*_h d)\\
&-a*_h\mathfrak A_h(b,c,d)
+a*_h\mathfrak A_h(c,b,d)\\
&+a*_h(\mathfrak Q_h(b,c)*_h d).
\end{aligned}}
\tag{14}
\]

Expanding the two associators in the first line on the right, then the next two, cancels every nested product except the three terms on the left and the commutator defect displayed in the last line. Thus all source coefficients in (14) are \(+1\) or \(-1\).

Substitute

\[
a=v^i,\qquad b=u_i,\qquad c=v^j,\qquad d=u_j
\tag{15}
\]

and sum over \(i,j\). The left side is exactly \(F_h-X_h-Y_h\). Equation (14) therefore gives a finite magnetic associator and commutator source for the operator identity, including its parentheses and original field inputs.

Over the characteristic-zero field, the higher-Zhu associativity and commutator theorems place these defects in \(O_h(A)\), and the two-sided ideal property places their displayed products there as well. This is the conclusion of [Dong–Li–Mason, Lemmas 2.1(iii), 2.2 and Theorem 2.3](https://arxiv.org/html/q-alg/9612010). The explicit source (14) does not by itself express each defect as an integer combination of the ordinary higher-circle generators and translation relations. No such integral circle reduction is inferred from (10).

## Physical source boundary

The states in (6) and (9) lie in the common neutral algebra \(U\), while the field labels in the source (14) belong to the magnetic extension. A physical seed or Fourier tensor-circle witness requires its own actual source map. The selected zero-mode identity does not supply that map.

There is an [actual obstruction](permutation-tensor-normal-form.md#magnetic-relation-and-selected-higher-level) to a general containment from magnetic \(O_h(A)\cap U\) to the physical twisted circle ideal. Form the neutral state

\[
\mathfrak R_h
=(\omega-0\mathbf1)*_h(\omega-\mathbf1)*_h
\cdots *_h(\omega-h\mathbf1),
\]

with fixed left association. By (2), its zero mode on \(E_h\) is \(\prod_{j=0}^{h}(L_0-j)\), hence zero. For the actual holomorphic magnetic extension, \(A_h(A)\) is semisimple and the direct sum of the grades \(A_0,\ldots,A_h\) is faithful. Thus \(\mathfrak R_h\in O_h(A)\cap U\) over the characteristic-zero field.

On the physical permutation-twisted seed grade \(V_r\), \(0\leq r\leq n\), the common conformal vector has eigenvalue \(h-(n-r)/m\). These low seed grades are top spaces of their respective neutral deck sectors, so the same neutral product gives

\[
o(\mathfrak R_h)\big|_{V_r}
=\prod_{j=0}^{h}
\left(h-\frac{n-r}{m}-j\right)I_{V_r}.
\]

This is zero at \(r=n\) and nonzero on the vacuum \(r=0\), because \(m>2n\). The state therefore fails the physical twisted circle relation even though it annihilates the magnetic grades in (2) and the selected seed grade. An integral magnetic circle witness for (14), if obtained, would still require its own physical source comparison, retaining all lower seed grades. The example does not decide that comparison for \(F_h-X_h-Y_h\).

## Conductor and neutral replacement

For the weaker state construction, supply a neutral vertex lattice \(L_0\subset U\), stable under \(r_0\), and charged lattices \(L_\pm\) with the literal neutral module actions and opposite-charge state products in both orientations. Assume these maps preserve the lattices at the finitely many weights used above. Choose \(u_i\) in the positive top lattice and let \(c=\pi^\delta\) satisfy \(cv^i\in L_-\).

The formulas then give

\[
c\theta_h,\qquad cK_{ij}\quad\text{integral},
\qquad
c^2F_h,\qquad c^2X_h\in L_0.
\tag{16}
\]

For \(X_h\), first form the neutral state \(cK_{ij}\), act on \(u_j\), then apply \(cv^i\) in the opposite-charge product. This uses the stated three-sector state maps and no charge-two state lattice.

Consequently the actual neutral state

\[
\boxed{Y_h^{\mathrm{sel}}=F_h-X_h}
\tag{17}
\]

satisfies

\[
\boxed{
c^2Y_h^{\mathrm{sel}}\in L_0,
\qquad
\rho_h(Y_h^{\mathrm{sel}})=\rho_h(Y_h).}
\tag{18}
\]

This is a neutral state representative for the quartic action (12), at the unchanged two-dual conductor. It does not assert equality of \(Y_h^{\mathrm{sel}}\) and \(Y_h\) as states, or integral preservation of each individual map through charge two.

Under a full magnetic vertex model, \(c^2Y_h\) and every term in the source (14) are integral as well: each contains precisely the two original dual insertions. A bound only for the traced matrices \(\mathcal C_{a,i},\mathcal R_{a,i}\) supplies neither this full state assertion nor the three-sector state construction (16). No uniform bound on \(\delta\) is proved.

## Complete endpoint placement

Let \(\Psi_W,\operatorname{Ob}_W,\mathcal T_b,\mathcal R_b\) retain their actual definitions in [the selected reflection commutator](charged-integral-casimir-normal-form.md#selected-reflection-commutator). Its complete formula is

\[
b_{N-1}
=P_W+2\Psi_W+\operatorname{Ob}_W
-\sum_{b=0}^{h}\operatorname{Tr}_H(\mathcal T_b\mathcal R_b),
\qquad N=2h.
\tag{19}
\]

Equations (7), (10), and (18) now provide the actual state-source refinement

\[
\boxed{
\begin{aligned}
b_{N-1}
={}&\operatorname{Tr}_{U_h}r_0o(X_h)
+\operatorname{Tr}_{U_h}r_0o(Y_h^{\mathrm{sel}})\\
&+2\Psi_W+\operatorname{Ob}_W
-\sum_{b=0}^{h}\operatorname{Tr}_H(\mathcal T_b\mathcal R_b).
\end{aligned}}
\tag{20}
\]

The primitive same-charge quartic action in (12), the factorized charge-two convolution in the last line, and the exterior correction all remain. The earlier threshold cancellation uses the separate singular rearrangement with \(\mathsf Q(h)=0\); it cannot be applied to remove only the \(b=h\) term of (20).

The new input is the finite neutral source (6), the complete mixed-channel identity (10), its explicit associator source (14), and the neutral replacement (18). A further actual relation must compare these retained contractions or control their arithmetic. When the endpoint is inserted back into the original defect, \(\Xi\), \(2\Omega\), \(2e_2(T_{\mathrm{sel}})\), and the stress-square contribution remain attached to their original complete formulas.
