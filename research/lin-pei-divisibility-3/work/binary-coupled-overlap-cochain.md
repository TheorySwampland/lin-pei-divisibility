# The coupled quaternion coefficient cochain

Fifteenth-batch author derivation, 2026-10-28; bounded batch record, awaiting independent review. The [entry](../ENTRY.md) was reread in full. The task is the relation-level comparison of generator fillings in the original two-input coefficient/current source after the actual physical Hodge and node transport. The binary and mixed-characteristic geometry, the modulo-eight normalized positive-germ cancellation, the first and cubic scalar source rows, and the selected detector quotient are accepted inputs. They are not recalculated here. A full coupled current filling is not constructed; the exact remaining cochain is recorded below.

## Original source

The labels are retained from [q8-current-hasse-comparison.md](q8-current-hasse-comparison.md):
\[
e=\omega/12,\qquad L=L_e=S+\tfrac1{12}I_\omega,
\qquad C=[S\xrightarrow{i}L],\qquad C^{(2)}=[L\xrightarrow{12}L].
\]
The two physical inputs are distinguished as \(C_L\) and \(C_R\). The total homological degrees of \(C_L\otimes C_R\) are
\[
D_0=L_L\otimes L_R,\qquad
D_1=(S_L\otimes L_R)\oplus(L_L\otimes S_R),\qquad
D_2=S_L\otimes S_R.
\]
The differential on degree two is
\[
d(u_S\otimes v_S)=u_L\otimes v_S-u_S\otimes v_L.
\]
The original field map is
\[
\widetilde\mu_0(x\otimes y)=12Y(x,z)y,
\qquad
\widetilde\mu_1(u\otimes y,x\otimes v)=Y(u,z)y+Y(x,z)v.
\]
Its degree-one regular endpoint is retained. In particular
\(\widetilde\mu_1(\mathbf1_S\otimes v_L)=v\), while both target copies survive ordinary reduction modulo two. No perfect residual pairing, new integral vertex order, or scalar evaluator is supplied by this notation.

The full current envelope and a common collection of retained smooth vacuum marks are those of the actual geometric family; their derived coinvariant source is denoted \(\mathsf D\). The construction must carry the original coefficient complex into that source, rather than declaring a meromorphic node endpoint to be an outgoing-current boundary.

The residual geometric carrier is
\[
A_{\rm bin}=k[a,b,s]/(a^2,as,b^8,s^7).
\]
Before reduction, only the actual stable mixed-characteristic quotients
\(\mathscr B/(2^q,\mathfrak m^N,s^7)\), with \(\mathfrak m=(2,a,b,s)\), are used. The unchanged ideal defining \(A_{\rm bin}\) is not lifted modulo four.

## Retained mark and transport

The marked columns are
\[
q_b=\mathcal C_4(b)/2\in L,\qquad x_b=4q_b\in S,
\qquad \widehat H_3=\nabla_b^3\mathbf1/12\in L,
\qquad y_b=4\widehat H_3\in S.
\]
The specified opposite marks on the original coevaluation realize
\(\epsilon^4q_b\) and \(\epsilon^6\widehat H_3\), as established in [binary-higher-physical-cap.md](binary-higher-physical-cap.md). They are not unmarked normal-four or normal-six coefficients.

The actual new-to-old transport has \(s'=sT\), Hodge factor \(M^{-12n}\), and both node germs
\[
u_{\rm old}=u\chi,\qquad v_{\rm old}=v/(T\chi).
\]
An already-contracted normal-degree-\(j\) column therefore has factor \(K_j=T^jM^{-12n}\). The weighted adjoint of the left physical germ and the right physical action remain separate until composed by the marked field map.

The known parameter-face filling is
\[
P_r=r s^6\mathbf1_{S,L}\otimes\Delta_b^3\widehat H_{3,R},
\qquad
dP_r=r s^6\mathbf1_{L,L}\otimes\Delta_b^3\widehat H_{3,R},
\]
with its literal endpoint
\[
\widetilde\mu_1(P_r)=r s^6\Delta_b^3\widehat H_3.
\]
This is a degree-one group-cochain endpoint, not an unmarked degree-zero top row in the selected detector kernel.

## The quaternion composition convention

Use pullback operators on the original boundary coordinates:
\[
g_{r,\eta}(x)=x+r,\qquad
g_{r,\eta}(y)=y+r^2x+\eta,
\qquad \eta^2+\eta=r^3.
\]
Then direct composition, in the order used for semilinear source operators, gives
\[
\boxed{
g_{r,\eta}g_{t,\xi}=g_{r+t,\,\eta+\xi+rt^2}.
}
\tag{1}
\]
Put \(z=g_{0,1}\). Choose a fixed \(\zeta\in\mathbb F_4\) with \(\zeta^2+\zeta+1=0\), let \(\eta(0)=0\), and let \(\eta(r)=\zeta\) for \(r\ne0\). For the section \(g_r=g_{r,\eta(r)}\),
\[
g_rg_t=z^{\nu(r,t)}g_{r+t},\qquad
\nu(r,t)=\eta(r)+\eta(t)+rt^2+\eta(r+t)\in\mathbb F_2.
\tag{2}
\]
In particular \(g_r^2=z\) for nonzero \(r\), and \(g_rg_t=z g_tg_r\) for distinct nonzero \(r,t\). This fixes the product labels; changing from pullback composition to point-map composition reverses the mixed term in (1).

The actual lifted maps obey these relations as maps between the moved charts. Their action on the original two-leg current source, when defined, is denoted \(G_g\). Every product below includes the coefficient pullback to the intermediate chart. It is not multiplication of fixed matrices evaluated at \(a=0\).

## The actual relation cochain

Let \(X\in\mathsf D_0\) be a specified original marked source column, and suppose an assembled physical generator filling \(H_g\in\mathsf D_1\) has the literal boundary
\[
dH_g=G_gX-X.
\tag{3}
\]
No independent scalar equality is substituted for (3). Its relation cochain is the explicit original-source element
\[
\boxed{Z(g,h)=H_g+G_gH_h-H_{gh}.}
\tag{4}
\]
Strict geometric composition gives \(dZ(g,h)=0\). A coherent extension requires an actual degree-two column \(B(g,h)\) with
\[
dB(g,h)=Z(g,h).
\tag{5}
\]
The two required families are therefore
\[
\boxed{Z(g_r,g_r)=H_r+G_rH_r-H_z,}
\tag{6}
\]
\[
\boxed{Z(g_r,g_t)=H_r+G_rH_t-H_{z^{\nu(r,t)}g_{r+t}}.}
\tag{7}
\]
The final term in (7) is an actual central-composite filling, not \(H_{r+t}\) by convention. If it is expressed using \(H_z\) and \(G_zH_{r+t}\), their own pair homotopy is retained.

The relation cochain obeys the exact group identity
\[
G_gZ(h,k)-Z(gh,k)+Z(g,hk)-Z(g,h)=0.
\tag{8}
\]
Thus a proposed \(B\) has a degree-two next-coherence cycle obtained by the same alternating expression. It must be kept unless an actual degree-three filling is supplied. The separated first-mark homotopies in [q8-current-hasse-comparison.md](q8-current-hasse-comparison.md) supply such coherence on their stated finite complex; they do not establish (5) for the complete physical two-leg source.

Here is the precise effect of an opposite-leg transfer. For an actual primal column \(x_g\in S_R\), put
\[
j_L(v)=\mathbf1_{S,L}\otimes v_L,\qquad
j_R(x)=\mathbf1_{L,L}\otimes x_S,\qquad
k(x)=\mathbf1_{S,L}\otimes x_S.
\]
Then
\[
dk(x)=j_R(x)-j_L(x).
\tag{9}
\]
Replacing \(H_g\) by \(H_g+dk(x_g)\) changes (4) by exactly
\[
d\bigl(k(x_g)+G_gk(x_h)-k(x_{gh})\bigr).
\tag{10}
\]
This constructs its relation homotopy. It does not alter the regular degree-one endpoint, because
\[
\widetilde\mu_1j_L(x)=\widetilde\mu_1j_R(x)=x.
\tag{11}
\]
Equations (9)–(11) are a coherent source operation. They cannot remove a nonzero regular target cochain by relocating its source leg.

## The sixth endpoint on a generator square

Put
\[
\Theta=s^6\Delta_b^3\widehat H_3(b).
\]
At normal order six the right boundary germ and right parameter are unchanged. Consequently the actual transport of this already-contracted marked endpoint is
\[
G_g\Theta=K_{6,g}(a)\Theta,\qquad
K_{6,g}(a)=u_g(a)^{12n+6}.
\tag{12}
\]
This is the endpoint transport in the cochain comparison. It is not an additional \(K_6\) contribution to the generator return on \(s^4q_b\), where \(K_4\) already occurs.

The central boundary has \(u_z=-1\), so \(K_{6,z}=1\). The actual square relation therefore gives
\[
\boxed{K_{6,r}(a)\,g_r^*K_{6,r}(a)=1.}
\tag{13}
\]
At the source \(a=0\), the accepted value is
\[
k_6=-3^{2n+1},\qquad a_r=2cr^2,\qquad c^3=3.
\]
The multiplier of the second step, evaluated at that moved source, is \(k_6^{-1}\). Reusing \(k_6\) at both steps creates the artificial factor \(3^{4n+2}\). Equation (13) is a direct consequence of the actual groupoid composition, without any new geometric jet calculation.

On the residual finite carrier, \(K_{6,g}=1\), and the quotient label \(r(g)\in\mathbb F_4\) is additive. The previously constructed parameter subcochain
\[
P_g=j_L(r(g)\Theta)
\]
therefore satisfies
\[
\boxed{P_g+G_gP_h-P_{gh}=0\pmod2.}
\tag{14}
\]
In particular its residual square and product relations are coherent, while \(\widetilde\mu_1(P_g)=r(g)\Theta\) remains a regular degree-one endpoint.

There is a concrete coupled cochain before reduction. Take the specified Teichmüller lift \([r]\in W(\mathbb F_4)\), and form the original-source column
\[
\mathcal P_g=j_L([r(g)]\Theta).
\]
This is a candidate integral lift of the parameter *subcochain*, not an assertion that it fills the complete integral physical defect. Its exact group coboundary at normal order six is
\[
\boxed{
\mathcal C(g,h)
=j_L\!\left(\bigl([r(g)]+K_{6,g}(a)[r(h)]-[r(gh)]\bigr)\Theta\right).
}
\tag{15}
\]
The full CM order and the moved-chart pullback are retained in this formula. In particular \((K_{6,g}(a)-1)/4\) is not declared integral on the whole order merely because its value at \(a=0\) is integral.

On the source \(a=0\), write
\[
\kappa_6=(k_6-1)/4,\qquad y_b=4\widehat H_3\in S.
\]
For a noncentral first factor, (15) has the following explicit original state coefficients:
\[
\boxed{
\mathcal C(g_r,g_r)
=j_L\!\left(s^6\Delta_b^3\left(2[r]\widehat H_3+
\kappa_6[r]y_b\right)\right),
}
\tag{16}
\]
and for distinct nonzero \(r,t\), with \(v=r+t\) in \(\mathbb F_4\),
\[
\boxed{
\mathcal C(g_r,g_t)
=j_L\!\left(s^6\Delta_b^3\left(-2[v]\widehat H_3+
\kappa_6[t]y_b\right)\right).
}
\tag{17}
\]
Indeed the three nonzero Teichmüller units sum to zero, so \([r]+[t]-[r+t]=-2[r+t]\) in the distinct case. The square uses \(r(g_r^2)=0\). The same quotient label is used for either central lift of a noncentral element.

The \(y_b\) part has the actual degree-two relocation (9), with the coefficient in (16) or (17). The remaining \(2\widehat H_3\) is its original coefficient class of order at most two in \(L/S\). It is not asserted nonzero; it is also not known to be primal solely from \(4\widehat H_3\in S\). Both pieces have the literal regular field endpoints displayed inside \(j_L\).

Thus the integral parameter face already gives a specified relation-level row which the other physical faces must compensate. If the assembled full filling is \(H_g=\mathcal P_g+J_g\), its remaining square and product cochains are exactly
\[
\boxed{Z(g,h)=\mathcal C(g,h)+J_g+G_gJ_h-J_{gh}.}
\tag{18}
\]
The separate summand \(\mathcal C\) need not be an internal cycle, since the parameter face alone is not the full integral geometric defect. It cannot be treated as an independent obstruction or independently set to zero. Formula (18), together with the explicit source row (15)–(17), is the coupled relation that requires filling.

## The mixed contact in a compressed marked output

There is a second explicit relation-level term which is lost if the two marked physical legs are first collapsed to a single state operator. Denote the transported weighted left adjoint by \(A_g\), the right state transport by \(B_g\), and the single retained scalar frame factor by \(K_g\). All operators in the following identity are compared in the same physical frames, with the intermediate normal parameter inserted before adjunction. Right transport composes in its original order, while adjunction reverses the left order:
\[
B_{gh}=B_g(g^*B_h),\qquad
A_{gh}=(g^*A_h)A_g.
\tag{19}
\]
Consequently the compressed rule \(W_g=K_gB_gA_g\) has the exact algebraic composition defect
\[
\boxed{
W_g(g^*W_h)-W_{gh}
=K_{gh}B_g\,[A_g,(g^*B_h)(g^*A_h)].
}
\tag{20}
\]
Equation (20) is a defect of that compression. The original tensor/mark action itself is not assigned this defect. Transporting the mark by its actual conjugation, or retaining both tensor legs, supplies the appropriate comparison domain. One cannot iterate \(W_g\) as though it were already that action.

The first coefficient of (20) is concrete in the present source. The accepted residual weighted left action and actual elliptic point translation have
\[
A_{g_r}=1+r^2sT+O(s^2),\qquad
B_{g_t}=1+t^2s\mathscr D_b+O(s^2)
\quad\pmod2,
\]
where the elliptic current from [binary-marked-current-substitution.md](binary-marked-current-substitution.md) is
\[
\mathscr D_b=\operatorname{Res}_q(1-bq-2w_b(q))Y(\omega,q)\,dq,
\qquad w_b(q)(1-bq-w_b(q))=q^3.
\]
The original Virasoro translation law gives
\[
[T,\mathscr D_b]
=\operatorname{Res}_q\bigl(b+2w_b'(q)\bigr)Y(\omega,q)\,dq
\equiv bT\pmod2.
\tag{21}
\]
Thus, on the retained normal-four marked input, the leading mixed contact from (20) is the original state column
\[
\boxed{r^2t^2b\,s^6Tq_b\pmod{(2L,s^7)}.}
\tag{22}
\]
It has the literal coefficient-cone lift and regular target endpoint
\[
\boxed{
\mathcal M(r,t)=j_L(r^2t^2b\,s^6Tq_b),\qquad
\widetilde\mu_1\mathcal M(r,t)=r^2t^2b\,s^6Tq_b.
}
\tag{23}
\]
This is a coupled mark/current term, not a scalar normal-six addition. It is not removed by the selected detector quotient. Nor is it asserted to survive after the complete original two-leg mark conjugation is inserted: equation (23) identifies the term that such a comparison has to carry.

The available full-curve current
\[
V=x^{-1}\bigl((2y+h)\partial_x+(3x^2-h'y)\partial_y\bigr)
\]
has right translation coefficient \(s\mathscr D_b\), with its original opposite-node and auxiliary marked endpoints. Its use in a filling of (22) must retain those endpoints. Replacing it by an unscaled node translation, or by the separated right invariant current alone, does not construct the required current homotopy.

## The remaining coupled source

The achieved relation-level operations are the actual quaternion label law (1)–(2), the coherent opposite-leg relocation (9)–(11), the moved-CM square constraint (13), the strict residual parameter cocycle (14), and the explicit integral parameter relation cochain (15)–(17). The marked compression also exposes the specified original state/current contact (20)–(23). These statements keep \(s^6\widehat H_3\), \(4\widehat H_3\), and their regular target-degree-one endpoints distinct.

The full generator row \(J_g\) in (18) must be supplied by the physical two-leg source assembly. It contains the \(K_4\) return on \(s^4q_b\), the actual elliptic translation and parameter returns, the conjugated left mark, and the global-current opposite and auxiliary endpoints. The accompanying substitution records the second elliptic coefficient
\[
\mathscr H_bq_b=\tfrac12(\mathscr D_b^2+b\mathscr D_b)q_b\in L.
\]
Its integral state value does not by itself provide a global current filling using \((\mathscr D_bq_b+bq_b)/2\); that proposed current input has not been placed in the allowed original \(L\) domain. The coupled two-leg degree-two source is precisely where such a divided current comparison must be constructed, if it exists.

The exact unresolved requirement is therefore an original full-current degree-two column \(B(g,h)\) filling (18), for the square (6) and product (7), after the actual mark conjugation has included (23) and every endpoint of the global currents. Its image must satisfy the original field chain map, with the target differential \(12\) before reduction and both reduced target copies afterward. Neither a primal opposite-leg transfer nor the unmarked degree-zero detector kernel supplies this filling.

No generator filling for the complete smoothed physical source, no such degree-two coupled filler, and no integral scalar genus-two evaluator is claimed by this bounded record. The regular endpoint is preserved rather than declared zero. Further calculation was stopped at the batch quota boundary.
