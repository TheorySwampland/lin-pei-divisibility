# A selected smoothing transgression

Thirteenth-batch author derivation, 2026-10-28; awaiting independent review. This note keeps the genuine four-mark genus-two current complex and the transported bounded-dual boundary complex as different sources. It constructs their actual derived comparison object over the common boundary, together with a selected invariant lift of the two vacuum cycles. No smoothing equivalence is assumed. The remaining relation lies in the normal comparison fiber and in the full current image of the retained coefficient Tor class.

The unit entry was reread in full. No strong identity, primal-transition replacement, quotient character, or perfect physical cap is used.

## The two actual source complexes

Put
\[
B=k[\alpha]/(\alpha^3),\qquad
A=B[z]/(z^3),
\qquad
g\alpha=\alpha+z^2,\quad gz=z,
\]
in characteristic three, and assume \(n\) is a local unit.

Let \(\mathsf C\) be the genuine four-mark current complex on the actual separating family from [separating-current-jet.md](separating-current-jet.md#the-full-current-source-over-the-finite-base). All original insertion states and current/Hasse relations remain. Its actual vacuum cycle \(v_{\mathrm{gen}}\) is invariant under the geometric group action.

Let \(\mathsf E_0\) be the external product of the original two elliptic current sources on the boundary, with the first coefficient module extended to the intrinsic bounded-dual quotient of
\[
L_e=S+\frac1{12}I_\omega,\qquad e=\omega/12.
\]
Use an actual cofinite tail quotient which preserves the states being discussed. Its current source is the original one, or its own-current comparison with the full derived correction retained. Set
\[
\mathsf E=\mathsf E_0\otimes_B^{\mathbf L}A.
\]

The boundary Ward connection \(\nabla\) acts on the right factor. The transported group action is
\[
G=G_0(1+z^2\nabla),
\tag{1}
\]
where \(G_0\) is the actual left CM coordinate action. The [bounded-dual invariant-cycle construction](scalar-separating-evaluator.md#an-invariant-cycle-from-the-original-divided-stress) gives
\[
G_0e=e+n\mathbf1,\qquad
w=v_L\otimes v_R-\frac{z^2}{n}e_L\otimes\nabla v_R.
\tag{2}
\]
The cycle \(w\) is exactly invariant. Its normal coefficient at the closed boundary point is the original mixed stress propagator,
\[
[z^2]w\big|_{\alpha=0}
=\frac{e\otimes\omega}{n}
=\frac{\omega\otimes\omega}{12n}.
\tag{3}
\]

The coefficient map from the original primal boundary source to \(\mathsf E_0\) is not an isomorphism. In particular,
\[
A_{\mathrm{Vir}}=L_{-2}^2\mathbf1,\qquad
A_{\mathrm{Vir}}/3=4\omega_{-1}e\in L_e
\tag{4}
\]
gives a retained kernel and Tor term after reduction. Neither (2) nor the construction below deletes that term.

## The common boundary map

There is a canonical map
\[
q_{\mathrm{gen}}:\mathsf C\longrightarrow\mathsf E_0.
\tag{5}
\]
It is the composite of actual coefficient reduction to the nodal curve, the vacuum-channel map on its normalization, and the original coefficient morphism \(S\to L_e\) on the indicated branch.

The vacuum-channel map is a map of actual module/current diagrams. Equivalently, the universal nodal transition bimodule has the balanced map
\[
x\otimes y\longmapsto
x\mathbf1\otimes\theta(y)\mathbf1
\tag{6}
\]
from [the original nodal evaluator](scalar-separating-evaluator.md#the-original-nodal-boundary-evaluator). Functorial free or semi-free resolutions produce (5). No equality between derived base change and an underived nodal current quotient is required.

There is also the actual boundary reduction
\[
q_{\mathrm{ext}}:\mathsf E\longrightarrow\mathsf E_0.
\tag{7}
\]
The two maps are equivariant for their stated actions, reducing to \(G_0\) on the common boundary. Their vacuum values agree:
\[
q_{\mathrm{gen}}(v_{\mathrm{gen}})
=q_{\mathrm{ext}}(w)
=v_L\otimes v_R.
\tag{8}
\]

The map (5) is a channel map, not a replacement of the full source by that channel. Its entire kernel, including every other module channel and every current/base-change term, is retained in the next construction.

The original primal boundary source and its evaluator are retained as additional data before the map \(S\to L_e\). In particular, the comparison object below has its original boundary value through its projection to \(\mathsf C\), followed by that primal boundary map. This value is not assumed to factor through \(\mathsf E_0\), whose coefficient map has the kernel (4).

## An actual derived comparison object

Define
\[
\boxed{
\mathsf P
=\operatorname{Fib}\!\left(
\mathsf C\oplus\mathsf E
\xrightarrow{\,q_{\mathrm{gen}}-q_{\mathrm{ext}}\,}
\mathsf E_0
\right).
}
\tag{9}
\]
It has actual projection maps
\[
\mathsf C\longleftarrow\mathsf P\longrightarrow\mathsf E.
\tag{10}
\]
This is a derived comparison span built from the given current sources. It is not a smoothing isomorphism, and neither projection is asserted to be a quasi-isomorphism.

In a compatible chain model, a degree-\(j\) element is \((c,e,h)\), with \(h\in(\mathsf E_0)_{j+1}\), and the last differential contains
\[
q_{\mathrm{gen}}c-q_{\mathrm{ext}}e-dh.
\]
Thus the third component retains the actual boundary homotopy. The same definition works with homotopy-equivariant maps by using a functorial model of their diagram.

Equation (8) gives the explicit selected cycle
\[
\boxed{
\widetilde v=(v_{\mathrm{gen}},w,0)\in\mathsf P_0.
}
\tag{11}
\]
It is invariant, and the projections recover the genuine vacuum and the original bounded-dual cycle. This constructs an actual selected comparison without first identifying the two complete complexes.

Put
\[
\mathsf F=\operatorname{Fib}
(\mathsf E\to\mathsf E_0).
\]
The comparison has the exact triangle
\[
\boxed{
\mathsf F\longrightarrow\mathsf P\longrightarrow\mathsf C
\xrightarrow{\ \partial_{\mathrm{sm}}\ }\mathsf F[1],
\qquad
\partial_{\mathrm{sm}}=\partial_{\mathrm{ext}}q_{\mathrm{gen}}.
}
\tag{12}
\]
The selected cycle (11) nullifies the obstruction on that one cycle. It does not nullhomotope the entire map \(\partial_{\mathrm{sm}}\). A smoothing map compatible with all original currents would require such additional data on the relevant source, with all relation and coefficient kernels retained.

## Explicit horizontal images

The genuine current source has the actual horizontal classes
\[
h_0=\Pi v_{\mathrm{gen}},\qquad
h_1=\Pi\delta v_{\mathrm{gen}},\qquad
h_2=\Pi\delta^2v_{\mathrm{gen}},
\qquad
\Pi=1-\alpha\delta+\frac{\alpha^2}{2}\delta^2.
\]
The geometric Ward construction gives, on the actual zeroth current quotient,
\[
(g-1)h_0=-z^2h_1,\qquad
(g-1)h_1=-z^2h_2,\qquad
(g-1)h_2=0.
\tag{13}
\]

On the transported boundary source, choose the corresponding valid Ward model and put
\[
b_i=\Pi_{\partial}\nabla^i(v_L\otimes v_R),
\qquad i=0,1,2.
\]
These are horizontal, and \(G\) fixes the \(b_i\). The horizontal coefficients of the actual cycle \(w\) are
\[
\boxed{
w_2=b_2,\qquad
w_1=b_1-\frac{z^2}{n}e_Lb_2,\qquad
w_0=b_0-\frac{z^2}{n}e_Lb_1.
}
\tag{14}
\]
Here \(e_Lb_i\) denotes replacement of the original left vacuum coefficient by \(e\), using the actual bounded module map on this displayed boundary carrier. It is not a product on a one-point coinvariant quotient.

The original coordinate identity in (2) gives
\[
(G-1)w_0=-z^2w_1,\qquad
(G-1)w_1=-z^2w_2,\qquad
(G-1)w_2=0.
\tag{15}
\]
The right Taylor expansion of (14) is exactly (2).

Let \(\mathsf H_{\mathrm{free}}\) be the free three-generator horizontal carrier over \(k[z]/z^3\) with the action (13). Equations (13)–(15) produce actual maps from this free carrier to the two horizontal current quotients. They do not prove that a relation among the \(h_i\) is also a relation among the \(w_i\). That relation kernel, rather than the displayed free carrier, is part of the smoothing problem.

On chains, the commutation of \(g\) and \(\delta\) is supplied by a specific outgoing-current homotopy, not by deleting the higher current complex. The [companion Cartan construction](smoothing-cartan-homotopy.md) gives that extension explicitly below. The full current image of the coefficient class (4) is a separate retained input.

## The source relation which the comparison must lift

The boundary value of the actual \(h_1\) is not an unspecified zero. It is the complete evaluator-kernel column
\[
h_1\big|_{z=0}
=-\frac1a
\left[
\mathbf1\otimes
\bigl((1-(n+2)\alpha^2)K-\alpha\nabla K\bigr)
\right],
\qquad a=P_V(0),
\tag{16}
\]
on the branch \(a\ne0\). The original boundary evaluator kills it, but (16) is not known to be a current boundary. The coefficient \(n+2\) retains the horizontal correction.

The genuine normal source relation is
\[
(g-1)h_1=-z^2h_2,
\tag{17}
\]
while the bounded-dual comparison has the corresponding relation from (14). A complete chain map must carry the actual homotopy behind (17), the kernel in (16), and every higher relation among them. Matching their displayed scalar values is not enough.

At the closed boundary point, \(h_2\) maps to
\[
[\mathbf1\otimes A_{\mathrm{Vir}}],
\qquad
\epsilon_0(h_2)=2na^2.
\tag{18}
\]
The coefficient Tor class
\[
\eta_A=[A_{\mathrm{Vir}}/3]\in E_e[3],
\qquad E_e=L_e/S,
\tag{19}
\]
connects to the original primal \(A_{\mathrm{Vir}}\). Its full-current image must therefore be retained when lifting (17). The scalar return \(-na^2\) is not permission to identify (19) with zero, or to declare (16) a boundary.

The actual CM/derivative cap still satisfies
\[
12t=\beta n a^2v,\qquad
\beta(-4\beta t-na^2v)=0.
\tag{20}
\]
The second relation cannot be divided by \(\beta\) in the full source. Any relative-cap transgression constructed from (12) must transport this original torsion together with (19).

## A genuine chain lift of the overlap

Use the absolute bar resolution over the coefficient field \(k\), with the actual current envelope \(U_A(\mathfrak l)\), augmentation module \(A\), and full original four-mark insertion module. This is a free resolution over the actual envelope and does not require an \(A\)-flat current algebra or a PBW theorem.

Let \(D\) denote the actual Ward operator on this complex. Its geometric overlap is the named outgoing stress current
\[
j=\frac{d(\alpha)}{r(\alpha+z^2)}j_V,
\qquad D_1=gDg^{-1},\qquad D_1-D=L_j.
\]
The original bar insertion \(\mathcal I_j\) satisfies
\[
d\mathcal I_j+\mathcal I_jd=L_j.
\tag{21}
\]
Consequently the actual chains
\[
a_1=\mathcal I_jv,\qquad
a_2=(D_1\mathcal I_j+\mathcal I_jD)v
\]
obey
\[
(g-1)Dv=da_1,\qquad
(g-1)D^2v=da_2.
\tag{22}
\]
All original current and insertion coefficients are retained inside their bar factors.

The cyclic norm has a necessary degree-two correction:
\[
\boxed{
Na_1=0,\qquad Na_2=db,\qquad
b=\mathcal I_j\mathcal I_{gj}v,\qquad gb=b.
}
\tag{23}
\]
These formulas produce an actual derived \(C_3\)-equivariant map from the free vacuum three-jet carrier to the full current complex. They do not identify that carrier with all current states.

For the horizontal relation relevant here, the actual primitive is
\[
\boxed{
(g-1)h_1+z^2h_2=dr_1,\qquad
r_1=a_1-(\alpha+z^2)a_2.
}
\tag{24}
\]
The analogous \(h_0,h_2\) primitives and all coefficient-shift terms are written in the companion note. Thus (17) has a named chain lift in the genuine family, rather than only a scalar or zeroth-homology identity.

The boundary realization (14) satisfies the same displayed horizontal identities, but this alone does not specify the image of \(r_1\), of the norm filler \(b\), or of their higher relations. Those chains belong to the comparison problem (12).

## The remaining current-cube coherence

On the absolute bar model, the restricted Ward relation is itself a homotopy
\[
D^3=L_x=d\mathcal I_x+\mathcal I_xd,
\]
where \(x\) is the actual outgoing current of \(H_\alpha^3\). Combining this homotopy with (21) has one additional cycle on the third jet column. The companion gives its exact reduction
\[
\boxed{
Z=[j^3-j^{[3]}]v
d\bigl([j'|j]v-[j|j']v+[j|j^2]v\bigr),
\qquad j'=D_Uj.
}
\tag{25}
\]

For the actual finite family, \(V^3=s^4V\), and \(s^4=0\). The coefficient of \(j\) is constant along this vertical field, so \(j^{[3]}=0\). The remaining class is therefore the explicit invariant current-envelope cycle
\[
[j^3]v.
\tag{26}
\]
Its norm is zero in characteristic three. Its being a cycle uses the actual restricted insertion action; it does not prove that the cycle is a boundary in the ordinary full-current envelope.

A complete simultaneous smoothing/Ward comparison must provide a filler or a compatible image for (26), together with the coefficient-Tor transgression. No equality between (26) and \(\eta_A\) has been established. Passing to a restricted envelope which kills \(j^3\) changes the derived source and would require retaining the corresponding change-of-rings fiber.

## The full-current coefficient edge

The [original current-image theorem](current-image-tor.md#the-explicit-left-inverse) sharpens the status of (19). On the original coefficient cone
\[
\mathsf D=\operatorname{Cone}
\bigl(\mathsf C(S)\to\mathsf C(L_e)\bigr),
\]
the coefficient-Tor edge from the actual relative current quotient is split injective. For a representative \(b\in L_e\), it is represented after reduction by \((0,3b)\); its lift has
\[
d(0,3b)=3(b,0).
\tag{27}
\]
The original Bockstein is a left inverse with positive sign. This argument uses the termwise exact coefficient sequence and a free current-envelope resolution, not flatness of the current algebra.

Thus coefficient reduction or a current-change differential alone cannot make the edge of \(\eta_A\) disappear. Its underlying class
\[
[A_{\mathrm{Vir}}/3]\in H_0\mathsf C(E_e)
\tag{28}
\]
must be an actual full relative-current boundary if that edge is to vanish. The sum-of-one-dual coefficient hull used by the horizontal carrier has the same retained type of comparison.

Equations (24)–(28) identify two concrete components still to be matched in (12): the actual overlap/Ward coherence in the full current envelope and the original coefficient connecting class. Neither ordinary zero action nor scalar saturation identifies them or kills them.

## The divided Cartan homotopy and its domain transgression

The [literal divided-domain construction](selected-tor-trace-relation.md#the-divided-horizontal-homotopy-has-a-domain-component) applies directly to the named chain \(r_1\) in (24). Let \(\mathcal M\) be the original primal four-mark coefficient module and let \(\mathcal L\) be the actual sum of single-\(L_e\) insertion modules. The positive horizontal coefficients have the required divided representatives in \(\mathcal L\). Keep the actual coefficient sequence
\[
\begin{gathered}
E_{\mathrm{orb}}=\mathcal L/\mathcal M,\qquad
F_{\mathrm{orb}}=(\tfrac13\mathcal M)/\mathcal M
\simeq\mathcal M/3\mathcal M,\\
Q_{\mathrm{orb}}=(\tfrac13\mathcal M)/\mathcal L,\\
0\longrightarrow E_{\mathrm{orb}}
\longrightarrow F_{\mathrm{orb}}
\longrightarrow Q_{\mathrm{orb}}\longrightarrow0.
\end{gathered}
\tag{29}
\]

The residual chain \(r_1\) identifies canonically with \(r_1/3\) in the original-current complex with coefficient \(F_{\mathrm{orb}}\). Its projection to the \(Q_{\mathrm{orb}}\)-complex is a genuine cycle. The connecting map is the explicit relative smoothing transgression
\[
\boxed{
\partial_{\mathrm{rel}}
[\overline{r_1/3}]
=(g-1)\eta_{h_1}+z^2\eta_{h_2}.
}
\tag{30}
\]
Every current label in (24) remains in (30). The formula does not assert that \(r_1/3\) lies in the smaller intrinsic mixed domain.

If one uses integral lifts of the finite row, their actual error
\[
\widetilde a-d\widetilde r_1=3r
\]
is retained. Before projection to \(E_{\mathrm{orb}}\), the connecting representative is \(\widetilde a/3-r\); only its primal image vanishes in (29). In particular, no integral group action on an unstable lift of the geometric coefficient ring is assumed.

Exactness gives a precise criterion for this domain transgression: its current class vanishes if and only if \([\overline{r_1/3}]\) comes from \(H_1\mathsf C(F_{\mathrm{orb}})\). Requiring the quotient cycle itself to be a boundary is stronger. For the scalar target, vanishing of its original normalized trace is weaker still. The split injection (27) rules out deleting a class by reduction; it does not require a successful scalar argument to kill every current class.

The stress labels act trivially in the quotient's own Frobenius current algebra, but they remain labels in the original-current complex used in (30). Its conormal and higher-Tor comparison must therefore be kept. The norm filler (23) and the current-cube cycle (26) are the corresponding higher coherence data, not reasons to erase (30).

## A relative bar filling of the current-cube word

There is a direct bridge between (26) and the coefficient sequence (29). Work first with the original current labels and the original fractional coefficient module, before replacing its action by that on \(B_1\). Put
\[
q_0=[v/3]\in F_{\mathrm{orb}}.
\]
The actual stress-current action sends \(v\) into the conformal insertion ideal. That ideal is stable under the original modes, so
\[
j^2q_0=\eta_{j^2v}\in E_{\mathrm{orb}},
\qquad
j^3q_0=\eta_{j^3v}\in E_{\mathrm{orb}}.
\tag{31}
\]
The expressions \(j^2v,j^3v\) retain all original cross-mark and positive-mode returns. Scalar vacuum terms in a chosen lift remain in the larger coefficient cone; they vanish in \(E_{\mathrm{orb}}\) only when the displayed primal quotient sends them to zero.

The same absolute bar differential as in the companion gives the exact identities
\[
\boxed{
d([j|j^2]q_0)
=-[j^3]q_0+[j]\eta_{j^2v},
\qquad
d([j]\eta_{j^2v})=-\eta_{j^3v}.
}
\tag{32}
\]
No restricted quotient is needed for these identities.

In the \(Q_{\mathrm{orb}}\)-coefficient quotient, every stress action is zero. Thus the projected current-cube word has the explicit two-bar filling \(-[j|j^2]\bar q_0\). Lifting that filling back to the original fractional module produces the actual relative correction
\[
\boxed{[j]\eta_{j^2v}.}
\tag{33}
\]
Its differential is the retained state return in (32). This explains exactly why a filling visible after the domain quotient is not a filling of the original current-cube cycle.

In particular, one must not identify \(j^2v\) with a single \(A_{\mathrm{Vir}}\) insertion, nor divide a \(B_1\)-relation \(j^3v=0\) before lifting its original ideal coefficient. Equation (33) is an actual current-bearing relative chain. It supplies the next explicit term of the comparison; its completion with (30), the normal fiber and the original cap has not been proved to have zero normalized trace.


There is also a legitimate filling in the ordinary image of the actual coefficient map. Take the intrinsic orbit-stable hull
\[
\mathcal L_{\mathrm{orb}}
=\mathcal M+\tfrac13 I_{\mathrm{Vir}}.
\]
The cofinite conformal ideal is contained in \(I_{\mathrm{Vir}}\), so the map from the original primal coefficients to \(\mathcal L_{\mathrm{orb}}\otimes k\) factors through the \(B_1^{\otimes4}\) insertion as an original-current module map. The images of \(jv,j^2v\) are zero, and hence
\[
\boxed{
d(-[j|j^2]\bar v)=[j^3]\bar v
\quad\text{in that ordinary coefficient image}.
}
\tag{34}
\]
Its relation to the quotient's own current algebra keeps the full change-of-rings fiber. Equation (34) fills only the image of the current-cube cycle. Lifting it back is exactly the correction (33), with the original coefficient Tor retained; it is not a filling in the original physical current source.


## Present status

The maps (5), (7), (9)–(12), the selected invariant cycle (11), the Cartan/norm chain maps (21)–(24), the divided-domain transgression (30), and the relative bar comparison (32)–(34) are actual partial comparison data. The horizontal images (14) have the correct original-dual realization. No full smoothing section of (12), chain map through all actual carrier relations, or integral scalar Hodge evaluator is yet constructed.

The next exact task is a marked completion of (30) whose original normalized trace vanishes, transporting the named homotopy (24), its cyclic filler and the current-cube cycle (26) through the normal comparison fiber. The full-current edge (27), original \(\beta\)-torsion and all nonvacuum channels remain. This does not invoke whole-source strong identity smoothing, an integral primal replacement of the mixed propagator, or a reconstruction of the already known rational scalar.
