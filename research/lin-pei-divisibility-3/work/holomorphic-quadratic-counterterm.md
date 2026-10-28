# The holomorphic quadratic counterterm and its derived comparison

The two actual holomorphic paths admit a coherent degree-zero comparison in the derived flip source. Their exterior counterterms differ by an explicitly constructed trace-zero operator after subtracting a specified integral half-source. The derived \(C_2\) creator construction supplies a primitive for this correction with the original antisymmetric cap retained.

This comparison does not cancel the selected critical block. Both paths contain the same \(-\alpha^2n^2I\) on \(\Lambda^2S_n\). Extending the derived comparison to the natural physical current map still requires an explicit integral sphere \(H_1\) class to vanish. The original \(\alpha\), shared vacuum, literal duals and multiplication-by-twelve selected kernel remain.

The unit entry was reread in full after the provider interruption. This note records the completed eleventh-batch calculation; the full source formulas are saved in [holomorphic-exterior-edge.md](holomorphic-exterior-edge.md). These are author derivations awaiting independent review.

## The two actual holomorphic paths

Fix the full-state witness
\[
\alpha\omega=\sum_i u_i\circ v_i,\qquad
\lambda=\alpha n,
\]
in the actual conformal seed. Write
\[
U_{i,s}=(u_i)_{\operatorname{wt}u_i-1-s},\qquad
V_{i,s}=(v_i)_{\operatorname{wt}v_i-1-s}.
\]
Using the original critical frame \(u_a,\varphi_a\), the paired-current edge is
\[
\begin{aligned}
q_{\mathrm{hol}}=\sum_{i,s,a}s\bigl(
&[u_i;\operatorname{wt}u_i-1-s;\varphi_a;V_{i,-s}u_a]\\
-&[v_i;\operatorname{wt}v_i-1-s;\varphi_a;U_{i,-s}u_a]
\bigr).
\end{aligned}
\tag{1}
\]
All \(1\le s\le n\) and both endpoints remain. For \(r=n-s\), its lower operator is
\[
L_r=(n-r)\sum_i
\left(V_{i,r-n}U_{i,n-r}-U_{i,r-n}V_{i,n-r}\right).
\tag{2}
\]
Let \(c_{L_r,r}\) be the original decorated coevaluation. The complete state relation gives
\[
dq_{\mathrm{hol}}=\lambda c_n-\sum_{r<n}c_{L_r,r},
\qquad
\sum_{r<n}\operatorname{Tr}L_r=\lambda D.
\tag{3}
\]

Append each actual lower creator,
\[
h_{L_r}=\sum_b[L_re_{r,b};-1;\psi_{r,b};\mathbf1],
\qquad
H=\sum_{r<n}h_{L_r}.
\]
The grade-zero term is retained as a neutral unit-current cycle, with its literal diagonal-pole primitive. Thus
\[
\boxed{
d(q_{\mathrm{hol}}+H)=d(\lambda h_n)
=\lambda(c_n-Dc_0).
}
\tag{4}
\]
The path difference
\[
z_{\mathrm{hol}}=q_{\mathrm{hol}}+H-\lambda h_n
\]
has the complete finite reduction
\[
z_{\mathrm{hol}}=d_2B_{\mathrm{hol}}+Z_{\mathrm{hol}},
\tag{5}
\]
where \(Z_{\mathrm{hol}}\) is the sum of actual vacuum-right residue cycles in the companion note. It is not deleted because its endpoint row vanishes.

## The actual trace-zero operator correction

Use the established corrected operator
\[
C=F+4E,\qquad F=f\pi_n,\qquad f=n(2n+1).
\]
Resolve the specified paths into their original rank-one endpoint labels. If their coefficients are \(\eta_a\), their endpoint rows \(R_a\), and their mixed exterior returns \(T_a\), put
\[
R=\sum_a\eta_aR_a,\qquad
T=\sum_a\eta_aT_a,\qquad
\mathcal D=T^2-\sum_a\eta_a^2T_a^2.
\]
The complete counterterm simplifies exactly to
\[
\boxed{\mathcal G_C(q)=-\Lambda^2R-d\Gamma(F)T+\mathcal D.}
\tag{6}
\]
The row polarizations have not been suppressed: they form the \(-\Lambda^2R\) term.

For the lower creators, set
\[
A_{r,b}=L_re_{r,b}\otimes\psi_{r,b},\qquad
D_r=L_r^2-\sum_b\psi_{r,b}(L_re_{r,b})A_{r,b}.
\]
Let \(\mathcal D_H\) be \(D_r\) on \(S_0\wedge S_r\), \(0<r<n\), and zero elsewhere. Let \(T_{\mathrm{hol}}\) and \(\mathcal D_{\mathrm{hol}}\) denote the corresponding sums for (1). The exact operator difference is
\[
\boxed{
\begin{aligned}
\Delta\mathcal G
&=\mathcal G_C(q_{\mathrm{hol}}+H)-\mathcal G_C(\lambda h_n)\\
&=\mathcal D_{\mathrm{hol}}+\mathcal D_H
-f\left(T_{\mathrm{hol}}+\lambda I_{S_0\wedge S_n}\right).
\end{aligned}
}
\tag{7}
\]
The mixed-grade supports of \(T_{\mathrm{hol}}\) and the lower creator return are disjoint. Their row polarization is nevertheless retained in deriving (7).

Define the ordered integral half-source
\[
\boxed{
\mathcal K=
\sum_{a<b\text{ in }q_{\mathrm{hol}}}
\eta_a\eta_bT_aT_b
+\sum_{r,b<c}A_{r,b}A_{r,c}.
}
\tag{8}
\]
Each term is an actual exterior return on the original labelled source. The common \(-2ER\) contribution cancels because (4) has identical endpoints; no lower-critical orientation term occurs. The completed calculation gives
\[
\operatorname{Tr}\Delta\mathcal G=2\operatorname{Tr}\mathcal K.
\]
Consequently
\[
\boxed{\mathcal L_\alpha=\Delta\mathcal G-2\mathcal K,\qquad
\operatorname{Tr}\mathcal L_\alpha=0.}
\tag{9}
\]
This uses the specified operator (8), not an arbitrarily chosen scalar trace filler.

Explicitly,
\[
\begin{aligned}
\mathcal L_\alpha={}&
\sum_{a<b}\eta_a\eta_b(T_bT_a-T_aT_b)\\
&+\sum_{r,b<c}(A_{r,c}A_{r,b}-A_{r,b}A_{r,c})\\
&-f\left(T_{\mathrm{hol}}+\lambda I_{S_0\wedge S_n}\right).
\end{aligned}
\tag{10}
\]
These are commutators of the finite exterior transfer operators. They are not automatically commutators of complete physical state currents; the latter comparison must retain all off-grade mode paths.

The common critical exterior term is
\[
\boxed{
\mathcal G_C(q_{\mathrm{hol}}+H)|_{\Lambda^2S_n}
=\mathcal G_C(\lambda h_n)|_{\Lambda^2S_n}
=-\lambda^2I.
}
\tag{11}
\]
Thus \(\Delta\mathcal G\) is zero on that block. Equality of the two paths preserves this term; it does not annihilate it.

## The lower creator meets the actual primal correction

Let
\[
\mathcal L=\bigoplus_{r=0}^{n-1}L_r,
\]
including the vacuum block. The actual elliptic current has
\[
d\Gamma_\alpha=\alpha\omega+\mathcal R_\alpha(q),
\qquad
A_\alpha=\mathfrak o_n(\mathcal R_\alpha).
\]
Every singular-product and node correction of \(\mathcal R_\alpha\) remains. Its complete packed annular row and the paired row of (1) are
\[
R_{\mathrm{ann}}=\lambda\pi_n+A_\alpha,\qquad
R_{\mathrm{hol}}=\lambda\pi_n-\mathcal L.
\]
Hence
\[
P_\alpha=A_\alpha+\mathcal L
=R_{\mathrm{ann}}-R_{\mathrm{hol}}
\tag{12}
\]
is an actual primal paired-row combination.

On the refined primal source, the established quadratic descent applies to this row and its polarization with the primal insertion \(A_\alpha\). The exact equality
\[
e_2(\mathcal L)-e_2(A_\alpha)
=e_2(P_\alpha)+\operatorname{Tr}(A_\alpha P_\alpha)
\tag{13}
\]
therefore gives
\[
\boxed{
\operatorname{Tr}\mathcal G_C(H)
\equiv e_2(\mathcal L)
\equiv e_2(A_\alpha)
=Q_n([\mathcal R_\alpha])
\pmod{2R}.
}
\tag{14}
\]
The derivation retains the lower operator labels, the vacuum block, and their cross traces. It does not supply a primal mode word for each original rank-one dual cap.

Both sides of this evaluated comparison still carry
\[
e_2(\mathcal L)\equiv
\alpha^2n^2\binom D2\pmod{2R}.
\tag{15}
\]
No cancellation of \(\alpha^2\) is made. In particular, on the current-free branch where the literal \(\alpha\) is even, (15) does not determine the unscaled selected half-class.

## A genuine derived flip primitive for the difference

Apply [undoubled-creator-comparison.md](undoubled-creator-comparison.md) to the actual trace-zero operator \(\mathcal L_\alpha\). Let
\[
\mathcal T=S\otimes_R S,\qquad
\tau(x\otimes y)=y\otimes x,\qquad
j(x\wedge y)=x\otimes y-y\otimes x.
\]
For the original physical form,
\[
(B\otimes B)(j\xi,j\eta)=2B_\wedge(\xi,\eta).
\tag{16}
\]
This factor remains in the physical cap.

Choose an ordered integral extension \(p_\alpha\) of the exterior dual tensor to the full tensor dual. Its restriction is the original exterior coevaluation for \(\mathcal L_\alpha\), and
\[
\epsilon(p_\alpha)=\operatorname{Tr}\mathcal L_\alpha=0.
\]
The actual sphere creator \(\mathsf H\) obeys
\[
d\mathsf H(p)=p-\epsilon(p)c_0.
\]
Put
\[
J_\alpha=-(\tau-1)\mathsf H(p_\alpha).
\]
In the signed periodic \(C_2\) total complex, with total degree equal to internal degree minus group degree,
\[
\boxed{
z_\alpha=(p_\alpha)_{(0,0)}+(J_\alpha)_{(1,1)}
=D\bigl(\mathsf H(p_\alpha)_{(0,1)}\bigr).
}
\tag{17}
\]
This is an actual integral derived primitive for the holomorphic counterterm difference (9).

The symmetric-dual current \(J_\alpha\) is part of the lift. It is not removed because it evaluates to zero on antisymmetric states. After inverting two, rational averaging recovers the fixed physical cap:
\[
\frac{1+\tau}{2}p_\alpha=c_{\mathcal L_\alpha}^{\mathrm{phys}}.
\]
Taking the integral norm of (17) recovers the doubled physical primitive. No division of that norm inside the original integral source is asserted.

Changing the ordered extension changes (17) by an explicit creator boundary. Thus the derived class is independent of this presentation, while its actual extension-contact chain remains available for the higher comparison.

## Natural current compatibility is a separate finite obstruction

Formula (17) is a degree-zero derived comparison. To preserve the natural current map from the negative flip module, take an actual invariant current
\[
q=[a;m;\psi;v]
\]
and a graded integral extension \(s\) of its original module dual to a full tensor dual. The full extension defect is
\[
\theta_s(q)=s(\psi a_m)-(s\psi)a_m.
\]
It retains precomposition by the complete mode on all tensor grades. The corrected natural current and its creator discrepancy are
\[
\begin{aligned}
F_{1,s}(q)
&=[a;m;s\psi;jv]-\mathsf H(\theta_s(q)\otimes jv),\\
Z_s(q)
&=F_{1,s}(q)-\mathsf H(p_s(dq)),\qquad dZ_s(q)=0.
\end{aligned}
\tag{18}
\]
Its next derived component must satisfy
\[
\boxed{dX_s(q)=(\tau-1)Z_s(q).}
\tag{19}
\]
The actual sphere class on the right has not been proved to vanish integrally. If a primitive is found, its next norm gives a further two-cycle to be handled. The degree-zero filling (17) does not supply those higher components automatically.

This obstruction has a finite original-dual representative. For an actual full tensor current \(Q=[u;m;\Phi;X]\), the completed residue calculation gives
\[
Q-\mathsf H(dQ)=d_2\mathcal B_m(Q)-\mathcal V_m(Q),
\]
where
\[
\begin{aligned}
\mathcal V_m(Q)={}&
\sum_{r\ge1}(-1)^r\binom mr
[X;r-1;\Phi u_{m-r};\mathbf1]\\
&-\sum_{r\ge0}(-1)^{m+r}\binom mr
[u;r;\Phi X_{m-r-1};\mathbf1].
\end{aligned}
\tag{20}
\]
The original dual support makes both sums finite. These are actual vacuum-right cycles with nonnegative indices and full Hasse relations. The collision and repeated-label instances retain the previously exhibited \(\varphi A^2\) and upper-return contacts; they are not replaced by their scalar evaluations.

Consequently the next compatibility of (17) is a specified flip difference in the finite sphere-period source. Generic rationality does not provide its integral primitive, and no such primitive is asserted here.

## The selected value is still retained

The derived difference (17) has zero vacuum return. The individual creator correction does not. For the unscaled critical creator its trace remains
\[
D(f+D)-\binom D2.
\]
Its derived flip class is that coefficient in the split tensor-vacuum \(R/2R\) summand. On the residual odd-\(n\), even-\(D\) branch, the fixed half-normalization gives the original selected value
\[
a_n=\frac n2\binom D2\pmod R.
\]
For the scaled path, the same comparison retains the \(\lambda^2\) multiple. A primitive for the difference of the two scaled counterterms cannot by itself fill their common selected component.

The prior cofinite selected-module map and its multiplication-by-twelve kernel remain inputs. Neither the parity identification (14) nor the derived primitive (17) changes the original kernel coevaluation with value \(nD/12\bmod R\). An actual comparison to that selected module cone must retain its physical vacuum normalization, higher Tor, and the current compatibility (19).

The completed result is therefore a finite holomorphic edge, a canonical trace-zero operator correction, its actual degree-zero derived \(C_2\) primitive, and an evaluated comparison with the primal elliptic correction. The unresolved step is the natural higher current and selected-evaluator compatibility. No universal divisibility proof or qualifying counterexample is obtained.
