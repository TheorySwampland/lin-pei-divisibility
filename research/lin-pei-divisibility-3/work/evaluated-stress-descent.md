# An evaluated stress correction on the differential carrier

This eighth-batch note constructs an actual divided kernel column in the full selected current source. It uses the accepted logarithmic Ward operator, rather than imposing an additional scalar relation. Let
\[
A=R[[q]],\qquad \Theta=q\partial_q,\qquad
\delta=\nabla_{\mathrm{raw}},\qquad
P(q)=\sum_{m\ge0}d_mq^m,\quad P(0)=1,
\]
and retain the actual modules
\[
S\subset L_e=S+\frac1{12}I_\omega,\qquad e=\frac{\omega}{12}.
\]
Here \(I_\omega\) is closed under all original modes and Hasse translations. The [finite differential carrier](cofinite-logarithmic-operator.md) and its full derived Ward action are accepted input.

Put
\[
G(t)=t(t-1)(t-2)(t-3),\qquad
H(t)=(t-1)(t-2)(t-3).
\]
There is a literal integral selected-source element
\[
\boxed{
k_G=H(\delta)e-\frac{G(\Theta)P}{12P}\mathbf1
\in H_0\mathsf C_A(L_e),
\qquad
\mathsf Z(k_G)=0.
}
\tag{1}
\]
Its state terms have weight at most eight. The scalar coefficient in (1) is integral because \(G(m)\) is divisible by \(24\) for every integer \(m\). Multiplication by the actual Hodge factor \(\phi=\prod_{r\ge1}(1-q^r)^{24n}\) therefore also sends (1) to zero.

This is a concrete correction in the evaluator kernel. The analysis below explains its exact overlap and normalization, and tests whether it removes the surviving \(\Delta^n\) coefficient. These are new author derivations; no independent review or family survey is undertaken.

## The full source of the divided column

The actual Ward operator has the form
\[
\delta=\Theta_{\mathrm{coeff}}+\mathcal A(q),
\qquad \mathcal A(q)\mathbf1=\omega,
\]
where \(\mathcal A(q)\) is the explicit finite-on-each-state sum of Virasoro modes in the cited construction. Consequently \(\delta\) preserves the current source of \(I_\omega\), and
\[
\delta^j\mathbf1\in I_\omega\otimes A
\quad(j\ge1).
\]
Thus
\[
\frac1{12}G(\delta)\mathbf1=H(\delta)e
\]
belongs to the actual selected module. There is no division of a hypothetical integral coevaluation, and no replacement of the selected module by a freely chosen fractional scalar ideal.

The full derived Ward theorem gives
\[
\mathsf Z\delta=\Theta\mathsf Z.
\]
It follows before any critical coefficient is extracted that
\[
\mathsf Z\!\left(\frac1{12}G(\delta)\mathbf1\right)
=\frac1{12}G(\Theta)P.
\]
Subtracting the actual vacuum column with the displayed integral scalar coefficient proves (1). All original current rows remain; the relation is an evaluated kernel column and is not asserted to be an outgoing-current boundary.

## Every integral unit gauge

Let \(g\in A^\times\) be an integral unit and set
\[
\delta_g=g^{-1}\delta g
=\delta+\frac{\Theta g}{g},
\qquad
\mathsf Z_g=g\mathsf Z,\qquad P_g=gP.
\tag{2}
\]
Then \(\mathsf Z_g\delta_g=\Theta\mathsf Z_g\). Although \(\delta_g\mathbf1\) need not lie in \(I_\omega\), its polynomial image satisfies
\[
G(\delta_g)\mathbf1\in I_\omega\otimes A+12S\otimes A.
\tag{3}
\]
Indeed modulo \(I_\omega\), repeated action on the vacuum reduces to coefficient differentiation, so its residual scalar is \(g^{-1}G(\Theta)g\), which belongs to \(12A\). Therefore
\[
\boxed{
k_G^{\,g}
=\frac1{12}G(\delta_g)\mathbf1
-\frac{G(\Theta)(gP)}{12gP}\mathbf1
\in H_0\mathsf C_A(L_e),
\qquad \mathsf Z_g(k_G^{\,g})=0.
}
\tag{4}
\]
This verifies integral membership after a gauge change, including the vacuum term. Merely conjugating a scalar differential equation would not establish (3).

For the normalized primal evaluator take \(g=P^{-1}\). Then
\[
\boxed{
\widehat k_G
=\frac1{12}G(\nabla_{\mathrm{norm}})\mathbf1
=\frac P{12}G(\delta)(P^{-1}\mathbf1)
\in\ker(\mathsf Z|_{H_0\mathsf C_A(L_e)}).
}
\tag{5}
\]
The apparent division in (5) is justified by (3). It is not a claim that
\((\omega-(\Theta P/P)\mathbf1)/12\) is an integral selected state.

For the Hodge evaluator use \(g=\phi\):
\[
\frac{\Theta\phi}{\phi}=-24nS_1(q),\qquad
S_1(q)=\sum_{r\ge1}\sigma_1(r)q^r.
\]
Its source operator is \(\delta_{\mathrm H}=\delta-24nS_1\). For the character evaluator \(q^{-n}\mathsf Z\), the source operator is \(\delta-n\); this is a Laurent gauge and is treated with its explicit scalar shift.

The canonical logarithmic connection on \(\lambda^{12n}\), which makes \(\Delta^n\) horizontal, has scalar expression \(\Theta-nE_2\). Hence the source operator corresponding to this connection is exactly
\[
\delta_{\mathrm H}-nE_2
=\delta-24nS_1-n(1-24S_1)
=\boxed{\delta-n}.
\tag{6}
\]
The constant \(-n\) is retained.

## What the critical coefficient of this correction says

Equation (1), before dividing by \(P\), has critical trace
\[
H(n)\frac{nD}{12}
=\frac{G(n)D}{12},
\qquad D=d_n.
\tag{7}
\]
The right side is already an integer for every integer \(D\). Thus the new integral kernel column supplies a valid finite relation, but its multiplier is not a unit on any branch where the target congruence is nontrivial.

This limitation holds for the entire class of universal diagonal polynomial repairs. Suppose
\[
F(t)=tJ(t)\in R[t],
\qquad F(m)\in12R\quad\text{for every }m\ge0.
\]
Then the same construction supplies an actual evaluated kernel column
\[
J(\delta)e-\frac{F(\Theta)P}{12P}\mathbf1.
\]
At the critical grade, however,
\[
nJ(n)=F(n)\in12R,
\qquad
\boxed{J(n)\in(12R:n).}
\tag{8}
\]
When \(n\) is a local unit, \(J(n)\) is divisible by the full local factor of twelve. When \(v_2(n)=1\), it is still even. Therefore no correction obtained solely from a universal diagonal polynomial annihilating scalar series modulo twelve can make the marked critical multiplier invertible. This conclusion concerns an explicitly constructed family of full-source kernel elements, not a formal character counterexample.

## The actual Weierstrass overlap

The [companion operator calculation](stress-operator-overlap.md) fixes the coordinate convention

\[
x_i=u^2x_j+r,\qquad
y_i=u^3y_j+u^2s x_j+t_0,\qquad
t_j=f(t_i),\quad t_i=-x_i/y_i.
\]

Then \(f'(0)=u\), \(\eta_j=u\eta_i\),
\(b_{2,j}=u^{-2}(b_{2,i}+12r)\), and \(\beta(f)=-r\). Put \(\mu=u^{-2}\). The actual unscaled Ward lifts obey

\[
\mu U(f)\delta_i^0U(f)^{-1}
=\delta_j^0-12n\mu r.
\tag{9}
\]

Changing the geometric lift by an outgoing relative current adds its actual Ward action to (9). This is an equality on the full current source, with the compatible Ore resolution retained. Its derivation uses the finite-pole Virasoro current and the integral Hasse Schwarzian, so the central term has not been inferred from a scalar trace.

For correctly normalized evaluators write

\[
\sigma_jU=\gamma\sigma_i,\qquad d_j=\mu d_i.
\]

The source operators then satisfy

\[
\delta_j=\mu U\delta_iU^{-1}+h_{ij},
\qquad h_{ij}=d_j\log\gamma.
\tag{10}
\]

For Hodge frames \(\gamma=u^{-12n}\), the scalar is
\(-12n\,d_j u/u\). Both this scalar and the central contact in (9) vanish modulo twelve, but the symbol change \(\mu\) remains.

The transported row is therefore

\[
F_j=G\!\left(\mu^{-1}(\delta_j-h_{ij})\right)
=UG(\delta_i)U^{-1},
\tag{11}
\]

with every product interpreted in the Ore algebra. It is still monic up to a unit and has differential order four. An unchanged row \(G(\delta_j)\) is generally incorrect: the companion note gives the allowed frame change \(u=1+q\), for which

\[
G((1+q)^{-2}\Theta)q
=-416q^4+3747q^5-19210q^6+O(q^7).
\tag{12}
\]

Thus that unchanged row would kill an actual nonzero scalar modulo three and modulo four.

On an overlap where the vacuum scalar is a unit, \(P_j=\gamma P_i\), the scalar counterpart of (11) is

\[
F_j^{\mathrm{scal}}=\gamma G(d_i)\gamma^{-1}.
\]

The actual divided kernel correction consequently obeys the exact homogeneous law

\[
\boxed{
\frac1{12}F_j\mathbf1
-\frac{F_j^{\mathrm{scal}}P_j}{12P_j}\mathbf1
=U\left(
\frac1{12}G(\delta_i)\mathbf1
-\frac{G(d_i)P_i}{12P_i}\mathbf1
\right).
}
\tag{13}
\]

This constructs the full-source correction on these overlaps. It also identifies a limitation at the zero divisor of \(f_V\): division by the vacuum scalar there is meromorphic. Formula (13) does not itself prove a regular extension across that divisor.

## The apparent primitive contact cancels

The potential new contact from dividing a polynomial row by twelve can be computed integrally. For a scalar \(c\), the noncommutative first variation is

\[
\frac{G(\delta+12c)-G(\delta)}{12}
\equiv\mathfrak dG_\delta(c)\pmod{12},
\]

\[
\begin{aligned}
\mathfrak dG_\delta(c)={}&
c(4\delta^3-18\delta^2+22\delta-6)\\
&+(dc)(6\delta^2-18\delta+11)
+(d^2c)(4\delta-6)+d^3c.
\end{aligned}
\tag{14}
\]

All nonlinear terms in \(12c\) disappear after division and reduction modulo twelve. This keeps the derivatives of a nonconstant transition coefficient.

For the strict stress contact \(c=nr\), the coefficient \(G'(m)\) can look promising: at three it is \(m^3+m\), hence a unit when \(3\nmid m\). That observation does not yield a new trace relation. The source overlap correction is precisely

\[
\boxed{
\mathfrak dG_\delta(c)\mathbf1
-\frac{\mathfrak dG_d(c)P}{P}\mathbf1,
}
\tag{15}
\]

and the actual evaluator kills it term by term. The scalar counterterm in (4) transforms by the second term of (15). Thus the apparently primitive contact occurs on both sides with the same fixed normalization. Dropping that counterterm would change the Hodge evaluator.

The nonconstant symbol contacts in (11) behave in the same way: the complete transported scalar operator in (13) cancels them exactly. The characteristic-zero holomorphic comparison is used through the actual evaluator and its kernel, but supplies no further equation when applied to these already constructed kernel columns.

There is also a direct character-phase check. In that phase the critical exponent is zero and the source operator is \(\delta-n\). The contact \(-n\mathbf1\) in
\[
(\delta-n)\mathbf1=\omega-n\mathbf1
\]
has the same critical trace as the stress contribution with the opposite sign. Therefore an apparent unit multiplier evaluated at exponent zero cannot be used while deleting the vacuum term. The raw and character polynomial rows differ modulo twelve by
\[
G(t-n)-G(t)\equiv-4n(t^3-t)\pmod{12};
\]
the additional ternary row already annihilates the scalar series and does not make the selected constant zero.

## An integral kernel section on the full Weierstrass chart

There is a second explicit correction that is regular before dividing by the vacuum form. On the coefficient ring of a Weierstrass chart define an integral derivation \(\mathcal R\) by

\[
\begin{aligned}
\mathcal R a_1&=a_3,&
\mathcal R a_2&=a_4,&
\mathcal R a_3&=0,\\
\mathcal R a_4&=a_3^2+6a_6,&
\mathcal R a_6&=a_1^2a_6+a_2a_3^2+4a_2a_6-a_4^2-a_1a_3a_4.
\end{aligned}
\tag{16}
\]

The integral invariant formulas immediately give

\[
\mathcal R b_2=2b_4,\qquad
\mathcal R b_4=3b_6,\qquad
\mathcal R b_6=b_2b_6-b_4^2,
\]

\[
\mathcal R c_4=\frac{b_2c_4+c_6}{3}=4h_6,\qquad
\mathcal R c_6=\frac{b_2c_6+c_4^2}{2}=6h_8,\qquad
\mathcal R\Delta=b_2\Delta.
\tag{17}
\]

The fractions displayed in (17) are the literal integral polynomials \(4h_6\) and \(6h_8\) from the preceding batch. No division by three or two is being added to the coefficient ring.

Write \(k=12n\) and
\[
f=f_V=\sum_{i=0}^n a_i c_4^{3(n-i)}\Delta^i.
\]
The expression
\[
g_f=\mathcal R f-nb_2f
=\sum_{i=0}^{n-1}(n-i)a_i
c_6c_4^{3(n-i)-1}\Delta^i
\tag{18}
\]
is an integral modular form of weight \(k+2\). In the minimal Tate frame \(b_2=1\), \(c_6=-E_6\); the ordinary Serre derivative identity, with its Gauss–Manin interpretation in [Katz, Appendix A1.4](https://web.math.princeton.edu/~nmk/old/padicpropMFMS.pdf), gives
\[
g_f=\Theta f-nE_2f,\qquad
\mathcal R f=\phi\,\Theta P.
\tag{19}
\]
The Weierstrass stress coordinate has the same projective third jet as the multiplicative Tate coordinate, since both logarithms have \(\beta=1/12\). Thus (19) is the actual primal stress value in that frame. Coordinate covariance and the scalar \(q\)-expansion principle identify it on every chart.

Let
\[
w_i=[\omega_i]-nb_{2,i}[\mathbf1].
\]
The stress transition and \(b_2\) transition cancel, so the \(w_i\) form an integral global morphism \(\lambda^{-2}\to\mathscr Q_S\). Consequently
\[
\boxed{
\mathcal K_V=f\,w-g_f[\mathbf1]
\in H^0(X,\ker\bar\sigma\otimes\lambda^{k+2})
}
\tag{20}
\]
is an actual regular global kernel section. Locally it is
\[
f_i[\omega_i]-(\mathcal R f_i)[\mathbf1],
\]
and on Tate it is
\[
\phi\bigl(P[\omega]-(\Theta P)[\mathbf1]\bigr).
\tag{21}
\]
This retains the full current quotient and its arithmetic kernel. The uniform conductor from the finite differential presentation applies to its Tate restriction.

Equation (20) does not admit division by twelve for free. Such a division would require controlling the scalar \(\mathcal R f/12\), whose nonintegrality is already possible at noncritical coefficients. The regular kernel section therefore does not replace (1) by a primitive divided stress relation.

More specifically, the \(\Delta^n\) part has
\[
\mathcal R(a_n\Delta^n)=na_n b_2\Delta^n,\qquad
g_{a_n\Delta^n}=0.
\tag{22}
\]
The derivative correction (18) carries no terminal coefficient that could cancel the integral descent obstruction. On overlaps the first term of (22), divided by twelve, gives exactly \(na_n\Delta^n r\). The actual kernel section (20) can carry that arithmetic information without forcing it to vanish.

## A positive-mode test of the regular correction

The regular section (20) allows one additional actual VOA operation to be tested directly. In a fixed chart, before passing to the current quotient,

\[
L_2\bigl(f\omega-(\mathcal R f)\mathbf1\bigr)
=12n f\mathbf1.
\tag{23}
\]

Its actual Hodge evaluation is \(12n f^2\), which is nonzero on the generic fiber. Thus \(L_2\) does not carry this evaluator-kernel relation to another evaluator-kernel relation. The formal divided operation \(e_3=L_2/12\) has precisely the same problem, with the retained value \(nf^2\).

This is a direct test on a literal full-source correction, rather than an inference from an arbitrary scalar model. It shows why a further positive Virasoro mode cannot be applied to the zero in (20) while retaining that equality in the current quotient. The current quotient is not a vertex-algebra quotient or a mode ideal. The full logarithmic Ward operator is available because its current commutator and coordinate corrections were constructed; \(L_2\) alone has no such descent. Restoring its coordinate variation also restores the scalar contact in (23).

On the open set where \(f\) is a unit, the normalized relation
\(\omega-(\mathcal R f/f)\mathbf1\) gives the same calculation without the extra factor \(f\): its \(L_2\) return is \(12n\mathbf1\). Therefore this positive-mode test does not provide a holomorphic constraint on the terminal coefficient either.

## Outcome of the evaluated descent attempt

The constructed corrections (1), (4), (15), and (20) are actual finite-state or finite-differential expressions in the full source. They are compatible with the evaluator, and their scalar gauges and overlap contacts have been computed. They permit the source class to survive in the arithmetic kernel. The additional positive-mode test (23) retains a nonzero central return and cannot descend as a kernel-preserving operation.

They do not establish \(nf_V\nu=0\). The polynomial correction has a nonprimitive critical multiplier; its potentially primitive overlap contact is canceled by its prescribed scalar counterterm. The regular Weierstrass kernel section retains the terminal term (22), and division by twelve is additional arithmetic. No extra holomorphic constraint on \(a_n\) follows from these operations or the known uniform torsion conductor. A next step must use an actual VOA operation beyond this differential functional calculus, while retaining the kernel section and the terminal Weierstrass term together.
