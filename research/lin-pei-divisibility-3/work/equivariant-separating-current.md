# The equivariant separating current obstruction

There is an exact trace-level lifting problem on the actual finite separating deformation. It retains the full current complex, the coefficient and current-kernel corrections, the \(C_3\) action, and the original Hodge normalization. It is weaker than a strong identity or a factorization isomorphism on all module channels.

A concrete Frobenius-duality criterion identifies the required trace annihilator. The invariant vacuum lies in its kernel, and its selected value is \(na_n^2\). A complete boundary Ward representative of the associated group cocycle is also available. No physical trace identity annihilating that kernel is proved here.

These are twelfth-batch author derivations awaiting independent review. The [equivariant Artin lifting companion](equivariant-artin-lifting.md) supplies the full derived obstruction calculation. The earlier current and conormal constructions are accepted inputs, not re-audited.

## The actual family and its fixed vacuum

Work first over an algebraically closed field \(k\) of characteristic three. The finite geometric base is
\[
A=k[\alpha,z]/(\alpha^3,z^3),\qquad
B=A/(z)=k[\alpha]/(\alpha^3),
\]
with
\[
g(\alpha)=\alpha+z^2,\qquad g(z)=z,\qquad g^3=1.
\tag{1}
\]
Its curve is the actual separating family
\[
y^2=(x^3-x)(1+t s^2x-s^4x^2),
\qquad
\alpha=\frac{t}{\sqrt{1+t^2}},
\quad
z=\frac{s}{(1+t^2)^{1/4}}.
\tag{2}
\]
The fixed Hodge frame is
\[
\rho=(1+t^2)^{9n}\lambda^{12n}.
\tag{3}
\]
It is \(g\)-invariant; coefficients still have the semilinear action (1).

Use [the actual four-mark current construction](separating-current-jet.md): the three sections \(x=0,1,-1\) on the first component, and the section on the second chart with
\[
X=s^2x=r_+(t),\qquad v=sy/x=0,
\]
where \(r_+(t)\) is the root of \(1+tX-X^2\) near \(1\). The first three marks are permuted by \(C_3\); the fourth is fixed. Their complement is affine, with positive marking degree on both components of the special fiber. The node is the original plumbing node, not a pair of independent smooth branches.

Let \(\mathcal V=B_M\) be the actual coordinate-stable cofinite residual VOA, and let \(\mathfrak l_A\) be its own full Hasse current algebra on this four-mark curve. Put
\[
U_A=U_A(\mathfrak l_A),\qquad
\mathcal M_A=(\mathcal V^{\otimes4})\otimes_k A,
\qquad
\mathsf C_A=A\otimes_{U_A}^{\mathbf L}\mathcal M_A.
\tag{4}
\]
The action includes all module channels and all Hasse relations. A valid free or semi-free resolution is used; no current-envelope flatness is assumed.

Coordinate transport and permutation of the four factors give a strict semilinear \(C_3\)-action. In particular,
\[
v=[1\otimes1\otimes1\otimes1]
\tag{5}
\]
is an invariant vacuum cycle. This is the vacuum of the actual four-mark current source over the Artin family. It is not an assumed flat generator of that source.

At \(z=0\), inserting vacua at both normalization-node branches gives an actual vacuum-channel map to the product of the original elliptic current quotients. Regular nodal currents act on the node vacua by their zero modes, and the vacuum residues cancel. Composing with the already constructed elliptic evaluators gives
\[
\epsilon_B:\mathsf C_{\partial}\longrightarrow B\rho,
\qquad
\epsilon_B(v)=F_0=a_n^2(1+n\alpha^2).
\tag{6}
\]
This constructs one boundary functional without identifying every residual factorization channel with the vacuum channel.

There is an actual comparison
\[
\gamma:\mathsf C_A\otimes_A^{\mathbf L}B
\longrightarrow\mathsf C_{\partial}.
\tag{7}
\]
It is not asserted to be a quasi-isomorphism. The boundary input to the lifting problem is the composite \(\epsilon_B\gamma\).

No scalar evaluator on the Artin smoothing, and no integral comparison with the canonical physical genus-two Hodge section, has yet been supplied. Those are the missing conclusions, not assumptions in (4)–(7).

## The exact evaluator obstruction sequence

Let \(G=C_3\), and interpret equivariant derived Hom over the semilinear skew group algebra \(A\rtimes G\). Set \(I=(z)\). The exact target sequence
\[
0\longrightarrow I\rho\longrightarrow A\rho
\longrightarrow B\rho\longrightarrow0
\tag{8}
\]
gives the exact lifting sequence
\[
\begin{aligned}
\operatorname{Hom}_{D(A\rtimes G)}(\mathsf C_A,A\rho)
&\longrightarrow
\operatorname{Hom}_{D(A\rtimes G)}(\mathsf C_A,B\rho)\\
&\xrightarrow{\ \mathrm{ob}\ }
\operatorname{Ext}^1_{A\rtimes G}(\mathsf C_A,I\rho).
\end{aligned}
\tag{9}
\]
The obstruction is evaluated on the actual map \(\epsilon_B\gamma\). Its vanishing is equivalent to an equivariant Ward-functional lift. It does not demand an identity operator or a source-level factorization isomorphism.

For an explicit calculation, take an equivariant model \(P_\bullet\) of the actual source, degreewise projective over the coefficient base, while retaining the group-cochain resolution. Lift the boundary functional as a plain degree-zero map \(\widetilde\epsilon\). Its two failures are
\[
w=\widetilde\epsilon\,d,
\qquad
c_g=g\cdot\widetilde\epsilon-\widetilde\epsilon.
\tag{10}
\]
They take values in \(I\rho\). The actual obstruction is the total cocycle
\[
[w,c]\in
H^1\operatorname{Tot}
C^\bullet\!\left(G,
R\operatorname{Hom}_A(\mathsf C_A,I\rho)\right).
\tag{11}
\]
The companion proves the compatibility equations and signs. In a cyclic resolution, with \(N=1+g+g^2\),
\[
d_{\rm H}w=0,\qquad
(g-1)w=d_{\rm H}c,\qquad Nc=0.
\tag{12}
\]
Changing the lift by a genuine correction \(b\) changes the pair by
\[
(w,c)\longmapsto(w+d_{\rm H}b,\ c+(g-1)b).
\tag{13}
\]
No averaging by three occurs.

One may instead use the two square-zero stages
\[
B\longleftarrow A/(z^2)\longleftarrow A.
\tag{14}
\]
The companion gives the small-extension obstruction and lift torsor at each stage. This retains both Ward and group-cochain corrections; it does not infer a lift from scalar equivariance alone.

## The fixed-vacuum projection

The invariant vacuum (5) induces a map from the full obstruction to the scalar group-cochain obstruction. The ideal \(I\) has trivial \(G\)-action: substituting \(\alpha+z^2\) into a term divisible by \(z\) changes it only by a multiple of \(z^3\).

Every scalar lift of (6) has the form
\[
\widetilde F
=F_0(\alpha)+zF_1(\alpha)+z^2F_2(\alpha).
\]
Consequently
\[
\boxed{\quad
(g-1)\widetilde F
=2na_n^2\alpha z^2.
\quad}
\tag{15}
\]
Normal-parameter corrections cannot change this value. Thus
\[
\boxed{\quad
\operatorname{ev}_v\mathrm{ob}(\epsilon_B\gamma)
=2na_n^2\alpha z^2
\in H^1(G,I)=I.
\quad}
\tag{16}
\]
This projection applies to the actual invariant vacuum of (4). Higher current or coefficient corrections cannot change it while keeping that vacuum and the boundary evaluator fixed.

Vanishing of (16) is necessary. It is not sufficient for the full class (11) to vanish: its remaining Ward and current-kernel components must also be lifted.

## A weaker trace criterion from Frobenius duality

There is a concrete module-level criterion for the same lifting problem. Let
\[
M=H_0(\mathsf C_A).
\]
The ordinary raw-current base-change comparison identifies
\[
M/zM=H_0(\mathsf C_{\partial})
\tag{17}
\]
for the degree-zero row space used by (6). No equality of higher current homology is inferred.

The coefficient algebras \(A\) and \(B\) have perfect scalar pairings
\[
\ell_A=[\alpha^2z^2],\qquad
\ell_B=[\alpha^2].
\tag{18}
\]
Indeed the monomial bases pair by complementary exponents. Both coefficient functionals are \(G\)-invariant for (1).

For any actual \(A\)-module \(M\), these pairings give
\[
\operatorname{Hom}_A(M,A)
\cong\operatorname{Hom}_k(M,k),
\]
and similarly over \(B\). Taking \(G\)-invariants is dual to taking ordinary group coinvariants; no exactness of the invariant functor is assumed.

Reduction of an \(A\)-linear functional is dual to the map
\[
\iota:M/zM\longrightarrow M,\qquad
\bar m\longmapsto z^2m.
\tag{19}
\]
It is well defined because \(z^3=0\). In fact,
\[
\ell_B(\bar\phi(\bar m))
=\ell_A(\phi(z^2m)).
\]
Therefore an equivariant boundary functional extends precisely when
\[
\boxed{\quad
\vartheta_B=\ell_B\epsilon_B
\text{ annihilates }
\ker\!\left(
(M/zM)_G\xrightarrow{\ \iota_G\ }M_G
\right).
\quad}
\tag{20}
\]
This requires trace annihilation of a specified kernel. It does not require \(\iota_G\) to be injective, and is therefore strictly weaker than a strong identity condition.

Necessity follows by precomposition with \(\iota_G\). Conversely, if the boundary scalar functional kills that kernel, it is a well-defined functional on \(\operatorname{im}\iota_G\). Extend it linearly to \(M_G\), then use the two perfect pairings in (18) to recover an equivariant \(A\)-linear functional \(M\to A\). The recovered boundary map equals the entire \(B\)-linear map \(\epsilon_B\), since the Frobenius identification over \(B\) is an isomorphism, not merely one coefficient observation. This proves the stated equivalence without averaging or module projectivity.

The criterion uses the full actual module \(M\), not a finite vacuum-action window. It needs no freeness assumption on \(M\). Once a finite full-current presentation is chosen, it is a finite linear lifting test.

The invariant vacuum provides a specific kernel element:
\[
z^2v=(g-1)(\alpha v).
\tag{21}
\]
Thus \([v]\) belongs to the kernel in (20), while
\[
\boxed{\quad
\vartheta_B([v])=[\alpha^2]F_0=na_n^2.
\quad}
\tag{22}
\]
The boundary vacuum cannot simply be killed as a state: on the branch \(a_n\ne0\), the original \(B\)-valued evaluator sends it to the unit \(F_0\). Only the scalar Frobenius trace in (20) is required to annihilate its kernel class.

## The coefficient and group corrections in that kernel

The underlying map (19) already has a coefficient-derived kernel:
\[
\ker\iota
=\operatorname{Ann}_M(z^2)/zM
=\operatorname{Tor}_2^A(B,M).
\tag{23}
\]
The last equality follows from the exact two-periodic \(A\)-free resolution of \(B\), whose maps alternate multiplication by \(z\) and \(z^2\).

There is also a group-cohomology correction. Put \(H=z^2M\) and \(K=\ker\iota\). The two actual sequences
\[
0\to K\to M/zM\to H\to0,
\qquad
0\to H\to M\to M/H\to0
\tag{24}
\]
give, after taking group coinvariants,
\[
H_1(G,H)\longrightarrow K_G
\longrightarrow(M/zM)_G\longrightarrow H_G\longrightarrow0,
\]
\[
H_1(G,M/H)\longrightarrow H_G
\longrightarrow M_G\longrightarrow(M/H)_G\longrightarrow0.
\tag{25}
\]
These retain the exact sources of \(\ker\iota_G\). The kernel is not replaced by a flatness assertion or by coefficient Tor alone.

The current-envelope comparison adds its own correction. For an actual surjection \(U'\to U\) with ideal \(J\), use
\[
\mathcal E_{U',U}
=\operatorname{Fib}(U\otimes_{U'}^{\mathbf L}U\to U).
\]
Its first relation layers are
\[
H^{-1}=J/J^2,\qquad
H^{-2}=\ker(J\otimes_{U'}J\to J),
\tag{26}
\]
with every higher Tor retained. If the insertion map has kernel \(N\), the combined coefficient/current comparison has the exact triangle
\[
\mathsf C_{U'}(N)\longrightarrow
\operatorname{Fib}(\text{full comparison})
\longrightarrow
A\otimes_U^{\mathbf L}\mathcal E_{U',U}
 \otimes_U^{\mathbf L}Q
\longrightarrow[1].
\tag{27}
\]
The companion constructs this equivariantly from valid resolutions. It includes the conormal lift-actions and scalar-current relations from the previous batch. Neither (23), (25), nor (26) is discarded when forming (11).

## An actual boundary transport and its mismatch

The actual elliptic Ward connection supplies an external-product transport
\[
T=1+z^2\nabla_\alpha
\tag{28}
\]
on the boundary current complex extended to \(A\). Since \(\partial_\alpha(\alpha^3)=0\) in characteristic three, the connection is defined on the entire finite boundary base. Equation (28) is semilinear for (1), and \(T^3=1\). Incorporating the actual supersingular automorphism \(G_0\) on the fixed elliptic factor gives \(G_{\rm ext}=G_0T\).

This is a trace-compatible action on the external boundary source. It is not identified with the \(C_3\)-action on the actual four-mark Artin current source. Its vacuum instead moves by
\[
\Psi=z^2\nabla_\alpha v_{\rm ext}.
\tag{29}
\]
The original evaluator gives
\[
\epsilon_{\rm ext}(\Psi)
=z^2\partial_\alpha F_0
=2na_n^2\alpha z^2.
\tag{30}
\]
Thus a trace-preserving comparison that sends the actual invariant vacuum (5) to this boundary lift must address the named source class \(\Psi\).

The complete source correction is supplied in [the separating divided-center calculation](separating-divided-center.md#a-full-finite-boundary-kernel-comparison). Write \(a=a_n\), and work on the branch where \(a\) is a unit. For \(A_{\rm Vir}=L_{-2}^2 1\),
\[
(1-\alpha^2)\omega+\alpha A_{\rm Vir}
=a^{-1}\bigl((1-(n+1)\alpha^2)K-\alpha\nabla K\bigr).
\tag{31}
\]
This is an actual finite-base state identity. It yields the external-product relation
\[
\boxed{\quad
\Psi-\alpha z^2\mathcal O_{\rm vac}
=-\frac{z^2}{a}
\left[1\otimes\bigl((1-(n+1)\alpha^2)K-\alpha\nabla K\bigr)\right].
\quad}
\tag{32}
\]
The right side is an actual original evaluator-kernel column. It is not declared to be a Ward boundary. The full \(\alpha^2\) term, lower-state compensation, and both node legs are retained.

A sufficient trace-level comparison would place this particular \(\Psi\) in the sum of actual outgoing boundaries, normal-parameter lift corrections, and the actual evaluator kernel. It need not supply an identity on every state. Evaluating the permitted normal corrections gives zero because \(G\) acts trivially on \(I\). Hence this sufficient relation would force (30) to vanish. No such relation is constructed here.

## The literal holomorphic witness in the obstruction

Let \(\alpha_{\rm hol}\) denote the original nonzero clearing scalar, distinguished from the geometric coordinate \(\alpha\). Retain the fixed actual holomorphic witness and its full elliptic current transport:
\[
dH_{\alpha_{\rm hol}}=\alpha_{\rm hol}\omega,\qquad
d\Gamma_{\alpha_{\rm hol}}
=\alpha_{\rm hol}\omega+\mathcal R_{\alpha_{\rm hol}}.
\tag{33}
\]
The full current and endpoint correction remains attached to this named chain.

Lift its finite raw current data to the Artin family and include its complete \(C_3\)-orbit. This gives an actual finite witness subcomplex of the full presentation. Its deformed correction is defined by the actual differential, not by dropping unwanted terms:
\[
d\widetilde\Gamma_{\alpha_{\rm hol}}
=\alpha_{\rm hol}\omega+\mathcal R_{\alpha_{\rm hol},A}.
\tag{34}
\]
The Ward component of the obstruction evaluates on this chain as
\[
\boxed{\quad
w(\widetilde\Gamma_{\alpha_{\rm hol}})
=\alpha_{\rm hol}\widetilde\epsilon(\omega)
+\widetilde\epsilon(\mathcal R_{\alpha_{\rm hol},A}).
\quad}
\tag{35}
\]
Its equivariance compatibility is the actual equation
\[
c_g(d\widetilde\Gamma_{\alpha_{\rm hol}})
=g\,w(g^{-1}\widetilde\Gamma_{\alpha_{\rm hol}})
-w(\widetilde\Gamma_{\alpha_{\rm hol}}).
\tag{36}
\]
Thus the holomorphic state relation enters the obstruction pair, with its original coefficients and all module channels.

If \(\alpha_{\rm hol}\) is a nonunit, no unit-normalized relation is obtained by cancelling it in (35). If it reduces to zero, its original coefficient Bockstein must be retained in (27). Finite observations of vacuum operators and source-level zero matrix actions do not replace (33)–(36).

There is now a concrete separating-current row to combine with that witness. In the notation of [the global stress construction](separating-current-jet.md#a-new-global-stress-row), let
\[
q^2-tq-1=0,\qquad q\equiv1,\qquad
r=t-q,\qquad d=1-tq.
\]
The marked second root is \(q\); the unmarked root is \(r\), with \(qr=-1\). The actual vertical field
\[
V_{\rm sep}=\frac{s^2x-r}{y}
\left(2y\partial_x+F'(x)\partial_y\right)
\]
is regular away from the four marks, including at the real node. Its current acting on the invariant vacuum gives
\[
\mathcal R_{\rm sep}
=r(\omega_0+\omega_1+\omega_{-1})
+s^2(rt-1)(\omega_1-\omega_{-1})
-\frac{s^2d^2}{q}\omega_+
=dE_{\rm sep}.
\tag{36a}
\]
The labelled degree-one chain \(E_{\rm sep}\) is the actual outgoing-current action on the four vacua. This row maps into the full current presentation; it is not a substitute for that presentation.

Write the four displayed coefficients as \(a_j\), and choose the actual lifted holomorphic witness at each mark,
\[
d\widetilde\Gamma_{\alpha_{\rm hol},j}
=\alpha_{\rm hol}\omega_j+\mathcal R_{\alpha_{\rm hol},j}.
\]
The named finite chain
\[
\boxed{\quad
\mathcal T_{\alpha_{\rm hol}}
=\sum_j a_j\widetilde\Gamma_{\alpha_{\rm hol},j}
-\alpha_{\rm hol}E_{\rm sep}
\quad}
\tag{36b}
\]
has the exact differential
\[
\boxed{\quad
d\mathcal T_{\alpha_{\rm hol}}
=\sum_j a_j\mathcal R_{\alpha_{\rm hol},j}.
\quad}
\tag{36c}
\]
This is an actual interaction between the separating deformation and the original holomorphic state witness. Its \(C_3\)-orbit may be included without averaging. Equations (10)–(13) apply to this very chain, so the retained correction is visible in the Ward and equivariance obstruction together.

Neither \(s^2\) nor \(\alpha_{\rm hol}\) is cancelled in (36a)–(36c). The first-component orbit sum is not set to zero away from the boundary merely because it vanishes after boundary specialization. No identity annihilating the kernel class \([v]\) follows from these rows as presently constructed.

## A physical Tor representative of the same obstruction

The [aggregate interlayer calculation](aggregate-interlayer-evaluator.md#the-coefficient-tor-class-that-ordinary-reduction-loses) gives an actual physical source for (16), independent of a scalar projective model. Return to the original DVR above three and keep its physical dual inclusion
\[
0\longrightarrow S\longrightarrow Q
\longrightarrow\mathfrak D\longrightarrow0.
\]
Its coefficient boundary is
\[
\operatorname{Tor}_1^R(\mathfrak D,R/3R)
=\mathfrak D[3]\longrightarrow S/3S,
\qquad [x]\longmapsto3x\pmod{3S}.
\tag{36d}
\]
In particular,
\[
\eta_\omega=[\omega/3]=[4e]
\longmapsto\bar\omega.
\]
The original finite Gram complex retains this class in degree minus one after derived reduction. Ordinary reduction into \(Q/3Q\) instead makes the primal lift \(\omega\) disappear.

Both selected classes already lie in the accepted full-coordinate module triangle
\[
0\longrightarrow S\longrightarrow L_e
\longrightarrow E_e\longrightarrow0:
\qquad
\eta_\omega=[4e],\qquad
\eta_A=[4L_{-2}e].
\]
The coefficient map \(\operatorname{Tor}_1^R(E_e,R/3R)\to S/3S\) has the same displayed values, and \(E_e[3]\) injects into \(\mathfrak D[3]\). Thus the selected contact has full-coordinate current transport without assuming that all of the physical dual \(Q\) has the same positive-coordinate action.

The actual elliptic Ward transport gives
\[
\delta_t\eta_\omega=-\eta_A,\qquad
\eta_A=[A_{\rm Vir}/3].
\tag{36e}
\]
The negative separating modulus bridge therefore yields the positive mixed insertion \(1\otimes\eta_A\). Its coefficient boundary is the primal column \(1\otimes\bar A_{\rm Vir}\).

The normalization of its relative evaluator is the numerator map
\[
\operatorname{num}_3:(3^{-1}R)/R\longrightarrow R/3R,
\qquad [u/3]\longmapsto u\pmod{3R}.
\tag{36f}
\]
This is not multiplication by three inside \(K/R\), which would kill the class. With the two original elliptic evaluators, the actual composed map is
\[
\boxed{\quad
\alpha z^2\,
\operatorname{num}_3
\left(\epsilon_1(1)\epsilon_{2,\rm rel}(\eta_A)\right)
=2na_n^2\alpha z^2.
\quad}
\tag{36g}
\]
Equations (36d)–(36g) realize the geometric obstruction through the original Gram cone, its coefficient boundary, actual Ward transport, and the original relative trace. The conormal and current-derived corrections in (26)–(27) remain when applying the current functor. No injection of coefficient Tor into current homology is asserted.

The coefficient calculation is over \(R/3R\), including ramification; the final displayed wild group cocycle is on the residue-field chart. These precisions are not identified. A literal holomorphic witness can affect this class only through an actual mixed lift retaining the full geometric correction. Its nonunit clearing scalar cannot be cancelled. No such mixed boundary annihilating (36g) is currently supplied.

## The mixed-characteristic scalar saturation

The [mixed separating construction](separating-mixed-functional.md) also supplies a finite free mixed-characteristic chart, with its original generic sewing normalization fixed. Let \(R\) contain \(\zeta=\zeta_3\), and put \(\beta=2\zeta+1\), so \(\beta^2=-3\). The stable rank-eight base is
\[
A_R=R[\xi,z]/(\xi^3,z^3,\xi^2z^2),
\qquad
g\xi=\xi+2\zeta z^2,\qquad gz=\zeta z.
\tag{37}
\]
Its boundary is \(B_R=R[\xi]/\xi^3\). The original Hodge-normalized boundary two-jet is
\[
F_0=a_n^2\bigl(1-4n\beta\xi+n(1-24n)\xi^2\bigr).
\tag{38}
\]
These equations retain the actual Hodge normalization from the geometric construction.

The generator orientation is also retained. This mixed generator reduces to \(x\mapsto x-1\), and \(g\xi=\xi+2\zeta z^2\) reduces to \(\xi\mapsto\xi-z^2\). It is the inverse of the generator in (1), not a renormalization of that action. Accordingly its selected connecting coefficient \(4\zeta n(1-24n)a_n^2\) reduces to \(na_n^2\), while (16) uses \(2na_n^2\). These are the actual inverse-generator cocycles.

On the \(z^2\) coefficient module, \(g\) acts by \(\zeta^2\). The exact scalar connecting class is represented by
\[
2\zeta z^2 F_0'(\xi)
\quad\text{modulo }(\zeta^2-1),
\tag{39}
\]
and a torsion-free invariant extension would require
\[
F_2=-\frac2\beta F_0'.
\]
Its selected coefficient is
\[
[\xi z^2]F
=-\frac{4n(1-24n)a_n^2}{\beta}.
\tag{40}
\]
No division in a source relation is made here.

The rank-eight algebra is not substituted into the perfect scalar pairing (18); its socle has two generators. The Frobenius criterion above belongs to the rank-nine characteristic-three base. The derived obstruction sequence applies to finite Artin reductions of (37) with its actual semilinear action, retaining ramification and every coefficient Tor.

## The remaining physical relation

The constructions give three concrete interfaces: the full obstruction pair (10), the trace-annihilator criterion (20), and the actual source representative (29)–(32). They retain the holomorphic witness through (35)–(36).

A proof of scalar extension must supply an original physical trace identity annihilating the kernel in (20), or the corresponding explicit current/evaluator-kernel relation for \(\Psi\). The full source need not become an identity module. Conversely, none of the existing conormal, coefficient, or group-cochain corrections can change the fixed-vacuum projection while preserving the original evaluator and its normalization.

The required trace annihilation, and hence the scalar Hodge evaluator on the separating Artin deformation, remains unproved.
