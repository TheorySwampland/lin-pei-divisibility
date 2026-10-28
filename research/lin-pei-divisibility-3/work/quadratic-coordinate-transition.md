# A quadratic coordinate transition with the physical propagator

Research date: 2026-10-28. An actual passive integral coordinate change preserves the packed primal quadratic characteristic coefficient exactly when the state, residue kernel, physical grading projectors, and opposite endpoint are transported together. The proof uses the literal VOA coordinate-covariance residue and a finite triangular conjugation; it does not infer quadratic invariance from scalar modularity.

Changing only the state in the old zero-mode frame has an explicit different correction. Its first nontrivial positive-coordinate contact contains the integral operator \((L_2^2-3L_4)/2\). The stress correction retains the full Schwarzian coefficient \(12n\). Scalar \(P\)- and Hodge-gauge changes instead have genuine finite coefficient-mixing terms, given below. No comparison with the original physical dual/cap counterterm is assumed.

These are author derivations awaiting independent review. The accepted full refined-primal law is used as an input.

## The fixed quadratic law and physical coefficient operator

Let \(R\) be a dyadic DVR and let \(S\) be the actual simultaneously refined conformal seed. Put
\[
P(q)=\sum_{m\geq0}d_mq^m,\qquad
d_m=\operatorname{rank}_R S_m,\qquad
F_nS=\bigoplus_{m=0}^nS_m,\qquad H=L_0.
\]
For a finite-state series \(u(q)=\sum_ru_rq^r\), set
\[
A_u(q)=\sum_ro(u_r)q^r.
\]
Each coefficient preserves physical grade. Its literal propagated operator is
\[
\mathcal T_u(q)=A_u(q)q^H,
\qquad
\mathfrak o_n(u)
=[q^n]\mathcal T_u(q)|_{F_nS}
=\bigoplus_{m=0}^no(u_{n-m})|_{S_m}.
\tag{1}
\]
The accepted [refined-primal theorem](mixed-characteristic-ward-relation.md#a-quadratic-law-on-the-finite-primal-carrier) proves that
\[
Q_n([u])=e_2(\mathfrak o_n(u))\pmod{2R}
\tag{2}
\]
descends through every actual primal current row and two-sided differential evaluation row. Its polarization is denoted \(B_{Q_n}\).

The selected state still satisfies
\[
\mathfrak o_n(\Xi_H)=n(2n+1)\operatorname{pr}_{S_n}+4E,
\qquad B(\omega,\omega)=12n.
\tag{3}
\]
The form \(B\) and its inverse-Gram legs are unchanged.

## The actual residue transition

Let
\[
f(z)=a_1z+a_2z^2+\cdots,\qquad a_1\in R^\times,
\qquad g=f^{-1},
\]
and let \(U(f)\) be the [integral coordinate action](integral-coordinate-action.md#group-functor-and-convention). Its covariance is
\[
U(f)Y(u,z)U(f)^{-1}
=Y(U(f_z)u,f(z)),
\qquad f_z(t)=f(z+t)-f(z).
\tag{4}
\]
For homogeneous \(u\in S_h\), apply (4) to the actual zero-mode residue and change variables \(w=f(z)\). This gives the exact operator identity
\[
\boxed{
U(f)o(u)U(f)^{-1}
=
\operatorname{Res}_{w=0}
g(w)^{h-1}g'(w)\,
Y(U(f_{g(w)})u,w)\,dw.
}
\tag{5}
\]
The right side is the geometric zero mode in the new frame. Both its coefficient kernel and its centered state transform matter. All inverse-coordinate and Hasse coefficients are integral; no logarithmic coordinate is inserted. The vacuum case is interpreted by the same Laurent-residue identity.

Replacing the right side by \(o(U(f)u)\) would omit the kernel and the centered-coordinate dependence. In particular, the lower-weight summands of \(U(f)u\) occur in (5) with their actual transformed mode indices, not automatically with their own old-frame zero modes.

The same formula applies coefficientwise to \(f\in\operatorname{Aut}\mathcal O(R[[q]])\). On the finite filtered module \(F_nS\), the integral matrix
\[
U_n(q)=U(f(q))|_{F_nS}
\]
is triangular by physical weight, and its diagonal grade-\(m\) block is precisely
\[
U_n(q)_{mm}=a_1(q)^m I_{S_m}.
\tag{6}
\]
Its inverse has the same filtered property.

## Exact invariance under a matched primal frame change

Transport the physical insertion and propagator together:
\[
A_u(q)\longmapsto U_n(q)A_u(q)U_n(q)^{-1},
\qquad
q^H\longmapsto U_n(q)q^HU_n(q)^{-1}.
\tag{7}
\]
This is the actual change of a finite state frame at the sewn endpoint. The opposite functional endpoint transforms by the inverse dual matrix, so that its evaluation pairing is retained. In physical invariant-form notation, these are the same original dual legs in the new frame; \(U(f)\) is not being declared an isometry of a fixed scalar Gram matrix.

The propagated operator therefore becomes
\[
\mathcal T_u^{\,f}(q)
=U_n(q)\mathcal T_u(q)U_n(q)^{-1}.
\tag{8}
\]
Since \(\mathcal T_u\) is block diagonal, (6) implies that (8) is triangular and has exactly the same diagonal blocks as \(\mathcal T_u\). Taking a coefficient preserves this triangular structure, even when \(f\) depends on \(q\). Thus
\[
\boxed{
\det\left(1+t[q^n]\mathcal T_u^{\,f}\right)
=
\det\left(1+t\mathfrak o_n(u)\right).
}
\tag{9}
\]
In particular the second characteristic coefficient is unchanged integrally, not just modulo two.

There is a corresponding exact polarization statement. The same simultaneous conjugation transports two propagated insertions. Their selected coefficients are triangular with the old diagonal blocks, so the traces of each coefficient and of their product agree. Hence the bilinear polarization in (2) is also unchanged.

Every computation in (5)–(9) takes place on the actual finite filtered source \(F_nS\). The coordinate action preserves this submodule, and the \(q\)-power attached to an original propagating grade above \(n\) cannot contribute to \(q^n\). The result is not an assertion that a positive coordinate matrix and its physical transpose act identically on the full untruncated dual-state module.

The full opposite functional \(\varphi\circ U(f)^{-1}\) can have support above the original functional's grade. Its restriction to \(F_nS\) is all that the filtered primal paths in (8) can observe. Formula (9) is therefore an exact finite primal observation; it is not a current-chain identity deleting the higher opposite-dual support on arbitrary mixed insertions.

The transition has the exact Čech cocycle law. With the convention \(U(f\circ g)=U(f)U(g)\),
\[
\mathcal T_u^{\,f\circ g}
=U_n(f)\left(U_n(g)\mathcal T_uU_n(g)^{-1}\right)U_n(f)^{-1}.
\tag{10}
\]
Thus no scalar quadratic cocycle remains for these matched primal frame changes. Passing to the current quotient uses the actual coordinate-covariant current source and its full Hasse relations. It does not replace that source by a collection of scalar traces.

## The positive-coordinate connection contact

For a \(q\)-dependent coordinate frame, the logarithmic connection must also be transported. Let
\[
\mathcal M_f=(\Theta U(f))U(f)^{-1}.
\]
The genuine right logarithmic derivative of the coordinate is the integral positive vector field
\[
v_f(z)=(\Theta f)(f^{-1}(z))
=\sum_{r\geq0}v_r(q)z^{r+1}.
\]
Differentiating the integral group action gives the actual finite-on-states expression
\[
\boxed{
\mathcal M_f=\sum_{r\geq0}v_r(q)L_r,\qquad
\nabla_f
=U(f)\nabla_{\mathrm{raw}}U(f)^{-1}
=\Theta+U(f)\mathcal A U(f)^{-1}-\mathcal M_f.
}
\tag{10a}
\]
All positive-Virasoro descendants occur in this identity. No separate nonintegral exponential is used. Its overlap law is
\[
\mathcal M_{f\circ g}
=\mathcal M_f+U(f)\mathcal M_gU(f)^{-1},
\tag{10b}
\]
so these actual connection corrections satisfy the Čech cocycle exactly.

On the stress state the same expression retains the differentiated Schwarzian:
\[
\mathcal M_f\omega
=2\frac{\Theta a_1}{a_1}\omega
+12n\,a_1^{-2}(\Theta\beta(f))\mathbf1.
\tag{10c}
\]
In particular, although the positive coordinate group has an honest action, its action on the stress state still has this vacuum term.

There is a useful cancellation for the selected quadratic Ward column. Write
\(\nabla_0=\Theta+U(f)\mathcal A U(f)^{-1}\), so \(\nabla_f=\nabla_0-\mathcal M_f\). Since \(\mathcal M_f\mathbf1=0\), the difference between the two quadratic columns is exactly
\[
\begin{aligned}
&\left(2\nabla_f^2+\nabla_f-24nS_1\right)\mathbf1
-\left(2\nabla_0^2+\nabla_0-24nS_1\right)\mathbf1\\
&\hspace{12mm}
=-2\mathcal M_fU(f)\omega
=-4a_1(\Theta a_1)\omega
-24n(\Theta\beta(f))\mathbf1.
\end{aligned}
\tag{10d}
\]
It is a multiple of four in the actual primal state source. Thus this specified coordinate-connection contact does not change \(Q_n\) modulo two. The equality retains the coefficient derivatives and the vacuum term before using their divisibility. Scalar changes of the vacuum evaluator behave differently, because their connection correction does not kill \(\mathbf1\); those are calculated below.

## The state-only correction contains a divided positive contact

There is a separate, useful calculation when the old zero-mode frame is deliberately held fixed. For a coordinate \(f\) with coefficients independent of \(q\), write
\[
r_f(u)=U(f)u-u.
\]
The exact change in that fixed frame is
\[
\boxed{
Q_n(U(f)u)-Q_n(u)
=Q_n(r_f(u))+B_{Q_n}(u,r_f(u)).
}
\tag{11}
\]
For general series the same identity holds with the actual coefficient packing; no linearity over the jet algebra is assumed.

For a square-zero parameter \(t\), the actual coordinate \(f(z)=z+t z^{r+1}\) has \(U(f)=1+tL_r\). Consequently its fixed-frame first-order contact is
\[
t\,B_{Q_n}(u,L_ru).
\tag{12}
\]
At second order, one must use a genuine integral coordinate rather than assume an integral flow of \(L_2\). For
\[
f_t(z)=z+t z^3
\]
the actual finite coordinate expansion is
\[
\boxed{
U(f_t)=1+tL_2+t^2D_2+O(t^3),
\qquad
D_2=\frac{L_2^2-3L_4}{2}.
}
\tag{13}
\]
Although its displayed expression is rational, \(D_2\) is integral on \(S\): it is the \(t^2\)-coefficient of the established integral group-functor action. The \(-3L_4\) term comes from the logarithm of the actual coordinate \(z+t z^3\); it is absent from the nonintegral formal flow \(z/\sqrt{1-2tz^2}\).

Applying the quadratic law gives the exact second jet
\[
\boxed{
Q_n(U(f_t)u)-Q_n(u)
=
tB_{Q_n}(u,L_2u)
+t^2\left[Q_n(L_2u)+B_{Q_n}(u,D_2u)\right]
\pmod{t^3,\,2R}.
}
\tag{14}
\]
This is the higher mixed contact required if the state alone is transformed in the old evaluator. Ordinary positive-Virasoro information about \(L_2u\) does not permit omission of \(D_2u\). For the refined strong generators, full-coordinate primarity modulo two controls the entire lower coordinate coaction, including \(D_2u_i\); that generator statement is not silently extended termwise to every composite state.

For arbitrary coordinate changes, the fixed-frame correction
\(\Delta_f(u)=Q_n(U(f)u)-Q_n(u)\) satisfies
\[
\Delta_{f\circ g}(u)
=\Delta_f(U(g)u)+\Delta_g(u).
\tag{15}
\]
Formula (14) is its actual second coordinate jet. The absence of a cocycle in (9) refers instead to the fully transported residue and endpoint frame.

## The stress Schwarzian is retained before reduction

The exact rank-two coordinate law is
\[
U(f)\omega=a_1^2\omega+12n\,\beta(f)\mathbf1,
\qquad
\beta(f)=\frac{a_3}{a_1}-\frac{a_2^2}{a_1^2}.
\tag{16}
\]
Its integral cocycle is
\[
\beta(f\circ g)=g_1^2\beta(f)+\beta(g).
\tag{17}
\]
For centered coordinates, the same formula uses the full Hasse coefficients \(f^{[j]}(z)\). This is the actual vacuum Schwarzian term, with no division by six in the residue ring.

For constant coordinate coefficients, the fixed-frame stress correction is
\[
\begin{aligned}
e_2(\mathfrak o_n(U(f)\omega))
={}&a_1^4Q_n(\omega)\\
&+12n\,a_1^2\beta(f)\,
B_{Q_n}(\omega,\mathbf1)
+(12n)^2\beta(f)^2Q_n(\mathbf1)
\pmod{2R}.
\end{aligned}
\tag{18}
\]
The notation in the right side denotes reductions of the corresponding integral characteristic expressions. Both central terms vanish modulo two, but their actual coefficients are retained in (18).

For the bounded physical state \(e=\omega/12\), the same source law is
\[
U(f)e=a_1^2e+n\beta(f)\mathbf1.
\tag{19}
\]
The vacuum term in (19) is not even in general. Formula (2) is a primal law and is not thereby defined on this dual state. Transporting (19) through a physical dual/cap comparison requires its original vacuum contribution and Gram factor \(12n\); the primal invariance (9) does not remove them.

The original physical Gram matrix makes this distinction explicit. In the transformed actual state basis \((\mathbf1,U(f)\omega)\), it is
\[
\begin{pmatrix}
1&12n\beta\\
12n\beta&12n\,a_1^4+(12n\beta)^2
\end{pmatrix},
\qquad \det=12n\,a_1^4.
\tag{19a}
\]
The mixed vacuum entry is retained; neither the determinant nor its conformal factor is normalized to a unit.

For the bounded state \(e\), the corresponding physical half-norm difference is
\[
\boxed{
\frac{B(U(f)e,U(f)e)}2
-a_1^4\frac{B(e,e)}2
=\frac{n^2\beta(f)^2}{2}.
}
\tag{19b}
\]
For odd \(n\), the genuine integral coordinate \(f(z)=z+z^3\) has \(\beta=1\), so this unweighted half-norm contact need not be integral. This does not define a new quadratic law on an odd vacuum lattice; it identifies the exact vacuum term that such a physical comparison must handle.

For the original trace mark \(\tau_n=D e\), the same difference is
\[
\frac{n^2D^2\beta(f)^2}{2}.
\tag{19c}
\]
It is integral on the residual even-\(D\) branch. Thus (19b) is not asserted to be a new nonzero obstruction for the selected marked multiple; the source vacuum contact and its actual multiplicity must be distinguished.

## Scalar gauge changes have finite two-insertion contacts

A scalar change of vacuum/Hodge frame differs from the passive state-coordinate change (7). Let \(g(q)=\sum_{r\geq0}g_rq^r\in R[[q]]^\times\), and multiply the evaluator by \(g\). At the actual operator level this replaces \(\mathcal T_u\) by \(g\mathcal T_u\). Define, on \(F_nS\),
\[
M_k(u)=\iota_{k,n}\mathfrak o_k(u),\qquad 0\leq k\leq n,
\]
where \(\iota\) extends by zero on higher physical grades. Then the selected operator becomes
\[
\boxed{
\mathfrak o_n(gu)=\sum_{r=0}^ng_rM_{n-r}(u).
}
\tag{20}
\]
This is coefficient convolution on actual physical-grade operators. It is not scalar multiplication of a single selected matrix.

For explicit contacts, put
\[
T_k(u)=\operatorname{Tr}\mathfrak o_k(u)=[q^k]\mathsf Z(u),
\]
\[
K_{k,\ell}(u,v)
=\sum_{m=0}^{\min(k,\ell)}
\operatorname{Tr}_{S_m}
\left(o(u_{k-m})o(v_{\ell-m})\right).
\tag{21}
\]
These are the actual coefficient-packed one- and two-insertion traces, with their original state modes. Exterior polarization gives the complete finite gauge law
\[
\boxed{
\begin{aligned}
Q_n(gu)
={}&\sum_{r=0}^ng_r^2Q_{n-r}(u)\\
&+\sum_{0\leq r<s\leq n}
g_rg_s\left[
T_{n-r}(u)T_{n-s}(u)
-K_{n-r,n-s}(u,u)
\right]\pmod{2R}.
\end{aligned}
}
\tag{22}
\]
Before reduction, the same formula holds with each \(Q_k\) replaced by its integral representative \(e_2(\mathfrak o_k)\). The notation \(k<n\) denotes the smaller coefficient window of the same VOA and central charge, not a new VOA target.

The whole vector of finite coefficient operators transforms by the triangular convolution matrix \(J_g\):
\[
(M_0,\ldots,M_n)\longmapsto J_g(M_0,\ldots,M_n),
\qquad J_gJ_h=J_{gh}.
\tag{23}
\]
Thus (20)–(22) have an exact cocycle law on the finite coefficient system with its mixed polarizations. A law on the single coefficient with no \(K_{k,\ell}\)-contacts does not follow.

For the normalized evaluator, \(g=P^{-1}\); for the actual Tate Hodge normalization, \(g=\prod_{r\geq1}(1-q^r)^{24n}\). Their values must be inserted in (20)–(22). No replacement of \(P\) by \(1\) is made before this transport. Under a Hodge root-frame change, the scalar transition is a twelfth-power frame transition \(g=\gamma^{12n}\). Modulo two it is a square, which removes its odd coefficient shifts, but the remaining even shifts and their mixed terms in (22) persist.

For example, even the active stress scaling \(u=\alpha(q)^2\omega\) has blocks
\[
\mathfrak o_n(u)|_{S_m}
=m\,[q^{n-m}]\alpha(q)^2\,I_{S_m}.
\tag{24}
\]
It does not generally multiply the old selected value by a single scalar \(\alpha^4\). In an actual passive coordinate transition, the transformed residue and grading frames in (5)–(8) compensate exactly this state-only effect.

## The Ward gauge has its own vacuum contact

Write
\[
b(q)=\Theta g/g.
\]
Compatibility of the raw evaluator with the rescaled evaluator \(g\mathsf Z\) requires the actual source shift
\[
\nabla^g=\nabla_{\mathrm{raw}}+b.
\tag{25}
\]
For \(g=P^{-1}\), this is the accepted normalized operator
\(\nabla_{\mathrm{raw}}-\Theta P/P\); for the Tate Hodge gauge it is
\(\nabla_{\mathrm{raw}}-24nS_1\).

If the displayed raw polynomial is copied into the shifted Ward operator, the resulting column has the exact source change
\[
\begin{aligned}
\Xi_H^{\,b}
&=\left(2(\nabla_{\mathrm{raw}}+b)^2
+(\nabla_{\mathrm{raw}}+b)-24nS_1\right)\mathbf1\\
&=\Xi_H+4b\,\omega+
\left(2\Theta b+2b^2+b\right)\mathbf1.
\end{aligned}
\tag{26}
\]
The coefficient derivative in the Ore square supplies \(2\Theta b\); omitting it would give the wrong state.

In particular,
\[
\boxed{\Xi_H^{\,b}\equiv\omega+b\mathbf1\pmod{2S[[q]]}.}
\tag{27}
\]
Thus copying the raw polynomial into a normalized-phase calculation can introduce a nonzero vacuum coefficient even though the original primal Schwarzian correction (16) is a multiple of twelve. To transport the original selected column, one must instead retain the inverse shift in its polynomial:
\[
\Xi_H
=\left(2(\nabla^g-b)^2+(\nabla^g-b)-24nS_1\right)\mathbf1.
\tag{27a}
\]
The evaluator convolution (20) is still required. Equations (26)–(27a) specify the exact mixed vacuum correction between these two choices; they do not prescribe changing the selected class or rescaling the physical invariant form.

## The node and the remaining mixed comparison

The accepted integral node sheaf pairs the two branches \(xy=q\) with their opposite-coordinate state action. A change of finite state frame has the primal transition \(U_n\) and the inverse functional-dual transition; their contraction is exactly the conjugation in (8). The physical realization of that functional dual uses the original invariant form and its complete opposite-coordinate descendants. Formula (9) proves invariance of the primal characteristic value in this matched finite frame. It does not identify that finite functional-dual transport with a new integral physical dual overorder.

Changing a chosen lift of a logarithmic base vector field by an actual vertical stress field changes its insertion action by the corresponding genuine current row. The [strict stress-graph construction](global-differential-carrier.md#the-strict-current-algebroid) retains the opposite-node branch and makes these differences coherent modulo twelve. On the accepted refined primal source, their quadratic and polarized defects vanish by (2). Over \(R\), the retained central term is still \(12n\) times the integral Hasse Schwarzian coefficient. For a divided stress insertion its vacuum term is the one in (19), which is not killed by that primal argument.

Consequently local integral coordinate-frame changes introduce no new primal quadratic obstruction after full transport. Scalar gauge changes require the explicit finite contacts (21)–(22) and (26). A global comparison with the original physical dual module and its exterior edge counterterm must still carry those contacts, the inverse-Gram conductor, and \(12n\). Neither (9) nor the scalar global differential theorem supplies that mixed comparison or a vanishing of the selected value \(Q_n([\Xi_H])\).
