# Precollision coefficient residue

A point-dependent coefficient can be compared with its diagonal restriction in the original raw two-current source. The difference has a literal divided-difference two-chain; its differential is a finite sum of higher OPE modes and four original endpoint actions. For the actual \(T\omega\otimes u\) and \(\omega\otimes Tu\) primitives, only the first three Hasse coefficients of a regular additional coefficient occur in the collision term. The finite Laurent extension also has an explicit source formula. On the supplied separating target, its completed current sector is exactly zero because the complete unmarked left torus covector annihilates every resulting current descendant. The scalar stress/vacuum row remains tied to its completed endpoint by an explicit equality.

This is an author derivation awaiting review. The [entry](../ENTRY.md) was reread in full. The source and signs are those of [the polar primitive](polar-primitive-residue.md) and [its original marked Čech comparison](selected-polar-cech-seam.md). The calculation precedes fusion, retains the pinned original functional, and does not identify the point and sheet actions.

## Fixed source

Write \(z=x-1\), and retain

\[
K(z,q)=\Delta_3X(1+z,q),\qquad
Q(z,q)=z^2K(z,q),\qquad
F(z_1,z_2)=\frac{Q(z_2,q)}{z_1-z_2}.
\tag{1}
\]

Fix the actual labels \(a,b\in S\), \(\psi\in S^\vee\), and \(v\in S\). A raw ordered two-current chain with coefficient \(f\) is denoted

\[
\mathcal C(f;a,b;\psi,v)
=f(z_1,z_2)a\otimes b\otimes\psi\otimes v.
\tag{2}
\]

No coefficient is moved through the Hasse quotient before applying its differential.

Let \(k(z_1,z_2)\) be the actual retained additional coefficient, regular in the transverse diagonal parameter \(t=z_1-z_2\). Its other marked and polar divisors are allowed and retained. Put

\[
k_\Delta(z)=k(z,z),\qquad
k_r(z)=[t^r]k(z+t,z)=\left.\partial_1^{[r]}k(z_1,z_2)\right|_{z_1=z_2=z}.
\tag{3}
\]

These are integral Hasse coefficient extractions. Define the actual divided difference

\[
\mathfrak d_1k(z_1,z_2)
=\frac{k(z_1,z_2)-k_\Delta(z_2)}{z_1-z_2}
=\sum_{r\ge1}k_r(z_2)(z_1-z_2)^{r-1}.
\tag{4}
\]

The precollision comparison is the literal raw chain

\[
\boxed{
\mathcal D_k(a,b;\psi,v)
=\mathcal C\bigl(Q(z_2)\mathfrak d_1k(z_1,z_2);a,b;\psi,v\bigr)
=\mathcal C(kF;a,b;\psi,v)-\mathcal C(k_\Delta F;a,b;\psi,v).
}
\tag{5}
\]

All original nonunit coefficients, including \(\alpha^3\), are still scalar coefficients of this same source. In particular, (5) introduces no division by three, averaging, or replacement of the original \(1/27\) polar caps.

## Complete divided-difference differential

For a rational coefficient \(f(z_1,z_2)\), write \(f_{i,m}^{0}(z)\) and \(f_{i,m}^{\infty}(z)\) for the coefficients of \(z_i^m\) in the separate original zero and infinity expansions, with the other variable retained as \(z\). Define the four original endpoint rows

\[
\boxed{
\begin{aligned}
\mathcal E^{0,\infty}(f;a,b;\psi,v)
={}&-\sum_m\mathsf J(b;f_{1,m}^0;\psi;a_mv)
+\sum_m\mathsf J(b;f_{1,m}^\infty;\psi\circ a_m;v)\\
&+\sum_m\mathsf J(a;f_{2,m}^0;\psi;b_mv)
-\sum_m\mathsf J(a;f_{2,m}^\infty;\psi\circ b_m;v).
\end{aligned}}
\tag{6}
\]

Here \(\mathsf J(a;g;\psi;v)=g(z)a\otimes\psi\otimes v\). The opposite signs for the two current positions are those of the original ordered sphere differential.

At any additional finite polar endpoint \(p\), retain its original state or module input \(v_p\). Its two rows are the actual residues

\[
\begin{aligned}
\mathcal E_{1,p}(f)
&=-\operatorname{Res}_{t=0}
 f(p+t,z)\,b\otimes\psi\otimes v\otimes Y_p(a,t)v_p\,dt,\\
\mathcal E_{2,p}(f)
&=+\operatorname{Res}_{t=0}
 f(z,p+t)\,a\otimes\psi\otimes v\otimes Y_p(b,t)v_p\,dt.
\end{aligned}
\tag{7}
\]

The displayed translated parameter in (7) is replaced by the original transported local parameter and state matrix when necessary. Let \(\mathcal E(f)\) be (6) plus all the actual rows (7). This is an explicit endpoint operator, not an unspecified error term.

The diagonal residue of (5) is

\[
-\operatorname{Res}_{t=0}
Q(z)\sum_{r\ge1}k_r(z)t^{r-1}Y(a,t)b\,dt
=-\sum_{r\ge1}\mathsf J(a_{r-1}b;Qk_r;\psi;v).
\]

Consequently the exact source identity is

\[
\boxed{
 d_2\mathcal D_k(a,b;\psi,v)
=-\sum_{r\ge1}\mathsf J(a_{r-1}b;Qk_r;\psi;v)
+\mathcal E(Q\mathfrak d_1k;a,b;\psi,v).
}
\tag{8}
\]

Equivalently,

\[
\boxed{
\sum_{r\ge1}\mathsf J(a_{r-1}b;Qk_r;\psi;v)
=\mathcal E(Q\mathfrak d_1k;a,b;\psi,v)-d_2\mathcal D_k(a,b;\psi,v).
}
\tag{9}
\]

This is the requested transfer before fusion: the actual point-dependent coefficient difference has a specified raw two-chain witness, and its replacement consists of higher OPE modes plus the original pinned endpoint actions. The functional \(\psi\) is neither replaced by an unmarked trace nor moved across a mode without its precomposition in (6).

For a fixed \(a,b\), choose \(J\) with \(a_mb=0\) for \(m>J\). Then only \(1\le r\le J+1\) occur in the collision sum. The exact Taylor remainder chain with coefficient

\[
Q(z_2)(z_1-z_2)^{J+1}
\frac{k-k_\Delta-\sum_{r=1}^{J+1}k_r(z_2)(z_1-z_2)^r}
{(z_1-z_2)^{J+2}}
\tag{10}
\]

has zero diagonal residue; its differential is still its full endpoint operator (6)–(7). Thus finiteness of the collision jet does not delete the coefficient tail at the endpoints.

If an actual coefficient has an additional diagonal pole, retain its finite Laurent principal part first. A term \(k_{-p}(z_2)(z_1-z_2)^{-p}\), \(p>0\), contributes the actual chain coefficient \(Qk_{-p}/(z_1-z_2)^{p+1}\), its collision mode \(-Qk_{-p}a_{-p-1}b\), and the same endpoint formula. Apply (8) only to the remaining regular diagonal part. A diagonal restriction of a singular coefficient is not silently introduced.

## Explicit derivative-state OPE

Now take the original \(u\in S_1\), \(\varphi\in S_1^\vee\), \(r=\varphi(u)\), and vacuum input. The weight-one state is primary, and the relevant OPE modes are

\[
\begin{array}{c|rrrr}
(a,b)&a_0b&a_1b&a_2b&a_3b\\ \hline
(T\omega,u)&0&-Tu&-2u&0\\
(\omega,Tu)&T^2u&2Tu&2u&0\\
(u,\omega)&0&u&0&0\\
(\omega,\omega)&T\omega&2\omega&0&(c/2)\mathbf1.
\end{array}
\tag{11}
\]

All higher entries vanish. In particular, the derivative-state collision terms in (8) are the explicit polynomials

\[
\boxed{
\begin{aligned}
\sum_{r\ge1}k_r(T\omega)_{r-1}u
&=-k_2Tu-2k_3u,\\
\sum_{r\ge1}k_r\omega_{r-1}Tu
&=k_1T^2u+2k_2Tu+2k_3u.
\end{aligned}}
\tag{12}
\]

No third or higher ordinary derivative is divided by a factorial: \(k_r\) is the Hasse coefficient (3), and \(T^2u=2T^{[2]}u\) retains its integral factor.

For a coefficient without the Cauchy denominator, the same difference \(k-k_\Delta\) has powers \(t^r\), so its collision uses \(a_rb\), rather than \(a_{r-1}b\). Therefore the other two primitive terms have

\[
\boxed{
\sum_{r\ge1}k_r u_r\omega=k_1u,
\qquad
\sum_{r\ge1}k_r\omega_r\omega
=2k_1\omega+(c/2)k_3\mathbf1.
}
\tag{13}
\]

These stress and vacuum rows are part of the comparison. They are not inferred to vanish from the cancellation between the two lines of (12).

## Applied literal primitive

Use the original sum

\[
\Phi_\Sigma
=-F(T\omega\otimes u+\omega\otimes Tu)\otimes\varphi\otimes\mathbf1
-2K\,u\otimes\omega\otimes\varphi\otimes\mathbf1
-rQ\,\omega\otimes\omega\otimes\varphi_0\otimes\mathbf1.
\tag{14}
\]

Let \(\delta k=k-k_\Delta\). Its actual precollision comparison is

\[
\begin{aligned}
\delta_k\Phi_\Sigma
:={}&k\Phi_\Sigma-k_\Delta\Phi_\Sigma\\
={}&-\mathcal D_k(T\omega,u;\varphi,\mathbf1)
-\mathcal D_k(\omega,Tu;\varphi,\mathbf1)\\
&-2\mathcal C(K\delta k;u,\omega;\varphi,\mathbf1)
-r\mathcal C(Q\delta k;\omega,\omega;\varphi_0,\mathbf1).
\end{aligned}
\tag{15}
\]

This is a difference of raw two-chains. It is not the generally false assertion \(d(k\Phi)=k\,d\Phi\).

Define its completely specified endpoint term

\[
\begin{aligned}
\mathcal E_\Sigma(k)
={}&-\mathcal E(Q\mathfrak d_1k;T\omega,u;\varphi,\mathbf1)
-\mathcal E(Q\mathfrak d_1k;\omega,Tu;\varphi,\mathbf1)\\
&-2\mathcal E(K\delta k;u,\omega;\varphi,\mathbf1)
-r\mathcal E(Q\delta k;\omega,\omega;\varphi_0,\mathbf1),
\end{aligned}
\tag{16}
\]

where every row of \(\mathcal E\) is (6) or (7). Equations (12)–(13) give

\[
\boxed{
\begin{aligned}
d_2\delta_k\Phi_\Sigma
={}&\mathsf J(T^2u;Qk_1;\varphi;\mathbf1)
+\mathsf J(Tu;Qk_2;\varphi;\mathbf1)
+2\mathsf J(u;Kk_1;\varphi;\mathbf1)\\
&+2r\mathsf J(\omega;Qk_1;\varphi_0;\mathbf1)
+\frac{cr}{2}\mathsf J(\mathbf1;Qk_3;\varphi_0;\mathbf1)
+\mathcal E_\Sigma(k).
\end{aligned}}
\tag{17}
\]

The \(k_3u\) contributions from the two derivative-state collision rows cancel exactly. The central vacuum current in (17) is retained with its original coefficient; no scalar normalization is substituted for it.

Applying the actual degree-one Hasse relations gives the equivalent useful form

\[
\boxed{
\begin{aligned}
d_2\delta_k\Phi_\Sigma
={}&\mathsf J\left(u;
2\partial_z^{[2]}(Qk_1)-\partial_z(Qk_2)+2Kk_1;
\varphi;\mathbf1\right)\\
&+2r\mathsf J(\omega;Qk_1;\varphi_0;\mathbf1)
+\frac{cr}{2}\mathsf J(\mathbf1;Qk_3;\varphi_0;\mathbf1)
+\mathcal E_\Sigma(k).
\end{aligned}}
\tag{18}
\]

All derivatives in (18) act on the complete displayed coefficients. In particular,

\[
\partial_z(Qk_2)=Q'k_2+Qk_2',\qquad
2\partial_z^{[2]}(Qk_1)=Q''k_1+2Q'k_1'+Qk_1'',
\tag{19}
\]

with \(Q'=2zK+z^2K'\) and \(Q''=2K+4zK'+z^2K''\). The derivative \(k_r'\) is the total derivative of the diagonal coefficient \(k_r(z)\); it is not merely \(\partial_2 k\) with the first argument fixed.

The same calculation is available without assuming common coefficients for distinct labelled primitive terms: apply (8), (12), and (13) to each original row. For example, if the two Cauchy rows have different additional coefficients, their current \(k_3\) contact is the retained \(2Q(k_3^{(2)}-k_3^{(1)})u\), rather than zero. Equation (17) asserts cancellation only for the literal common-coefficient sum (15).

## Hasse witness before fusion

There is also an exact degree-two relation that produces the derivative coefficient in (18) before any diagonal residue. Put \(\mathscr D=\partial_1+\partial_2\). Since \(\mathscr D(z_1-z_2)=0\),

\[
\boxed{
\mathscr D(Q\mathfrak d_1k)
=Q'\mathfrak d_1k+Q\mathfrak d_1(\mathscr Dk).
}
\tag{20}
\]

Let \(W_k\) be the sum of the two original first-Hasse relation generators with coefficient \(Q\mathfrak d_1k\) and ordered underlying tensor \(\omega\otimes u\). Its differential is

\[
\begin{aligned}
d_HW_k
={}&\mathcal D_k(T\omega,u)
+\mathcal D_k(\omega,Tu)\\
&+\mathcal C\bigl(Q'\mathfrak d_1k+Q\mathfrak d_1(\mathscr Dk);\omega,u\bigr),
\end{aligned}
\tag{21}
\]

with the unchanged \(\varphi\) and vacuum labels. Consequently (15) is the following actual relation with a specified witness:

\[
\boxed{
\begin{aligned}
\delta_k\Phi_\Sigma
={}&\mathcal C\bigl(Q'\mathfrak d_1k+Q\mathfrak d_1(\mathscr Dk);
\omega,u;\varphi,\mathbf1\bigr)\\
&-2\mathcal C(K\delta k;u,\omega;\varphi,\mathbf1)
-r\mathcal C(Q\delta k;\omega,\omega;\varphi_0,\mathbf1)
-d_HW_k.
\end{aligned}}
\tag{22}
\]

This formula transfers the derivative-state point dependence to a specified coefficient divided difference and its total derivative at the raw two-current level. In its first term, the \(t^{r-1}\) coefficient is \((Qk_r)'\). Its collision is therefore \(-\mathsf J(Tu;(Qk_1)')-\mathsf J(u;(Qk_2)')\), which gives the first two derivative terms of (18) after the original degree-one Hasse relation.

At an original endpoint, the same coefficient derivative is literal integration by parts. For example,

\[
\begin{aligned}
\sum_m f_m(Ta)_m v
&=-\sum_m(m+1)f_{m+1}a_mv,\\
\sum_m f_m\,\psi\circ(Ta)_m
&=-\sum_m(m+1)f_{m+1}\,\psi\circ a_m.
\end{aligned}
\tag{23}
\]

The right sides are the endpoint actions of \(-\partial f\). At a transported endpoint, \(f\) means the complete density-and-state coefficient in that local coordinate. Thus (21)–(23) retain both endpoint coefficient derivatives and the literal dual action; they are not only identities after a fused scalar cap.

## Full derivative-state frame

The preceding formulas are in the original additive current coordinate. Their transport is explicit, including the lower-state and central terms of \(T\omega\) and \(Tu\).

For a local coordinate map \(w=\rho(z)\), put \(\rho_j=\partial_z^{[j]}\rho\), and define

\[
\sigma_\rho=\frac{\rho_3}{\rho_1}-\frac{\rho_2^2}{\rho_1^2},
\qquad
\tau_\rho=\frac{\rho_4}{\rho_1}
-\frac{2\rho_2\rho_3}{\rho_1^2}
+\frac{\rho_2^3}{\rho_1^3}.
\tag{24}
\]

The original divided coordinate action \(U_{\rho,z}\) on the four state labels is

\[
\boxed{
\begin{aligned}
Uu&=\rho_1u,\\
U(Tu)&=\rho_1^2Tu+2\rho_2u,\\
U\omega&=\rho_1^2\omega+(c/2)\sigma_\rho\mathbf1,\\
U(T\omega)&=\rho_1^3T\omega
+4\rho_1\rho_2\omega+2c\tau_\rho\mathbf1.
\end{aligned}}
\tag{25}
\]

For example, \(L_1Tu=2u\), \(L_1T\omega=4\omega\), \(L_2\omega=(c/2)\mathbf1\), and \(L_3T\omega=2c\mathbf1\). The Schwarzian coefficient is written without division by three: \(\{\rho,z\}=6\sigma_\rho\), and \(\sigma_\rho'=4\tau_\rho\). These identities give the last two lines of (25) directly.

In the pullback convention for a raw current, the complete state-density factor is \(\rho_1U^{-1}a\). The needed inverses are

\[
\boxed{
\begin{aligned}
U^{-1}u&=\rho_1^{-1}u,\\
U^{-1}(Tu)&=\rho_1^{-2}Tu-2\rho_2\rho_1^{-3}u,\\
U^{-1}\omega&=\rho_1^{-2}\omega-(c/2)\sigma_\rho\rho_1^{-2}\mathbf1,\\
U^{-1}(T\omega)&=\rho_1^{-3}T\omega-4\rho_2\rho_1^{-4}\omega
+2c\left(\rho_2\sigma_\rho\rho_1^{-4}
-\tau_\rho\rho_1^{-3}\right)\mathbf1.
\end{aligned}}
\tag{26}
\]

The inverses of \(\rho_1\) are taken only on the actual coordinate overlap or in its already specified coefficient localization. Original nonunit attachment scales are retained, rather than declared units in the seed.

Here is a finite coefficient formula that applies (8) after this full transport. Write

\[
U_{\rho,z+t}^{-1}a=\sum_\alpha A_\alpha(t,z)a_\alpha,
\qquad
U_{\rho,z}^{-1}b=\sum_\beta B_\beta(z)b_\beta,
\]

using exactly the states and coefficients in (26), and put

\[
\begin{aligned}
H_{\alpha\beta}(t,z)
={}&Q(\rho(z))\,
\frac{t}{\rho(z+t)-\rho(z)}\,
\rho'(z+t)\rho'(z)
A_\alpha(t,z)B_\beta(z),\\
\widetilde k_r(z)
={}&[t^r]k(\rho(z+t),\rho(z)).
\end{aligned}
\tag{27}
\]

The transported divided-difference chain has coefficient
\((\widetilde k(t,z)-\widetilde k(0,z))H_{\alpha\beta}(t,z)/t\) in the \((a_\alpha,b_\beta)\) state slot. Its exact collision is

\[
\boxed{
-\sum_{\alpha,\beta}\sum_{\substack{r\ge1\\s\ge0}}
\mathsf J\left((a_\alpha)_{r+s-1}b_\beta;
\widetilde k_r[t^s]H_{\alpha\beta};
\psi^{\rho};v^{\rho}\right).
}
\tag{28}
\]

The original endpoint states are \(v^{\rho}=U_0v\) and \(\psi^{\rho}=\psi\circ U_\infty^{-1}\). In particular, the infinity shift \(x=1+z\) retains the finite-window functional \(\varphi\circ e^{L_1}\), including every original supported dual grade. No same-representation action on the physical dual is substituted for this inverse transpose.

Formula (28) differentiates the Cauchy coordinate ratio, both differential Jacobians, the scalar coefficient, and all lower-state coefficients. Its sums are finite because of the actual OPE bounds for the finitely many state pairs in (26). For the constant-kernel A/B terms, omit the Cauchy ratio and use the mode \((a_\alpha)_{r+s}b_\beta\) instead. All their endpoint rows are still (6)–(7) for the full transported coefficients. This gives an explicit framed version of the precollision relation, including the derivative-state frames, rather than merely attaching a weight to \(T\omega\) or \(Tu\).

## Actual torsion-cap derivative

The fixed multiplier in (1) retains its two nonidentity cubic-torsion caps. At \(p=\xi-1\), \(\xi^3=1\), \(\xi\ne1\), use \(x=\xi(1+t)\). For a homogeneous second-current state \(b\) of weight \(h\), the fully framed vacuum cap from the preceding polar calculation is

\[
\mathscr P_\xi^h(H;b,\mathbf1)
=\frac{\xi^h}{27}
\left(H(p)Tb+\bigl(hH(p)+\xi H'(p)\bigr)b\right).
\tag{29}
\]

For the divided-difference Cauchy rows, its actual remaining coefficient is

\[
H(z,w)=w^2\mathfrak d_1k(z,w),
\]

and its derivative is exactly

\[
\boxed{
\begin{aligned}
\partial_wH(z,w)
={}&2w\mathfrak d_1k(z,w)\\
&+w^2\left(
\frac{\partial_2k(z,w)-k_\Delta'(w)}{z-w}
+\frac{k(z,w)-k_\Delta(w)}{(z-w)^2}
\right).
\end{aligned}}
\tag{30}
\]

The apparent Cauchy-square terms in (30) belong to the derivative of the full divided difference. Their diagonal extension is the derivative of that regular divided difference; they are not independent poles inserted into the source.

The four second-current cap rows in (16) are therefore, with their remaining current and original dual labels preserved,

\[
\boxed{
\begin{aligned}
&-T\omega\otimes\mathscr P_\xi^1(H;u,\mathbf1)
-\omega\otimes\mathscr P_\xi^2(H;Tu,\mathbf1)\\
&-2u\otimes\mathscr P_\xi^2(\delta k;\omega,\mathbf1)
-r\omega\otimes\mathscr P_\xi^2(w^2\delta k;\omega,\mathbf1).
\end{aligned}}
\tag{31}
\]

Thus the new endpoint coefficient derivative is explicit and keeps its factor \(1/27\). If the actual cap input is not the vacuum, use the complete finite mode extraction

\[
\xi^h\sum_j[t^j]
\left(K(p+\xi t,q)(1+t)^{h-1}H(z,p+\xi t)\right)b_jv_p,
\tag{32}
\]

rather than (29). The identity pole uses the full original sixth-order coefficient table and the same extraction. No new scalar jet is substituted for those already specified kernel coefficients.

## Point-dependent comparison retained before collision

Suppose the fixed point-versus-sheet bar produces the actual additional coefficient
\(\ell_j=\rho^{-j}k-k\) in an ordered source term. Its exact local decomposition is

\[
\boxed{
\ell_jF=(\ell_j)_\Delta F+Q\mathfrak d_1\ell_j.
}
\tag{33}
\]

The second summand is the raw witness (5). Equation (8), or the fully framed formula (28), transfers it to the explicit higher OPE modes and endpoint derivatives above. The first summand retains the original diagonal coefficient and point action; it is not identified with a sheet action or deleted.

For the literal common-coefficient primitive, (18) and (22) are the concrete resulting source identities. More general selected rows use the separate formulas (8), (12), and (13) with their original coefficients and labels. Every original \(\alpha^3\), cap coefficient \(1/27\), physical dual, and node scale remains attached throughout.

This supplies an actual precollision coefficient-dependent comparison for a separating or other global evaluator to consume. It proves neither that each higher OPE value is integral nor that the complete selected residual vanishes. Its new content is the explicit raw two-chain witness, its finite three-jet collision polynomial for these primitives, and the complete endpoint coefficient derivative that accompanies it.

## Laurent extension and the actual separating zero

The supplied finite separating target has a complete unmarked left torus covector. The right covector carries the original deformation or marked jet. The actual [current-descendant calculation](marked-coefficient-current-comparison.md#current-descendant-channel-of-the-complete-left-covector) proves that the left covector vanishes on the retained module generated by \(V_1\), its divided translations, and the single-Virasoro descendants and their divided translations. This is an exact zero before the original physical Gram contraction. It is therefore still zero against the original possibly fractional right covector.

The present source comparison extends to every finite Laurent principal part, and its current collision stays in precisely that module. In the original fixed transverse coordinate write

\[
k(z+t,z)=\sum_{\nu=-P}^{\infty}k_\nu(z)t^\nu,
\qquad
k^\circ=k-k_0(z_2).
\tag{34}
\]

When \(P>0\), \(k_0\) is the specified Laurent finite part, not a value of the singular coefficient at the diagonal. The exact comparison chain is

\[
\mathcal D_k^{\mathrm{Laur}}(a,b)
=\mathcal C\left(Q\frac{k^\circ}{z_1-z_2};a,b\right),
\]

with unchanged original endpoint labels. The complete differential is

\[
\boxed{
 d_2\mathcal D_k^{\mathrm{Laur}}(a,b)
=-\sum_{\substack{\nu\ge-P\\\nu\ne0}}
\mathsf J(a_{\nu-1}b;Qk_\nu)
+\mathcal E\left(Q\frac{k^\circ}{z_1-z_2};a,b\right).
}
\tag{35}
\]

The principal part makes only finitely many new negative OPE modes. The positive tail still truncates by the actual OPE bound. For the constant-kernel A/B chains, replace \(a_{\nu-1}b\) by \(a_\nu b\), and retain their coefficients \(Kk^\circ\) or \(Qk^\circ\).

For every integer \(\nu\), the two Cauchy current products satisfy

\[
\boxed{
\begin{aligned}
(T\omega)_{\nu-1}u&=(1-\nu)L_{\nu-3}u,\\
\omega_{\nu-1}Tu&=L_{\nu-2}Tu,\\
(T\omega)_{\nu-1}u+\omega_{\nu-1}Tu
&=T L_{\nu-2}u.
\end{aligned}}
\tag{36}
\]

The last equality is the translation derivation identity; it includes every negative Laurent index, not only the first three regular jets. For the A row, the exact negative-index formula is

\[
\boxed{
u_\nu\omega
=L_{-2}T^{[-\nu-1]}u+\nu T^{[1-\nu]}u
\quad(\nu<0).
}
\tag{37}
\]

For \(\nu\ge0\), this product is \(u\) at \(\nu=1\) and zero otherwise. Formula (37) follows from \([u_\nu,L_{-2}]=\nu u_{\nu-2}\) and the original vacuum creation formula. Its factors are integral divided translations, not factorial quotients introduced in the coefficient ring.

The apparent translation before the Virasoro mode in (37) is already in the accepted zero module, by the integral identity

\[
L_{-2}T^{[s]}u
=\sum_{j=0}^{s}(-1)^jT^{[s-j]}L_{-j-2}u.
\tag{37a}
\]

Thus all collision outputs from \((T\omega,u)\), \((\omega,Tu)\), and \((u,\omega)\), including every finite principal-part term of \(k\), lie in the same annihilated current module. Commuting a positive coordinate Virasoro operator through a single negative Virasoro mode and divided translations preserves this module; any central commutator multiplies the existing current state. No vacuum vector is created from a weight-one primary current. The full frames (25)–(28) therefore preserve this exact zero, including the terms arising from their central frame coefficients.

For a Laurent coefficient, coordinate transport is applied to the entire \(k^\circ\) in (34). A nonlinear change can give its transported Laurent expansion a nonzero constant term. That term is retained; it is not removed by taking a second finite part in the new coordinate. Formula (28) applies with the full Laurent coefficients of this transported difference. All of its current outputs remain in the same zero module.

Let \(\epsilon_{\mathrm{sep}}\) denote the actual finite separating current evaluator with its original physical propagator and pinned right cap. Its Ward relation is applied to the complete source: four original endpoints, additional polar endpoints, and the specified Čech/node faces. On this source, the residue/Jacobi identity and the original adjoint propagator relation give

\[
\epsilon_{\mathrm{sep}}(D\mathcal C)=0.
\tag{38}
\]

Here \(D\) denotes the total differential on this specified finite ordinary sewn current carrier. Its Čech/node interface is the already specified finite branch formula in [the marked seam](selected-polar-cech-seam.md#direct-finite-čech-formula-without-punctured-parameter-inversion); complete supplied closed-cut faces cancel as there. Equation (38) does not assert a factorization of the independent nonflat comparison fiber through this carrier, assume an integral genus-two vacuum extension, or replace the separating contraction by an ordinary matrix trace.

Let \(\Phi_{\mathrm{cur}}\) be the first three current-labelled terms of (14), with the scalar stress term omitted. Denote by \(\widehat{\mathcal E}_{\mathrm{cur}}(k^\circ)\) their completed four-endpoint row: the first three terms of (16), with the finite Laurent coefficients in (35), and the original total side faces of these same raw chains. These are the actual source side faces; no new endpoint normalization is chosen. Equations (35)–(38) prove

\[
\boxed{
\epsilon_{\mathrm{sep}}\!\left(
\operatorname{Coll}(k^\circ\Phi_{\mathrm{cur}})\right)=0,
\qquad
\epsilon_{\mathrm{sep}}\!\left(
\widehat{\mathcal E}_{\mathrm{cur}}(k^\circ)\right)=0.
}
\tag{39}
\]

This is the exact vanishing of the completed coefficient-difference current sector on the supplied finite sewn target. The first zero is the left torus covector's actual annihilator; the second follows from the literal source differential (35) and its supplied side faces. Individual exposed endpoint summands are not declared zero. No coefficient is moved through the collision first, and no denominator on the right leg is cleared to obtain (39).

The same conclusion applies term by term to different original coefficients in the three current rows: each individual collision product in (36)–(37) is already in the zero module. A coherent coefficient cube is unnecessary for this conclusion.

## Remaining scalar stress row and its completed endpoint

Keep the fourth row separately. Its original scalar is \(r=\varphi(u)\), and its coefficient-difference chain is

\[
\mathcal B_k^{\circ}
=-r\,\mathcal C(Qk^\circ;\omega,\omega;\varphi_0,\mathbf1).
\tag{40}
\]

For every integer \(\nu\),

\[
\omega_\nu\omega=L_{\nu-1}\omega.
\tag{41}
\]

In particular, its collision is the finite explicit stress/vacuum row

\[
\boxed{
\begin{aligned}
\operatorname{Coll}(\mathcal B_k^{\circ})
=r\Bigg(&\sum_{p=1}^{P}
\mathsf J(L_{-p-1}\omega;Qk_{-p};\varphi_0;\mathbf1)\\
&+2\mathsf J(\omega;Qk_1;\varphi_0;\mathbf1)
+\frac c2\mathsf J(\mathbf1;Qk_3;\varphi_0;\mathbf1)\Bigg).
\end{aligned}}
\tag{42}
\]

The current-module zero (39) does not apply to these states. Let \(\widehat{\mathcal E}_B(k^\circ)\) be the completed four-endpoint row of (40), with the primitive sign \(-r\) already included. The same exact source differential gives the relation

\[
\boxed{
\epsilon_{\mathrm{sep}}\bigl(\widehat{\mathcal E}_B(k^\circ)\bigr)
=-\epsilon_{\mathrm{sep}}\bigl(\operatorname{Coll}(\mathcal B_k^{\circ})\bigr).
}
\tag{43}
\]

For a regular coefficient, the sum over \(p\) is empty. Thus its completed endpoint value is exactly the negative of the original \(2rQk_1\)-stress and \((cr/2)Qk_3\)-vacuum values. It is not zero merely because the adjacent current sector vanishes. With a diagonal principal part, every displayed negative Virasoro stress descendant remains as well.

Equations (39) and (43) give the strongest actual-target consequence of the precollision comparison. The completed current sector is zero in the supplied finite separating evaluator. The scalar stress/vacuum row is tied to its complete endpoint by an exact source identity and remains to be evaluated in the original normalization. Both statements retain the original point/sheet distinction, \(\alpha^3\), \(1/27\), physical dual, and attachment scale.

## Actual relocation of the fixed stress coefficient

The remaining scalar stress row has a particularly direct specialization. Use the original nonelliptic coefficient \(Q(z)=z^2\Delta_3X(1+z,q)\), and take its actual point relocation, without dividing by \(Q\):

\[
\boxed{
\mathcal D_B^Q
=\bigl(Q(z_1)-Q(z_2)\bigr)
\omega\otimes\omega\otimes\varphi_0\otimes\mathbf1.
}
\tag{44}
\]

Near a generic point of the collision diagonal,

\[
Q(z+t)-Q(z)=\sum_{j\ge1}\partial_z^{[j]}Q(z)t^j.
\]

Every global pole of \(Q\) is retained as a separate pole face. The actual collision modes \(\omega_1\omega=2\omega\) and \(\omega_3\omega=12n\mathbf1\) therefore give the exact raw-source identity

\[
\boxed{
\begin{aligned}
d_2\mathcal D_B^Q
={}&-2\mathsf J(\omega;Q';\varphi_0;\mathbf1)
-12n\mathsf J(\mathbf1;\partial_z^{[3]}Q;\varphi_0;\mathbf1)\\
&+\mathcal E(Q(z_1)-Q(z_2);\omega,\omega;\varphi_0,\mathbf1).
\end{aligned}}
\tag{45}
\]

In the original primitive the stress row has coefficient \(-r\), \(r=\varphi(u)\). Thus its actual relocation is \(-r\mathcal D_B^Q\), and its signed diagonal row is

\[
\boxed{
+2r\mathsf J(\omega;Q';\varphi_0;\mathbf1)
+12nr\mathsf J(\mathbf1;\partial_z^{[3]}Q;\varphi_0;\mathbf1).
}
\tag{46}
\]

The sign in (46) is positive. Since \(12n\partial_z^{[3]}Q=2nQ'''\), no division by three is introduced by writing its capped diagonal integrand as

\[
\boxed{
 r\left(2Q'(z)Z_\omega(z)+2nQ'''(z)Z_{\mathbf1}(z)\right).
}
\tag{47}
\]

Here \(Z_\omega\) and \(Z_{\mathbf1}\) are the actual remaining stress and vacuum blocks with the original pinned cap, before the final remaining-variable residue and selected coefficient. They are not substituted by ranks or by a new normalized character. Equation (47) is the precise Virasoro coefficient/current cocycle left after the zero of the current module in (39).

Its original four-endpoint row is also explicit. Put

\[
\Omega^0(Q)=\sum_m Q_m^0\omega_m\mathbf1,
\qquad
\Omega^\infty(Q;\varphi_0)=\sum_m Q_m^\infty\varphi_0\circ\omega_m.
\]

Since \(\omega_0\mathbf1=0\) and \(\varphi_0\circ\omega_0=0\), formula (6) reduces to

\[
\boxed{
\begin{aligned}
\mathcal E^{0,\infty}(\mathcal D_B^Q)
={}&-2\mathsf J(\omega;1;\varphi_0;\Omega^0(Q))\\
&+2\mathsf J(\omega;1;\Omega^\infty(Q;\varphi_0);\mathbf1).
\end{aligned}}
\tag{48}
\]

The two copies in (48) are the two ordered current positions, with their original differential signs. All composed infinity functionals are retained. Multiplication by the primitive coefficient \(-r\) reverses the two signs in (48).

At an added finite vacuum pole \(p\), both current positions likewise contribute, and their unsigned-source sum is

\[
-2\operatorname{Ins}_p(\omega;Q(w);\omega).
\tag{49}
\]

For either nonidentity cubic-torsion point \(p=\xi-1\), this is exactly minus twice the fully framed cap

\[
\boxed{
\mathscr P_\xi^2(w^2;\omega,\mathbf1)
=\frac{\xi^2}{27}
\left(p^2T\omega+(2p^2+2\xi p)\omega\right),
}
\tag{50}
\]

with its remaining \(\omega\)-current and original endpoint labels. Hence the signed primitive cap is plus \(2r\) times (50). A nonvacuum pole input uses (7) or (32), including its regular-coefficient OPE contacts; (49) is only the displayed vacuum specialization.

The completed Čech/node faces of (44) are obtained from this same raw coefficient difference by the original finite branch extraction, rather than from an elliptic replacement of \(Q\). The stress frames and their central contacts are exactly (25)–(28); both current-density factors and the original endpoint inverse transpose are carried with them. Consequently (47) is written in the original additive frame and is transported as the complete stress/vacuum row, not as a scalar primary expression. The factor \(1/27\) in (50), every original attachment scale, and \(\alpha^3\) remain.

If \(\widehat{\mathcal E}_B^Q\) denotes the completed signed endpoint row of \(-r\mathcal D_B^Q\), the finite sewn Ward identity gives

\[
\boxed{
\epsilon_{\mathrm{sep}}(\widehat{\mathcal E}_B^Q)
=-\epsilon_{\mathrm{sep}}\left(
2r\mathsf J(\omega;Q';\varphi_0;\mathbf1)
+12nr\mathsf J(\mathbf1;\partial_z^{[3]}Q;\varphi_0;\mathbf1)
\right).
}
\tag{51}
\]

This identifies the stress/vacuum remainder and its completed endpoint exactly. It does not individually annihilate either side of (51), and the current-module zero supplies no such annihilation.
