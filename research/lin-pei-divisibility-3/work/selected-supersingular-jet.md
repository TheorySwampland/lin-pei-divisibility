# The selected supersingular jet and its divided Ward contact

Eleventh-batch author derivation, 2026-10-28; awaiting independent review. A genuine integral divided commutator reaches the complete selected second Ward jet on the cofinite source. With the actual outgoing currents retained, it gives
\[
\boxed{[\Phi\otimes\delta_t\omega]=-J_2-[\omega\otimes\omega],
\qquad \sigma(\Phi\otimes\delta_t\omega)=-G_0.}
\tag{1}
\]
The construction supplies an explicit source contact for \(G_0=n^2a_n^2\), rather than an isolated descendant or an imposed scalar curvature relation. A derivative of the existing global evaluator-kernel section identifies this contact with the finite mixed third-jet obstruction on an actual separating genus-two family, without an extra factor of three. It does not make that contact zero. The wild transition also extends over the ramified CM thickening: its norm and boundary formulas retain an infinitesimal first-jet term that disappears on the reduced closed fiber.

The [entry](../ENTRY.md) and [input convention](../input/README.md) govern the calculation. Inputs are the [actual tensor primary](squared-stress-obstruction.md), the [bounded physical-dual product](residual-squared-stress.md), the [second Ward jet](supersingular-primary-jet.md), and the [own-current cofinite quotient with its restricted Ward action](cofinite-current-comparison.md). The complementary child note [selected-jet-central-contact.md](selected-jet-central-contact.md) contains the complete divided-commutator calculation. No unchanged audit, family survey, integral closure of the dual primary, or perfect residual pairing is used.

## The actual cofinite insertion and one-copy normalization

Let \(S\) be the accepted full-coordinate conformal seed at a characteristic-zero DVR \(R\) above three, with central charge \(24n\). Put
\[
\bar R=R/3R,\qquad
C=L_{-2}^3\mathbf1,\qquad
B_1=(S/3S)/(C),\qquad A=L_{-2}^2\mathbf1.
\tag{2}
\]
The quotient \(\bar R\) may be nonreduced. The state \(C\) has a regular central field modulo three. Its full-coordinate ideal starts in weight six, so \(B_1\) retains \(\mathbf1,\omega,A\) and has finite full \(C_2\). The original torus evaluator descends to the quotient's own outgoing-current source. Its vacuum value remains the original \(f=\Delta^nZ_V\); it is not the quotient's own character.

For the doubled insertion use \(B_1\otimes_{\bar R}B_1\), with the original tensor evaluator. Let
\[
\begin{aligned}
R_p={}&30n(A_1+A_2)
-(60n+11)\omega\otimes\omega
-18n(B_1^{\rm Vir}+B_2^{\rm Vir}),\\
B_i^{\rm Vir}={}&L_{-4}\mathbf1
\quad\text{in the }i\text{-th factor}.
\end{aligned}
\tag{3}
\]
Here the notation \(B_i^{\rm Vir}\) is separate from the quotient \(B_1\). This is the actual integral primary of total weight four, and
\[
\overline R_p=\omega\otimes\omega.
\tag{4}
\]
Its exact characteristic-zero relation is
\[
\frac{F_{R_p}}{c_4}\nu=n^2f^2\nu.
\tag{5}
\]
No cancellation of \(c_4\) in a torsion module is used. The original selected extension uses \(\omega\otimes\mathbf1\), whose anomaly is \(n\nu\), and its evaluated class is
\[
nf^2\nu.
\tag{6}
\]
The diagonal stress would double (6). Assume \(3\nmid n\) when identifying the jet coefficient with the nontrivial ternary square obstruction; none of the following replaces that coefficient by the doubled anomaly.

The source in this note is the ordinary reduced own-current source, or its actual derived resolution as constructed in the cited comparison. Its \(H_0\) agrees with the original-current quotient on the same insertion. The higher change-of-rings and integral derived-reduction corrections remain; no flat identification of those complexes is inferred.

## A fixed meromorphic Ward lift

On the family
\[
E_t:\quad y^2=x^3+tx^2-x,\qquad z=-x/y,\qquad D=t^2+4,
\tag{7}
\]
the following vector field is defined on the punctured curve and lifts \(\partial_t\):
\[
H(t)=1,\qquad
H(x)=-\frac{2x^2+tx}{D},\qquad
H(y)=-\frac{(3x+t/2)y}{D}.
\tag{8}
\]
Direct substitution in the curve equation proves this claim. Its marked-coordinate component is
\[
H(z)=\frac{(x-t/2)z}{D}.
\tag{9}
\]
Use the convention that a vertical vector field \(v(z)\partial_z\) acts by the outgoing stress current \(-[\omega v(z)\,dz]\). Thus the actual Ward lift has
\[
\nabla_t=\partial_t+N(t)+h(t),\qquad
N(t)=-\sum_m[z^{m+1}]H(z)L_m.
\tag{10}
\]
The scalar \(h\) is fixed by the actual Hodge gauge, not freely chosen.

Modulo three the invariants in the frame \(dx/(2y)\) are
\[
b_2=t,\qquad c_4=t^2,\qquad\Delta=1+t^2.
\]
Writing \(f=\sum_i a_i t^{6(n-i)}(1+t^2)^i\), the actual one-copy stress evaluation is
\[
F_\omega=D_{12n}f+ntf
=\sum_i i\,a_i t^{6(n-i)+1}(1+t^2)^i.
\]
Consequently
\[
\boxed{f'(t)=-\frac{F_\omega}{1+t^2}.}
\tag{11}
\]
This agrees with \(N(t)\mathbf1=-\omega/(1+t^2)\). It fixes the root-frame scalar phase to \(h=0\) modulo three. The complete integral scalar phase also drops out of the divided commutator below modulo three; the child calculation proves that separately.

At \(t=0\), the Laurent coefficients of the same fixed lift give
\[
N(0)\equiv-L_{-2}-L_2+L_6+\cdots,\qquad
N'(0)\equiv-L_4+\cdots\pmod3.
\tag{12}
\]
All omitted modes annihilate the particular states used in the two-jet calculation. Coefficient derivatives remain part of \(\delta_t^2\), where \(\delta_t\) denotes the actual reduction of \(\nabla_t\).

The exact source consequences at this fiber are
\[
\boxed{\delta_t\omega=-A,\qquad
\delta_t^2\omega=C-\omega.}
\tag{13}
\]
The positive return \(L_2A=(24n+8)\omega\) contributes the \(-\omega\) term. It is not dropped before passing to \(B_1\).

## The complete selected jet on \(B_1\otimes B_1\)

Define the actual family jets and only then take the fiber:
\[
J_0=[R_p],\qquad J_1=[\delta_tR_p],\qquad
J_2=\frac12[\delta_t^2R_p].
\tag{14}
\]
Two is a unit. The tensor Ward action has the ordinary Leibniz rule with a single coefficient derivative. Equations (4), (13), and \(C=0\) in each insertion give the complete source identities
\[
\boxed{
J_0=[\omega\otimes\omega],\qquad
J_1=-[A\otimes\omega+\omega\otimes A],\qquad
J_2=[A\otimes A-\omega\otimes\omega].
}
\tag{15}
\]
In particular the last term of \(J_2\) is an actual endpoint state. It cannot be removed as a state because its evaluated fiber value happens to be zero.

Equivalently,
\[
J_2=
\frac12[\delta_t^2\omega\otimes\omega]
+[\delta_t\omega\otimes\delta_t\omega]
+\frac12[\omega\otimes\delta_t^2\omega].
\tag{16}
\]
The two endpoint terms sum to \(-[\omega\otimes\omega]\), which is the correction in (15).

The original evaluator satisfies
\[
F_\omega(0)=0,\qquad
F_\omega'(0)=nf(0).
\]
Thus
\[
\sigma(J_0)=\sigma(J_1)=0,\qquad
\boxed{\sigma(J_2)=G_0=n^2f(0)^2=n^2a_n^2.}
\tag{17}
\]
This is a literal equality on the original evaluated cofinite source. It uses neither a physical-dual propagator of \(B_1\) nor the graded character of \(B_1\).

## An integral divided contact reaching the whole jet

Centrality of \(C\) modulo three implies that the operator
\[
\mathcal D_C=\frac{[\nabla_t,C_{-1}]}3
\tag{18}
\]
preserves the original integral insertion lattice. This divides an actual commutator, not the state \(C\) or the Ward operator.

The third-order product identity gives a further integral operator:
\[
\frac{[\nabla_t^3,C_{-1}]}6
=\frac12\left(
\nabla_t^2\mathcal D_C+
\nabla_t\mathcal D_C\nabla_t+
\mathcal D_C\nabla_t^2
\right).
\tag{19}
\]
All three terms and all derivatives of the lift coefficients are retained. Define
\[
\Phi=\left.\frac16[\nabla_t^3,C_{-1}]\mathbf1\right|_{t=0}.
\tag{20}
\]
This is a finite integral insertion column with state support through weight twelve. It is not an assertion that \(\nabla_t^3/6\) is integral.

The [complete child calculation](selected-jet-central-contact.md#the-full-third-order-contact) gives
\[
\bar\Phi=-A-L_{-2}^4\mathbf1+B
+L_{-6}L_{-2}\mathbf1+L_{-8}\mathbf1,
\qquad B=L_{-4}\mathbf1.
\tag{21}
\]
These are all surviving PBW terms modulo three. The coefficient derivatives of the fixed lift are included.

The reduction uses genuine global stress currents on \(E_0\). For
\[
D_E=2y\partial_x+(3x^2-1)\partial_y,
\]
the fields \(yD_E,xyD_E,x^2yD_E\) are regular away from the mark. Their actual current actions give
\[
[B]=0,\qquad [L_{-6}\omega+A]=0,\qquad
[L_{-8}\mathbf1-B]=0.
\tag{22}
\]
The central ideal gives \(L_{-2}^4\mathbf1=0\). Substituting these relations into the complete column (21) yields
\[
\boxed{[\Phi]=[A]=-[\delta_t\omega].}
\tag{23}
\]
This is a source calculation before evaluating a scalar.

Tensoring (23) with the other factor's actual \(\delta_t\omega\), and using (15), proves
\[
\boxed{
[\Phi\otimes\delta_t\omega]
=-[A\otimes A]
=-J_2-[\omega\otimes\omega].
}
\tag{24}
\]
Its evaluation is \(-G_0\), as stated in (1). Every current relation used in this reduction belongs to one factor, so (24) already holds in the external product of the two actual elliptic current quotients at \(E_0\), as well as after mapping to the tensor-VOA current quotient. This is the source needed at the separating boundary; no identification with a genus-two block is inferred. The lower endpoint in (24) remains part of the source identity.

There is also a first divided contact. Its weight-four component is \(A\) modulo three, and \(A\) survives in \(B_1\), whose defining ideal begins in weight six. This proves the precise limitation needed here: dividing the commuting relation \([\nabla_t,C_{-1}]=0\bmod3\) does not supply another zero relation on \(B_1\). It does not by itself prove that \(\mathcal D_C\) fails to preserve the ideal, or that every possible corrected Hasse extension is impossible.

The ordinary restricted Ward relation is already zero on the cofinite source before evaluation. Equation (24) reaches the extra divided contact beyond that relation, with its actual current correction. Declaring this contact zero would add the missing selected assertion; it is not a consequence of ordinary restricted flatness.

The separate [selected restricted-Ward calculation](divided-restricted-ward-action.md) constructs an actual Frobenius pullback of the original stress extension through insertion-coordinate Hasse action. Its cubic vacuum contact retains \(n\beta(f)^3\). That is an action of marked-coordinate changes on the selected module, not an ordinary third divided derivative in the family parameter \(t\). It therefore does not turn the column (20) into zero or provide its global change-of-lift descent by itself.

## The wild overlap on the ramified CM thickening

The reduced wild transition in the earlier note is not the full mixed-characteristic contact. Retain the characteristic-three coefficient algebra
\[
A_0=k[\beta]/(\beta^2),
\tag{25}
\]
obtained from the CM equation \(\beta^2=-3\) after reducing modulo three. The following identities also base-change to a possibly larger nonreduced \(R/3R\). Take the point \(t=\beta\) on (7), where \(c_4=t^2=0\).

The order-three coordinate change reducing to \(x\mapsto x+1\) is specified by
\[
r^2+tr-1=0,\qquad u^4=1+tr,\qquad
t'=t/u^2.
\tag{26}
\]
Choose the branches with \(r(0)=u(0)=1\). At the fixed CM point,
\[
r(\beta)=u(\beta)=1+\beta,\qquad t'(\beta)=\beta.
\]
For the weight-four primary let \(v=u^{-4}\), and put \(b=(\partial_t t')^{-1}\). Implicit differentiation in the actual coefficient ring gives
\[
\begin{array}{c|cccccc}
 &v&v'&v''&b&b'&\partial_t t'\\ \hline
t=\beta&1-\beta&-1&0&1+\beta&1-\beta&1-\beta .
\end{array}
\tag{27}
\]
The target root-frame transition has weight \(24n\), whose ordinary derivative is zero in characteristic three; its value at this point is one. Hence the source overlap retains the exact equations
\[
TJ_0=vJ_0,\qquad
TJ_1=b\,\delta_t(vJ_0),\qquad
TJ_2=\frac b2\,\delta_t\!\left(b\,\delta_t(vJ_0)\right).
\]
Using (27),
\[
\boxed{
\begin{aligned}
TJ_0&=(1-\beta)J_0,\\
TJ_1&=J_1-(1+\beta)J_0,\\
TJ_2&=(1+\beta)J_2+(1-\beta)J_1+J_0.
\end{aligned}}
\tag{28}
\]
These are actual semilinear family-jet relations specialized only after differentiation. Modulo \(\beta\), they recover the earlier wild three-jet transition.

Write \(\mathcal N=1+T+T^2\). Directly from (28),
\[
\boxed{
\mathcal N J_0=0,\qquad
\mathcal N J_1=\beta J_0,\qquad
\mathcal N J_2=\beta J_1-J_0,
}
\tag{29}
\]
and
\[
\boxed{(T-1)T J_2=\beta J_2+J_1.}
\tag{30}
\]
Thus there is an actual cyclic boundary for this specified combination of the top and first jets. It is not a boundary for \(J_2\) itself.

The original evaluated primary has \(F_{R_p}=t^2G(t)\), with \(G'(0)=0\). This follows directly from the even expression \(F_{R_p}=F_\omega^2\) modulo three and the actual vacuum expansion. Therefore at the CM thickening,
\[
\boxed{
\sigma(J_0)=0,\qquad
\sigma(J_1)=2\beta G_0,\qquad
\sigma(J_2)=G_0.
}
\tag{31}
\]
In particular the right sides of (29) and (30) evaluate to zero for the stated reason, while \(G_0\) remains unrestricted by these cyclic relations. The first-jet term cannot be suppressed over \(A_0\) merely because it vanishes on the reduced point.

For an exact algebraic description of the displayed overlap, introduce the free module on the three formal jet symbols with matrix (28). It is isomorphic to the regular \(A_0[C_3]\)-module: the columns \(J_2,(T-1)J_2,(T-1)^2J_2\) have determinant one in the displayed basis. The actual source receives this formal module and may have further relations. No independence of its three jet classes is assumed. Its specified evaluator is the augmentation times \(G_0\), which explains precisely why the wild overlap alone supplies no selected vanishing.

## The geometric mixed jet and an actual kernel correction

The [explicit separating family](global-genus-two-arithmetic.md) now gives a geometric target for the divided contact above. In characteristic three take
\[
\mathcal C_{t,s}:\quad
y^2=(x^3-x)(1+ts^2x-s^4x^2).
\tag{32}
\]
Its stable limit is \(E_{\rm ss}\cup E_t\). The source calculation in that note retains the node parameter \(uv=s\) and the extending Hodge frame
\[
\lambda=s\left(\frac{dx}{y}\wedge\frac{x\,dx}{y}\right).
\]
This is a geometric family of genus-two curves, rather than a formal scalar model.

Put
\[
C_0=1+ts^2-s^4,\qquad
s'=sC_0^{-1/4},\qquad
t'=(t+s^2)C_0^{-1/2}.
\tag{33}
\]
The actual coordinate isomorphism from the primed curve to the old curve is \(x_{\rm old}=x_{\rm new}+1\), \(y_{\rm old}=C_0^{1/2}y_{\rm new}\). In this pullback convention it sends \(\lambda_{\rm old}\) to \(C_0^{-3/4}\lambda_{\rm new}\). Also \(\Delta(t')=\Delta(t)/C_0\), where \(\Delta(t)=1+t^2\). Consequently
\[
\rho=\Delta^{9n}\lambda^{12n}
\tag{34}
\]
is an invariant frame. These equations fix the frame direction; reversing the curve isomorphism reverses the Hodge exponent.

The normalized coordinates
\[
\alpha=\frac{t}{\sqrt\Delta},\qquad
z=\frac{s}{\Delta^{1/4}}
\]
have the exact overlap
\[
\boxed{T\alpha=\alpha+z^2,\qquad Tz=z.}
\tag{35}
\]
The roots are the uniquely specified formal roots with constant term one, available since two and four are units.

If an actual scalar Hodge section with the original separating boundary were supplied, its coefficient \(F\) in the invariant frame \(\rho\) would satisfy \(TF=F\). Its boundary coefficient is fixed:
\[
F_0(\alpha)
=a_n f(t)\Delta^{-9n}
=a_n^2(1-\alpha^2)^{8n}+O(\alpha^6).
\tag{36}
\]
Equation (35) implies that the coefficient of \(z^2\) in \((T-1)F\) is \(F_0'(\alpha)\). No higher \(z\)-coefficient of \(F\) can change that term. In particular,
\[
\boxed{\operatorname{coeff}_{\alpha z^2}\bigl((T-1)F\bigr)=2n a_n^2.}
\tag{37}
\]
This is the finite mixed geometric obstruction, conditional on the specified boundary. No scalar genus-two evaluator is assumed to exist.

There is now an original-current representative of exactly this coefficient. The factor \(\Delta^{-9n}\) has zero first and second ordinary derivatives in characteristic three, and \(t(\alpha)\) has \(t'(0)=1,t''(0)=0\). The boundary second derivative is therefore represented by
\[
\mathcal O_{\rm vac}=[\mathbf1\otimes A],
\qquad
\sigma(\mathcal O_{\rm vac})=2n a_n^2.
\tag{38}
\]
Indeed, the actual Ward source has \(\delta_t\mathbf1=-\omega\) at \(t=0\) and \(\delta_t^2\mathbf1=A\); no derivative of a pointwise scalar zero is used. The first component is kept at the supersingular curve.

The complete divided contact (24) has the same value after division by the local unit \(n\):
\[
\mathcal O_{\rm div}=\frac1n[\Phi\otimes\delta_t\omega],
\qquad
\sigma(\mathcal O_{\rm div})=-\frac{G_0}{n}
=2n a_n^2.
\tag{39}
\]
The agreement can be made through a concrete source correction, not just a comparison of these two numbers.

Use the already constructed global evaluator-kernel section
\[
K=f(\omega-nb_2\mathbf1)-D_{12n}f\,\mathbf1.
\tag{40}
\]
Its evaluator is identically zero on the family. Applying the actual Ward connection to this specified section, and only then specializing at \(t=0\), gives
\[
\boxed{\delta_tK|_0=-a_n(A+n\mathbf1).}
\tag{41}
\]
Here \(f'(0)=0\), \(b_2'(0)=1\), and \(D_{12n}f\in t^7k[[t]]\). Equation (41) differentiates an actual global kernel section; it does not presume that a pointwise kernel is stable under transverse differentiation.

If \(a_n=0\), the desired ternary square coefficient is already zero. On the open branch \(a_n\ne0\), both \(n\) and \(a_n\) are units. From (23) and (13),
\[
\boxed{
\begin{aligned}
\mathcal O_{\rm div}-\mathcal O_{\rm vac}
&=-\frac1n[(A+n\mathbf1)\otimes A]\\
&=\frac1{n a_n}[(\delta_tK|_0)\otimes A].
\end{aligned}}
\tag{42}
\]
The final term lies in the kernel of the actual tensor evaluator. Thus the finite mixed genus-two obstruction is represented, through an explicit full-source kernel correction, by the integral divided central contact already computed on \(B_1\otimes B_1\). The normalization has introduced no extra factor of three and has retained the one-copy coefficient.

This is the new interface to the geometric route. It does not construct a genus-two scalar section or prove that \(\mathcal O_{\rm div}\) is a Ward boundary. It identifies the actual column whose evaluated value must vanish if such a source-compatible section is constructed. The two original physical marks and the mixed sewing comparison remain the additional global input.

## The global and physical source interface

The tensor-primary physical products from the preceding batch remain unchanged. For \(r=R_p/(12n)\) in the original bounded functional dual, the unit quadratic cap coexists with
\[
r_5r=\frac{\mu}{6n}\Omega,\qquad
B(r,r_3r)=\frac{\mu(720n^2+198n-11)}{3n},
\qquad
\mu=(120n+11)(60n+11).
\tag{43}
\]
Its actual nonintegral grade-six trace excludes an integral vertex order containing \(r\). The present contact (20) is constructed entirely from integral primal operators and actual currents, so it does not evade or require that forbidden enlargement.

The parallel genus-two route seeks a global geometric Hodge section over the residue field whose separating boundary is the original \(f\boxtimes f\). That would be extra global input, beyond the formal scalar line or the local invariant jets here. The cofinite source and its original evaluator have not yet supplied such a scalar section with the original physical sewing. In particular, a quotient propagator, a perfect quotient pairing, or descent of every mixed face cannot be inserted without constructing the missing comparison.

Equations (24), (28)–(31), and (42) give concrete compatibility data for that route. The original scalar image of the complete divided contact is \(-G_0\), and its unit-normalized value is precisely the geometric coefficient (37). The ramified norm absorbs the top jet only together with the first jet. A global construction must respect these terms and the one-copy anomaly, rather than make the divided commutator or a pointwise kernel vanish formally.

The remaining class is still
\[
\boxed{nf^2\nu.}
\tag{44}
\]
For \(3\nmid n\), its residual supersingular coefficient is \(n^{-1}G_0\), up to the fixed Hodge normalization. No additional relation killing (24), no change-of-meromorphic-lift descent for the divided column \(\Phi\), and no global residual genus-two evaluator have been constructed here. The achieved new relations are the complete selected divided-contact formula (24), the ramified wild identities, and the original-kernel correction (42) identifying the finite geometric obstruction with that contact.
