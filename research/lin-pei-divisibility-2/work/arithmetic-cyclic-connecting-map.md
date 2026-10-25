# Arithmetic and cyclic connecting map

Research date: 2026-10-25. The [entry](../ENTRY.md) was reread in full. There is an explicit chain map from the genuine coupled isogeny source to the arithmetic connecting class of the prescribed scalar Tate cycle. It keeps the two parameters distinct: the critical identity maps to the coefficient Bockstein, while the source's first Connes generator maps to zero. Under stated integral matching conditions, a free resolution of the original degree-two source cofiber maps through this genuine coupled source to the arithmetic class, with its node and deck data retained. This is a comparison on the selected source, not a map from the complete native current complex or an arithmetic cancellation theorem.

## The integral arithmetic connecting class

Let \(m=p^a\) be the selected prime-power denominator. Let \(\mathcal S_R\) be the integral scalar negative cyclic Tate deck complex in the coefficient-flat cover presentation used for the [prime-power lift](tate-prime-power-cyclic-lift.md). Its differential is denoted by \(D\). It includes the deck-homotopy component. The cyclic parameter has degree \(|u|=-2\), and \(Q\) is fixed by scalar differentiation.

Fix the actual normalized cycle

\[
X_m\in Z_1(\mathcal S_R/m\mathcal S_R).
\tag{1}
\]

At \(m=4\), use the corrected \(\widetilde X_4\) with its prescribed old nodal interpolation. At \(m=2,3\), use the corresponding prime-order cycle. Thus (1) includes its chosen deck homotopy and strict nodal comparison, not merely its logarithmic residue.

Choose an integral componentwise lift \(\widetilde X\) of this cycle. Each scalar chart and normalized bar term has the flat coefficient presentation used in the construction, so

\[
D\widetilde X\in m\mathcal S_R.
\]

Define the actual integral degree-zero chain

\[
\boxed{U_m=\frac1mD\widetilde X.}
\tag{2}
\]

Division here is the inverse of multiplication by \(m\) on its image in a torsion-free chain module. It does not enlarge the state lattice or invert \(m\) in the coefficient ring. Since \(D^2=0\),

\[
\boxed{DU_m=0,\qquad mU_m=D\widetilde X.}
\tag{3}
\]

These are identities in the full scalar deck complex. If \(\widetilde X=(\widetilde x,\widetilde j)\), both

\[
\frac1mD\widetilde x,
\qquad
\frac1m\bigl((T-1)\widetilde x-D\widetilde j\bigr)
\tag{4}
\]

are retained. In particular the second component need not begin with a positive power of \(u\). A deck discrepancy of an integral lift can already occur at cyclic order zero. No assertion that the full arithmetic class is globally divisible by \(u\) is made.

At the node, choose the lift so its leading scalar chain is exactly

\[
g^{-1}|g-(e^m/t)|t,
\qquad g=1+(t-1)e.
\tag{5}
\]

The scalar Hochschild boundary of this chain is zero integrally. Hence the nodal scalar component of (2) begins with

\[
U_{m,\mathrm{node}}=uY_m,
\qquad |Y_m|=2,
\qquad [Y_{m,2}]=-e^{m-1}de\wedge d\log t
\pmod m.
\tag{6}
\]

The detector from [the coefficient calculation](selected-tate-bockstein.md#the-actual-cyclic-bockstein-has-a-finite-detector) takes the displayed two-form to \(-1\). Thus the nodal arithmetic class has exact order \(m\), even though \(\widetilde X\) is not a closed higher-coefficient lift of (1).

## The genuine coupled source

Use the actual uniform-isogeny source of [the linking construction](native-linking-attachment.md#the-first-finite-cyclic-source-is-explicit). Its relative mixed model has generators

\[
|a_j|=2j,\qquad |c_j|=2j+1,
\]
\[
ba_j=Ba_j=0,
\qquad bc_j=\delta a_j,
\qquad Bc_j=(j+1)a_{j+1}.
\tag{7}
\]

The source maps by an actual functor into the additive physical linking category. In that category \(a_0\) is the critical identity, \(c_0=\alpha[\beta]\), and the isogeny products are

\[
\alpha\beta=\delta1_P,\qquad
\beta\alpha=\delta1_W.
\tag{8}
\]

The mixed model and the source functor retain the vacuum reference and the original integral annihilation rows. They are not a free-matrix saturation of the physical order.

Fix \(q\in R\) such that

\[
\boxed{m\mid\delta q.}
\tag{9}
\]

Define a map from the negative cyclic complex of (7) to the actual scalar deck complex by

\[
\boxed{
\begin{aligned}
\mathcal F_q(a_0)&=qU_m,\\
\mathcal F_q(c_0)&=\frac{\delta q}{m}\widetilde X,\\
\mathcal F_q(a_j)&=\mathcal F_q(c_j)=0\qquad(j\ge1).
\end{aligned}}
\tag{10}
\]

Extend this map \(R[[u]]\)-linearly. It is an actual chain map. Its only nonzero differential equation is

\[
D\mathcal F_q(c_0)
=\delta qU_m
=\mathcal F_q(\delta a_0+ua_1).
\tag{11}
\]

Every equation on a higher generator is zero on both sides. The map therefore exists on the complete source and on every common finite cyclic truncation. Condition (9) is exactly what makes its displayed coefficient integral.

This is the arithmetic connecting comparison, rather than the prohibited direct identification of the two first obstructions:

\[
a_0\longmapsto U_m,
\qquad a_1=Bc_0\longmapsto0.
\tag{12}
\]

At the node the coefficient of \(u\) in the first image is the arithmetic two-form. The [first-jet comparison criterion](connes-bockstein-square.md) shows why one cannot instead send the primary Connes image \(a_1\) to that detected two-form by an integral mixed map when \(m\mid\delta\). Formula (10) uses the coefficient connecting operation before that identification, and keeps its degree.

## Independence of integral lift

If \(\widetilde X' =\widetilde X+mV\), then

\[
U'_m-U_m=DV.
\]

The maps (10) differ by the explicit chain homotopy

\[
H(a_0)=qV,
\qquad H(c_j)=H(a_j)=0\quad(j\ge1),
\qquad H(c_0)=0.
\tag{13}
\]

Indeed, on \(c_0\), the term \(H(Dc_0)=\delta qV\) is precisely the change of its image. If the chosen modulo-\(m\) cycle is changed by a specified homotopy, choose integral lifts so that

\[
\widetilde X'=\widetilde X+D\widetilde V+mW.
\]

Then use

\[
H(a_0)=qW,
\qquad
H(c_0)=\frac{\delta q}{m}\widetilde V,
\tag{14}
\]

and zero on the higher generators. Thus the comparison is canonical up to the displayed homotopies once the prescribed scalar class, its coefficient, and its node/deck normalization are fixed.

The same formulas apply to its branch restrictions and diagram maps because they commute with the integral differential and coefficient reduction. They do not construct a native root operation on the torsion state lattice. Where that operation is still unspecified, its comparison remains unspecified as well.

## A secondary trace on the appropriate cyclic layer

Work now modulo \(u^2\). The nodal two-form detector can be applied at every cyclic coefficient to give an \(R[[u]]\)-linear cochain

\[
\Lambda:\mathcal S_R/u^2
\longrightarrow (R/mR)[u]/u^2[2].
\tag{15}
\]

It first takes the nodal scalar component, then the integral two-coordinate Hochschild projection, the Laurent \(t\)-residue, and the polynomial coefficient \(e^{m-1}\). It vanishes on other Hochschild degrees and on the deck-homotopy component. The coefficient detector kills both Hochschild boundaries and Connes images of one-bars, so (15) is closed. Its value on (2) is

\[
\boxed{\Lambda(U_m)=-u.}
\tag{16}
\]

Let \(\mathcal S_R^{(1)}\) be the inverse image of \(u(R/mR)[u]/u^2[2]\) under \(\Lambda\). This is a specified subcomplex, rather than a declaration that the whole target has the desired normalization. The image of (10) lies in it: the higher source generators vanish, odd generators have zero detector, and (16) gives the remaining case.

On this subcomplex the map

\[
\Theta=-\frac1m u^{-1}\Lambda:
\mathcal S_R^{(1)}\longrightarrow(F/R)[0]
\tag{17}
\]

is well defined. Here \(u^{-1}\) is only the inverse of multiplication by \(u\) on the displayed submodule, and \(r\bmod m\mapsto r/m\bmod R\) is the ordinary linking map. No periodic localization of the cyclic complex is taken. With the target's \(u\)-action zero, (17) is \(R[[u]]\)-linear, and

\[
\boxed{\Theta\mathcal F_q(a_0)=q/m\pmod R.}
\tag{18}
\]

The specified node comparisons preserve this secondary normalization. For a change of representative with the same leading nodal chain, its comparison homotopy can be chosen with zero nodal leading two-bar component, as in the strict-kernel homotopies already constructed. Thus the homotopies (13)–(14) stay compatible with (17). An arbitrary change of cyclic representative with a different leading node is not silently covered by this assertion.

This trace reads the coefficient Bockstein in its first cyclic layer. It is not a primary trace on all scalar chains, and it does not turn \(U_m\) into a boundary.

## The original degree-two source enters through its free resolution

The finite native source diagram \(\mathcal K_m\) in [the preceding comparison](selected-tate-bockstein.md#a-finite-actual-source-diagram-explains-the-next-coefficient-layer) contains

\[
bP=ba_2=\sigma,
\qquad bR_3=mP-Z,
\qquad bb_3=-ma_2,
\]
\[
\Gamma=a_2-P,
\qquad H_2(\mathcal K_m)=R/m^2R,
\qquad [Z]=-m[\Gamma].
\tag{19}
\]

The chains \(P\) and \(R_3\) include their actual old-current and old-collision components. Define the free resolution

\[
\mathcal P_{m^2}:
R\{s_3\}\xrightarrow{m^2}R\{s_2\},
\tag{20}
\]

and the explicit quasi-isomorphism onto this finite diagram by

\[
\boxed{s_2\longmapsto\Gamma,
\qquad s_3\longmapsto-m(R_3+b_3).}
\tag{21}
\]

Indeed, the differential of the second image is \(m^2\Gamma\). This use of a free resolution retains the scalar-label Tor relation. A strict map sending its torsion chain \(Z\) into a torsion-free integral bar would be zero, so replacing (20) by such a strict map would lose the needed datum.

Let \(r\in R\) be the prescribed coefficient of the critical identity in the physical linking source. The genuine finite cyclic source receives (20), shifted to the original degree, whenever

\[
\boxed{\delta^2\mid m^2r.}
\tag{22}
\]

The map is explicitly

\[
s_2\longmapsto r a_0[2],
\qquad
s_3\longmapsto
\frac{m^2r}{\delta^2}(\delta c_0-uc_1)[2].
\tag{23}
\]

The actual identity \(D(\delta c_0-uc_1)=\delta^2a_0\pmod{u^2}\) proves that this is a chain map. Its target maps to the actual physical linking category through the existing isogeny functor.

Composing (23) with (10) gives the completely explicit arithmetic comparison

\[
\boxed{
s_2\longmapsto rq\,U_m[2],
\qquad
s_3\longmapsto mrq\,\widetilde X[2]
\quad\pmod{u^2}.}
\tag{24}
\]

The differential identity follows from (3). The original \(\Gamma\) remains in degree two; the arithmetic Bockstein has degree zero and is shifted by two in (24). The degree-three current Connes transgression from the free-mixed source cone has not been substituted for either of them.

The derived image of the relation \([Z]=-m[\Gamma]\) is zero in homology, but with a specified nullhomotopy proportional to \(\widetilde X\). Its reduction modulo \(m\) is precisely the prescribed scalar Tate cycle. Thus the Tor layer is represented by connecting data, rather than discarded because its image as an ordinary torsion chain in a free target would vanish.

Equations (21), (23), and (24) form an actual comparison span on the selected free resolution. They do not map each individual old source chain to the vacuum reference. That larger old-source map, and compatibility with a root operation on its Tor kernel, remain additional requirements.

## Exact normalization condition

Write the arithmetic coefficient as

\[
\nu=\frac{\epsilon_n}{m},\qquad \epsilon_n\in R^\times,
\qquad d_n=\operatorname{rank}_R P,
\]

and keep the actual pairing ideal \(gR=QP\). The selected integral linking coefficient is

\[
r=g\nu=\epsilon_n g/m\in R,
\qquad
\mu=\nu d_n=\epsilon_n d_n/m\pmod R.
\tag{25}
\]

The secondary trace of the image of \(\Gamma\) in (24) is \(rq/m\). Hence the exact normalization condition is

\[
\boxed{rq\equiv\epsilon_n d_n\pmod{mR}.}
\tag{26}
\]

A solution \(q\in R\) exists exactly when \(\epsilon_n d_n\in rR+mR\); the integrality condition (9) must also be retained. The separate source matching condition is (22). These conditions are not replaced by equality of two modules abstractly isomorphic to \(R/m^2R\).

In the important precisely matched situation where the actual ideals give \(m\mid g\mid\delta\), condition (22) forces

\[
v_\pi(\delta)=v_\pi(g)=v_\pi(m).
\tag{27}
\]

Indeed, \(v_\pi(r)=v_\pi(g)-v_\pi(m)\), so (22) says \(2v_\pi(\delta)\le v_\pi(m)+v_\pi(g)\), and both summands are at most \(v_\pi(\delta)\). Then \(r\) and \(\delta/m\) are units, and (9), (26) have an integral solution. This supplies the stated normalized selected-resolution comparison on that lattice branch. It does not show that every target has those lattice valuations.

## What is attached and what remains

The chain map (10) attaches a genuine coupled cyclic source to the actual coefficient Bockstein of the prescribed scalar Tate cycle. The map is not just a matching of scalar values: it specifies the image of the isogeny relation, respects the cyclic differential, and is canonical under changes of integral lift by the homotopies (13)–(14). Its full deck component is retained in (4).

The first old nodal scalar jet of this arithmetic class now has an actual global representative in [the old-node construction](old-node-cyclic-bockstein.md). The [physical finite-mode curvature](finite-mode-curvature.md) supplies an actual state-product realization of its divided nodal two-form. Neither result alone identifies all old-current terms or the creation-arrow transition with the prescribed native coordinate motion.

The missing universal comparison is therefore still material: extend the selected resolution span to the native old and root diagrams, match the full deck class rather than only its node, and control any additional physical boundaries in the coupled target while retaining the secondary trace. A relation annihilating that trace would then be arithmetic information. The present map retains the obstruction \(\mu\); it does not prove it zero.
