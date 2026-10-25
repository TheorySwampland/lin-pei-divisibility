# Pole transgression of the actual quarter source

Research date: 2026-10-25. The [entry](../ENTRY.md) and current [next step](status.md#next-step) were read for batch 33 from \(\mathtt{ad4ed3f}\). An actual pair of higher old Tate poles gives a dyadic unit coefficient in the equivariance defect of the integral unary normalization. The defect is realized by a literal cycle in the old CE–Spencer section complex, with all current-action and unary faces retained. After an integral sewing normalization, its original scalar period is exactly the quadratic quarter primitive at the required sewing power.

This constructs an actual graded source input. It does not construct the required Hochschild kernel class with its connecting relation. In particular the conformal return still forgets the zero-period remainder of the original row source, and the scalar cycle alone has a four-relation. It cannot be substituted for a class whose fourfold multiple is a nonzero class of order four.

## The coefficient map is an actual conformal mode

Work at two in the odd-\(n\) conformal-line branch, with \(n\ge3\), and retain

\[
\nu=\frac n{12},\qquad \kappa=12n,\qquad
U_2=\kappa^{-1}R\omega,\quad C_2=R\omega,
\]
\[
U_0=R\mathbf1,\qquad C_0=\nu^{-1}R\mathbf1.
\tag{1}
\]

These are the actual coefficient lattices. The scalar period is \(\bar\tau_0(b\mathbf1)=\nu b\bmod R\), while the conformal reference period is \(\bar\tau_2(a\omega)=a\bmod R\). Since \(L_2\omega=\kappa\mathbf1\), the allowed integral mode

\[
\boxed{\mathfrak l=n^{-2}L_2}
\tag{2}
\]

is a map of the actual coefficient resolutions, with

\[
\mathfrak l:U_2\xrightarrow{\sim}U_0,
\qquad
\mathfrak l:C_2\xrightarrow{\sim}C_0,
\qquad
\nu\mathfrak l(a\omega)=a.
\tag{3}
\]

The last equality refers to scalar coefficients and is exact, before reduction modulo \(R\). Indeed \(\kappa/n^2=\nu^{-1}\). Only the odd unit \(n\) was inverted. The inverse lattice isomorphism is not declared to be a unit vacuum-creation mode.

The [ordered quadratic row](quadratic-old-source-placement.md) is the original-source element

\[
t_X=\frac1n\sum_i v_i(X)\otimes u^i,
\qquad
f_0(t_X)=v_X:=\frac{c_2(X)}{12}\omega.
\tag{4}
\]

Its scalar image under (2) is

\[
\boxed{
\mathfrak l(v_X)=\frac{c_2(X)}n\mathbf1,
\qquad
\bar\tau_0(\mathfrak l(v_X))
=\frac{c_2(X)}{12}\pmod R.
}
\tag{5}
\]

Thus the mode normalization preserves the prescribed quarter evaluator exactly. It does not replace the full row resolution by a scalar quotient. In particular the conductor-sensitive relation remains

\[
4\mu t_X=c_X^\mu\in P\otimes C_n,
\tag{6}
\]

and the implication \(4t_X\in P\otimes C_n\) is not made when \(\mu\) is a nonunit. The conformal image (4) has a four-lift even in that case; the difference between these statements is part of the information lost by the return map.

## A higher old pole pair with a unit sewing coefficient

Use the accepted Tate function \(Z\), write \(D=z\partial_z\), and define

\[
\boxed{
F_r=\binom Dr Z=z^r\partial_z^{[r]}Z,
\qquad r\ge1.
}
\tag{7}
\]

These are actual integral old functions. The operator in (7) kills the additive deck increment of \(Z\), so \(F_r\) is elliptic; it increases only the existing old marked pole. Its Laurent multiplier is the integer \(\binom kr\), including for negative \(k\). At the node,

\[
F_r\big|_{Q=0}=(-1)^r\frac{z^r}{(z-1)^{r+1}}.
\tag{8}
\]

Both branch values in (8) are zero. Thus the pair \(F_2,F_4\) satisfies the original global node condition, rather than only a formal local pole condition.

For \(k\ge1\), the actual Fourier coefficients are

\[
(F_r)_k=-\frac{\binom kr}{1-Q^k},
\qquad
(F_r)_{-k}=\frac{\binom{-k}rQ^k}{1-Q^k}.
\tag{9}
\]

Recall the integral pole pairing from the [unary normalization](old-unary-source-period.md):

\[
\Lambda(f,h)=\operatorname{CT}_z
\left(\binom{D+1}{3}f\right)h.
\tag{10}
\]

Substitution of (9) gives the full sewing-series identity

\[
\boxed{
\begin{aligned}
\Lambda(F_2,F_4)
={}&\sum_{k\ge1}\binom{k+1}{3}
\left(
\binom{-k}{2}\binom{k}{4}
-\binom{k}{2}\binom{-k}{4}
\right)
\frac{Q^k}{(1-Q^k)^2}\\
={}&-\sum_{k\ge1}
\frac{5k^4(k^2-1)^2}{144}
\frac{Q^k}{(1-Q^k)^2}.
\end{aligned}}
\tag{11}
\]

The first line proves integrality; the second is a polynomial simplification and introduces no division in the construction. The summands for \(k=1,2,3,4\) have scalar coefficients \(0,-5,-180,-2000\). Consequently

\[
\boxed{
\Lambda(F_2,F_4)
=-5Q^2-180Q^3-2010Q^4+\cdots
=Q^2\vartheta(Q),
\qquad \vartheta(0)=-5\in R^\times.
}
\tag{12}
\]

The equality defines an integral unit \(\vartheta\) in the accepted sewing completion. Extracting the factor \(Q^2\) does not invert the sewing parameter. This is an actual pole pair whose normalization defect need not vanish modulo four. The earlier pair \(P,V\) had a coefficient divisible by four, which was a property of that pair alone.

## The full geometric action and its scalar defect

Let \(\mathscr K_L=(\mathscr S_L^0\xrightarrow{\nabla_z}\mathscr S_L^1)\), for \(L=C,U\), be the actual old section complex, in internal degrees one and zero. Let

\[
\pi_0(u)=\operatorname{CT}_z\operatorname{pr}_0(u),
\qquad
H(\nabla_z u)=u-\pi_0(u)\epsilon\mathbf1.
\tag{13}
\]

This is the integral normalization on the actual Spencer image; it commutes with \(C\hookrightarrow U\). Its construction retains the scalar constant kernel.

For \(v=m\omega/\kappa\), write \(\mathsf u_v(h)=\epsilon v z^2h\). The actual density-zero action of \(a_f=J_{a\omega}(f)\) is

\[
\boxed{
G_f^{(0)}\mathsf u_v(h)
=a\,\mathsf u_v\bigl(2(Df)h-fDh\bigr)
+am\epsilon\mathbf1
\left(\binom{D+1}{3}f\right)h.
}
\tag{14}
\]

The density-one action satisfies \(G_f^{(1)}\nabla_z=\nabla_zG_f^{(0)}\), and the density-zero action kills constant scalar zero-forms. Therefore

\[
\boxed{
H G_f^{(1)}\nabla_z\mathsf u_v(h)
-G_f^{(0)}H\nabla_z\mathsf u_v(h)
=-am\Lambda(f,h)\epsilon\mathbf1.
}
\tag{15}
\]

Equation (14) keeps the positive-state term and the entire scalar function. Formula (15) extracts only their normalization difference; it does not replace the action by its constant scalar part.

Choose the actual allowed ordinary current and the actual old dual zero-form

\[
\boxed{
a_*=J_{\omega/n^2}(F_2),
\qquad
u_X=\mathsf u_{v_X}(F_4),
\qquad
N_X=\nabla_z u_X.
}
\tag{16}
\]

The state \(\omega/n^2\) lies in \(I\), since \(\omega\in I\) and \(n\) is a unit. Here \(L_2v_X=nc_2(X)\mathbf1\), so (14) gives

\[
\boxed{
\pi_0(G_{a_*}^{(0)}u_X)
=\frac{c_2(X)}n\Lambda(F_2,F_4).
}
\tag{17}
\]

Its scalar period, using the original \(\nu\), is \(c_2(X)\Lambda(F_2,F_4)/12\). The mode normalization in (2) is therefore implemented by the actual ordinary stress label in (16).

## A literal CE–Spencer cycle

Restrict to the ordinary one-current Lie line generated by \(a_*\), acting on the actual section complex. This restriction is enough for the following finite calculation. Use the CE convention

\[
\partial_{\rm CE}(w[a_*])=G_{a_*}w,
\qquad
d=\partial_{\rm CE}+(-1)^{\deg_{\rm CE}}\nabla_z.
\tag{18}
\]

Thus a zero-form has internal degree one, a one-form has degree zero, and each CE current entry has degree one. Define

\[
\boxed{
z_X=N_X[a_*]-H\bigl(G_{a_*}^{(1)}N_X\bigr).
}
\tag{19}
\]

Both terms have total degree one. The second is defined because the action commutes with \(\nabla_z\). Directly,

\[
dz_X=G_{a_*}^{(1)}N_X
-\nabla_zH(G_{a_*}^{(1)}N_X)=0.
\tag{20}
\]

There is also the exact chain identity

\[
\begin{aligned}
z_X+d(u_X[a_*])
&=G_{a_*}^{(0)}u_X-H(G_{a_*}^{(1)}N_X)\\
&=\pi_0(G_{a_*}^{(0)}u_X)\epsilon\mathbf1.
\end{aligned}
\]

Consequently

\[
\boxed{
z_X+d(u_X[a_*])
=\frac{c_2(X)}n\Lambda(F_2,F_4)\epsilon\mathbf1.
}
\tag{21}
\]

All nonconstant scalar and positive-state action terms cancel by the explicit unary face in (19), not by being discarded. The degree-two chain \(u_X[a_*]\) supplies the displayed homology between the cycle and its scalar constant.

The comparison that sends zero-forms to zero and one-forms to their ordinary current quotient sends both terms of (19) to zero: \(N_X\) is an actual Spencer image. Thus \(z_X\) is a literal kernel cycle for this section-to-current comparison. This is not an identification with the different Hochschild retraction \(\rho\) used for the prescribed native primitive.

The construction commutes with \(C\hookrightarrow U\). Since \(4v_X=c_2(X)\omega/3\in C_2\), four times every term of (19) is the image of its literal \(C\)-labelled counterpart. In the cone of the section-complex inclusion, \(z_X\) therefore has a four-relation. After the single integrated-field degree shift it lies in total degree two. The scalar constant has exact annihilator \(4R\) in the unary scalar Moore quotient when \(c_2(X)\) is a unit, before adjoining the CE action. No claim of exact order after all current actions follows from this calculation.

## Reaching the actual quadratic sewing coefficient

The power-series scalar

\[
\boxed{b_n(Q)=Q^{2n-2}\vartheta(Q)^{-1}}
\tag{22}
\]

belongs to the original sewing completion. In particular \(2n-2\ge0\), and no negative sewing power occurs. Multiply the literal identity (21) by (22). With \(\widehat z_X=b_nz_X\) and \(\widehat u_X=b_nu_X\), it becomes

\[
\boxed{
\widehat z_X+d(\widehat u_X[a_*])
=\frac{c_2(X)}nQ^{2n}\epsilon\mathbf1.
}
\tag{23}
\]

The differential here is the state/current differential, so it is linear over the sewing coefficient ring. Applying the original scalar period yields exactly

\[
\boxed{\frac{c_2(X)}{12}Q^{2n}\pmod R.}
\tag{24}
\]

Thus this actual graded source supplies the quarter primitive found by the exterior-energy calculation, at its required sewing power. Applying the ordinary coefficient Euler derivative to the scalar expression (24) gives

\[
D_Q\left(\frac{c_2(X)}{12}Q^{2n}\right)
=2\nu c_2(X)Q^{2n},
\qquad D_Q=Q\partial_Q.
\tag{25}
\]

Equation (25) is a statement about this explicit scalar output. A connection on the full native source, its old quotient and its cyclic comparison must still be supplied before it becomes the required two-parameter chain identity.

Polarization retains the crossed term:

\[
c_2(X+Y)-c_2(X)-c_2(Y)
=\operatorname{Tr}X\operatorname{Tr}Y-\operatorname{Tr}(XY).
\tag{26}
\]

For trace-even labels, the polarization of (25) is the prescribed \(2\nu\operatorname{Tr}(XY)Q^{2n}\bmod R\). The sign disappears modulo \(R\) because \(4\nu\in R\). No new scalar order or quadratic evaluator is introduced.

## The source information and connecting relation still required

On the full normalized-unimodular channel, the actual source identity remains

\[
t_0=2n\,t_T+s_T,
\qquad
\Gamma_{t_0}=2n\Gamma_{t_T}+\Gamma_{s_T},
\qquad
Z_{t_0}=2nZ_{t_T}+Z_{s_T}.
\tag{27}
\]

The class of \(s_T\) in the original row quotient has exact order four, despite its zero prescribed period. Its conformal return is a \(C_2\)-state, so (19) sends that returned direction into the old \(C\)-source. This shows precisely why the conformal return and the scalar transgression cannot alone preserve the full source Tor class. The original \(s_T\) and its relation \(4s_T\) must remain in a native comparison.

Likewise, for a nonunit conductor, (6) remains a \(4\mu\)-relation; the four-relation of the conformal image does not improve it to a four-relation in the original row source. The uncolored tensor-vacuum closure still carries \(\kappa^2=(12n)^2\). Neither (2) nor the power-series unit in (22) divides by that return.

For the prescribed native primitive, a compatible comparison still requires

\[
\beta h_1=g_1,\qquad \beta h_2=-h_1\iota,
\qquad
\eta_t=p_t-J\rho p_t.
\tag{28}
\]

The kernel in (19) is the actual unary comparison kernel, while \(\eta_t\) belongs to the native Hochschild comparison kernel. A map between these complexes must be given and checked on the full source before the two can be identified. In particular, when the required relation is \(4\eta_t=Z_t\) with \(Z_t\) nonzero of order four, a cycle having a four-relation cannot by itself be \(\eta_t\). The required extension can have order sixteen. Formula (19) supplies no such extension or its Connes compatibility.

The companion [Cauchy transfer](cauchy-quadratic-row-transfer.md) uses actual nonconformal creation and all fused products on the literal row (6). It reduces the needed ordinary-bar source lift to a concrete auxiliary/fused residual, retaining precisely the coefficient information that the scalar return can forget. Neither that residual nor the connecting equation in (28) is filled here.

Finally, the factor \(Q^2\) in (12) is substantive. The [old pole vacuum calculation](old-pole-vacuum-return.md) proves the same sewing threshold for every old stress vacuum return. By (21), the class of the present cycle has zero nodal specialization in the displayed CE–Spencer complex; its chain need not vanish there. Formula (22) cannot supply an inverse of \(Q^2\) or cancel an unscaled nodal period. The construction provides a genuine quarter-valued graded input at positive sewing order, with its exact current and source faces, while leaving the required native connecting class and full source comparison explicit.
