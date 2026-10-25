# Free coefficient lift and dual Cauchy exchange

Research date: 2026-10-25. The [entry](../ENTRY.md) and current [next step](status.md#next-step) were read for batch 34 from `f44c147`. The actual quadratic Cauchy residual has an explicit closed lift before the main dual coefficient is reduced modulo \(C\). Its free \(C\)-valued action is filled by genuine ordinary currents. A second exchange, using the dual Cauchy current and its ordinary old partner, replaces the fused-current representative by two marked terms and an explicit auxiliary coefficient correction.

Neither construction fills the original residual. They identify actual state-current products available for its two action-cone equations. In particular the free \(C\)-valued action cannot by itself serve as a nonzero obstruction after its ordinary old partners have been included.

## The actual row and its color exchange

Retain all notation and actual kernels from the [quadratic Cauchy transfer](cauchy-quadratic-row-transfer.md). In particular

\[
c_X^\mu=\frac13\sum_i v_i\otimes w_i=4\mu t_X,
\qquad v_i,w_i\in P\subseteq I\cap C,
\tag{1}
\]

and, in the specified raw current trivialization,

\[
f=-H_t(z)z^{n-1},\qquad g=z^nZ'(z,Q),
\]
\[
a_i=\mathcal J(v_i;f\,dz),\qquad
k_i=\mathcal J(\epsilon w_i;g\,dz),\qquad e=E_d.
\tag{2}
\]

The scalar current \(e\) is central and acts by zero on the marked modules used below. Put \(K_0=T+L_0\). Besides (2), the actual allowed currents include

\[
\boxed{
b_i=\mathcal J(w_i;g\,dz),\qquad
p_i=\mathcal J(\epsilon v_i;f\,dz).
}
\tag{3}
\]

The first is an ordinary old \(I\)-current. The second is a dual Cauchy current with its free label in \(\epsilon C\). No new current carrier is introduced.

The inclusion \(A\to U\) defined by the invariant form is a module map. On its image, the cotangent state products therefore satisfy

\[
Y(\epsilon u,z)v=\epsilon Y(u,z)v,\qquad
Y(u,z)\epsilon v=\epsilon Y(u,z)v.
\tag{4}
\]

These identities are used only on the actual embedded states in (1). They imply the full labelled-current bracket identity

\[
\boxed{[b_i,p_i]=-[a_i,k_i].}
\tag{5}
\]

Every fused term is present in (5). Explicitly,

\[
\frac13\sum_i[a_i,k_i]
=\sum_{j=0}^{2n-1}
\mathcal J\!\left(\epsilon F_j^\mu(X);
(\partial_z^{[j]}f)g\,dz\right),
\qquad
F_j^\mu(X)=\frac13\sum_i(v_i)_jw_i.
\tag{6}
\]

Thus (5) retains all nonvacuum terms, the scalar term, the zero \(A_1\) term, and the conformal term of the earlier finite list. It is an identity of the whole global bracket, including its original node and deck data.

Use \(m_0=\mathbf1\otimes\mathbf1\), \(m_1(v)=v\otimes\mathbf1\), and the actual transported auxiliary placement \(m_t(v)=\mathbf1\otimes\vartheta_t(v)\). On the original quotient coefficient module,

\[
\boxed{
a_i m_0=m_1(v_i)-m_t(v_i),\qquad
b_i m_0=-m_1(K_0w_i),\qquad
p_i m_0=-m_t(\epsilon v_i).
}
\tag{7}
\]

The last formula uses \(v_i\in C\) only at the main mark. Its auxiliary output remains the free state \(\epsilon v_i\).

## The free main coefficient and its exact return

Keep the ordinary coefficient module

\[
\mathsf M_0=A\otimes A_I^\circ.
\]

Replace only the main color-one coefficient by its original free lift:

\[
\widetilde{\mathsf M}_1
=(\epsilon U\otimes A_I^\circ)\oplus(A\otimes\epsilon U),
\qquad
\mathsf N_C=\epsilon C\otimes A_I^\circ.
\tag{8}
\]

There is the actual quotient map \(\widetilde{\mathsf M}_1\to\mathsf M_1\), with the indicated coefficient kernel. The ordinary current action preserves \(\mathsf N_C\). The integrated dual labels are unchanged. Consequently the actual action map has a free lift

\[
\widetilde\mu_{\rm act}:\mathsf V=\mathfrak k\otimes\mathsf M_0
\longrightarrow\widetilde{\mathsf M}_1,\qquad
\widetilde\mu_{\rm act}(k\otimes m)=km.
\tag{9}
\]

Define actual coefficient states

\[
n_i=\epsilon v_i\otimes\mathbf1\in\mathsf N_C,\qquad
u_i=k_i m_0=-\epsilon(K_0w_i)\otimes\mathbf1\in\mathsf N_C.
\tag{10}
\]

Here \(u_i\) is computed in the free main module; it was zero only after the main quotient. Since both old currents are regular at the auxiliary vacuum, (4) gives the genuine product equality

\[
\boxed{k_i m_1(v_i)=b_i n_i.}
\tag{11}
\]

The residual coefficient from the preceding transfer is

\[
r_X^\mu=\frac13\sum_i
\left(k_i\otimes m_t(v_i)-[a_i,k_i]\otimes m_0\right).
\tag{12}
\]

Using the module Jacobi identity before taking the main quotient gives

\[
\begin{aligned}
\widetilde\mu_{\rm act}\!\left(
k_i\otimes m_t(v_i)-[a_i,k_i]\otimes m_0
\right)
&=k_i m_t(v_i)-a_i(k_i m_0)+k_i(a_i m_0)\\
&=k_i m_1(v_i)-a_i u_i.
\end{aligned}
\]

Therefore its full free action is

\[
\boxed{
s_X^\mu:=\widetilde\mu_{\rm act}(r_X^\mu)
=\frac13\sum_i(b_i n_i-a_i u_i)\in\mathsf N_C.
}
\tag{13}
\]

This is an equality of actual coefficient states. In particular \(a_i u_i\) includes its auxiliary creation face: if \(u_i=-\epsilon K_0w_i\otimes\mathbf1\), that face is \(+\epsilon K_0w_i\otimes\vartheta_t(v_i)\). It is not removed by a vacuum projection.

For any of these coefficient modules write

\[
A_2(m;e,h)=m[e|h]-m[h|e].
\]

Since \(e\) is central and has zero action, the established module-bar convention gives

\[
\beta A_2(m;e,h)=hm[e].
\tag{14}
\]

The genuine ordinary-current two-chain

\[
\boxed{
z_C(X)=\frac13\sum_i
\left(A_2(n_i;e,b_i)-A_2(u_i;e,a_i)\right)
\in\mathcal B_2(U(\mathfrak l),\mathsf N_C)
}
\tag{15}
\]

therefore satisfies the exact filling equation

\[
\boxed{\beta z_C(X)=s_X^\mu[e].}
\tag{16}
\]

All currents in (15) belong to the actual Lie closure of \(e,a_i,b_i\), and all coefficients belong to its actual \(\mathsf N_C\)-orbit. This is a meaningful closed current sector. On that sector the displayed free \(C\)-valued return is a boundary. Evaluating only its scalar or conformal part cannot establish a nonzero connecting obstruction without also annihilating the full boundary (15).

## A closed lift using actual current products

There is an equally concrete description before applying the action-cone projection. In the free main current module bar put

\[
\boxed{
\widetilde q_X^\mu
=\frac13\sum_i
\left(
A_2(m_1(v_i);e,k_i)
-A_2(n_i;e,b_i)
\right).
}
\tag{17}
\]

Equation (11) makes this a literal cycle. Its projection to the original main quotient is exactly the original quadratic lift cycle \(q_X^\mu\), because \(n_i\) maps to zero. The second term in (17) is not zero in the free module; it is the actual coefficient-color correction making the lift closed.

The free version of the six-term Cauchy boundary has the extra action face

\[
\begin{aligned}
\beta\operatorname{Alt}_3(m_0;e,a_i,k_i)
={}&A_2(m_1(v_i);e,k_i)
-A_2(m_t(v_i);e,k_i)\\
&-A_2(u_i;e,a_i)
+A_2(m_0;e,[a_i,k_i]).
\end{aligned}
\tag{18}
\]

Combining (15), (17), and (18) gives

\[
\boxed{
\widetilde q_X^\mu
=\beta\mathcal T_X^\mu+\widetilde{\mathcal R}_X^\mu-z_C(X),
}
\tag{19}
\]

where \(\widetilde{\mathcal R}_X^\mu\) is the same auxiliary/fused expression as before, interpreted in the free main module.

The free action cone has differential

\[
d(x,y)=(\beta x+\widetilde\mu_{\rm act}y,-\beta y).
\]

Its explicit image of the closed correction in (19) is

\[
\boxed{\left(-z_C(X),\,r_X^\mu[e]\right).}
\tag{20}
\]

Equation (16) verifies directly that (20) is a cycle. Its projection is the original residual \((0,r_X^\mu[e])\).

This proves a closed free lift for these specified chains. It does not assert exactness after tensoring an arbitrary coefficient sequence with every bar term, invoke a PBW or flatness hypothesis, or replace the original derived coefficient resolution. In particular it gives no reason to discard a root Tor cycle.

## The dual Cauchy exchange in the original action cone

Return to the original quotient coefficient module, whose actual dual action is denoted by \(\mu_{\rm act}\). Put

\[
\ell_i=m_1(K_0w_i),\qquad
c_i=m_t(\epsilon v_i),\qquad
\pi_i=p_i\otimes m_0\in\mathsf V.
\tag{21}
\]

The actual diagonal ordinary action, together with (5) and (7), gives

\[
b_i\pi_i
=-[a_i,k_i]\otimes m_0-p_i\otimes\ell_i.
\]

Hence the coefficient

\[
\boxed{
r'_X=\frac13\sum_i
\left(k_i\otimes m_t(v_i)+p_i\otimes\ell_i\right)
}
\tag{22}
\]

satisfies

\[
\boxed{r_X^\mu-r'_X=\frac13\sum_i b_i\pi_i.}
\tag{23}
\]

The fused current in (12) has thus been transferred through an actual ordinary old action. It has not been projected away.

There is an explicit bar homotopy for (23):

\[
Y_X=\frac13\sum_i A_2(\pi_i;e,b_i),\qquad
\boxed{\beta Y_X=(r_X^\mu-r'_X)[e].}
\tag{24}
\]

Its marked dual action is also explicit. Since \(\mu_{\rm act}\pi_i=-c_i\), set

\[
\boxed{
x'_X=\mu_{\rm act}Y_X
=-\frac13\sum_i A_2(c_i;e,b_i).
}
\tag{25}
\]

The two components of the new representative are tied by the actual product identity

\[
\boxed{
\mu_{\rm act}r'_X=\frac13\sum_i b_i c_i,\qquad
\beta x'_X=-\mu_{\rm act}(r'_X[e]).
}
\tag{26}
\]

To see the first equality directly, \(k_i\) acting on the auxiliary ordinary state gives the same auxiliary dual output as \(b_i\) acting on \(c_i\). The other term of (22) gives \(-K_0w_i\otimes\vartheta_t(\epsilon v_i)\), because the main \(p_i\)-action is zero modulo \(C\). This is exactly the main creation face of \(b_i c_i\). Both marked contributions are retained.

Consequently the original action-cone cycle has the exact relation

\[
\boxed{
(0,r_X^\mu[e])
-d(0,-Y_X)
=(x'_X,r'_X[e]).
}
\tag{27}
\]

One may also read (27) directly from the genuine three-current product with entries \(e,b_i,p_i\):

\[
\boxed{
\beta\operatorname{Alt}_3(m_0;e,b_i,p_i)
=-A_2(\ell_i;e,p_i)
+A_2(c_i;e,b_i)
-A_2(m_0;e,[a_i,k_i]).
}
\tag{28}
\]

Thus the whole finite fused list in (6) is accounted for by a concrete current boundary and the displayed marked terms.

The exchanged representative has a filler precisely when there are actual finite ordinary bar chains \(y,x\) with

\[
\boxed{
\beta y=-r'_X[e],\qquad
\beta x=x'_X-\mu_{\rm act}y.
}
\tag{29}
\]

Indeed these are the two components of \(d(x,y)=(x'_X,r'_X[e])\). If (29) is solved, then \((x,y-Y_X)\) fills the original residual. Conversely any filler of the original residual gives a solution of (29) by adding \(Y_X\) to its second component. The correction \(x'_X\) is therefore part of the exact second equation, not an optional term.

## The retained source condition

Equations (15)–(20) solve the free \(C\)-valued return and construct a closed lift. Equations (22)–(29) give a further genuine state-current exchange and its exact auxiliary correction. They do not supply \(x,y\) in (29), nor prove that the primary class vanishes under all ordinary current actions.

All constructions are linear on the literal row (1). Thus they retain \(4\mu t_X\); they do not convert a general conductor into the coefficient-one four-lift. The same identities apply to the actual available lift row for \(s_T\), while preserving its coefficient class and the original resolution \(C\to U\).

No normalized scalar pairing was used in the exchange. The prior conformal return \(\mu c_2(X)/(3n)\), the opposite-coordinate vacuum return \(4\mu c_2(X)/n\) with every \(L_1^{[r]}\)-correction, and the original tensor-vacuum return \(\kappa^2=(12n)^2\) are unchanged. In particular (6) is not replaced by an invariant-pairing scalar.

Finally these are ordinary current-module chains. Their canonical Hopf images do not themselves provide a new retraction-kernel component. A native comparison still has to supply the prescribed \(\eta_t=p_t-J\rho p_t\) with \(Z_t=[4\eta_t]\), preserve the old component and root Tor, and solve its original free-source relation. The explicit closed lift (20) does not identify that native class or cancel its connecting period.
