# Source selected correlator descent

Research date: 2026-10-27. The [entry](../ENTRY.md) was reread in full for batch 45 from synchronized commit 3e3b2d6. This record evaluates the actual nodal cotangent correlation functions on the original coevaluation sum and all three old returns of the product comparison. It then separates those values from the prescribed arithmetic source value and from the endpoint correction cochain.

The new result is finite. Every old vacuum-current residue is zero after retaining every output state, but the original ordered current has a nonzero, explicitly transported trace period. Its period on the product-comparison boundary is that same trace period. Thus the literal vacuum-residue candidate is not the missing normalized cyclic cochain. No conclusion about every possible corrected extension, the complete native cyclic complex, or the desired divisibility follows.

## The three evaluations to distinguish

Use the actual cotangent vertex algebra \(W=A\oplus\epsilon U\), its invariant form \(B_W\), the original source \(N=A_n\otimes C_n\to\widetilde T=A_n\otimes U_n\), and the selected coevaluation \(\tau=\sum_i p_i\otimes w_i\). The closed three-input tensor from [cotangent cyclic tensor](cotangent-cyclic-tensor.md) has the original value
\[
\boxed{
\frac1{12}\Theta\!\left(\sum_i\lambda\omega\otimes p_i\otimes\epsilon w_i\right)
=\lambda\frac{n d_n}{12}=\mu\quad\text{in }F/R,
\qquad d_n=\dim_F V_n.
}
\tag{1}
\]
Its selected-grade functional is \(\ell(p\otimes\bar w)=\lambda(n/12)B(w,p)\). The dual states in (1) are not replaced by their contraction onto the conformal line.

The literal nodal physical evaluation below is the vacuum matrix coefficient of all the fields, followed by a stated current contour residue. Its covector is \(B_W(\mathbf1,{-})\). This differs from the three-input pairing in (1), where the dual state is a marked input paired with the actual product. The coordinate transports between the two marked presentations are retained below.

The endpoint correction \(\Psi_h\) from [global face correction period](global-face-correction-period.md) is a third evaluation:
\[
\Psi_h([J;w\otimes a])
=\frac{\operatorname{pr}_0(Y_Ja)}d B(w,h).
\tag{2}
\]
When its actual annihilator condition permits the normalized \(h=h_t\), it has \(\Psi_{h_t}(\sigma(v))=\mu\). Its auxiliary scalar extraction and linking coefficient are not the physical vacuum matrix coefficient. Finally, the source projection \(\Theta_{\mathrm{src}}(y,\tau)=\ell(\pi\tau)\) is the already constructed scalar cochain on the source cofiber. Its existence alone does not identify any of these evaluations.

## A full old-current residue calculation

Set the old mark to \(1\), the auxiliary mark to \(t\), and the nodal kernel to \(Z(z)=z/(z-1)\). Let \(b\in A_h\) and \(m\in U_k\) be homogeneous. Define the actual scalar output
\[
\gamma(b,m)=\operatorname{pr}_0(b_{h+k-1}m).
\]
The complete two-field vacuum matrix coefficient of \(b\) and \(\epsilon m\), in the original logarithmic current frame, is the rational one-form
\[
\boxed{
\mathcal V([J_b(f);m])
=f(z)\frac{z^{h-1}}{(z-1)^{h+k}}\gamma(b,m)\,dz.
}
\tag{3}
\]
This uses the full state \(m\). If \(m\) is inhomogeneous, (3) is summed over all its homogeneous components. In particular, for \(b=\lambda\omega\) and \(k\ge2\),
\[
\gamma(\lambda\omega,m)=\lambda B(q_k,m),
\qquad q_k=L_{-k}\mathbf1.
\tag{4}
\]
For a general nonprimary \(b\), (3) uses its actual mode; no quasiprimary replacement is made.

Suppose \(f\) is an actual old scalar kernel: its only marked pole is at \(1\), it is regular in both node frames, and its scalar branch values match when both states are scalar. Then
\[
\boxed{\operatorname{Res}_{z=1}\mathcal V([J_b(f);m])=0.}
\tag{5}
\]
Here is the complete residue argument, including the possible scalar outputs.

* If \(h,k>0\), the form is regular at \(0\), because its factor there is \(z^{h-1}\), and is \(O(z^{-k-1})\,dz\) at infinity. Its only other possible pole is \(1\), so its residue there is zero.
* If \(h=0<k\), the scalar current cannot produce a vacuum from the positive state \(m\), so \(\gamma(b,m)=0\).
* If \(k=0<h\), the creation identity gives \(\gamma(b,m)=0\).
* If \(h=k=0\), the form is a scalar multiple of \(f(z)\,dz/z\). Its two node residues are \(f(0)\) and \(-f(\infty)\). They cancel by the actual matched branch values; neither branch was separately set to zero.

Thus (5) is not a projection that discards lower states. It includes every state that can appear in a collision output. The residue at the auxiliary vacuum mark is also zero, because an old current is regular there and creation has no negative-power term there.

Restoring a root coordinate \(\rho\) replaces the denominator in (3) by \((z-\rho)^{h+k}\) and supplies the actual root frame \(\rho^k\). Differentiating the full form with \(D_\rho\) or \(\delta_{2,\rho}\) commutes with its residue. Hence all corresponding full Hasse residues are zero as well. This includes the state-frame terms, the kernel derivative, and the crossed derivative. It does not assert that any of those chains or rational functions is zero.

## Every original product return is retained

Use \(H_t,K_t,B_r,L_r,C_j\) exactly as defined in [global product cone homotopy](global-product-cone-homotopy.md). Thus \(B_r\), \(H_t(L_r-L_r(t))\), and \(H_t(C_j-C_j(t))\) are the actual old kernels. For \(b=\lambda\omega\), \(a=p_i\in A_n\), \(u=w_i\in U_n\), the complete three old correlation one-forms are
\[
\begin{aligned}
\mathcal V(\Omega_a)
&=\sum_i\sum_{r=-2}^{2n-1}
B_r(z)\frac{z}{(z-1)^{2n-r+1}}
\gamma(\lambda\omega,(p_i)_r w_i)\,dz,\\
\mathcal V(\Omega_b)
&=\sum_i\sum_{r=-1}^{n+1}
H_t(z)(L_r(z)-L_r(t))
\frac{z^{n-1}}{(z-1)^{2n+1-r}}
\gamma(p_i,\lambda L_{r-1}w_i)\,dz,\\
\mathcal V(\Omega_f)
&=\sum_i\sum_{j=-1}^{n+1}
H_t(z)(C_j(z)-C_j(t))
\frac{z^{n-j}}{(z-1)^{2n+1-j}}
\gamma(\lambda L_{j-1}p_i,w_i)\,dz.
\end{aligned}
\tag{6}
\]
All ranges in (6) are the original finite OPE ranges. They retain the normal-product terms, all divided descendants, and the scalar cases at the ends of the ranges. Formula (5) applies term by term. Consequently
\[
\boxed{
\frac1{12}\operatorname{Res}_{1}\mathcal V(\Omega_a)
=\frac1{12}\operatorname{Res}_{1}\mathcal V(\Omega_b)
=\frac1{12}\operatorname{Res}_{1}\mathcal V(\Omega_f)=0.
}
\tag{7}
\]
The same three auxiliary contour periods vanish. These are now actual full cotangent residue calculations, not merely the previously known values \(\Psi_h(\Omega_*)=0\).

There is also no hidden vacuum value in the old coefficient of the original relative cycle. The actual identity \(d\Omega=\mathcal O_{b,a}(u)\) gives
\[
\operatorname{pr}_0\mathcal O_{b,a}(u)
=\operatorname{Res}_{1}\mathcal V(\Omega_{b,a}(u))=0.
\tag{8}
\]
Every mode in \(\mathcal O=(X_aX_b+X_{c_+}-c_0)u\) remains before this equality is evaluated.

## A nonzero old integrand with its original trace

The grade-two coefficient of (6) gives a small explicit check that the old integrands cannot be declared zero. Put \(n=2\). Invariance and \(T\mathbf1=0\) give \(L_1V_1=0\), hence \(L_1^2V_2=0\). The full adjoint and skew-symmetry calculation is
\[
((p_i)_1)^\dagger\omega
=(p_i)_1\omega+(L_1p_i)_0\omega
=2p_i-TL_1p_i.
\]
The additional divided \(L_1^{[2]}\)-term is zero by the preceding identity, and the apparent \(T^{[2]}L_2p_i\)-term vanishes by vacuum creation. Therefore
\[
\boxed{
\sum_i B(\omega,(p_i)_1w_i)
=\operatorname{Tr}_{V_2}(2-TL_1)
=2(d_2-d_1).
}
\tag{9}
\]
The last step uses the rectangular trace equality

\[
\operatorname{Tr}_{V_2}(TL_1)
=\operatorname{Tr}_{V_1}(L_1T)=2d_1.
\]

With \(\delta=t-1\), expansion of the actual coefficient in the first line of (6) gives
\[
B_1(z)
=[x](1+x)K_t(z,1+x)H_t(1+x)
=-\frac{z\bigl[(2+\delta^{-1})(z-1)+1\bigr]}{(z-1)^3}.
\tag{10}
\]
Thus this single retained old return has one-form
\[
-2\lambda(d_2-d_1)
\frac{z^2\bigl[(2+\delta^{-1})(z-1)+1\bigr]}{(z-1)^7}\,dz.
\tag{11}
\]
It can be nonzero as a rational one-form, while its old-mark residue is exactly zero. Equations (9)–(11) are universal grade-two state and trace identities. They are not a test of a particular VOA family or a replacement of the full coevaluation by a stress-field summand.

## The ordered physical period keeps the whole coevaluation

Define \(\Phi_t\) on a displayed one-current configuration to be \(1/12\) times the auxiliary contour residue of its complete nodal vacuum matrix coefficient. For the original ordered selected face put
\[
\mathscr A_n(t)
=\Phi_t\!\left(\sum_i[D_{\lambda\omega};w_i\otimes p_i]\right).
\tag{12}
\]
This is an element of the separated-mark fraction-field coefficient ring, reduced modulo its integral lattice when comparing arithmetic values. Its exact original-coordinate expression follows from the actual transports
\[
A_t=\left(\frac t\delta\right)^{L_0}e^{-(t/\delta)L_1},\qquad
B_t=\left(-\frac1\delta\right)^{L_0}e^{\delta^{-1}L_1}
\]
and the actual transformed conformal current
\[
\mathcal C_G
=\frac1{\delta^2}
\left[t^2L_{-2}-2t(t+1)T+(t^2+4t+1)L_0
-2(t+1)L_1+L_2\right].
\]
Namely,
\[
\boxed{
\mathscr A_n(t)
=\frac\lambda{12}\sum_i B(B_t w_i,\mathcal C_G A_t p_i)
=\frac\lambda{12}\operatorname{Tr}_{V_n}
\bigl(\operatorname{pr}_n B_t^\dagger\mathcal C_G A_t|_{V_n}\bigr).
}
\tag{13}
\]
Every finite divided positive-coordinate return in \(A_t,B_t\) is included. The projection in the trace is the actual graded scalar pairing after those operations, not an earlier projection of the chain or its state labels.

For a fully explicit finite trace expression, write \(\zeta=-t/\delta^2\), and, for \(-2\le j\le2\), set
\[
S_j(n)=\sum_{r\ge\max(0,-j)}
\operatorname{Tr}_{V_n}\bigl(T^{[r+j]}L_jL_1^{[r]}\bigr).
\]
Each sum terminates on \(V_n\). Moving the geometric scalings through the actual operators in (13) gives
\[
\boxed{
\mathscr A_n(t)=\frac{\lambda\zeta^n}{12\delta^2}
\left[t^2S_{-2}(n)+2t(t+1)S_{-1}(n)
+(t^2+4t+1)S_0(n)+2(t+1)S_1(n)+S_2(n)\right].
}
\tag{14}
\]
For example, \(S_0(n)=\sum_r(n-r)\operatorname{Tr}_{V_n}(T^{[r]}L_1^{[r]})\). Its \(r=0\) term is exactly \(nd_n\); the other terms are actual descendants. The endpoint \(v=(\lambda f_{2,n+1}/d)q_n\) by itself does not retain these traces.

At grade two the complete values are
\[
S_{-2}(2)=S_2(2)=0,\qquad
S_{-1}(2)=S_1(2)=2d_1,\qquad
S_0(2)=2d_2+2d_1.
\]
Thus
\[
\boxed{
\mathscr A_2(t)
=\frac{\lambda t^2}{6(t-1)^6}
\left[(t^2+4t+1)d_2+(3t^2+8t+3)d_1\right].
}
\tag{15}
\]
The prescribed source value at this grade is \(\mu=\lambda d_2/6\). Formula (15) is not that constant. No geometric factor or lower-grade return has been canceled to declare it so.

## The physical product-boundary defect

For one original input let \(A_{b,a,u}\) denote the ordered period in (12), before summing \(i\). The two other non-old current terms in the original cycle have exact periods
\[
\boxed{
\begin{aligned}
\Phi_t([D_a;X_bu\otimes\mathbf1])&=-A_{b,a,u},\\
\Phi_t([D_{c_+};u\otimes\mathbf1])&=A_{b,a,u},\\
\Phi_t([D_{c_0\mathbf1};u\otimes\mathbf1])&=0,
\qquad c=Y_ba=c_0\mathbf1+c_+.
\end{aligned}}
\tag{16}
\]
For the first line, use the same complete three-point vacuum one-form as in the ordered period. Its main residue is the actual \(X_bu\)-action. Its auxiliary residue is \(A_{b,a,u}\). For the conformal current the node residues vanish, with its full logarithmic frame retained, so these two residues are opposite. The Cauchy section \(D_a\) with auxiliary vacuum evaluates precisely that resulting main-state correlation.

For the second line, take the actual auxiliary residue of the conformal field first. It gives the entire state \(c=Y_ba\), so the fused section has the same correlation as the ordered face. The scalar part has zero physical correlation against the original positive-weight main state, which proves the third line and permits the displayed \(c_+\). This is evaluation after the complete fusion, not deletion of a scalar face from the chain.

It follows that the three non-old terms do not cancel under this one-contour cochain:
\[
\boxed{
\Phi_t\!\left(\sum_i\kappa_{\lambda\omega,p_i}(w_i)\right)
=\mathscr A_n(t)-(-\mathscr A_n(t))-\mathscr A_n(t)
=\mathscr A_n(t).
}
\tag{17}
\]
The old coefficient has zero vacuum value by (8). Combining (7), (16), and the literal chain identity
\[
\partial(G_{\mathrm{prod}})
=\sum_i\kappa_{\lambda\omega,p_i}(w_i)-\sigma(v)
\]
therefore gives the actual defect
\[
\boxed{(d\Phi_t)(G_{\mathrm{prod}})=\mathscr A_n(t),\qquad
\Phi_t(\sigma(v))=0.}
\tag{18}
\]
Here \(G_{\mathrm{prod}}=(\sum_i\mathcal T_{\lambda\omega,p_i}(w_i),-\sum_i\Omega_{\lambda\omega,p_i}(w_i))\) includes all three old families and their signs. The contour cochain is not assumed closed on this collision parent; (18) computes its failure. In particular, a presumed cancellation of the three non-old periods would have the wrong main-action sign.

## The selected lift and its full Hasse components

Return to the original \(LH\) selected lift in [native selected source rotation](native-selected-source-rotation.md), with
\[
v=r(\tau),\qquad c=r(d\tau)=dv,\qquad h=c/2\in U.
\]
The relation \(d\tau\in N\) is the given original source branch. It is not inferred from \(dv\in C\). On the selected coevaluation, \(v\) and every state in \(Kv,H_{\mathrm{st}}v\) have positive weight, where
\[
K=T+L_0,\qquad
H_{\mathrm{st}}=T^{[2]}+TL_0+\binom{L_0}{2}.
\]
Every physical configuration underlying \(P(v),Q(v),\sigma(v),E_{Kv}\), their \(C\)-resolution entries, and their rotated unit versions has exactly one positive dual state and otherwise ordinary vacuum states or multiples of them. Its complete vacuum correlation function is therefore identically zero. The same is true for all states produced by \(K,H_{\mathrm{st}}\), and every kernel or parameter derivative.

Consequently the physical state/kernel coefficients underlying the following entries are all zero:
\[
\begin{gathered}
z^{\mathrm u}=-p_c+s_C(c)-i e_C(Kc),\qquad
\Theta_\sigma(c)=s_C(c)-\mathsf k_0\sigma(h),\qquad
\Theta_E(Kc)=e_C(Kc)-\mathsf k_0E_{Kh},\\
\alpha[Q(c)+\Gamma_E(c)],\qquad
\ell_c^\alpha=\mathsf u_0(\alpha Q(c))-\mathsf u_0(\alpha\Gamma_E(c)),\qquad
\mathsf u_1V_P(v),\quad\mathsf u_1(\alpha V_Q(v)).
\end{gathered}
\tag{19}
\]
This evaluates every physical component. It does not evaluate a formal source symbol merely by declaring its underlying positive-state correlation zero. In particular, the cycles \(\Theta_\sigma,\Theta_E\), the original free \(C\)-entries, and both Tor layers remain chains with their original origins.

For \(\Gamma^{\mathrm u}=A_\tau-(p_v,\mathbf e(Kv))\), the physical target part is zero in this sense, whereas the outer source symbol \(A_\tau\) still carries its prescribed value \(\mu\). The already defined source projection gives \(\Theta_{\mathrm{src}}(\Gamma^{\mathrm u})=\mu\) and \(\Theta_{\mathrm{src}}(z^{\mathrm u})=0\). Equation (19) does not turn that source projection into a native correlation cochain.

There is an explicit Hasse compensation required if the endpoint normalization (2) is used. In a root frame where the coefficient label \(v\in U_n\) is independent of \(\rho\), the actual root action gives
\[
\boxed{
\Psi_{h_t}(N_0\sigma(v))=n\mu,\qquad
\Psi_{h_t}(H_0\sigma(v))=\binom n2\mu,\qquad
\Psi_{h_t}(N_0E_{Kv})=\Psi_{h_t}(H_0E_{Kv})=0.
}
\tag{20}
\]
Indeed, the root derivatives of the scalar Cauchy kernel are regular at the auxiliary mark. The remaining state terms pair with \(h_t\in H_{I,n}\); \(Tv,T^{[2]}v,TL_0v\) have larger weight, while \(L_0v\) and \(\binom{L_0}{2}v\) give the displayed factors. These larger states were present before evaluation.

If the original section \(v=v(\rho)\) depends on the root parameter, the exact additional first and second terms are
\[
\begin{aligned}
\Psi_{h_t}(N_0\sigma(v))
&=n\Psi_{h_t}(\sigma(v))+\Psi_{h_t}(\sigma(D_\rho v)),\\
\Psi_{h_t}(H_0\sigma(v))
&=\binom n2\Psi_{h_t}(\sigma(v))
+n\Psi_{h_t}(\sigma(D_\rho v))
+\Psi_{h_t}(\sigma(\delta_{2,\rho}v)).
\end{aligned}
\tag{21}
\]
Thus (20) does not suppress the parameter dependence of \(r(\tau)\). The same full product rule applies to a scalar background \(\beta\): \(H(\beta a)=\beta Ha+(D\beta)Na+(\delta_2\beta)a\).

Since \(\mathsf u_0\sigma=(\sigma[\mathsf h_0],-H_0\sigma)\), any comparison retaining the prescribed ordinary source value must supply the matching target-bar component. The potentially nonzero value in (20), or the complete value in (21), can be canceled by such a component. It is not a standalone proof of non-descent. Assigning zero to that target component without proving its required value would simply omit the needed source-bar compensation.

## The regular repair retains an old-symbol period

The companion [native unit plumbing comparison](native-unit-plumbing-comparison.md) gives the exact cost for the original source convention, not only for an alternative primitive. Let \(\mathbf e_\alpha(v)\) denote the weighted original old symbol, including all derivatives of \(\alpha=Z(t/\rho)\), and put
\[
E^{\mathrm{rel}}_\alpha(v)
=\bigl(B(J_{\epsilon v}(\alpha)),-\mathbf e_\alpha(v)\bigr),
\qquad B=\frac d2\mathsf k_1.
\]
With \(A_\tau^{\prime\dagger}=A'_\tau+(0,\mathbf e_\alpha(v))\), the actual comparison gives
\[
\boxed{
\begin{aligned}
\mathcal T\Gamma^\dagger-\mathcal T\Gamma
&=-\mathsf u_1(\alpha V_Q(v))-E^{\mathrm{rel}}_\alpha(v),\\
d\,E^{\mathrm{rel}}_\alpha(v)
&=\partial(0,\mathbf e_{\alpha,C}(c)),\qquad c=dv,\\
\Upsilon_\tau^\dagger-\Upsilon_\tau&=-E^{\mathrm{rel}}_\alpha(v).
\end{aligned}}
\tag{22}
\]
The physical coefficients in this repair are zero by (19). Nevertheless, a normalized relative cochain \(F\) must still evaluate the actual old-symbol term. Its required change is
\[
F(\mathcal T\Gamma^\dagger)-F(\mathcal T\Gamma)
=-F(\mathsf u_1(\alpha V_Q(v)))-F(E^{\mathrm{rel}}_\alpha(v)).
\tag{23}
\]
Closure would imply \(dF(E^{\mathrm{rel}}_\alpha(v))=0\), not that its value is zero. Declaring the source projection to vanish on that term is a specified cochain choice, not an evaluation of the original arithmetic correlator. This period is retained together with the physical \(\alpha Q\) correction and its original \(C\)-entry.

## Finite verdict and remaining compensation

A closed extension of the original selected arithmetic value through the actual product comparison must satisfy
\[
F\!\left(\sum_i\kappa_{\lambda\omega,p_i}(w_i)\right)=\mu
\quad\Longrightarrow\quad
F(\sigma(v))=\mu.
\tag{24}
\]
The literal physical candidate has \(\Phi_t(\sigma(v))=0\), has pullback \(\mathscr A_n(t)\) instead of the prescribed constant \(\mu\), and has the explicitly computed boundary defect (18). It therefore cannot be that closed normalized extension when \(\mu\ne0\). Even if \(\mu=0\), closure would still require its actual defect \(\mathscr A_n(t)\) to vanish or be corrected. This excludes only this specified physical candidate with these prescribed values, not every conceivable normalized cochain.

The endpoint cochain \(\Psi_h\), when its genuine lattice condition holds, gives the required endpoint value and is compatible with the displayed product comparison. Its separate current defect remains the known cup expression. The source projection is closed on the source cofiber but assigns the value through the original source coordinate. Neither fact supplies the missing equality with the physical evaluation.

There is a precise required correction period on an already available chain. If \(F=\Phi_t+\delta\) is to be closed on \(G_{\mathrm{prod}}\) and to retain the prescribed selected normalization, then
\[
\boxed{
\begin{aligned}
\delta\!\left(\sum_i\kappa_{\lambda\omega,p_i}(w_i)\right)&=\mu-\mathscr A_n(t),\\
\delta(\sigma(v))&=\mu,\\
(d\delta)(G_{\mathrm{prod}})&=-\mathscr A_n(t).
\end{aligned}}
\tag{24a}
\]
An ordinary old-coefficient correction \(g\) alone cannot supply that last period while retaining compatibility with the zero old-current values: that compatibility requires \(g(d\Omega)=0\), whereas the only old coefficient of \(\partial G_{\mathrm{prod}}\) is \(d\Omega=\mathcal O\). Allowing \(g(d\Omega)=-\mathscr A_n(t)\) would change the old-source compatibility being preserved. This excludes that restricted correction, not corrections with additional target or unary components.

For a proposed unary compensation there is also a literal available chain, \(\mathsf u_0\sigma(v)=(\sigma(v)[\mathsf h_0],-H_0\sigma(v))\). A cochain \(F^{\mathrm u}\) whose ordinary component is prescribed by \(\Psi_{h_t}\) must obey
\[
\boxed{
F^{\mathrm u}_{\mathrm{target}}(\sigma(v)[\mathsf h_0])
-
\Psi_{h_t}(H_0\sigma(v))
=F^{\mathrm u}(\mathsf u_0\sigma(v)).
}
\tag{24b}
\]
For example, requiring the right side to be zero would require the target-bar period to equal (20), or the full parameter-dependent expression (21). That target component and its compatibility with (24a) have not been constructed. No Connes operator or unprovided higher source chain is substituted for these equations.

The remaining finite compensation must therefore do all of the following in the same source convention: correct the defect (18) while preserving the original coevaluation value (1); retain the original old-return normalization (7)–(8); supply the target-bar values matching (20)–(21); and retain the old-symbol repair period (22)–(23). On the selected lift it must also respect
\[
z^{\mathrm u}=\partial\mathsf k_0P(h)+\Theta_\sigma(c)-i\Theta_E(Kc),
\qquad
\partial c_{\mathrm{sel}}^{\mathrm u}=d\Gamma^{\mathrm u}-z^{\mathrm u}.
\tag{25}
\]
In particular, the known rotated equalities \(\mathcal T\Theta_\sigma=\mathcal T\Theta_E=0\) impose conditions on their full source-bar periods. Their zero physical coefficients in (19) do not establish those conditions. If a normalized closed evaluation did descend, the existing filler of \(\mathcal Tz\) and (25) would give only \(d\mu=0\), not \(\mu=0\).

The calculations here are nodal correlation calculations on the explicitly displayed finite source and collision carrier. The full Tate corrections, the true paired second return, and the original root and unary Tor data remain as in the companion plumbing record. No higher-\(Q\) trace formula, completed cyclic source map, unscaled primitive for the original selected source, or universal arithmetic vanishing is claimed.

The new formulas were checked by author derivation and readback: the old residue argument covers every output-weight case; (9)–(11) retain the complete grade-two old return; (13)–(15) use both original coordinate transports; and (16)–(18) keep the main-residue sign. No unchanged certificate, family divisibility scan, or independent audit was run.
