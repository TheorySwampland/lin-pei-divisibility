# A residual genus-two boundary relation

Eleventh-batch exploration, 2026-10-28. This note gives a new arithmetic target using **all geometric genus-two Hodge sections in characteristics two and three**, including sections that do not lift to characteristic zero. It then constructs an explicit characteristic-three separating family whose actual geometric overlap detects the original selected cap in a mixed third jet. The source comparison retains the original trace and physical relative cap. No scalar genus-two evaluator on that source, and hence no proof of the selected integrality, is claimed. The new derivations await independent review.

The governing source is the [entry](../ENTRY.md) and [input convention](../input/README.md). The target remains \(12\mid nD\), where \(c=24n\) and \(D=\dim V_n\), without unitarity. The weaker selected assertion is
\[
\mathcal T_2=\frac{nD^2}{12}\in\mathbb Z.
\tag{1}
\]
The established failures of full genus-two Fourier integrality and perfect physical caps are accepted. In particular, the sections considered below are **not** asserted to be reductions of the actual characteristic-zero genus-two vacuum form.

## The new result and its scope

Let
\[
f=\Delta^nZ_V=\sum_{i=0}^n a_i A^{n-i}B^i,
\qquad A=c_4^3,\quad B=\Delta,
\qquad a_n=P_V(0)\equiv D\pmod{24}.
\tag{2}
\]
Over an algebraically closed field \(k\) of characteristic \(p=2,3\), write
\[
L=\det \pi_*\Omega^1_{\mathcal X/\mathcal A_2}
\]
for the Hodge determinant on the moduli stack \(\mathcal A_{2,k}\) of principally polarized abelian surfaces. It extends to the Igusa/Faltings–Chai toroidal compactification \(\widetilde{\mathcal A}_{2,k}\). The spaces in this note are the geometric spaces
\[
M_k^{\rm geom}(\Gamma_2;k)
=H^0(\widetilde{\mathcal A}_{2,k},L^k)
=H^0(\mathcal A_{2,k},L^k),
\tag{3}
\]
where the second equality is Koecher extension. They are not defined as reductions of a characteristic-zero Fourier lattice.

The following implications are proved below.

* If \(3\nmid n\), a geometric section \(s_3\in H^0(\mathcal A_{2,k},L^{12n})\) with ordered separating restriction \(\bar f\boxtimes\bar f\) exists **if and only if** \(a_n=0\) in \(k\), equivalently \(3\mid D\).
* If \(4\nmid n\), such a section in characteristic two exists **if and only if** \(a_n=0\) in \(k\), equivalently \(2\mid D\).
* Only these active branches are needed. Their existence would prove (1). No residual section is demanded when \(3\mid n\), respectively \(4\mid n\), where the corresponding part of (1) is automatic.

Thus the proposed residual section is not an additional all-coefficient restriction on the branches where it is needed. It is a new geometric realization of precisely the required residual condition, using a weaker arithmetic object than an integral lift of the actual complex form.

At three there is also an explicit finite comparison. On the stable family constructed below, a generator of an actual order-three curve automorphism acts on normalized deformation coordinates by
\[
\boxed{g(\alpha)=\alpha+z^2,\qquad g(z)=z.}
\tag{4}
\]
The original separating vacuum boundary has, in an invariant Hodge frame,
\[
[\alpha^2]F_0=n a_n^2\in k.
\tag{5}
\]
Consequently its obstruction to an equivariant scalar extension modulo \(z^3\) is
\[
\boxed{[\alpha z^2](gF-F)=2n a_n^2.}
\tag{6}
\]
This is a unit multiple of the reduction of the original two-marked cap. The accompanying [actual divided-current comparison](selected-supersingular-jet.md#the-geometric-mixed-jet-and-an-actual-kernel-correction) supplies a full-source representative of the same coefficient, with a genuine differentiated evaluator-kernel correction. Equation (6) is an actual curve-family overlap, rather than an imposed local Ward relation.

## The full geometric modular-form input

The primary input at three is [van der Geer, *The ring of modular forms of degree two in characteristic three*, arXiv:1912.05161v2, Theorem 1.1 and §2](https://arxiv.org/html/1912.05161v2). Its even-weight geometric ring has generators of weights \(2,10,12,14,36\). At two, [Cléry–van der Geer, *Modular forms of degree two and curves of genus two in characteristic two*, arXiv:2003.00249v2, Theorem 1.1 and §2](https://arxiv.org/html/2003.00249v2) gives the entire geometric ring with generator weights \(1,10,12,13,48\). Both papers construct these rings on the actual moduli stack and use its separating restriction sequence. Neither theorem assumes characteristic-zero liftability.

Put
\[
u=A_1A_2,\qquad
v=A_1B_2+A_2B_1,\qquad
w=B_1B_2.
\tag{7}
\]
Here the subscript labels the two ordered elliptic factors. Symmetric biforms of bidegree \((12n,12n)\) form \(k[u,v,w]_n\). This is the invariant-tensor module under interchange of the elliptic factors, not the symmetric-square quotient in characteristic two.

Let \(H_i\) be the elliptic Hasse invariant, of weight two at three and of weight one at two. Set
\[
h=H_1H_2,\qquad
\ell_3=6,\quad\ell_2=12,\qquad u=h^{\ell_p},
\qquad r_3=3,\quad r_2=4.
\tag{8}
\]
The identity for \(u\) follows from \(c_4^3=H^6\) at three and \(c_4^3=H^{12}\) at two.

After rescaling generators by nonzero constants and replacing the weight-twelve generator by an equivalent generator, their restrictions can be written as follows.

| Characteristic | Generator weight | Ordered separating restriction |
| --- | --- | --- |
| (3) | \(2,10,12,14,36\) | \(h,0,v,hw,w^3\) |
| (2) | \(1,10,12,13,48\) | \(h,0,v,hw,w^4\) |

Here is a derivation of the entries, including the normalization that matters for the image calculation. The Hasse invariant restricts multiplicatively, and the weight-ten form vanishes on the separating divisor. The reduction of Igusa's integral \(Y_{12}\) has restriction \(v\), by [Kikuta–Takemori, arXiv:1508.01610v1, §4.3](https://arxiv.org/html/1508.01610v1#S4.SS3). The geometric weight-twelve space is spanned by the Hasse power, the weight-ten form times the required Hasse power, and its stated weight-twelve generator. Therefore the latter may be replaced by the reduction of \(Y_{12}\).

The weight-fourteen, respectively weight-thirteen, generator is a cusp form. Its restriction is cuspidal on both elliptic factors. The elliptic cusp space in that weight is the one-dimensional span of \(H\Delta\), so its nonzero restriction is a multiple of \(hw\). It is nonzero because otherwise the restriction sequence in the cited primary papers would make this generator a multiple of the weight-ten form by a lower-weight Hasse power, contrary to the stated ring presentation. Normalize that multiple to one.

Finally, restricting the geometric generator relation to the separating divisor yields
\[
h^3W(\chi_{36})+(hw)^3=0\quad(p=3),
\qquad
h^4W(\chi_{48})+(hw)^4=0\quad(p=2).
\]
The boundary polynomial ring is a domain. Cancellation of \(h^3\), respectively \(h^4\), identifies the last restriction as a nonzero multiple of \(w^3\), respectively \(w^4\). Rescale the ternary generator to remove the sign. This is cancellation in an ordinary polynomial domain, not cancellation of a Hasse invariant in a torsion current module.

## The exact geometric restriction image

**Proposition.** In characteristic \(p=2,3\), the image of the geometric separating restriction at weight \(12n\) is
\[
\boxed{
W\bigl(M_{12n}^{\rm geom}(\Gamma_2;k)\bigr)
=u\,k[u,v,w]_{n-1}
\;\oplus\;
\bigoplus_{\substack{0\le i\le n\\r_p\mid i}}
k\,w^iv^{n-i}.
}
\tag{9}
\]
The displayed direct sum separates terms divisible by \(u\) from terms with \(u\)-exponent zero.

**Proof.** The full graded restriction image is generated by \(h,v,hw,w^{r_p}\). A monomial has the form
\[
h^a v^b(hw)^c(w^{r_p})^d
=h^{a+c}v^bw^{c+r_pd}.
\]
At weight \(12n\), its \(h\)-exponent is a multiple of \(\ell_p\). If that exponent is zero, then \(a=c=0\), so its \(w\)-exponent is divisible by \(r_p\). If it is positive, the monomial is divisible by \(u=h^{\ell_p}\).

Conversely, take a monomial \(u^jv^bw^i\), \(j\ge1\). Write \(i=c+r_pd\) with \(0\le c<r_p\), and take \(a=\ell_pj-c\ge0\). This gives it as a product of the displayed restriction generators. Every \(w^{r_pd}v^b\) is also in the image. This proves (9). ∎

In particular, the extra geometric forms in small characteristic do not enlarge the weight-\(12n\) separating image beyond the mod-\(p\) image supplied by the integral Witt criterion. This statement concerns the image, not surjectivity of the reduction map on the genus-two form space.

For completeness, write \(Q_f(u,v,w)=f_1f_2\). The elementary symmetric-polynomial identity already used in [genus-geometry.md](genus-geometry.md#exact-factorization-criterion) gives
\[
Q_f(0,v,w)=a_n\sum_{i=0}^n a_i w^iv^{n-i}.
\tag{10}
\]
Therefore the exact residual geometric lifting criterion is
\[
\boxed{
\bar f\boxtimes\bar f\in\operatorname{im}W
\quad\Longleftrightarrow\quad
\bar a_n\bar a_i=0\quad\text{whenever }r_p\nmid i.
}
\tag{11}
\]
If \(r_p\nmid n\), the \(i=n\) condition gives \(\bar a_n^2=0\); over the field \(k\), this is \(\bar a_n=0\). That condition also makes the entire right side of (10) zero and is sufficient by (9). This proves the exact active-branch scope stated above.

If \(r_p\mid n\), the conditions with other indices can still fail even though the corresponding factor of (1) is automatic. No universal residual-section claim is being proposed on these inactive branches.

## The superspecial value and boundary compatibility

Let \(E_0\) be a supersingular elliptic curve in characteristic two or three, and evaluate on \(E_0\times E_0\) with product polarization. At this point
\[
h=u=v=0,\qquad w=\Delta(E_0)^2\ne0.
\tag{12}
\]
Only the weight-thirty-six generator at three, respectively the weight-forty-eight generator at two, can have a nonzero value there. Thus
\[
s(E_0\times E_0)=0
\quad\text{for every }s\in H^0(\mathcal A_{2,k},L^{12n})
\quad\text{if }r_p\nmid n.
\tag{13}
\]
A section with the prescribed separating restriction would instead have value
\[
\bar a_n^2\,\Delta(E_0)^{2n}.
\tag{14}
\]
Equations (13)–(14) give the short proof of necessity in (11) on the active branches.

The required geometric result includes regularity at the separating divisor. A regular Hodge section only on the smooth-curve locus may have a pole along that divisor and is not covered by (13). The curve-source interface must therefore supply the compact-type extension, or equivalently a section on the abelian-surface moduli stack with the stated boundary comparison.

The zeroth nonseparating boundary adds no independent arithmetic condition once the whole separating factorization is imposed. Taking the elliptic cusp value in the second factor of \(W(s)=\bar f\boxtimes\bar f\), and using the normalized cusp coefficient \(a_0=1\), gives the Siegel boundary
\[
\Phi(s)=\bar f.
\tag{15}
\]
The new geometric input below concerns the transverse separating deformation, which is absent from this zeroth-order compatibility.

There is a sharp scalar limitation. For instance \(f=A^n+B^n\), corresponding to \(Z=j^n+1\), has a complex genus-two lift with both required zeroth-order boundary values, using the characteristic-zero Witt surjectivity described in [genus-geometry.md](genus-geometry.md). On an active residual branch it has no geometric residual lift by (11). This is a scalar Siegel-form countermodel to an inference from complex boundary geometry; no VOA realizing this formal character is asserted.

## An explicit ternary separating family

Work over \(k\) of characteristic three. Consider
\[
C_{s,t}:\qquad
y^2=(x^3-x)(1+t s^2x-s^4x^2)
\tag{16}
\]
over \(k[[s,t]]\). After inverting \(s\), the right side is a square-free polynomial of degree five: its first cubic has distinct roots, the second factor has discriminant \(s^4(1+t^2)\), and their resultants are units in the formal neighborhood. Thus it defines a smooth genus-two curve there.

Its stable model has, at \(s=0\), the separating fiber
\[
E_0:\ y^2=x^3-x,
\qquad
E_t:\ V^2=U^3+tU^2-U,
\tag{17}
\]
attached at the first component's point at infinity and the second component's two-torsion point \((U,V)=(0,0)\). Translating the second component by that point identifies the node with its origin and preserves the invariant differential. Explicitly, the translation is \((U,V)\mapsto(-1/U,V/U^2)\). Thus this is the original pointed elliptic boundary after an actual differential-preserving translation. The first component is supersingular.

Here is a local verification of the stable model and its smoothing normalization. On the overlap put
\[
u=x/y,\qquad v=s y/x,\qquad uv=s,
\qquad 1/x=u^2R.
\tag{18}
\]
The curve equation becomes
\[
R^3=(1-u^4R^2)(R^2+t v^2R-v^4).
\tag{19}
\]
At \(u=v=0,R=1\), the derivative with respect to \(R\) is one in characteristic three. Hence (19) has a unique formal solution \(R\equiv1\). It gives the ordinary semistable node \(uv=s\), with no ramified change of smoothing parameter left implicit.

On the second branch set \(X=s^2x=v^2/R\). Its limiting equation is
\[
v^2=X(1+tX-X^2).
\]
Replacing \(X\) by \(-U\) gives the second curve in (17). On the first branch one recovers the first curve in (17). Together with the smooth charts away from the node, this constructs the stable family used here.

The two relative differentials
\[
\omega_1=dx/y,\qquad
\omega_2=sx\,dx/y
\tag{20}
\]
extend to the relative dualizing sheaf and form a Hodge basis. In the node chart, the first is \(u\) times a unit times \(du/u\), and the second is \(v\) times a unit times \(du/u\); thus they are regular dualizing differentials. At \(s=0\), the first specializes to the first elliptic differential and the second to \(dX/v=-dU/V\). Their specializations are a basis of the direct sum of the two elliptic Hodge spaces, so cohomology and base change proves the basis assertion.

Use the Hodge determinant frame
\[
\lambda=\omega_1\wedge\omega_2
=s\,(dx/y\wedge x\,dx/y).
\tag{21}
\]
The standard invariant elliptic differential is \(dx/(2y)\). The combined constant change from (20) is \(-4\), whose \(12n\)-th power is one in characteristic three. Thus the weight-\(12n\) boundary coefficients below are in the original normalization.

## The actual wild overlap and invariant frame

Translation of the first elliptic coordinate lifts to the family. Put
\[
C=1+t s^2-s^4,\qquad
s'=sC^{-1/4},\qquad
t'=(t+s^2)C^{-1/2},
\tag{22}
\]
where the roots are the unique roots congruent to one. The exponents two and four are invertible in \(k\). There is an isomorphism
\[
\gamma_{s,t}:C_{s',t'}\longrightarrow C_{s,t},
\qquad
x_{\rm old}=x_{\rm new}+1,
\qquad
y_{\rm old}=C^{1/2}y_{\rm new}.
\tag{23}
\]
Indeed \(x^3-x\) is unchanged by translation, and the other factor changes to
\[
C+(t s^2+s^4)x_{\rm new}-s^4x_{\rm new}^2.
\]
Dividing by \(C\) yields the normalized factor for \((s',t')\). Three translations are the identity, and the chosen roots fix the resulting normalization. Thus this is an actual order-three overlap, extending the first component's automorphism.

The direction of pullback matters. With unprimed quantities at \((s,t)\) and primed quantities at \((s',t')\), (20) gives
\[
\boxed{\gamma_{s,t}^*\lambda_{s,t}
=C^{-3/4}\lambda_{s',t'}.}
\tag{24}
\]
The inverse isomorphism has exponent \(+3/4\). The elliptic discriminant in (17) is
\[
\Delta(t)=1+t^2,
\qquad
\Delta(t')=\Delta(t)/C.
\tag{25}
\]
It follows that
\[
\boxed{\rho=\Delta(t)^{9n}\lambda^{12n}}
\tag{26}
\]
is an equivariant frame for \(L^{12n}\) on this family: pulling back the old frame by (23) gives the new frame. In particular, if a section is written \(a(s,t)\lambda^{12n}\), its equivariance condition is \(a(s',t')=C^{-9n}a(s,t)\), while \(F=a/\Delta^{9n}\) is an invariant scalar.

Now make the invertible formal coordinate change
\[
\alpha=\frac{t}{\sqrt{\Delta(t)}},\qquad
z=\frac{s}{\Delta(t)^{1/4}}.
\tag{27}
\]
Equations (22) and (25) give exactly
\[
\boxed{\alpha'=\alpha+z^2,\qquad z'=z.}
\tag{28}
\]
This retains the transverse separating parameter. An elliptic-only change of variable would lose the \(z^2\) term.

## The finite normal-extension obstruction

For the action (28),
\[
\boxed{k[[\alpha,z]]^{C_3}
=k[[z,\alpha^3-\alpha z^4]].}
\tag{29}
\]
One proof writes the original ring as a finite free module with basis \(1,\alpha,\alpha^2\) over the displayed subring. If \(F=f_0+f_1\alpha+f_2\alpha^2\) is invariant, then
\[
gF-F=f_1z^2+f_2(2\alpha z^2+z^4).
\]
The coefficient of \(\alpha\) makes \(f_2=0\), and then \(f_1=0\). Consequently the restriction of an invariant scalar to \(z=0\) is exactly \(k[[\alpha^3]]\).

Only the second normal thickening is needed for necessity. If
\[
F(\alpha,z)=F_0(\alpha)+zF_1(\alpha)+z^2F_2(\alpha)\pmod{z^3},
\]
then
\[
\boxed{gF-F=z^2F_0'(\alpha)\pmod{z^3}.}
\tag{30}
\]
Neither normal correction \(F_1,F_2\) can change this coefficient. Hence an equivariant scalar extension modulo \(z^3\) exists if and only if \(F_0'\!=0\), equivalently \(F_0\in k[[\alpha^3]]\). A full invariant extension can then be written using (29).

The selected obstruction already lives over a nine-dimensional Artin algebra:
\[
A_{\rm geom}=k[\alpha,z]/(\alpha^3,z^3),\qquad
B_{\rm geom}=A_{\rm geom}/(z),\qquad
I_{\rm geom}=(z)\subset A_{\rm geom}.
\tag{30a}
\]
The action (28) preserves these quotients. It acts trivially on both \(B_{\rm geom}\) and \(I_{\rm geom}\): multiplying any change \(\alpha\mapsto\alpha+z^2\) by \(z\) puts it in \((z^3)\). Therefore the boundary connecting map for the actual geometric extension
\[
0\longrightarrow I_{\rm geom}\longrightarrow A_{\rm geom}
\longrightarrow B_{\rm geom}\longrightarrow0
\]
is explicitly
\[
\boxed{\partial_{C_3}(F_0)=z^2F_0'(\alpha)
\in H^1(C_3,I_{\rm geom})=I_{\rm geom}.}
\tag{30b}
\]
The last equality uses the trivial action and characteristic three. There are no coboundaries from a different normal correction. This is a finite equivariant obstruction attached to the actual family, not an assumption that an arbitrary scalar extension is invariant.

The actual separating vacuum boundary in the original Hodge normalization is
\[
a(0,t)=f(E_0)f(E_t)
=a_n\sum_{i=0}^n a_i t^{6(n-i)}(1+t^2)^i.
\tag{31}
\]
Dividing by the invariant frame (26), and using
\[
\Delta(t)=\frac1{1-\alpha^2},
\]
gives
\[
F_0(\alpha)=a_n^2(1-\alpha^2)^{8n}+O(\alpha^6).
\tag{32}
\]
Thus
\[
[\alpha^2]F_0=-8na_n^2=na_n^2\quad\text{in }k,
\]
and (30) proves (6).
On (30a), the full boundary class is \(a_n^2(1+n\alpha^2)\), so (30b) is exactly \(2na_n^2\alpha z^2\).

There is an exact whole-boundary refinement. Since \(\Delta^{-9n}\) is a cube, and \(\alpha\leftrightarrow t\) is an invertible formal coordinate change, \(F_0'\!=0\) is equivalent to
\[
a_n\frac{d}{dt}f(E_t)=0.
\]
In characteristic three,
\[
\frac{d}{dt}f(E_t)
=-t\sum_{i=1}^n i a_i\,t^{6(n-i)}(1+t^2)^{i-1}.
\tag{33}
\]
The displayed polynomials for distinct \(i\) have distinct highest degrees \(6n-4i-2\) and nonzero leading coefficients. Therefore
\[
F_0'\!=0
\quad\Longleftrightarrow\quad
a_n a_i=0\quad(3\nmid i).
\tag{34}
\]
The explicit separating-family overlap therefore detects the complete ternary restriction criterion (11), not only its selected \(i=n\) component. On the active branch \(3\nmid n\), it detects \(a_n=0\) already in the mixed jet (6).

## The original physical and current comparison

Let \(R\) be the actual arithmetic DVR above three, \(S\) the accepted conformal seed, and \(\tau=D\omega/12\) the original complete critical trace state. The [actual two-marked cap](two-marked-critical-saturation.md) and its [cofinite relative descent](residual-cap-primitivity.md#descent-of-the-original-relative-cap) retain
\[
b_{\rm rel}(\tau,\tau)=\frac{nD^2}{12}\pmod R.
\tag{35}
\]
Under the original scaled identification
\[
(12^{-1}R)/R\longrightarrow R/12R,
\qquad x\longmapsto12x,
\]
its value is \(nD^2\). Reduction to the residue field makes (6) exactly twice that value because \(D\equiv a_n\pmod3\). This is the original physical cap, not a cap using the cofinite quotient's dual or a newly chosen perfect form.

When the DVR is ramified, field reduction is weaker than vanishing in \(R/3R\) for an arbitrary element. Here \(D\) is an ordinary integer and \(3\nmid n\). Hence \(D^2=0\) in the residue field is equivalent to \(3\mid D\), which in turn kills the entire ternary class (35). No Frobenius assertion over a nonreduced coefficient ring is needed.

The complementary [selected-supersingular-jet.md](selected-supersingular-jet.md#the-geometric-mixed-jet-and-an-actual-kernel-correction) constructs an actual source representative. In its notation
\[
A=L_{-2}^2\mathbf1,\qquad
\delta_t\omega=-A,\qquad
\Phi=\left.\frac{[\nabla_t^3,(L_{-2}^3\mathbf1)_{-1}]}6\mathbf1\right|_{t=0}.
\tag{36}
\]
These columns lie in the external product of the two original elliptic current quotients: every outgoing-current row acts in one factor. No identification of a tensor-VOA genus-one block with a genus-two block is made. The displayed divided commutator is integral, and the complete outgoing-current reduction gives
\[
[\Phi]=[A],\qquad
[\Phi\otimes\delta_t\omega]=-[A\otimes A].
\tag{37}
\]
It keeps the endpoint correction in the complete second jet. Its original evaluator has values
\[
\epsilon(\mathbf1)=a_n,\qquad
\epsilon(A)=-na_n,\qquad
\epsilon(\Phi\otimes\delta_t\omega)=-n^2a_n^2.
\tag{38}
\]
Assuming \(3\nmid n\), define
\[
\mathcal O_{\rm div}=\frac1n[\Phi\otimes\delta_t\omega],
\qquad
\mathcal O_{\rm vac}=[\mathbf1\otimes A].
\tag{39}
\]
Both evaluate to \(-na_n^2=2na_n^2\), exactly (6).

The equality of evaluated scalars has a genuine kernel correction, rather than a silent equality of source states. The cited note differentiates the actual global evaluator-kernel column
\[
K=f(\omega-nb_2\mathbf1)-\mathscr D_{12n}f\,\mathbf1
\]
and obtains
\[
\delta_tK|_0=-a_n(A+n\mathbf1).
\tag{40}
\]
On the branch \(a_n\ne0\), where a contradiction would be needed, this is an actual kernel relation. Equations (37) and (40) give
\[
\boxed{
\mathcal O_{\rm div}-\mathcal O_{\rm vac}
=-\frac1n[(A+n\mathbf1)\otimes A]
=\frac{[\delta_tK|_0\otimes A]}{na_n}.
}
\tag{41}
\]
At \(a_n=0\), the selected arithmetic condition is already true and no division by that coefficient is needed.

This compares the actual physical cap, a complete divided-current column, and the mixed coefficient of an actual genus-two geometric overlap. It does not construct the missing scalar genus-two evaluator. In particular, (41) does not turn \(\mathcal O_{\rm div}\) into a current boundary: its nonzero evaluation on the hypothetical \(a_n\ne0\) branch is exactly what a new scalar-extension theorem must rule out.

## The attempted residual source and its obstruction

The available finite-precision constructions supply actual cofinite insertion sources with the original primal evaluator, coordinate action, two-input product, and relative cap. They allow any prescribed finite state range to be retained. This is enough to formulate the finite comparison in (30)–(41) without asking for all Fourier coefficients of the actual characteristic-zero form.

They do not currently supply a scalar morphism from the genus-two vacuum/current source to \(L^{12n}\). Nodal factorization for a nonholomorphic residual vertex algebra uses its mode-transition bimodule. The smoothing input in [Griffin, *Conformal blocks for modular vertex algebras*, arXiv:2609.38376v1, §§8.3 and 9.2](https://arxiv.org/html/2609.38376v1#S9.SS2) is a further strong-identity condition; cofiniteness alone does not give it.

There is now a concrete actual-source obstruction to applying that full smoothing theorem. The parallel [global-selected-cap-comparison.md](global-selected-cap-comparison.md) shows that, for the cofinite residual source retaining weight two, the nonzero stress state lies in the original form radical. Every weight-two mode-transition operator factoring through the vacuum cap annihilates that state, whereas the strong identity equation with vacuum identity would have to fix it. Thus this proposed whole-source construction fails at weight two. The selected scalar extension sought here is weaker and is not ruled out by that calculation.

Nor can the actual physical propagator be replaced by separate perfect Jantzen-layer propagators. The [interlayer Rees comparison](interlayer-selected-propagator.md) retains a perfect mixed pairing only between reflected Rees modules; the same-leg selected cap still has its original pole. The [coordinate comparison](jantzen-coordinate-interaction.md) retains necessary interlayer creation and return maps. These facts prevent a layerwise scalar construction from being treated as the desired original vacuum section.

On the explicit ternary chart, the unresolved construction can now be stated finitely and precisely: produce a scalar Hodge evaluator for the actual selected vacuum source over the nine-dimensional algebra \(A_{\rm geom}\) in (30a), compatible with (23)–(28), and whose \(z=0\) value is the truncation of (31). Its equivariance would force (6) to vanish. The stronger extension over \(k[[\alpha]][z]/(z^3)\) would retain the whole boundary criterion (34), but is unnecessary for the selected component. An extension only on an atlas, a scalar evaluator with a freely changed boundary, or one which drops the divided contact (37) does not satisfy this requirement.

The actual relative cap permits the nonzero obstruction (35), so its mere descent is not such an evaluator. Likewise, existence of the actual complex vacuum section does not provide this reduction: its transverse coefficients may have vertical denominators, as the known genus-two counterexample demonstrates. The new result is the geometric restriction theorem and the explicit finite original-source comparison, with this scalar-extension step still open.
