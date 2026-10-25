# Nodal factor and sewing return of the Cauchy residual

Research date: 2026-10-25. The [entry](../ENTRY.md) and current [next step](status.md#next-step) were read in full for batch 34 from `f44c147`. The actual node residue splits the retained scalar current from the full two-mark ordinary current algebra. This makes the first Cauchy residual equation exactly an ordinary diagonal-coinvariant condition at the node, and lowers the second obstruction by one degree. The complete fused and auxiliary terms remain in that condition.

The splitting has a concrete limit over the full sewing base. An actual old stress commutator has scalar residue equal to \(Q^2\) times a dyadic unit. Its ordinary bar identity gives a corresponding \(Q^2\)-multiple relation on the Cauchy residual, retaining its noncentral current and coefficient returns. Neither the coinvariant primitive nor the remaining returning cycle is filled here.

## The retained residual

Use the actual modules and action from the [colored action cone](colored-current-action-cone.md):

\[
\mathfrak l=\text{ordinary }I\text{-currents},\qquad
\mathfrak k=\text{integrated }\epsilon U\text{-currents},
\]
\[
\mathsf M_0=A\otimes A_I^\circ,\qquad
\mathsf M_1=(\epsilon(U/C)\otimes A_I^\circ)
\oplus(A\otimes\epsilon U),
\]
\[
\mathsf V=\mathfrak k\otimes\mathsf M_0,
\qquad
\mu(k\otimes m)=km.
\tag{1}
\]

The diagonal ordinary action is
\(a(k\otimes m)=[a,k]\otimes m+k\otimes am\).
It is the actual action on both marked coefficients. Write \(e=E_d=d\mathbf1\,dz/z\), retaining the originally chosen generator \(d\) of the scalar label ideal.

The [Cauchy row transfer](cauchy-quadratic-row-transfer.md) uses actual currents \(a_i=-D_{v_i}\), \(k_i=O_{w_i}\) and coefficient states \(m_0,m_1(v_i),m_t(v_i)\). Their actions give

\[
a_i m_0=m_1(v_i)-m_t(v_i),\qquad
k_i m_0=k_i m_1(v_i)=0,
\]
\[
[a_i,k_i]m_0=k_i m_t(v_i).
\tag{2}
\]

The last identity includes the actual free auxiliary dual action. Set

\[
\boxed{
r_X^\mu=\frac13\sum_i
\bigl(k_i\otimes m_t(v_i)-[a_i,k_i]\otimes m_0\bigr),
\qquad \mu(r_X^\mu)=0.
}
\tag{3}
\]

The bracket in (3) is the whole finite fused list

\[
\frac13\sum_i[a_i,k_i]
=\sum_{j=0}^{2n-1}
\mathcal J\!\left(\epsilon F_j^\mu(X);
(\partial_z^{[j]}f)g\,dz\right),
\quad
F_j^\mu(X)=\frac13\sum_i(v_i)_j w_i.
\tag{4}
\]

No scalar or conformal contraction is substituted for (4). The degree-two action-cone image of the residual is \((0,r_X^\mu[e])\). Its original ordinary-bar equations are

\[
\beta y=-r_X^\mu[e],\qquad
\beta x=-\mu y,
\quad
y\in\mathcal B_2(U\mathfrak l,\mathsf V),\quad
x\in\mathcal B_3(U\mathfrak l,\mathsf M_1).
\tag{5}
\]

All subsequent statements at the node specialize this actual family at \(Q=0\); they do not replace its coefficient modules.

## The node residue on the full two-mark algebra

Let \(S_0\) be the actual separated-mark base at \(Q=0\). Every allowed current remains regular in the supplied frame at the node branch \(z=0\), even if it has a pole at the auxiliary smooth mark. In that branch frame a positive-weight component has the form

\[
a z^{h-1}f(z)\,dz,
\qquad a\in I_h,\quad h>0,\quad f\in S_0[[z]].
\tag{6}
\]

Its modes on the branch vacuum have indices at least \(h-1\ge0\) and annihilate that vacuum. A scalar component acts on the branch vacuum by its scalar residue. The supplied opposite-branch transition is retained; its vacuum is fixed, and positive states do not acquire a vacuum component under that transition.

Consequently the node vacuum line is a representation of the actual full two-mark current algebra. Its character is

\[
\lambda_0(J)=\operatorname{Res}_{z=0}
\operatorname{pr}_{\mathbf1}J\in dS_0.
\tag{7}
\]

The current Jacobi identity on this line gives \(\lambda_0([J,K])=0\). Since the scalar label lattice is the free line \(dS_0\), division by its specified basis defines an integral Lie character

\[
\boxed{
\chi(J)=\lambda_0(J)/d,
\qquad \chi([J,K])=0,
\qquad \chi(e)=1.
}
\tag{8}
\]

This extends the [old nodal residue character](nodal-old-scalar-period.md) to the two-mark ordinary algebra. It does not use the old coefficient vacuum projection, which would not be equivariant on arbitrary auxiliary nonvacuum states. No forbidden divided unit current is inserted: (8) extracts the coordinate of an existing scalar label in its own free basis.

The actual scalar current \(e\) is central and has zero action at both smooth marks. Hence it acts by zero on \(\mathsf V\), \(\mathsf M_1\), and each degree of the original free \(C\to U\) coefficient resolution. Put

\[
\boxed{
\mathfrak h=\ker\chi,
\qquad
\mathfrak l=S_0e\oplus\mathfrak h.
}
\tag{9}
\]

This is a direct sum of Lie algebras at the node. The ordinary Cauchy currents \(a_i\) have positive-weight labels and satisfy \(\chi(a_i)=0\), so they lie in \(\mathfrak h\).

## An integral bar splitting

Write \(H=U_{S_0}(\mathfrak h)\). The universal property, without a PBW premise, gives

\[
\boxed{U_{S_0}(\mathfrak l)=H\otimes_{S_0}S_0[e].}
\tag{10}
\]

For an actual coefficient module \(W\) on which \(e\) acts by zero, the normalized module bar has an integral chain homotopy equivalence

\[
\boxed{
\mathcal B_\bullet(U\mathfrak l,W)
\simeq
\mathcal B_\bullet(H,W)
\oplus \mathcal B_\bullet(H,W)[1].
}
\tag{11}
\]

Here the second summand has the shifted differential. One explicit inclusion of it is the central shuffle

\[
\boxed{
s_e\bigl(w[h_1|\cdots|h_q]\bigr)
=\sum_{j=0}^q(-1)^j
w[h_1|\cdots|h_j|e|h_{j+1}|\cdots|h_q],
\qquad \beta s_e=-s_e\beta.
}
\tag{12}
\]

For clarity, (11) does not require flatness of \(H\) or of the current-label module. Apply the integral Alexander–Whitney and shuffle maps to the two actual simplicial bars in (10). The polynomial bar with trivial coefficient has a literal contraction onto \(S_0\) in degree zero and the free line \(S_0\cdot[e]\) in degree one: its degree-one projection extracts the coefficient of the monomial \(e\), and its higher projections are zero. On monomial bars, a homotopy is

\[
\mathsf h([e^{a_1}|\cdots|e^{a_q}])
=
\begin{cases}
-[e|e^{a_1-1}|e^{a_2}|\cdots|e^{a_q}],&a_1>1,\\
0,&a_1=1,
\end{cases}
\qquad q\ge1.
\tag{13}
\]

The adjacent merging faces verify \(\beta\mathsf h+\mathsf h\beta=1-i\pi\) directly. Tensoring this actual homotopy with the other bar preserves the identity over any coefficient ring. Thus (11) follows from finite integral chain formulas. It is natural in coefficient maps, including \(\mu\) and the free coefficient inclusion.

In particular,

\[
H_j\mathcal B(U\mathfrak l,W)
\cong H_j\mathcal B(H,W)
\oplus H_{j-1}\mathcal B(H,W).
\tag{14}
\]

The class \(w[e]\) is the second component associated to \([w]\in W/\mathfrak hW\).

## The two exact nodal residual tests

For the first equation of (5), (11) gives the exact equivalence

\[
\boxed{
\exists y:\ \beta y=-r_X^\mu[e]
\quad\Longleftrightarrow\quad
[r_X^\mu]=0\text{ in }\mathsf V/\mathfrak h\mathsf V.
}
\tag{15}
\]

This makes diagonal coinvariants necessary as well as sufficient for this actual nodal equation. More explicitly, choose a finite chain

\[
p\in\mathcal B_1(H,\mathsf V),\qquad
\beta p=-r_X^\mu.
\tag{16}
\]

Since \(\mu r_X^\mu=0\), the chain \(\mu p\) is a one-cycle in \(\mathcal B(H,\mathsf M_1)\). A different choice of \(p\) changes its homology class by the image of a one-cycle from \(\mathsf V\). The complete residual filler therefore exists at the node exactly when (15) holds and

\[
\boxed{
[\mu p]=0\quad\text{in}\quad
\frac{H_1\mathcal B(H,\mathsf M_1)}
{\mu_*H_1\mathcal B(H,\mathsf V)}.
}
\tag{17}
\]

Equivalently, after changing \(p\) by a cycle if needed, the two equations become

\[
\boxed{
\beta p=-r_X^\mu,
\qquad
\beta q=-\mu p,
\qquad
q\in\mathcal B_2(H,\mathsf M_1).
}
\tag{18}
\]

They give an actual solution of (5) by

\[
\boxed{y=-s_ep,\qquad x=s_eq.}
\tag{19}
\]

Indeed \(\beta y=-r_X^\mu[e]\) and \(\beta x=s_e\mu p=-\mu y\). Conversely, applying the second summand projection of (11) to any solution of (5) yields (18). This also follows by applying (11) naturally to the full action cone. Thus extra ordinary bar length cannot bypass either test at the node.

The finite inverse of the established action-cone comparison then turns (19) into an actual ordinary current-module filler. To obtain a source nullhomotopy \(h_2\), the choices must still form a compatible linear family on the participating original rows and their free relations. Equations (15)–(18) do not themselves give those choices or their native cyclic attachment.

## The Cauchy change preserves both nodal obstructions

There is an exact comparison with the original row before Cauchy transfer. Define

\[
s_X^\mu=\frac13\sum_i k_i\otimes m_1(v_i),
\qquad
p_C=\frac13\sum_i(k_i\otimes m_0)[a_i].
\tag{20}
\]

The chain \(p_C\) lies in \(\mathcal B_1(H,\mathsf V)\). The actual diagonal action and (2) give

\[
\boxed{\beta p_C=r_X^\mu-s_X^\mu,\qquad \mu p_C=0.}
\tag{21}
\]

The first identity contains the complete bracket (4). The second is the actual quotient-coefficient equality \(k_i m_0=0\), not a deletion of an integrated label.

Consequently \([r_X^\mu]=[s_X^\mu]\) in the coinvariant quotient of (15). If \(p\) satisfies (16), then \(p+p_C\) has boundary \(-s_X^\mu\), and

\[
\mu(p+p_C)=\mu p.
\tag{22}
\]

Thus the Cauchy transfer changes neither of the exact nodal obstructions. It presents them through actual auxiliary and fused states; it does not eliminate them by itself.

The qualification about the main quotient in (21) matters for the original source. Before taking \(U/C\), the same old current has the free main return
\(k_i m_0=-\epsilon K_0w_i\otimes\mathbf1\in\epsilon C\otimes A_I^\circ\).
That return must be retained in the free coefficient resolution. The central contraction (11) is natural on that resolution as well, but it does not set this free return to zero. The [free coefficient exchange](free-coefficient-cauchy-exchange.md) constructs its actual coefficient correction and a closed free lift; its source relation remains part of the attachment.

That exchange also has a useful exact form under the nodal reduction. Use its genuine ordinary old currents \(b_i\), dual Cauchy currents \(p_i\), coefficients \(c_i=m_t(\epsilon v_i)\), and \(\pi_i=p_i\otimes m_0\). Define

\[
p_B=\frac13\sum_i\pi_i[b_i],\qquad
w_X=\frac13\sum_i c_i[b_i].
\tag{22a}
\]

The actual currents \(b_i\) have \(\chi(b_i)=0\), so these are bars over \(H\). The full bracket exchange gives

\[
\boxed{
\beta p_B=r'_X-r_X^\mu,\qquad
\mu p_B=-w_X,\qquad
\beta w_X=-\mu r'_X.
}
\tag{22b}
\]

Thus the exchanged representative has the exact lower-degree filling equations

\[
\boxed{
\beta p'=-r'_X,\qquad
\beta q'=w_X-\mu p'.
}
\tag{22c}
\]

Indeed \(p=p'+p_B\) has boundary \(-r_X^\mu\), and \(-\mu p=w_X-\mu p'\). The actual auxiliary-color coefficient \(w_X\) is therefore the required correction in the second nodal equation. It cannot be omitted after the fused-current term has been transferred through the ordinary old partner. Every \(F_j^\mu\) is retained by the complete bracket identity used to prove (22b).

## An actual sewing commutator prevents the same splitting

Return to the full accepted sewing base, still at two with odd \(n\). Let

\[
\nu=n/12,\qquad \kappa=12n,\qquad
F_r=\binom Dr Z,\quad D=z\partial_z,
\]
\[
a=J_\omega(F_2),\qquad b=J_\omega(F_4).
\tag{23}
\]

These are actual ordinary old \(I\)-currents. Define \(\widetilde\chi\) on current representatives by the same scalar Laurent coefficient divided by the actual scalar basis \(d\). The genuine stress bracket has scalar component

\[
\kappa\mathbf1
\left(\binom{D+1}{3}F_2\right)F_4\,\frac{dz}{z}.
\tag{24}
\]

Its other terms include the full weight-two stress term and the raw unary correction when that presentation retains it. The latter has zero scalar residue. Therefore the actual multiplication gives

\[
\boxed{
\Omega(Q):=\widetilde\chi([a,b])
=\frac{\kappa}{d}\Lambda(F_2,F_4)
=Q^2\upsilon(Q),
\qquad \upsilon(0)=-5\kappa/d\in R^\times.
}
\tag{25}
\]

The full integral series \(\Lambda\) is computed in the [pole transgression](pole-quarter-source-transgression.md). The chosen scalar generator \(d\) has the same dyadic valuation as \(\kappa\), so \(\kappa/d\) is a unit. If the basis convention is \(d=\nu^{-1}\), that unit is \(n^2\); no change to the originally chosen \(e\) is needed for (25).

Thus \(\widetilde\chi\) is not a Lie character over the full sewing ring. The exact nodal splitting (9) cannot be transported there by retaining the same Laurent projection. This failure is actual state multiplication with leading coefficient a dyadic unit, not an arbitrary central extension added to the problem.

Retain the entire genuine current

\[
\boxed{h=[a,b]-\Omega(Q)e.}
\tag{26}
\]

In a raw presentation, (26) includes its translation-null terms as well. Subtracting the constant scalar-residue term makes neither \(h\) nor its action zero.

## The resulting full-sewing relation on the residual

For any actual \(r\in\ker\mu\subseteq\mathsf V\), put

\[
A_2(r;a,b)=r[a|b]-r[b|a],
\]
\[
\boxed{
S_{a,b}(r)=(br)[a]-(ar)[b]-r[h].
}
\tag{27}
\]

The bar differential and the actual relation (26) give

\[
\boxed{
\Omega(Q)r[e]
=-\beta A_2(r;a,b)+S_{a,b}(r).
}
\tag{28}
\]

The returned chain is a literal cycle, and it remains in the kernel of the actual dual action:

\[
\boxed{\beta S_{a,b}(r)=0,\qquad \mu S_{a,b}(r)=0.}
\tag{29}
\]

The first statement follows from (28), since \(e\) acts by zero. The second follows term by term from equivariance of \(\mu\) and \(\mu r=0\). Thus this particular genuine stress transfer introduces no second action obstruction on its quotient-coefficient cycle. It still has the full first returning cycle (27).

For \(r=r_X^\mu\), the action terms in (27) include, for example,

\[
\begin{aligned}
ar_X^\mu={}&\frac13\sum_i
\bigl([a,k_i]\otimes m_t(v_i)+k_i\otimes a m_t(v_i)\bigr)\\
&-[a,\mathcal F_X^\mu]\otimes m_0
-\mathcal F_X^\mu\otimes am_0,
\end{aligned}
\tag{30}
\]

where \(\mathcal F_X^\mu=\frac13\sum_i[a_i,k_i]\) is exactly (4). The analogous formula holds for \(b\). Every marked action, every original fused state, and its actual further stress products remain in (30). In particular an old stress current can create a nonvacuum main coefficient even when the auxiliary coefficient already contains \(v_i\); that term is included in \(a m_t(v_i)\).

At the level of the full action cone, (28) is

\[
\boxed{
(0,\Omega r[e])
=d_{\mathcal Q}(0,A_2(r;a,b))+(0,S_{a,b}(r)).
}
\tag{31}
\]

Since \(\upsilon\) is a unit, multiplication of (31) by the allowed series \(Q^{2n-2}\upsilon^{-1}\) gives an actual relation for \(Q^{2n}r[e]\), without a negative sewing power. It replaces that multiple by the correspondingly scaled returning cycle. It does not divide by \(Q^2\), fill an unscaled residual, or prove the returned cycle is zero.

All displayed identities use the state/current differential. A mixed connection must also differentiate their parameter-dependent chains and scalar factors. In particular

\[
D_Q\bigl(Q^{2n-2}\upsilon^{-1}\bigr)
=Q^{2n-2}\upsilon^{-1}
\bigl(2n-2-\upsilon^{-1}D_Q\upsilon\bigr).
\tag{32}
\]

The additional term in (32), and the derivatives of the actual Cauchy and coefficient states, cannot be omitted in a two-parameter attachment. Formula (28) alone installs no new native connection.

## What remains for the original source

The row is still \(c_X^\mu=4\mu t_X\). Neither the nodal split nor (28) changes that relation to \(4t_X\) when the conductor is a nonunit. The same linear constructions retain the actual row \(4s_T\), whose source has nonzero root Tor although its selected scalar period is zero. The original vacuum closure still has its \(\kappa^2\) return.

The completed reduction is exact at the node: the complete residual has an ordinary filler precisely when (18) can be solved on its actual coefficient modules. Over full sewing, the actual stress product supplies the specified returning relation (28), with all faces present. Neither result identifies an ordinary current filler with the native component \(\eta=p-J\rho p\), or with its prescribed relation \(4\eta=Z\). Those require the original free coefficient and geometric comparison, including the old component and both parameter connections.

Thus there are now two concrete tests for further work: the lower-degree nodal equations (18), and the full-sewing returning cycle (27) on the explicit row (3). They are consequences of actual node geometry and actual state products. Their remaining unknowns have not been replaced by a scalar order, a split graph, or an evaluator match.
