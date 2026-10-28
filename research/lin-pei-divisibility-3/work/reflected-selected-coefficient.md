# Reflection of the selected coefficient source

Thirteenth-batch author derivation, awaiting review. The [entry](../ENTRY.md) has been reread in full. The [complete coefficient/current comparison](marked-coefficient-current-comparison.md) and its exact physical endpoint are inputs. The task is to determine the actual reflection maps, not to infer invariance from a scalar parity or from the ordinary trace adjoint.

The selected comparison has several distinct actions: an adjoint on the ordinary VOA, a sheet relabelling, a permutation of the marked points, a geometric inversion, and, when used, coefficient conjugation. The descended crossed line and the selected normal-jet coefficient each have an explicit transformation. Neither can be replaced by an unspecified trivial scalar target.

## The descended full crossed line

Use the entire crossed intertwiner line from [the integral return descent](ternary-integral-return.md#descent-of-the-complete-crossed-line). Over \(K_0=K(\zeta_3)\), its ordinary cover is

\[
E:\quad y^3=x(x-1),
\tag{1}
\]

with the marked points over \(0,1,\infty\) and the original cube-root coordinates. The full residue Ward quotient is one-dimensional. Its original vacuum value is

\[
\kappa_V=3^{-6n}a,\qquad a=P_V(0).
\tag{2}
\]

When \(a\ne0\), this anchors the whole line, including all charged components of the complete intertwiner. The cover/ordinary-block correspondence uses the full coordinate-action state sheaf and residue Ward relations, as in [Gui, Theorem 2.2.6 and §1.2.1](https://arxiv.org/html/2111.04662v3#S2.SS2). The accepted descent supplies the original coefficient field; the following reflection map acts on that full line. If \(a=0\), the selected character scalar is already zero, and no nonzero vacuum anchor is asserted.

There are three explicit commuting or normalizing maps on (1):

\[
\begin{aligned}
\delta(x,y)&=(x,\zeta_3y),\\
\rho(x,y)&=\left(\frac1{1-x},-\frac y{1-x}\right),\\
\mathfrak r(x,y)&=(1-x,y).
\end{aligned}
\tag{3}
\]

The first is the deck action. The second cycles the three marked points and satisfies \(\rho^3=1\). The third swaps the first two marked points and fixes infinity. Direct substitution proves

\[
\rho\delta=\delta\rho,\qquad
\mathfrak r\delta=\delta\mathfrak r,\qquad
\mathfrak r\rho\mathfrak r=\rho^{-1}.
\tag{4}
\]

For \(\eta=dx/y^2\), one has \(\rho^*\eta=\eta\) and \(\mathfrak r^*\eta=-\eta\). Thus this geometric reflection inverts the marked-point translation, while commuting with the deck action. External sheet relabelling can invert the permutation \(g\), but is a separate operation. Equations (3)–(4) do not identify those two cyclic actions.

## Original ramified coordinate matrix

Choose the compatible algebraic local parameters

\[
t_0=-y(1-x)^{-1/3},\qquad
t_1=yx^{-1/3},\qquad
t_\infty=\frac yx(1-1/x)^{-1/3}.
\tag{5}
\]

Their cubes are \(x,x-1,x^{-1}\), respectively. The unit roots in (5) have constant coefficient one. The actual pullback under \(\mathfrak r\) is

\[
t_1\circ\mathfrak r=-t_0,\qquad
t_0\circ\mathfrak r=-t_1,\qquad
t_\infty\circ\mathfrak r
=-t_\infty(1-t_\infty^3)^{-1/3}.
\tag{6}
\]

In the same state-coordinate convention in which \(-t/(1+t)\) acts as \(e^{L_1}(-1)^{L_0}\), the third map has the finite-window state matrix

\[
\boxed{U_\infty=\exp(-L_3/3)(-1)^{L_0}.}
\tag{7}
\]

Indeed, \(t(1-t^3)^{-1/3}\) is the time-\(1/3\) flow of \(t^4\partial_t\). Positive Virasoro modes make (7) a finite sum on every retained state. This is the original ramified parameter, so its powers of three are not silently removed. The first two state matrices are \((-1)^{L_0}\), with their actual point transposition.

On the conformal states,

\[
U_\infty\mathbf1=\mathbf1,\qquad
U_\infty\omega=\omega,\qquad
\boxed{U_\infty T\omega=-T\omega+16n\mathbf1.}
\tag{8}
\]

The last term uses \(L_3T\omega=48n\mathbf1\). It is an actual vacuum contact. By contrast, the ordinary Zhu opposite map \(\theta=e^{L_1}(-1)^{L_0}\) has \(\theta T\omega=-T\omega-4\omega\). Therefore the original crossed-cover reflection is not identified with three copies of \(\theta\) without its coordinate comparison.

The comparison matrices on the three ordinary seed slots are explicitly \(e^{-L_1},e^{-L_1},e^{-L_3/3}e^{-L_1}\), after the displayed point permutation. Each physical dual is transported by the actual inverse transpose. A genuinely paired jet and dual can cancel its coordinate matrix; an unpaired ramified state cannot be replaced by such a cancellation. In particular, (7) is not declared an integral automorphism of every original seed lattice.

Pulling the full residue Ward source back by (3) with (6) gives an actual map of cover coinvariants. It fixes the vacuum tensor. Since that tensor has the nonzero value (2), the full normalized block functional obeys

\[
\boxed{\Phi_E\circ\mathscr R_E=\Phi_E.}
\tag{9}
\]

This determines its reflection scalar on the entire descended line; there is no freedom to assign separate phases to the charged middle maps. Equation (9) is a generic full-line identity with the displayed coordinate maps. It is not an integral smoothing theorem or an identification of the selected secondary period with an ordinary scalar block value.

## The explicit sheet-label inverter

The deck-label step has an actual linear map, separate from (3). In the [original BDM branch convention](ternary-cover-normalization.md#state-and-branch-marking), the \(g\)- and \(g^{-1}\)-twisted modules use the same \(\Delta_3\), with branches \(\zeta^jz^{1/3}\) and \(\zeta^{-j}z^{1/3}\). For the sheet permutation \(J:j\mapsto-j\),

\[
\boxed{Y_{g^{-1}}(v^{(j)},z)=Y_g(v^{(-j)},z).}
\tag{9a}
\]

Thus the identity on the underlying seed identifies the relabelled module \(J_*T_g(V)\) with \(T_{g^{-1}}(V)\). It is a map between the appropriately relabelled twisted-module objects, not a \(V^{\otimes3}\)-linear identification with the action held fixed. It fixes both bare vectors and the opposite cap of coefficient one. The full cover relabelling fixes sheet zero at the marked points and leaves the descended multilinear block unchanged, hence also retains (2).

Combining this label arrow with (3) implements sheet inversion and marked-point inversion separately. It needs no Galois conjugation of the VOA or of \(\beta\). The geometric automorphism alone does not invert \(\delta\); equation (9a) is the required additional arrow. This specifies the complete crossed-line marking without inventing a phase or changing the original \(3^{6n}\) normalization.

## The signed Tate period

The same-clearing-factor adjoint construction uses

\[
dH_\alpha=\alpha\omega,\qquad
z=\frac{\Theta_1H_\alpha-H_\alpha}{2},\qquad
dz=0,\quad \Theta_1z=-z,
\]

where \(\Theta_1[a,b]=-[\theta a,\theta b]\). The period is \(z^{\otimes3}\) in bidegree \((p,q)=(2,3)\), total degree one. All halves are units above three; \(\alpha\) is unchanged.

Let \(J\) reverse two tensor legs with its actual Koszul sign. For the cyclic resolution with \(\delta_p=g-1\) in even degree and \(\delta_p=N\) in odd degree, the actual inversion lift has coefficients

\[
a_p=(1,-g,-1,g)\quad\text{for }p\equiv0,1,2,3\pmod4.
\tag{10}
\]

Thus the strict reflected source operator is \(\mathscr R_p=a_pJ\Theta^{\otimes3}\). The pure inversion \(a_pJ\) fixes \(z^{\otimes3}\), since the two degree-three Koszul and degree-two Tate signs cancel. The full operator satisfies

\[
\mathscr R(z^{\otimes3})=-z^{\otimes3}.
\tag{11}
\]

The same calculation on trivial coefficients gives sign \(-1\) on \(\widehat H^2(C_3,R)\), but sign \(+1\) on \(\widehat H^{-1}(C_3,K/R)\). Those are different target degrees. The original selected evaluation must specify its actual degree and coefficient map; a sign from one of them cannot be substituted for the other.

The full same-\(\alpha\) primitive comparison and its cubic period are retained in [the adjoint witness calculation](adjoint-witness-cubic-period.md), with the strict resolution map in [the dihedral companion](dihedral-witness-period.md). Equation (11) by itself does not assert that the selected coefficient map is reflection-invariant. The original ramified coordinate comparison (7), actual point coefficients, pinned cap position, and the target coefficient line below are all part of that question.

## The original relative target and the module-swapped source

The target of the original selected period is

\[
\boxed{
\widehat H^{-1}(C_3,K/R)=(K/R)[3].
}
\tag{11a}
\]

In (10), \(a_{-1}=g\), so inversion acts on (11a) by plus. Its actual coefficient Bockstein to \(\widehat H^0(C_3,R)\) also has plus sign. Neither the generic crossed block nor the separating mixed-jet line below replaces this target.

There is an exact reflection of the original current/cap source into its module-swapped source. For

\[
d\mathsf J(A;\varphi;v)=\varphi\otimes Av-(\varphi\circ A)\otimes v,
\]

define \(v^\flat=B(v,-)\), \(\varphi^\sharp=B^{-1}\varphi\), with the original form. Then

\[
\begin{aligned}
\mathscr R_0(\varphi\otimes v)&=v^\flat\otimes\varphi^\sharp,\\
\mathscr R_1\mathsf J(A;\varphi;v)
&=-\mathsf J(A^\dagger;v^\flat;\varphi^\sharp),\\
d\mathscr R_1&=\mathscr R_0d.
\end{aligned}
\tag{11b}
\]

Every adjoint in (11b) is the complete mode adjoint with all divided \(L_1\) terms. The reflected right module is the original \(Q=S^\#\). For the actual creator

\[
h_r(X)=\sum_b\mathsf J((Xf_b)_{-1};\psi_b;\mathbf1),
\]

the reflected primitive is the explicit annihilation chain

\[
\boxed{
\mathscr R_1h_r(X)
=-\sum_b\mathsf J(((Xf_b)_{-1})^\dagger;
\mathbf1^\flat;\psi_b^\sharp).
}
\tag{11c}
\]

Its boundary is the actual dual-side coevaluation of \(X^\dagger\) minus \(\operatorname{Tr}(X)\) times the original vacuum. It is not replaced by an \(S\)-vacuum creator with a dual state used as an outgoing current.

Both orientations have a concrete common coefficient carrier. In a retained finite grade window put

\[
M_+=(S\otimes Q)+(Q\otimes S),\quad
I=(S\otimes Q)\cap(Q\otimes S),\quad D=Q/S,
\tag{11d}
\]

inside the original generic tensor space. These modules use the original primal current action and its opposite adjoint. The two original relative evaluators are restrictions of the same generic two-leg evaluation modulo the primal coefficient image; the observers and their geometric components are swapped along with the tensor.

There is an exact original-lattice identification

\[
\boxed{I/(S\otimes S)\simeq\operatorname{Tor}_1^R(D,D).}
\tag{11e}
\]

To see both the module and its reflection sign, use the actual free resolution \([S\to Q]\) of \(D\). A degree-one tensor cycle is \((x,-x)\), with \(x\in I\); the degree-two boundaries identify \(x\) modulo \(S\otimes S\). The derived tensor swap sends it to \((-\operatorname{flip}x,\operatorname{flip}x)\). Thus the physical ambient flip is **minus the derived Tor swap** under (11e). An odd Tor label does not make the physical relative cap odd. This realizes the positive target orientation in the original lattice carrier, rather than imposing a scalar sign convention.

For a skew mark \(C^\dagger=-C\), the two boundaries of \(h_r(C)\) and \(\mathscr R_1h_r(C)\) are opposite and their traces vanish. Their sum is therefore a specific closed cap-relocation cycle in the current source with coefficient \(M_+\). It is not automatically a boundary. Its physical Tor overlap (11e), all original node relations, and the period of that actual cycle remain in a comparison with the original creator source.

There is also a local canonical unit intertwiner \(\mathcal I(q,z)a=e^{zT}Y_Q(a,-z)q\), using the original primal module action and divided translation; in particular \(\mathcal I(q,z)\mathbf1=e^{zT}q\). It does not turn \(Q\) into a VOA or make its states outgoing primal currents. Using that colored insertion to return (11c) to the fixed-mark current source requires its actual unit-propagation comparison, including the same relative coefficient and Tor data.

## Actual reflected polar coefficient

In the original Tate coordinate \(x=1+z\), inversion is \(\iota(z)=-z/(1+z)\). Its state matrix at the identity is precisely \(\theta\). The [complete raw pullback](reflected-polar-coefficient.md#exact-ordered-two-current-map) has

\[
\begin{aligned}
\mathfrak r_z(u)&=u,&
\mathfrak r_z(\omega)&=-x^2\omega,\\
\mathfrak r_z(Tu)&=-x^2Tu-2xu,&
\mathfrak r_z(T\omega)&=x^4T\omega+4x^3\omega.
\end{aligned}
\tag{11f}
\]

For the raw ordered cell, including its complete original endpoint tuple \(\mathcal L\),

\[
\boxed{
\mathscr R_2[f;a,b;\mathcal L]
=-[f(\iota(z_2),\iota(z_1));
\mathfrak r_{z_1}(b),\mathfrak r_{z_2}(a);\mathcal L^\iota].
}
\tag{11g}
\]

The minus is the ordered-point reversal, not an average. Each original functional is transported by inverse transpose. The old additive infinity moves to the opposite node branch, with its explicit \(e^{-L_1}\) state frame and \(e^{L_1}\) functional precomposition. Consequently every higher dual grade that met the original finite window remains.

For \(Q=(x-1)^2\Delta_3X\), the actual stress relocation changes by

\[
(Q_1-Q_2)\omega\otimes\omega
\longmapsto
(x_2^2Q_1-x_1^2Q_2)\omega\otimes\omega.
\tag{11h}
\]

With the same transported physical cap, write \(\mathcal S_Q=\rho(2Q'Z_\omega+2nQ'''Z_{\mathbf1})\). Its exact reflected coefficient/current map is

\[
\boxed{\mathscr R\mathcal S_Q=x^2\mathcal S_Q-4\rho xQZ_\omega.}
\tag{11i}
\]

The completed reflected endpoint is its opposite boundary partner. Thus (11i) computes a source comparison; it does not assert that this isolated current has a nonzero relative class. In particular, it is not legitimate to replace \(\mathscr R\mathcal S_Q\) by \(-\mathcal S_Q\), or by \(\mathcal S_Q\), before supplying that endpoint comparison.

Both cubic-torsion caps are exchanged with their full local state matrices. Their differential minus and reversed first jet give the actual transported \(\theta\)-cap, with the original \(1/27\) unchanged. The six-pole identity functional is transported at the same time. The Čech edge satisfies \(\mathscr R(\tau_i-1)=-\tau_{3-i}^{-1}(\tau_{3-i}-1)\mathscr R\). The finite node row reflects to minus its original full adjoint after \((s,d)\mapsto(s+d,-d)\), retaining nonnegative absolute sewing weights. None of these operations changes the creator vacuum coefficient \(D^3\), its cyclic value \(D\), or the original cylinder shift.

## The same-clearing-factor endpoint in the original target

For the actual opposite-paired complete coevaluation mark of the circle cycle, let \(C^\dagger=-C\). The exact endpoint coefficient is

\[
\rho_z=-\frac{\operatorname{Tr}(C\,o(\omega*u))}{2(12n+1)}.
\tag{11j}
\]

The star-current zero mode is itself skew-adjoint. Indeed \(\theta(\omega*u)=-(\omega*u)+(Tu+u)\), and the last two states have zero total zero mode. Therefore \(\operatorname{Tr}(C\,o(\omega*u))\) is reflection-even under simultaneous actual adjunction, not odd. Substituting (11j) into the explicit extra term of (11i) gives

\[
\boxed{
\frac{2xQ}{12n+1}\,
Z_\omega\operatorname{Tr}(C\,o(\omega*u)).
}
\tag{11k}
\]

This retains the original coefficient placement; a common coherent label sum can cancel its trace, but label-dependent point coefficients are not made common.

The [physical endpoint map](marked-coefficient-current-comparison.md#a-finite-endpoint-action-that-leaves-the-zero-submodule) also has a direct bounded comparison with the original relative scalar. On the unresolved branch \(3\nmid nD\), both \(n\) and \(D\) are local units. The original complete trace state gives \(e=\tau_n/D\in Q\), without refining the seed or changing any witness label. Put \(q\in Q_1\), \(x\in S_1\), \(\rho=B(q,x)\), and

\[
\mathcal L(q,x)=q_{-1}x-\tfrac12T(q_0x).
\]

Its actual two-term source map \([S_1\otimes S_1\to Q_1\otimes S_1]\to[S_2\to Q_2]\) has conformal projection

\[
j_1(s)=\frac{B(\omega,s)}{12n}
=\frac{\operatorname{Tr}_{S_n}o(s)}{nD},\qquad
j_0(q')=\frac{B(\omega,q')}{n},\qquad
j_0\mathcal L=-\frac\rho n.
\tag{11l}
\]

Both maps are integral on their displayed original modules. This is a map to the actual complex \([R\xrightarrow{12}R]\), not a generic scalar rescaling. It represents \(-\rho[e]/n\), where \(e=\omega/12\). Its original critical relative value and three-Bockstein value are respectively

\[
\boxed{-\frac{\rho D}{12},\qquad-\frac{\rho D}{4}\pmod{3R}.}
\tag{11m}
\]

The same state has original \(r\)-plumbing value \(-f_L\rho/(2\beta)\). Thus the endpoint is tied to the original positive-orientation target (11a), as well as to its CM observation. The raw finite two-term endpoint embeds into the full relative current cone; (11l) is not declared a projection of the entire current module. Its outgoing-current boundaries, the coefficient Tor, and a further physical-dual insertion remain. The fixed \(\alpha^3\) and every \(1/27\) coefficient remain outside this bounded map exactly where the actual source placed them.

This map extends to the actual physical overlap in (11d), rather than only to one tensor orientation. Current skew symmetry gives the exact equality

\[
\boxed{
\mathcal L(q,x)=\tfrac12(q_{-1}x+x_{-1}q).
}
\tag{11n}
\]

Consequently \(\mathcal L\) defines a symmetric map

\[
M_{1,+}=(S_1\otimes Q_1)+(Q_1\otimes S_1)\longrightarrow Q_2,
\qquad S_1\otimes S_1\longrightarrow S_2.
\]

The resulting finite selected map on
\(I_1/(S_1\otimes S_1)\simeq\operatorname{Tor}_1^R(Q_1/S_1,Q_1/S_1)\)
is explicitly

\[
\boxed{
[w]\longmapsto-\frac{D}{12}\,B_{\mathrm{cap}}(w)\pmod R,
\qquad
\partial_3[w]=-\frac D4\,B_{\mathrm{cap}}(w)\pmod{3R}.
}
\tag{11o}
\]

The physical ambient flip acts by plus on this map. The derived Tor swap and the connecting orientation in (11e) supply the compensating two signs. This is an evaluated physical Tor class, so discarding it on the basis of its degree changes the selected scalar.

There is a concrete normalization test on the unresolved branch when \(S_1\ne0\). Diagonalize the original nondegenerate symmetric current Gram matrix over the DVR; two is a unit, so an orthogonal basis exists. For a basis vector \(e\) with \(d=B(e,e)\ne0\), its original dual \(e/d\) belongs to \(Q_1\), and

\[
w=e\otimes\frac e d=\frac e d\otimes e\in I_1,
\qquad B_{\mathrm{cap}}(w)=1.
\tag{11p}
\]

Thus (11o) sends this actual overlap class to \(-D/4\) in \(R/3R\). It is the original unresolved unit mark on the active branch. This does not choose a perfect replacement for the pairing, or assert that the fixed selected period equals this test class. In fact, integrality of \(j_1\mathcal L\) on primal tensors already forces the corresponding primal Gram values to be divisible by three on this branch, so the class in (11p) is not deleted by the primal submodule. If \(S_1=0\), this current channel is absent and no conclusion about the higher channels is drawn.

The actual circle-cycle source has a sharper distinction than this ambient test. The bare marked coevaluation of \(C^\dagger=-C\) is physically antisymmetric and is killed by the symmetric cap. The coefficient-induced star-current insertion is instead \(CS_u\), where \(S_u=o(\omega*u)\) and \(S_u^\dagger=-S_u\). Its physical symmetric part is

\[
\boxed{\frac12(CS_u+S_uC),\qquad
\operatorname{Tr}\frac12(CS_u+S_uC)=\operatorname{Tr}(CS_u).}
\tag{11q}
\]

This is the original finite mode-word interface in (11j), not an arbitrary replacement of the mark. Its bounded endpoint has the original three-Bockstein value

\[
\boxed{\frac{D}{8(12n+1)}\operatorname{Tr}(CS_u)\pmod{3R}.}
\tag{11r}
\]

The original point coefficient, its reflected difference, and every \(1/27\) cap are still composed in their actual places. Formula (11r) does not evaluate their full sum or claim that this trace is nonzero. It identifies the actual reflection-even marked component that survives the bare skew-coevaluation zero.

## Reflection of the actual separating coefficient line

The [finite separating family](lifted-genus-two-overlap.md), with its physical scalar normalization from [the mixed functional](separating-mixed-functional.md), has an exact reflection after adjoining \(i\). It maps the chart \((\beta,t,s)\) to \((-\beta,-t,s)\) by

\[
x_{\mathrm{old}}=-x_{\mathrm{new}},\qquad
y_{\mathrm{old}}=i\,y_{\mathrm{new}}.
\tag{12}
\]

The two Hodge basis factors are \(i\) and \(-i\), so their determinant and the fixed Hodge frame are unchanged. With the actual chosen even roots in the normalized base parameters,

\[
\xi\longmapsto-\xi,\qquad z\longmapsto z,
\qquad \beta\longmapsto-\beta,
\qquad \zeta\longmapsto\zeta^{-1}.
\tag{13}
\]

The map conjugates the old affine generator to the inverse new generator. This differs from the marked-point translation in (4); identifying the two requires the actual global source comparison.

For the selected normal-jet functional \(\lambda=[\xi z^2]\), the exact transformation is

\[
\boxed{\lambda(\mathscr R F)=-\sigma(\lambda(F)),}
\tag{14}
\]

when (12) is implemented semilinearly with coefficient map \(\sigma\). In a linear comparison between the two geometric charts, the same minus is the transition of the coefficient line dual to \(\xi z^2\). It is not an optional sign on the VOA trace.

The original scalar coefficient is

\[
j=-\frac{4n(1-24n)a^2}{\beta}.
\tag{15}
\]

Coefficient conjugation sends \(j\) to \(-j\), while (13) sends its monomial \(\xi z^2\) to its negative. Therefore the complete scalar term \(j\xi z^2\) is invariant. This is an exact example in the actual normalized target: parity of the bare \(1/\beta\) coefficient does not imply its vanishing.

If coefficient conjugation also changes the arithmetic VOA, its natural map is to the conjugate VOA source. No real structure or an isomorphism of that source with the original VOA is assumed. The linear chart-to-chart comparison above does not need such an identification.

## Remaining reflected coefficient map

The descended crossed line has an explicit normalized linear sheet-label inverter and an explicit geometric point reflection. The signed Tate source has the odd period (11), while the original relative target and its Bockstein have positive inversion sign. There is no missing arbitrary crossed-line phase to choose.

The actual selected map still has two computed comparisons before it can be treated as a self-reflection. First, (11b)–(11e) carry its creator to an annihilation primitive in the module-swapped source, with a closed cap-relocation cycle and the original physical Tor overlap. Its exact selected map (11o) can carry the original unit mark, as witnessed by (11p). Second, (11g)–(11k) carry its original point coefficient to a genuinely different stress coefficient, with the exact opposite endpoint and both torsion caps. The surviving same-witness star-current coefficient is reflection-even, and its bounded physical endpoint maps to the original scalar (11m). These are actual source and target formulas; neither contribution is assigned zero independently.

Consequently the remaining implication is specific: the full selected cap-relocation period and the displayed coefficient/current/endpoint difference must cancel in the original positive-orientation relative target, with their Hasse, Čech, node and Tor maps supplied. Only then would the odd algebraic period give an actual vanishing there. The finite separating coefficient action (14) is a different, explicitly tracked target and is not substituted for that requirement.

The original absolute cylinder/vacuum values, \(\alpha^3\), every separated \(1/27\), the ramified coordinate matrix (7), and all retained current/node corrections remain. No full reflection invariance of the selected period, no cancellation of its original clearing scalar, and no universal Lin–Pei divisibility are proved in this bounded comparison.
