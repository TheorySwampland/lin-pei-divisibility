# Paired depth bound for the critical insertion

Author derivation, 2026-10-27, bounded batch 46 from local commit \(\mathtt{ccba9f2}\). The [entry](../ENTRY.md) was reread in full with the current next step. This note gives one additional adjoint and valuation calculation for the actual [filtered Gram defect](layer-filtered-primary-lift.md), inserted through the [original critical two-point source](layer-critical-primary-source.md). It does not assume that the critical operator preserves the integral lattice.

The divided defect itself is an integral self-adjoint operator, so it preserves the pairing filtration. Together with the depth of its actual state inputs, this improves the bound on deeper and off-depth blocks. Pairing opposite off-depth blocks gives equality, rather than a factor three. The exact-depth critical block still has an unremoved inverse power.

## Actual divided adjoint

Keep \(3=\varepsilon\pi^e\), the original primary lattice \(L=P_R\), and its actual orthogonal decomposition
\[
L=\bigoplus_{s\ge e}P_s,\qquad B|_{P_s}=\pi^sG_s,\qquad
c_s=\sum_{i,j}(G_s^{-1})_{ij}u_{s,i}\otimes u_{s,j}.
\tag{1}
\]
The original source remains \(\mathfrak c_P=\sum_s\pi^{-s}c_s\), including every unit coefficient.

Use the actual maps and complete projection of the filtered lift:
\[
\Lambda_a=(1-\Pi)a_1B_-p,\qquad
\zeta_a=a_3B_-p,\qquad \eta_a=a_2p,
\]
\[
\Delta_{ab}
=\tfrac12(\Lambda_a^\dagger\Lambda_b+\Lambda_b^\dagger\Lambda_a)
+\zeta_a^\dagger\zeta_b+\zeta_b^\dagger\zeta_a
-(n+1)(\eta_a^\dagger\eta_b+\eta_b^\dagger\eta_a).
\tag{2}
\]
The exact lift has already proved \(\Delta_{ab}\in3\operatorname{End}_R(L)\). Contract only the integral unit tensor \(c_s\), and put
\[
\Delta_s=\sum_{i,j}(G_s^{-1})_{ij}\Delta_{u_{s,i},u_{s,j}},
\qquad F_s=\Delta_s/3.
\tag{3}
\]
Then
\[
\boxed{F_s\in\operatorname{End}_R(L),\qquad F_s^\dagger=F_s.}
\tag{4}
\]
In particular \(F_s\) preserves \(L^\#\), since
\(B(F_sx,y)=B(x,F_sy)\in R\) for \(x\in L^\#\), \(y\in L\). Consequently it preserves every actual pairing filtration
\[
F^tL=L\cap\pi^tL^\#.
\tag{5}
\]
This deduction applies to \(F_s\). It makes no assertion about \(T_n(L)\).

Every term in (2) also contains an actual mode of a depth-\(s\) state. The maximum-depth product bound, followed by the integral filtration-preserving coordinate maps and projections, therefore gives
\[
\Delta_s(L)\subseteq F^sL.
\]
Division by \(3\), now justified by (4), gives the additional image bound
\[
\boxed{
F_s(F^uL)\subseteq F^{\max(u,s-e)}L.
}
\tag{6}
\]
Thus its actual sector blocks satisfy
\[
\boxed{
(F_s)_{vu}\in
\pi^{\max(0,u-v,s-e-v)}
\operatorname{Mat}_{r_v\times r_u}(R).
}
\tag{7}
\]
This is a statement about the supplied maps, including the complete projection \(\Pi\); it is not an additive-depth rule for arbitrary state products.

Equivalently, for \(x_u\in P_u\), \(y_v\in P_v\),
\[
\boxed{
B(\Delta_sx_u,y_v)
\in\pi^{\max(s,e+\max(u,v))}R.
}
\tag{8}
\]
The term \(e+\max(u,v)\) follows from the self-adjoint integral operator \(F_s\); the term \(s\) follows from the actual state-input depth.

## Opposite off-depth block

Retain the original critical matrix and its defining source:
\[
(Z_n)_{uv,ij}
=\operatorname{Tr}_{V_n}\bigl((u_{u,i})_1(u_{v,j})_1\bigr),
\qquad
(T_n)_{uv}=\pi^{-u}G_u^{-1}(Z_n)_{uv}.
\tag{9}
\]
The original full \(\Omega_n\) is inside this trace. The matrices \(Z_n\) are integral and satisfy
\((Z_n)_{vu}=(Z_n)_{uv}^{\,T}\). Preservation of \(L\) by \(T_n\) is not assumed.

Define the actual critical contribution
\[
C_{suv}
=\pi^{-s-u}
\operatorname{Tr}\left(G_u^{-1}(Z_n)_{uv}(\Delta_s)_{vu}\right).
\tag{10}
\]
The complete insertion is the finite sum over all \(s,u,v\). Self-adjointness of \(\Delta_s\) gives
\[
\pi^vG_v(\Delta_s)_{vu}
=\pi^u(\Delta_s)_{uv}^{\,T}G_u.
\]
Together with (9), rectangular cyclicity therefore proves
\[
\boxed{C_{suv}=C_{svu}.}
\tag{11}
\]
Hence the full off-depth contribution for \(u\ne v\) is \(2C_{suv}\). The coefficient two is a unit at three; adjoint pairing supplies no ternary cancellation.

Equation (7) gives the genuinely filtered bound
\[
\boxed{
C_{suv}\in
\pi^{\,\max(s,e+\max(u,v))-s-u-v}R
=
\pi^{\,\max(-u-v,\ e-s-\min(u,v))}R.
}
\tag{12}
\]
In particular, without the additional input-depth term one still has
\[
C_{suv}\in3\pi^{-s-\min(u,v)}R.
\tag{13}
\]
The larger off-depth label is absorbed by the corresponding divisibility of the actual adjoint block; its row is not deleted.

On a diagonal block, (12) becomes
\[
\boxed{
C_{suu}\in\pi^{\,\max(-2u,\ e-s-u)}R.
}
\tag{14}
\]
Thus sufficiently deep source sectors have this bound controlled by \(2u\), rather than by \(s+u\). At \(s=u=e\), however, the exponent is still \(-e\).

## Actual target-row refinement

The Gram presentation (2) gives a finite refinement when the target depths are retained. Use the actual target lattices
\[
W_\Lambda=(1-\Pi)M_8,\qquad W_\zeta=M_6,\qquad W_\eta=M_1.
\]
The first is an orthogonal direct summand because \(\Pi\) is an integral self-adjoint idempotent. Choose orthogonal elementary-divisor sectors \(W_{j,r}\) with Gram \(\pi^rH_{j,r}\), retaining all their unit matrices and all rows.

For \(a\in P_s\), the corresponding map \(M_{j,a}\in\{\Lambda_a,\zeta_a,\eta_a\}\) has
\[
M_{j,a}(P_u)\subseteq F^{\max(s,u)}W_j.
\]
Its component in \(W_{j,r}\) consequently has coefficient valuation at least
\((\max(s,u)-r)_+\). Pairing two such components gives the concrete bilinear bound
\[
\boxed{
B_{W_{j,r}}(M_{j,a}x_u,M_{j,b}y_v)
\in
\pi^{\,r+(\max(s,u)-r)_++(\max(s,v)-r)_+}R
}
\tag{15}
\]
for \(a,b\in P_s\). This keeps the target Gram factor as well as both input factors.

Let
\[
w_\Lambda=w_\zeta=0,\qquad w_\eta=v_\pi(n+1),
\]
and take the minimum only over actual target rows on which the maps in question can contribute:
\[
d_{suv}
=\min_{j,r}
\left[
w_j+r+(\max(s,u)-r)_+
+(\max(s,v)-r)_+
\right].
\tag{16}
\]
A zero family is assigned infinite valuation. The factors \(1/2\) and \(2\) in the symmetric contractions are units. Therefore the coherent defect obeys the combined estimate
\[
\boxed{
C_{suv}\in
\pi^{\,\max(e+\max(u,v),d_{suv})-s-u-v}R.
}
\tag{17}
\]
This refines (12), since every expression in (16) is at least \(\max(s,u,v)\). It keeps the current coefficient \(n+1\), including its additional valuation in the residue-two case, without discarding that current return.

Equation (17) can improve a particular actual source when its target rows force a stronger minimum. No such universal exclusion of the shallow rows has been proved. In particular, a unit-coefficient target row of depth \(e\) at \(s=u=v=e\) leaves the estimate in (17) at \(-e\). The formula does not force that permitted contribution to vanish.

## Remaining normalized source

The resulting complete comparison is
\[
\operatorname{Tr}_{P_K}\left(T_n\sum_s\pi^{-s}\Delta_s\right)
=\sum_s\left(\sum_uC_{suu}+2\sum_{u<v}C_{suv}\right),
\tag{18}
\]
with the bounds (12), (17) and every original row retained. This is the promised bounded adjoint calculation.

The vacuum/contact restoration and current recouplings of the filtered lift remain part of \(\Delta_s\) and its exact source identity. None has been discarded in establishing (6) or (15). In particular (18) uses the original primary and critical coevaluations; the perfect layer forms do not replace the matrix \(Z_n\). The original \(\kappa_n\), integer rank \(D\), and low-depth scalar character term \(\ell(q^3)\) retain their earlier normalization.

The new bound controls both the source depth and the two paired critical rows, and adjointness identifies their opposite orientations exactly. It does not supply the additional valuation \(s+u+v\) needed in the original paired numerator, or a cancellation of the remaining complete critical sum. At the exact-depth diagonal the previously identified \(\varepsilon\pi^{-e}\) cost remains. No unchanged audit or family scan was performed; this bounded derivation is complete.
