# The complete reflected period map

The same-\(\alpha\) period has an explicit source, but its finite physical endpoint is not the identity coevaluation. The new calculation below carries actual inserted mode words through the symmetric opposite-OPE map. It separates their conformal coefficient from a primary weight-two remainder and keeps the coefficient powers that shift the original trace grade. A coefficient-weighted endpoint can retain that remainder even though the unweighted critical trace kills it.

The [entry](../ENTRY.md) was reread in full. This is an author derivation awaiting review. The strict dihedral source identity, original reflection and finite pushout in [adjoint-witness-cubic-period.md](adjoint-witness-cubic-period.md), the actual coefficient and physical module maps in [reflected-selected-coefficient.md](reflected-selected-coefficient.md), and the literal \(\omega\)-circle-current relation in [ternary-marked-current-relation.md](ternary-marked-current-relation.md) are inputs. The companion [cap-relocation calculation](cap-relocation-period-map.md) computes the actual current boundary used below. No change of seed, witness clearing, absolute vacuum, original Gram pairing, \(1/27\), Hasse quotient, node or Tor carrier is made.

## The endpoint map with its primary state

Work over the original DVR \(R\) at three, with fraction field \(K\). Write \(P_r=S_r\), \(Q_r=S_r^\#\), \(D=\operatorname{rank}P_n\), and retain the original invariant bilinear form \(B\). We study the unresolved branch \(3\nmid nD\). Thus \(n,D\) are units and the accepted critical trace state gives
\[
e=\frac{\omega}{12}=\frac{\tau_n}{D}\in Q_2
\]
on the original seed.

Let
\[
M_r^+=(P_r\otimes Q_r)+(Q_r\otimes P_r),
\qquad
b_r(w)=B_{\mathrm{cap}}(w).
\]
The actual symmetric opposite-OPE map is
\[
\Phi_r^+=\Phi_{r,2}+\frac12T\Phi_{r,1}:M_r^+\longrightarrow Q_2.
\]
It takes primal tensors into \(S_2\), has \(L_1\Phi_r^+=0\), and satisfies \(B(\omega,\Phi_r^+(w))=r b_r(w)\). Its dual-labelled fields use the original module unit intertwiner, not outgoing fields of a new dual VOA.

Define the full primary remainder
\[
\boxed{
p_r(w)=\Phi_r^+(w)-\frac{r\,b_r(w)}{n}e.
}
\tag{1}
\]
It satisfies \(L_1p_r=L_2p_r=0\), and higher positive Virasoro modes vanish by weight. Thus it is a weight-two primary state over \(K\). For mixed \(w\), it belongs to \(Q_2\). For primal \(w\), it belongs to \(S_2\): the original critical trace identity makes
\[
\frac{B(\omega,\Phi_r^+(w))}{12n}
=\frac{\operatorname{Tr}_{P_n}o(\Phi_r^+(w))}{nD}
\]
integral. This is the original integral conformal projection, with no assumption that it is a homomorphism for every current.

For an actual retained endpoint word \(T\in\operatorname{End}_R(P_r)\), use the original physical coevaluation
\[
\Omega_r(T)=\sum_i Tf_i\otimes q_i,
\qquad B(q_i,-)=\psi_i.
\]
Whenever its original adjoint is integral on the retained mode-word lattice, physical flip gives \(\operatorname{flip}\Omega_r(T)=\Omega_r(T^\dagger)\). Therefore
\[
\boxed{
\Phi_r^+\Omega_r(T)
=\frac{r\,\operatorname{Tr}_{P_r}T}{n}e
+p_r(\Omega_r(T)),
\qquad
\Phi_r^+\Omega_r(T)
=\Phi_r^+\Omega_r\!\left(\frac{T+T^\dagger}{2}\right).
}
\tag{2}
\]
This is an equality of actual states, including the primary component.

For the bare witness-change mark \(C^\dagger=-C\), both terms in (2) vanish as states:
\[
\Phi_r^+\Omega_r(C)=0.
\tag{3}
\]
Equation (3) computes that particular endpoint. It does not evaluate the full degree-one cap-relocation cycle or its cubic Tate period.

## The inserted skew mark

Let \(C^\dagger=-C\), and let \(T\) be an actual closing mode word. Put \(T^\pm=(T\pm T^\dagger)/2\). The exact symmetric mark is
\[
\boxed{
\frac{CT+(CT)^\dagger}{2}
=\frac12[C,T^+]+\frac12\{C,T^-\},
\qquad
\operatorname{Tr}(CT)=\operatorname{Tr}(CT^-).
}
\tag{4}
\]
The commutator on the right is itself self-adjoint. Its scalar trace is zero, but its state under \(\Phi_r^+\Omega_r\) need not be zero; it is entirely in the primary summand of (1). Dropping that state would replace the full original endpoint by its conformal projection.

For the actual stress-star word
\[
S_u=o(\omega*u)|_{P_r}
=r u_0+\sum_{p=1}^{r}(L_{-p}u_p+u_{-p}L_p),
\qquad S_u^\dagger=-S_u,
\]
the inserted mark is the anticommutator
\[
\boxed{
\Phi_r^+\Omega_r(CS_u)
=\Phi_r^+\Omega_r\!\left(\frac{CS_u+S_uC}{2}\right),
\qquad
b_r(\Omega_r(CS_u))=\operatorname{Tr}_{P_r}(CS_u).
}
\tag{5}
\]
All intermediate \(P_{r-p}\), including \(P_0\), occur in this word. The paired adjoint does not negate this trace: both \(C\) and \(S_u\) are skew.

The original and reflected coefficients must be aligned before (4) applies. Let \(B\) be the original actual mode word, with
\[
C=(B^\dagger-B)/2,\qquad B^+=(B^\dagger+B)/2,
\qquad k_\pm=(k^\Theta\pm k)/2.
\]
Then the actual coefficient-weighted mark is
\[
\widehat C=\frac{k^\Theta B^\dagger-kB}{2}=k_+C+k_-B^+.
\]
Its inserted symmetric state is determined by
\[
\boxed{
\begin{aligned}
\operatorname{Sym}(\widehat C T)
={}&\frac{k_+}{2}\bigl([C,T^+]+\{C,T^-\}\bigr)\\
&+\frac{k_-}{2}\bigl(\{B^+,T^+\}+[B^+,T^-]\bigr),\\
\operatorname{Tr}(\widehat C T)
={}&k_+\operatorname{Tr}(CT^-)
+k_-\operatorname{Tr}(B^+T^+).
\end{aligned}
}
\tag{6}
\]
Coefficient reflection is linear here after its actual pullback to common labels. Semilinear coefficient conjugation is a different arrow. If a reflected frame or physical module has not been aligned, its actual additional rows are retained rather than represented by \(k^\Theta\) alone.

Equation (6) keeps both coefficient-action terms and the primary states of the two commutators. In particular, it does not turn the label-dependent source into a common scalar-marked sum.

## The complete finite coefficient evaluation

Let \(P(q)=\sum_{j\ge0}d_jq^j\) be the raw vacuum-normalized character, and let \(Z(s;q)=\sum_{j\ge0}\operatorname{Tr}_{P_j}o(s)\,q^j\). The cylinder shift is restored before using these series. Consider the actual finite endpoint row, after its original Laurent residues and coefficient truncation,
\[
W(q)=\sum_{\nu\in I}q^\nu\Phi_{r_\nu}^+(w_\nu).
\]
The finite set \(I\) includes only terms with \(j=n-\nu\ge0\); a declared initial Laurent shift is kept. For an ordinary nonnegative coefficient expansion, \(0\le\nu\le n\). Any \(1/27\), inverse-Gram coefficient or original frame factor in \(w_\nu\) remains where it occurred; fractional rows are first evaluated over \(K\), without claiming membership in \(M_{r_\nu}^+\).

The original selected coefficient is exactly
\[
\boxed{
\operatorname{Coeff}_{q^n}Z(W(q);q)
=
\sum_{\nu\in I}
\left[
\frac{r_\nu b_{r_\nu}(w_\nu)}{12n}
(n-\nu)d_{n-\nu}
+
\operatorname{Tr}_{P_{n-\nu}}
o\!\left(p_{r_\nu}(w_\nu)\right)
\right].
}
\tag{7}
\]
This follows by substituting (1) and \(o(\omega)|_{P_j}=jI\). It uses the full original physical state, not a rank replacing its cap.

At \(\nu=0\), the primary term is zero by \(\tau_n=(D/12)\omega\). At a positive coefficient power, its trace is at \(P_{n-\nu}\), and that critical identity does not make it zero. Thus the complete coefficient-dependent map is (7); the bounded conformal map \(K_{12}\) is its first summand. Extending the latter coefficientwise while deleting the second summand would be an additional assertion.

For a literal coefficient matrix \(T_\nu\), the primary term can itself be recorded without hiding a state. Put \(\tau_j\in Q_2\) for the original weight-two trace state at grade \(j\), so \(B(\tau_j,a)=\operatorname{Tr}_{P_j}o(a)\). Then
\[
\boxed{
\operatorname{Tr}_{P_j}o\!\left(p_r(\Omega_r(T_\nu))\right)
=
B\!\left(\tau_j,\Phi_r^+\Omega_r(T_\nu)\right)
-\frac{rj\,d_j}{12n}\operatorname{Tr}_{P_r}T_\nu.
}
\tag{8}
\]
All original lower-grade trace states and their Gram conductors occur explicitly. No formula making \(\tau_j\) conformal for \(j<n\) is assumed.

Reduction of (7) modulo \(R\) is the actual relative endpoint observation. A three-Bockstein is taken only after the assembled row is known to lie in \((K/R)[3]\); isolated fractional or primary terms need not have that order.

## The source still to be assembled

The literal same-\(\alpha\) source remains
\[
z=\frac{\Theta_1H-H}{2},\qquad dz=0,\qquad
\gamma_z=(z^{\otimes3})_{(2,3)}.
\]
Its supplied integral identity is
\[
P_H^- -\gamma_z=DS_z,
\qquad
P_H^-=\frac{P_H-\mathcal RP_H}{2},
\qquad
S_z=b_z-\frac12Q(H,2z).
\tag{9}
\]
The primitive \(P_H\) retains \(DP_H=\alpha^3\omega^{\otimes3}\), all mixed witness terms and the literal higher-circle correction \(\Xi_\alpha\). No clearing is cancelled.

Equations (1)–(8) compute the actual finite endpoint component of the original observation in (9), once the original current residues have supplied \(w_\nu\). They do not create an unproved full current-to-endpoint chain map. The following continuation records those residues and the remaining actual boundary terms.


## A complete polar current operator

The \(\kappa\)-cancellation leaves an explicit finite odd operator. For the original identity-disc coefficient \(k(t,q)\), set
\[
\Gamma_m(q)=\operatorname{Coeff}_{t^{1-m}}
\bigl((1+t)X(t,q)k(t,q)\bigr).
\]
If \(k\) has pole order at most \(P\), the literal collision is
\[
\mathcal R_{kX}(\omega,u)=\sum_{m=0}^{P+3}\Gamma_mL_{-m}u.
\tag{10}
\]
The original \(k=\Delta_3X\) has \(P=6\), so \(m\le9\). The two other \(\mu_3\) discs, with their \(1/27\) coefficients, remain separate actual rows.

On \(P_r\), put \(A_p=L_{-p}u_p\), \(B_p=u_{-p}L_p\),
\[
a_{mp}=\binom{p-2}{m-2},\qquad
b_{mp}=\binom{p+m-1}{m-2},\qquad
\epsilon_m=(-1)^{m-2}.
\]
The supplied complete descendant mode formula, together with \(A_p^\dagger=-B_p\), gives
\[
\boxed{
\begin{aligned}
o(L_{-m}u)^-
={}&\epsilon_m(1+(m-1)r)u_0
+\frac12\sum_{p=1}^r(a_{mp}+\epsilon_m b_{mp})(A_p+B_p),\\
o(L_{-m}u)^+
={}&\frac12\sum_{p=1}^r(a_{mp}-\epsilon_m b_{mp})(A_p-B_p)
\qquad(m\ge2).
\end{aligned}
}
\tag{11}
\]
These are identities of original finite mode words. The generalized binomial coefficients at an integer \(p\) are integral; two is a unit at three.

Thus the full odd closing operator is
\[
\boxed{
\begin{aligned}
T^-_{k,r}(u)
={}&F_k(r)u_0+\sum_{p=1}^rG_k(p)(A_p+B_p),\\
F_k(r)
={}&\Gamma_0-\Gamma_1+
\sum_{m=2}^{P+3}\Gamma_m\epsilon_m(1+(m-1)r),\\
G_k(p)
={}&\frac12\sum_{m=2}^{P+3}
\Gamma_m(a_{mp}+\epsilon_m b_{mp}).
\end{aligned}
}
\tag{12}
\]
For the actual skew change mark \(C\),
\[
\operatorname{Tr}_{P_r}
C\,o(\mathcal R_{kX}(\omega,u))
=\operatorname{Tr}_{P_r}(CT^-_{k,r}(u)).
\tag{13}
\]
The coefficient-even branch in (6) still pairs with the even operator of (11). All \(\Gamma_m\) retain their \(q\)-powers and denominators. These mode identities do not delete the Hasse chains comparing their state representatives.

## The cap-relocation boundary and its cubic period

Let \(C^\dagger=-C\), \(v_i=Cf_i\). The original creator and reflected annihilator give the actual closed chain
\[
\mathcal A_r(C)=h_r(C)+R_1h_r(C).
\]
For a homogeneous primal state \(b\in S_h\), let \(B=o(b)\). The [complete two-current calculation](cap-relocation-period-map.md#the-actual-two-current-boundary) gives
\[
\boxed{
d\mathsf K_r(B,C)
=h_r([B,C])-\mathsf J_r(B,C)+\mathsf E_r(B,C),
}
\tag{14}
\]
where
\[
\begin{aligned}
\mathsf J_r(B,C)&=\sum_i\mathsf J(B;\psi_i;v_i),\\
\mathsf E_r(B,C)&=\sum_i\sum_{a=0}^{h-2}\binom{h-1}{a}
\mathsf J((b_av_i)_{h-a-2};\psi_i;\mathbf1).
\end{aligned}
\tag{15}
\]
The separate vacuum coefficient is \(\operatorname{Tr}C=0\). Every term in \(\mathsf E_r\) has zero endpoint boundary because its nonnegative mode annihilates the vacuum and the corresponding vacuum functional. Its one-chain is retained.

For \(B=u_0\), (15) is empty, and the actual reflection gives
\[
\boxed{
\mathcal A_r([u_0,C])
=d\bigl(\mathsf K_r(u_0,C)+R_2\mathsf K_r(u_0,C)\bigr).
}
\tag{16}
\]
This is an actual cancellation at the fixed normalization; it does not express every witness mark as a current commutator.

For \(S_u=o(L_{-2}u)-u_0\), put \(b=L_{-2}u\). The remaining cycle is
\[
\mathsf E_r(S_u,C)
=\sum_i\left[
\mathsf J((b_0v_i)_1;\psi_i;\mathbf1)
+2\mathsf J((b_1v_i)_0;\psi_i;\mathbf1)
\right].
\tag{17}
\]
Retain the actual first-Hasse witness for \(o(Tu)+o(u)=0\). With that witness, (14) and its reflection supply a two-chain \(\mathsf B_r\) with
\[
\boxed{
d\mathsf B_r=\mathcal U_r+\mathcal V_r,\qquad
\mathcal U_r=\mathcal A_r([S_u,C]),\qquad
\mathcal V_r=(1+R_1)\mathsf E_r(S_u,C).
}
\tag{18}
\]
Both right-hand chains are closed.

This also gives an explicit cubic-period identity. Put \(Z=\mathcal U_r+\mathcal V_r=d\mathsf B_r\). The original signed cube-of-boundary chain
\[
\mathcal H(\mathsf B_r,Z)
=(\mathsf B_rZZ)_{(2,4)}
+(\mathsf B_r\mathsf B_rZ)_{(3,5)}
+(\mathsf B_r^{\otimes3})_{(4,6)}
\]
has differential \(Z^{\otimes3}_{(2,3)}\). The mixed orbit sum is an actual norm with its integral neighboring-column primitive. Hence
\[
\boxed{
\gamma_{\mathcal U_r}+\gamma_{\mathcal V_r}
=
D\left(
\mathcal H(\mathsf B_r,Z)
+(\mathcal U_r\mathcal U_r\mathcal V_r+
\mathcal U_r\mathcal V_r\mathcal V_r)_{(1,3)}
\right).
}
\tag{19}
\]
There is no division by three or change of \(\alpha\). The star commutator cap-relocation period reduces to a specified annihilating-mode period, rather than vanishing merely because its vacuum action is zero. Applying an original coefficient operation \(M\) also applies \([D,M]\) to the displayed primitive, retaining all point/sheet, Hasse, polar, Čech and node faces.

## The coefficient endpoint of that period

For \(k(z)=\sum_jk_jz^j\), multiplication of (17) has outgoing mode
\[
A_{i,j}=(b_0v_i)_{j+1}+2(b_1v_i)_j.
\]
Its complete endpoint is
\[
\begin{aligned}
d\mathsf E_{r,k}
={}&\sum_{j\le-2}k_j\sum_i
\psi_i\otimes T^{[-j-2]}b_0v_i
+2\sum_{j\le-1}k_j\sum_i
\psi_i\otimes T^{[-j-1]}b_1v_i\\
&-\sum_{j\ge1}k_j\sum_i
(\psi_i\circ A_{i,j})\otimes\mathbf1.
\end{aligned}
\tag{20}
\]
The \(j=0\) row is zero at both ends. The original finite coefficient window is enlarged by its actual pole/creation bound before closure.

Let \(W_j\) be the original remaining mode word of degree \(j\) that closes this endpoint. Define
\[
\boxed{
\begin{aligned}
D_j(W)
={}&\mathbf1_{j\le-2}W_jT^{[-j-2]}b_0
+2\mathbf1_{j\le-1}W_jT^{[-j-1]}b_1,
&&j<0,\\
D_0(W)={}&0,\\
D_j(W)y
={}&-(b_0y)_{j+1}W_j\mathbf1
-2(b_1y)_jW_j\mathbf1,
&&j>0.
\end{aligned}
}
\tag{21}
\]
The positive-\(j\) line is a finite original mode-word operator by full skew-symmetry; the companion note records its divided-translation expansion. The actual state-valued endpoint is
\[
\boxed{
\mathcal W_{r,k,W}
=\sum_jk_j\Omega_r(D_j(W)C),
\qquad
B_{\mathrm{cap}}\mathcal W_{r,k,W}
=\sum_jk_j\operatorname{Tr}_{P_r}(CD_j(W)).
}
\tag{22}
\]
The order \(D_j(W)C\) in the coevaluation is kept. Cyclicity is used only in the scalar trace.

If \(k_j=\sum_\nu k_{\nu j}q^\nu\), combining (22) with (7) gives the explicit selected endpoint row
\[
\boxed{
\sum_{\nu,j}k_{\nu j}
\left[
\frac{r(n-\nu)d_{n-\nu}}{12n}\operatorname{Tr}_{P_r}(CD_j(W))
+
\operatorname{Tr}_{P_{n-\nu}}
o\!\left(p_r(\Omega_r(D_j(W)C))\right)
\right].
}
\tag{23}
\]
Any \(q\)-degree of \(W_j\) contributes to the same total \(\nu\). A reflected row retains its actual \(k^\Theta\), inverse-transpose cap and Hasse frame. A pure scalar or degree-zero energy closure has only \(j=0\), so this particular row vanishes. Nonzero actual closing modes use (21)–(23).

There is a finite higher-pole version for every term of (15). The outgoing mode at shift \(j\) is
\[
\sum_{a=0}^{h-2}\binom{h-1}{a}
(b_av_i)_{h-a-2+j}.
\]
Its creation side, when \(j\le a-h+1\), closes to
\(\binom{h-1}{a}W_jT^{[a-h+1-j]}b_a\). Its positive-\(j\) side is the negative action of the same mode on \(W_j\mathbf1\). Thus all higher-circle/Hasse rows of (10) have the same explicit finite endpoint rule, with their original coefficients.


## The actual transported witness period

The full circle change cycle can be sent to a literal sphere cycle before making any conformal projection. Expand the finite homogeneous Hasse components of
\[
z=\sum_\lambda c_\lambda[u_\lambda,v_\lambda],
\qquad d_\circ z=0.
\]
These are exactly the labels in
\[
z=-\frac12\sum_i\bigl([a_i,b_i]+[\theta a_i,\theta b_i]\bigr),
\]
not a new witness. Fix \(m\), write \(U_{\lambda,s},V_{\lambda,s}\) for their original energy modes, and set
\[
K_{\lambda,s}=V_{\lambda,-s}U_{\lambda,s}
-U_{\lambda,-s}V_{\lambda,s}.
\]
The actual transfer is
\[
\begin{aligned}
\mathcal G_{m,s}(u,v)
&=\sum_i\left[
\mathsf J(U_s;\varphi_i;V_{-s}e_i)
-\mathsf J(V_s;\varphi_i;U_{-s}e_i)\right],\\
y_m=\mathcal Z_m(z)
&=\sum_{\lambda,s=1}^{m}c_\lambda s
\left(\mathcal G_{m,s}(u_\lambda,v_\lambda)
+h_{m-s}(K_{\lambda,s})\right).
\end{aligned}
\tag{24}
\]
All \(e_i,\varphi_i\), and all lower-grade creator caps, are the original ones. The [literal transfer differential](ternary-conformal-transgression.md#a-focused-actual-circle-cycle-calculation) gives \(dy_m=0\).

More precisely, on the two-term source generated by the actual witness states, the degree-zero map is
\[
\mathcal Z_m^0(a)
=c_m(o(a))-\operatorname{Tr}_{P_m}o(a)c_0.
\]
Thus
\[
d\mathcal Z_m(H)
=\alpha m(c_m(I)-d_m c_0).
\tag{25}
\]
This retains the physical vacuum. Tensoring this actual two-term map sends the supplied \(\gamma_z\) to
\[
\boxed{\gamma_{y_m}=(y_m^{\otimes3})_{(2,3)}.}
\tag{26}
\]
It also sends the original coherent primitive with its \(\alpha^3\) to its actual transferred primitive. No extension over unspecified higher chiral relations is being assumed: (24)–(26) take place on the actual finite source and its explicitly retained boundaries.

The physical sphere reflection need not commute with this transfer. Its full defect on this particular cycle is the explicit cycle
\[
\boxed{
a_m=(1+R_1)y_m
=\sum_{\lambda,s}c_\lambda s\left[
(1+R_1)\mathcal G_{m,s}
+(1+R_1)h_{m-s}(K_{\lambda,s})
\right].
}
\tag{27}
\]
The reflected \(\mathcal G\) contains the original four current terms
\[
\begin{aligned}
(1+R_1)\mathcal G_{m,s}
=\sum_i\bigl[
&\mathsf J(U_s;\varphi_i;V_{-s}e_i)
-\mathsf J(V_s;\varphi_i;U_{-s}e_i)\\
&-\mathsf J(U_s^\dagger;(V_{-s}e_i)^\flat;\varphi_i^\sharp)
+\mathsf J(V_s^\dagger;(U_{-s}e_i)^\flat;\varphi_i^\sharp)
\bigr].
\end{aligned}
\tag{28}
\]
The remaining two terms in (27) are the actual creator and reflected annihilator. In the aligned skew-mark pieces they are the \(\mathcal A_r(C)\) of (14)–(23). Equations (27)–(28) keep the non-cap current pieces as well, so the full defect is not replaced by its scalar cap trace.

Let \(\mathcal R_{\mathrm{cur}}=a_p(g)J R^{\otimes3}\) be the strict signed inversion on this mixed current source, with the supplied periodic resolution convention. At \((p,q)=(2,3)\), the sign from \(a_2=-1\) and the odd transposition cancel, giving
\[
\mathcal R_{\mathrm{cur}}\gamma_{y_m}
=\gamma_{R_1y_m}
=\gamma_{-y_m+a_m}.
\]
The mixed cubic terms give the explicit integral norm homotopy
\[
\boxed{
\mathcal R_{\mathrm{cur}}\gamma_{y_m}
+\gamma_{y_m}-\gamma_{a_m}
=D\mathcal U_m,
\qquad
\mathcal U_m=(-y_my_ma_m+y_ma_ma_m)_{(1,3)}.
}
\tag{29}
\]
This is an actual reflection-period relation in the original mixed source. It computes the discrepancy from the expected odd relation as the cubic period of the explicit cycle (27). It does not set that cycle's period equal to the identity overlap.

For the complete original finite grade window, retain the direct sum of (24) with its original grade tags: \(y=\sum_m\iota_m y_m\), \(a=(1+R_1)y\). Its actual cube is
\[
\gamma_y=\left(\sum_{m_1,m_2,m_3}
\iota_{m_1}y_{m_1}\otimes\iota_{m_2}y_{m_2}\otimes
\iota_{m_3}y_{m_3}\right)_{(2,3)}.
\tag{29a}
\]
The original coefficient operation supplies the selected energy window and the actual node weights. It includes all unequal-grade returns and the separate tagged vacuum endpoints. The equal-grade formula (26) is one component, not a replacement of (29a) by a diagonal sum. Equation (29) holds for this full \(y,a\), with
\(\mathcal U=(-yya+yaa)_{(1,3)}\), because its proof is an identity before grade projection.

## The complete selected relation

Let \(M\) retain the original coefficient, point/sheet, cap, ramified frame and node operations, and let \(E\) be the original physical observation with its declared degree shift. Set \(F=EM\), and define the actual linear reflection defect on this source by
\[
\Delta_F=F\mathcal R_{\mathrm{cur}}-F.
\]
This compares two specified observations in the original relative target. It does not replace the target by an odd separating jet line or by a semilinear conjugate. The supplied original relative Tate target and coefficient Bockstein have positive inversion.

With \(W_E=ED-d_TE\), applying the full original observation to (29) gives
\[
\boxed{
\begin{aligned}
2F\gamma_y
={}&F\gamma_a-\Delta_F\gamma_y
+d_TF\mathcal U\\
&+W_EM\mathcal U-E[D,M]\mathcal U.
\end{aligned}
}
\tag{30}
\]
Every source in this equation is explicit in (24), (27)–(29a), with the full unequal-grade sum. Two is a unit at three. Equation (30) is consequently a precise selected relation, but it is not a vanishing proof unless its right side is evaluated with the original maps.

The finite endpoint part of that right side is now calculated by (6), (12), and (20)–(23), including the lower-grade primary trace in (7). The nonconstant coefficient commutator acts on the actual primitives in (19) and (29); it cannot be omitted because an unweighted period is a boundary. The point-permutation bar, original annular seam, physical module relocation and nonflat node/Tor rows remain in this same commutator and observation. They are not relabelled as zero.

There is a separate actual endpoint in the supplied reflected coefficient map. With the original \(Q(x,q)=(x-1)^2\Delta_3X(x,q)\), the stress/vacuum row and its reflected correction are
\[
\mathcal S_Q=\rho(2Q'Z_\omega+2nQ'''Z_{\mathbf1}),
\qquad
R\mathcal S_Q=x^2\mathcal S_Q-4\rho xQZ_\omega.
\tag{31}
\]
The \(Z\)'s are the actual remaining blocks with their retained caps. In the skew witness sector,
\[
\rho=-\frac{\operatorname{Tr}(CS_u)}{2(12n+1)}.
\]
The original current-to-conformal endpoint map therefore gives
\[
\mathcal L(q,u)
\longmapsto
\frac{\operatorname{Tr}(CS_u)}{2n(12n+1)}[e].
\tag{32}
\]
Its unshifted critical coefficient is
\[
\left[\frac{D\,\operatorname{Tr}(CS_u)}{24(12n+1)}\right],
\qquad
\beta_3=\left[\frac{D\,\operatorname{Tr}(CS_u)}{8(12n+1)}\right].
\tag{33}
\]
This is distinct from the direct coevaluation endpoint \(\Phi_r^+\Omega_r(CS_u)\). Any \(q\)-power or additional remaining block in (31) is composed before extraction, using the full state, not by multiplying the scalar (33). All original \(1/27\), current-dual and further cap conductors are retained.

The extra reflected star row in (31) is explicitly
\[
\frac{2xQ}{12n+1}Z_\omega\,\operatorname{Tr}(CS_u).
\tag{34}
\]
Its identity and two \(\mu_3\) principal parts, Hasse/frame terms, annular boundaries and vacuum return are all parts of the same original row. No unproved Tate-to-CM point identification converts it to the unmarked separating block. Where the actual target does have a complete unmarked left CM covector, its current-descendant component vanishes before the Gram inverse; the leaked conformal component (31) is outside that zero module.


## The fixed polar coefficient in the endpoint formula

The coefficient in this comparison is the original \(k=Q=(x-1)^2\Delta_3X\), not a new selector. On the identity disc \(z=x-1\), the supplied reflection gives \(k^{\mathrm{ref}}=x^{-2}k\). With \(a(q)=1/27-S_3(q)\), its exact beginning is
\[
\begin{aligned}
k&=-\frac{(1+z)^3}{3z^4}+a(q)(1+z)+O(z^2),\\
k^{\mathrm{ref}}&=-\frac{1+z}{3z^4}+\frac{a(q)}{1+z}+O(z^2),\\
k^{\mathrm{ref}}-k
&=\frac{2}{3z^3}+\frac1{z^2}+\frac1{3z}
-2a(q)z+O(z^2).
\end{aligned}
\tag{35}
\]
Here the \(O(z^2)\) terms are retained by the finite mode/creation bound, not declared zero.

For the actual residual cycle (17), the negative closing words are
\[
\begin{array}{c|l}
j&D_j(W)\\ \hline
-1&2W_{-1}b_1\\
-2&W_{-2}b_0+2W_{-2}Tb_1\\
-3&W_{-3}Tb_0+2W_{-3}T^{[2]}b_1\\
-4&W_{-4}T^{[2]}b_0+2W_{-4}T^{[3]}b_1.
\end{array}
\tag{36}
\]
Consequently, after the actual closure word and cap have been aligned, the coefficient part of the reflected difference has the explicit state row
\[
\boxed{
\begin{aligned}
&\frac23\Phi_r^+\Omega_r(D_{-3}(W)C)
+\Phi_r^+\Omega_r(D_{-2}(W)C)
+\frac13\Phi_r^+\Omega_r(D_{-1}(W)C)\\
&\qquad-2\left(\frac1{27}-S_3(q)\right)
\Phi_r^+\Omega_r(D_1(W)C)
+\text{the retained higher positive-mode rows}.
\end{aligned}
}
\tag{37}
\]
Its selected scalar is (23), including every primary component and the original \(q\)-coefficient. The common \(z^{-4}\) scalar coefficient cancels in (35); that fact does not cancel its state/frame difference. At each other pole, the supplied coordinate matrix is applied before the finite Laurent mode extraction, as in the companion formula (32). This keeps both \(1/27\) caps, their opposite frames, the original infinity functional and node endpoint. The separated terms of (37) are not individually assigned a three-Bockstein.

## The actual colored-unit collision

The finite cap-relocation comparison can now be written with an actual colored Jacobi two-cell. Let
\[
\mathfrak a_i=((Cf_i)_{-1})^\dagger,\qquad
B_i=I(q_i)_{-1},
\qquad
I(q,z)a=e^{zT}Y_Q(a,-z)q.
\]
The original unit intertwiner is an \(S\)-module map with its stated colors. It does not identify \(Q\) with \(S\) or permit arbitrary dual outgoing VOA fields.

The actual colored two-chain \(\mathsf U_r(C)\) in the companion note has boundary
\[
\boxed{
d\mathsf U_r(C)
=R_1h_r(C)-\widetilde h_r(C)
+\mathsf J_{\mathrm{col}}(\mathsf L_r(C);\mathbf1^\flat;\mathbf1),
}
\tag{38}
\]
where \(\widetilde h_r(C)\) is the colored unit creator and the collision operator is the finite original mode sum
\[
\begin{aligned}
\mathsf L_r(C)
&=\sum_s o_I(\mathcal W_{r,s}(C)),\\
\mathcal W_{r,s}(C)
&=(-1)^r\sum_i\sum_{\ell=0}^{r}
\binom{2r-\ell-1}{s}
(L_1^{[\ell]}Cf_i)_{2r-\ell-s-1}q_i.
\end{aligned}
\tag{39}
\]
Zero-binomial terms are omitted. Every state is a primal mode applied to an original physical-dual vector. The vacuum component is \(\mathcal W_{r,0}(C)=\operatorname{Tr}C\,\mathbf1_Q=0\); the higher colored zero-mode states remain.

For the fixed original and reflected coefficients, the precise comparison is
\[
\boxed{
\begin{aligned}
M_kh_r(C)+M_{k^{\mathrm{ref}}}R_1h_r(C)
={}&D(M_{k^{\mathrm{ref}}}\mathsf U_r(C))
+M_kh_r(C)+M_{k^{\mathrm{ref}}}\widetilde h_r(C)\\
&-M_{k^{\mathrm{ref}}}
\mathsf J_{\mathrm{col}}(\mathsf L_r(C);\mathbf1^\flat;\mathbf1)
-[D,M_{k^{\mathrm{ref}}}]\mathsf U_r(C).
\end{aligned}
}
\tag{40}
\]
The full original completion faces are added to both sides. Formula (40) is the actual unit-propagation comparison, not an assumed equality of creator and annihilator. Its finite polar endpoints use (35)–(37) and the other original discs. Its still-closed colored current retains the complete state list (39).

The physical overlap also remains the original one:
\[
\frac{(P_r\otimes Q_r)\cap(Q_r\otimes P_r)}
{P_r\otimes P_r}
\simeq\operatorname{Tor}_1^R(Q_r/P_r,Q_r/P_r).
\]
Physical flip has the supplied minus relative to derived tensor swap, while the original scalar cap is symmetric. Neither this Tor sign nor the zero vacuum term in (39) kills the colored period in (40).


## The finite pushout of the colored collision

The colored collision in (39) has a computable full weight-two column. The companion derivation uses the original form and the finite difference of \(\binom{2r-\ell-1}{2}\). For any original weight-two test \(b\), put
\[
\begin{aligned}
\mathscr K_r(b)
&=\sum_{h=0}^{2}c_h
\sum_{j=0}^{r}(-1)^j
T^{[j]}b_{j+1-h}L_1^{[h]}\big|_{P_r},\\
(c_0,c_1,c_2)
&=\left(\binom{2r-1}{2},-(2r-2),1\right).
\end{aligned}
\]
Then the exact physical contraction is
\[
\boxed{
B(b,\mathcal W_{r,2}(M))
=\operatorname{Tr}_{P_r}(M\mathscr K_r(b)).
}
\tag{41}
\]
Here \(M\) is the actual mode-word mark in the collision state. It has not been replaced by the identity or by its trace.

This column does not automatically satisfy the trace-state translation identity of \(\Phi_r^+\). Its actual current correction is
\[
\Delta_{r,1}(M)=L_1\mathcal W_{r,2}(M)+\mathcal W_{r,1}(M).
\]
The companion note computes this state against every original current. The completed column and its quasiprimary part are
\[
\boxed{
\begin{aligned}
\widehat{\mathcal W}_{r,2}(M)
&=\mathcal W_{r,2}(M)+\tfrac12T\mathcal W_{r,1}(M),\\
\mathcal W_{r,2}^{\mathrm{qp}}(M)
&=\widehat{\mathcal W}_{r,2}(M)-\tfrac12T\Delta_{r,1}(M)
=\mathcal W_{r,2}(M)-\tfrac12TL_1\mathcal W_{r,2}(M).
\end{aligned}
}
\tag{42}
\]
The subtracted current row stays in (40), where a nonconstant coefficient can produce its original endpoint. There is no identification of this new colored state with \(\Phi_r^+\Omega_r(M)\).

For the conformal test, set
\[
\boxed{
\mathscr O_r=\mathscr K_r(\omega)
=\sum_{h=0}^{2}c_h\sum_{j=0}^{r}(-1)^j
T^{[j]}L_{j-h}L_1^{[h]}\big|_{P_r}.
}
\tag{43}
\]
All entries are original primal modes and Hasse operators. Translation-current terms pair trivially with \(\omega\), so
\[
t_r(M)=B(\omega,\mathcal W_{r,2}^{\mathrm{qp}}(M))
=\operatorname{Tr}_{P_r}(M\mathscr O_r).
\]
On the original one-dual-leg lattice, the bounded pushout is therefore the actual one
\[
\boxed{
\mathcal W_{r,2}^{\mathrm{qp}}(M)
\longmapsto\frac{t_r(M)}n[e],
\qquad
\left[\frac D{12}t_r(M)\right],
\qquad
\beta_3=\left[\frac D4t_r(M)\right].
}
\tag{44}
\]
This computes the colored collision column of the actual unit comparison. The vacuum term \(\operatorname{Tr}C=0\) from (39) has not been assigned to the entire current.

For a skew change mark and an actual closing word on its primal output, \(M=WC\), the order is
\[
\boxed{
t_r(C)=\operatorname{Tr}(C\mathscr O_r^-),
\qquad
t_r(WC)=\operatorname{Tr}(C\mathscr O_rW)
=\operatorname{Tr}\left[
C\frac{\mathscr O_rW-W^\dagger\mathscr O_r^\dagger}{2}
\right].
}
\tag{45}
\]
If the actual source inserts \(CW\), its ordering remains \(CW\mathscr O_r\). Neither trace rotation nor symmetric cap projection changes that state placement.

For completeness, the actual shifted coefficient has an exact form retaining the primary part. Let \(\tau_j\) be the original unmarked weight-two trace state. It is quasiprimary: for a current \(u\),
\[
B(L_1\tau_j,u)
=\operatorname{Tr}_{P_j}o(Tu)
=-\operatorname{Tr}_{P_j}u_0=0,
\]
the last equality following from the actual skew adjoint of \(u_0\). Hence the full original finite coefficient of this colored column is
\[
\boxed{
\sum_{\nu}
\operatorname{Tr}_{P_r}
\left(M_\nu\,\mathscr K_r(\tau_{n-\nu})\right).
}
\tag{46}
\]
Here \(q^\nu M_\nu\) denotes the actual total coefficient and closing word, with its retained caps. This is the complete raw trace, not just the conformal part of (44). The \(\nu=0\) term reduces to (44) because \(\tau_n=(D/12)\omega\). At other grades the original \(\tau_{n-\nu}\), including its physical Gram denominator, remains. Formula (46) is an equality over the original generic fiber; it does not declare those dual-labelled modes integral or add dual outgoing VOA currents.

The odd operator itself has a useful exact finite simplification. With \(b_0=\binom{2r-1}{2}\), \(b_1=2r-2\),
\[
\begin{aligned}
\mathscr O_r^-={}&
\frac{r(2r-3)}2
(T^{[2]}L_2-L_{-2}L_1^{[2]})\\
&+\frac12\sum_{j=3}^{r-1}(-1)^j
\Bigl[
b_0(T^{[j]}L_j-L_{-j}L_1^{[j]})\\
&\hspace{13mm}-b_1(T^{[j]}L_{j-1}L_1-TL_{1-j}L_1^{[j]})\\
&\hspace{13mm}+(T^{[j]}L_{j-2}L_1^{[2]}-T^{[2]}L_{2-j}L_1^{[j]})
\Bigr]\big|_{P_r}.
\end{aligned}
\tag{47}
\]
It follows by taking the full adjoint in (43), exchanging the two indices, and using \(T^{[r]}\mathbf1=0\). No relations of an artificial quotient algebra are used.

In particular, \(\mathscr O_1=0\), \(\mathscr O_2=6I-3TL_1\), and
\[
\mathscr O_3^-=\frac92
(T^{[2]}L_2-L_{-2}L_1^{[2]})\big|_{P_3}.
\]
Thus the bare skew-colored conformal column vanishes in grades one and two, and has the displayed factor nine in grade three. An additional closing word uses (45); \(1/27\) is not cancelled. In general (47) retains a coefficient \(r(2r-3)/2\), which is a unit at three when \(r\) is a unit. The other symbolic terms have not been proved to make its original witness trace divisible by three. This is an exact residual operator, not a nonvanishing claim or a family test.

## Result and remaining selected equation

The actual transferred period is (26), with the complete unequal-grade expansion (29a). Its reflection defect is the explicitly labelled current cycle (27)–(28), and its exact selected relation is (30). This improves the comparison from a reflection sign to a concrete period and a complete list of finite current/cap operations.

There are genuine new cancellations: the cap-relocation current commutator in (16) is an actual boundary, and the star commutator period reduces by (19) to a specified vacuum-annihilating period. Its original polar endpoints have the actual closing-word values (23) and (37). The colored-unit comparison has the literal Jacobi collision (39)–(40), whose finite physical pushout is the marked trace (43)–(46), with its current and primary remainders retained.

The remaining selected implication is still not established: the full right side of (30), after (19), (23), (37), (40), and (46) are substituted with the actual witness coefficients, must vanish in the original positive relative target. The remaining terms are the non-cap current pieces of (28), the higher colored current period in (39), the explicit coefficient/Hasse/seam/node/Tor faces in (40), their shifted primary traces, and the leaked conformal endpoint (31). They have not been proved to cancel each other.

No value of the identity coevaluation has been assigned to \(\gamma_z\), no identification \(S=S^\#\) has been made, and neither \(\alpha^3\), the literal \(\Xi_\alpha\), the \(1/27\) caps, the physical vacuum nor an original Gram denominator has been cancelled. The universal ternary divisibility remains open.
