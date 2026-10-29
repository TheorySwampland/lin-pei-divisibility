# The full holomorphic witness on the marked return

The full fixed holomorphic witness acts on the complete branch-mark return through an actual chain in the original one-selected-leg domain. Translating the right inputs repairs their coefficient domain automatically:
\[
Tv_s=\omega_0v_s\in I_\omega,\qquad Tv_s/12\in L_e.
\]
The resulting boundary retains the differentiated elliptic period, every other-mark action, and the node-label translation commutator. No cancellation of the holomorphic clearing scalar is used.

Combining that chain with the completed global divided-current transfer gives one exact source equation for the selected \(A_{\rm Vir}/3\) column and its original vacuum contact. Its original normalized trace is explicit below. The remaining task is to prove that the complete correction has the required trace; no such cancellation is proved here.

This fourteenth-batch note and its companion [marked witness chain](marked-witness-chain.md) are author derivations awaiting independent review. The completed source and trace identities are inputs, not re-audited. Geometric \(\alpha_{\rm geom}\) is distinguished throughout from the holomorphic clearing scalar \(\gamma\).

## The complete original branch source

Retain
\[
e=\omega/12,\qquad
L_e=S+\frac1{12}I_\omega,\qquad
A_{\rm Vir}=L_{-2}^2 1.
\tag{1}
\]
On the fixed elliptic normalization component, let \(\mathcal B_i\), \(i=\pm\), be the literal creation residues of the translated divided-center section \(z^5\eta\,d_3\), with every frame, density, and Hasse term retained. Let \(W_i\) be the original invariant-vector current action at the corresponding branch mark. The completed construction proves
\[
b_i=W_i\mathcal B_i\in S.
\tag{2}
\]
These states are not replaced by scalars or their one-point traces.

Let \(\mathcal B=S^{\otimes3}\) be the full primal branch module, and write \(\mathbf b_i\in\mathcal B\) for the tensor with \(b_i\) at its actual mark and vacua elsewhere. The marked source is
\[
\boxed{\quad
J_{\rm RET}=2\sum_{i=\pm}\mathbf b_i\otimes Te
\in\mathcal B\otimes L_e.
\quad}
\tag{3}
\]
This notation denotes a source state, not its scalar observation.

The [completed divided-current relation](normal-divided-current-relation.md#the-literal-other-mark-creation-terms) supplies an actual chain \(Z_{\rm div}\) with
\[
\boxed{\quad
dZ_{\rm div}
=\iota_O\!\left(c_*A_{\rm Vir}/3+\kappa_*1\right)
-J_{\rm RET},
\quad}
\tag{4}
\]
where
\[
c_*=40(3n+2),\qquad
v_*=6(252n+31),\qquad
\chi_B=32n(756n+253),
\]
\[
\boxed{\kappa_*=\chi_B-16nv_*=5120n.}
\tag{5}
\]
The factor \(c_*\) is a unit above three. The scalar \(\kappa_*\) is an integral coefficient of the original vacuum; it is not a relative \(1/3\)-value and is not its numerator image.

Equation (4) is a fixed-normalization-component theorem. It is not an asserted extension of the translated current through the two-variable genus-two family.

## The fixed holomorphic witness and its actual current lifts

Retain the literal full-state relation
\[
W_\gamma=\sum_s[u_s,v_s],\qquad
d_\circ W_\gamma=\sum_su_s\circ v_s=\gamma\omega,
\qquad 0\ne\gamma\in R.
\tag{6}
\]
Every original inhomogeneous state component and the same clearing scalar remain.

Choose the actual global current lifts \(\Gamma_s\) used by the complete elliptic transport. On the marked tensor module, write their full action as
\[
\rho(\Gamma_s)=A_s\otimes1+1\otimes a_s.
\tag{7}
\]
Here \(a_s\) is the complete node operator. The operator \(A_s\) acts on the entire branch tensor \(\mathcal B\), including any original lower-state or vacuum-mark action. Neither operator is a zero-mode truncation.

Let
\[
C_s=\sum_{j=0}^{h_s}\binom{h_s}{j}(u_s)_{j-2},
\qquad h_s=\operatorname{wt}u_s,\qquad
P_s=a_s-C_s.
\]
The complete elliptic correction is
\[
\boxed{\quad
\mathcal R_\gamma=\sum_sP_sv_s,
\qquad
\sum_sa_sv_s=\gamma\omega+\mathcal R_\gamma.
\quad}
\tag{8}
\]
Thus the period and coordinate correction is attached to the actual global current, rather than inferred from a bare circle equality.

## An intrinsic chain for every fixed witness

For every original \(\mathbf b\in\mathcal B\), define
\[
\boxed{\quad
H_\gamma^T(\mathbf b)
=\sum_s[\Gamma_s;\mathbf b\otimes Tv_s/12].
\quad}
\tag{9}
\]
This chain exists in the original one-\(L_e\)-leg current domain for every fixed witness. The reason is the literal identity \(Tv_s=\omega_0v_s\in I_\omega\). No condition \(v_s/3\in L_e\) is imposed.

Acting by the actual currents gives
\[
\begin{aligned}
dH_\gamma^T(\mathbf b)
={}&\gamma\,\mathbf b\otimes Te
+\mathbf b\otimes T\mathcal R_\gamma/12\\
&+\sum_sA_s\mathbf b\otimes Tv_s/12
-\sum_s\mathbf b\otimes[T,a_s]v_s/12.
\end{aligned}
\tag{10}
\]
Every term belongs to the same intrinsic domain. In particular,
\[
[T,a_s]v_s=T(a_sv_s)-a_s(Tv_s)\in I_\omega.
\tag{11}
\]
The first term is in the conformal ideal because it is a translation; the second is in it because the actual state modes preserve that ideal.

This repairs the coefficient-domain problem for the translated marked input. It does not make node translation an endomorphism of the outgoing-current complex. The last line of (10) records exactly the missing node-label commutation and the full branch action.

## The full return chain and its three corrections

Apply (9) to both actual states \(\mathbf b_i\), and set
\[
H_{\gamma,\rm RET}=2\sum_{i=\pm}H_\gamma^T(\mathbf b_i).
\tag{12}
\]
Define the actual finite source columns
\[
\begin{aligned}
\mathcal P_\gamma
&=2\sum_i\mathbf b_i\otimes T\mathcal R_\gamma/12,\\
\mathcal X_\gamma
&=2\sum_{i,s}A_s\mathbf b_i\otimes Tv_s/12,\\
\mathcal C_\gamma
&=2\sum_{i,s}\mathbf b_i\otimes[T,a_s]v_s/12.
\end{aligned}
\tag{13}
\]
The first is the differentiated elliptic period. The second is the complete other-mark action. The third is the actual node-label translation contact.

The resulting full marked relation is
\[
\boxed{\quad
dH_{\gamma,\rm RET}
=\gamma J_{\rm RET}
+\mathcal P_\gamma+\mathcal X_\gamma-\mathcal C_\gamma.
\quad}
\tag{14}
\]
This acts with the undivided witness on the entire return (3), including both branch marks. It is not obtained by first replacing the return with its scalar value.

Combining (14) with the actual global transfer (4) gives the named chain
\[
\mathcal Z_\gamma
=H_{\gamma,\rm RET}+\gamma Z_{\rm div},
\]
whose exact differential is
\[
\boxed{\quad
d\mathcal Z_\gamma
=\iota_O\!\left(c_*\gamma A_{\rm Vir}/3+\gamma\kappa_*1\right)
+\mathcal P_\gamma+\mathcal X_\gamma-\mathcal C_\gamma.
\quad}
\tag{15}
\]
Both the original conductor and the original vacuum remain in this equation.

## A direct finite form of the node correction

The translation contact can be assembled directly from the literal witness:
\[
\boxed{\quad
\mathcal A_\gamma^{\rm tr}
=\sum_s[T,C_s]v_s
=-\sum_s\sum_{j=0}^{h_s}
(j-2)\binom{h_s}{j}(u_s)_{j-3}v_s.
\quad}
\tag{16}
\]
It belongs to \(I_\omega\). It is not the single state \(A_{\rm Vir}\).

Put
\[
\mathcal R_\gamma^T=\sum_sP_sTv_s.
\]
Then
\[
T\mathcal R_\gamma-\sum_s[T,P_s]v_s
=\mathcal R_\gamma^T,
\]
and (14) can equivalently be written
\[
dH_{\gamma,\rm RET}
=\gamma J_{\rm RET}
+2\sum_i\mathbf b_i\otimes
\frac{\mathcal R_\gamma^T-\mathcal A_\gamma^{\rm tr}}{12}
+\mathcal X_\gamma.
\tag{17}
\]
This form evaluates the complete elliptic correction on the translated right inputs. No homogeneous output component is removed.

A right vacuum input has \(Tv_s=0\), but its full contact in (16) need not vanish. Its contribution cancels only through the full original state relation, with the other rows retained.

There is also an exact state-level implementation:
\[
\gamma Te
=\sum_{s,j}\binom{h_s}{j}
\left[
(Tu_s/12)_{j-2}v_s
+(u_s)_{j-2}(Tv_s/12)
\right].
\tag{18}
\]
Each displayed product has exactly one actual selected leg. The [finite marked mode realization](marked-return-holomorphic-witness.md) expands both products with their complete upper and lower returns and every original intermediate grade. It does not replace a loop energy by the external critical grade.

## The original normalized trace equation

Let \(\epsilon\) be the original rational multipoint evaluator on the fixed normalization component, with the original physical cap and coordinates. Its primal restriction is integral, and it annihilates actual outgoing-current boundaries.

Before taking any relative quotient, (15) gives
\[
\boxed{\quad
c_*\gamma\,\epsilon(\iota_O(A_{\rm Vir}))/3
+\gamma\kappa_*\,\epsilon(\iota_O(1))
=
\epsilon(\mathcal C_\gamma-\mathcal P_\gamma-\mathcal X_\gamma).
\quad}
\tag{19}
\]
This is the full original trace equation. The coefficient \(\gamma\) is not cancelled.

Only after retaining (19) may one pass to the original relative evaluator and use
\[
\operatorname{num}_3:(3^{-1}R)/R\longrightarrow R/3R,
\qquad [u/3]\longmapsto u\bmod3R.
\tag{20}
\]
Include the first original elliptic vacuum evaluator when forming the separating observation. Denote this complete normalized relative map by \(\mathcal N\). Then
\[
\boxed{\quad
c_*\bar\gamma\,\mathcal N(\iota_O(\eta_A))
=
\mathcal N(\mathcal C_\gamma-\mathcal P_\gamma-\mathcal X_\gamma).
\quad}
\tag{21}
\]
The fixed-boundary primal vacuum term has disappeared only at this relative-evaluation stage. Its normal transport remains
\[
\nabla(\gamma\kappa_*1)=\gamma\kappa_*\nabla1
\tag{22}
\]
and must be retained before any later coefficient division or smoothing comparison.

Equation (21) controls the original target only if its complete right side is handled with the stated normalization. In particular, when \(\gamma\) is a nonunit, its reduction may be zero or a nonzero zero-divisor; neither situation authorizes cancellation.

## The weight-proportional trace and its limit

In the original graded coordinate used for the Zhu trace, a homogeneous state \(v_s\) of weight \(k_s\) satisfies
\[
o(Tv_s/12)=-\frac{k_s}{12}o(v_s).
\tag{23}
\]
Thus its individual zero-mode operator is integral above three when \(3\mid k_s\). This explains why the translated right-input chain can have better arithmetic behavior than an unshifted \(v_s/12\) insertion.

The full marked trace has shifted modes. If \(V_r=(v_s)_{k_s-1-r}\) is the energy-\(r\) mode, then the translated mode is
\[
(Tv_s/12)_{k_s-r}
=-\frac{k_s-r}{12}V_r.
\tag{24}
\]
At node energy \(-t\), the coefficient is \(-(k_s+t)/12\). The divisibility of \(k_s\) alone does not control that coefficient.

Moreover, after a change of local coordinate, (23) cannot be reused without the entire \(U(f)\) state action, mode kernel, and density. The actual \(a_s,P_s\) already include these data. Neither (23) nor primality of \(b_i\) makes all cross-actions in (13) integral after a further division.

## What integration by parts reintroduces

Let \(\mathsf D=J_{D_E}\) be the actual outgoing invariant-vector current, with node action
\[
a_{\mathsf D}=T+K_O
\]
and full branch action \(B_{\mathsf D}\). The positive node correction \(K_O\) is not zero on arbitrary witness inputs.

The [marked integration comparison](marked-return-trace.md#the-integration-by-parts-domain) has the exact two-current cell
\[
dQ_{\Gamma_s,\mathsf D}(m)
=[\Gamma_s;\rho(\mathsf D)m]
-[\mathsf D;\rho(\Gamma_s)m]
-[[\Gamma_s,\mathsf D];m].
\tag{25}
\]
It is a genuine enveloping relation included in a valid free resolution, not an assumption that a naive relative bar computes every Tor.

Taking
\[
m_{is}=\mathcal B_i\otimes Tv_s/12
\]
replaces the branch derivative \(b_i=W_i\mathcal B_i\) by this exact integration formula. Individual terms now have two selected legs. Their extra branch coefficient belongs to
\[
E_{e,\rm br}\otimes L_{e,\rm node}.
\tag{26}
\]
Only the complete sum recovers the original one-selected-leg chain.

Commuting the remaining node translation requires the further actual input
\[
\mathcal B_i\otimes v_s/12,
\]
whose additional domain class belongs to
\[
L_{e,\rm br}\otimes Q_\omega,
\qquad Q_\omega=S/(3S+I_\omega).
\tag{27}
\]
With the original quotient convention \(v/3\mapsto\bar v\), its representative is
\[
\mathcal B_i\otimes(v_s/4\bmod 3S+I_\omega).
\tag{28}
\]
Thus a proposed cancellation of \(\mathcal X_\gamma-\mathcal C_\gamma\) by integration by parts reintroduces two specified coefficient-domain corrections. The already intrinsic chain (12) does not remove them.

## The marked mixed-domain connecting row

Because the original branch module is \(R\)-flat, there is an exact sequence of actual current modules
\[
0\to \mathcal B\otimes L_e
\to \mathcal B\otimes\tfrac13S
\to \mathcal B\otimes Q_\omega
\to0.
\tag{29}
\]
For the untranslated witness chain
\[
H_\gamma^0(\mathbf b)
=\sum_s[\Gamma_s;\mathbf b\otimes v_s/12],
\]
the full quotient differential is
\[
d\overline H_\gamma^0(\mathbf b)
=
\overline{
\mathbf b\otimes\mathcal R_\gamma/12
+\sum_sA_s\mathbf b\otimes v_s/12}.
\tag{30}
\]
The zero ordinary circle differential on \(Q_\omega\) does not kill either the elliptic period or the other-mark term.

For an actual correction \(c_Q\) with the negative of (30) as its differential, choose its retained lift \(\widetilde c\). The domain connecting map gives
\[
\partial_{\rm dom}
[\overline H_\gamma^0+c_Q]
=
\left[
\gamma\mathbf b\otimes e
+\mathbf b\otimes\mathcal R_\gamma/12
+\sum_sA_s\mathbf b\otimes v_s/12
+d\widetilde c
\right].
\tag{31}
\]
Existence of the required marked correction is not inferred from the circle witness.

For any chosen one-chain \(h=\sum[\xi;m]\) in the larger coefficient module, translate its node coefficient and keep the exact defect
\[
t h=\sum[\xi;(1\otimes T)m],\qquad
\kappa_T(h)=\sum[1\otimes T,\rho(\xi)]m.
\]
Then
\[
\boxed{\quad
d(t h)=(1\otimes T)\,dh-\kappa_T(h).
\quad}
\tag{32}
\]
This is the common chain identity behind (14) and the translation of a mixed-domain connecting representative. It shows exactly which current-label correction remains if the domain primitive is changed.

## The normal class and the retained \(k/3\) component

The actual normal source has the primal current relation
\[
(g-1)h_1+z^2h_2=d k,
\tag{33}
\]
with the specified Cartan homotopy \(k\). Its selected coefficient lift is retained through
\[
0\to E_{\rm orb}\to
F_{\rm orb}=(\tfrac13\mathcal M)/\mathcal M
\to Q_{\rm orb}\to0.
\]
The literal residual chain \(k\) identifies canonically with \(k/3\) in \(C_1(F_{\rm orb})\), and
\[
\boxed{\quad
\partial_{\rm rel}[\overline{k/3}]
=(g-1)\eta_{h_1}+z^2\eta_{h_2}.
\quad}
\tag{34}
\]
An integral lift retains any primal lifting defect in the larger cone. No group action is divided inside characteristic three.

The translation identity (32) applies to any actual lifted comparison carrying this chain: translation of its connecting representative is accompanied by \(\kappa_T(k/3)\). Therefore the \(k/3\) component cannot be omitted when using integration by parts to simplify the marked witness corrections.

The fixed-normalization relation (15) may be multiplied by the geometric coefficient \(\alpha_{\rm geom}z^2\) in its boundary complex. Identifying that row with a relation in the actual genus-two source requires the genuine normal current/cap comparison. The current lifts at the normalization node are not automatically outgoing currents at the unmarked smoothing node. No constant elliptic trivialization or strong identity equation is inserted to bypass this issue.

When such a comparison is supplied, its image of (15) must retain the geometric factor, the undivided \(\gamma\), the differentiated period, the two marked domain corrections, (22), and the exact component (34). The full actual horizontal \(h_2\) column and its evaluator-kernel comparison with \(A_{\rm Vir}\) are also retained; they are not identified as literal states.

## The witness on the actual unit-only normal row

There is a direct normal source relation, separate from transporting the fixed translated current. Use the actual four-mark curve and its original current algebra. Write
\[
m=\eta_{\omega,+},\qquad
\Omega=\omega_0+\omega_1+\omega_{-1},\qquad
\Xi=\omega_1-\omega_{-1}.
\]
The [unit-only normal current construction](normal-current-tor-relation.md#an-explicit-primitive-for-the-normal-difference) supplies the actual absolute-current chain
\[
dH_{\rm norm}
=\alpha_{\rm geom}z^2\eta_{A_+}
-R_{\rm norm},
\]
\[
R_{\rm norm}
=(-\alpha_{\rm geom}+\alpha_{\rm geom}^2)
\bigl(\Omega m+z^2\Xi m+z^2m\bigr).
\tag{35}
\]
Its scalar-balancing bar terms remain in \(H_{\rm norm}\). Only the displayed geometric units have been inverted; neither \(z^2\) nor the orbit sum has been cancelled. The intrinsic selected-lattice lift also retains the primal vacuum term
\(-n\alpha_{\rm geom}^2z^2\,1^{\otimes4}\).

Put
\[
\mathbf c_{\rm norm}
=(-\alpha_{\rm geom}+\alpha_{\rm geom}^2)
(\Omega+z^2\Xi+z^2\,1_{\rm br}),
\qquad R_{\rm norm}=\mathbf c_{\rm norm}\otimes m.
\]
For a definite finite-jet construction, add a vacuum at the unmarked second-component quadratic branch section \(X=r(t)\). This section is fixed as a label by the actual \(C_3\)-action: it is the unique simple branch section specializing to the unmarked second-component root. The original normal current is regular there, so the extra vacuum contributes zero to (35).

The divisor of marks other than the plus mark now has positive degree on every special-fiber component. In a finite raw state filtration, choose genuine global currents \(\Gamma_s^N\) with the required finite Laurent jet at the plus mark and allow their compensating poles at all the other marks, including the added vacuum mark. [Serre vanishing for an ample twist](https://stacks.math.columbia.edu/tag/01XO), applied with the prescribed finite jet ideal, gives these actual lifts. The new-mark creation returns are included in their branch actions; they are not suppressed as vacuum insertions.

Insertion of that vacuum gives the canonical degree-zero propagation comparison with the original four-mark source. This is the smooth-mark propagation theorem, not a strong identity for the separating node; see [Griffin, §8.2](https://arxiv.org/html/2609.38376v1#S8.SS2). No equivalence of all higher derived terms is inferred. The equations below are first formed in the resulting five-mark current complex, with its actual vacuum-propagation comparison and any higher cone retained.

Include the complete \(C_3\)-orbit of these chosen current lifts when using the equivariant source. No equivariant splitting is obtained by averaging, and no factor of three is inverted.

Write its actual node and other-mark actions as
\[
\rho(\Gamma_s^N)=A_s^N\otimes1+1\otimes a_s^N,
\qquad
\sum_s a_s^Nv_s=\gamma\omega+\mathcal R_\gamma^N.
\tag{36}
\]
The correction \(\mathcal R_\gamma^N\) belongs to this actual normal family. It is not silently identified with the fixed elliptic correction \(\mathcal R_\gamma\).

In the original residual fractional module
\(F_{\rm orb}=(\tfrac13\mathcal M)/\mathcal M\), form
\[
G_\gamma^N
=\sum_s[\Gamma_s^N;
\mathbf c_{\rm norm}\otimes[v_s/3]].
\tag{37}
\]
Here \([v_s/3]\) is the canonical coefficient class in \(F_{\rm orb}\); no division is performed in the characteristic-three base. Its exact boundary is
\[
dG_\gamma^N
=\gamma R_{\rm norm}+\mathcal P_\gamma^N,
\]
\[
\mathcal P_\gamma^N
=\mathbf c_{\rm norm}\otimes[\mathcal R_\gamma^N/3]
+\sum_s A_s^N\mathbf c_{\rm norm}\otimes[v_s/3].
\tag{38}
\]
Thus the same undivided witness combines with the genuine normal primitive to give
\[
\boxed{\quad
d(\gamma H_{\rm norm}+G_\gamma^N)
=\gamma\alpha_{\rm geom}z^2\eta_{A_+}
+\mathcal P_\gamma^N
\quad\text{in }C(F_{\rm orb}).
\quad}
\tag{39}
\]
This is an actual normal current-chain equation in the vacuum-propagated source. Its degree-zero comparison preserves the original four-mark trace problem. It does not use a constant normalization-component trivialization or a scalar normal evaluator.

Its selected-domain content remains explicit. Projection to \(Q_{\rm orb}\) gives
\[
d\,\overline G_\gamma^N
=\overline{\mathcal P_\gamma^N}.
\tag{40}
\]
If a specified geometric correction \(c_Q^N\) has the negative of (40) as its differential, its retained lift gives the connecting representative
\[
\boxed{\quad
\partial_{\rm rel}
[\overline G_\gamma^N+c_Q^N]
=
[\gamma\alpha_{\rm geom}z^2\eta_{A_+}
+\mathcal P_\gamma^N+d\widetilde c^N].
\quad}
\tag{41}
\]
Existence or vanishing of that correction is not inferred. The actual \(k/3\) cycle from (34) is one specified current-domain component to compare with (40); it is not automatically the required filling. The original conductor, orbit return, and all period and branch terms remain.

The coefficient \(\eta_{A_+}\) is tied to its actual plus-mark coordinate. The original node-weight-four column is
\[
\widehat\eta_A=d^4\eta_{A_+}-d^2(q+t)m
\]
in the geometric convention of the normal source. Replacing it by \(\eta_{A_+}\) would discard a lower selected return. That coordinate bridge and the full horizontal \(h_2\) comparison must accompany any use of (39) for the original physical cap.

## The remaining original-trace cancellation

The new unconditional result is the intrinsic full-return chain (12) with boundary (14), and its exact combination (15) with the completed global divided-current transfer. Equations (19)–(21) are the resulting original trace relations.

No cancellation of the complete quantity
\[
\mathcal C_\gamma-\mathcal P_\gamma-\mathcal X_\gamma
\]
under the original normalized multipoint evaluator is proved. Its cross-actions are actual marked returns, not one-point traces of \(b_i\). Attempts to simplify them have the precise coefficient and current corrections (25)–(34).

A trace-level proof may be weaker than full current-class vanishing. It must nevertheless evaluate these complete corrections, with the same \(\gamma\) and original physical normalization, before it can establish the selected arithmetic conclusion.
