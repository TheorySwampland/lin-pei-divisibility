# Complete weight-five boundary and its polar transport

Eleventh-batch research, 2026-10-28. The genuine denominator-three cap for \(g=L_{-3}p\), with \(p\) a true weight-two primary, belongs to an explicit complete sphere relation. That relation reduces to an original current-dual translation cycle, without splitting the original physical dual or clearing its Gram matrix. If the original functional annihilates translated currents, the weight-five cycle has an actual integral primitive. In particular, this applies to the accepted current-free counterexample to blanket mixed-cap integrality.

The [entry](../ENTRY.md) was reread in full. The full five-residue source and Hasse identities from [the finite sphere calculation](holomorphic-cycle-period.md), [the translation residue](finite-sphere-period-saturation.md#an-explicit-translation-residue-removes-the-good-indices), and [the polar source](polar-primitive-residue.md) are accepted inputs. The derivations here are not independently reviewed. Polar transport is developed below; a sphere primitive alone is not asserted to cancel the complete selected marked functional.

## Original source

Let \(S\) be the accepted conformal seed over the DVR \(R\). Retain its original normalized form \(B\), literal graded dual \(S^\vee\), and physical identification \(S^\vee\simeq S^\#\). Put

\[
T=L_{-1},\qquad p\in S_2,\quad L_jp=0\ (j>0),\qquad
\varphi\in S_2^\vee,\qquad g=L_{-3}p.
\tag{1}
\]

With \(\varphi_0(\mathbf1)=1\), write

\[
Q(a,m;\psi)=[a;m;\psi;\mathbf1],\qquad
q_\omega=Q(\omega,1;\varphi_0),\qquad
t(\chi)=Q(\omega,0;\chi).
\]

Define the actual composed functionals

\[
\boxed{
r=\varphi(p),\qquad
\chi=\varphi\circ p_0\in S_1^\vee,\qquad
\lambda=\varphi\circ T\in S_1^\vee,\qquad
\nu=\lambda\circ p_1\in S_1^\vee.
}
\tag{2}
\]

These are maps on the original seed grades. No primal representative of \(\varphi\), \(\lambda\), or \(\nu\) is assumed.

## Every residue of the weight-five source

Take the raw ordered two-current chain

\[
\mathcal C=\frac{z_2^2}{z_1-z_2}\,
T\omega\otimes p\otimes\varphi\otimes\mathbf1.
\tag{3}
\]

The general five-row formula gives a negative collision and both endpoint pairs. The first-current zero row is zero because \((T\omega)_j\mathbf1=0\) for \(j\ge0\). Its infinity row is zero because
\((T\omega)_{-j-1}=(j+1)L_{-j-3}\) raises weight by at least three, beyond the support of \(\varphi\). The second-current zero row also kills the vacuum. The complete second-current infinity row is

\[
Q(T\omega,0;\varphi p_1)
+Q(T\omega,1;\varphi p_0)
+Q(T\omega,2;\varphi p_{-1}).
\tag{4}
\]

Every larger index has negative literal-dual grade. The full Hasse relation and vacuum creation turn (4) into \(-t(\chi)-2r q_\omega\). Its index-zero term is Hasse-zero, rather than omitted. Since \((T\omega)_{-1}p=L_{-3}p\), the complete boundary is

\[
\boxed{
d_2\mathcal C=-Q(g,2;\varphi)-t(\chi)-2r q_\omega.
}
\tag{5}
\]

## Finite reduction of the remaining endpoint

Introduce three further actual two-current chains:

\[
\begin{aligned}
\mathcal A&=p\otimes\omega\otimes\varphi\otimes\mathbf1,\\
\mathcal E&=z_2\,\omega\otimes p\otimes\lambda\otimes\mathbf1,\\
\mathcal B&=z_2^2\,\omega\otimes\omega\otimes\varphi_0\otimes\mathbf1.
\end{aligned}
\tag{6}
\]

Primariness and skew symmetry give \(p_0\omega=Tp\). Thus the collision of \(\mathcal A\) is Hasse-zero; its two nonzero infinity rows give

\[
d_2\mathcal A=t(\chi)-Q(p,0;\lambda).
\tag{7}
\]

The translation chain \(\mathcal E\) has collision \(-Q(Tp,1;\lambda)=Q(p,0;\lambda)\), first-current infinity row \(Q(p,1;\lambda T)=0\), and second-current infinity row \(-t(\lambda p_1)\). The zero of \(\lambda T\) is its literal value on \(S_0\), namely \(\varphi(T^2\mathbf1)=0\). Hence

\[
d_2\mathcal E=Q(p,0;\lambda)-t(\nu).
\tag{8}
\]

The unchanged stress chain has \(d_2\mathcal B=2q_\omega\); its possible infinity contact is \(\varphi_0L_1\) on \(S_1\), which is zero. Combining all four complete boundaries proves

\[
\boxed{
\Phi=-\mathcal C-\mathcal A-\mathcal E-r\mathcal B,
\qquad
d_2\Phi=Q(g,2;\varphi)+t(\nu).
}
\tag{9}
\]

This is a finite integral source relation, with no division by two or three. It gives
\([Q(g,2;\varphi)]=-[t(\varphi T p_1)]\) in the original sphere homology. The only retained carrier is an original grade-one translation functional; a new primary or Griess period is unnecessary for this descendant.

If \(\varphi T=0\), then \(\mathcal E=0\), \(\nu=0\), and

\[
\boxed{
Q(g,2;\varphi)=d_2(-\mathcal C-\mathcal A-r\mathcal B).
}
\tag{10}
\]

This hypothesis holds whenever \(S_1=0\). It also holds for a physical dual represented by a true weight-two primary, because \(B(a_\varphi,Tx)=B(L_1a_\varphi,x)=0\). No integral primary decomposition is required.

When \(S_1=0\), the functional \(\chi\) vanishes as well. Then \(d_2\mathcal A=0\), and the still shorter actual primitive is \(-\mathcal C-r\mathcal B\). The three-chain expression (10) is retained below because its same labelled \(\mathcal A\) row is useful for comparing primary physical duals when currents are present.

The physical representing vector of the last functional is also explicit. If \(a_\varphi=\Gamma_2^{-1}\varphi\) for the original grade-two Gram matrix, then

\[
\nu(x)=B(p_1L_1a_\varphi,x),\qquad x\in S_1.
\tag{11}
\]

This uses \(p_1^\dagger=p_1\), since \(p\) is a true weight-two primary. The vector \(p_1L_1a_\varphi\) lies in \(S_1^\#\); primal membership is not asserted. The accepted current relation \([Q(x,0;\varphi_0)]=[t(\kappa_x)]\), where \(\kappa_x=-B(x,-)\), may be applied if an actual primal representative is available. Equation (11) does not manufacture one.

## The actual fractional face belongs to this primitive

Use the original good CM model and normalization

\[
Y^2=X^3+\beta X^2-X,\quad \beta^2=-3,\quad
\eta=\frac{dX}{2Y},\quad z=-X/Y,\quad
\epsilon(\mathbf1)=a=P_V(0).
\tag{12}
\]

The fixed Hodge unit is the previously prescribed \(16^n\), and \(c_6=-96\beta\). With
\(\Xi=(3L_{-4}+L_{-2}^2)\mathbf1\), the accepted complete weight-four functional is
\(\epsilon(v)=-aB(v,\Xi)/6\). For the present descendant the actual adjoint contraction is particularly simple:

\[
\boxed{
R_g=\sum_{j\ge0}(L_1^{[j]}g)_{6-j}\Xi
=16(11-54n)p.
}
\tag{13}
\]

Here \(L_1g=4L_{-2}p\), \(L_1^{[2]}g=6Tp\), and \(L_1^{[3]}g=8p\), so
\(R_g=g_6\Xi+4(L_{-2}p)_5\Xi-16p_3\Xi\). The finite mode calculation is

\[
\begin{array}{c|c}
\text{actual mode output}&\text{coefficient of }p\\ \hline
g_6\Xi&-736-2784n\\
(L_{-2}p)_5\Xi&332+480n\\
p_3\Xi&26.
\end{array}
\]

Thus the fractional face formula holds for the entire original functional, without a primary projection of its physical dual:

\[
\boxed{
\epsilon(g_2a_\varphi)
=\frac a6\varphi(R_g)
=\frac83(11-54n)a\,r.
}
\tag{14}
\]

The original Gram matrix has canceled only through \(B(a_\varphi,p)=\varphi(p)\). At a ternary prime the coefficient after \(1/3\) in (14) is a unit.

For the accepted [current-free example](higher-mixed-cm-period.md#an-eligible-counterexample-to-blanket-mixed-cap-integrality), \(U=V^{\otimes2}\), \(c_U=144\), \(p=\omega_1-\omega_2\), and the actual physical dual is \(a_\varphi=p/72\) in the stated conformal refinement. It has \(r=1\) and \(\lambda=\nu=0\). Therefore

\[
\epsilon_U(g_2a_\varphi)=-\frac{2504}{3}P_V(0)^2\notin R,
\qquad
Q(g,2;\varphi)=d_2(-\mathcal C-\mathcal A-\mathcal B).
\tag{15}
\]

The right side is an actual integral primitive of the very sphere cycle whose resonant CM face is nonintegral. It does not say that the isolated map \(Q(g,2;\varphi)\mapsto\epsilon(g_2a_\varphi)\) factors through sphere homology. Its global polar, frame, and overlap correction is exactly what must be evaluated.

## Exact polar multiplication commutator

Write

\[
\mathsf J(b;F;\psi;v)=F(z)b\otimes\psi\otimes v.
\]

Fix the actual local expression \(K\) of a polar coefficient, and specify its placement: multiply each raw ordered two-current term in (9) by \(K(z_2)\). Set

\[
H(z)=z^2K(z),\qquad M(z)=zK(z),
\tag{16}
\]

and let \(\mathcal C_K,\mathcal A_K,\mathcal E_K,\mathcal B_K\) denote the resulting four raw chains. Put
\(\Phi_K=-\mathcal C_K-\mathcal A_K-\mathcal E_K-r\mathcal B_K\).
Multiplication is performed before the Hasse quotient; it is not an endomorphism of that quotient.

For the separate Laurent expansions at zero and infinity, define the actual finite endpoint operations

\[
\begin{aligned}
U_j(H;p)&=\sum_\ell H_\ell^0p_{\ell+j}\mathbf1,&
V_j(H;p)&=\sum_\ell H_\ell^\infty\varphi\circ p_{\ell-j-1},\\
\Omega^0(F)&=\sum_\ell F_\ell^0\omega_\ell\mathbf1,&
\Omega^\infty(F;\psi)&=\sum_\ell F_\ell^\infty\psi\circ\omega_\ell,\\
P^0(F)&=\sum_\ell F_\ell^0p_\ell\mathbf1,&
P^\infty(F;\psi)&=\sum_\ell F_\ell^\infty\psi\circ p_\ell.
\end{aligned}
\tag{17}
\]

Pole order bounds the vacuum-creation sums, and the largest infinity exponent bounds the composed dual grades. For a formal coefficient the same assertion applies at each retained finite jet. All functionals in (17) remain literal precompositions on the original seed.

Here are the four complete commutators at the two original endpoints. Each compares the weighted raw chain with multiplication of its displayed unweighted boundary in (5), (7), (8), or \(d\mathcal B=2q_\omega\):

\[
\boxed{
\begin{aligned}
\mathcal D_C(K)={}&
\sum_{j\ge0}(j+1)
\mathsf J(\omega;z^{-j-2};\varphi;U_j(H;p))\\
&-\sum_{j\ge1}j
\mathsf J(\omega;z^{j-1};V_j(H;p);\mathbf1)\\
&+\mathsf J(\omega;K;\chi;\mathbf1)
+2r\mathsf J(\omega;zK;\varphi_0;\mathbf1),\\[2mm]
\mathcal D_A(K)={}&
\mathsf J(p;K';\varphi;\mathbf1)
+\mathsf J(p;1;\varphi;\Omega^0(K))\\
&-\mathsf J(p;1;\Omega^\infty(K;\varphi);\mathbf1)
+\mathsf J(p;K;\lambda;\mathbf1),\\[2mm]
\mathcal D_E(K)={}&
\mathsf J(p;zK';\lambda;\mathbf1)
+\mathsf J(\omega;1;\lambda;P^0(M))\\
&-\mathsf J(\omega;1;P^\infty(M;\lambda);\mathbf1)
+\mathsf J(\omega;K;\nu;\mathbf1),\\[2mm]
\mathcal D_B(K)={}&
\mathsf J(\omega;z^2K';\varphi_0;\mathbf1)
+\mathsf J(\omega;1;\varphi_0;\Omega^0(H))\\
&-\mathsf J(\omega;1;\Omega^\infty(H;\varphi_0);\mathbf1).
\end{aligned}}
\tag{18}
\]

For example, the complete first chain has

\[
\begin{aligned}
d_2\mathcal C_K={}&-\mathsf J(g;H;\varphi;\mathbf1)\\
&+\sum_{j\ge0}(j+1)\mathsf J(\omega;z^{-j-2};\varphi;U_j(H;p))\\
&-\sum_{j\ge1}j\mathsf J(\omega;z^{j-1};V_j(H;p);\mathbf1),
\end{aligned}
\tag{19}
\]

with its two first-current endpoints still zero for the exact grade and creation reasons used in (4). The other three collisions are respectively
\(-\mathsf J(Tp;K)\), \(-\mathsf J(Tp;M)\), and \(-\mathsf J(T\omega;H)\).
The exact first Hasse relation moves the derivative onto the whole coefficient. Subtracting the displayed unweighted boundaries gives precisely \(K'\), \(M'-K=zK'\), and \(H'-2zK=z^2K'\) in (18).

Consequently, with

\[
\mathcal R^{0,\infty}(K)
=-\mathcal D_C(K)-\mathcal D_A(K)-\mathcal D_E(K)-r\mathcal D_B(K),
\tag{20}
\]

the complete original-endpoint relation is

\[
\boxed{
d_2\Phi_K
=\mathsf J(g;H;\varphi;\mathbf1)
+\mathsf J(\omega;K;\nu;\mathbf1)
+\mathcal R^{0,\infty}(K)
+\mathcal R^{\mathrm{new}}(K).
}
\tag{21}
\]

The new-pole term is specified below. Every \(\mathcal D_*(1)\) is exactly zero. In \(\mathcal D_C(1)\), the infinity modes are \(V_1=\chi\), \(V_2=r\varphi_0\). In \(\mathcal D_A(1)\), \(\Omega^\infty(1;\varphi)=\lambda\). In \(\mathcal D_E(1)\), \(P^\infty(z;\lambda)=\nu\). In \(\mathcal D_B(1)\), the remaining infinity functional is \(\varphi_0L_1=0\). These exact cancellations recover (9).

For \(\lambda=0\), the entire \(\mathcal E_K\) chain and its commutator vanish, but the other infinity functionals in (18) usually do not. In particular, (15) does not allow deletion of \(\mathcal D_A(K)\) or \(\mathcal D_B(K)\).

If \(S_1=0\), one may instead transport the shorter primitive \(\Psi=-\mathcal C-r\mathcal B\). Its correction is \(-\mathcal D_C-r\mathcal D_B\), together with those two chains' polar and seam faces. The difference \(\Phi_K-\Psi_K=-\mathcal A_K\) has boundary \(-\mathcal D_A(K)\) and its own polar and seam faces. Thus removing the closed unweighted \(\mathcal A\) row is an explicit change of primitive; its weighted correction is not silently declared zero.

The derivative terms in (18) are in the stated additive coordinate. In the multiplicative current frame, for a homogeneous state \(b\in S_h\), set

\[
J_F(b)=\operatorname{Res}_{z=0}
F(1+z)(1+z)^{h-1}Y(b,z)\,dz.
\]

The exact full-frame identity is

\[
[T+L_0,J_F(b)]=-J_{D_xF}(b),\qquad D_x=x\partial_x.
\tag{21a}
\]

It follows by differentiating the entire coefficient, including \((1+z)^{h-1}\). Thus a transported \(K'\) term carries the state-frame contact as well; its multiplicative derivative is not obtained by dropping that contact.

## Every additional polar endpoint

For a new polar point \(s\), retain its actual module label \(v_s\); a propagated vacuum is used only when that is the specified label. In an additive coordinate \(t=w-s\), put

\[
\operatorname{Ins}_s(a;F(z,w);b;\psi)
=\operatorname{Res}_{w=s}
F(z,w)\,a\otimes\psi\otimes\mathbf1\otimes
Y_s(b,t)v_s\,dw.
\tag{22}
\]

The created state remains at \(s\), with the remaining current at \(z\). The complete new-pole term in (21) is

\[
\boxed{
\begin{aligned}
\mathcal R^{\mathrm{new}}_s(K)={}&
-\operatorname{Ins}_s\left(T\omega;
\frac{H(w)}{z-w};p;\varphi\right)
-\operatorname{Ins}_s(p;K(w);\omega;\varphi)\\
&-\operatorname{Ins}_s(\omega;M(w);p;\lambda)
-r\operatorname{Ins}_s(\omega;H(w);\omega;\varphi_0).
\end{aligned}}
\tag{23}
\]

Summing over the actual additional poles gives \(\mathcal R^{\mathrm{new}}\). This is a finite OPE extraction for each retained input. Moving \(T\) off the remaining current in its first row replaces \(T\omega\) by \(\omega\) and \(H(w)/(z-w)\) by \(H(w)/(z-w)^2\), retaining its displayed minus sign. After a frame change this derivative acts on the entire transported coefficient, including the state and differential frames.

For the original collective cubic coefficient

\[
K(z,q)=\frac{X((1+z)^3,q^3)-X(1+z,q)^3}{3},
\]

the two nonidentity generic torsion caps use \(s=\xi-1\), \(\xi^3=1\), \(\xi\ne1\), and the actual parameter \(x=\xi(1+t)\). Its fixed logarithmic principal part is \(dt/(27t^2)\). Every inserted second state in (23) has weight two. For a vacuum cap, the fully framed operation is

\[
\mathscr P_\xi^2(f;b,\mathbf1)
=\frac{\xi^2}{27}\left(
f(s)Tb+(2f(s)+\xi f'(s))b\right).
\tag{24}
\]

Thus the four exact created-state rows are

\[
\boxed{
\begin{aligned}
\mathcal R^{\mathrm{new}}_\xi={}-\frac{\xi^2}{27}\bigg\{&
\left[T\omega\otimes
\left(\frac{s^2}{z-s}Tp+
\left(\frac{2s^2}{z-s}
+\xi\left(\frac{2s}{z-s}+\frac{s^2}{(z-s)^2}\right)\right)p\right)\right]_{\varphi}\\
&+[p\otimes(T\omega+2\omega)]_{\varphi}\\
&+[\omega\otimes(sTp+(2s+\xi)p)]_{\lambda}\\
&+r[\omega\otimes(s^2T\omega+(2s^2+2\xi s)\omega)]_{\varphi_0}
\bigg\}.
\end{aligned}}
\tag{25}
\]

The bracket retains the remaining current, its indicated coefficient, the created state at the cap, the labelled original functional, and the zero-endpoint vacuum. A nonvacuum cap uses the full mode extraction in (22), with all regular coefficients meeting singular modes, rather than (24). The two generic caps are not declared disjoint integral sections of the coalescing torsion divisor. In particular, the coefficient \(1/27\) is unchanged.

The identity endpoint of this same collective coefficient is finite and explicit as well. Put \(c(q)=1/27-\sum_{m\ge1}\sigma_3(m)q^m\) and \((b_0,b_1,b_2,b_3)=(1/3,1,1,1/3)\). Its bare additive principal part is

\[
K=-\frac1{3z^6}-\frac1{z^5}-\frac1{z^4}-\frac1{3z^3}
+\frac{c(q)}{z^2}+\frac{c(q)}z+O(1).
\]

Therefore the zero-endpoint vectors in (18) are exactly

\[
\begin{aligned}
U_j(H;p)&=-\sum_{d+j\le3}b_{d+j}T^{[d]}p,\\
\Omega^0(H)&=-\sum_{d=0}^3b_dT^{[d]}\omega,\\
\Omega^0(K)&=c(q)(\omega+T\omega)
-\tfrac13T^{[2]}\omega-T^{[3]}\omega-T^{[4]}\omega-\tfrac13T^{[5]}\omega,\\
P^0(M)&=c(q)p-\tfrac13Tp-T^{[2]}p-T^{[3]}p-\tfrac13T^{[4]}p.
\end{aligned}
\tag{25a}
\]

The last line is the additional endpoint from reducing \(J\) by \(\mathcal E\). The regular coefficients still enter every singular original module endpoint and the infinity operations. They are given, at each retained order, by the actual finite rational function

\[
[q^m]K(z,q)=\frac13\left(
\mathbf1_{3\mid m}X_{m/3}((1+z)^3)
-\sum_{a+b+c=m}X_a(1+z)X_b(1+z)X_c(1+z)\right),
\tag{25b}
\]

where \(X_0(x)=x/(x-1)^2\) and \(X_m(x)=\sum_{d\mid m}d(x^d+x^{-d}-2)\) for \(m>0\). Expanding (25b) at infinity and using (17) specifies every original composed dual there. At a fixed \(q\)-jet order \(N\), the surviving infinity functionals in (18) have grades at most \(N+1\); this is a finite source bound, not an identification with a truncated or quotient dual.

## Actual overlap seam

Neither (18) nor (23) asserts that a local scalar expression \(K\) is elliptic, or that its sphere primitive glues. On an actual coordinate cover, retain the complete VOA and opposite-dual transport \(\mathcal T_{ij}\). The required seam is the literal cochain

\[
\boxed{
(\delta_{\check C}\Phi_K)_{ij}
=\Phi_{K,j}-\mathcal T_{ij}\Phi_{K,i}.
}
\tag{26}
\]

Here \(\mathcal T_{ij}\) acts on every coefficient tensor, both current states, and the original endpoint functional. It includes the lower-state action on \(T\omega\); no primary transformation rule is substituted for this descendant. If a global coefficient is supplied as a section rather than as an invariant scalar, its actual transition law is part of this input.

The scalar portion of the Tate seam can be made explicit without assuming periodicity. Put \(x=1+z\) and

\[
\Delta_K(x)=K(qx)-K(x),\qquad
H(x)=(x-1)^2K(x),\quad M(x)=(x-1)K(x).
\]

Then the four scalar coefficients in \(\Phi_K\) have the exact overlap differences

\[
\boxed{
\begin{aligned}
\Delta K={}&\Delta_K,\\
M(qx)-M(x)={}&(q-1)xK(x)+(qx-1)\Delta_K(x),\\
H(qx)-H(x)={}&\bigl((q^2-1)x^2-2(q-1)x\bigr)K(x)
+(qx-1)^2\Delta_K(x).
\end{aligned}}
\tag{27}
\]

For \(F(x_1,x_2)=(x_2-1)^2K(x_2)/(x_1-x_2)\), its two coordinate seams are

\[
\boxed{
\begin{aligned}
F(qx_1,x_2)-F(x_1,x_2)
={}&\frac{(1-q)x_1(x_2-1)^2K(x_2)}
{(qx_1-x_2)(x_1-x_2)},\\
F(x_1,qx_2)-F(x_1,x_2)
={}&\frac{(q-1)x_2K(x_2)
\bigl(x_1((q+1)x_2-2)-qx_2^2+1\bigr)}
{(x_1-qx_2)(x_1-x_2)}\\
&+\frac{(qx_2-1)^2\Delta_K(x_2)}{x_1-qx_2}.
\end{aligned}}
\tag{28}
\]

These are coefficient differences before the complete state and differential transport in (26). Even an independently justified \(\Delta_K=0\) would leave the displayed polynomial and Cauchy seams. A global balanced Cauchy kernel could replace this presentation only with its actual regular diagonal and marked-pole correction supplied.

If the selected coefficient instead depends on both insertion variables, its placement is additional required input; the one-variable formula (18) is not silently applied to it. For that case there is a direct exact five-face rule. For any retained coefficient \(F(z,w)\) and labels \(a,b,\psi,\mathbf1\), the boundary is

\[
\begin{aligned}
d_2(Fa\otimes b\otimes\psi\otimes\mathbf1)
={}&-\sum_m\mathsf J(a_m b;[t^m]F(w+t,w);\psi;\mathbf1)\\
&-\sum_m\mathsf J(b;[z^m]_0F(z,w);\psi;a_m\mathbf1)\\
&+\sum_m\mathsf J(b;[z^m]_\infty F(z,w);\psi a_m;\mathbf1)\\
&+\sum_m\mathsf J(a;[w^m]_0F(z,w);\psi;b_m\mathbf1)\\
&-\sum_m\mathsf J(a;[w^m]_\infty F(z,w);\psi b_m;\mathbf1),
\end{aligned}
\tag{29}
\]

supplemented by the actual other polar points. The Laurent coefficients are in the indicated variable, and the remaining coordinate is renamed in \(\mathsf J\). Formula (29) fixes all signs and all composed functionals for any specified placement. For example, if a two-variable multiplier is regular along the diagonal, the collision of \(\mathcal C\) additionally contains the exact rows
\(\mathsf J(Tp;w^2\partial_1^{[2]}K|_\Delta;\varphi;\mathbf1)
+4\mathsf J(p;w^2\partial_1^{[3]}K|_\Delta;\varphi;\mathbf1)\).
They cannot be suppressed by calling that multiplier global.

## Replacement in the original marked source

Use the original total-source sign convention \(D=d_2+\delta_{\check C}+\text{the retained point, Hasse, and node faces}\). Equations (18)–(29) give the actual replacement

\[
\boxed{
\begin{aligned}
\mathsf J(g;z^2K;\varphi;\mathbf1)
\equiv{}&-\mathsf J(\omega;K;\nu;\mathbf1)
-\mathcal R^{0,\infty}(K)-\mathcal R^{\mathrm{new}}(K)\\
&-\delta_{\check C}\Phi_K
-\text{the specified point, Hasse, and node faces of }\Phi_K
\pmod{\operatorname{im}D}.
\end{aligned}}
\tag{30}
\]

The original attachment coordinate remains

\[
q_{\mathrm{node}}=a_{\mathrm{node}}Y,\qquad
a_{\mathrm{node}}^2=-3\beta,\qquad
a_{\mathrm{node}}^4=-27.
\tag{31}
\]

Every weight-\(h\) state frame retains \(a_{\mathrm{node}}^{-h}\), and a coefficient derivative in the node parameter retains its further \(a_{\mathrm{node}}^{-1}\). A derivative already written as a weight-\((h+1)\) descendant carries that scale in its own state frame, so it is not counted twice. The original functional-dual endpoint uses its full opposite transport. Only an actually paired residue-dual leg permits the corresponding coordinate cancellation. None of these factors is identified with, or used to cancel, the separate \(1/27\) in (25).

If (30) is inserted into an original holomorphic relation with clearing scalar \(\alpha\), that same \(\alpha\), its witness states, and any original \(\alpha^3\) in the ternary source remain. The mode identities do not divide that scalar or replace it by a more convenient clearing.

Equation (30) is the complete finite local residue replacement together with its explicit global gluing requirement. For the actual fractional example (15), the current carrier \(\nu\) vanishes and the stated three-chain primitive transports to the remaining polar and seam rows. Evaluation of those entire rows in the original marked geometry is still required; the calculation proves neither their vanishing nor universal Lin–Pei divisibility. It does replace the isolated fraction by an actual primitive and a fully specified boundary commutator carrying that same original functional.
