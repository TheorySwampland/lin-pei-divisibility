# Asymmetric graph character

Research date: 2026-10-28. The full [entry](../ENTRY.md) was reread during the fourteenth batch. This is an explicit integral residue-lift calculation for the graph source of the [asymmetric charged return](asymmetric-charged-index-return.md), not an audit of its VOA numerator. The derivation is by the author and awaits review. It does not assert a logarithmically smooth graph union, an integral lift of every higher pole, or a vanishing theorem for the selected index.

## Original graph and character

The original product presentation is

\[
a^3=t(t-1),\qquad y^3=x(x-1),
\]

with marked graphs

\[
\sigma_j(t,a)=\left(\frac{t}{t-1},\frac{\zeta^ja}{t-1}\right),
\qquad j=0,1,2,\quad \zeta^3=1.
\tag{1}
\]

Their original residue tuple is

\[
\boxed{\left(\zeta^{2j}r_0(t)\omega_{\mathrm{cov}}\right)_{j=0}^2,
\qquad \omega_{\mathrm{cov}}=\frac{dt}{a^2}.}
\tag{2}
\]

The involution \(\sigma_0\) commutes with the deck action and has square one. Using it to identify the second factor puts the graphs in the form \(G_j=\Gamma(\alpha^j)\), without changing their labels or the two product deck characters. The construction below is made in this standard graph presentation and transported back by that identification.

Let \(R\) contain the fixed arithmetic coefficients, and use the good equianharmonic model

\[
E:\quad Y^2=X^3+\beta X^2-X,
\qquad \beta^2=-3,
\qquad \omega=\frac{dX}{2Y}.
\tag{3}
\]

Its actual deck action is

\[
\alpha(X,Y)=\left(\zeta X+\frac{1-\zeta}{\beta},Y\right),
\qquad \alpha^*\omega=\zeta\omega.
\tag{4}
\]

The ratio \((1-\zeta)/\beta\) is integral and a unit. The sign in \(\beta^2=-3\) is essential to (3)–(4). Define

\[
W=\beta X-1,\qquad f(X)=X^3+\beta X^2-X.
\]

The two exact identities are

\[
\boxed{\alpha^*W=\zeta W,\qquad f'(X)=-W^2.}
\tag{5}
\]

The original Hodge marking is retained as

\[
\omega_{\mathrm{cov}}=\lambda\omega,
\qquad \lambda=3/u,\qquad v_3(\lambda)=\frac34.
\tag{6}
\]

In particular, \(\lambda\in R\); it is not replaced by a unit.

Write \(g_1=(\alpha,1)\), \(g_2=(1,\alpha)\). They send graph labels to \(j-1\) and \(j+1\), respectively. For pullback of a tuple \((\xi_j)\), this means

\[
(g_1^*\xi)_j=\alpha^*\xi_{j-1},\qquad
(g_2^*\xi)_j=\xi_{j+1}.
\tag{7}
\]

Since \(r_0(t)\) is deck invariant and \(\omega_{\mathrm{cov}}\) has character \(\zeta\), the tuple (2) has character \(\zeta^2\) under each of \(g_1,g_2\), exactly as required. Neither action is replaced by the diagonal action alone.

## An explicit equivariant residue lift

Put \(D=G_0+G_1+G_2\). On the affine product define

\[
\boxed{
\Omega=-\frac{W_1W_2}{Y_2-Y_1}\,\omega_1\wedge\omega_2.
}
\tag{8}
\]

Use the residue convention \(\operatorname{Res}(\xi\wedge dn/n)=\xi\), matching the original base-then-ratio ordering. The opposite convention changes (8) by one global sign only. The denominator in (8) is invariant under both product deck actions; (5) and (4) therefore give the exact character equations

\[
\boxed{g_1^*\Omega=\zeta^2\Omega,
\qquad g_2^*\Omega=\zeta^2\Omega.}
\tag{9}
\]

No averaging operator or division by three occurs.

Take the local normal equation \(n=Y_2-Y_1\). Since

\[
dY_i=f'(X_i)\omega_i=-W_i^2\omega_i,
\]

one has \(\omega_1\wedge dn=-W_2^2\omega_1\wedge\omega_2\). Thus, at the generic point of each graph,

\[
\Omega=\frac{W_1}{W_2}\,\omega_1\wedge\frac{dn}{n},
\qquad
\boxed{\operatorname{Res}_{G_j}\Omega=\zeta^{2j}\omega_1,}
\tag{10}
\]

because \(W_2=\zeta^jW_1\) there. The ratio in (10) extends as the constant \(\zeta^{2j}\) on the entire normalization of that graph, including the points where both numerator and denominator vanish.

Consequently the concrete lift of the actual tuple (2) is

\[
\boxed{
\mathcal L(r_0)=\lambda\,\pi_1^*r_0(t)\,\Omega.
}
\tag{11}
\]

It has exactly the original residue tuple and the two original characters. For every coefficient \(r_0\) that is integral on the chosen marked open set, (11) is integral there as a meromorphic two-form with simple poles along \(D\). For an arbitrary rational original coefficient, (11) keeps its original coefficient and pole divisor; the construction does not newly assert that coefficient's integral descent.

## The graph intersection and its conductor

The formula is integral also in the neighborhood where all three graph branches meet. At the origin of the good model use

\[
T=-X/Y,\qquad q=-1/Y,\qquad F(T)=\beta T-q(T).
\tag{12}
\]

The formal equation is

\[
q=T^3+\beta T^2q-Tq^2,
\]

and the exact deck identities are

\[
\alpha^jT=\zeta^jT+r_jq(T),\qquad
\alpha^jq=q,
\qquad F(\alpha^jT)=\zeta^jF(T),
\quad r_j=\frac{1-\zeta^j}{\beta}.
\tag{13}
\]

In these coordinates (8) becomes

\[
\boxed{
\Omega=-\frac{F(T_1)F(T_2)}{q(T_2)-q(T_1)}
\,\omega_1\wedge\omega_2.
}
\tag{14}
\]

The normal equation \(q(T_2)-q(T_1)\) is a unit times

\[
P(T_1,T_2)=\prod_{j=0}^2\left(T_2-\alpha^jT_1\right).
\tag{15}
\]

Thus the numerator in (14) is an element of the original integral local ring, and (14) is an integral section of the relative dualizing sheaf with the divisor \(D\) allowed as a simple pole. This statement does not require \(D\) to have normal crossings or to be logarithmically smooth over \(R\).

The actual Jacobian identity is

\[
\boxed{dq=-F(T)^2\omega.}
\tag{16}
\]

It follows from \(dq=q^2dY\), \(dY=-W^2\omega\), and \(W=F/q\). Along \(G_j\), the numerator of (14) is \(-\zeta^jF(T_1)^2\), while the relative normal Jacobian has the factor \(-\zeta^{2j}F(T_1)^2\). Their quotient is precisely the residue in (10).

In particular, the given normalization conductor \(F^2\) is present in the numerator before taking residues. It cancels the exact normal Jacobian; it is not silently inverted as a unit. The integral character lift therefore needs no additional cyclotomic factor beyond the original graph conductor and the retained Hodge factor \(\lambda\).

## Extension across the original origin boundary

Let \(O\) be the good origin, \(A_1=O\times E\), and \(A_2=E\times O\). On the proper product,

\[
\operatorname{div}(Y_2-Y_1)=D-3A_1-3A_2.
\tag{17}
\]

Let \(Z\) be the closure of the two finite zeros of \(W\), counted with their scheme multiplicity; after adjoining the already used fixed-point coordinates these are the two finite fixed sections. Then

\[
\operatorname{div}(W)=Z-2O.
\]

Consequently

\[
\operatorname{div}\left(\frac{W_1W_2}{Y_2-Y_1}\right)
=\pi_1^*Z+\pi_2^*Z+A_1+A_2-D.
\tag{18}
\]

There is no extra vertical pole: on the affine special fiber \(W\) reduces to a unit, and \(Y_2-Y_1\) is not identically zero. At \((O,O)\), (14) gives the integral local expression directly. At \(O\times(E\setminus\{O\})\), the coefficient is \(F(T_1)W_2/(1+Y_2q(T_1))\) up to its fixed sign, hence regular; the other boundary is the same. Therefore

\[
\boxed{\Omega\in H^0(E\times_RE,\omega_{E\times_RE/R}(D)).}
\tag{19}
\]

This is a global integral dualizing-form statement with the graph divisor allowed. Multiplication by \(r_0(t)\) in (11) still retains any original boundary poles of that actual coefficient.

## The original coefficient section

The same lift has a particularly simple expression in the original algebraic frame. To see that its normalization is exact, the fixed change from (3) to the original cubic model can be written

\[
a=\frac{u^2}{\beta}W,\qquad
t=\frac12+u^3Y,\qquad
u^6=\frac9{4\beta}.
\tag{20}
\]

These identities give \(a^3=t(t-1)\) and exactly \(\omega_{\mathrm{cov}}=(3/u)\omega\), with no further period or unit normalization. If \((x',a')\) denotes the second original cubic coordinate after the standard graph identification, direct substitution in (8) gives

\[
\boxed{\lambda\Omega=
\frac{dt\wedge dx'}{a\,a'\,(x'-t)}.}
\tag{21}
\]

In the actual asymmetric variables,

\[
x'=\frac{t(1-\rho)}{1-t\rho},\qquad
a'=\frac{ab}{1-t\rho},\qquad
b^3=(1-\rho)(1-t\rho).
\tag{22}
\]

The exact identities

\[
x'-t=\frac{t\rho(t-1)}{1-t\rho},\qquad
\partial_\rho x'=\frac{t(t-1)}{(1-t\rho)^2}
\]

reduce (21) to

\[
\boxed{
\eta_{\mathrm{cov}}=\lambda\Omega
=\omega_{\mathrm{cov}}\wedge\frac{d\rho}{\rho b}.
}
\tag{23}
\]

At \(\rho=0\), its three branches have \(b=\zeta^j\), so (23) has exactly the tuple (2) with \(r_0=1\).

In the original \(b^{-4}\) coefficient frame, the section for a marked base coefficient \(f\) is therefore

\[
\boxed{
\Sigma(f)=f(t)\eta_{\mathrm{cov}}
=f(t)\bigl(\rho^{-1}-(1+t)+t\rho\bigr)
\,b^{-4}\omega_{\mathrm{cov}}\wedge d\rho.
}
\tag{24}
\]

All three displayed numerator coefficients are integral in the original rational-function ring. The two lower terms are retained; \(b^3/\rho\) has not been replaced by its polar term \(\rho^{-1}\). Thus (24) is a literal coefficient section of the marked residue map, and

\[
I\operatorname{Res}_{\rho=0}\Sigma(1)=I(1)=1
\]

on its original marked branch. This does not sum the three branch residues or apply an averaged character projector.

## Exact base forms leave an ambient correction

The coefficient section (24) must not be treated as a de Rham chain map without an additional term. Define the original base operator

\[
\mathscr Lg=3t(t-1)g'+(2t-1)g.
\]

Then \(d(3ga)=(\mathscr Lg)\omega_{\mathrm{cov}}\). Put \(\theta=d\rho/(\rho b)\). The full two-variable differential gives

\[
d\theta=\frac{1-\rho}{3b^4}\,dt\wedge d\rho.
\tag{25}
\]

The product rule and \(a\,dt=t(t-1)\omega_{\mathrm{cov}}\) therefore yield the exact identity

\[
\boxed{
\Sigma(\mathscr Lg)
=d\!\left(3ga\frac{d\rho}{\rho b}\right)
-g\,t(t-1)(1-\rho)b^{-4}
\omega_{\mathrm{cov}}\wedge d\rho.
}
\tag{26}
\]

The final term has zero \(\rho=0\) residue and is integral in the original coefficient frame when \(g\) is. The denominator three in (25) has been canceled by the actual factor three in the base primitive; it is not discarded.

The same coordinate substitution (22) separates this ambient term completely:

\[
\boxed{
t(t-1)(1-\rho)b^{-4}
\omega_{\mathrm{cov}}\wedge d\rho
=\frac{dt}{a}\wedge\frac{dx'}{a'}.
}
\tag{27}
\]

For example, the inverse substitution is

\[
\rho=\frac{t-x'}{t(1-x')},\qquad
1-\rho=\frac{x'(1-t)}{t(1-x')},\qquad
b=\frac{a'(1-t)}{a(1-x')},
\]

which verifies every factor in (27). Put \(\nu=dt/a\). Its original character is \(\zeta^2\), and its exact good-frame expression is

\[
\boxed{\nu=-u\beta W\omega=u(3X+\beta)\omega.}
\tag{28}
\]

Thus (26) is an explicit comparison with \(g(t)\nu_1\wedge\nu_2\), in the original product character \((\zeta^2,\zeta^2)\).

Its good-frame normalization is also exact:

\[
\nu_1\wedge\nu_2
=u^2\beta^2W_1W_2\omega_1\wedge\omega_2
=-3u^2W_1W_2\omega_1\wedge\omega_2.
\tag{29}
\]

Thus the ambient term visibly carries a factor three in that good meromorphic frame, while its original \(b^{-4}\) numerator in (26) has no such displayed factor. This frame comparison does not transfer a divisibility assertion through the original coefficient evaluator or prove integrality of a proposed de Rham homotopy after every boundary extension.

For \(g=1\), this compact ambient class is nonzero over the characteristic-zero fraction field. The form \(\nu\) has only a double pole at the elliptic origin and has zero residue. If it were \(dF\), the rational function \(F\) would have a single simple pole and no other pole, which is impossible on a genus-one curve. Hence \([\nu]\ne0\), and Künneth gives \([\nu_1\wedge\nu_2]\ne0\).

This class survives on the actual punctured product. Indeed, first remove the three original fixed boundary points in each factor. The kernel of the resulting degree-two restriction is generated by vertical and horizontal divisor classes, which have trivial character in at least one product factor. Then remove the three now-disjoint marked graphs. Their degree-two support classes come from constants on those graphs; the diagonal deck action is trivial on this space, whereas \((\zeta^2,\zeta^2)\) restricts diagonally to \(\zeta\). Thus neither removal can kill the indicated ambient character. Here one may use the ordinary smooth-divisor residue sequence after the boundary points are removed, within its [stated hypotheses](https://stacks.math.columbia.edu/tag/0FMU); no such sequence is assumed across the original integral graph intersections.

Consequently \(\Sigma(\mathscr L1)=\Sigma(2t-1)\) represents the nonzero class \(-[\nu_1\wedge\nu_2]\) on that punctured product, although \(I(\mathscr L1)=0\). The coefficient section (24) therefore does not descend through the base elliptic evaluator quotient \(\mathcal A/\mathscr L\mathcal A\), even over the fraction field, unless the ambient correction is included.

## Consequence and remaining comparison

For the primitive geometric mark \(r_0=1\), (11) is a global integral equivariant lift with original normalized evaluator \(I(1)=1\). It is not obtained by an integral spectral projector or by dividing an averaged lift by three. Thus the existence of an integral equivariant graph-residue lift, by itself, cannot force its original selected residue to be a multiple of three.

This is a limit on that proposed geometric implication, not a VOA counterexample. The actual asymmetric VOA form has its full numerator and higher poles. Subtracting (11), equivalently (24), matches its stated simple graph-residue tuple, but leaves a zero-residue ambient term and any retained higher-pole comparison. Equations (26)–(28) exhibit a nonzero ambient term even for a base coefficient that is elliptically exact. No integral current primitive or vanishing of the actual remaining VOA terms is proved here. The original grade return, charged Gram factors, quantum phase, and selected index remain those of the asymmetric operation.
