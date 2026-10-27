# Charged inserted low-state crossing

Author derivation, 2026-10-27, bounded batch 46, continuing from local `ccba9f2`. The [entry](../ENTRY.md) and current Next step were reread. This note identifies the first-factor matrices in the surviving [diagonal Ward moment](charged-inserted-pairing-transpose.md) with ordinary actions of explicit physical states of weights at most four. It replaces an unknown first twisted-ground action cost by a finite state-membership condition in the original magnetic model.

The crossing exchanges one original charged-top inverse Gram for one actual seed \(V_\ell\) coevaluation and its model-comparison cost. Neither cost is declared a unit. The resulting diagonal residue still need not vanish, and its transformed ground coefficient remains distinct from the original constant \(b_{N-1}\).

## Physical lowest-space trace

Keep \(h=nm\), \(H=(M_1)_h\), \(m>\max(2n,3)\) prime, and

\[
\ell=\begin{cases}1,&V_1\ne0,\\2,&V_1=0,\end{cases}
\qquad d_\ell=\dim V_\ell,
\qquad W=V^{\otimes m},\qquad U=W^{\langle g\rangle}.
\tag{1}
\]

The actual first ground from [the ground-kernel note](charged-inserted-ground-kernel.md) is

\[
E_j=(U_{0,-j})_\ell
\cong\left\{\sum_{p\in\mathbb Z/m}\zeta_m^{jp}x^{(p)}:x\in V_\ell\right\},
\qquad 1\leq j<m.
\tag{2}
\]

Here \(x^{(p)}\) is the state with \(x\) in slot \(p\) and vacua elsewhere. This is a physical single-excitation space, even though it is the ground of the magnetic \(\gamma^{-j}\)-twisted module. Write

\[
f_j(a)=\operatorname{Tr}_{E_j}o(a),\qquad
\mathsf D(a)=\sum_p a^{(p)},\qquad
\mathsf T_r(a,b)=\sum_p a^{(p)}_{-1}b^{(p+r)}
\quad(r\ne0).
\tag{3}
\]

At positive total weight below \(2\ell\), every \(g\)-invariant state is a diagonal state \(\mathsf D(a)\). At weight \(2\ell\), the only additional states are the two-slot states \(\mathsf T_r(a,b)\), with \(a,b\in V_\ell\). Consequently the complete trace functional through weight \(2\ell\) is specified by

\[
\boxed{
\begin{aligned}
f_j(\mathbf1)&=d_\ell,\\
f_j(\mathsf D(a))&=\operatorname{Tr}_{V_\ell}o(a),\\
f_j(\mathsf T_r(a,b))
&=(-1)^\ell\bigl(\zeta_m^{jr}+\zeta_m^{-jr}\bigr)B(a,b).
\end{aligned}}
\tag{4}
\]

In the second line, \(a\) has positive weight, and only the occupied slot contributes. For the third line, a two-slot zero mode can preserve total energy \(\ell\) only by annihilating the original excitation in one slot and creating the other in the second slot. Since \(L_1V_\ell=0\), the annihilation coefficient is
\(a_{2\ell-1}x=(-1)^\ell B(a,x)\mathbf1\).
The two possible directions have Fourier factors \(\zeta_m^{jr}\) and \(\zeta_m^{-jr}\); the trace of each rank-one seed map is \(B(a,b)\). This proves (4) on the actual space (2), without an integral twisted-module premise.

## Explicit trace-dual state

Choose an arbitrary basis \(e_a\) of \(V_\ell\) and its actual \(B\)-dual \(e^a\). Define the seed Casimir states, including the regular product at the endpoint,

\[
\kappa_s=\sum_a(e_a)_{2\ell-s-1}e^a
\quad(0\leq s\leq2\ell),
\qquad
\mathsf K_r=\sum_{p,a}(e_a)^{(p)}_{-1}(e^a)^{(p+r)}.
\tag{5}
\]

Thus \(\kappa_{2\ell}=\sum_a(e_a)_{-1}e^a\) is retained. The symmetry and basis independence of this seed coevaluation give \(\mathsf K_{-r}=\mathsf K_r\). No orthogonal or perfect integral seed basis is used.

Let \(\mathcal R=\{1,\ldots,(m-1)/2\}\). The explicit states representing (4) under the invariant form on \(U\) are

\[
\boxed{
\begin{aligned}
\rho_{j,0}&=d_\ell\mathbf1,\\
\rho_{j,s}&=\frac{(-1)^{\ell+s}}m\mathsf D(\kappa_s)
&& (0<s<2\ell),\\
\rho_{j,2\ell}&=\frac{(-1)^\ell}{m}
\left(\mathsf D(\kappa_{2\ell})
+\sum_{r\in\mathcal R}(\zeta_m^{jr}+\zeta_m^{-jr})\mathsf K_r\right).
\end{aligned}}
\tag{6}
\]

Precisely,

\[
\boxed{B_U(\rho_{j,s},a)=f_j(a)\qquad(a\in U_s,\ 0\leq s\leq2\ell).}
\tag{7}
\]

To verify the diagonal part, invariance and \(L_1V_\ell=0\) give

\[
B(\kappa_s,a)=(-1)^{\ell+s}\operatorname{Tr}_{V_\ell}o(a).
\tag{8}
\]

Also \(B_W(\mathsf D(a),\mathsf D(b))=mB(a,b)\) in positive weight. The one-slot and two-slot subspaces are orthogonal. In the two-slot subspace,

\[
B_W(\mathsf K_r,\mathsf T_s(a,b))
=\begin{cases}mB(a,b),&s=\pm r,\\0,&s\ne\pm r.
\end{cases}
\tag{9}
\]

Because \(m\) is odd, a nonzero separation is never its own negative. The representative set \(\mathcal R\) therefore supplies (9) without a division by two. Equations (8)–(9) prove (7) on the full low-weight decomposition.

## Crossing into the original top

Retain the original charged primary inputs \(u_i\in H\), \(v^k\in(M_{-1})_h\), with \(B(u_i,v^k)=\delta_{ik}\). For a homogeneous neutral state \(a\) of weight \(s\), invariant-form adjoint and skew symmetry give

\[
\boxed{
B\bigl(a,(u_i)_{2h-s-1}v^k\bigr)
=(-1)^{h+s}B\bigl(v^k,o_H(a)u_i\bigr).}
\tag{10}
\]

Indeed, moving the primary \(u_i\) across the form gives the factor \((-1)^h\) and the product \((u_i)_{s-1}a\). Skew symmetry contributes \((-1)^s a_{s-1}u_i\). Every additional translated term pairs to zero against the primary \(v^k\). No property of \(a\) beyond homogeneity is required.

The first matrices were
\((A_{j,s})_{ki}=(-1)^hf_j((u_i)_{2h-s-1}v^k)\).
Combining (7) and (10) yields the actual crossing identity

\[
\boxed{A_{j,s}=(-1)^s o_H(\rho_{j,s})
\qquad(0\leq s\leq2\ell).}
\tag{11}
\]

The operator on the right is the ordinary \(U\)-action on the original charged top. It is not a new matrix label. For \(\ell=1\), its only undetermined low input is the current Casimir and its two-slot companion at weight two. For \(\ell=2\), its weight-two and weight-four inputs are the full \(V_2\) Casimirs and the two-slot \(V_2\) coevaluation in (6).

This range is exactly sufficient. The ground-kernel reduction gives

\[
A_j(z)=(1+z)^{\beta_j}Q_j(z),\qquad
\beta_j=1-\ell-j/m+\nu_{m-j},
\qquad \deg Q_j\leq d_j=2\ell+\chi_j-1\leq2\ell.
\tag{12}
\]

Define the following actual mixed-weight states in \(U_{\leq2\ell}\):

\[
\begin{aligned}
\widetilde Q_{j,r}
&=\sum_{s=0}^{r}\binom{-\beta_j}{r-s}(-1)^s\rho_{j,s}
&& (0\leq r\leq d_j),\\
\mathfrak b_{j,k}
&=\sum_{r=0}^{d_j}
\binom{\beta_j+k}{2k+1-r}\widetilde Q_{j,r}.
\end{aligned}
\tag{13}
\]

Zero mode on a mixed-weight state means the sum of the zero modes of its homogeneous components. The negative lower binomial index is interpreted as zero. Then the exact matrix identities are

\[
\boxed{Q_{j,r}=o_H(\widetilde Q_{j,r}),\qquad
b_{j,k}=o_H(\mathfrak b_{j,k}).}
\tag{14}
\]

Thus every coefficient of the surviving \(b_j(w)\) is an ordinary action of an explicit state of weight at most four. The vacuum state \(\rho_{j,0}\) remains in (13). The vanishing of the first \(\ell\) matrices \(b_{j,k}\) is the previously proved operator relation; no vacuum component of its state representative has been silently discarded.

## Finite original-model bound

Work over a DVR \(\mathcal O\) above two or three containing the retained roots of unity. Let \(M\subset A\) be the original full magnetic vertex model, stable under charge and reflection, with integral normalized form. Put \(L_H=M\cap H\), and use a basis of this original top lattice for the matrices. Suppose the **explicit finite state scalar** \(c_{\mathrm{low}}\) satisfies

\[
\boxed{c_{\mathrm{low}}\rho_{j,s}\in M\cap U
\qquad(1\leq j<m,\ 0\leq s\leq d_j).}
\tag{15}
\]

Then ordinary mode stability of \(M\), together with (11), gives integral endomorphisms \(c_{\mathrm{low}}A_{j,s}\) of \(L_H\). Since \(\beta_j\in\mathbb Z_2\cap\mathbb Z_3\), all binomial coefficients in (13) are integral at the relevant prime. Consequently

\[
\boxed{c_{\mathrm{low}}b_{j,k}\in\operatorname{End}_{\mathcal O}(L_H)
\qquad(k\geq0).}
\tag{16}
\]

This conclusion uses no integral structure on the first twisted ground \(E_j\). Its premise is instead membership of the stated finite ordinary low-weight states in the original magnetic model.

The cost of (15) is not free. With a seed lattice on \(V_\ell\), (5) contains one actual seed inverse Gram. Its one-handle clearing scalar clears all \(\kappa_s\) and \(\mathsf K_r\) in the physical tensor order. Passing from that physical low-weight order to \(M\cap U\) can have a further finite comparison cost. Both must be included in \(c_{\mathrm{low}}\), unless (15) has been proved directly at a sharper scalar. The factors \(1/m\) and the cyclotomic sums in (6) introduce no cost at two or three. No comparison between this scalar and the original charged-top conductor is automatic.

## Surviving diagonal moment

Keep the original reflected Gram matrix \(G\), the actual second kernel \(\mathcal B_Q(w)\), and its covariant matrix

\[
\mathcal D_Q(w)=G\mathcal B_Q(w).
\tag{17}
\]

The complete ground Ward contraction is now the actual low-state insertion

\[
\boxed{
L_{Q,j}(0)
=\sum_{k=\ell}^{\,2h-1-\lceil h/2\rceil}
\operatorname{Tr}_H\left(
o_H(\mathfrak b_{j,k})G^{-1}
\mathcal D_{Q,\,2h-1-k}\right).}
\tag{18}
\]

The coefficient range retains every needed regular product: the second-factor covariant matrices in (18) use the ordinary kernel through degree \(4h-2-2\ell\). The coordinate conversion itself is integral, as in the pairing-transpose note.

The self-adjointness already proved for \(b_j\) implies that \(b_j(w)G^{-1}\) is an ordinary symmetric matrix. Hence the exact diagonal decomposition becomes

\[
\boxed{
\operatorname{Tr}(b_jG^{-1}\mathcal D_Q)
=\sum_a(b_jG^{-1})_{aa}(\mathcal D_Q)_{aa}
+2\sum_{a<b}(b_jG^{-1})_{ab}(\mathcal D_Q)_{ab}.}
\tag{19}
\]

In this expression one original charged-top inverse Gram remains; the other has been exchanged by the actual crossing (11) for the explicit seed Casimir source in (6).

Let \(c_HG^{-1}\) be integral and let \(c_R\) clear exactly the finite actual covariant reflection-ground coefficients required in (18). With (15), equations (18)–(19) give the finite bound

\[
\boxed{c_{\mathrm{low}}c_Hc_R L_{Q,j}(0)\in\mathcal O,}
\tag{20}
\]

and, at two, the precise retained residue

\[
\boxed{
c_{\mathrm{low}}c_Hc_R L_{Q,j}(0)
\equiv[w^{2h-1}]\sum_a
\bigl((c_{\mathrm{low}}b_j(w))(c_HG^{-1})\bigr)_{aa}
\bigl(c_R\mathcal D_Q(w)\bigr)_{aa}
\pmod{2\mathcal O}.}
\tag{21}
\]

This is a conductor trade with explicit source data, not a claim that the product scalar improves the original joint conductor. A sharper original scalar may be used when it clears the displayed actual terms. Neither the low-state formula nor symmetry makes the right side of (21) vanish.

The resulting coefficient still enters only the transformed cusp through

\[
[q^{\ell+\rho_R-N}](x_{1,0}|_{4h-1}S)
=\frac1m\sum_{j=1}^{m-1}\zeta_m^jL_{Q,j}(0).
\tag{22}
\]

The original coefficient is \([q^0]x_{1,0}=b_{N-1}\). Its complete [fractional moment](charged-inserted-fractional-moment.md), including neutral vacuum subtraction and all source and coordinate costs, remains necessary. The present derivation supplies an actual finite low-state source and a corresponding original-model condition for the surviving first matrix factor; it does not remove the remaining diagonal reflection moment or prove the required divisibility.
