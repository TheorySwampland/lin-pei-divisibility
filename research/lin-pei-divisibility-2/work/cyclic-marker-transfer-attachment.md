# Cyclic marker transfer attachment

Research date: 2026-10-27. The [entry](../ENTRY.md) was reread in full and the current status inspected for the continuation of batch 39. This note constructs the finite cyclic distribution diagram, its exact root-change and unit-splitting homotopies, and the induced action on the unary comparison class and its modulo-four Tor. It also evaluates the only nonzero cyclically invariant augmentation direction at the three-moving-field degree of \(\Omega\).

That invariant direction reads all marker positions. It still gives the same unit value on the actual four-field marker-transfer boundary. Thus changing only the marker functional does not extend the scalar detector across that boundary. The actual root state domain, its free coefficient resolution, and the nonhorizontal geometric unit kernel remain separate data. No Connes operator on the full native state-labelled complex is asserted.

## The root-inclusive distribution diagram

Keep the actual Hopf algebra

\[
\mathscr H=S_t[\mathsf d,\mathsf h]/
(\mathsf d^2-\mathsf d-2\mathsf h),
\qquad
S_t=R[t,t^{-1},(t-1)^{-1}][[Q]],
\]

\[
\Delta\mathsf d=\mathsf d\otimes1+1\otimes\mathsf d,
\qquad
\Delta\mathsf h=\mathsf h\otimes1+1\otimes\mathsf h+
\mathsf d\otimes\mathsf d,
\qquad
\varepsilon(\mathsf d)=\varepsilon(\mathsf h)=0.
\tag{1}
\]

The [actual current transport](second-distribution-current-transport.md) supplies its actions \(N_i,H_i\), its antipode, and the full kernel product rule. At \(r\) moving fields introduce a separate **coefficient-root factor** numbered zero:

\[
\widetilde{\mathscr D}_r=\mathscr H^{\otimes(r+1)},
\qquad
\widetilde{\mathscr P}_r
=S_t[\mathsf d_0,\ldots,\mathsf d_r].
\tag{2}
\]

There is a literal finite cyclic diagram of augmented algebras:

* \(\epsilon_i\) augments and deletes factor \(i\). For an oriented adjacent residue this is the factor of the integrated first input; the next factor is retained.
* \(\Delta_i\) replaces factor \(i\) by its two coproduct factors.
* \(\rho_r\) cyclically permutes all \(r+1\) factors, including zero.

The two counit laws give the two adjacent unit identities; coassociativity gives the repeated-insertion identities; permutation gives the cyclic face identities and \(\rho_r^{r+1}=1\). All maps preserve the ordinary subalgebras. Applying the normalized unary bar functor with its trivial coefficient, then the cone of the ordinary inclusion, therefore gives a cyclic object of unary complexes on this explicitly specified distribution carrier. This construction has no state-product or geometric unit hidden in it.

The action on zero is essential. A rotation of only moving markers that sends a marker to the coefficient root and then augments it cannot be invertible: its \((r+1)\)-fold composite would still kill that marker. The residue augmentation of a removed field is not a cyclic root-transport rule.

For nonconstant actual sections, these algebra maps define semilinear bar maps only when the corresponding state and kernel maps have the required module covariance. The following identities specify the distribution part of that covariance and retain its source terms; they do not supply a missing native state map.

## The root term before diagonal reduction

Put

\[
s=\sum_{i=1}^r\mathsf d_i,\qquad
q=\mathsf d_0s+\sum_{1\le i<j\le r}\mathsf d_i\mathsf d_j.
\]

The total distributions are

\[
\mathsf d_{\mathrm{tot}}=\mathsf d_0+s,
\qquad
\mathsf h_{\mathrm{tot}}
=\mathsf h_0+\sum_{i=1}^r\mathsf h_i+q.
\tag{3}
\]

For any augmentation element \(x\), use the actual unary-cone chain

\[
\mathsf u_x(a)=(a[x],-xa).
\tag{4}
\]

It is a cycle. If \(p\) belongs to the ordinary augmentation ideal, the genuine shifted ordinary bar

\[
\mathsf t_p(a)=(0,a[p])
\]

has

\[
\boxed{\partial_{\mathrm u}\mathsf t_p(a)=\mathsf u_p(a).}
\tag{5}
\]

Thus (3) gives the exact, unreduced root identity

\[
\boxed{
\mathsf u_0(a)+\sum_{i=1}^r\mathsf u_i(a)
-\mathsf u_{\mathrm{tot}}(a)
=-\partial_{\mathrm u}\mathsf t_q(a).
}
\tag{6}
\]

The total-distribution cycle is still present in (6). Dropping it requires a specified diagonal comparison. In particular, the fact that the coefficient state is the vacuum does not make its normalized configuration kernel horizontal.

This identity applies to the complete cone chains, including their ordinary-source entries. It is not an equality obtained by keeping only the target symbols \(a[\mathsf h_i]\).

## An explicit cyclic root chart

For a finite algebraic root chart, take the simultaneous augmentation fibre of the total distribution algebra:

\[
\mathscr D_r^{\mathrm{root}}
=\widetilde{\mathscr D}_r/
(\mathsf d_{\mathrm{tot}},\mathsf h_{\mathrm{tot}}).
\tag{7}
\]

The remaining \(r\) factors give an integral presentation of this algebra. Indeed, writing

\[
p_r=s+\sum_{1\le i<j\le r}\mathsf d_i\mathsf d_j,
\]

the eliminated root symbols are exactly

\[
\boxed{
\mathsf d_0=-s,\qquad
\mathsf h_0=\sum_{i=1}^r\mathsf h_i+p_r.
}
\tag{8}
\]

To verify the second formula, substitute \(\mathsf d_0=-s\) in (3), and use
\(s^2=s+2\sum_i\mathsf h_i+2\sum_{i<j}\mathsf d_i\mathsf d_j\).
There is no division by two.

Let \(\tau_r\) be the cyclic factor permutation expressed in this chart, oriented so that \(i\) goes to \(i+1\). Then

\[
\boxed{
\begin{aligned}
\tau_r(\mathsf d_i)&=\mathsf d_{i+1},
&\tau_r(\mathsf h_i)&=\mathsf h_{i+1}
&& (i<r),\\
\tau_r(\mathsf d_r)&=-s,
&\tau_r(\mathsf h_r)&=\sum_{i=1}^r\mathsf h_i+p_r.
\end{aligned}}
\tag{9}
\]

These are augmented algebra automorphisms preserving the ordinary subalgebra, and \(\tau_r^{r+1}=1\). The assertion follows already from cyclic permutation before eliminating factor zero. The maps in the preceding section preserve the total augmentation fibre as well. The author also checked the new substitutions at \(r=3,4\) by exact polynomial reduction, including every quadratic relation and the fourth or fifth iterate.

Equation (7) is the **specified distribution-algebra fibre**, not an assertion that the actual coefficient module has zero total action. On a native module the diagonal bar, its comparison class in (6), and any coefficient-root connection must be retained until an actual reduction is supplied. No integral contraction of those modules is inferred from this algebra presentation.

## Exact transport of the unary comparison and its Tor

Use the universal cycles from [the collision attachment](second-distribution-collision-attachment.md):

\[
\mathsf u_i(a)=(a[\mathsf h_i],-H_i a),
\]

\[
\mathsf k_i(a)
=(a[\mathsf d_i|\mathsf d_i],((1-N_i)a)[\mathsf d_i]),
\qquad
\partial_{\mathrm u}\mathsf k_i(a)=-2\mathsf u_i(a).
\tag{10}
\]

The following formulas are literal in the root chart (7). If the coefficient is transported by a semilinear root map, \(a\) denotes the transported coefficient in that chart.

Set

\[
\mathsf t_r(a)=(0,a[p_r]),
\]

\[
\mathsf s_r(a)=
\left(
0,\sum_{i<j}
\bigl(a[\mathsf d_i|\mathsf d_j]
      +a[\mathsf d_j|\mathsf d_i]\bigr)
\right).
\tag{11}
\]

The source bars in \(\mathsf t_r,\mathsf s_r\) have ordinary bar degrees one and two, respectively. Direct substitution in (9) gives

\[
\boxed{
\begin{aligned}
\tau_r\mathsf u_r(a)
&=\sum_{i=1}^r\mathsf u_i(a)
  +\partial_{\mathrm u}\mathsf t_r(a),\\
\tau_r\mathsf k_r(a)
&=\sum_{i=1}^r\mathsf k_i(a)
  -2\mathsf t_r(a)
  +\partial_{\mathrm u}\mathsf s_r(a).
\end{aligned}}
\tag{12}
\]

All mixed bars are present. More explicitly, the transported \(\mathsf k\)-chain before using the homotopy is

\[
\boxed{
\tau_r\mathsf k_r(a)
=\left(
\sum_{i,j}a[\mathsf d_i|\mathsf d_j],
-\bigl((1+\sum_iN_i)a\bigr)[s]
\right).
}
\tag{13}
\]

For verification, the ordinary differential of the source in \(\mathsf s_r\) is

\[
\sum_{i\ne j}(N_i a)[\mathsf d_j]
-2a\left[\sum_{i<j}\mathsf d_i\mathsf d_j\right].
\tag{14}
\]

The minus sign on the shifted ordinary differential, together with
\(-2a[p_r]\), yields exactly the ordinary component in (13). This proves (12) for nonconstant coefficients as well as for the constant unary corner whenever the displayed semilinear root chart is supplied.

Modulo four the original constant unary Tor cycle is \(2\mathsf k_i\). Formula (12) gives its precise transport:

\[
\boxed{
2\tau_r\mathsf k_r
=\sum_{i=1}^r2\mathsf k_i
+\partial_{\mathrm u}(2\mathsf s_r)
\pmod4.
}
\tag{15}
\]

The mixed-bar homotopy in (15) cannot be replaced by an unqualified equality of representatives. Before taking modulo four, the additional term is exactly \(-4\mathsf t_r\).

## The invariant marker direction at the degree of \(\Omega\)

Let \(k=S_t/2S_t\). Relative augmentation derivations on the chart (7) kill every ordinary \(\mathsf d_i\), and are determined by

\[
\chi(\mathsf h_i)=c_i\in k.
\]

The first \(r-1\) formulas in (9) force all \(c_i\) to equal \(c\) for a \(\tau_r\)-invariant derivation. The last formula then requires

\[
\boxed{(r-1)c=0.}
\tag{16}
\]

Equivalently, in the root-inclusive chart the same value must be assigned to every one of the \(r+1\) markers, and its value on
\(\mathsf h_{\mathrm{tot}}\) is \((r+1)c\). These are the same condition in characteristic two.

At the three-moving-field degree of the root cycle, the nonzero invariant direction is therefore

\[
\boxed{
\chi_\Sigma=\chi_1+\chi_2+\chi_3,\qquad
\chi_\Sigma(\mathsf h_i)=1\quad(i=1,2,3).
}
\tag{17}
\]

It retains the original value one on \(\mathsf h_3\). The single-position derivation \(\chi_3\) is not invariant. Its four cyclic translates have coefficient vectors

\[
(0,0,1),\quad(0,1,1),\quad(1,1,0),\quad(1,0,0).
\tag{18}
\]

Their sum is zero. Thus an integral cyclic norm of the original single-position functional does not produce (17). No division by the orbit length is available.

At four moving fields condition (16) instead forces \(c=0\). This is a statement about the relative unary augmentation direction, not a vanishing theorem for the full state-labelled cyclic complex.

Keep the scalar coefficient residue

\[
\ell(F)=\operatorname{CT}_x
\operatorname{Res}_{y=1}\operatorname{Res}_{z=1}
F(x,y,z)\,\frac{dz}{z}\frac{dy}{y},
\]

and replace only its marker factor by (17):

\[
\Phi_\Sigma(a[\xi])=\ell(a)\chi_\Sigma(\xi).
\tag{19}
\]

As before, this is supported on the scalar labels \((e,e,\epsilon\mathbf1)\) with vacuum coefficients and is zero on the other state components. The [actual four-field chain](four-field-marker-transfer.md) is

\[
\mathcal A=(e,e,\epsilon\omega/\kappa,\omega;\
H(y)H(w)Y(z)),
\qquad
\mathcal U=\mathsf u_4(\mathcal A).
\]

Its only scalar-supported face is still

\[
-\mathsf u_3(\mathcal S),\qquad
\mathcal S=(e,e,\epsilon\mathbf1;\
H(y)Y(z)\mathscr L H(z)).
\]

That face carries \(\mathsf h_3\), on which (17) has value one. Every other support test in the four-field calculation is unchanged. Consequently

\[
\boxed{
\Phi_\Sigma(\partial\mathcal U)
=\overline{\zeta(t,Q)},\qquad
\overline{\zeta(t,0)}=\frac{t^2}{(t-1)^4}\in k^\times.
}
\tag{20}
\]

This is an actual boundary test, independent of whether the algebraic root chart has been realized on every native state. Making the marker factor invariant cannot repair the full-state zero extension.

The companion [full-state correction](full-state-marker-correction.md) supplies a genuine pointed nodal coefficient correction for a marker in the final moving position. Its earlier-marker test has the same unit obstruction with the retained main stress-creation face. Formula (20) and that orientation test require root, diagonal or source data beyond an assignment of the same coefficient correlation to each moving marker. The formulas here specify those additional distribution directions; they do not assert that the required state-dependent cancellation has been constructed.

## Canonical unit splitting retains two marker terms

The counit face law forces care even before a coefficient root moves. Suppose a constant unit is inserted beside a field \(a\). A prescription that merely inserts an unmarked unit makes one adjacent face wrong: the face fusing the marked \(a\) into that unit augments the marker instead of returning it.

The canonical Hopf insertion replaces the old distribution by

\[
\boxed{
\mathsf d\longmapsto\mathsf d_L+\mathsf d_R,\qquad
\mathsf h\longmapsto\mathsf h_L+\mathsf h_R+
\mathsf d_L\mathsf d_R.
}
\tag{21}
\]

Either adjacent augmentation now returns the original distribution by the two counit laws. For a constant unit with constant insertion coefficient, its \(N,H\) actions vanish, so (21) also has the required module action. This is a construction, not a uniqueness claim for all possible insertion maps.

Put

\[
q_{LR}=\mathsf d_L\mathsf d_R,\qquad
\mathsf t_{LR}(a)=(0,a[q_{LR}]),
\]

\[
\mathsf s_{LR}(a)
=(0,a[\mathsf d_L|\mathsf d_R]+a[\mathsf d_R|\mathsf d_L]).
\]

The complete unary-cone identities are

\[
\boxed{
\begin{aligned}
\Delta\mathsf u(a)
&=\mathsf u_L(a)+\mathsf u_R(a)
  +\partial_{\mathrm u}\mathsf t_{LR}(a),\\
\Delta\mathsf k(a)
&=\mathsf k_L(a)+\mathsf k_R(a)
  -2\mathsf t_{LR}(a)
  +\partial_{\mathrm u}\mathsf s_{LR}(a).
\end{aligned}}
\tag{22}
\]

They follow by the same source-bar calculation as (14). In particular, modulo four the Tor transport retains the boundary
\(\partial_{\mathrm u}(2\mathsf s_{LR})\).

These are distribution and state-bar unit identities. An actual geometric unit insertion additionally needs a configuration kernel with the stipulated residue faces. A constant coefficient has no such moving-diagonal residue. The previous [ternary unit calculation](colored-ternary-unit-rotation.md#every-unit-placement) also shows that the supplied Cauchy insertion has extra marked faces whose sum cancels the proposed unit-removal face. Formula (21) does not erase those geometric terms.

## The geometric insertion has an explicit root return

This distinction is visible in the actual normalized kernel

\[
K_t(x,y)=Z(x/y)-Z(x)+Z(y)-Z(t),
\qquad P(z)=-D_zZ(z).
\]

If a proposed insertion multiplies a section \(a(y)\) by \(K_t(x,y)\), the simultaneous first derivative is

\[
\boxed{(D_x+D_y)K_t=P(x)-P(y).}
\tag{23}
\]

Let \(D_\Sigma=D_x+D_y\), and let \(\delta_{2,\Sigma}\) denote its integral second Hasse coefficient. With a constant unit in the first state slot, the Hopf action gives the exact insertion defects

\[
\boxed{
\begin{aligned}
N_\Sigma(K_ta)-K_tNa
&=(P(x)-P(y))a,\\
H_\Sigma(K_ta)-K_tHa
&=(\delta_{2,\Sigma}K_t)a
 +(P(x)-P(y))Na.
\end{aligned}}
\tag{24}
\]

Both returns are retained. In particular, the second line is not determined by the first derivative alone.

The missing scalar root direction can be displayed without changing any state lattice. Temporarily keep the main marked coordinate \(\rho\) explicit:

\[
\widehat K(\rho;x,y,t)
=Z(x/y)-Z(x/\rho)+Z(y/\rho)-Z(t/\rho).
\]

At \(\rho=1\),

\[
D_\rho\widehat K=-P(x)+P(y)-P(t),
\qquad
D_tK_t=P(t).
\tag{25}
\]

Therefore

\[
\boxed{
(D_\rho+D_x+D_y+D_t)\widehat K=0.
}
\tag{26}
\]

Equations (25)–(26) are actual scalar-kernel identities. They explain which root and auxiliary-coordinate terms compensate (23). Full state transport must still include its original current frames, weight operators and translations; (26) is not a Ward quotient of those modules.

The four-field kernel has an equally explicit root coefficient. Put
\(H_{\rho,t}(z)=Z(z/t)-Z(z/\rho)\) and

\[
\widehat F_{\mathcal A}
=H_{\rho,t}(y)H_{\rho,t}(w)Y(z/\rho).
\]

Then its scalar root derivative at \(\rho=1\) is

\[
\boxed{
D_\rho\widehat F_{\mathcal A}
=-P(y)H(w)Y(z)-H(y)P(w)Y(z)
 -H(y)H(w)DY(z).
}
\tag{27}
\]

Thus the vacuum coefficient at the root does not justify setting the root distribution on the configuration coefficient to zero. Its second root action is its actual Hasse derivative, with the corresponding mixed product terms. The root-inclusive bars in (6) and (22) have room for these terms; a native cyclic construction still has to attach them with the state and source maps.

## The native root domain and its Tor

There are two distinct state-domain restrictions.

First, the ordinary main vacuum is an allowed coefficient state, but

\[
I_0=dR\mathbf1,\qquad \mathbf1\notin I_0
\]

when \(d\) is nonunit. Rotating that coefficient vacuum into a moving field is not a map to the original ordinary input lattice. The external unit of an associative bar does not supply an allowed unit-labelled geometric current. Any enlargement by actual \(A\)-inputs must retain the original inclusion \(I\hookrightarrow A\) and its source change.

Second, the main dual coefficient is \(M=U/C\), whereas integrated and auxiliary dual labels remain free in \(U\). Keep its actual resolution

\[
Q_M=(C\xrightarrow{\iota}U).
\tag{28}
\]

A root rotation on this resolution sends both terms to the new position. It cannot move only the degree-zero lift \(U\) and discard the degree-one \(C\)-term.

For the original scalar root Tor, write \(c=dv\in C\). In
\(\operatorname{Cone}(d:Q_M\to Q_M)\), the literal cycle is

\[
\Theta=(c,-v).
\]

After root transport its full representative must be

\[
\boxed{
\Theta_i=(c_i,-v_i),\qquad
\partial c_i=dv_i,\qquad
\partial\Theta_i=0.
}
\tag{29}
\]

If the new moving position retains only its original free \(U\)-term, the incomplete proposed image has

\[
\boxed{\partial(0,-v_i)=(-dv_i,0).}
\tag{30}
\]

This is the explicit missing root-resolution term. It is nonzero before imposing any new integrated-\(C\) relation.

Adding \(Q_M\) at such a moving position provides a genuine resolution, but also makes its integrated \(C\)-label a boundary. The change is measured at that position by

\[
\operatorname{Cone}(U\hookrightarrow Q_M)\simeq C[1].
\tag{31}
\]

For example, the cone's degree-one cycle corresponding to \(c\) is
\((c,-\iota c)\). Thus retaining the comparison cone in (31), rather than silently replacing free moving \(U\) by \(M\), is necessary to retain the original lift data. The collision faces can couple these position comparison complexes; no direct-sum decomposition of the full geometric object is claimed.

Equations (12)–(15) independently retain the original unary comparison Tor. Transport of a tensor with (29) must carry both the \(c_i\)-component and the mixed ordinary bars in (13)–(15). A scalar reduction in which a product of their annihilators is zero cannot substitute for that integral chain transport.

## Source and scope

The root and unit formulas are natural for maps of the full coefficient resolutions and for the ordinary-to-second-distribution bar map. They leave the original identities

\[
b\mathscr R=d\mathcal Q-iT_{\mathrm{old}},
\qquad
\partial c=du-z
\tag{32}
\]

unchanged. The \(z\)-term, the main quotient, the free integrated and auxiliary labels, and both Tor representatives remain.

If a future actual native mixed operator \(B\) is supplied, source compatibility would in particular require

\[
b(Bc)=-d\,Bu+Bz,
\qquad
b(B\mathsf k)=2B\mathsf u
\]

for the unary convention \(\partial_{\mathrm u}\mathsf k=-2\mathsf u\). These are necessary mixed-complex identities, not presently defined native \(B\)-images. The existing associative current Connes operator does not by itself define the missing geometric root and unit maps.

The established results here are the root-inclusive cyclic distribution diagram, the root-change homotopies (12)–(15), the invariant direction (17), its unchanged actual four-field obstruction (20), the canonical unit-splitting homotopies (22), and the explicit geometric and source returns (24), (27), and (30). They identify what a cyclic extension of the pointed nodal detector must add. A full native cyclic operator, a global corrected detector for \(\Omega\), and a primitive of the original source class remain unconstructed.
