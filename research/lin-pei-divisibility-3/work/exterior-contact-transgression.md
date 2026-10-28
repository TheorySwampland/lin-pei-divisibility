# Chiral transgression of the exterior contact

Research date: 2026-10-28. An actual two-current chain relates the exterior contact transfer to its normal-product channel, retaining the cross state and all endpoint terms. Its comparison with the doubled tensor-VOA creator primitive leaves an explicit finite sphere one-cycle. The corresponding symmetric-dual vacuum-right cycle is exactly the next flip-equivariant \(H_1\) obstruction. No integral primitive of that residual cycle is asserted.

The unit [ENTRY.md](../ENTRY.md) was reread in full for the eleventh batch. The source is \(\mathcal W=(S\otimes S)^\sigma\), acting on \(\mathcal A=\Lambda^2S\) with its original literal dual and inherited physical pairing factor two.

The input is [the complete collision calculation](exterior-collision-relation.md). It retains the contact \(\mathcal O_{a,b,\varphi}\) in the \(\Delta b\) transfer, and the repeated-label contact
\[
\mathcal K_{\mathrm{merge}}
=(\varphi\wedge\varphi A^2)\otimes(v_1\wedge v_2),
\qquad A=a_m.
\]
All modes below are their full original modes before any grade cutoff. The full-tensor flip-equivariant lifting and its Bockstein are separate from this module-level chiral calculation. These are author derivations awaiting independent review.

## The retained two-current source

For \(u,v\in\mathcal W\), \(\xi\in\mathcal A^\vee\), \(x\in\mathcal A\), the raw degree-two source retains rational kernels with poles at zero, infinity, and the diagonal. The differential is the collision plus all four endpoint residues, and the one-current quotient retains every divided state Hasse relation.

Write
\[
d_1[u;m;\xi;x]=\xi\otimes u_mx-(\xi u_m)\otimes x.
\]
For the actual diagonal-pole cell
\[
\mathcal B_t(u,v;\xi,x)
=\frac{z_2^t}{z_1-z_2}\,u\otimes v\otimes\xi\otimes x,
\]
the complete differential is
\[
\begin{aligned}
d_2\mathcal B_t={}&-[u_{-1}v;t;\xi;x]\\
&+\sum_{r\ge0}[v;t-r-1;\xi;u_rx]\\
&+\sum_{r\ge0}[v;t+r;\xi u_{-r-1};x]\\
&+\sum_{r\ge0}[u;-r-1;\xi;v_{t+r}x]\\
&+\sum_{r\ge0}[u;r;\xi v_{t-r-1};x].
\end{aligned}
\tag{1}
\]
This is the same full residue convention as in the preceding note, now on the actual negative flip module. Every state, functional, and coefficient in (1) is integral. No endpoint term is deleted for having zero scalar trace.

## The next collision for the original contact

Use \(a\in S_h\), \(b\in S_k\), \(n=h+k\), \(\varphi\in S_n^\vee\), and original dual bases \(e_i\in S_k\), \(\eta_i\in S_k^\vee\). Put
\[
\alpha=\Delta a,\quad\beta=\Delta b,\quad
\xi_i=\varphi\wedge\eta_i,\quad
x_i=e_i\wedge\mathbf1,
\quad A=a_{-1}.
\]
The actual degree-two chain is
\[
\boxed{\Xi=\sum_i\mathcal B_{-1}(\beta,\alpha;\xi_i,x_i).}
\tag{2}
\]
It has total conformal degree zero, with original dual grade \(n+k\). The collision state is the literal tensor-VOA equality
\[
\boxed{\beta_{-1}\alpha
=\Delta(b_{-1}a)+\Sigma_{a,b},\qquad
\Sigma_{a,b}=b\otimes a+a\otimes b.}
\tag{3}
\]
Thus the diagonal map is not substituted for a vertex-algebra coproduct. In particular, the cross state in (3) is retained before any module action.

Define
\[
\Theta_U=\sum_i[\Delta(b_{-1}a);-1;\xi_i;x_i],
\qquad
\Theta_\Sigma=\sum_i[\Sigma_{a,b};-1;\xi_i;x_i],
\]
and retain the prior transfer
\[
\Gamma=\sum_i[\beta;-1;\xi_i;Ae_i\wedge\mathbf1].
\]
Expanding all four endpoint families of (1) gives the exact higher comparison
\[
\boxed{d_2\Xi=-\Theta_U-\Theta_\Sigma+\Gamma+\mathcal R,}
\tag{4}
\]
where the complete remainder is
\[
\begin{aligned}
\mathcal R={}&
\sum_{i,r\ge0}[\alpha;-r-2;\xi_i;b_re_i\wedge\mathbf1]\\
&+\sum_{i,r\ge0}[\alpha;r-1;(\varphi b_{-r-1})\wedge\eta_i;x_i]\\
&+[\alpha;-1;\varphi\wedge\varphi_0;b\wedge\mathbf1]\\
&+\sum_i[\beta;-1;\xi_i;e_i\wedge a]\\
&+\sum_{i,r\ge1}[\beta;-r-1;\xi_i;a_{r-1}e_i\wedge\mathbf1]\\
&+\sum_{i,r\ge0}[\beta;r;(\varphi a_{-r-2})\wedge\eta_i;x_i]\\
&+\sum_{i,r\ge0}[\beta;r;\varphi\wedge(\eta_i a_{-r-2});x_i].
\end{aligned}
\tag{5}
\]
The seventh row is a real lower dual path when \(k>h\). The first row can reach the original grade \(2k-r-1\); it is not restricted to the critical grade. All sums are finite by the original state and dual grade bounds. For example, the first row has \(r\le2k-1\), the second has \(r\le h\), the fifth has \(r\le n\), and the last two have \(r\le k-1\) and \(r\le k-h-1\), respectively. A negative upper bound means the corresponding row is zero.

The comparison (4) is an actual integral two-current primitive relating the sequential transfer to the normal-product channel. Its collision term and seven endpoint pieces have not been replaced by identities of finite matrices. Applying \(d_1\), and using the prior exact formula \(d_1\Gamma=c_G/f+\mathcal O\), yields
\[
\boxed{\mathcal O
=d_1(\Theta_U+\Theta_\Sigma-\mathcal R)-c_G/f.}
\tag{6}
\]
Here \(c_G/f\) denotes the already specified integral tensor, without division of a source by a nonunit. Formula (6) does not make \(\mathcal O\) a boundary: it replaces its primitive by one containing the actual cross-state current \(\Theta_\Sigma\). The chain witnessing that replacement is precisely (2).

## A two-current transfer of the repeated-label contact

Let \(A=a_m\) have positive degree \(d\), take \(v_1,v_2\in S_q\), \(\varphi\in S_p^\vee\), with \(p=q+d\), and put
\[
x=v_1\wedge v_2,\qquad
\chi=\varphi A,\qquad
\xi=\varphi\wedge\chi,\qquad
\kappa=\varphi\wedge\varphi A^2.
\]
Let \(b\in S_k\), and use the genuine degree-zero mode \(B=b_{k-1}\). Write \(\widehat A=(\Delta a)_m\), \(\widehat B=(\Delta b)_{k-1}\) for their complete exterior actions. The monomial two-current chain
\[
\mathcal M=z_1^mz_2^{k-1}\,
\Delta a\otimes\Delta b\otimes\xi\otimes x
\]
has full differential
\[
\begin{aligned}
d_2\mathcal M={}&-\mathcal C_{A,B}
+[\Delta a;m;\xi;\widehat Bx]
-[\Delta b;k-1;\xi;\widehat Ax]\\
&+[\Delta b;k-1;\kappa;x]\\
&-[\Delta a;m;
(\varphi B)\wedge\chi+\varphi\wedge\varphi AB;x],
\end{aligned}
\tag{7}
\]
with the actual collision current
\[
\mathcal C_{A,B}
=\sum_{j\ge0}\binom mj
[\Delta(a_jb);m+k-1-j;\xi;x].
\tag{8}
\]
These generalized binomial coefficients are integral, and the collision sum is finite. The third endpoint term in (7) is exactly the current transfer of \(\mathcal K_{\mathrm{merge}}=\kappa\otimes x\), because
\(\xi\widehat A=(\varphi A)\wedge(\varphi A)+\varphi\wedge\varphi A^2=\kappa\).

Its next complete differential is
\[
\boxed{
d_1[\Delta b;k-1;\kappa;x]
=\kappa\otimes\widehat Bx
-\left((\varphi B)\wedge\varphi A^2
+\varphi\wedge\varphi A^2B\right)\otimes x.}
\tag{9}
\]
Thus the actual next comparison retains the triple-mode path \(\varphi A^2B\), on grade \(2q-p\), as well as the cross functional \((\varphi B)\wedge\varphi A^2\). Moving \(B\) through this path uses
\[
A^2B=BA^2+[A,B]A+A[A,B],
\]
and (8) is its actual current commutator source. No square of a finite zero extension is used. Formula (7) supplies a genuine integral degree-two coherence; it does not annihilate \(\kappa\otimes x\).

## The actual comparison with the doubled creator

Put \(\mathcal T=S\otimes S\), let \(\tau\) be its flip, and write
\[
j(u\wedge v)=u\otimes v-v\otimes u,
\qquad
j^\vee(\phi\wedge\eta)=\phi\otimes\eta-\eta\otimes\phi.
\]
There is a canonical integral map \(\mathsf D\) from the sphere source of \(\mathcal W\) with negative flip coefficients into the full tensor-VOA sphere source: retain every invariant current and scalar kernel, and send the endpoint pair \(\xi\otimes x\) to \(j^\vee\xi\otimes jx\). Since invariant modes preserve the flip sectors, \(\mathsf D\) commutes with both endpoint residues and the collision residue. In particular,
\[
d\mathsf D=\mathsf Dd.
\tag{10}
\]
This map uses original tensor duals. It sends a physical exterior cap to twice its original half-normalized tensor cap. It does not remove the physical factor two.

Use the actual creator \(\mathsf H\) of the full tensor VOA, as in [the undoubled comparison](undoubled-creator-comparison.md#the-actual-tensor-sphere-source). Its formula is
\[
\mathsf H(\Phi\otimes X)=[X;-1;\Phi;\mathbf1_{\mathcal T}],
\qquad d\mathsf H(p)=p-\epsilon(p)c_0.
\tag{11}
\]
For the specific transfer (4), set
\[
\Phi_i=j^\vee(\varphi\wedge\eta_i),\qquad
X_i=j(Ae_i\wedge\mathbf1).
\]
Thus \(X_i\) has physical weight \(n\), while \(\Phi_i\) has grade \(n+k\). The original contact relation gives the integral one-cycle
\[
\boxed{
Z_{\mathcal O}
=\mathsf D\Gamma
-\mathsf H\bigl(\mathsf D(c_G/f)\bigr)
-\mathsf H\bigl(\mathsf D\mathcal O\bigr),
\qquad dZ_{\mathcal O}=0.}
\tag{12}
\]
Both zero-chain terms retain their individual full original-dual formulas; their zero evaluations are used only in checking the displayed differential.

There is an actual integral two-current chain in the full tensor sphere source:
\[
\boxed{
\mathcal B_{\mathrm{create}}
=\sum_i\frac{1}{z_2(z_1-z_2)}\,
\beta\otimes X_i\otimes\Phi_i\otimes\mathbf1_{\mathcal T}.}
\tag{13}
\]
Its second inserted state is the actual antisymmetric tensor state \(X_i\). Thus (13) is a full tensor-VOA chain, while (2) remains the comparison using two invariant currents on the negative flip module. These sources are not identified silently.

Apply all five residues of (1) to (13). Its collision and the \(r=0\) dual endpoint give \(-\mathsf H(d\mathsf D\Gamma)\); its \(r=0\) state endpoint gives \(\mathsf D\Gamma\). The remaining two endpoint families give
\[
\boxed{
Z_{\mathcal O}=d_2\mathcal B_{\mathrm{create}}-\mathcal V_{\mathcal O},}
\tag{14}
\]
where the complete finite residual cycle is
\[
\boxed{
\begin{aligned}
\mathcal V_{\mathcal O}={}&
\sum_i\sum_{r=1}^{n}
[X_i;r-1;\Phi_i\beta_{-r-1};\mathbf1_{\mathcal T}]\\
&+\sum_i\sum_{r=0}^{k-1}
[\beta;r;\Phi_i(X_i)_{-r-2};\mathbf1_{\mathcal T}].
\end{aligned}}
\tag{15}
\]
The first family has original dual grade \(n-r\); the second has original dual grade \(k-r-1\). These are the full modes of \(\beta\) and the full tensor states \(X_i\), composed before any cutoff. Every displayed current index is nonnegative, so each summand is a literal vacuum-right one-cycle by the module vacuum identity. The two families are not removed because their scalar evaluations vanish.

Equation (14) identifies the exact residual class
\[
[Z_{\mathcal O}]=-[\mathcal V_{\mathcal O}]
\quad\text{in }H_1\bigl(C_\bullet^{\mathrm{sp}}(\mathcal T)\bigr).
\tag{16}
\]
Moreover (13)–(15) are strictly flip invariant: \(\beta\) is even, while \(X_i\) and \(\Phi_i\) are odd. This invariant comparison concerns the doubled source. It does not by itself fill the flip difference of an undoubled ordered current lift.

## The exact class required by the undoubled current lift

Choose the ordered original-dual extension used in the companion note, with larger physical grade first. Since \(n>k\), its value on the displayed source is
\[
s(\varphi\wedge\eta_i)=\widetilde\Phi_i:=\varphi\otimes\eta_i.
\]
Let \(I_s\Gamma\) be the corresponding natural current lift. The corrected cycle in [the companion, equation (23)](undoubled-creator-comparison.md#the-next-obstruction-when-the-natural-current-map-is-retained) can be written exactly as
\[
Z_s(\Gamma)=I_s\Gamma-\mathsf H(dI_s\Gamma).
\tag{17}
\]
This equality includes the companion's original-dual extension contact \(c_{\theta_s}\): its creator is part of \(\mathsf H(dI_s\Gamma)\), not discarded.

Let \(\mathcal B_s\) and \(\mathcal V_s\) be (13) and (15) with \(\Phi_i\) replaced by \(\widetilde\Phi_i\). The same full residue calculation gives
\[
\boxed{Z_s(\Gamma)=d_2\mathcal B_s-\mathcal V_s.}
\tag{18}
\]
Put
\[
S_i=\varphi\otimes\eta_i+\eta_i\otimes\varphi,
\]
and define the original symmetric-dual vacuum-right cycle
\[
\boxed{
\begin{aligned}
\mathfrak V_{\mathcal O}={}&
\sum_i\sum_{r=1}^{n}
[X_i;r-1;S_i\beta_{-r-1};\mathbf1_{\mathcal T}]\\
&+\sum_i\sum_{r=0}^{k-1}
[\beta;r;S_i(X_i)_{-r-2};\mathbf1_{\mathcal T}].
\end{aligned}}
\tag{19}
\]
The flip changes the sign of \(X_i\), and preserves \(\beta\). Therefore
\[
(\tau-1)\mathcal V_s=-\mathfrak V_{\mathcal O},
\qquad
\boxed{(\tau-1)Z_s(\Gamma)
=d_2\bigl((\tau-1)\mathcal B_s\bigr)
+\mathfrak V_{\mathcal O}.}
\tag{20}
\]
The required next lifting equation in the companion is \(dX_s=(\tau-1)Z_s\). For this actual collision transfer, its obstruction is thus the specific class
\[
\boxed{[(\tau-1)Z_s(\Gamma)]=[\mathfrak V_{\mathcal O}]
\in H_1\bigl(C_\bullet^{\mathrm{sp}}(\mathcal T)\bigr).}
\tag{21}
\]
This identifies an exact original-dual cycle, not only a zero trace. It is flip odd and has norm zero termwise. Neither statement supplies an integral sphere two-chain filling it.

The norm recovers the earlier doubled comparison literally:
\[
(1+\tau)Z_s(\Gamma)=Z_{\mathcal O},\qquad
(1+\tau)\mathcal B_s=\mathcal B_{\mathrm{create}},\qquad
(1+\tau)\mathcal V_s=\mathcal V_{\mathcal O}.
\tag{22}
\]
Accordingly the doubled primitive and the derived degree-zero lift remain valid, while preservation of this natural current map additionally requires an integral primitive of (19). The integral invariant-current comparison (4), the repeated-label coherence (7)–(9), and the full creator comparison (14) all retain their contact terms. No vanishing of (19), no cancellation of the physical factor two, and no complete higher chiral comparison are proved here.

The endpoint-moving formula also has a single integral expression for any mode index. For an actual full tensor current \(q=[u;m;\Phi;X]\), put
\[
\mathcal B_m(q)=\frac{(z_1-z_2)^m}{z_2}\,
u\otimes X\otimes\Phi\otimes\mathbf1_{\mathcal T}.
\]
The full collision and endpoint residues give
\[
\boxed{q-\mathsf H(dq)=d_2\mathcal B_m(q)-\mathcal V_m(q),}
\tag{23}
\]
where
\[
\begin{aligned}
\mathcal V_m(q)={}&
\sum_{r\ge1}(-1)^r\binom mr
[X;r-1;\Phi u_{m-r};\mathbf1_{\mathcal T}]\\
&-\sum_{r\ge0}(-1)^{m+r}\binom mr
[u;r;\Phi X_{m-r-1};\mathbf1_{\mathcal T}].
\end{aligned}
\tag{24}
\]
All coefficients are integral generalized binomial coefficients. Both families are finite on the retained original grades and are vacuum-right cycles. At \(m=-1\), every displayed coefficient is \(+1\), recovering (15). This formula retains the full Hasse mode action for every sign of \(m\).

For the repeated-label source, take
\[
I_s\Gamma_{\mathrm{merge}}
=[\Delta a;m;\varphi\otimes\chi;j(v_1\wedge v_2)],
\qquad\chi=\varphi A.
\]
Its original dual-extension contact is exactly \(\theta_s=-\chi\otimes\chi\): the exterior dual contribution \(\chi\wedge\chi\) is zero, whereas its ordered tensor lift is the displayed symmetric functional. The correction \(F_{1,s}\) retains the creator of this contact, and \(Z_s=I_s\Gamma_{\mathrm{merge}}-\mathsf H(dI_s\Gamma_{\mathrm{merge}})\) still holds. Consequently (23)–(24) identify its precise next obstruction as
\[
\boxed{
[(\tau-1)Z_s(\Gamma_{\mathrm{merge}})]
=[\mathcal V_m(\Delta a;m;
\varphi\otimes\chi+\chi\otimes\varphi;
j(v_1\wedge v_2))].}
\tag{25}
\]
The right side uses the exact finite formula (24). It retains \(\mathcal K_{\mathrm{merge}}\), its symmetric-dual creator defect, and the original lower mode path \(\varphi A^2\) through the boundary of the natural current. No integral filling of (25) is obtained here; it is the explicit residual one-cycle required by the next flip-equivariant lifting equation.
