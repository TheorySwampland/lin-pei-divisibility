# Cauchy product curvature

Status: the auxiliary principal part of the Cauchy product curvature has an explicit integral divided-translation primitive. That primitive has a genuine global Tate lift, regular at the old node, whose action at each marked module is zero. Consequently the selected vacuum-supported relative chain reduces to specified translation-null currents. In a simultaneous paired-operator presentation these currents vanish; in a presentation retaining their labels, their higher null-homotopies remain necessary. The antisymmetric product relation also retains an explicit scalar current. Its scalar linking value is zero, but it need not be a boundary. Written 2026-10-23.

## Scope

The [entry](../ENTRY.md) was read in full. Use the lattices, ideal \(I=A\cap\nu^{-1}U\), coefficient module \(Q_\nu\), and auxiliary module \(A_I^\circ=R\mathbf1\oplus I_{>0}\) of [vacuum forgetting](vacuum-forgetting-linking.md). Work at a finite sewing order over

\[
B=R[Q]/Q^N,\qquad S_B=B[t,t^{-1},(t-1)^{-1}].
\tag{1}
\]

All sums below are finite after applying state-product truncation and the sewing truncation. Divided translations \(T^{(j)}=T^j/j!\) and Hasse derivatives are integral operations in the supplied model. They do not mean that \(j!\) is inverted in \(R\).

Write

\[
H(z)=Z(z/t,Q)-Z(z,Q),\qquad
\mathcal D_a=H(z)z^{h-1}a\,dz
\quad(a\in I_h).
\tag{2}
\]

Extend \(a\mapsto\mathcal D_a\) by the conformal grading and \(S_B\)-linearity, including scalar states in \(I_0\) when they occur. This extension does not require \(\mathbf1\in I\).

At the auxiliary coordinate \(v=z/t-1\), set

\[
f_h(v)=(1+v)^{h-1}\bigl(Z(1+v,Q)-Z(t(1+v),Q)\bigr)
=v^{-1}+\sum_{m\ge0}f_{h,m}v^m,
\qquad f_{h,-1}=1.
\tag{3}
\]

Thus \(\rho_t(\mathcal D_a)=a_{-1}+\sum_{m\ge0}f_{h,m}a_m\) and \(\rho_t(\mathcal D_a)\mathbf1=a\).

## The actual principal part

Let \(a\in I_h\) and \(b\in I_k\) have positive weight. Put

\[
\eta=\rho_t(\mathcal D_b)a-\rho_t(\mathcal D_a)b,
\qquad
\mathcal R_{b,a}=[\mathcal D_b,\mathcal D_a]-\mathcal D_\eta.
\tag{4}
\]

The local commutator has the actual mode representative

\[
[\mathcal D_b,\mathcal D_a]_t
=\sum_{j\ge0}(b_ja)f_h(v)\partial_v^{[j]}f_k(v)\,dv.
\tag{5}
\]

Write its principal part as \(\sum_{r\ge0}p_rv^{-r-1}dv\). Direct coefficient extraction gives

\[
\begin{aligned}
p_0&=\sum_{j\ge0}\bigl(f_{k,j}+(-1)^jf_{h,j}\bigr)b_ja,\\
p_r&=\sum_{j\ge r-1}(-1)^jf_{h,j-r}b_ja\qquad(r\ge1).
\end{aligned}
\tag{6}
\]

For \(r\ge1\), only differentiation of the simple pole of \(f_k\) contributes: differentiating a regular monomial cannot produce a pole. Every \(p_r\) belongs to \(I\otimes S_B\).

Apply (5) to the genuine auxiliary vacuum. The module commutator identity and the creation formula yield the exact state identity

\[
\boxed{\eta=\sum_{r\ge0}T^{(r)}p_r.}
\tag{7}
\]

In particular, the curvature kills that vacuum. More precisely, its complete auxiliary principal part is

\[
\boxed{
\operatorname{PP}_t\mathcal R_{b,a}
=\sum_{r\ge1}\left(p_rv^{-r-1}-T^{(r)}p_rv^{-1}\right)dv.
}
\tag{8}
\]

This is stronger than the zero-vacuum assertion: it identifies each remaining pole and its integral translation relation.

## The integral translation primitive

On a local current coefficient define

\[
\nabla^{[j]}(c\phi(v)dv)
=\sum_{i=0}^j T^{(i)}c\,\partial_v^{[j-i]}\phi(v)\,dv.
\tag{9}
\]

For every \(r\ge1\),

\[
\boxed{
c v^{-r-1}dv-T^{(r)}c v^{-1}dv
=\sum_{j=1}^r(-1)^j
\nabla^{[j]}\bigl(T^{(r-j)}c\,v^{-1}dv\bigr).
}
\tag{10}
\]

Indeed, the coefficient of \(v^{-s-1}\), for \(0<s<r\), is a multiple of \(\sum_{j=s}^r(-1)^{j-s}\binom{r-s}{j-s}=0\). The two end coefficients are \(c\) and \(-T^{(r)}c\). Formula (10) involves no division, including at two and three.

In the [integral Hasse-translation bar](integral-derived-sewing.md#an-integral-hasse-translation-bar), an explicit degree-one primitive is therefore

\[
\mathsf S_r(c)=\sum_{j=1}^r(-1)^j
\left(T^{(r-j)}c\,v^{-1}dv\mid\partial^{[j]}\right).
\tag{11}
\]

Its unary boundary is the left side of (10). This does not, by itself, identify that unary boundary with a boundary in the global current Chevalley complex.

## A global translation-null lift

There is a global lift of the primitive's differential. For homogeneous \(c\in I_\ell\), define

\[
\boxed{
\mathcal N_{j,c}
=\sum_{i=0}^j (T^{(i)}c)
\partial_z^{[j-i]}\bigl(z^{\ell+j-1}H(z)\bigr)\,dz,
\qquad j\ge1.
}
\tag{12}
\]

For the summand labelled by \(T^{(i)}c\), its scalar coefficient in the accepted logarithmic frame is

\[
\sum_{e=0}^{j-i}
\binom{\ell+j-1}{j-i-e}
z^e\partial_z^{[e]}H(z).
\tag{13}
\]

Every term is integral and elliptic. The operators \(z^e\partial_z^{[e]}\) preserve the old node lattice: on a monomial \(z^s\) they multiply by \(\binom{s}{e}\), and on \(w^s=Q^sz^{-s}\) they multiply by \(\binom{-s}{e}\). These binomials are integral. Thus (12) is an actual global two-mark current, regular on both old node charts. Its opposite-branch labels remain in \(I\) by the accepted coordinate stability.

At the main coordinate \(x=z-1\), the whole local expression is \(\nabla_x^{[j]}(c z^{\ell+j-1}H(z)dx)\). At the auxiliary coordinate, scaling each state of weight \(\ell+i\) cancels the factor from the derivative and differential, giving

\[
(\mathcal N_{j,c})_t
=\nabla_v^{[j]}\bigl(c f_{\ell+j}(v)dv\bigr).
\tag{14}
\]

The action at either marked module is zero, before any quotient of coefficient modules:

\[
\begin{aligned}
\operatorname{Res}_v\sum_{i=0}^j
\partial_v^{[j-i]}\phi(v)\,
Y(T^{(i)}c,v)
&=\operatorname{Res}_v\partial_v^{[j]}\bigl(\phi(v)Y(c,v)\bigr)\\
&=0.
\end{aligned}
\tag{15}
\]

The last equality uses \(\binom{j-1}{j}=0\), not division by \(j\). Its auxiliary principal part is exactly \(\nabla_v^{[j]}(cv^{-1}dv)\).

Apply (12) componentwise to the states in (6), and set

\[
\mathcal N_{b,a}
=\sum_{r\ge1}\sum_{j=1}^r(-1)^j
\mathcal N_{j,T^{(r-j)}p_r}.
\tag{16}
\]

Equations (8), (10), and (14) show that

\[
\boxed{\mathcal J_{b,a}^{\rm old}
=\mathcal R_{b,a}-\mathcal N_{b,a}
\text{ is an actual old global current}.}
\tag{17}
\]

It has no auxiliary pole and remains regular at the old node. Equation (17) is an equality of current representatives. Equation (15) makes \(\mathcal N_{b,a}\) zero in a simultaneous paired-operator presentation. A labelled presentation can retain \(\mathcal N_{b,a}\) as a zero-action current; its Chevalley class has not thereby been proved zero.

## The relative degree-two relation

Use the convention

\[
d_2[X,Y;m]=[X;Ym]-[Y;Xm]-[[X,Y];m].
\tag{18}
\]

Let \(D\) be the quotient of the two-mark current complex by genuine old vacuum insertion. Its degree-zero module is \(Q_\nu\otimes I_{>0}\). The Cauchy contraction on that quotient is

\[
h_0(u\otimes a)=[\mathcal D_a;u\otimes\mathbf1],
\qquad a\in I_{>0},
\tag{19}
\]

and it is zero on the scalar-vacuum part before taking the quotient. Define

\[
\kappa(X;u\otimes a)=[X;u\otimes a]-h_0d_1[X;u\otimes a].
\tag{20}
\]

Write \(\eta=\eta_0+\eta_+\). Expanding (18) gives the exact relative identity

\[
\boxed{
\begin{aligned}
&\kappa(\mathcal D_b;u\otimes a)
-\kappa(\mathcal D_a;u\otimes b)\\
&\quad=d_2[\mathcal D_b,\mathcal D_a;u\otimes\mathbf1]
+[\mathcal R_{b,a}+\mathcal D_{\eta_0};u\otimes\mathbf1].
\end{aligned}
}
\tag{21}
\]

The scalar term is necessary because (19) contracts only \(\eta_+\). Combining (17) and (21), the residual class is represented by

\[
[\mathcal N_{b,a}+\mathcal D_{\eta_0};u\otimes\mathbf1].
\tag{22}
\]

The first summand acts as zero at each mark. The scalar current has individual actions \(-\eta_0\) and \(+\eta_0\); only their sum on the tensor product is zero. Consequently a presentation retaining individual operator pairs still retains the second summand. A quotient by total tensor-product operators kills it, but that is an additional change of presentation. Neither zero action nor the local primitive (11) alone proves that (22) is a Chevalley boundary in a presentation retaining the labels.

## The scalar coefficient

Put \(H_0=h+k\), \(m=H_0-1\), and \(a_mb=c\mathbf1\). Weight-zero skew symmetry gives \(b_ma=(-1)^{H_0}c\mathbf1\). Therefore

\[
\eta_0=C_{h,k}(t,Q)c\mathbf1,
\tag{23}
\]

where the exact integral coefficient is

\[
\begin{aligned}
C_{h,k}(t,Q)
={}&\frac{t^h-(-1)^{H_0}t^k}{(t-1)^{H_0}}\\
&+\sum_{s\ge1}\frac{Q^s}{1-Q^s}(t^s-t^{-s})
\left[(-1)^{H_0}\binom{k+s-1}{H_0-1}
-\binom{h+s-1}{H_0-1}\right].
\end{aligned}
\tag{24}
\]

This follows by expanding (3) and using \(\binom{k-s-1}{H_0-1}=(-1)^{H_0-1}\binom{h+s-1}{H_0-1}\). In particular \(C_{h,h}=0\), but unequal-weight descendants can give a nonzero scalar.

For example, if \(u,v\in I_1\) and \(u_1v=\lambda\mathbf1\), then

\[
\begin{aligned}
\eta_0(Tu,v)&=-2\lambda(t\partial_t)^2Z(t,Q)\mathbf1,\\
\eta_0(T^{(2)}u,v)&=3\lambda(t\partial_t)^2Z(t,Q)\mathbf1.
\end{aligned}
\tag{25}
\]

The factors two and three come from \((T^{(r)}u)_m=(-1)^r\binom mr u_{m-r}\). Both \(C_{2,1}\) and \(C_{3,1}\) equal \((t\partial_t)^2Z\). These are conditional examples using actual weight-one inputs when such inputs exist, not assumptions that every target has them or universal divisibility assertions.

If both inputs are quasiprimary, the scalar vanishes: the invariant form forces \(c=0\) for unequal weights, while (24) vanishes for equal weights. Nonprimary descendants are essential in (25).

Because \(c\mathbf1=a_mb\in I_0\), the defining inclusion \(\nu I\subseteq U\) gives \(\nu c\in R\). Since \(A_0=L_0=U_0=R\mathbf1\),

\[
\boxed{\nu\eta_0\in A_0\otimes S_B.}
\tag{26}
\]

Its class in \(E=(\nu A+L)/A\), and hence its scalar linking contribution, is zero. This arithmetic fact does not remove the labelled scalar current from (22).

## The selected relative residual

The argument is not restricted to commutators. If an actual two-mark current \(J\) has auxiliary principal part \(\sum_{r\ge0}c_rv^{-r-1}dv\), put \(a=\rho_t(J)\mathbf1=\sum_rT^{(r)}c_r\). Then the same construction gives

\[
\begin{aligned}
\mathcal N_J&=\sum_{r\ge1}\sum_{j=1}^r(-1)^j
\mathcal N_{j,T^{(r-j)}c_r},\\
J^{\rm old}&=J-\mathcal D_a-\mathcal N_J.
\end{aligned}
\tag{27}
\]

The second line has no auxiliary pole. Thus a vacuum-supported relative residual has the explicit representative

\[
[J;u\otimes\mathbf1]-h_0d[J;u\otimes\mathbf1]
=[\mathcal N_J+\mathcal D_{a_0};u\otimes\mathbf1]
\quad\text{in }D_1.
\tag{28}
\]

For the selected chain \(\Gamma_n\) of [channel sewing](channel-sewing-map.md), each auxiliary creation state \(K_h(\alpha)\) has strictly positive weight. Hence \(a_0=0\) termwise. Its reduced relative residual is exactly a sum of the translation-null terms in (28). It is zero in the simultaneous paired-operator quotient. In a presentation retaining those labels it has been reduced to specified integral unary translation chains, rather than proved to be a boundary in the complete derived sewing object.

The scalar linking map cannot distinguish these reductions, and they supply no new vanishing of the retained compensator value \(-d_n\). What remains is the comparison that installs these explicit translation homotopies in the intended global derived model while preserving the selected normalization.
