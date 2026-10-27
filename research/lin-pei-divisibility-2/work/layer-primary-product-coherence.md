# Product coherence of the full primary source

Author derivation, 2026-10-27, from synchronized commit \(\mathtt{3e3b2d6}\). The [entry](../ENTRY.md) and current next step were reread in full. This note uses the accepted [associator coherence](layer-associator-coherence.md) and [commutant product](layer-commutant-product.md), without a new audit.

Contracting with the full original primary inverse Gram gives three additional constraints. The contracted source algebra commutes with every current zero mode. Its critical quartic trace has an exact associator and weight-three commutator relation. On the first-root layers, the complete quadratic multi-\(\Theta\) expression can be eliminated in favor of actual finite lower returns, provided the opposite-block passage is retained. Multiplication by the divided-root invariant leaves a specified Jacobi-commutator Gram return. Its original dual coefficients, scalar character, and outgoing endpoint remain.

## Original source and current invariance

Retain the supplied DVR \(R\), its fraction field, \(e=v_\pi(3)\), and the hypothetical failure \(3\nmid nD\), where \(c=24n\) and \(D=\dim V_n\). The accepted integral primary projection gives the nondegenerate primary lattice
\[
L_P=M_2\cap P_2,\qquad
P_2=\ker L_1\cap\ker L_2\subset V_2.
\]
Choose an orthogonal basis \(u_i\) of \(L_P\), and write
\[
\boxed{
B(u_i,u_j)=d_i\delta_{ij},\qquad
\alpha_i=d_i^{-1},\qquad
\mathfrak c_P=\sum_i\alpha_i u_i\otimes u_i,
\qquad r=\dim P_2.
}
\tag{1}
\]
The diagonal description is available because two is a unit. Every contraction below uses (1), including all its deeper elementary-divisor sectors. It is not the coevaluation of only the exact-depth quotient.

Put \(A_a=o(a)=a_1\) for quasiprimary \(a\), use the actual product \(a*b=p(a_1b)\), and define
\[
\begin{aligned}
\mathsf Q&=\sum_i\alpha_i A_{u_i}^{\,2},&
g&=\sum_i\alpha_i(u_i*u_i),&
\mathsf S&=A_g,\\
\mathsf W&=\sum_i\alpha_i W_{u_i,u_i},&
\mathsf L&=\sum_i\alpha_i\mathscr L_{u_i,u_i},&
\mathsf K&=\sum_i\alpha_i\mathsf K_{u_i,u_i}.
\end{aligned}
\tag{2}
\]
Here \(\mathsf Q|_{V_h}\) is exactly the full primary handle return \(Q_h\) in the [full handle comparison](global-full-handle-coordinate.md). These are initially fraction-field operators. The sums defining \(\mathsf L\) are finite on every old grade.

For a current \(v\in V_1\), write \(j_v=v_0\). It preserves \(P_2\), is skew for \(B\), and acts by derivations on all the state products used here. Therefore
\[
\sum_i\alpha_i
\bigl(j_vu_i\otimes u_i+u_i\otimes j_vu_i\bigr)=0.
\]
Applying the respective equivariant mode constructions gives
\[
\boxed{
[j_v,\mathsf Q]=[j_v,\mathsf S]=[j_v,\mathsf W]
=[j_v,\mathsf L]=[j_v,\mathsf K]=0.
}
\tag{3}
\]
In particular, every word in these full contracted operators commutes with currents. This uses the complete inverse-Gram tensor; it need not hold for one uncontracted \(\mathsf K_{a,b}\).

There is a concrete consequence for the arbitrary-input correction. If \(Z\) is a self-adjoint word, or a self-adjoint linear combination of such words, then for arbitrary original \(a,b\in M_2\),
\[
\boxed{
\operatorname{Tr}Z a_1b_1
=\operatorname{Tr}Z o(a^\circ)o(b^\circ)
+\tfrac14\operatorname{Tr}Z(Ea)_0(Eb)_0,
\qquad a^\circ=a-\tfrac12TEa.
}
\tag{4}
\]
Indeed the additional state in the general weighted formula is
\((Eb)_0a^\circ-(Ea)_0b^\circ\). Its weighted trace is a commutator with a current and vanishes by (3). The current-current term in (4) remains. Current states appearing as intermediate products \(a_2b\) also remain.

The complete intermediate-current passage has the exact recoupling supplied by the [critical primary-source note](layer-critical-primary-source.md). With \(\eta_a=a_2|_{P_2}\), its adjoint is \(\eta_a^\dagger v=-v_0a\), and
\[
2\sum_i\alpha_i\eta_{u_i}^\dagger\eta_{u_i}
=-2\left.\sum_\ell(v_\ell)_0(v^\ell)_0\right|_{P_2},
\]
where \(v_\ell,v^\ell\) are the original \(B\)-dual current bases. This follows from \(B(\eta_a x,v)=B(v_0x,a)\) and the full primary coevaluation. It identifies an actual current Casimir, rather than making the current passage zero. Its original current dual coefficients remain part of the comparison. No elimination of the separate conformal intermediate is made here.

Let \(\delta=\pi^{c_P}\), with \(c_P=\max_i v_\pi(d_i)\), so that \(\delta\mathfrak c_P\in L_P\otimes_R L_P\). In the empty primary space take \(\delta=1\). A hat will mean multiplication by this fixed \(\delta\):
\[
\widehat{\mathsf Q}=\delta\mathsf Q,
\quad \widehat g=\delta g,
\quad \widehat{\mathsf W}=\delta\mathsf W,
\quad \widehat{\mathsf L}=\delta\mathsf L,
\quad \widehat{\mathsf K}=\delta\mathsf K.
\tag{5}
\]
These are actual integral state-mode expressions. Reduction on pairing layers below is made only after (5). No cancellation of \(\delta\) after reduction is licensed.

## Full critical quartic trace

For quasiprimary inputs define the actual Jordan defect and commutator by
\[
\Phi(a,b)=A_a\circ A_b-A_{a*b},\qquad
\Psi_{a,b}=[A_a,A_b]=o(\psi_{a,b}),
\qquad X\circ Y=\tfrac12(XY+YX).
\tag{6}
\]
The accepted state representative is
\[
\psi_{a,b}=a_0b-\tfrac12T(a_1b),\qquad
E\psi_{a,b}=-\tfrac12T(a_2b).
\tag{7}
\]
Thus \(\Psi_{a,b}^\dagger=-\Psi_{a,b}\), but its state representative need not be quasiprimary. The current on the right of (7) is retained.

Set \(s_{ij}=u_i*u_j\), \(\Phi_{ij}=\Phi(u_i,u_j)\), and define
\[
\mathsf G_{\psi,n}
=\sum_{i,j}\alpha_i\alpha_j
\operatorname{Tr}_{V_n}(\Psi_{u_i,u_j}^\dagger\Psi_{u_i,u_j}).
\tag{8}
\]
For any two self-adjoint operators \(A,B\), ordinary cyclicity gives
\[
\operatorname{Tr}(A^2B^2)
=\operatorname{Tr}(A\circ B)^2
+\tfrac14\operatorname{Tr}[A,B]^\dagger[A,B].
\]
Consequently the full source, on every old grade, satisfies
\[
\boxed{
\operatorname{Tr}\mathsf Q^2
=\sum_{i,j}\alpha_i\alpha_j
\operatorname{Tr}(A_{s_{ij}}+\Phi_{ij})^2
+\tfrac14\mathsf G_\psi.
}
\tag{9}
\]
The two occurrences of \(\alpha\) are the two original primary duals. This is not a rank-squared normalization.

Apply the actual critical product law
\(\operatorname{Tr}_{V_n}A_{x*y}=D B(x,y)/6\). Equation (9) becomes
\[
\boxed{
\begin{aligned}
\operatorname{Tr}_{V_n}\mathsf Q^2
={}&\frac D6\sum_{i,j}\alpha_i\alpha_j B(s_{ij},s_{ij})
+\tfrac14\mathsf G_{\psi,n}\\
&+\sum_{i,j}\alpha_i\alpha_j\operatorname{Tr}_{V_n}
\left(
\Phi(s_{ij},s_{ij})
+2A_{s_{ij}}\Phi_{ij}+\Phi_{ij}^{\,2}
\right).
\end{aligned}}
\tag{10}
\]
This is an exact fraction-field identity before any reduction. After multiplication by \(\delta^2\), every state-mode product on the right is integral. The displayed division by six is evaluated before reduction, as in the accepted critical product law.

Equation (10) concerns the full original critical trace. Its scalar coefficient is the original integer \(D\), not \(D^2\), \(\dim P_2\), or \(\dim A_e\). The current intermediate spaces in \(s_{ij}\), \(\Phi_{ij}\), and (7) are part of the identity. The invariant form is not assumed positive, so the Gram expression (8) supplies no separate vanishing.

## Contracted actual associator

Write
\[
\Phi_P=\sum_i\alpha_i\Phi(u_i,u_i).
\]
The same source has the actual operator equality
\[
\boxed{\mathsf Q=A_g+\Phi_P.}
\tag{11}
\]
Applying the critical product law to its square gives a second expression:
\[
\operatorname{Tr}_{V_n}\mathsf Q^2
=\frac D6B(g,g)
+\operatorname{Tr}_{V_n}
\bigl(\Phi(g,g)+2A_g\Phi_P+\Phi_P^2\bigr).
\tag{12}
\]

The scalar difference between (10) and (12) has an actual associator interpretation. If
\(\mathfrak a(a,b,c)=(a*b)*c-a*(b*c)\), invariance of the quasiprimary product gives
\[
\boxed{
\begin{aligned}
\mathfrak A_P
&=B(g,g)-\sum_{i,j}\alpha_i\alpha_j B(s_{ij},s_{ij})\\
&=\sum_{i,j}\alpha_i\alpha_j
B\bigl(u_j,\mathfrak a(u_i,u_i,u_j)\bigr).
\end{aligned}}
\tag{13}
\]
The Borcherds associator used here is an actual state:
\[
\mathfrak a(u,u,x)
=p\left(u_2u_0x-u_1u_1x-\tfrac12u_0u_2x\right).
\tag{14}
\]
The last term factors through the current grade. It is not removed by choosing primary \(u,x\).

Subtracting (10) from (12) proves the complete contracted coherence
\[
\boxed{
\begin{aligned}
\tfrac14\mathsf G_{\psi,n}
={}&\frac D6\mathfrak A_P\\
&+\operatorname{Tr}_{V_n}
\bigl(\Phi(g,g)+2A_g\Phi_P+\Phi_P^2\bigr)\\
&-\sum_{i,j}\alpha_i\alpha_j\operatorname{Tr}_{V_n}
\left(
\Phi(s_{ij},s_{ij})
+2A_{s_{ij}}\Phi_{ij}+\Phi_{ij}^{\,2}
\right).
\end{aligned}}
\tag{15}
\]
Thus the remaining quadratic products of the actual state-action defect are tied to the actual weight-three commutator, not to arbitrary independent matrices.

The known identity \(t(\mathfrak a)=0\) does not set \(\mathfrak A_P\) to zero. Here the associator is paired with \(u_j\), equivalently inserted into the genuine product \(u_j*\mathfrak a\) before the critical functional is applied. Likewise \(u_i*u_j\) need not remain in the primary space: its conformal component and all other quasiprimary components are included in (10)–(15). The source labels are primary; no false primary-subalgebra assertion is used.

## Elimination of the complete quadratic regular correction

The following identities act after reduction on any actual pairing layer. Retain the first-root projectors \(P,Q=1-P\), the Steinberg space \(S_h=P(G_s)_h\), and the regular space \(R_h=Q(G_s)_h\). In this section hatted operators mean their integral reductions from (5).

The full source fusion is
\[
\boxed{
\widehat{\mathsf W}
=\widehat{\mathsf Q}+\widehat{\mathsf S}+\widehat{\mathsf L},
\qquad
[E,\widehat{\mathsf W}]=[T,\widehat{\mathsf W}]=0.
}
\tag{16}
\]
The commutation is available for the cleared source because it is a finite \(R\)-linear combination of actual integral fused products.

On a regular edge \(t=T:R_k\to R_{k+1}\), \(k\equiv1\), let \(\tau X=t^{-1}X_{k+1}t\) and \(\Delta X=\tau X-X_k\). Write \(A_{i,Q}=Q A_{u_i}Q\), \(\Theta_i=\Theta_{u_i,k}\), and \(\beta_i=\delta\alpha_i\in R\). The opposite-block passage in the full source is
\[
\widehat M_Q=\sum_i\beta_i Q A_{u_i}P A_{u_i}Q,
\qquad
\widehat{\mathsf Q}_Q=\sum_i\beta_i A_{i,Q}^{\,2}+\widehat M_Q.
\tag{17}
\]
Use \(\tau A_{i,Q}=-A_{i,Q}+\Theta_i\), and then transport (16). One obtains the operator identity
\[
\boxed{
\begin{aligned}
&\sum_i\beta_i
\bigl(-A_{i,Q}\Theta_i-\Theta_i A_{i,Q}+\Theta_i^2\bigr)
+\Delta\widehat M_Q\\
&\hspace{3em}
=\Delta\widehat{\mathsf Q}_Q
=2\widehat{\mathsf S}_Q-\Theta_{\widehat g,k}
-\Delta\widehat{\mathsf L}_Q.
\end{aligned}}
\tag{18}
\]
This eliminates the entire contracted multi-\(\Theta\) expression, together with its required opposite-block passage. It does not eliminate an individual \(\Theta_i^2\).

On a Steinberg edge \(j=T^2:S_h\to S_{h+2}\), \(h\equiv2\), the analogous formula is
\[
\boxed{
\Delta\widehat{\mathsf Q}_P
=2\widehat{\mathsf S}_P-\Delta\widehat{\mathsf L}_P.
}
\tag{19}
\]
Here the diagonal products of the two sign-reversing zero modes cancel, and the change of their opposite-block passage is retained in the left side.

If \(Z\) is a retained ordinary Möbius commutant, the single-correction theorem applies to the actual state \(\widehat g\). Thus both edges satisfy
\[
\boxed{
\Delta\operatorname{Tr}(Z\widehat{\mathsf Q}_X)
=2\operatorname{Tr}(Z\widehat{\mathsf S}_X)
-\Delta\operatorname{Tr}(Z\widehat{\mathsf L}_X),
\qquad X=P\text{ or }Q.
}
\tag{20}
\]
The traces in the differences are on the two indicated actual grades. Every summand of \(\widehat{\mathsf L}\) factors through a strictly lower grade relative to its own endpoint. The original grade-\(h+1\) mixed return in residue one, and the higher endpoint of each edge, have not been deleted.

The same elimination has a useful quartic form. Set
\[
\widehat{\mathsf R}=\widehat{\mathsf S}+\widehat{\mathsf L},
\qquad \widehat{\mathsf Q}_X=\widehat{\mathsf W}_X-\widehat{\mathsf R}_X.
\]
Transport the latter identity, square it, and use (20) with \(Z=\widehat{\mathsf W}\). For either edge,
\[
\boxed{
\Delta\operatorname{Tr}(\widehat{\mathsf Q}_X^{\,2})
=4\operatorname{Tr}(\widehat{\mathsf W}_X\widehat{\mathsf S}_X)
-2\operatorname{Tr}(\widehat{\mathsf W}_X\Delta\widehat{\mathsf L}_X)
+\Delta\operatorname{Tr}(\widehat{\mathsf R}_X^{\,2}).
}
\tag{21}
\]
Explicit products of several \(\Theta\)'s have been replaced by the difference of the actual return-square \(\widehat{\mathsf R}_X^{\,2}\). The new right side is specified finite VOA data; its last term has not been proved zero.

Both first-root blocks are required to reconstruct the full quartic source. Since \(\widehat{\mathsf W}\) preserves them, the off-diagonal part of \(\widehat{\mathsf Q}\) is minus that of \(\widehat{\mathsf R}\). Hence
\[
\boxed{
\begin{aligned}
\operatorname{Tr}_{(G_s)_h}\widehat{\mathsf Q}^{\,2}
={}&\operatorname{Tr}_{S_h}\widehat{\mathsf Q}_P^{\,2}
+\operatorname{Tr}_{R_h}\widehat{\mathsf Q}_Q^{\,2}\\
&+2\operatorname{Tr}_{S_h}
P\widehat{\mathsf R}Q\widehat{\mathsf R}P.
\end{aligned}}
\tag{22}
\]
The last term is a real opposite-block return. Equations (21) and (22) relate the full critical expression (10) to actual finite returns, rather than declaring its diagonal blocks sufficient.

## Multiplication leaves an actual Jacobi Gram

Return to the original fraction-field source (1). Put
\[
A_i^+=(u_i)_3,\qquad A_i^-=(u_i)_{-1},\qquad
\mathsf R_2=\sum_i\alpha_i A_i^-A_i^+.
\]
The accepted quadratic invariant identity contracts to
\[
\boxed{
\mathsf K=\mathsf Q-\mathsf S-\mathsf R_2-\tfrac r2 I
=\Phi_P-\mathsf R_2-\tfrac r2 I.
}
\tag{23}
\]
In particular,
\[
\mathsf K\mathbf1=-\tfrac r2\mathbf1,
\qquad
t_R(\mathsf Kx)=-\tfrac r2t_R(x),
\quad t_R(x)=\langle\kappa_n,x\rangle.
\tag{24}
\]
The second equality is the state-action relation; it is not an equality for the inserted trace \(\operatorname{Tr}_{V_n}(\mathsf K o(x))\).

The scalar \(r/2\) in (23) must remain. Termwise integral pairings lie in \(3R\), but their full inverse-Gram contraction is \(\sum_i\alpha_i B(u_i,u_i)=r\). The original source has removed that apparent factor three. Multiplying (23) by \(\delta\) does not authorize dividing its reduced scalar away afterwards.

For \(m\ge0\), define coefficientwise finite original trace series
\[
\begin{aligned}
k_m&=\operatorname{Tr}_V\mathsf K^m q^H,&
f_m&=\operatorname{Tr}_V\mathsf K^m\mathsf Q q^H,&
s_m&=\operatorname{Tr}_V\mathsf K^m\mathsf S q^H,\\
\mathcal E_m
&=2\sum_i\alpha_i\operatorname{Tr}_V
[\mathsf K^m,A_i^-]A_i^+q^H.
\end{aligned}
\tag{25}
\]
Contracting the weighted collision with the full original source gives
\[
\boxed{
(1-q^2)(f_m-k_{m+1})
=(1+q^2)(s_m+\tfrac r2k_m)+\tfrac12\mathcal E_m.
}
\tag{26}
\]
For \(m=0\), \(\mathcal E_0=0\). For products of invariants the commutator term remains, even though (3) removes the separate external current torque.

There is an explicit new product obstruction. Write
\[
C_i^\pm=[\mathsf K,A_i^\pm],
\qquad (C_i^+)^\dagger=-C_i^-.
\]
Leibniz and trace cyclicity give
\[
\boxed{
\mathcal E_2
=4\sum_i\alpha_i\operatorname{Tr}_V
\mathsf K C_i^-A_i^+q^H
-2\sum_i\alpha_i\operatorname{Tr}_V
(C_i^+)^\dagger C_i^+q^H.
}
\tag{27}
\]
Indeed the difference between
\(\operatorname{Tr}C_i^-\mathsf K A_i^+\) and
\(\operatorname{Tr}\mathsf K C_i^-A_i^+\) is
\(\operatorname{Tr}C_i^-C_i^+\), which is the negative of the displayed Gram trace. The return at old grade \(h\) in the last sum factors through the actual grade \(h-2\). The transposed return has endpoint \(h+2\); neither is a free formal correction.

Its full Jacobi realization is also explicit. For primary \(u,x\), set
\[
\mathcal J_{u,x}(a,b)
=\sum_{j=0}^3\binom{a+1}{j}(u_jx)_{a+b+2-j}.
\]
If \(A_{i,a}=(u_i)_{a+1}\), then
\[
\boxed{
\begin{aligned}
[\mathsf K,x_{b+1}]
=\sum_i\alpha_i\bigl(&
2A_{i,0}\circ\mathcal J_{u_i,x}(0,b)\\
&-A_{i,2}\circ\mathcal J_{u_i,x}(-2,b)
-A_{i,-2}\circ\mathcal J_{u_i,x}(2,b)
\bigr).
\end{aligned}}
\tag{28}
\]
The terms \(u_0x,u_1x,u_2x\) retain the weight-three, weight-two, and current states. In particular, the literal vacuum part of (28) is
\[
\boxed{
[\mathsf K,x_{-1}]_{\rm vac}=-x_{-1},\qquad
[\mathsf K,x_3]_{\rm vac}=x_3
\qquad(x\in P_2).
}
\tag{29}
\]
For the first equation the scalar term is
\(-\sum_i\alpha_i B(u_i,x)(u_i)_{-1}\); completeness of the original dual gives \(-x_{-1}\). The second follows either from (28) or adjointness. The remaining Jacobi terms are still present. Thus the Gram in (27) contains an actual primary return and its specified state-product corrections, rather than a term known to vanish from the stress partial.

Equation (23) connects this invariant-product obstruction to the \(\Phi_P^2\) term in (15). It does so with the finite \(\mathsf R_2\) return and the scalar \(r/2\) displayed. It does not identify the perfect state-product form with a nondegenerate trace form on the invariant algebra.

## Complete layer and source normalization

The first-root block expansion of the Jacobi Gram retains all four actual paths. After clearing the coefficients needed for that expression, its grade-\(h\) contribution has the form
\[
\sum_i\alpha_i\sum_{X,Y\in\{P,Q\}}
\operatorname{Tr}_{X_h}
X_h(C_i^+)^\dagger Y_{h-2}C_i^+X_h.
\tag{30}
\]
This notation records the original coefficients; a reduction uses the complete integral expression, not the individual fractional summands. Neither root block nor an intermediate current subspace is discarded.

Every power of \(\mathsf K\) still commutes with the supplied second-root divided action. Its exact outgoing relation is
\[
\boxed{
\operatorname{Tr}_{V_h}B_+B_-\mathsf K^m
=\operatorname{Tr}_{V_{h+6}}B_-B_+\mathsf K^m,
\qquad B_\pm=L_{\pm2}^{\,3}/3.
}
\tag{31}
\]
This equates actual returns at different grades; it does not make the grade-\(h+6\) return zero. A first-root block inserted into (31) is not automatically a second-root commutant.

For example the complete original trace comparison gives
\[
\boxed{
\sum_{s\ge e}\operatorname{Tr}_{(G_s)_n}
\widehat{\mathsf Q}^{\,2}
=\overline{\delta^2\operatorname{Tr}_{V_n}\mathsf Q^2}.
}
\tag{32}
\]
All inserted words on its left contain actual depth-\(e\) state modes. This is a complete layer sum, with (22) restoring both blocks. It assigns no modularity to an individual projected trace.

The source of (10) and (15), before evaluation, contains the original critical coevaluation \(\mathfrak c_n\) and two copies of \(\mathfrak c_P\). The source of (27) contains \(\mathfrak c_n\) and three copies of \(\mathfrak c_P\): each \(C_i^+\) already contains one contracted invariant. Thus the displayed primary coefficient costs are \(\delta^2\) and \(\delta^3\), respectively. The original coefficients of \(\mathfrak c_n\), and any conductor chosen to clear that complete tensor, are retained as well. A product of clearing denominators supplies a bound, not a proved optimal conductor or a cancellation. No new exact-depth dual is substituted for these prescribed sources.

In particular, reduction of \(\delta\mathfrak c_P\) can suppress its shallower elementary-divisor sectors. Their disappearance in that cleared residue is not their disappearance from the original source (1), and does not give an unscaled equation for \(\operatorname{Tr}_{V_n}\mathsf Q\).

The uninserted terms in (23)–(27) retain the entire original character. Its accepted reduction is
\[
\bar\chi_{\rm old}(q)
=\sum_{h\ge0}\sum_{s\ge e}\dim(G_s)_h q^h+\ell(q^3),
\qquad \ell(0)=1.
\tag{33}
\]
The coefficient \(r/2\) makes this especially relevant after full inverse-Gram contraction. The original critical normalization remains
\[
\kappa_n=\frac D{12}\omega,
\qquad
D=\sum_{s\ge e}\dim(G_s)_n
\quad\text{as an integer}.
\tag{34}
\]

The new constraints are the full-source current invariance (3), critical quartic and associator identities (10), (15), the complete multi-\(\Theta\) elimination (18) and return-square formula (21), and the actual Jacobi Gram in invariant multiplication (27)–(29). They retain the full primary source and specify what survives beyond the single-\(\Theta\) annihilator. A vanishing or sufficient arithmetic bound for the return-square, inserted associator, and Jacobi Gram has not been proved. These identities therefore do not establish universal divisibility. Only the new derivation and its formatting were author-read back; no unchanged audit or VOA-family scan was added.
