# Physical comparison of the combined Higman source

Author derivation, 2026-10-27, bounded batch 46 from \(\mathtt{ccba9f2}\). The [entry](../ENTRY.md) and updated next step were read in full. The explicit Higman residual and its charged magnetic-circle source have a joint finite comparison by actual neutral physical circles. Their sum reduces to one ordinary Higman defect. The comparison is integral on the original two-dual source tensor and introduces no additional scalar clearing.

The retained ordinary defect has an exact return on every lower seed deck. Its two simplest vacuum tests are explicit. Neither test is evaluated to a nonzero or divisible scalar here, so complete absorption is not proved. This concerns the Higman source, not an identification of primitive \(F_h-X_h\) with the physical square or secondary scalar.

## Original combined source

Use the notation of the [actual Higman source](charged-bottom-higman-source.md): \(R\) is the characteristic-zero DVR with fraction field \(K\), \(L=(S^{\otimes m})^{C_m}\), \(h=nm\), \(m>\max(2n,3)\), and \(H=S_n\otimes_RK\). Retain the original paired tops \(u_i,v^j\), \(\epsilon=(-1)^h\), and

\[
\begin{aligned}
E_{ij}
&=\epsilon\operatorname{Res}_z
(1+z)^{2h}z^{-2h-1}Y(u_i,z)v^j,
&\Theta&=\sum_iE_{ii},\\
\tau_H(b)&=\operatorname{Tr}_H o(b),
&\mathscr H_\ell(b)
&=\sum_{i,j}(E_{ij}*_\ell b)*_\ell E_{ji},
\qquad \ell=0,h.
\end{aligned}
\tag{1}
\]

Every \(E_{ij}\) is an actual neutral state, with weights between \(2h\) and \(4h\). The previous residual and source are the specified states \(\mathfrak D_h(b)\) and \(\mathfrak W_h(b)\), with literal opposite-charge labels and right-circle transport. Their exact sum is

\[
\mathfrak D_h(b)+\mathfrak W_h(b)
=\mathscr H_h(b)-\tau_H(b)\Theta.
\tag{2}
\]

The present comparison starts from this whole state equality. It does not absorb the charged rows one at a time.

## Finite physical-circle difference

For actual neutral states, write \(*=*_{0}\) and

\[
C_q(a,b)=\operatorname{Res}_z
(1+z)^{\operatorname{wt}a}z^{-q-2}Y(a,z)b,
\qquad q\geq0.
\tag{3}
\]

These are actual full physical tensor-circle inputs at level \(n/m<1\). Inhomogeneous first labels are split into their actual weight components.

Put \(\alpha_s=(-1)^s\binom{h+s}{s}\), and define integers

\[
d_{h,q}
=\sum_{s=0}^{h}\alpha_s
\binom{h}{h+s-q-1},
\qquad 0\leq q\leq2h-1.
\tag{4}
\]

The scalar Laurent identity

\[
(1+z)^h\sum_{s=0}^{h}\alpha_s z^{-h-s-1}-z^{-1}
=\sum_{q=0}^{2h-1}d_{h,q}z^{-q-2}
\tag{5}
\]

is immediate by polynomial expansion: the \(z^{-1}\) coefficient on the left before subtraction is one, and the remaining powers lie between \(-2\) and \(-2h-1\). Hence the exact state difference is

\[
\boxed{
a*_h b-a*b
=\Delta_h(a,b),\qquad
\Delta_h(a,b)=\sum_{q=0}^{2h-1}d_{h,q}C_q(a,b).}
\tag{6}
\]

Use the accepted literal right-circle compiler \(\mathcal R_q(a,b;c)=C_q(a,b)*c\) from [the neutral product source](charged-neutral-circle-product.md#literal-right-circle-closure). Its complete integer input labels are supplied there; no new ideal-closure argument is needed.

Define the finite neutral-circle source

\[
\boxed{
\mathscr J_h(b)
=\sum_{i,j}\sum_{q=0}^{2h-1}d_{h,q}
\left[
C_q(E_{ij}*_h b,E_{ji})
+\mathcal R_q(E_{ij},b;E_{ji})
\right].}
\tag{7}
\]

Every final circle input in (7), after the supplied \(\mathcal R_q\) expansion, is an actual neutral tensor state. Telescoping the two bracketed products gives the literal identity

\[
\begin{aligned}
(a*_h b)*_h c-(a*b)*c
&=\Delta_h(a*_h b,c)+\Delta_h(a,b)*c,\\
\mathscr H_h(b)-\mathscr H_0(b)&=\mathscr J_h(b).
\end{aligned}
\tag{8}
\]

Combining (2) and (8), set \(\mathscr C_H(b)=\mathscr H_0(b)-\tau_H(b)\Theta\). Then

\[
\boxed{
\mathfrak D_h(b)+\mathfrak W_h(b)-\mathscr C_H(b)
=\mathscr J_h(b).}
\tag{9}
\]

Equation (9) is the new actual physical-circle comparison. It replaces the combined charged residual/source by a single specified ordinary neutral defect, rather than declaring either charged part zero.

## Original two-dual normalization

The source tensor for (7) is

\[
\mathcal Q_b=\sum_{i,j}E_{ij}\otimes b\otimes E_{ji}
\in U_K^{\otimes3}.
\tag{10}
\]

Each summand contains exactly the two original dual insertions \(v^j,v^i\). Formula (7) is an integer trilinear state operation on (10). All operations stay through weight \(8h+\operatorname{wt}b+4h=12h+\operatorname{wt}b\); the outer right-circle compiler does not increase the weight of its input product. For inhomogeneous \(b\), use its maximal weight.

Consequently the following sufficient canonical condition preserves the prescribed scalar \(c^2=\pi^{2\delta}\):

\[
\boxed{
c^2\mathcal Q_b\in L^{\otimes3}
\quad\Longrightarrow\quad
c^2\mathscr J_h(b)\in O_{\mathrm{phys}}^{\mathrm{full}}(S^{\otimes m}).}
\tag{11}
\]

The condition on the entire tensor allows cancellations in the original contraction. The stronger termwise condition \(cE_{ij}\in L\), \(b\in L\) is sufficient as well. Neither condition follows merely from magnetic state closure or integral selected matrices, and neither is asserted universally.

Under (11), physical absorption at this same normalization is exactly reduced to

\[
\boxed{
c^2\bigl(\mathfrak D_h(b)+\mathfrak W_h(b)\bigr)
\in O_{\mathrm{phys}}^{\mathrm{full}}
\iff
c^2\mathscr C_H(b)\in O_{\mathrm{phys}}^{\mathrm{full}}.}
\tag{12}
\]

Over \(K\), equation (9) is unconditionally a finite physical-circle comparison, because its neutral labels belong to \(U_K\). At the integral level, the precise additional issue is the original tensor (10), not a new factorial, a charge-two Gram, or an extra coevaluation. Equation (12) does not assert that the retained state on either side is a relation.

## Complete lower-deck return

Use every nonzero lower seed block \(V_s\), \(0\leq s<n\), with the actual convention from [the fractional return](charged-fractional-circle-return.md#exact-bottom-of-each-physical-deck):

\[
\beta=\frac{n-s}{m},\qquad
\mathfrak b_s=-(n-s)\pmod m,\qquad
\lambda_s=h-\beta,\qquad
\kappa=\begin{cases}1,&V_1\ne0,\\2,&V_1=0,\end{cases}
\qquad
\mu_{2,\mathfrak b_s}=h-2\beta+\varepsilon_2,\quad
\varepsilon_2\in\{0,1\}.
\tag{13}
\]

The whole seed window has width \(n/m<1\), so each \(V_s\) is a bottom for the neutral integer-mode algebra \(U\). Thus \(\rho_s(a*b)=\rho_s(a)\rho_s(b)\) on \(V_s\). Define the actual neutral matrices

\[
A_{ij}^{(s)}=\rho_s(E_{ij}),\qquad
B_s=\rho_s(b),\qquad
\Theta_s=\sum_iA_{ii}^{(s)}.
\tag{14}
\]

The complete joint return of (9) is therefore

\[
\boxed{
o\bigl(\mathfrak D_h(b)+\mathfrak W_h(b)\bigr)\big|_{V_s}
=\sum_{i,j}A_{ij}^{(s)}B_sA_{ji}^{(s)}
-\tau_H(b)\Theta_s.}
\tag{15}
\]

All physical circles in (7) vanish on the retained physical cutoff. No assertion that the \(A_{ij}^{(s)}\) are matrix units on a lower deck has been made. They are the complete actions of their literal neutral states.

Their fractional charged construction is explicit. For \(0\leq r\leq4h\), put

\[
\psi_r(\beta)=
\sum_{\ell=0}^{4h-r}
\binom{2h-r}{\ell}\binom{-\beta}{\ell+r}.
\tag{16}
\]

This is the single \(q=h\) summand of the [full fractional higher-star compiler](charged-contracted-fractional-star-return.md#fractional-higher-star-kernel), without its coefficient \((-1)^h\binom{2h}{h}\). It is the residue kernel of \(\mathsf D_{h,h}\) itself, so no division by that coefficient is used. The same finite Borcherds expansion gives its full two-mode return, with offsets \(r+\beta-h\) and \(h-r-\beta\). For \(r\leq2h\), Vandermonde gives

\[
\psi_r(\beta)=\binom{2h-r-\beta}{2h}.
\tag{17}
\]

For the first charge \(+1\), the actual deck bounds are \(\kappa\leq r\leq h-\varepsilon_2\). The rightmost opposite mode passes through electric grade \(r\). Keep the entire singular state

\[
Z_s^D(u,v)=
\sum_{j=0}^{2h-1}
\left[
\sum_{r=h-\varepsilon_2+1}^{4h}
\psi_r(\beta)\binom{r+\beta-1}{j}
\right]u_jv.
\tag{18}
\]

The reversed mode product vanishes above the indicated endpoint bound; its commutator is precisely the state in (18). All actual singular outputs, including a vacuum component, remain. Consequently

\[
\boxed{
\begin{aligned}
A_{ij}^{(s)}
=\epsilon\Bigg[
&\sum_{r=\kappa}^{h-\varepsilon_2}
\binom{2h-r-\beta}{2h}
(u_i)_{r+\beta-1}
(v^j)_{2h-r-\beta-1}\\
&+o\bigl(Z_s^D(u_i,v^j)\bigr)
\Bigg]\Big|_{V_s}.
\end{aligned}}
\tag{19}
\]

An inverted endpoint interval is empty. If both original and reversed paths vanish in a gap, its singular commutator remains in (18) and has zero action there; its state is not discarded. At the selected block \(s=n\), use the actual untwisted formula \(A_{ij}=|u_i\rangle\langle v^j|\), not the lower-deck parameters (13).

All scalar coefficients in (16)–(19) lie in \(\mathbb Z[1/m]\). Formula (19) is linear in its one original dual, and (15) contains two original duals after expansion. It combines their actual neutral actions before valuation. It does not supply an integral lattice bound for a fractional path solely from magnetic state closure.

## Two exact vacuum tests

On the actual physical vacuum deck \(V_0\), write \(\lambda_0\) for its scalar neutral action and let \(A^0=(\lambda_0(E_{ij}))_{ij}\). Put

\[
t_H=\operatorname{tr}(A^0),\qquad
k_H=\operatorname{tr}\bigl((A^0)^2\bigr),\qquad
D=\dim H.
\tag{20}
\]

These are literal finite contractions of (19). Equation (15) becomes

\[
\boxed{
\lambda_0\bigl(\mathfrak D_h(b)+\mathfrak W_h(b)\bigr)
=\lambda_0(b)k_H-\tau_H(b)t_H.}
\tag{21}
\]

For the two actual neutral inputs \(b=\mathbf1\) and \(b=\omega_U-h\mathbf1\), respectively, this gives

\[
\boxed{
k_H-Dt_H,\qquad -\frac nm\,k_H.}
\tag{22}
\]

Indeed, \(\tau_H(\omega_U-h\mathbf1)=0\), while its physical vacuum eigenvalue is \(-n/m\). A certified nonzero value in (22) would obstruct absorption of that particular combined Higman source even over \(K\); an integral nonzero residue would obstruct absorption modulo the corresponding prime at its stated clearing. No nonzero, unit, or valuation for \(t_H\) or \(k_H\) is established here.

The new finite comparison is (9), with its exact original-normalization condition (11) and its complete lower-deck return (15), (18)–(19). The ordinary defect \(\mathscr C_H(b)\), its canonical tensor normalization, and its actual deck values remain. A use inside the full physical-square tuple must also carry that tuple's [separate first and secondary source rows](charged-paired-source-tuple.md#complete-first-and-secondary-row); equation (9) does not identify or erase them.

Author check: 55 exact rational comparisons checked the finite kernel (5) and the endpoint specialization (17), for \(0\leq h\leq4\) and the stated endpoint range, with two fractional arguments in (17). The ordinary right-circle compiler and full fractional compiler were used as supplied results, without rerunning their certificates. The new state telescope, original-input count, and complete vacuum tests are derived above.
