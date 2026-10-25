# The quadratic old return in the original row source

Research date: 2026-10-25. The [entry](../ENTRY.md) was reread in full and the latest [status](status.md) consulted. The quarter-valued primitive from the [sewing Euler calculation](old-return-euler-bockstein.md) can be placed in the original actual row source \(P\otimes U_n\), rather than only in a scalar coefficient extension or a tensor midpoint lattice. An explicit ordered quadratic row maps to that primitive under the already established canonical colored return. Its relation is a literal \(C_n\)-labelled tensor, with the normalized-pairing conductor retained.

On a full unimodular channel, the original selected source splits into twice this quarter direction, with the correct odd factor, and an explicit remainder of zero selected period. The remainder nevertheless has exact order four in the coefficient quotient and retains a nonzero root Tor class. An actual mode-bar filler for that remainder has integral trace cost, but its native fused face and free coefficient relation must remain in the comparison. This is an actual source placement and reduction, not a native cancellation theorem.

## The original source and its canonical return

Retain the odd-\(n\) conformal-line branch with \(n\ge3\), and write

\[
P=A_n,\qquad U_n=P^\#,\qquad
\nu=n/12,\qquad S=\nu B|_P,
\]
\[
C=L\cap\nu^{-1}U,\qquad
\widetilde{\mathcal T}=P\otimes_RU_n,\qquad
\mathcal N=P\otimes_RC_n.
\tag{1}
\]

Here \(C\) denotes the actual coefficient lattice. It is distinct from the physical zero-mode order. The original source is

\[
\mathcal P_2=\mathcal N
\xrightarrow{\ \iota\ }
\mathcal P_1=\widetilde{\mathcal T}.
\tag{2}
\]

Thus an element of \(\widetilde{\mathcal T}\) has source degree one, and its \(C\)-lift has source degree two. The corresponding unshifted coefficient resolution puts these terms in degrees zero and one.

The [actual canonical return](physical-colored-source-resolution.md#the-canonical-return-descends-on-the-actual-coefficient-resolution) is the map of coefficient resolutions

\[
\boxed{
f_0(p\otimes u)=\nu B(u,p)\omega\in U_2,\qquad
f_1(p\otimes c)=\nu B(c,p)\omega\in C_2.
}
\tag{3}
\]

Since \(n\) is a local unit, \(C_2=R\omega\), and the actual coefficient trace on this reference line sends \(a\omega\) to \(a\bmod R\). The formula uses the permitted one-dual-color mode path. It does not identify a dual vacuum with the original uncolored vacuum.

The integral normalized form \(S\) implies \(\nu P\subseteq U_n\). Consequently

\[
\boxed{P\subseteq C_n,\qquad P\subseteq I_n,\qquad
I=A\cap\nu^{-1}U.}
\tag{4}
\]

Both containments will be used for actual labels, not merely generic vectors.

## An ordered quadratic row

Choose a basis \(p_1,\ldots,p_d\) of \(P\) and its actual \(B\)-dual basis \(u^1,\ldots,u^d\) of \(U_n\). For the critical matrix \(X\) of an actual state, use the convention

\[
Xp_i=\sum_k x_{ki}p_k.
\tag{5}
\]

Define actual columns and an actual row tensor by

\[
v_i(X)=\sum_{j>i}
\bigl(x_{jj}Xp_i-x_{ji}Xp_j\bigr)\in P,
\]
\[
\boxed{
\mathcal Q(X)=\sum_i v_i(X)\otimes u^i
\in\widetilde{\mathcal T},
\qquad
t_X=\frac1n\mathcal Q(X).
}
\tag{6}
\]

Only the odd unit \(n\) is inverted. In particular the coefficient of \(Xp_j\) is \(x_{ji}\). With convention (5), \(B(u^i,Xp_j)=x_{ij}\), so contraction gives

\[
\begin{aligned}
\operatorname{tr}_B\mathcal Q(X)
&=\sum_{i<j}(x_{ii}x_{jj}-x_{ji}x_{ij})\\
&=c_2(X).
\end{aligned}
\tag{7}
\]

Therefore (3) sends this original-source element to the required quarter return:

\[
\boxed{
f_0(t_X)=\frac{c_2(X)}{12}\omega,\qquad
\bar\tau(f_0(t_X))=\frac{c_2(X)}{12}\pmod R.
}
\tag{8}
\]

This works without normalized unimodularity. The full dual row \(U_n\) is part of the original source, so its use adds no unsupplied dual lattice. It is not an assertion that the same row is an uncolored integral endomorphism or a unit original-vacuum evaluator.

The family is quadratic on actual state labels. Its polarization has columns

\[
v_i(X,Y)=\sum_{j>i}
\bigl(
x_{jj}Yp_i+y_{jj}Xp_i
-x_{ji}Yp_j-y_{ji}Xp_j
\bigr).
\tag{9}
\]

Contracting the corresponding row gives the integral identity

\[
\boxed{
\operatorname{tr}_B\bigl(
\mathcal Q(X+Y)-\mathcal Q(X)-\mathcal Q(Y)
\bigr)
=\operatorname{Tr}X\operatorname{Tr}Y-\operatorname{Tr}(XY).
}
\tag{10}
\]

After the prescribed energy multiplication \(2n\), this recovers \(2\nu\operatorname{Tr}(XY)\bmod R\) on trace-even labels. The crossed contraction is therefore present already in the actual source family.

The order of the basis fixes an ordered row representative. A different choice changes (6) by an actual tensor with zero contraction. Such a difference is not automatically in \(\mathcal N\). The selected decomposition below compensates it by an equal and opposite change of the remainder, so the original source is not changed by choosing this representative.

## A literal conductor-sensitive \(C\)-lift

Let \(\mu\) generate the normalized-pairing conductor

\[
\mathfrak a_S=\{\mu\in R:\mu P^*\subseteq j_S(P)\}.
\tag{11}
\]

Choose integral \(w_i\in P\) with \(S(w_i,p_j)=\mu\delta_{ij}\). Their relation to the actual dual basis is the equality

\[
\mu u^i=\nu w_i
\quad\text{in }U_n.
\tag{12}
\]

No inverse of \(\mu\) is used in any integral operation. Equations (6) and (12) give

\[
\boxed{
4\mu t_X
=\frac13\sum_i v_i(X)\otimes w_i
=:c_X^\mu
\in P\otimes P\subseteq\mathcal N.
}
\tag{13}
\]

This is a literal relation in the original \(C\to U\) resolution. It has the actual return

\[
f_1(c_X^\mu)=\frac{\mu c_2(X)}3\omega
=4\mu f_0(t_X).
\tag{14}
\]

On the full normalized-unimodular channel, take \(\mu=1\) and write \(c_X=4t_X\). The two actual states \(t_X,c_X\) then give the source subcomplex with differential four. If \(c_2(X)\) is a unit modulo \(2R\), the reference period in (8) has exact additive order four, so \(2t_X\notin\mathcal N\). In the unit residual case, the annihilator ideal is exactly \(4R\).

For a general nonunit conductor, (13) does not imply \(4t_X\in\mathcal N\). The exact additional obstruction is the coefficient class

\[
[4t_X]\in\widetilde{\mathcal T}/\mathcal N,
\qquad \mu[4t_X]=0.
\tag{15}
\]

Changing the original root cone from multiplication by four to multiplication by \(4\mu\) would change the problem. The actual uncolored stress construction instead uses the scaled row \(\mu^2t_X\), whose literal four-relation is

\[
4\mu^2t_X=\mu c_X^\mu\in\mathcal N.
\tag{16}
\]

Thus (8) places an unscaled colored quarter primitive in the original source, while (15) retains the conductor obstruction to its unscaled four-lift. Equation (16) matches exactly the previously constructed uncolored exterior channel; its \(\mu^2\) factor is not divided out.

## The selected source and its remainder

Assume now \(S\) is unimodular on the full \(P\). Let

\[
t_0=\sum_i p_i\otimes u^i
\tag{17}
\]

be the original critical coevaluation source. Its prescribed period is \(\nu d\bmod R\). The label \(\omega\) is allowed in \(I\), since \(\nu\omega\in U_2\), so this is the original unit choice of the allowed conformal coefficient. A previously specified additional scalar can be retained by multiplying all the displayed source identities by it.

For \(T=\mathcal K_n^\circ\) and even \(d\), put

\[
\boxed{s_T=t_0-2n\,t_T.}
\tag{18}
\]

The source identity is exact, rather than an equality of periods. Its reference period is

\[
\bar\tau(f_0(s_T))
=\nu\bigl(d-2c_2(T)\bigr)=0\pmod R.
\tag{19}
\]

Indeed the accepted characteristic congruence gives
\(c_2(T)\equiv\binom d2\pmod4\), and
\(d-2\binom d2=d(2-d)\) is divisible by eight for even \(d\).
Consequently \(d-2c_2(T)\in8R\).

The remainder is nevertheless not a coefficient boundary. Under unimodularity,

\[
\boxed{U_n=\nu P,\qquad C_n=P.}
\tag{20}
\]

The first equality is precisely perfectness of \(S=\nu B\); the second follows from
\(C_n=L_n\cap\nu^{-1}U_n=L_n\cap P=P\).
Identify \(\widetilde{\mathcal T}\) with \(\operatorname{End}_R(P)\) by
\(p\otimes u\mapsto pB(u,-)\).
Then

\[
\mathcal N=\nu^{-1}\operatorname{End}_R(P)
=4\operatorname{End}_R(P)
\quad\text{as an }R\text{-submodule}.
\tag{21}
\]

The last equality is equality of ideals, since \(\nu^{-1}=12/n\) is four times a unit.

Let \(Q_T\) denote the matrix of \(\mathcal Q(T)\). The matrix of the remainder is

\[
\boxed{S_T=I-2Q_T.}
\tag{22}
\]

It is invertible over \(R\), since it is the identity modulo the maximal ideal. Its class modulo (21) therefore has exact annihilator \(4R\). Thus \(s_T\) has exact order four in the original coefficient quotient despite (19).

The actual four-lift is explicit:

\[
\boxed{
4s_T
=\frac n3\sum_i\bigl(p_i-2v_i(T)\bigr)\otimes w_i
\in P\otimes P\subseteq\mathcal N.
}
\tag{23}
\]

In the unshifted coefficient resolution \((\mathcal N\to\widetilde{\mathcal T})\), the original root cycles satisfy

\[
\zeta(t)=(4t,-t),\qquad
\boxed{\zeta(t_0)=2n\,\zeta(t_T)+\zeta(s_T).}
\tag{24}
\]

These are literal cycles in the cone of multiplication by four. The class of \(\zeta(s_T)\) is nonzero because it records the nonzero coefficient class of \(s_T\) in the four-torsion kernel. After the original source shift, these retain the corresponding source degrees. No coefficient Tor class is set to zero merely because its scalar period vanishes.

The original native primitive family \(H(t)\) is \(R\)-linear. Hence its cofiber classes
\(\Gamma_t=(-H(t),t)\) and the connecting classes with a common denominator obey the same exact decomposition:

\[
\boxed{
\Gamma_{t_0}=2n\Gamma_{t_T}+\Gamma_{s_T},
\qquad
Z_{t_0}=2nZ_{t_T}+Z_{s_T}.
}
\tag{25}
\]

This uses the fixed common primitive family, rather than independently chosen endpoint fillers. Equations (18), (23)–(25) are how the quarter direction can be introduced without changing the selected \(\Gamma\) period or discarding its connecting data.

## A trace-compatible mode filler for the remainder

There is a further constructive reduction on this same unimodular channel. The actual circle construction supplies all ordinary critical matrix units \(e_{ij}\). Their state representatives can be taken in \(I\): the critical states \(p_i,w_j\) lie in \(I\) by (4), and the filters, coordinate operations and generalized state products used in the circle construction preserve that ideal.

The canonical colored paths supply actual colored loops \(\nu e_{ij}\). With the bar convention \(b(a_0[a_1])=a_0a_1-a_1a_0\), define, for an arbitrary matrix \(S=(s_{ij})\),

\[
\boxed{
K(S)=
\sum_{i\ne j}s_{ij}(\nu e_{ii})[e_{ij}]
+\sum_{i<d}s_{ii}(\nu e_{id})[e_{di}].
}
\tag{26}
\]

Every term uses an actual ordinary circle operator and an actual canonical colored loop. Direct multiplication gives

\[
\boxed{
bK(S)=\nu\bigl(S-\operatorname{Tr}(S)e_{dd}\bigr).
}
\tag{27}
\]

For \(S=S_T\), the remaining row
\(\operatorname{Tr}(S_T)p_d\otimes u^d\) belongs literally to \(\mathcal N\), since
\(\operatorname{Tr}(S_T)\in8R\) and \(4u^d\in P=C_n\).
Its generic prescribed trace is

\[
\nu\operatorname{Tr}(S_T)\in R.
\tag{28}
\]

Thus the coefficient-resolved physical mode bar has an explicit filler of the remainder, using (26) and this actual \(C\)-labelled relation, with no nonintegral trace cost.

This does not discard (24). The quotient mode filler can kill an image of the root cycle; it does not prove that the original cycle was zero. Nor does an \(I\)-labelled circle state automatically supply its required global old-current kernel. A native collision comparison must retain the fused face of (27), the \(C\)-lift in (28), and the prescribed difference between its native and operator-bar primitives. These are additional state and chain data, even though their scalar selected period is zero.

## The graded attachment condition

The source placement (6), the free lift (13), and the decomposition (25) are actual. To promote them to the required native cyclic comparison, the current-bar nullhomotopy must be defined on the whole participating coefficient resolution, not only on its endpoint tensors.

In the [prescribed relative Connes calculation](prescribed-relative-connes-class.md), this requires compatible maps

\[
h_1:\widetilde{\mathcal T}\longrightarrow\mathcal B_2,
\qquad
h_2:\mathcal N\longrightarrow\mathcal B_3,
\]

with the actual module-bar differential \(\beta\) satisfying

\[
\boxed{\beta h_1=g_1,\qquad \beta h_2=-h_1\iota.}
\tag{29}
\]

The new literal input for the second equation is \(c_T=4t_T\), or \(c_X^\mu\) with its retained conductor. It lies even in \(P\otimes A_n\), but this does not identify the free integrated dual label \(\epsilon A\) with an ordinary label. The original source keeps that distinction.

There is an actual native stress relation on this precise family. Write
\(A_2(m;e,k)=m[e|k]-m[k|e]\), retain the old central label \(e=E_d\), and use
\(a=J_{\omega}(1)\), \(k_i=J_{\epsilon w_i}(g)\), and
\(m_i=v_i(X)\otimes\mathbf1\). The integrated dual-\(C\) current \(k_i\) annihilates the main quotient but is retained as a free current entry. The actual current differential gives

\[
\begin{aligned}
\beta\operatorname{Alt}_3(m_i;e,a,k_i)
={}&A_2((T+n)v_i(X)\otimes\mathbf1;e,k_i)\\
&-A_2(m_i;e,J_{\epsilon w_i}(Dg)).
\end{aligned}
\tag{29a}
\]

Here \(T\) in \(T+n\) is the translation operator, not the selected critical matrix; \(D\) differentiates the global current coefficient. The three-current antisymmetrization and the two terms follow directly from the actual diagonal current action and stress bracket. Multiplying by \(1/3\) and summing uses exactly the literal row \(c_X^\mu\) of (13).

Since \(n\) is a unit, (29a) gives a candidate filler for the grading part, but retains the difference between translation of the root state and differentiation of its current coefficient. A source comparison cannot omit those terms or identify root translation with an integrated unary relation. The [nonvacuum stress transfer calculation](nonvacuum-stress-transfer-obstruction.md) treats this actual relation and its retained coefficient remainder. Thus ordinary row membership supplies a concrete native stress-transfer identity, not yet the required equation \(\beta h_2=-h_1\iota\).

Matching the original native primitive adds a condition beyond (29). If \(p_t\) is the native primitive and \(J,\rho\) are the actual current comparison and retraction, the difference

\[
\eta_t=p_t-J\rho p_t
\tag{30}
\]

must be retained in the kernel of \(\rho\). For a common relation \(a t\in\mathcal N\), its \(a\eta_t\) represents the prescribed connecting contribution. Replacing every native primitive by an ordinary current filler would set this term to zero and need not preserve \(Z_t\).

The [graded quarter-return extension](graded-quarter-return-extension.md) places this actual quarter row and its \(C\)-lift in a higher component, retaining every cell of the finite source and its connecting class. Its native inclusion must still satisfy (29)–(30) on \(t_T,c_T,s_T,4s_T\), and commute with the actual source connections. The graph construction or a scalar order-four identification alone supplies neither condition. The actual quarter row makes these requirements concrete on a finite specified family.

## The evaluator remains original

The construction uses the original allowed dual-color row source and its actual canonical return (3). Closing it as an uncolored tensor-vacuum channel still introduces the actual return \(\kappa^2=(12n)^2\), as in the [stress-return calculation](torus-stress-counterterm.md#the-true-vacuum-return). Its corresponding raw primitive is integral. No such factor is inverted here.

For a nonunimodular pairing, the unscaled colored quarter row (8), the obstruction (15), and the scaled uncolored row (16) remain distinct. For a unimodular pairing, the source remainder (22) remains nonzero even after its scalar period vanishes. These distinctions preserve the original source, conductor and evaluator while providing a genuine quarter-valued state lift.

The new result is the explicit original-source placement and its literal coefficient relation, together with an exact decomposition retaining the selected \(\Gamma\), the root Tor class and the connecting class. The trace-compatible remainder filler further reduces the operator comparison. A native graded attachment satisfying (29)–(30), with its connection and fused-face compatibility, is not yet constructed, so no selected-phase cancellation is inferred.
