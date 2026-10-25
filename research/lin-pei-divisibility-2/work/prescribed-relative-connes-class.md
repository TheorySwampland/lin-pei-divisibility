# Prescribed relative Connes class

Research date: 2026-10-25. The [entry](../ENTRY.md) was reread in full, together with the latest status, continuing from `2e9d65c`. The first Connes equation for the original degree-two source class has a concrete consequence in the actual current-coefficient bar. A cyclic lift of that class forces its current-module projection to agree, up to a boundary, with a nullhomotopy of the entire free coefficient resolution. Consequently the prescribed connecting class must be carried by an additional component of the native primitive in the kernel of the current-bar retraction. The explicit ordinary-current endpoint fillers have no such component. They can preserve the selected numerical period while losing the connecting class.

This is a comparison obstruction, not a proof that the connecting class survives the full native collision diagram. The original source, free integrated color, old summand, and actual fused face remain in the statement. In particular an unknown native primitive is not replaced by the available ordinary-current filler.

## The source retains its relation degree

Use the actual source from [the native relative period](native-face-relative-period.md):

\[
P_2=N=A_n\otimes_R C_n
\xrightarrow{\iota}
P_1=\widetilde T=A_n\otimes_R U_n,
\qquad T=\widetilde T/N.
\tag{1}
\]

The inclusion is retained over the standing separated-mark coefficient ring. Write \(\mathcal B\) for the actual old-relative current module bar and \(\mathcal C\) for its actual one-coefficient Hochschild mixed bar. The old-relative cone signs are included in these two symbols. The [integral current-bar retraction](current-bar-retraction.md) supplies

\[
\rho:\mathcal C\longrightarrow\mathcal B,
\qquad J:\mathcal B\longrightarrow\mathcal C,
\qquad \rho J=1,
\]
\[
\rho b=\beta\rho,\qquad bJ=J\beta,
\qquad be=-eb,
\qquad \rho eB=\rho.
\tag{2}
\]

Here \(e\) is the integral Euler contraction for the auxiliary coefficient ideal. That ideal count differs from the physical dual-color count. The operations in (2) preserve the latter and commute with the actual old inclusion, with the usual shifted signs.

Suppose an actual current comparison of the source has been supplied:

\[
f_0=Jg:P\longrightarrow\mathcal C,
\qquad g_1:\widetilde T\longrightarrow Z_1(\mathcal B),
\qquad g_2=0.
\tag{3}
\]

The map factors through \(T\) in degree one. Its original cone is

\[
K_r=\mathcal C_r\oplus P_{r-1},
\qquad d_K(y,t)=(by+f_0t,-\partial_Pt).
\tag{4}
\]

There is no nonzero strict Connes operator on the two-term source (1). Its only possible component would be \(B_P:P_1\to P_2\), and the mixed identity gives \(\iota B_P=0\). Since \(\iota\) is injective, \(B_P=0\). A cyclic replacement of (1) with extra generators therefore needs its own comparison; it is not the same free resolution by definition.

## A first source correction gives a full ordinary nullhomotopy

Allow an actual negative-cyclic source map

\[
f^-=f_0+u\kappa+u^2\kappa_2+\cdots,
\qquad |u|=-2,
\tag{5}
\]

with source differential \(\partial_P\) and \(B_P=0\). Its first equation is

\[
\boxed{b\kappa+Bf_0=\kappa\partial_P.}
\tag{6}
\]

Apply \(\rho e\) and set \(h=\rho e\kappa\). The actual identities (2) give

\[
\boxed{g=\beta h+h\partial_P.}
\tag{7}
\]

Thus even the first cyclic jet requires a nullhomotopy of the whole module-bar source map. In the two source degrees this says

\[
\boxed{
\beta h_1=g_1,
\qquad
\beta h_2=-h_1\iota.
}
\tag{8}
\]

The second equation retains the free \(C\)-lift. Pointwise filling of the endpoint supplies only the first one. Conversely, an actual linear family \(h\) satisfying (7) gives the finite choice \(\kappa=BJh\), with \(B\kappa=0\), so no higher correction is needed for that source map. The full obstruction and its coefficient-resolution form are recorded in [the source lift calculation](source-lift-connes-obstruction.md).

This implication uses actual bar and state-action operations. It does not assert that the required \(h_2\) exists, or extend a chosen functional by injectivity into a scalar target.

## The original primitive imposes an additional first equation

Fix an actual native primitive after comparison,

\[
p_t\in\mathcal C_2,
\qquad bp_t=f_0(t),
\qquad t\in\widetilde T.
\tag{9}
\]

Its prescribed degree-two class is

\[
\Gamma_t=(-p_t,t)\in Z_2(K).
\tag{10}
\]

In particular \(p_t\) includes the image of the original old component and every actual state-product face. An available different filler does not specify (9).

Use the cone of the map (5). A negative-cyclic lift with leading term (10) has the form

\[
\widetilde\Gamma_t
=(-p_t,t)+u(x_4,0)+u^2(x_6,0)+\cdots.
\tag{11}
\]

There are no higher source entries: they would lie in \(P_3,P_5,\ldots\), which are zero in the original resolution. Its first equation is

\[
\boxed{bx_4-Bp_t+\kappa_1(t)=0.}
\tag{12}
\]

The actual first obstruction is therefore

\[
\boxed{
\mathfrak o_t=[-Bp_t+\kappa_1(t)]\in H_3(\mathcal C).
}
\tag{13}
\]

It is a cycle by (6) and (9). Applying the finite actual operation \(\rho e\) detects

\[
\rho e\mathfrak o_t=[-\rho p_t+h_1(t)]\in H_2(\mathcal B).
\tag{14}
\]

More explicitly, put \(v_t=\rho e x_4\). Equation (12) forces

\[
\boxed{\rho p_t-h_1(t)=-\beta v_t.}
\tag{15}
\]

Vanishing of (14) is necessary; without more information about the kernel of \(\rho e\), it is not asserted sufficient for (13). Equation (15) also shows why an arbitrary new endpoint filler cannot replace the prescribed primitive when its connecting data matter.

## The connecting class must lie in the retraction kernel

Let \(a\in R\) and suppose the actual source relation is

\[
n=at\in N.
\tag{16}
\]

Set

\[
q_t=\rho p_t,
\qquad \eta_t=p_t-Jq_t.
\tag{17}
\]

Then \(b\eta_t=0\) and \(\rho\eta_t=0\) as literal chains. The cycle \(\eta_t\) records the part of the native primitive omitted by the current-module retraction.

Combining (8) and (15) gives

\[
a q_t=-\beta\bigl(h_2(n)+a v_t\bigr).
\tag{18}
\]

Write \(r_n=h_2(n)+a v_t\). In the original ordinary cone (4),

\[
d_K(Jr_n,-n)=(-aJq_t,at).
\]

Subtracting this boundary from \(a\Gamma_t\) proves the exact formula

\[
\boxed{a[\Gamma_t]=-[a\eta_t]\quad\text{in }H_2(K).}
\tag{19}
\]

Consequently, when the prescribed connecting class is \(Z_t=-a\Gamma_t\), a cyclic comparison satisfying (5) and (11) must identify it with

\[
\boxed{[Z_t]=[a\eta_t].}
\tag{20}
\]

This is the precise additional class required from native collision data. It belongs to the actual degree-two Hochschild retraction kernel. Matching only a torsion order, a scalar residue, or a new coefficient carrying the same number does not construct (20).

If the prescribed primitive is a Hopf-section current filler, \(p_t=Jq_t\), then \(\eta_t=0\). Equations (18)–(19) give an explicit boundary for \(a\Gamma_t\). In particular such a comparison cannot simultaneously preserve a known nonzero \(Z_t\). This conclusion applies to the [divided-translation endpoint filler](divided-translation-endpoint-filler.md), whose two-current antisymmetrization is literally in the Hopf section. It does not prove that \(Z_t\) is nonzero after every other native relation.

For a general native primitive, the conclusion is only (20). Its kernel component may carry the connecting class. No vanishing of that component is inferred from the module-bar calculation.

There are actual algebraic candidates for such kernel components: if \(r\in Z_1(\mathcal B)\), then \(BJr\) is both \(b\)-closed and \(B\)-closed and has zero \(\rho\)-image. Choosing it does not identify the prescribed native primitive. Moreover the endpoint of another element of the same full selected source cannot supply a nonzero class after (8) is solved: for \(r=g_1(s)=\beta h_1(s)\), one has \(BJr=-bBJh_1(s)\). In particular, placing a quarter-valued tensor in the actual source does not by itself construct the extra class in (20).

## The free lift has an actual state-action detector

The necessary relation equation in (8) has a concrete physical test on the old horizontal lift family. For \(c\in C\), retain the actual old dual current \(O_c\), central labelled current \(E_d\), and vacuum coefficient \(\mathfrak v\). The genuine module-bar cycle is

\[
q_0(c)=\mathfrak v[E_d\mid O_c]
-\mathfrak v[O_c\mid E_d].
\tag{21}
\]

Its actual first Connes class is

\[
\mathfrak c_c=BJq_0(c)\in Z_3(\mathcal C),
\qquad \rho e\mathfrak c_c=q_0(c).
\tag{22}
\]

Hence \(\mathfrak c_c\) is a Hochschild boundary exactly when \(q_0(c)\) is a module-bar boundary. One implication applies \(\rho e\); for the other, if \(q_0(c)=\beta r\), then
\(\mathfrak c_c=-bBJr\). There is no division by the scalar label \(d\).

The [actual action-cone reduction](colored-current-action-cone.md#the-lift-change-cycle-has-two-precise-obstructions) sends (21) to

\[
(0,\zeta_c),\qquad
\zeta_c=(O_c\otimes\mathfrak v)[E_d].
\tag{23}
\]

Thus (22) has an explicit finite actual-state criterion: there must be ordinary-current chains

\[
y\in\mathcal B_2(U(\mathfrak l),\mathfrak k\otimes\mathsf M_0),
\qquad
x\in\mathcal B_3(U(\mathfrak l),\mathsf M_1)
\]

such that

\[
\boxed{\beta y=-\zeta_c,\qquad \beta x=-\mu_{\rm act}y.}
\tag{24}
\]

Both marked actions occur in \(\mu_{\rm act}\). The integrated \(O_c\) label remains free even though its indicated main action vanishes. In particular restricting \(c\) further to \(A\subseteq C\) does not itself give either chain in (24). The existing native three-field relation retains its scalar multiple and old term; it cannot be divided to manufacture (24).

Equations (22)–(24) identify the first source Connes obstruction with the two actual action obstructions on this family. They are not a test on a faithful operator quotient. The separate [finite face detector](source-lift-connes-obstruction.md) also evaluates the free-mixed source's first Connes class by actual auxiliary and main state actions.

## The numerical relative cochain does not detect the lost class

Retain the actual source functional

\[
\ell(p\otimes\bar w)=\lambda\nu B(w,p)\pmod R
\]

and the explicit state-action cochain \(F_h\) from [the native face calculation](native-face-relative-period.md). The two representatives are

\[
\Theta_{\rm src}(y_2,t)=\ell(\pi t),
\qquad
\Theta_h=\Theta_{\rm src}-d_K^*F_h.
\tag{25}
\]

Once an actual cyclic source cone (5) exists, projection to its constant \(u\)-coefficient is a chain map to (4). Therefore (25) has a continuous negative-cyclic cochain pullback with the same original degree-two value. This formal cochain extension has no new first obstruction. The nontrivial questions are the construction of (5), the prescribed cycle lift (11), and its native comparison.

On (11), the pullback still has value \(\ell(\pi t)\), including \(\mu\) on the canonical source. It vanishes on the pure cycle \((\eta_t,0)\). Thus (20) is invisible to this selected scalar value, exactly as \(a\ell(\pi t)=0\) is invisible on the original connecting class. A current filler may keep \(\mu\) while losing \(Z_t\); agreement of that one number does not verify the comparison.

The earlier finite counterterm \(\Phi=\Xi D\) remains exact and is not substituted for (25). Likewise, the source shifted by one in the cone is not assigned the auxiliary coefficient Euler weight. The identity contracting multiplication by \(u\) on \(\mathcal C\) does not automatically extend to this original source cone.

The full root coefficient resolution remains \(Q_M=(C\to U)\), with the actual cycles \((dv,-v)\) in \(\operatorname{Cone}(d:Q_M\to Q_M)\). Equations (16)–(20) treat one specified relation without quotienting the rest of that kernel. Neither a root rotation on it nor a deck-compatible native comparison is supplied here. Scalar Tate and configuration-Spencer primitives must still be compared with the prescribed chains before they can be identified with \(\eta_t\).

The exact new requirement is (20): a cyclic native comparison preserving the original connecting class must supply its entire retained value through the retraction-kernel component of the actual primitive. Ordinary current antisymmetrization alone has no such component. Constructing it by genuine state-product, unary, root, and deck data remains open; the selected arithmetic period has not been shown to vanish.
