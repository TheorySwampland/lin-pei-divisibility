# Global old Tate first jet

Research date: 2026-10-25. The [entry](../ENTRY.md) was reread in full for the continuation from `0049917`. The full arithmetic deck class now has an actual global old scalar comparison through the first cyclic jet, after the integral lift correction in [the deck Bockstein layer](tate-deck-bockstein-layer.md). The comparison retains the deck homotopy and extends across the smoothing node. Its global old form generally differs from the polynomial deformation previously chosen in [the old-node construction](old-node-cyclic-bockstein.md). At order three the difference is already nonzero in the first sewing coefficient modulo three. Thus a specified sewing correction to that old source is necessary; agreement at the node alone is insufficient.

The result is a scalar comparison through a finite cyclic jet. The [absolute parameter construction](absolute-marked-parameter.md) supplies its actual marked-parameter operation on any supplied old state cycle. It does not, by itself, identify the complete state-labelled old source or its root operation.

## The full old-cover input

Put \(K=R[[Q]]\), with all scalar differentials relative to \(K\). Let \(m\in\{2,3,4\}\). The preceding deck calculation constructs an integral lift \(\widetilde F_m\) of the prescribed modulo-\(m\) coefficient cycle and an integral lift \(\widetilde P_m\) of its specified deck primitive. Its leading function \(f_m^\sharp\) satisfies

\[
(T-1)f_m^\sharp=-1,
\qquad f_m^\sharp(z,0)=-e^m,
\qquad e=-\frac1{z-1}.
\tag{1}
\]

The following pair is an actual old-cover negative cyclic cycle of degree one:

\[
Z_m=\frac{D\widetilde F_m}{mu},
\qquad K_m=\frac{(T-1)\widetilde F_m+1+D\widetilde P_m}{mu},
\tag{2}
\]
\[
DZ_m=0,
\qquad (T-1)Z_m=DK_m.
\tag{3}
\]

Here \(D=b+uB\), \(|u|=-2\), and both divisions in (2) take place in their indicated images in coefficient-flat chain modules. In particular, the zero cyclic coefficient of the second numerator is exactly zero. The full coefficient Bockstein is

\[
\boxed{U_m=u\bigl(Z_m\star\chi(t),K_m\star\chi(t)\bigr).}
\tag{4}
\]

This is the entire scalar deck pair. Its second component has not been replaced by a nodal form.

Write \(Z_m=z_1+uz_3+\cdots\). Its leading Hochschild one-form on the cover is

\[
\boxed{\beta_m=\frac1m d f_m^\sharp.}
\tag{5}
\]

The terms \(b\widetilde F_{m,2}\) disappear under the integral one-form identification of \(HH_1\). Equation (5) is an equality in that identification, not a division of an arbitrary rational differential after passage to a generic fiber.

## Regularity at the actual smoothing node

Use the standard unfolded integral Tate curve before taking its deck quotient. Its formal node charts have the form

\[
\mathcal V=\operatorname{Spf}K\langle a,b\rangle/(ab-Q).
\tag{6}
\]

On the overlap with the Laurent cover chart one may take \(a=z\), \(b=Q/z\). The translates of these charts form the infinite chain whose formal deck quotient is the Tate curve. The integral construction over \(\mathbb Z[[Q]]\), including the finite-thickening quotients, is described in [Candelori's thesis, pp. 65–66](https://www.math.mcgill.ca/darmon/theses/candelori/PhDthesis.pdf). Only this chart construction is used here; no generic-fiber descent of integral chains is assumed.

Every elementary substitution entering (2) extends over (6). Indeed,

\[
Q^sz=Q^s a,
\qquad Q^s/z=Q^{s-1}b\quad(s\ge1).
\tag{7}
\]

The elementary bars are polynomial in \((x-1)^{-1}\). After (7), they are regular near \(a=b=0\); their possible poles are at the permitted translates of the old main mark. The same holds for the one-sided correction in the deck Bockstein layer. Its summands are polynomials in \((Q^sa-1)^{-1}\), and the positive-index terms converge in the \(Q\)-adic topology. On a node chart the term with \(s=1\) in the second series is a function of \(b\), rather than an illicit specialization of \(Q/z\) to zero.

Consequently all equations defining (2) remain equations of actual completed normalized bars over the node chart. Its normal monomials \(1,a^i,b^j\), with \(i,j\ge1\), give a completed free \(K\)-module presentation; the constant summand splits before normalization. The normalized bar coefficient modules are therefore \(R\)-flat, so the coefficient division by \(m\) is still valid there. In particular,

\[
bz_3+Bz_1=0
\tag{8}
\]

holds across the smoothing node, not only after inverting \(a\) or normalizing the special fiber.

The function identity in (1) makes (5) invariant under the actual deck transition. Since the quotient chart map is locally an isomorphism in the formal étale topology, ordinary descent of Kähler differentials gives a global integral one-form

\[
\beta_m\in\Omega^1_{\mathcal O_Q/K}.
\tag{9}
\]

This use of descent concerns a quasi-coherent module and the explicitly regular local forms. It does not assert that the original completed cover-bar complex is automatically quasi-isomorphic to the global bar complex.

## The global first cyclic filling

The old affine Tate algebra is the completed hypersurface

\[
A=\mathcal O_Q
=K[x,y]/(F),
\qquad F=y^2-xy-x^3-a_4x-a_6,
\tag{10}
\]

where

\[
a_4=-5S_3,
\quad a_6=-\frac{5S_3+7S_5}{12},
\quad S_j=\sum_{r\ge1}\frac{r^jQ^r}{1-Q^r}.
\tag{11}
\]

The relation is monic in \(y\), so the normal monomials \(x^i,yx^i\) give the corresponding completed flat coefficient presentation for its global normalized bars. The Hochschild calculation below is over the full \(Q\)-adic base \(K\). It is not obtained by asserting the same gradient regularity after a non-flat truncation \(Q^N=0\).

Let \(J=(F_x,F_y)\). The integral completed Jacobian calculation in the old-node note gives

\[
A/J\cong R,
\qquad Q=x=y=0\text{ in }A/J.
\tag{12}
\]

The two gradients form a regular sequence in \(A\). Indeed, \(A\) is a Cohen–Macaulay hypersurface of dimension three over the coefficient DVR, and (12) gives height two for \(J\). Equivalently this can be checked near the only singular special-fiber point using (6), where the two gradients are \(b,a\); away from that point one gradient is a unit locally.

There is a small integral Hochschild calculation which makes the required cyclic filling precise. The completed diagonal Tate resolution, after tensoring with \(A\), has the complex

\[
\mathcal H=A\otimes\Lambda(\xi_x,\xi_y)\otimes\Gamma(\tau),
\qquad |\xi_x|=|\xi_y|=1,\quad |\tau|=2,
\tag{13}
\]
\[
b\xi_x=b\xi_y=0,
\qquad b\tau=F_x\xi_x+F_y\xi_y.
\]

The divided powers in (13) introduce no factorial denominators. Regularity of the gradient sequence gives

\[
HH_1(A/K)=\Omega^1_{A/K},
\quad HH_2(A/K)=\Omega^2_{A/K}=A/J,
\quad HH_{2r+1}(A/K)=0\ (r\ge1).
\tag{14}
\]

For example, the extra degree-two generator \(\tau\) has no cycle coefficient annihilating both gradients, while the boundaries of \(\xi_x\tau,\xi_y\tau\) quotient the exterior generator by \(J\). The degree-three calculation is the first Koszul syzygy calculation for that regular sequence. These computations hold for continuous bars by the same finite free resolution in each homological degree.

Under (14), the Connes map on \(HH_1\) is the ordinary exterior derivative. One can see it directly from \(B(c|d)=1|c|d-1|d|c\) and the antisymmetric Koszul generator. This identification has no division by two.

The same calculation on the semistable chart (6) gives \(HH_2=\Omega^2\). Therefore (8) implies \(d\beta_m=0\) on that chart. On the smooth part it is immediate; faithfully flat local detection of the quasi-coherent module \(\Omega^2\) now gives

\[
\boxed{d\beta_m=0\quad\text{in }\Omega^2_{A/K}.}
\tag{15}
\]

Choose a global one-bar \(c_{m,1}\) representing \(\beta_m\). Equations (14)–(15) give an integral completed bar \(c_{m,3}\) with

\[
bc_{m,3}=-Bc_{m,1}.
\]

Thus there is an actual global old first cyclic jet

\[
\boxed{\mathcal Z_m=c_{m,1}+uc_{m,3},\qquad D\mathcal Z_m=0\pmod{u^2}.}
\tag{16}
\]

The construction fixes its full leading global form (5). It is not obtained by extending the nodal polynomial with unchanged coefficients.

## Comparison with the full cover jet

Refine the actual Tate cover by the semistable charts (6) and their smooth Laurent overlaps. The latter have one relative coordinate over \(K\), so their continuous Hochschild groups vanish in degrees at least two. On a semistable chart, (14) gives the degree-three vanishing needed below. All fillings are taken over these actual charts and their transition maps; no substitution \(z\mapsto Qz\) on an arbitrary naive completed Laurent ring is postulated.

The one-bar components of \(\mathcal Z_m\) and \(Z_m\) have the same one-form on every chart. Hence their difference is a Hochschild boundary, filled locally by degree-two bars. After those fillings, the remaining leading deck discrepancy is a degree-two Hochschild cycle on the smooth overlap. Its Hochschild group is zero, so a degree-three overlap bar fills it. This retains the supplied component \(K_{m,2}\).

After the leading comparison has been removed, the coefficient of \(u\) in the scalar difference is a degree-three Hochschild cycle on each chart. It is filled by degree-four bars using (14), or the smooth one-coordinate calculation. The remaining deck discrepancy is a degree-four cycle on the smooth overlap and is filled by a degree-five bar. Thus, in the refined actual deck diagram, there is an integral homotopy \(H_m\) of total degree two with

\[
\boxed{
i\mathcal Z_m-(Z_m,K_m)=D_{\mathrm{deck}}H_m\pmod{u^2}.
}
\tag{17}
\]

In the two-term deck notation its displayed pieces are degree-two/four chart bars and degree-three/five transition bars. Equation (17) includes the first two cyclic coefficients of the transition component, rather than only the equality of leading forms.

Adjoin the actual marked-parameter algebra \(S=K[t,t^{-1},(t-1)^{-1}]\), but continue taking bars relative to \(K\). The integral cyclic product gives

\[
\mathcal Y_m=\mathcal Z_m\star\chi(t),
\qquad |\mathcal Y_m|=2,
\qquad D\mathcal Y_m=0\pmod{u^2}.
\tag{18}
\]

Multiplying (17) by \(\chi(t)\) proves

\[
\boxed{
i\mathcal Y_m-
\bigl(Z_m\star\chi(t),K_m\star\chi(t)\bigr)
=D_{\mathrm{deck}}(H_m\star\chi(t))\pmod{u^2}.
}
\tag{19}
\]

Consequently \(u\mathcal Y_m\) compares to the full arithmetic class \(U_m\) through the corresponding two positive cyclic coefficients, that is modulo \(u^3\), with the displayed global old term and transition homotopy retained. Restriction to the earlier first arithmetic jet modulo \(u^2\) is immediate.

The first-jet calculation (16) alone does not give a full infinite global negative cyclic lift. The next possible obstruction lies in \(HH_4(A/K)\cong R\), which does not vanish. The subsequent [full continuation](global-old-tate-continuation.md) resolves this issue: node completion detects every even obstruction, and the full local lift makes it exact there. Its integral global filler and the extended comparison are constructed inductively.

## The exact nodal match

The normalization of the specialization of (5) is

\[
\beta_m|_{Q=0}\longmapsto-e^{m-1}de.
\tag{20}
\]

There is no remaining closed torsion ambiguity in this one-form. For the old node \(A_0=R[x,y]/(y^2-xy-x^3)\), the kernel of

\[
\Omega^1_{A_0/R}\longrightarrow R[e]de
\]

is the node-supported free \(R\)-line generated by the \(\kappa\) of the old-node note. Its derivative is \(-dx\wedge dy\), a generator of \(\Omega^2_{A_0/R}\). This can also be checked on the split-node chart \(ab=0\): the torsion generator \(a\,db=-b\,da\) differentiates to \(da\wedge db\), with unit coefficient. Completion at the node detects this finite supported module.

Both sides below are closed and have normalization (20). Therefore

\[
\boxed{\beta_m|_{Q=0}=-\overline\omega_{m-1}.}
\tag{21}
\]

This is equality in the actual global nodal Kähler module. After normalization, the established higher Hochschild vanishing supplies the comparison with the preceding nodal cyclic jet. In particular (18) has the same strict branch normalization and nodal detector as the earlier old scalar construction. No uniqueness of the higher bar filler inside the singular global nodal algebra is inferred from the equality of one-forms.

## A nonzero sewing correction to the earlier polynomial jet

Let \(\varpi=dz/z\), used as the invariant dualizing differential. In the Weierstrass coordinates,

\[
z\partial_zx=2y-x,
\qquad z\partial_zy=y+3x^2+a_4,
\qquad P=x+2S_1,
\qquad Y=-y-S_1.
\tag{22}
\]

The notation \(f\varpi\) below denotes a Kähler form when \(f\in J\). It is not a claim that \(\varpi\) itself is a Kähler differential at the node. The map

\[
\Omega^1_{A/K}\hookrightarrow A\varpi,
\qquad dx\mapsto(2y-x)\varpi,
\quad dy\mapsto(y+3x^2+a_4)\varpi
\tag{23}
\]

is injective by the same gradient regular-sequence calculation, with image \(J\varpi\).

The exact leading functions \(f_2^\sharp=Z-1-P\) and \(f_3^\sharp=Z-1+Y-P\) now give

\[
\beta_2=(-y-S_1)\varpi,
\qquad
\beta_3=(-y-x^2+c_3)\varpi,
\quad c_3=\frac{5S_3-2S_1}{3}\in K.
\tag{24}
\]

Integrality of \(c_3\) follows coefficientwise from \(5r^3-2r\equiv0\pmod3\). The coefficients in (24) belong to \(J\), since their images in (12) vanish.

The old-node note instead used the fixed polynomials \(-\overline\omega_1(x,y)\) and \(-\overline\omega_2(x,y)\) on the Tate deformation. Let

\[
\Delta_m=\beta_m+\overline\omega_{m-1}(x,y).
\tag{25}
\]

These are closed global forms divisible by \(Q\), but are not generally zero. Substituting the explicit old polynomial coefficients into (23), and reducing \(y^2\) by (10), gives the exact identities

\[
\boxed{
\begin{aligned}
\Delta_2={}&\bigl[a_4(120x^2-12x+6y+1)
+a_6(180x-6)-S_1\bigr]\varpi,\\
\Delta_3={}&\bigl[a_4(80x^2-8x+4y+1)
+a_6(120x-4)+c_3\bigr]\varpi.
\end{aligned}}
\tag{26}
\]

For example, the coefficients of \(\overline\omega_2\) are

\[
(-16x^2+60xy+2x-4y)\,dx
+(-40x^2-4x+4y+1)\,dy,
\]

which give the second line of (26) directly. Thus these formulas do not rely on a numerical sewing check.

Using \(a_4=-5Q+O(Q^2)\), \(a_6=-Q+O(Q^2)\), \(S_1=Q+O(Q^2)\), and \(c_3=Q+O(Q^2)\), one obtains

\[
\Delta_2=-30Q(20x^2+4x+y)\varpi+O(Q^2),
\]
\[
\boxed{\Delta_3=-20Q(20x^2+4x+y)\varpi+O(Q^2).}
\tag{27}
\]

On the normalization of the coefficient of \(Q\), \(x=e^2-e\), \(y=ex\), and \(\varpi=de/x\). Reducing the second formula modulo three therefore gives

\[
\boxed{\Delta_3=Q(2e^2-e+1)de+O(Q^2)\pmod3.}
\tag{28}
\]

It is nonzero. Consequently the old fixed-polynomial Tate jet and the matched arithmetic jet are not homotopic even in their leading scalar Hochschild component over \(R/3R\). After adjoining the absolute parameter, their two-form difference is \(\Delta_3\wedge d\log t\), again nonzero on the smooth two-coordinate cover chart. A higher cyclic or deck homotopy cannot repair a nonzero scalar Hochschild component.

Equation (16), with its leading form fixed by (5), supplies the required corrected global old source. The preceding polynomial choice remains valid as a global old cycle with the correct node; it simply represents a different Tate class. At order two the integral correction in (26) is also nonzero, although its displayed leading discrepancy vanishes modulo two. No uniform conclusion for the higher cyclic difference is inferred from that congruence.

## Attachment and remaining scope

The [absolute marked-parameter comparison](absolute-marked-parameter.md) realizes the logarithmic product in (18) by actual absolute old-source bars. Its connection sequence has connecting map \(u\nabla_t\), and its old inclusion is horizontal for the native coordinate connection. Thus the scalar global construction supplies the exact old first jet to which that operation can be applied; the marked differential \(dt/t\) is retained as a chain direction.

The [colored coefficient comparison](colored-coefficient-connecting-map.md) can tensor the full class (4) with its actual canonical reference coefficient and preserve the original degree-two source through its free resolution. That coefficient construction retains the selected phase. It does not turn (18) into an arithmetic boundary or furnish a lift into every native one-color square-zero mixed model.

The scalar full-deck first-jet comparison is given by (17)–(19), and the [continuation](global-old-tate-continuation.md) supplies its compatible higher global fillers through every cyclic order. The prescribed native old-current comparison must still accept the sewing correction (25), rather than only its node; the state/color/root maps must preserve those choices and the actual parameter connection.
