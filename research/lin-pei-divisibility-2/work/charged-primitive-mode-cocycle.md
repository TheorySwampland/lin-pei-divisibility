# Charged primitive mode cocycle

Author derivation, 2026-10-27, batch 43. The [entry](../ENTRY.md) and current next step were read in full. The primitive anti-necklace quotient is an actual module map for reflection-invariant neutral modes modulo \(2R\). Its failure over \(R\) is twice an explicit cocycle. Moving an actual mode through a complete marked return therefore has a specified secondary trace.

The VOA commutator identifies the full state-product correction, including charged source states above the top. The cocycle also matches the actual Borcherds commutator of the selected physical square. An explicit conformal-vector necklace separately proves that the integral exterior norm preimage need not commute with translation. These results do not establish evenness of the complete first-residue trace.

## Actual primitive module

Use the canonical lattice and maps from [the relative norm return](charged-relative-norm-return.md):

\[
U_R=(S^{\otimes m})^{C_m},\qquad
A_a=(1-r)(U_R)_a,\qquad
\rho_a=2\alpha_a-\beta_a.
\tag{1}
\]

For a chiral pair, \(a_O=u_O-u_{rO}\), \(b_O=u_{rO}\), the maps \(\alpha_a,\beta_a\) select the respective coordinates, identifying the latter with \(a_O\); both kill reflection-fixed necklace vectors. With the inclusion \(\iota_a\), retain

\[
\iota_a\rho_a=1-r,\quad
\rho_a\iota_a=2,\quad
\alpha_a\iota_a=1,\quad
\beta_a\iota_a=0,\quad
r\iota_a=-\iota_a.
\tag{2}
\]

Let \(D:(U_R)_a\to(U_R)_b\) be an actual integral mode commuting with reflection. It preserves \(A\), so \(D\iota_a=\iota_bD_A\) for an integral map \(D_A:A_a\to A_b\). Examples include translation, supplied divided translations, and every mode of a reflection-invariant integral neutral state. Define

\[
\boxed{H_D=\alpha_bD-D_A\alpha_a:(U_R)_a\longrightarrow A_b.}
\tag{3}
\]

Since \((1-r)D=D(1-r)\), injectivity of \(\iota_b\) gives \(\rho_bD=D_A\rho_a\). Therefore

\[
\boxed{\beta_bD-D_A\beta_a=2H_D.}
\tag{4}
\]

No state or projector is divided by two. In particular,

\[
\frac{(U_R)_a}{A_a+F_a+2(U_R)_a}
\xrightarrow[\ \bar\beta_a\ ]{\ \cong\ } A_a/2A_a
\tag{5}
\]

is a module for the reflection-fixed vertex algebra, where \(F_a\) is the span of fixed necklace basis vectors. Formula (4) gives covariance over \(R/2R\), including ramified layers; \(F=\bigoplus F_a\) need not itself be a vertex module over \(R\).

For composable reflection-equivariant actual maps, the error is a cocycle:

\[
\boxed{H_{ED}=H_E D+E_AH_D.}
\tag{6}
\]

There is a companion identity for an integral reflection-odd operator. Its image on \(A_a\) is reflection fixed, so

\[
\boxed{rZr=-Z\quad\Longrightarrow\quad
\beta_aZ\iota_a=2\alpha_aZ\iota_a.}
\tag{7}
\]

The right side is a specified half-return. Its own trace is not thereby even.

## Complete marked mode cycle

Let \(L:U_b\to U_a\) be an actual retained return, without a reflection-equivariance assumption. Rectangular cyclicity and (4) give

\[
\boxed{
\begin{aligned}
&\operatorname{Tr}_{A_b}(\beta_bDL\iota_b)
-\operatorname{Tr}_{A_a}(\beta_aLD\iota_a)\\
&\hspace{18mm}=2\operatorname{Tr}_{A_b}(H_DL\iota_b).
\end{aligned}}
\tag{8}
\]

Indeed, the first trace equals
\(\operatorname{Tr}_{A_b}(D_A\beta_aL\iota_b)+2\operatorname{Tr}_{A_b}(H_DL\iota_b)\),
and its first summand is the second trace on the left. Both physical grades are required. Thus an actual mode-chain witness for a complete source supplies a first-residue cancellation and this secondary return. It is not asserted that the complete Lin–Pei source already has such a witness.

## Full Borcherds correction

Let \(v\in U_d\), \(d\ge1\), be homogeneous and reflection invariant, and put \(D_a=o(v)|_{U_a}\), \(D_H=o(v)|_{P^+_h}\). Define the actual opposite-top matrix by

\[
o(v)v^j=\sum_l(D_H^\vee)_{jl}v^l.
\tag{9}
\]

For primary \(v\), invariant adjointness gives \(D_H^\vee=(-1)^dD_H\). For nonprimary \(v\), retain its full contragredient action, rather than this primary sign.

For the complete original word

\[
\mathcal T_{a,i}(B)=\sum_{j,k}B_{kj}(v^j)_p(u_k)_q,
\qquad p=N-a+i-1,\quad q=a-i-1,
\tag{10}
\]

define

\[
\boxed{
\begin{aligned}
\mathcal F^v_{a,i}(B)
=\sum_{j,k}B_{kj}\sum_{\ell=0}^{d-2}\binom{d-1}{\ell}
\bigl[&(v_\ell v^j)_{p+d-1-\ell}(u_k)_q\\
&+(v^j)_p(v_\ell u_k)_{q+d-1-\ell}\bigr].
\end{aligned}}
\tag{11}
\]

An empty sum is zero. The actual VOA commutator gives

\[
\boxed{
[D_a,\mathcal T_{a,i}(B)]
=\mathcal T_{a,i}(D_HB+BD_H^\vee)
+\mathcal F^v_{a,i}(B).}
\tag{12}
\]

Apply \([v_{d-1},x_s]=\sum_{\ell\ge0}\binom{d-1}{\ell}(v_\ell x)_{s+d-1-\ell}\) to each charged field. The term \(\ell=d-1\) is its top action; terms \(\ell\ge d\) vanish because their charged source weight is below \(h\). The remaining sources have actual weight \(h+d-\ell-1>h\). Every one occurs in (11), with no internal top projector.

The conformal vector gives a universal check on the necessity of this correction. For \(v=\omega_U\), the top term is \(N\mathcal T_{a,i}(B)\), while the \(\ell=0\) term is \(-(p+q+2)\mathcal T_{a,i}(B)=-N\mathcal T_{a,i}(B)\), by \((Tx)_s=-s x_{s-1}\). Their exact cancellation gives the required \([L_0,\mathcal T_{a,i}(B)]=0\) for every original index. Removing the raised charged source would already break this actual stress identity.

Combining this state-product relation with (4) proves

\[
\boxed{
\begin{aligned}
[D_{A_a},\mathsf C_{a,i}(B)]
={}&\mathsf C_{a,i}(D_HB+BD_H^\vee)\\
&+\beta_a\mathcal F^v_{a,i}(B)\iota_a
-2H_{D_a}\mathcal T_{a,i}(B)\iota_a.
\end{aligned}}
\tag{13}
\]

Here \(\mathsf C_{a,i}(B)=\beta_a\mathcal T_{a,i}(B)\iota_a\) remains the actual quotient return.

To retain all indices, for any family \(G\) write

\[
\operatorname{Rel}_a(G)
=\mathbf1_{a\le N}\sum_{i=0}^{N}
G_{a,i}(\mathcal R_{N-a,N-i})
-G_{a,0}(\mathcal R_{2N-a,0}).
\tag{14}
\]

Define \(\mathsf C^{v,\mathrm{top}},\mathsf F^{v,\mathrm{rel}},\mathsf H^{v,\mathrm{rel}}\) by applying (14) to the three terms on the right of (13), before the coefficient \(-2\) in the last term. Then

\[
\boxed{
[D_{A_*},\mathsf C^{\mathrm{rel}}]
=\mathsf C^{v,\mathrm{top}}+\mathsf F^{v,\mathrm{rel}}
-2\mathsf H^{v,\mathrm{rel}},
\qquad
\operatorname{Tr}(\mathsf C^{v,\mathrm{top}}+\mathsf F^{v,\mathrm{rel}})
=2\operatorname{Tr}\mathsf H^{v,\mathrm{rel}}.}
\tag{15}
\]

Both coefficient extractions and every positive-level partner remain. Identifying the left trace with a proposed first-residue source still requires an actual state-product identification.

For a diagonal current, \(d=1\), the correction (11) is empty and \(D_H^\vee=-D_H\). Actual current covariance of the coevaluation and reflection gives \([D_H,\mathcal R_{b,j}]=0\) at every index. This also follows by taking the neutral trace of the current commutator of each two-mode word. Hence

\[
[D_{A_*},\mathsf C^{\mathrm{rel}}]=-2\mathsf H^{v,\mathrm{rel}}.
\tag{16}
\]

The selected physical operator commutes with the same current action, so the complete \(\mathsf M_c\) is current equivariant modulo \(2R\) under its literal map premise. This extra structure supplies no general trace-parity theorem and is vacuous when there are no currents.

## Matching the physical commutator

The [marked Borcherds return](charged-marked-borcherds-return.md) identifies the actual neutral selected block as

\[
T_0=rA,\qquad A=o(\Phi)|_{U_h},\qquad A^r=rAr,
\qquad
J=[A^r,A]=T_0^2-rT_0^2r=o(\mathcal J_\Phi)|_{U_h}.
\tag{17}
\]

All homogeneous positive components of \(\Phi\) are retained. The full Borcherds bracket \(\mathcal J_\Phi=\{r\Phi,\Phi\}\) can have a divided-translation Ward term in its state antisymmetry; the marked record retains it. Its exact zero-mode action satisfies \(rJr=-J\).

Put

\[
D_+=A+A^r,\qquad D_-=A^r-A,\qquad
H_+=\alpha_hD_+-(D_+)_{A_h}\alpha_h.
\tag{18}
\]

The first operator commutes with reflection, the second is reflection odd, and \([D_+,D_-]=-2J\). The actual secondary match is

\[
\boxed{
H_+D_-\iota_h
=-2\alpha_hJ\iota_h
-[(D_+)_{A_h},\alpha_hD_-\iota_h].}
\tag{19}
\]

Compute \(\beta_h[D_+,D_-]\iota_h\) in two ways. Equation (7) gives \(-4\alpha_hJ\iota_h\). Transporting \(D_+\) instead gives
\(2[(D_+)_{A_h},\alpha_hD_-\iota_h]+2H_+D_-\iota_h\).
Cancel this equality over the characteristic-zero field. Every term in (19) was already defined integrally at the common selected quadratic normalization; no half-state is introduced. In particular,

\[
\boxed{\operatorname{Tr}_{A_h}(H_+D_-\iota_h)
=-2\operatorname{Tr}_{A_h}(\alpha_hJ\iota_h).}
\tag{20}
\]

This matches the cocycle to the marked Borcherds correction, including its secondary return. The established identities
\(\beta_hT_0^2\iota_h=\alpha_hJ\iota_h\) and
\(\beta_hJ\iota_h=2\alpha_hJ\iota_h\)
do not make \(\operatorname{Tr}(\alpha_hJ\iota_h)\) even. The opposite-top path and higher-grade partners remain necessary for the complete first residue.

## Exterior mode boundary

On the full exterior carrier retain the actual operators from [the exterior norm return](charged-exterior-norm-return.md):

\[
R_2=\wedge^2r,\qquad
\mathfrak d(r)=\mathcal B_r+R_2\mathcal B_rR_2,\qquad
[\mathcal B_r,\iota_H]=0.
\tag{21}
\]

For an actual reflection-equivariant neutral mode \(D\), set \(\widehat D=\mathfrak d(1_H\otimes D)\). Taking its commutator with (21) gives

\[
\boxed{\mathcal H_D=[\mathcal B_r,\widehat D],
\qquad R_2\mathcal H_DR_2=-\mathcal H_D.}
\tag{22}
\]

Here \(\widehat D\) commutes with \(\mathfrak d(r),R_2,\iota_H\). Let \(X\) be a retained actual reverse path and \(Y=[\widehat D,X]\), with the full finite graded traces defined. Rectangular cyclicity, retaining both shifted grades, proves

\[
\begin{aligned}
\Psi_Y
&=\operatorname{Tr}(\mathcal B_r\iota_HY)
=\operatorname{Tr}(\mathcal H_D\iota_HX),\\
\mathcal O_Y
&=\operatorname{Tr}(\mathcal B_r\iota_H(R_2YR_2-Y))
=-2\operatorname{Tr}(\mathcal H_D\iota_HX).
\end{aligned}
\tag{23}
\]

Thus

\[
\boxed{\mathcal O_Y+2\Psi_Y=0.}
\tag{24}
\]

This is a genuine mode-boundary cancellation inside the full exterior correction. It can be applied before either original coefficient extraction, on a finite carrier containing every grade visited by the actual paths. No boundary term is removed by truncating a mode at the edge of that carrier. It does not assert that \(\wedge^2K\), or the complete selected source, has been realized as such a boundary. Dropping \(\Psi_Y\) while transporting a circle or Ward relation would lose (24).

## Actual translation obstruction

The commutator in (22) need not vanish. Choose primitive homogeneous seed lattice vectors \(x,y,z\) on the nonzero lines \(K\omega,KT\omega,KT^2\omega\). Each extends to a basis of its weight space without changing the lattice. Translation stability gives

\[
Tx=\lambda y,\qquad Ty=\mu z,\qquad
0\ne\lambda,\mu\in R.
\tag{25}
\]

The Virasoro relations and positive central charge ensure nonvanishing. The coefficients are not assumed to be units.

For a nonzero distance \(d\) modulo the allowed prime \(m>3\), form the actual orbit sums

\[
\begin{aligned}
P&=\sum_jx_jx_{j+d},\\
A&=\sum_jy_jx_{j+d},\qquad B=rA=\sum_jx_jy_{j+d},\\
C&=\sum_jy_jy_{j+d},\\
E_A&=\sum_jz_jx_{j+d},\qquad E_B=rE_A.
\end{aligned}
\tag{26}
\]

The necklaces \(P,C\) are reflection fixed; the other two pairs are exchanged. Their actual state products give

\[
TP=\lambda(A+B),\qquad
TA=\mu E_A+\lambda C,\qquad
TB=\mu E_B+\lambda C.
\tag{27}
\]

The first equality already gives \(H_T(P)=\lambda a_{\{A,B\}}\) and \(\beta TP=2\lambda a_{\{A,B\}}\), displaying the nonzero secondary cocycle.

Assume \(H\ne0\), choose a primitive top label \(u\), and abbreviate
\(\zeta_X=(u\otimes\mathbf1)\wedge(u\otimes X)\).
Choose the pair orientation so that the norm construction's projection \(e\) selects \(A\). Its actual formula
\(\mathcal B_r=\mathfrak d(re)+\mathfrak d(f)\mathfrak d(e)+\wedge^2f\)
gives

\[
\mathcal B_r\zeta_A=\zeta_A+\zeta_B,\qquad
\mathcal B_r\zeta_B=0,\qquad
\mathcal B_r\zeta_C=\zeta_C.
\tag{28}
\]

Let \(\operatorname{pr}_C\) select this displayed exterior basis vector. Whatever orientation is chosen for \(E_A,E_B\),

\[
\boxed{
\operatorname{pr}_C[\mathcal B_r,\mathfrak d(T)]\zeta_A
=-\lambda\zeta_C\ne0.}
\tag{29}
\]

The first ordering has fixed component \(\lambda\zeta_C\), while translating \(\zeta_A+\zeta_B\) gives \(2\lambda\zeta_C\). If the initial orientation selects \(B\), use \(\zeta_B\) instead. All these weights are at most six, strictly inside the original neutral range whenever the charged top is nonzero.

This is an actual conformal-vector obstruction to treating the norm preimage as a translation chain map. It is not a universal nonzero residue modulo two: the exact coefficient is \(\lambda\), with its actual lattice valuation. It also does not obstruct a complete witness retaining (23).

## Relative circle interface

The complete relative family in [the higher-circle return](permutation-higher-circle-return.md) has single-slot returned states \(S(w)\), which are fixed by the physical reflection. Their actual modes therefore satisfy (4), and a complete marked return can use (8) with its secondary cocycle. The original reflection-odd source remains in the paired endpoint-circle remainder; it cannot be replaced by the reflection-invariant returned state alone.

This is a transport rule after the actual relative state identity is supplied. It does not identify the complete magnetic source of \(\mathsf M_c\) with that Fourier-circle family, or authorize dropping its endpoint remainder.

## Conductor and remaining source

The maps \(\alpha,\beta,H_D\) are integral on the specified canonical necklace lattice when \(D\) is integral there. If the literal selected premise makes \(c^2\mathcal T_{a,i}(\mathcal R_{b,j})\) integral, the complete commutator and cocycle in (13)–(15) can be evaluated at that same scalar, without a neutral Gram denominator. Individual raised-source summands in (11) still need actual map control if estimated separately. A full magnetic state order is not inferred from the integral combined expression.

Likewise, \(cT_0\) integral controls every term of (19) at \(c^2\); no integral state model for the entire \(\Phi\) is inferred. The complete target remains

\[
\mathsf M_c=(cT_{\mathrm{sel}})^2\oplus
\bigl(-(-1)^h c^2\mathsf C^{\mathrm{rel}}\bigr),\qquad
\mathsf S_c=c^2\Omega+e_2(cT_{\mathrm{sel}})
+(-1)^h\operatorname{Tr}(c^2\mathsf A^{\mathrm{rel}}).
\tag{30}
\]

The new actual constraints are the full Borcherds covariance (15), the marked-loop transport (8), and the physical secondary match (19). A genuine exterior mode boundary satisfies (24), while (29) shows why its individual norm term cannot be discarded. No identity here identifies all of \(\mathsf M_c\) with such boundaries. The opposite-top path, positive partners, \(\Omega\), \(e_2\), and stress-square return remain. The original Gram-normalized tensor has not been divided. The universal Lin–Pei assertion remains unresolved.
