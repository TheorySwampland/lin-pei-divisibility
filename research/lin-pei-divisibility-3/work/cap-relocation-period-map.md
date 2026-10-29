# The finite cap-relocation period map

The bare cap-relocation cycle of an actual skew-adjoint mark has zero symmetric weight-two endpoint projection. Its coefficient-induced stress-star endpoint is different: the original symmetric coevaluation carries the anticommutator of two actual skew-adjoint mode words, and its selected coefficient is their literal finite trace. The calculation below retains the original creator, its reflected annihilator, the vacuum, the physical dual, and every mode endpoint.

The [entry](../ENTRY.md) was read in full. The inputs are the original cap-relocation and finite pushout in [adjoint-witness-cubic-period.md](adjoint-witness-cubic-period.md), and the actual reflected coefficient in [reflected-selected-coefficient.md](reflected-selected-coefficient.md). No value of the identity coevaluation is substituted for the actual witness-cycle mark. These are author derivations awaiting independent review.

## Creator and reflected annihilator

Let \(P_r=S_r\), \(Q_r=S_r^\#\), and use the original invariant bilinear form \(B\). Fix the original basis \(f_i\) of \(P_r\), literal dual \(\psi_i\), and physical dual \(q_i=\psi_i^\sharp\in Q_r\). Let \(C:P_r\to P_r\) be an actual adjoint-stable mode-word mark satisfying
\[
C^\dagger=-C.
\tag{1}
\]
Put \(v_i=Cf_i\). For a literal current mode \(A\), the original sphere differential is
\[
d\mathsf J(A;\varphi;v)
=\varphi\otimes Av-(\varphi\circ A)\otimes v.
\tag{2}
\]
The original creator is
\[
h_r(C)=\sum_i\mathsf J((v_i)_{-1};\psi_i;\mathbf1),
\qquad
dh_r(C)=c_r(C)-\operatorname{Tr}(C)c_0,
\tag{3}
\]
where \(c_r(C)=\sum_i\psi_i\otimes v_i\). Since two is a unit at three, \(\operatorname{Tr}C=0\).

The actual reflected primitive is the annihilator on the original dual module:
\[
\boxed{
R_1h_r(C)
=-\sum_i\mathsf J(\mathfrak a_i;\mathbf1^\flat;q_i),
\qquad
\mathfrak a_i=((v_i)_{-1})^\dagger
=(-1)^r\sum_{j=0}^{r}(L_1^{[j]}v_i)_{2r-j-1}.
}
\tag{4}
\]
Every summand has degree \(-r\). Its actual mode action satisfies
\[
\mathfrak a_iq_i=\psi_i(v_i)\mathbf1_Q,
\qquad
\mathbf1^\flat\circ\mathfrak a_i=v_i^\flat.
\tag{5}
\]
Thus the sum of its boundaries is the flipped original coevaluation, with the same vacuum coefficient. Identifying both orientations in the original mixed coefficient module
\[
M_r^+=(P_r\otimes Q_r)+(Q_r\otimes P_r),
\]
gives the actual closed chain
\[
\boxed{
\mathcal A_r(C)=h_r(C)+R_1h_r(C),
\qquad d\mathcal A_r(C)=0.
}
\tag{6}
\]
Equation (4) is not replaced by a primal creator using \(q_i\) as an outgoing VOA current.

## The symmetric endpoint map

Let \(\Omega_r(C)=(C\otimes1)\sum_i f_i\otimes q_i\). The physical flip is
\[
\operatorname{flip}\Omega_r(C)=\Omega_r(C^\dagger)=-\Omega_r(C).
\]
The actual opposite-OPE map, completed by its translated-current term,
\[
\Phi_{r,2}^{+}=\Phi_{r,2}+\tfrac12T\Phi_{r,1},
\]
is symmetric on \(M_r^+\). Hence the exact state equality is
\[
\boxed{\Phi_{r,2}^{+}(\Omega_r(C))=0.}
\tag{7}
\]
This vanishes before a physical-dual cap is evaluated. It is the finite endpoint statement for the particular \(C\), not the identity-coevaluation value.

On the unresolved branch \(3\nmid nD\), retain the original maps
\[
j_1(s)=\frac{B(\omega,s)}{12n},
\qquad
j_0(q)=\frac{B(\omega,q)}n,
\qquad
K_{12}=[R\xrightarrow{12}R].
\tag{8}
\]
They are integral on their stated original modules. At the critical grade, the actual endpoint inclusion complex maps as
\[
[P_n\otimes P_n\hookrightarrow M_n^+]
\xrightarrow{\ \Phi_{n,2}^{+}\ }
[S_2\hookrightarrow Q_2]
\xrightarrow{(j_1,j_0)}K_{12},
\qquad
F_1=B/12,\quad F_0=B_{\mathrm{cap}}.
\tag{9}
\]
For a general retained grade \(r\), the same composition has coefficients \(rB/(12n)\) and \(rB_{\mathrm{cap}}/n\). The vacuum grade has zero conformal projection. The original vacuum in (3)–(5) is still kept; it was not identified with the coefficient-pushout basis.

Equations (7)–(9) compute the bare endpoint pushout. They do not by themselves extend (9) to all degree-one current cycles, and therefore do not assign the image of the full \(\mathcal A_r(C)\) or \(\gamma_z\) from that endpoint value alone.

## An actual inserted endpoint

Let \(T\) be another actual finite degree-preserving mode word at the same grade. Symmetry of the original coevaluation gives
\[
\boxed{
\Phi_{r,2}^{+}(\Omega_r(CT))
=\Phi_{r,2}^{+}\left(
\Omega_r\left(\frac{CT-T^\dagger C}{2}\right)\right),
\qquad
B_{\mathrm{cap}}(\Omega_r(CT))
=\operatorname{Tr}(C T^-),
\quad T^-=(T-T^\dagger)/2.
}
\tag{10}
\]
The coevaluation in the first equality carries the actual symmetric part of \(CT\). The scalar identity uses the original trace adjoint; the even part of \(T\) has zero trace against \(C\). A zero scalar here need not make that entire weight-two state zero.

For the supplied stress-star insertion
\[
S_u=o(\omega*u)|_{P_r}
=r u_0+\sum_{p=1}^r(L_{-p}u_p+u_{-p}L_p),
\qquad S_u^\dagger=-S_u,
\tag{11}
\]
equation (10) becomes
\[
\boxed{
\frac{CS_u+(CS_u)^\dagger}{2}
=\frac{CS_u+S_uC}{2},
\qquad
B_{\mathrm{cap}}(\Omega_r(CS_u))
=\operatorname{Tr}_{P_r}(CS_u).
}
\tag{12}
\]
This is the coefficient-induced insertion from the actual source. All intermediate \(P_{r-p}\), including \(P_0\), remain in (11). No arbitrary scalar mark is substituted for the word.

At the critical endpoint the bounded pushout (9) sends this coevaluation to \(c[e]\), where \(c=\operatorname{Tr}(CS_u)\) and \(e=\omega/12\). Its original raw selected value and three-Bockstein are
\[
\left[\frac{nD}{12}\operatorname{Tr}(CS_u)\right],
\qquad
\left[\frac{nD}{4}\operatorname{Tr}(CS_u)\right].
\tag{13}
\]
The distinct weight-one leakage endpoint of the actual descendant projection has the supplied scalar
\[
\rho_C=-\frac{\operatorname{Tr}(CS_u)}{2(12n+1)}.
\]
Its symmetric current-to-conformal map is
\(\mathcal L(q,u)=\tfrac12(q_{-1}u+u_{-1}q)\), with \(B(q,u)=\rho_C\). Therefore its actual bounded selected image is
\[
\boxed{
\mathcal L(q,u)\longmapsto
\frac{\operatorname{Tr}(CS_u)}{2n(12n+1)}[e],
\qquad
\left[\frac{D\operatorname{Tr}(CS_u)}{24(12n+1)}\right],
\qquad
\beta_3=\left[\frac{D\operatorname{Tr}(CS_u)}{8(12n+1)}\right].
}
\tag{14}
\]
Equations (13) and (14) are different original endpoint maps and are not identified by dropping their projection factors. The latter is the endpoint supplied by the coefficient-induced current-descendant row. These integral pushouts apply on the stated one-dual-leg mixed lattice; a further unpaired physical-dual input retains its original conductor.

## The actual two-current boundary

Use the two-current Chevalley face with the convention
\[
\begin{aligned}
d\mathsf K(B,A;\varphi;v)={}&
\mathsf J(A;\varphi;Bv)-\mathsf J(A;\varphi\circ B;v)\\
&-\mathsf J(B;\varphi;Av)+\mathsf J(B;\varphi\circ A;v)
+\mathsf J([B,A];\varphi;v).
\end{aligned}
\tag{15}
\]
The last term is the full original current commutator, with its Borcherds expansion. Formula (15) is an actual two-current source relation; it is not a relation imposed only on its finite matrix image. Its boundary is zero by the original current-action identity.

Let \(B=o(b)\) for a positive-weight homogeneous primal state \(b\in S_h\), so \(B\mathbf1=0\). Form the finite chain
\[
\mathsf K_r(B,C)=\sum_i\mathsf K(B,(v_i)_{-1};\psi_i;\mathbf1),
\qquad
\mathsf J_r(B,C)=\sum_i\mathsf J(B;\psi_i;v_i).
\]
The full mode commutator is
\[
[B,(v_i)_{-1}]
=\sum_{j=0}^{h-1}\binom{h-1}{j}
(b_jv_i)_{h-j-2}.
\tag{16}
\]
Its last term is the creator \((Bv_i)_{-1}\). The preceding terms have nonnegative mode index. Retain their actual cycle
\[
\boxed{
\mathsf E_r(B,C)
=\sum_i\sum_{j=0}^{h-2}\binom{h-1}{j}
\mathsf J((b_jv_i)_{h-j-2};\psi_i;\mathbf1).
}
\tag{17}
\]
Each term annihilates the vacuum. Its dual precomposition is supported only at the vacuum and is also zero there, so \(d\mathsf E_r(B,C)=0\) as an actual endpoint identity. The chain itself has not been discarded.

Substitution in (15) now gives
\[
\boxed{
d\mathsf K_r(B,C)
=h_r(BC-CB)-\mathsf J_r(B,C)+\mathsf E_r(B,C).
}
\tag{18}
\]
Before imposing \(\operatorname{Tr}C=0\), the additional term is \(\operatorname{Tr}(C)\mathsf J(B;\varphi_0;\mathbf1)\). Thus the original vacuum term has been accounted for exactly, not suppressed by an assumed nonvacuum cutoff.

For a current zero mode \(B=u_0\), the sum in (17) is empty. If \(C\) is skew, both \(u_0\) and \(C\) are skew, and the actual reflected one-current term satisfies \(R_1\mathsf J_r(u_0,C)=-\mathsf J_r(u_0,C)\) in the mixed coefficient carrier. The complete reflected two-current relation therefore gives the positive cancellation
\[
\boxed{
\mathcal A_r([u_0,C])
=d\bigl(\mathsf K_r(u_0,C)+R_2\mathsf K_r(u_0,C)\bigr).
}
\tag{19}
\]
This kills this specified commutator cap-relocation cycle by an actual finite primitive. It does not express an arbitrary witness mark as such a commutator.

For the supplied star operator (11), write \(b=L_{-2}u\). Its zero mode is \(S_u=o(b)-u_0\), with the actual first-Hasse witness for \(o(Tu)+o(u)=0\) retained. Then (17) is the concrete two-term cycle
\[
\boxed{
\mathsf E_r(S_u,C)
=\sum_i\left[
\mathsf J((b_0v_i)_1;\psi_i;\mathbf1)
+2\mathsf J((b_1v_i)_0;\psi_i;\mathbf1)
\right].
}
\tag{20}
\]
The resolved Hasse generator is \(\mathsf H_u\) with
\(d_H\mathsf H_u=[Tu;z]+[u;1]\). It supplies the translation terms when the full \(\omega*u=L_{-2}u+2Tu+u\) representative is used. In that raw representative \(S_u^\dagger+S_u=o(Tu)+o(u)\); hence \((1+R_1)\mathsf J_r(S_u,C)\) is exactly the Hasse boundary \(d_H\mathsf H_u(c_r(C))\). The reflected form of (18) is therefore the complete finite relation
\[
\boxed{
\begin{aligned}
D\bigl(\mathsf K_r(S_u,C)+R_2\mathsf K_r(S_u,C)
+\mathsf H_u(c_r(C))\bigr)
={}&
\mathcal A_r([S_u,C])
+(1+R_1)\mathsf E_r(S_u,C).
\end{aligned}}
\tag{21}
\]
Here the reflected two-current term is the raw adjoint lift, with exactly the displayed Hasse correction attached. In the current-Hasse quotient the correction is zero and the same equation is written without it; it is not added a second time to an already corrected lift. Thus (20), rather than an unspecified scalar or cone, is the remaining vacuum-annihilating row of this particular current comparison.

## Full coefficient boundary of the annihilating row

Multiply the actual current coefficient of (20) by its fixed local Laurent expansion \(k(z)=\sum_j k_jz^j\). Let \(\mathsf E_{r,k}\) denote the resulting one-chain. Its outgoing mode is exactly
\[
A_{i,j}=(b_0v_i)_{j+1}+2(b_1v_i)_j.
\tag{22}
\]
There is no diagonal-value substitution for a singular coefficient. Both summands have degree \(r-j\). The complete original endpoints are
\[
\boxed{
\begin{aligned}
d\mathsf E_{r,k}={}&
\sum_{j\le-2}k_j\sum_i
\psi_i\otimes T^{[-j-2]}b_0v_i\\
&+2\sum_{j\le-1}k_j\sum_i
\psi_i\otimes T^{[-j-1]}b_1v_i\\
&-\sum_{j\ge1}k_j\sum_i
(\psi_i\circ A_{i,j})\otimes\mathbf1.
\end{aligned}}
\tag{23}
\]
The \(j=0\) row is zero at both ends, for the reasons following (17). A finite selected coefficient and the original finite state window bound all remaining effective terms. The window is enlarged by the actual pole/creation bound before closing a mode word; it is not truncated at the intermediate state.

This boundary admits a concrete finite selected pushout after the original remaining word closes the endpoints. Let \(W_j\) be that actual retained word of degree \(j\). Define an actual operator on \(P_r\) by
\[
\boxed{
\begin{aligned}
D_j(W)={}&
\mathbf1_{j\le-2}\,W_jT^{[-j-2]}b_0
+2\mathbf1_{j\le-1}\,W_jT^{[-j-1]}b_1,
&&j<0,\\
D_0(W)={}&0,\\
D_j(W)y={}&-(b_0y)_{j+1}W_j\mathbf1
-2(b_1y)_jW_j\mathbf1,
&&j>0.
\end{aligned}}
\tag{24}
\]
For the last line, the full original skew-symmetry formula gives the mode-word expression
\[
\begin{aligned}
D_j(W)={}&
\sum_{\ell\ge0}(-1)^{j+\ell+1}
T^{[\ell]}(W_j\mathbf1)_{j+1+\ell}b_0\\
&+2\sum_{\ell\ge0}(-1)^{j+\ell}
T^{[\ell]}(W_j\mathbf1)_{j+\ell}b_1.
\end{aligned}
\tag{25}
\]
Every term is an original state mode and divided translation. The sums are finite on \(P_r\). If the actual \(W_j\mathbf1\) lies in the physical dual, the reversed field in (25) means its original colored intertwiner (34); no new dual VOA or lattice membership is asserted. Equations (23)–(25) give the exact closed coevaluation and scalar return
\[
\boxed{
\mathcal E_{r,k,W}
=\sum_j k_j\Omega_r(D_j(W)C),
\qquad
B_{\mathrm{cap}}(\mathcal E_{r,k,W})
=\sum_jk_j\operatorname{Tr}_{P_r}(C D_j(W)).
}
\tag{26}
\]
The actual order \(D_j(W)C\) in the state-valued coevaluation is retained. Cyclicity is used only for the displayed scalar trace. For a pure scalar or degree-zero energy closure, only \(j=0\) is possible, so this entire finite endpoint pushout is zero. The actual nonzero closing modes in the selected source are evaluated by (24), rather than replaced by that special closure.

## The primary state and the shifted outer grade

The endpoint (26) has the actual weight-two state
\[
v_j=\Phi_{r,2}^{+}(\Omega_r(D_j(W)C)),
\qquad t_j=\operatorname{Tr}_{P_r}(C D_j(W)).
\]
Its full decomposition over the original generic fiber is
\[
\boxed{
v_j=\frac{r t_j}{12n}\omega+p_j,
\qquad L_1p_j=L_2p_j=0.
}
\tag{27}
\]
The primary remainder \(p_j\), including its possible original denominator, remains. In particular a symmetric commutator term can have \(t_j=0\) without making \(p_j\) zero.

The actual finite coefficient sum is [equation (7) of the complete reflected period map](complete-reflected-period-map.md#the-complete-finite-coefficient-evaluation), applied to the specific ordered tensors \(\Omega_r(D_j(W)C)\) in (26). It retains \(\operatorname{Tr}_{S_{n-\nu}}o(p_j)\) at every original coefficient power \(q^\nu\), together with its complete conformal term. The primary trace is zero at the unshifted critical grade, but is not declared zero at the shifted outer grade.

The same qualification applies to (13)–(14): those formulas give their unshifted critical coefficient. The parent's formula retains both aligned coefficient branches and all primary state rows. Equations (23)–(27) supply their actual finite endpoint inputs; no arbitrary period scalar is substituted for them.

## The fixed coefficient and its reflected endpoint

Use exactly the original coefficient
\[
k(z,q)=z^2\Delta_3X(1+z,q),
\qquad x=1+z,
\qquad k^{\mathrm{ref}}(z,q)=x^{-2}k(z,q).
\tag{28}
\]
The last equality is its scalar pullback by \(z\mapsto-z/(1+z)\). Its state, differential, endpoint, and ordered-point matrices are still the original ones in [the reflected polar calculation](reflected-polar-coefficient.md#exact-ordered-two-current-map).

The actual identity-disc Laurent coefficients can be made explicit. Put \(a(q)=1/27-S_3(q)\). The original sixth-order functional gives
\[
\boxed{
\begin{aligned}
k(z,q)&=-\frac{(1+z)^3}{3z^4}+a(q)(1+z)+O(z^2),\\
k^{\mathrm{ref}}(z,q)&=-\frac{1+z}{3z^4}+\frac{a(q)}{1+z}+O(z^2),\\
k^{\mathrm{ref}}-k
&=\frac2{3z^3}+\frac1{z^2}+\frac1{3z}
-2a(q)z+O(z^2).
\end{aligned}}
\tag{29}
\]
These are the original local coefficients, including \(1/3\) and \(1/27\). They are not replaced by an integral coefficient in a separated disc.

For the annihilating cycle (20), the negative-jet closing operators (24) are therefore just
\[
\begin{array}{c|l}
j&D_j(W)\\ \hline
-1&2W_{-1}b_1\\
-2&W_{-2}b_0+2W_{-2}Tb_1\\
-3&W_{-3}Tb_0+2W_{-3}T^{[2]}b_1\\
-4&W_{-4}T^{[2]}b_0+2W_{-4}T^{[3]}b_1.
\end{array}
\tag{30}
\]
No lower identity-disc index is present for (28). After the actual closure words and cap have been aligned, the scalar-coefficient part of the reflected difference has negative-jet state
\[
\boxed{
\frac23\Phi_r^+\Omega_r(D_{-3}(W)C)
+\Phi_r^+\Omega_r(D_{-2}(W)C)
+\frac13\Phi_r^+\Omega_r(D_{-1}(W)C).
}
\tag{31}
\]
The positive-jet part starts with \(-2a(q)\Phi_r^+\Omega_r(D_1(W)C)\) and keeps the remaining actual coefficients of (28). The \(j=-4\) scalar coefficient cancels between the two expansions, but no state/frame term is canceled on this ground. The ordered endpoint state and its primary remainder are always evaluated by the parent's complete coefficient map.

All additional poles have an equally finite original-mode formula. If \(z=z_p(t)\) is the supplied local coordinate and \(U_p\) is its original state matrix, expand the two actual state-valued differentials
\[
\begin{aligned}
F_{i,p}^{(0)}(t)&=
k(z_p(t))z_p(t)\frac{dz_p}{dt}
U_p(t)(b_0v_i),\\
F_{i,p}^{(1)}(t)&=
2k(z_p(t))\frac{dz_p}{dt}
U_p(t)(b_1v_i).
\end{aligned}
\]
Their endpoint operator is
\[
\boxed{
A_{i,p}(k)
=\sum_m\bigl([t^m]F_{i,p}^{(0)}+[t^m]F_{i,p}^{(1)}\bigr)_m,
}
\tag{32}
\]
with primal action minus the original functional precomposition as in (2). On a retained finite window this is a finite sum. The two nonidentity cubic torsion points retain their \(1/27\) first-jet cap and are exchanged with their full opposite frames. The original infinity endpoint retains its higher functional grades. Formula (32) also applies to the reflected coefficient after its prescribed point and state transport; neither the extra poles nor the vacuum endpoints are dropped from (23).

For the supplied current leakage, the actual stress relocation already has the precise extra reflected term
\[
\boxed{
\frac{2xk}{12n+1}\,
Z_\omega\operatorname{Tr}_{P_r}(CS_u).
}
\tag{33}
\]
It follows by inserting \(\rho_C\) into the original \(-4\rho_CxkZ_\omega\) row. Its completed polar/endpoint partner is retained with the opposite boundary value. Equation (33) is one actual term of that comparison, not a claim of nonvanishing of the whole period.

## A finite colored-unit comparison with its collision row

The original dual module has the canonical colored unit intertwiner
\[
I(q,z)a=e^{zT}Y_Q(a,-z)q.
\]
Its actual finite mode formula is
\[
\boxed{
I(q)_m a
=\sum_{j\ge0}(-1)^{m+j+1}T^{[j]}a_{m+j}q,
\qquad
I(q)_{-1}\mathbf1=q.
}
\tag{34}
\]
For fixed input grades the sum is finite by truncation. It uses primal modes acting on the original module \(Q\), not outgoing fields of a dual VOA.

Retain the colored creator
\[
\widetilde h_r(C)
=\sum_i\mathsf J_{\mathrm{col}}
(I(q_i)_{-1};v_i^\flat;\mathbf1_S).
\tag{35}
\]
Its boundary is the same as the reflected annihilator (4): the flipped \(c_r(C)\) minus \(\operatorname{Tr}C\) times the vacuum. This endpoint equality alone does not identify the two one-chains.

There is, however, an explicit two-current comparison in the colored source. Put \(B_i=I(q_i)_{-1}\), retain the primal annihilator \(\mathfrak a_i\) from (4), and take their actual module-Jacobi two-cell
\[
\mathsf U_r(C)
=\sum_i\mathsf K_{\mathrm{col}}
(\mathfrak a_i,B_i;\mathbf1^\flat;\mathbf1_S).
\]
Its four endpoint actions are fixed: \(\mathfrak a_i\mathbf1=0\), \(B_i\mathbf1=q_i\), \(\mathbf1^\flat\circ\mathfrak a_i=v_i^\flat\), and \(\mathbf1^\flat\circ B_i=0\). Thus (15) gives the exact finite boundary
\[
\boxed{
d\mathsf U_r(C)
=R_1h_r(C)-\widetilde h_r(C)
+\mathsf J_{\mathrm{col}}
(\mathsf L_r(C);\mathbf1^\flat;\mathbf1_S),
}
\tag{36}
\]
where the full colored collision is
\[
\boxed{
\mathsf L_r(C)
=(-1)^r\sum_i\sum_{\ell=0}^r
\sum_{j=0}^{2r-\ell-1}
\binom{2r-\ell-1}{j}
I\bigl((L_1^{[\ell]}v_i)_j q_i\bigr)_{2r-\ell-j-2}.
}
\tag{37}
\]
This is the exact intertwiner commutator \(\sum_i[\mathfrak a_i,B_i]\). Every state label in it is an original primal mode applied to an original physical-dual state. Each summand has total degree zero. The \(r=0\) case is zero because the skew mark on the vacuum line is zero.

For an explicit state list, let
\[
\mathcal W_{r,s}(C)
=(-1)^r\sum_i\sum_{\ell=0}^{r}
\binom{2r-\ell-1}{s}
(L_1^{[\ell]}v_i)_{2r-\ell-s-1}q_i.
\tag{38}
\]
The zero binomial convention applies, and \(0\le s\le2r-1\). Then
\(\mathsf L_r(C)=\sum_s o_I(\mathcal W_{r,s}(C))\).
Its vacuum term is exactly
\[
\mathcal W_{r,0}(C)=\operatorname{Tr}(C)\mathbf1_Q=0.
\tag{39}
\]
All its remaining colored zero modes annihilate the vacuum, and their dual vacuum precompositions are zero. Hence the last one-chain in (36) is closed, but it is not discarded. Equations (36)–(38) give its full finite state/current labels instead of naming an unspecified unit cone.

Combining (6) and (36) gives the precise unweighted compatibility equation
\[
\boxed{
\mathcal A_r(C)
=d\mathsf U_r(C)
+h_r(C)+\widetilde h_r(C)
-\mathsf J_{\mathrm{col}}
(\mathsf L_r(C);\mathbf1^\flat;\mathbf1_S).
}
\tag{40}
\]
Thus an actual colored-unit comparison killing this cap-relocation class must supply a degree-two chain whose boundary is the last three explicitly labelled terms of (40). The skew identity of the ambient coevaluation does not make the two differently colored creator chains equal. Nor does (39) make their entire collision current zero.

With the actual fixed coefficient, the finite equation is equally explicit. Put
\(\mathcal A_r^{k}=M_kh_r(C)+M_{k^{\mathrm{ref}}}R_1h_r(C)\),
where each multiplication is at its prescribed original current slot. In the full raw current/Hasse/point/node source,
\[
\boxed{
\begin{aligned}
\mathcal A_r^k={}&D\bigl(M_{k^{\mathrm{ref}}}\mathsf U_r(C)\bigr)
+M_kh_r(C)+M_{k^{\mathrm{ref}}}\widetilde h_r(C)\\
&-M_{k^{\mathrm{ref}}}\mathsf J_{\mathrm{col}}
(\mathsf L_r(C);\mathbf1^\flat;\mathbf1_S)
-[D,M_{k^{\mathrm{ref}}}]\mathsf U_r(C).
\end{aligned}}
\tag{41}
\]
The coefficient commutator in (41) is the original finite sum of current residues, Hasse derivatives, point-action faces, Čech overlaps, and node endpoints. Its actual modes at the retained poles are obtained from (32); its reflected scalar jets begin with (29). The additional completion faces supplied by the selected cycle must be added on both sides of (41). This formula does not assert that \(\mathcal A_r^k\) alone is closed after meromorphic multiplication.

## The remaining selected compatibility is an explicit boundary equation

The maps (9), (24)–(27), and the parent's complete coefficient extraction give the finite endpoint observation of every displayed closed mode word. An extension to the full current source must still respect (18), (21), (36), and (41), rather than assigning those cycles the identity-coevaluation value.

The obstruction is visible already in the actual inserted symmetric creator pair. For \(M=CS_u\), define
\[
h_r^{\mathrm{sym}}(M)=\frac12\bigl(h_r(M)+R_1h_r(M)\bigr).
\]
Its literal boundary is
\[
\boxed{
dh_r^{\mathrm{sym}}(CS_u)
=\Omega_r\left(\frac{CS_u+S_uC}{2}\right)
-\operatorname{Tr}(CS_u)c_0.
}
\tag{42}
\]
The notation in (42) identifies the endpoint orientations in the same original mixed tensor module; the two one-chains remain a creator and an annihilator. At \(r=n\), an integral extension \(F\) of the finite pushout to this particular current generator must satisfy
\[
\boxed{
12F_1\bigl(h_n^{\mathrm{sym}}(CS_u)\bigr)
=\operatorname{Tr}_{P_n}(CS_u).
}
\tag{43}
\]
The vacuum has zero weight-two conformal projection, but its original endpoint in (42) has not been removed. Equation (43) is the concrete scalar chain-map compatibility; the full state map also keeps the primary state in (27), and the original outer coefficient is evaluated by the parent's formula. No divisibility of this trace is assumed.

For the uninserted skew cycle, the corresponding endpoint value is zero, so any such integral chain extension sends its degree-one scalar component to zero. This is not an evaluation of the entire cap-relocation or cubic period: the extension through the explicit colored collision (37) and the coefficient commutator in (41) is precisely the additional datum required.

The new finite outputs are therefore an actual cancellation for the commutator cycles (19), the complete two-current boundary (21), the explicit coefficient/closing-word map (23)–(26) for the surviving vacuum-annihilating row, and the colored-unit boundary (36)–(41). The remaining rows are concrete original mode words and original dual states, with their selected symmetric endpoint states retained. No complete selected cancellation, no nonzero value of \(\gamma_z\), and no universal divisor has been established by this calculation.

## The explicit weight-two colored collision column

The colored collision (38) admits a further finite computation. Allow an actual closed mark \(M\) on \(P_r\), retaining its order, and write
\[
\begin{aligned}
\mathcal W_{r,2}(M)
={}&(-1)^r\sum_i\sum_{\ell=0}^{r}
\binom{2r-\ell-1}{2}
(L_1^{[\ell]}Mf_i)_{2r-\ell-3}q_i,\\
\mathcal W_{r,1}(M)
={}&(-1)^r\sum_i\sum_{\ell=0}^{r}
(2r-\ell-1)
(L_1^{[\ell]}Mf_i)_{2r-\ell-2}q_i.
\end{aligned}
\tag{44}
\]
These are the actual state columns of (37); no identity coevaluation has replaced \(M\). The \(r=0\) row of the present skew comparison is zero.

For an original weight-two test state \(a\), define the finite mode operator
\[
\boxed{
\begin{aligned}
\mathscr K_r(a)
&=\sum_{h=0}^{2}c_h
\sum_{j=0}^{r}(-1)^j
T^{[j]}a_{j+1-h}L_1^{[h]}\big|_{P_r},\\
(c_0,c_1,c_2)
&=\left(\binom{2r-1}{2},-(2r-2),1\right).
\end{aligned}}
\tag{45}
\]
Every term preserves the retained grade, with all its intermediate grades and divided operators present. Full original adjunction and skew symmetry give the exact functional
\[
\boxed{
B(a,\mathcal W_{r,2}(M))
=\operatorname{Tr}_{P_r}(M\mathscr K_r(a)).
}
\tag{46}
\]

Here is the finite coefficient calculation proving (46). Moving a mode in (44) across the original form, and combining divided \(L_1\) operators, gives the index \(h=\ell+t\) with coefficient \(\binom h\ell\). Skew symmetry then produces \(T^{[j]}a_{j+1-h}L_1^{[h]}\). Its \(\ell\)-sum is
\[
\sum_{\ell=0}^{h}(-1)^{h-\ell}
\binom h\ell\binom{2r-\ell-1}{2}
=
\begin{cases}
\binom{2r-1}{2},&h=0,\\
-(2r-2),&h=1,\\
1,&h=2,\\
0,&h>2.
\end{cases}
\tag{47}
\]
This is a finite difference of an actual degree-two integer polynomial. It introduces no factorial denominator. Terms with \(h>r\) already vanish on \(P_r\).

The weight-one column has the equally explicit current-test operator
\[
\boxed{
\begin{aligned}
\mathscr J_r(u)
={}&-(2r-1)\sum_{j=0}^{r}(-1)^jT^{[j]}u_j\\
&+\sum_{j=0}^{r}(-1)^jT^{[j]}u_{j-1}L_1,\\
B(u,\mathcal W_{r,1}(M))
={}&\operatorname{Tr}_{P_r}(M\mathscr J_r(u)).
\end{aligned}}
\tag{48}
\]
Its derivation uses the degree-one finite difference of \(2r-\ell-1\), with the current's original minus adjoint sign.

## The required translation row is retained

The weight-two plus half-translation convention of the original \(\Phi^+\) gives the literal completed column
\[
\widehat{\mathcal W}_{r,2}(M)
=\mathcal W_{r,2}(M)+\tfrac12T\mathcal W_{r,1}(M).
\tag{49}
\]
For this new collision column, one must not assume the separate trace-state identity \(L_1\Phi_{r,2}=-\Phi_{r,1}\). Its actual correction is the original current-dual state
\[
\Delta_{r,1}(M)
=L_1\mathcal W_{r,2}(M)+\mathcal W_{r,1}(M),
\]
with the finite test formula
\[
\boxed{
B(u,\Delta_{r,1}(M))
=\operatorname{Tr}_{P_r}
M\bigl(\mathscr K_r(Tu)+\mathscr J_r(u)\bigr).
}
\tag{50}
\]
In (45), the translated current is completely explicit through
\[
(Tu)_{j+1-h}=-(j+1-h)u_{j-h}.
\]
Thus (50) introduces no unspecified state or mode action.

The actual quasiprimary column used by the same original conformal pushout is
\[
\boxed{
\begin{aligned}
\mathcal W_{r,2}^{\mathrm{qp}}(M)
&=\widehat{\mathcal W}_{r,2}(M)
-\tfrac12T\Delta_{r,1}(M)\\
&=\mathcal W_{r,2}(M)
-\tfrac12TL_1\mathcal W_{r,2}(M).
\end{aligned}}
\tag{51}
\]
It satisfies \(L_1\mathcal W_{r,2}^{\mathrm{qp}}=0\), using \(L_1T=2\) on the original current space. The subtracted translation-current row is retained in the full source. The map in (51) is precisely the original weight-two quasiprimary projection \(1-TL_1/2\); on the original opposite-OPE column it produces \(\Phi^+\). It does not assert that the new collision state equals \(\Phi_r^+\Omega_r(M)\).

For a general weight-two test, equations (46), (48), and (50) give both full completed states. For the conformal test \(a=\omega\), every translation-current correction pairs to zero because \(L_1\omega=0\). Therefore the conformal coefficient below is unambiguous before deleting any current row.

## An original Virasoro–Hasse trace for the colored pushout

Define the actual degree-preserving operator
\[
\boxed{
\mathscr O_r=\mathscr K_r(\omega)
=\sum_{h=0}^{2}c_h\sum_{j=0}^{r}(-1)^j
T^{[j]}L_{j-h}L_1^{[h]}\big|_{P_r}.
}
\tag{52}
\]
Then all three columns (44), (49), and (51) have the same exact conformal coefficient
\[
\boxed{
t_r(M):=B(\omega,\mathcal W_{r,2}^{\mathrm{qp}}(M))
=\operatorname{Tr}_{P_r}(M\mathscr O_r).
}
\tag{53}
\]
This uses the original physical dual once, and all terms of \(\mathscr O_r\) are actual primal Virasoro modes and Hasse operators. It is not \(\operatorname{Tr}M\).

The full adjoint is
\[
\mathscr O_r^\dagger
=\sum_{h=0}^{2}c_h\sum_{j=0}^{r}(-1)^j
T^{[h]}L_{h-j}L_1^{[j]}\big|_{P_r}.
\tag{54}
\]
For the actual skew mark \(C\), only the explicit odd part contributes:
\[
\boxed{
t_r(C)=\operatorname{Tr}_{P_r}(C\mathscr O_r^-),
\qquad
\mathscr O_r^-=(\mathscr O_r-\mathscr O_r^\dagger)/2.
}
\tag{55}
\]
Thus the bare skewness of \(C\) does not make this colored collision column vanish merely because the original bare endpoint \(\Phi_r^+\Omega_r(C)\) was zero.

For an actual closing word \(W\) inserted on the primal output, the retained order is \(M=WC\). Equations (53)–(55) give
\[
\boxed{
t_r(WC)
=\operatorname{Tr}_{P_r}(C\mathscr O_rW)
=\operatorname{Tr}_{P_r}
\left(C\,\frac{\mathscr O_rW-W^\dagger\mathscr O_r^\dagger}{2}\right).
}
\tag{56}
\]
If the actual source instead inserts \(M=CW\), its word is \(CW\mathscr O_r\), with odd operator \((W\mathscr O_r-\mathscr O_r^\dagger W^\dagger)/2\). These are different state columns. The trace rotation in (56) does not authorize changing their original OPE or cap placement.

## Bounded simplification of the skew operator

The finite expression has an exact symbolic reduction. Put
\(b_0=\binom{2r-1}{2}\), \(b_1=2r-2\). The terms with \(j,h\le2\) in (54) cancel in pairs except the indicated second-mode commutator. The terms \(j=r\) vanish because their intermediate state is vacuum and \(T^{[r]}\mathbf1=0\), together with the adjoint identity. Hence
\[
\boxed{
\begin{aligned}
\mathscr O_r^-={}&
\frac{r(2r-3)}2
\bigl(T^{[2]}L_2-L_{-2}L_1^{[2]}\bigr)\\
&+\frac12\sum_{j=3}^{r-1}(-1)^j\Bigl[
b_0\bigl(T^{[j]}L_j-L_{-j}L_1^{[j]}\bigr)\\
&\hspace{16mm}-b_1\bigl(T^{[j]}L_{j-1}L_1
-TL_{1-j}L_1^{[j]}\bigr)\\
&\hspace{16mm}+\bigl(T^{[j]}L_{j-2}L_1^{[2]}
-T^{[2]}L_{2-j}L_1^{[j]}\bigr)
\Bigr]\big|_{P_r}.
\end{aligned}}
\tag{57}
\]
The empty-sum convention applies. This is an identity of the actual restricted operators, with no quotient of the original mode algebra.

In the first three grades the resulting bounded simplifications are
\[
\boxed{
\mathscr O_1=0,
\qquad
\mathscr O_2=6I-3TL_1,
\qquad
\mathscr O_3^-=\frac92
\bigl(T^{[2]}L_2-L_{-2}L_1^{[2]}\bigr)\big|_{P_3}.
}
\tag{58}
\]
Thus the bare skew-colored conformal coefficient is zero in grades one and two, and has the displayed factor nine in grade three. These conclusions concern this exact row and its original coefficient lattice; a further insertion \(W\) uses (56), and a separated \(1/27\) remains unchanged.

There is no common factor three in the general finite-difference coefficients. Already the exact grade-four operator is
\[
\begin{aligned}
\mathscr O_4^-={}&10
\bigl(T^{[2]}L_2-L_{-2}L_1^{[2]}\bigr)\\
&-\frac{21}{2}
\bigl(T^{[3]}L_3-L_{-3}L_1^{[3]}\bigr)\\
&+3\bigl(T^{[3]}L_2L_1-TL_{-2}L_1^{[3]}\bigr)
\quad\text{on }P_4.
\end{aligned}
\tag{59}
\]
The third bracket in the \(j=3\) line of (57) cancels by the exact divided-operator identities. Thus (59) leaves a unit coefficient on the first skew operator. This is a symbolic mode obstruction, not a family example or a nonvanishing claim for the original witness trace. Any further three-divisibility would have to use an additional actual relation on that trace; it does not follow from the finite-difference coefficients alone.

## The normalized finite selected value of this column

On the original one-dual-leg lattice, \(t_r(M)\in R\) for an actual integral mark. The same original map (8) sends the completed weight-two column to
\[
\boxed{
j_0\bigl(\mathcal W_{r,2}^{\mathrm{qp}}(M)\bigr)
=\frac{t_r(M)}n,
\qquad
\frac{t_r(M)}n[e]
\longmapsto
\left[\frac D{12}t_r(M)\right],
\qquad
\beta_3=\left[\frac D4t_r(M)\right].
}
\tag{60}
\]
The original raw trace normalization is used here. For \(M=C\) insert (55); for the actual closing word insert (56). These are the concrete finite colored-column values requested in the unit-propagation comparison. A fractional point coefficient is composed in its original place and is not declared integral by (60).

The full primary remainder of this column is also specified:
\[
p_{r,M}^{\mathrm{unit}}
=\mathcal W_{r,2}^{\mathrm{qp}}(M)
-\frac{t_r(M)}{12n}\omega.
\tag{61}
\]
It is a weight-two primary state in the original dual module. The original coefficient powers evaluate its trace at their actual shifted outer grades, by the [complete raw coefficient map](complete-reflected-period-map.md#the-complete-finite-coefficient-evaluation). The translation-current correction (50) remains in the current source; its unmarked one-point trace is zero, but it is not removed before further marked endpoint operations.

Equations (44)–(61) compute the actual weight-two/current column of the finite colored collision (37), rather than assigning \(\operatorname{Tr}C\) to that entire operator. They provide its normalized state-column pushout and explicit residual mode-word traces. The comparison of all colored zero-mode current rows with the original selected period still uses the finite source equation (41); this appended calculation does not turn an endpoint computation into an unproved full current nullhomotopy.
