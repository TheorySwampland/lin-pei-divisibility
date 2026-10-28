# A binary separating family and its wild overlap

Twelfth-batch exploration, 2026-10-28. This note constructs an actual characteristic-two stable genus-two family and a finite quaternion overlap. Its exact scalar boundary criterion retains both the first derivative and the second Hasse derivative, detecting the required parity on every branch \(4\nmid n\). The original VOA scalar Hodge evaluator is still unconstructed. All new derivations await independent review. The governing source is [ENTRY.md](../ENTRY.md) and [input/README.md](../input/README.md).

The principal new result is on the actual finite deformation base
\[
A_{\rm bin}=k[a,b,s]/(a^2,as,b^8,s^7),
\]
of dimension sixty-four over a field containing \(\mathbb F_4\). The weight-\(12n\) Hodge frame has trivial multiplier on this base. For a scalar section with the original separating boundary
\[
F_0=a_n^2\left(1+n b^3+\binom n2b^6\right),
\]
quaternion equivariance forces \(F_0'=D_b^{[2]}F_0=0\). Hence it forces \(a_n=0\), equivalently even \(D\), whenever \(4\nmid n\). This is a finite geometric extension obstruction, not an assumption that the VOA already supplies the required section.

The curve parameters \(a,b\) are distinct from the integer character coefficient \(a_n=P_V(0)\). The constant \(\eta\in\mathbb F_4\) below satisfies \(\eta^2+\eta+1=0\); it is unrelated to the ternary mixed-characteristic ramification parameter.

## An actual stable family

Over a field \(k\) of characteristic two, consider
\[
C_{a,b,s}:\qquad
y^2+h(x)y=x^3,\qquad
h(x)=1+a x+b s x^2+s^3x^3.
\tag{1}
\]
This is a characteristic-two hyperelliptic model of the type used in [Cléry–van der Geer, arXiv:2003.00249v2, §3](https://arxiv.org/html/2003.00249v2#S3). The following node calculation is direct.

Set
\[
u=x/y,\qquad v=s y/x,\qquad uv=s,\qquad
1/x=u^2R.
\]
Equation (1) becomes
\[
\boxed{R^2+(1+bv)R+a uR^2+u^3R^3+v^3=0.}
\tag{2}
\]
At \(u=v=a=b=0,\ R=1\), the derivative with respect to \(R\) is one. Hence there is a unique formal solution \(R\equiv1\), and the local family has the actual stable node \(uv=s\).

At \(v=0\), the component is the original elliptic curve
\[
E_a:\quad y^2+a xy+y=x^3
\]
at its point at infinity. At \(u=0\), the component has coordinates \((v,R)\) and equation
\[
E_b:\quad R^2+bvR+R=v^3.
\]
Its attaching point is \((v,R)=(0,1)\). Translation by its inverse point \((0,0)\) is
\[
(v,R)\longmapsto(R/v^2,R/v^3),
\tag{3}
\]
and sends the attaching point to the origin. It preserves \(dv/(1+bv)\), so this is the original pointed elliptic boundary after an actual differential-preserving translation.

On the fixed first-component slice \(a=0\), smoothness away from \(s=0\) follows directly. A singular point would have \(h=0\) and \(s^3y=1\). Eliminating \(x,y\) gives \(b^3=(1+s^3)^3\), whose difference is a unit at the formal origin. The smooth charts and the node chart (2) therefore give an actual stable genus-two family on this slice. The same formal stable construction with both \(a,b\) retained is the local deformation used below.

## The Hodge normalization

The two differentials
\[
\omega_1=dx/h,\qquad
\omega_2=sx\,dx/h
\tag{4}
\]
are regular relative dualizing differentials. A direct differentiation gives
\[
\frac{dx}{h}
=\frac{du}{1+v^3/R^2+a u}.
\tag{5}
\]
At \(v=0\), this specializes to \(dx/(1+a x)\), the invariant differential of \(E_a\). At \(u=0\), the second differential specializes to
\[
\omega_2=\frac{dv}{1+bv}.
\]
The specializations are a basis of the two elliptic Hodge lines. Thus (4) is a Hodge basis, and
\[
\boxed{\lambda=\omega_1\wedge\omega_2
=s\,(dx/h\wedge x\,dx/h)}
\tag{6}
\]
is the fixed determinant frame. No factor of two is introduced.

The elliptic invariants in the frame \(dx/(1+t x)\) are
\[
H=t,\qquad c_4=t^4,\qquad \Delta=1+t^3.
\tag{7}
\]
The original boundary \(f(E_a)f(E_b)\) is therefore retained. For \(a=0\),
\[
f(E_0)f(E_b)
=a_n\sum_{i=0}^n a_i b^{12(n-i)}(1+b^3)^i.
\tag{8}
\]
Its coefficients in degrees three and six are respectively
\[
n a_n^2,\qquad \binom n2a_n^2.
\tag{9}
\]
For odd \(n\), the former detects \(a_n\); for \(n\equiv2\pmod4\), the latter is \(a_n^2\) and the former vanishes. They must not be identified by ordinary repeated differentiation.

## A useful Hodge covariant

The Hasse determinant of (1), in the frame (6), is
\[
\boxed{\psi_1=ab+s^2.}
\tag{10}
\]
This also follows from the binary-cubic invariant \(K_1=a_0a_3+a_1a_2\) in [Cléry–van der Geer, §4](https://arxiv.org/html/2003.00249v2#S4), using \((a_0,a_1,a_2,a_3)=(s^3,bs,a,1)\) and dividing by the Hodge-frame factor \(s\).

The same paper's explicit \(K_3\) in §5 gives a rational weight-three Hodge section \(P=\chi_{13}/\chi_{10}\). Its coefficient in (6) is
\[
\boxed{
P=\frac{ab}{s^2}+\frac{a^2b^2}{s}
+1+a^3+b^3+s^3.
}
\tag{11}
\]
On the slice \(a=0\), this becomes the unit \(1+b^3+s^3\). Thus a scalar section on that slice need not see the whole local obstruction on the three-parameter source. The opposite elliptic deformation is retained in the attempted overlap calculation.

## The actual wild boundary automorphism

Choose \(r\in\mathbb F_4^\times\) and \(\eta\) with \(\eta^2+\eta=r^3=1\). On \(E_0:y^2+y=x^3\), the map
\[
x\longmapsto x+r,\qquad
y\longmapsto y+r^2x+\eta
\tag{12}
\]
has order four; its square is \(y\mapsto y+1\). These maps give the wild quaternion subgroup of the pointed supersingular elliptic automorphism group.

A direct substitution of (12) in (1) creates both an \(x\)-coefficient in \(h\) and extra coefficients in the sextic. The following construction normalizes these together.

For \(a=0,r=1\), a projective-coordinate ansatz is
\[
x_{\rm old}=\frac{A x+B}{C x+1},\qquad
y_{\rm old}=\frac{E y+Q_0+Q_1x+Q_2x^2+Q_3x^3}{(C x+1)^3}.
\tag{13}
\]
The boundary values are \(A=B=E=Q_1=1,\ Q_0=\eta,\ C=Q_2=Q_3=0\). The stable normalization uses
\[
A=1+sA_1,\quad B=1+sB_1,\quad C=s^3C_1,\quad
Q_0=\eta+sU_0,\quad Q_1=1+sU_1,\quad
Q_2=s^2U_2,\quad Q_3=s^4U_3.
\tag{14}
\]
Set
\[
H=(Cx+1)^3+bs(Ax+B)^2(Cx+1)+s^3(Ax+B)^3,
\quad E=H(0).
\]
The seven coefficients of
\[
Q(x)^2+H(x)Q(x)+(Ax+B)^3(Cx+1)^3+E^2x^3
\tag{15}
\]
must vanish. After dividing the coefficient equations by their respective powers \(s,s,s,s,s^3,s^5,s^7\), their reductions at \(s=0\) are
\[
\begin{array}{c|c}
x^0&B_1+U_0+b\eta\\
x^1&A_1+U_1+b\\
x^2&B_1+b\eta\\
x^3&A_1+b\\
x^4&C_1+bU_2+1\\
x^5&U_2+bU_3\\
x^6&U_3.
\end{array}
\tag{16}
\]
The Jacobian in the seven displayed unknowns is invertible. This supplies a unique formal solution for this ansatz. Its leading terms are
\[
A=1+bs+O(s^2),\quad B=1+\eta bs+O(s^2),\quad
C=s^3+O(s^4),
\]
\[
Q_0=\eta+O(s^2),\quad Q_1=1+O(s^2),\quad
Q_2=O(s^3),\quad Q_3=O(s^5).
\tag{17}
\]
Write \(H_i=[x^i]H\). The target family parameters are determined by
\[
a'=H_1/E,\qquad
s'=s\left(\frac{H_3}{s^3E}\right)^{1/3},\qquad
b'=\frac{H_2}{Es'}.
\tag{18}
\]
The cube root is the unique root congruent to one, since three is a unit. The quotients are integral formal series: \(H_3\) is divisible by \(s^3\), and \(H_2\) by \(s\). Thus the normalization equations construct an actual isomorphism between the two family members, not merely a transformation of scalar invariants.

It extends through the stable node. In the target node chart, \(Cx+1=1+uv^3C_1/R\) is a unit. Multiplying the denominator \(Ey+Q(x)\) by \(u^3R\) gives
\[
E+Q_0u^3R+Q_1u+u v^2U_2/R+u v^4U_3/R^2,
\]
again a unit. Hence \(u_{\rm old}=u_{\rm new}\) times a unit, and the same follows for \(v_{\rm old}\) from the actual node equations and \(s'/s\in k[[b,s]]^\times\). The boundary map is precisely the order-four elliptic automorphism (12), with the opposite component retained.

## The complete finite overlap

The normalization is calculated by the exact polynomial identity (15). The reproducible calculation is [binary-overlap-series.py](binary-overlap-series.py), with machine-readable parameter output [binary-overlap-series.json](binary-overlap-series.json). From the repository root, the command actually executed is

    uv run python research/lin-pei-divisibility-3/work/binary-overlap-series.py

The saved calculation uses only the Python standard library; it has no external package dependency. It works in \(\mathbb F_4[b][[s]]\), solves the seven equations through normalized order nine using their invertible constant Jacobian, and checks every normalized coefficient residual through that order. It then checks the displayed finite quaternion identities modulo \((b^8,s^7)\). The JSON stores the resulting parameter and Hodge series as finite exponent triples. These are exact polynomial checks supporting the new overlap derivation, not a scan of curve or VOA examples or an independent review of the surrounding VOA comparison.

For \(r=1\), the output through the required order is
\[
\begin{aligned}
a'&=(1+b^3)s^6+O(s^7),\\
b'&=b+(1+b^3)s^2+b^2s^4+s^5+\eta b^4(1+b^3)s^6+O(s^7),\\
s'&=s+bs^2+b^2s^3+
(1+\eta+\eta b^3)s^4\\
&\hspace{1.1cm}+(b+b^4)s^5+
\bigl(\eta b^2+(1+\eta)b^5\bigr)s^6+O(s^7).
\end{aligned}
\tag{19}
\]
The first elliptic parameter changes at order six. Thus setting it identically to zero would not give the full overlap.

To retain this term while bounding the source, pass to
\[
\boxed{A_{\rm bin}=k[a,b,s]/(a^2,as,b^8,s^7).}
\tag{20}
\]
The infinitesimal \(a\)-correction to the \(r=1\) boundary is explicit. Modulo \(a^2\), the original elliptic coordinate change is
\[
x_{\rm old}=x+1+a,\qquad
y_{\rm old}=(1+a)y+
\bigl(1+(\eta+1)a\bigr)x+\eta+(\eta+1)a.
\tag{21}
\]
It preserves \(y^2+a xy+y=x^3\). Since \(as=0\), adding these \(a\)-terms to the formal solution above verifies the full curve identity over (20): the two computations have no omitted mixed \(as\)-term.

Conjugation by \(x\mapsto r x\), \(r^3=1\), changes parameters by
\[
(a,b,s)\longmapsto(ra,r^2b,s)
\]
and leaves the Hodge determinant frame unchanged. It gives the remaining generators. Put \(\Delta=1+b^3\). The resulting exact automorphisms of (20), for \(r\in\mathbb F_4^\times\), are
\[
\boxed{
\begin{aligned}
g_r(a)&=a+r^2\Delta s^6,\\
g_r(b)&=b+r\Delta s^2+r^2b^2s^4+rs^5+\eta b^4\Delta s^6,\\
g_r(s)&=s+r^2bs^2+rb^2s^3+(1+\eta\Delta)s^4\\
&\hspace{1.2cm}+r^2b\Delta s^5+
r\bigl(\eta b^2+(1+\eta)b^5\bigr)s^6.
\end{aligned}}
\tag{22}
\]
They preserve each ideal in (20). Their common square is the central involution
\[
\boxed{
\iota(a)=a,\qquad
\iota(b)=b+b^4\Delta s^6,\qquad
\iota(s)=s+\Delta s^4.
}
\tag{23}
\]
The generators \(g_1,g_\eta\) have order four, common square \(\iota\), and commutator \(\iota\); they give \(Q_8\). The calculation script checks these identities on \(b,s\). The \(a\)-shifts add as \(r^2\Delta s^6\), which verifies the remaining identity on \(a\).

These are automorphisms of the actual finite family, not only of its base. The coordinate maps were obtained from (15) and (21), and the stable central fiber has no infinitesimal automorphism reducing to the identity: on either elliptic component a vector field fixing the node is zero. Thus the isomorphism relations are determined by the checked base maps and their original boundary automorphisms.

## The finite Hodge multiplier

Let \(J=A+BC\), and write \(T=s'/s\). The projective coordinate change (13) gives directly
\[
\boxed{\gamma^*\lambda_{\rm old}
 = M\lambda_{\rm new},\qquad
M=T^{-1}J^3E^{-2}.}
\tag{24}
\]
Indeed the two differential rows are
\[
\gamma^*\omega_{1,\rm old}
 =\frac JE\left(\omega_{1,\rm new}+\frac C{s'}\omega_{2,\rm new}\right),
\]
\[
\gamma^*\omega_{2,\rm old}
 =\frac{sJ}E\left(B\omega_{1,\rm new}+\frac A{s'}\omega_{2,\rm new}\right),
\]
whose determinant is (24). The displayed coefficients are integral in the stable charts.

On \(a=0\), the \(r\)-generator has
\[
M_r=1+r b^2s^2+r^2bs^4+
(1+\eta+\eta b^6)s^6\pmod{s^7}.
\tag{25}
\]
The infinitesimal elliptic part adds \(ar\). Since \(a^2=0\), \(as=0\), and \(s^7=0\), the fourth power of this unit is one. Therefore
\[
\boxed{M_r^{12n}=1\quad\text{in }A_{\rm bin}}
\tag{26}
\]
for every integer \(n\). The scalar invariance equations below use the original Hodge frame \(\lambda^{12n}\); they require no fractional or newly chosen vacuum normalization.

## The selected finite obstruction

The original separating boundary on (20) is independent of \(a\), since \(f(E_a)=a_n\pmod{a^2}\). It is exactly
\[
\boxed{
F_0(b)=a_n^2\left(1+n b^3+\binom n2b^6\right)
\quad\text{in }k[b]/(b^8).
}
\tag{27}
\]
An extension of this fixed boundary has the form
\[
F=F_0(b)+\sum_{j=1}^6s^jF_j(b).
\tag{28}
\]
There is no additional \(aG(b)\) term, since it would change the prescribed boundary. All \(F_j\) are taken modulo \(b^8\).

The center (23) first gives, in normal order four,
\[
\Delta F_1=0,\qquad\text{hence }F_1=0.
\tag{29}
\]
The \(s^2\) coefficient of \(g_rF-F\) is then
\[
r\Delta F_0',
\]
so \(F_0'=0\). The center's normal-order-six equation is
\[
b^4\Delta F_0'+\Delta F_3=0,
\]
and consequently
\[
F_3=0.
\tag{30}
\]

Now retain the second Hasse derivative
\[
D_b^{[2]}b^m=\binom m2b^{m-2}.
\]
It descends to \(k[b]/(b^8)\). The \(s^4\) equation from (22), before the already-vanishing terms are removed, is
\[
r^2\bigl(b^2F_0'+\Delta^2D_b^{[2]}F_0+bF_3\bigr)
+r\bigl(\Delta F_2'+b^2F_2\bigr)=0.
\tag{31}
\]
The functions \(r\mapsto r\) and \(r\mapsto r^2\) on \(\mathbb F_4\) are linearly independent over \(k\). Using \(r=1,\eta\), together with (30), separates the two coefficients. Since \(\Delta\) is a unit,
\[
\boxed{F_0'=0,\qquad D_b^{[2]}F_0=0.}
\tag{32}
\]
No division by \(n\), ordinary iteration of a third derivative, or omission of a normal correction is involved.

For the actual boundary (27),
\[
F_0'=n a_n^2b^2,\qquad
D_b^{[2]}F_0=n a_n^2b+\binom n2a_n^2b^4.
\tag{33}
\]
Thus an equivariant scalar Hodge extension forces both
\[
n a_n^2=0,\qquad \binom n2a_n^2=0.
\tag{34}
\]
These are equivalent to \(a_n=0\) whenever \(4\nmid n\). If \(4\mid n\), the boundary (27) is constant and has a constant equivariant extension. If \(a_n=0\), the zero section extends it. Hence for this particular original boundary, the finite extension criterion is exact:
\[
\boxed{
\text{equivariant scalar extension on }A_{\rm bin}
\quad\Longleftrightarrow\quad
4\mid n\ \text{or}\ a_n=0.
}
\tag{35}
\]
Because \(D\equiv a_n\pmod2\), this detects exactly the dyadic part of \(nD^2/12\in\mathbb Z\). It does not prove the further factor of two required by the full Lin–Pei target for odd \(n\).

The same argument describes the finite boundary image on the subspace without an \(a\)-term: it is \(k[b^4]/(b^8)\). Necessity is (32), and sufficiency follows because \(b^4\) is fixed by (22) modulo \(s^7\).

## The source boundary

The [actual current comparison](dyadic-separating-current-jet.md) retains the two original elliptic evaluators and their coefficient modules. At normal order two, the \(r\)-term in the overlap is represented by the actual primal stress column \(r s^2(\mathbf1\otimes\omega)\); the lower normal correction has the separate \(r^2bF_1s^2\) transformation. Its selected \(b^2\) value is \(r n a_n^2\).

At normal order four, use the original family Hasse column \(H_2=\nabla_b^2\mathbf1/2\), which that note constructs in the bounded physical dual \(L_e\), with all scalar endpoints. The complete displacement column is
\[
\mathcal C_4=\Delta^2H_2+b^2\nabla_b\mathbf1.
\tag{36}
\]
After tensoring the first original vacuum evaluator, its value is exactly
\[
\Delta^2D_b^{[2]}F_0+b^2F_0',
\]
the \(r^2\) part of (31). On the branch \(n\equiv2\pmod4\), its selected \(b^4\) coefficient is \((n/2)a_n^2\). This uses the bounded second family Hasse column; it does not require declaring a sixth pointwise Hasse state integral.

The geometry has therefore reached both selected source coefficients with their distinct normal corrections. It has not supplied a scalar map from the full VOA genus-two vacuum/current source to the Hodge line on \(A_{\rm bin}\). The actual relative cap and finite cofinite source still permit an obstruction until such a map is constructed. No quotient propagator, perfect cap, mixed-characteristic lift at two, or coefficientwise integral genus-two form is assumed.
