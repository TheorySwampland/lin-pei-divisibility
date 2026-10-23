# Conformal product pairing

Status: the direct state pairing on the conformal product retains an explicit multiple of \(n\dim V_n\), but its current-invariance defect is also explicit. The genuine Hopf-antipode pairing exists exactly when the original one-mark functional is Ward-invariant; it then annihilates the entire universal vacuum kernel. At the nodal coefficient, the ordered scalar evaluation of every Cauchy product relation is already zero, with no correction assumed. An integral divided-coordinate transport explains that cancellation. No new cyclic class or holomorphic vanishing is obtained. Written 2026-10-23.

## Scope

The [entry](../ENTRY.md) was reread in full. Retain the modules, current presentation, and explicit first relative cone from [the derived vacuum calculation](derived-vacuum-relative-class.md). Thus

\[
M=Q_\nu=U/C,
\qquad A^\circ=A_I^\circ=R\mathbf1\oplus I_{>0},
\qquad I=A\cap\nu^{-1}U.
\tag{1}
\]

For the two-mark current algebra \(\mathfrak g_2\), let \(X_J\) and \(Y_J\) be its separate main and auxiliary actions. For the Cauchy current \(D_a\), abbreviate these to \(X_a,Y_a\); then \(Y_a\mathbf1=a\). The old algebra \(\mathfrak g_1\) annihilates the auxiliary vacuum. The universal induced module and its actual relation kernel are

\[
N=U(\mathfrak g_2)\otimes_{U(\mathfrak g_1)}S,
\qquad v=1\otimes1,
\qquad K=\ker(N\longrightarrow A^\circ).
\tag{2}
\]

Here \(S\) denotes the separated-mark sewing ring. All statements about selected scalar coefficients below take \(Q=0\), with

\[
\delta=t-1,
\qquad S_0=R[t,t^{-1},\delta^{-1}].
\tag{3}
\]

This is the coefficient relevant to a relation already multiplied by \(Q^n\) modulo \(Q^{n+1}\). Higher sewing coefficients are not inferred from the nodal calculation.

Choose \(\lambda\in R\) such that \(b=\lambda\omega\in I\). The factor \(\lambda\) is retained throughout. If only a nonunit multiple of \(\omega\) belongs to \(I\), no division by that multiple is made. Let \(p_i\) be an \(R\)-basis of \(A_n\subseteq I_n\), let \(w_i\in U_n=A_n^\#\) be its bilinear dual, and put \(d_n=\dim V_n\).

Unscaled bilinear pairings and exact vacuum coefficients are computed on representatives in \(U\) before passing to \(Q_\nu\). The displayed torsion-valued pairings are then obtained by multiplication by \(\nu\) and reduction modulo \(R\).

## The actual conformal product

At \(Q=0\), the Cauchy coefficient at the main mark is

\[
g_h(x)=(1+x)^h\left(\frac1{x-\delta}-\frac1x\right).
\tag{4}
\]

At the auxiliary coordinate \(v=z/t-1\), it is

\[
f_h(v)=(1+v)^h\left(\frac1v-\frac1{v+\delta/t}\right).
\tag{5}
\]

For \(b=\lambda\omega\), direct expansion gives the finite-on-each-state operators

\[
\boxed{
Y_b=\lambda\left(
L_{-2}+\frac{t-2}{\delta}L_{-1}
+\frac1{\delta^2}L_0
+\sum_{j\ge1}\frac{(-1)^jt^j}{\delta^{j+2}}L_j
\right),
}
\tag{6}
\]

\[
\boxed{
X_b=-\lambda\left(
L_{-2}+\frac{2t-1}{\delta}L_{-1}
+\frac{t^2}{\delta^2}L_0
+\sum_{j\ge1}\frac{t^2}{\delta^{j+2}}L_j
\right).
}
\tag{7}
\]

In particular,

\[
c_i=Y_bp_i
=\lambda\left(
L_{-2}p_i+\frac{t-2}{\delta}L_{-1}p_i
+\frac n{\delta^2}p_i
+\sum_{j=1}^{n}\frac{(-1)^jt^j}{\delta^{j+2}}L_jp_i
\right).
\tag{8}
\]

All terms of (8), including the possible scalar \(L_np_i\), are retained. Since \(b,p_i\in I\), every \(c_i\) belongs to \(I\otimes_R S_0\). Writing \(c_i=c_{i,0}\mathbf1+c_{i,+}\), the actual universal relation is

\[
r_{b,p_i}
=\bigl(D_bD_{p_i}-D_{c_{i,+}}-c_{i,0}\bigr)v\in K.
\tag{9}
\]

Its relative cone representative has old component

\[
\boxed{
\mathcal O_{b,p_i}(w_i)
=\bigl(X_{p_i}X_b+X_{c_{i,+}}-c_{i,0}\bigr)w_i.
}
\tag{10}
\]

The order \(X_{p_i}X_b\) in (10) is forced by the antipode and the actual cone differential.

## A state pairing retaining the selected coefficient

The direct torsion-valued state pairing is

\[
\beta(u\otimes a)=\nu B(u,a)\bmod R.
\tag{11}
\]

It is well-defined on \(Q_\nu\otimes A^\circ\): if \(u\) changes by \(c\in C\), then \(\nu c\in U=A^\#\), so \(\nu B(c,a)\in R\). For positive \(a\in I\), the dual representative \(\nu a+A\) belongs to the actual correction module \(H_I\). Thus (11) is a legitimate state-dependent linking cochain, not an arbitrary scalar assignment.

Only the weight-preserving term of (8) contributes to the selected coevaluation. Therefore

\[
\boxed{
\sum_i B(w_i,Y_bp_i)=\frac{\lambda n d_n}{\delta^2}.
}
\tag{12}
\]

This is precisely the state-dependent information missed by the scalar augmentation \(K\to I_0\). Its value under (11) is \(\lambda\nu n d_n/\delta^2\bmod R\).

However, (11) is not current-invariant. Its exact Ward defect is

\[
(d\beta)([J;u\otimes a])
=\nu B\bigl(u,(X_J^\dagger+Y_J)a\bigr)\bmod R.
\tag{13}
\]

Using \(L_j^\dagger=L_{-j}\), equations (6) and (7) give

\[
\boxed{
\sum_i B\bigl(w_i,(X_b^\dagger+Y_b)p_i\bigr)
=-\frac{\lambda n(t+1)}{\delta}d_n.
}
\tag{14}
\]

Indeed, the two weight-preserving coefficients are \(-\lambda t^2/\delta^2\) and \(\lambda/\delta^2\). Every other Virasoro mode changes the conformal weight and has zero pairing with \(w_i\in U_n\).

Consequently the arithmetic value in (12) is not by itself a pairing with a relative homology class. Formula (14) is an explicit obstruction to using the untransported state pairing as an invariant functional. The existence of the ordinary cochain (11) does not make its nonzero coboundary vanish.

## The Hopf-antipode descent criterion

Let \(f:M\to F/R\) be an arbitrary linear functional, with the required coefficient extensions understood. On current words define

\[
\widetilde F_f(u\otimes xv)
=f\bigl(\rho_{\rm main}(\mathsf Sx)u\bigr),
\tag{15}
\]

where \(\mathsf S\) is the enveloping-algebra antipode, so \(\mathsf S(J)=-J\) and \(\mathsf S(xy)=\mathsf S(y)\mathsf S(x)\).

The exact descent criterion is

\[
\boxed{
\widetilde F_f\text{ is well-defined on }M\otimes N
\quad\Longleftrightarrow\quad
f(X_Hu)=0\ \text{for every }H\in\mathfrak g_1,\ u\in M.
}
\tag{16}
\]

For necessity, \(Hv=0\) in \(N\), so evaluating \(u\otimes Hv\) gives \(-f(X_Hu)=0\). For sufficiency, the relation submodule defining \(N\) is generated by \(xHv\), and

\[
f\bigl(\rho_{\rm main}(\mathsf S(xH))u\bigr)
=-f\bigl(X_H\rho_{\rm main}(\mathsf Sx)u\bigr)=0.
\]

Whenever (16) holds, \(\widetilde F_f\) is \(\mathfrak g_2\)-invariant: moving a current between the two factors introduces exactly the antipode sign. Conversely, every invariant functional on \(M\otimes N\) is of this form, because moving the currents in an auxiliary word successively to the main factor reconstructs (15) from its restriction to \(M\otimes v\).

The established integral isomorphism on ordinary coinvariants says that such an old invariant \(f\) has the unique actual two-mark extension \(fP\). Therefore

\[
\widetilde F_f=(fP)\circ(\operatorname{id}\otimes p),
\qquad
\boxed{\widetilde F_f(M\otimes K)=0.}
\tag{17}
\]

No higher Shapiro theorem is used in (16) or (17). In particular the conclusion does not discard the defect \(\operatorname{Cone}(j)\) in the relative comparison triangle.

On (9), formula (15) gives exactly

\[
\widetilde F_f(u\otimes r_{b,a})
=f\bigl((X_aX_b+X_{c_+}-c_0)u\bigr),
\qquad c=Y_ba.
\tag{18}
\]

Thus an original-row corrected invariant \(f=\varepsilon-B(-,h)\), when it exists, gives

\[
\boxed{
\varepsilon\bigl(\mathcal O_{b,a}(u)\bigr)
=B\bigl(\mathcal O_{b,a}(u),h\bigr)\bmod R.
}
\tag{19}
\]

This is the original Ward correction evaluated on the actual old boundary (10). A new state-dependent invariant pairing obtained solely by extending an old invariant cannot detect \(K\): equation (17) forces it to be zero there. For the uncorrected \(\varepsilon\) at general sewing order, using (15) without (16) would omit precisely the original invariants obstruction \(\beta_I\).

## Exact nodal cancellation for every Cauchy product

The scalar of (10) vanishes at \(Q=0\), before assuming any correction or any descent of (15). This applies to arbitrary positive \(a,b\in I\), not only to \(b=\lambda\omega\).

Let

\[
F_\delta(u\otimes a)=Y_M(t^{L_0}a,\delta)u
\tag{20}
\]

be the actual collision fusion. The previously computed nodal inverse has the same vacuum component:

\[
\operatorname{pr}_0P(u\otimes a)
=\operatorname{pr}_0F_\delta(u\otimes a).
\tag{21}
\]

For positive homogeneous inputs, this is the explicit residue formula in [vacuum forgetting](vacuum-forgetting-linking.md#the-selected-compensator-after-forgetting). If either input is scalar, the creation and vacuum identities give the same equality. Hence (21) holds on all finite coefficient tensors.

For homogeneous \(b\in I_h\), expand its Cauchy current at the merged mark:

\[
\begin{aligned}
\operatorname{Exp}_\delta D_b
&=\sum_{r\ge1}\delta^r(1+x)^h x^{-r-1}b\,dx,\\
\rho_{\rm main}(\operatorname{Exp}_\delta D_b)
&=\sum_{r\ge1}\sum_{j=0}^{h}
\delta^r\binom hj b_{j-r-1}.
\end{aligned}
\tag{22}
\]

Every displayed mode changes conformal weight by

\[
h-(j-r-1)-1=h-j+r\ge1.
\tag{23}
\]

Thus the merged action in (22) strictly raises weight, coefficientwise, and has zero vacuum projection on every lower-bounded fused series. Fusion equivariance therefore gives

\[
\operatorname{pr}_0F_\delta\bigl(
X_bu\otimes a+u\otimes Y_ba
\bigr)=0.
\tag{24}
\]

Now \(P\) of the argument in (24) equals

\[
-X_aX_bu-X_{c_+}u+c_0u
=-\mathcal O_{b,a}(u).
\]

Combining (21) and (24), and using injectivity of coefficient expansion \(S_0\hookrightarrow R((\delta))\), proves the actual separated-mark identity

\[
\boxed{
\operatorname{pr}_0\mathcal O_{b,a}(u)=0,
\qquad
\varepsilon\bigl(\mathcal O_{b,a}(u)\bigr)=0
\quad(Q=0).
}
\tag{25}
\]

The proof is a finite-coefficient calculation: fusion is lower bounded in \(\delta\), while the current expansion starts in degree one, so each Laurent coefficient receives finitely many terms. It does not assume that a zero-action current is a Chevalley boundary.

In particular,

\[
\sum_i\varepsilon\bigl(\mathcal O_{\lambda\omega,p_i}(w_i)\bigr)=0.
\tag{26}
\]

The visible \(\lambda n d_n\) term in (12) is canceled in the true ordered relation by the other local action and descendant contributions. Multiplying the product relation by \(Q^n\) does not restore it modulo \(Q^{n+1}\), because only the already zero coefficient (25) enters.

## The coordinate transport responsible for cancellation

Invariant bilinear-form covariance gives an explicit version of (21). On the graded completion, define

\[
\boxed{
R_t=e^{\delta^{-1}T}\,e^{\delta L_1}
\left(-\frac{t}{\delta^2}\right)^{L_0}.
}
\tag{27}
\]

The exponentials in (27) mean the accepted integral divided powers. At each output weight, only finitely many terms contribute. The coefficients use only the geometric units \(t\) and \(\delta\), with no inversion of two or three. The bilinear-form identity is

\[
\operatorname{pr}_0Y_M(t^{L_0}a,\delta)u
=B(u,R_ta).
\tag{28}
\]

Indeed, move the field across the invariant form, using
\(Y(e^{\delta L_1}(-\delta^{-2})^{L_0}t^{L_0}a,\delta^{-1})\mathbf1
=e^{\delta^{-1}T}e^{\delta L_1}(-t/\delta^2)^{L_0}a\).

Equations (24) and (28) yield the exact Cauchy-current adjoint identity

\[
\boxed{X_b^\dagger R_t+R_tY_b=0.}
\tag{29}
\]

Thus the transported pairing

\[
\beta_t(u\otimes a)=\nu B(u,R_ta)\bmod R
\tag{30}
\]

is invariant under every nodal Cauchy current. On the auxiliary vacuum it is \(\varepsilon\), since \(R_t\mathbf1=\mathbf1\). For positive \(a\in I\), coordinate stability gives \(R_ta\in\widehat I\otimes_R S_0\), so its dual representative lies in \(\widehat H_I\). Consequently \(\beta_t-\beta\) is an actual allowed state-dependent correction with no change to the vacuum reference.

Formula (29) explains both (14) and (25). The direct state pairing omits the coordinate transport; its Ward defect is removed by \(\nu(R_t-1)a\in\widehat H_I\). After the full transport is included, the same pairing applied to a genuine product relation is zero. This construction supplies neither a nonzero cyclic pairing on \(K\) nor a holomorphic reason for the original selected scalar to vanish.

The remaining symmetric binary detector must therefore use additional structure beyond the scalar augmentation and this forced Hopf-antipode extension. In particular, any proposed cyclic detector must specify its descent through actual current relations and the retained Shapiro defect. The explicit coefficient (12) alone does not supply those properties.
