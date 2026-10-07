# Odd Spin inertia half-phase

Status: proved and frozen; author whole-file readback and the sole independent whole-proof review passed. The research lead was the sole independent reviewer. The [entry](../ENTRY.md), [toral comparison](toral-sigma-differential-comparison.md), [anomaly descent](three-primary-anomaly-descent.md), and [wreath criterion](wreath-phase-rigidity.md) govern the scope. The Markdown style skill is applied.

## Result

Let \(G=\operatorname{Spin}(2N)\), with \(N\geq3\), and normalize its invariant form \(B\) so that on the vector Cartan \(B(v,w)=\sum_i v_iw_i\) and \(\lambda\) has quadratic polynomial \(Q(v)=B(v,v)/2\). Let \(H\leq G\) have finite odd order. For every \(g\in H\), use the canonical odd Spin logarithm \(v_g\): an eigenvalue \(e^{2\pi ia/m}\), with \(m\) odd, receives the unique even numerator \(k\in(-m,m)\) congruent to \(a\pmod m\), giving angle \(k/m\). Opposite eigenvalues receive opposite angles, and eigenvalue one receives zero. Since \(mv_g\) has even integral coordinates, its exponential in Spin is one. Thus \(e^{2\pi iv_g}\) is the unique odd-order lift of the prescribed vector transformation and is the given \(g\).

There is one basic differential gerbe on \(BG\), restricted to \(BH\), whose inverse single-inertia extension has the following literal multiplier in a conjugation-natural path gauge:

\[
\beta_g(h,k)
=\exp\!\left[-\pi iB\bigl(v_g,v_h+v_k-v_{hk}\bigr)\right],
\qquad h,k\in C_H(g).
\tag{1}
\]

No commutativity of \(h\) and \(k\) is required. The sum inside \(B\) is a sum of Lie algebra elements; it is not asserted to be a torus cocharacter when \(h,k\) do not commute.

With \(b_g(h)=e^{-\pi iB(v_g,v_h)}\), equation (1) is \(\beta_g=\delta b_g\). Hence any honest action \(K_g\) of \(C_H(g)\) becomes an action of this inverse inertia extension by

\[
C_g(h)=b_g(h)K_g(h),
\qquad C_g(h)C_g(k)=\beta_g(h,k)C_g(hk).
\tag{2}
\]

The construction retains the actual lift lines of carry loops. For commuting \(g,h\), their two carry lines are literally the same line, and the commutator line therefore has its canonical evaluation frame. Interchanging \(g,h\) dualizes this line and its frame. These are line identities, including at a vanishing trace.

For the actual Li module \(B^{(g)}=\Delta_{-v_g}B\), the honest action is \(K_g(h)=h\) on the underlying \(B\), and (2) has

\[
C_g(g)=e^{-2\pi iL_0^g}.
\tag{3}
\]

The separate rational-lattice fusion calculation must identify the geometric commutator frame with this particular operator realization. Equations (1) and (3) alone would not establish that identification. This note proves the global geometric input and the explicit operator model; it does not replace that fusion comparison or the final composition with the spectral theorem.

## One path gerbe

Use the basic central extension \(\widehat{LG}\) at the level normalized by \(B\). All constructions below use this single extension. The precise path model is [Ludewig–Waldorf, equation (3.2.3) and Theorem 3.2.3](https://link.springer.com/article/10.1007/s40062-024-00355-4): the group of paths starting at the identity acts on the central extension of loops supported in the first half of the circle by conjugation with the doubled path. Corollary 2.4.4 supplies disjoint commutativity for Spin; Theorem 3.4.1 identifies the basic model with a String cover. The sign of the degree-four class is fixed below by an explicit toral cocycle, rather than by the word “basic.”

This invokes Ludewig–Waldorf for the ordinary gerbe and its coherent path multiplication, not for an unstated theorem about a differential connection. After the class calibration below, fix one global ordinary comparison with the underlying gerbe of the universal Chern–Simons differential class \(\widehat Q\). Its class of comparisons is unique since \(H^3(BG;\mathbb Z)=0\). Restrict this recorded comparison to finite groups before refining it. On every finite group, positive-degree real cohomology vanishes, so the exponential Bockstein identifies the flat differential objects, comparisons, and relevant coherences with their underlying integral torsion data. The restricted ordinary comparison therefore has a unique flat refinement in the unit-rigidified Picard groupoid. This gives the asserted differential interpretation, naturally under restriction and ambient conjugation, without selecting new comparisons on individual pair subgroups.

Its restriction to a universal Spin torus has no independent monoidal comparison class because \(H^3(BT;\mathbb Z)=0\); the finite torsion comparisons are restrictions of this same comparison, not newly chosen \(H^2(A;U(1))\) gauges, so the specified carry/evaluation frame and the established toral differential reference use the same comparison.

Choose once a smooth function \(\rho:[0,1]\to[0,1]\), flat at both endpoints, with \(\rho(0)=0\), \(\rho(1)=1\). Set

\[
p_g(t)=e^{2\pi i\rho(t)v_g},
\qquad
\ell_{h,k}(t)=p_h(t)p_k(t)p_{hk}(t)^{-1}.
\tag{4}
\]

The second expression is a based loop; extend it by the identity on the second half of the circle. Write \(d p_g\) for the loop which follows \(p_g\) on the first half and follows it backwards on the second. The path action is

\[
\mathsf A_{p_g}(\widehat\ell)
=\widehat{d p_g}\,\widehat\ell\,\widehat{d p_g}^{-1}.
\tag{5}
\]

The right side does not depend on the chosen lift of \(d p_g\). Formula (5) is the action in a genuine crossed module, so its tensor, associativity, and conjugation coherences are already present.

For a loop \(\ell\), its lift fibre is a \(U(1)\)-torsor, or equivalently a Hermitian line with its unit circle. Denote the line over \(\ell_{h,k}\) by \(P_{h,k}\). No invariant nonzero vector in \(P_{h,k}\) is chosen or assumed.

## Central commutator calculation

We spell out the loop-extension calculation needed in (5). In the normalization used here, its current-algebra cocycle is the form associated with

\[
\omega(X,Y)=\int B(X,Y')\,dt.
\tag{6}
\]

For a loop \(\ell\), put \(a_\ell=(2\pi i)^{-1}\ell^{-1}\ell'\). The adjoint action of a lift of \(\ell\) on the central Lie algebra changes the central coordinate by \(-\int B(a_\ell,X)\,dt\). This follows directly from invariance of \(B\): substitution of \(\operatorname{Ad}_\ell X,\operatorname{Ad}_\ell Y\) in (6) changes the cocycle by \(-\int B(a_\ell,[X,Y])\,dt\), which is the coboundary of that linear functional. Integration gives the stated group adjoint action. There is no additional continuous ambiguity: \(LG\) is connected for simply connected \(G\), and its Lie algebra is perfect. These extension and uniqueness facts are also recorded in Ludewig–Waldorf, Section 2.2 and Lemma 2.3.1.

Consequently, if a loop \(q=e^{2\pi if}\) has a global logarithm \(f\) with zero endpoints and \(f(t)\) commutes with \(\ell(t)\), then

\[
[\widehat q,\widehat\ell]
=\exp\!\left(2\pi i\int B(f,a_\ell)\,dt\right).
\tag{7}
\]

Indeed \(q_s=e^{2\pi isf}\) is a one-parameter subgroup. The adjoint formula computes its lifted commutator with \(\ell\) by differentiation in \(s\); integrating from zero to one proves (7). Thus (7) also applies when the values of \(\ell\) at different times do not commute. In the toral case it is the zero-winding specialization of [Ganter, equation (7.1) and the commutator calculation in Lemma 7.1](https://sigma-journal.com/2018/014/sigma18-014.pdf#page=14).

Functional calculus makes \(v_g\) fixed by \(C_G(g)\). Therefore it is central in the Lie algebra of that centralizer, and \(p_h,p_k,p_{hk},\ell_{h,k}\) lie in \(C_G(g)\) whenever \(h,k\in C_H(g)\). The invariant linear form \(X\mapsto B(v_g,X)\) kills all brackets in that Lie algebra. Applying the product rule in (4) gives the exact identity

\[
B(v_g,a_{\ell_{h,k}}(t))
=\rho'(t)B\bigl(v_g,v_h+v_k-v_{hk}\bigr).
\tag{8}
\]

All conjugations in the product rule disappear after pairing with the central element \(v_g\). This is the step that permits noncommuting \(h,k\).

The logarithm of \(d p_g\) is \(\rho(t)v_g\) on the first half and its reverse on the second. The carry loop is constant on the second half. Substitution of (8) in (7) gives

\[
\frac{\mathsf A_{p_g}(\widehat\ell_{h,k})}
{\widehat\ell_{h,k}}
=\exp\!\left(2\pi iB(v_g,v_h+v_k-v_{hk})
\int_0^1\rho\rho'\,dt\right)
=e^{\pi iB(v_g,v_h+v_k-v_{hk})}.
\tag{9}
\]

The quotient in (9) is a scalar because the underlying loops commute pointwise. It is independent of the vector chosen in \(P_{h,k}\). The half is the exact integral \(\int\rho\rho'=1/2\), independent of the parametrization.

## Inertia multiplication

For commuting \(g,h\), the paths \(p_g,p_h\) commute pointwise. Their identity arrow is therefore a distinguished commutor

\[
\varphi_g(h):p_h p_g\longrightarrow p_g p_h.
\tag{10}
\]

To compare the product of the sections for \(h\) and \(k\) with the section for \(hk\), temporarily take an arrow \(\mu_{h,k}:p_h p_k\to p_{hk}\). Its underlying loop is \(\ell_{h,k}^{-1}\). The commutor transported through this arrow is

\[
(1_{p_g}\otimes\mu_{h,k})
\circ\varphi_g(hk\text{ before transport})
\circ(\mu_{h,k}\otimes1_{p_g})^{-1}.
\tag{11}
\]

Before transport the middle arrow is the identity on \(p_h p_k p_g=p_g p_h p_k\). Tensoring \(\mu_{h,k}\) on the left by \(p_g\) applies \(\mathsf A_{p_g}\); tensoring it on the right does not. Thus (11) has scalar \(\mathsf A_{p_g}(\mu_{h,k})/\mu_{h,k}\), the inverse of (9). This proves (1). Replacing \(\mu_{h,k}\) by any scalar multiple cancels from this quotient. The calculation is consequently an identity of the original carry lines.

The fusion-arrow line \(F_{h,k}=\operatorname{Isom}(p_hp_k,p_{hk})\) is the dual of \(P_{h,k}\), since its underlying loop is the inverse carry. For commuting \(g,h\), one has \(gh=hg\) and \(\ell_{g,h}=\ell_{h,g}\). Hence

\[
F_{h,g}\otimes F_{g,h}^{*}
=P_{h,g}^{*}\otimes P_{g,h}
=P_{g,h}^{*}\otimes P_{g,h}
\xrightarrow{\ \operatorname{ev}\ }\mathbb C.
\tag{12}
\]

This is the geometric commutator frame represented by (10). Swapping \(g,h\) gives the dual ratio and the dual evaluation. Stabilizers may act nontrivially on the individual carry line; they act trivially on its canonical evaluation. No choice of an equivariant lift vector, and no division by a trace, occurs here.

## Class and variance convention

Here is a finite cochain calibration of the gerbe and the inverse in (1). On a toral odd subgroup \(A\), the canonical logarithms lie in \(2\mathbb Z[1/|A|]^N\). Their carries

\[
c(a,b)=v_a+v_b-v_{ab}
\tag{13}
\]

lie in \(L_0=2\mathbb Z^N\subset D_N\). The form \(J=B/2\) takes even integer values on \(L_0\times L_0\). The torus \(\mathfrak t/L_0\) covers the Spin torus with a kernel of two-power order, so the odd subgroup lifts uniquely.

To make the carry-lift normalization explicit, use the symmetric categorical-torus model with \(J=B/2\), pulled back to this cover. In its regressed loop extension, the scalar multiplying the product of the linear lattice-loop lifts for \(m,n\in L_0\) is \((-1)^{J(m,n)}\); see Ganter, equation (7.1) and Lemma 7.5. It is one here because \(J(m,n)\) is even. Thus these lifts multiply by literal addition with no residual lattice phase. Use them for the negative carries in \(\mu_{a,b}\). The same fixed reparametrization \(\rho\) does not change this formula. The action of \(p_a\) on the negative carry lift for \((b,c)\) is \(e^{-\pi iB(v_a,c(b,c))}\), by (9). Therefore the numerator of (15) has no scalar carry-product contribution, and the denominator has exactly this action factor. Their ratio is (14).

Use the usual inhomogeneous coboundary, and set

\[
\alpha(a,b,c)=e^{\pi iB(v_a,c(b,c))}.
\qquad
\delta\!\left[\tfrac12B(v_a,c(b,c))\right]
=\tfrac12B(c(a,b),c(c,d)).
\tag{14}
\]

The right side is integral. It is the cup-square polynomial \(Q\) applied to the lattice-valued extension cocycle. Thus \(\alpha\) is a normalized three-cocycle with exponential Bockstein \(+\lambda\). This fixes the sign of the single global Spin gerbe: restriction of \(H^4(BG;\mathbb Z)\) to the maximal torus is injective. The toral construction and its sign are consistent with [Ganter, Theorem 4.1](https://sigma-journal.com/2018/014/sigma18-014.pdf#page=7), which explicitly uses \(-J\) for the positive characteristic class \(J+J^t\).

Equivalently, temporarily choose normalized fusion arrows \(\mu_{a,b}\) throughout a finite subgroup. In the path model the ratio of

\[
\mu_{ab,c}(\mu_{a,b}\otimes1)
\quad\text{to}\quad
\mu_{a,bc}(1\otimes\mu_{b,c})
\tag{15}
\]

is the right-to-left associator cochain. On the preceding toral cover this ratio is (14), by (9). The left-to-right associator has its inverse. The differential \(+\lambda\) gerbe is therefore understood with the right-to-left anomaly convention, or, in the opposite categorical convention, as the dual of the displayed path category. Its physical/Thom-ideal module uses inverse single transgression. These are explicit variance choices, not a scalar correction of the class.

For the standard single-transgression formula on a centralizer,

\[
(\tau_g\alpha)(h,k)
=\frac{\alpha(g,h,k)\alpha(h,k,g)}{\alpha(h,g,k)},
\tag{16}
\]

the toral formula gives \(\tau_g\alpha=e^{\pi iB(v_g,c(h,k))}\). Equation (1) is precisely its inverse. In the nonabelian case (11) supplies the same inverse-transgression extension without requiring a simultaneously diagonalized triple or a scalar skeleton invariant under conjugation.

## Conjugation and operator realization

The canonical logarithms satisfy \(v_{xgx^{-1}}=\operatorname{Ad}_xv_g\) for every \(x\in G\). Constant loops give a canonical Spin conjugation action on the basic loop extension: the restriction to the simply connected constant group splits uniquely. Consequently (4), all carry lines, (5), (10), and (12) are natural under every ambient Spin conjugation, not merely under \(H\). In particular the numerical formula (1) is invariant under simultaneous conjugation.

For commuting odd elements, \(B(v_g,v_h)\) belongs to \(4\mathbb Z[1/m]\) for an odd \(m\), by simultaneous diagonalization. Thus \(b_g(h)\) and (1) have odd-order values. The formulas also apply to commuting three-elements of an ambient finite Spin group, with multiplication restricted to three-subgroups of the centralizer. Conjugation by all elements of that ambient group remains available.

For the actual positive lattice VOA and \(B^{(g)}=\Delta_{-v_g}B\), \(h\in C_H(g)\) fixes \(v_g\), so its usual action on \(B\) commutes with the Li construction and gives the honest \(K_g(h)\). Equation (2) is therefore an actual projective operator model for the extension just constructed. The Li conformal operator is

\[
L_0^g=L_0-(v_g)_0+\tfrac12B(v_g,v_g).
\tag{17}
\]

Since \(B\) is integrally graded and \(K_g(g)=e^{2\pi i(v_g)_0}\), exponentiating (17) proves (3). This verification fixes the implementer direction; it does not infer it from the anomaly class. All these operators transform by the actual operator \(x\) under ambient conjugation.

If a String trivialization is subsequently specified, its global two-cochain contributes its transgressed factor. In a scalar presentation with \(\delta a=\alpha\), the correction is \(a(h,g)/a(g,h)\): multiplying (2) by it cancels the inverse multiplier. Its diagonal is one, so (3) is preserved. This is one specified gerbe trivialization, not a choice of independent row characters.

## Corner and torus line

This paragraph computes coordinates in the actual toral differential-transgression line already identified in the toral comparison by its full factor of automorphy and normalized Poincaré biextension. It does not infer that identification from curvature alone, or attribute a connection to the Ludewig–Waldorf theorem. The doubled-path calculation explains why its half-phase gauge differs from the full correction obtained in the ordered horizontal gauge. In the conventions of the toral comparison, the honest Li gauge and the ordered horizontal gauge have connection forms

\[
A_K=-2\pi iB(v,dw),
\qquad A_F=2\pi iB(w,dv).
\tag{18}
\]

Passing from \(K\) to \(C=e^{-\pi iB(v,w)}K\) gives the symmetric connection form

\[
A_C=\pi i\bigl(B(w,dv)-B(v,dw)\bigr).
\tag{19}
\]

Here the connection form changes by minus the logarithmic derivative of the coefficient gauge. All three forms have the same curvature. The exact corner term relating (18) and (19) is the same half-area \(\int\rho\rho'=1/2\) occurring in (9); dropping the corner would give the full phase.

For logarithm changes \(v\mapsto v+\ell\), \(w\mapsto w+m\) with \(\ell,m\in2\mathbb Z^N\), the carry factor in this gauge is

\[
C(v+\ell,w+m)
=e^{\pi i[B(\ell,w)-B(v,m)]}C(v,w).
\tag{20}
\]

The potentially additional factor \(e^{-\pi iB(\ell,m)}\) is one on this lattice. This follows either from (18) and the honest Li carry factor \(K(v+\ell,w+m)=e^{2\pi iB(\ell,w)}K(v,w)\), or directly from the symmetric connection. In particular, changing the twist logarithm while keeping the underlying honest operator fixed would omit its lattice-transport character; the canonical logarithms and the carry lines avoid that omission. The linear representatives in the cyclic check of the toral comparison must be transported by (20) when replaced by canonical logarithms for every power.

The map \(S:(v,w)\mapsto(w,-v)\) preserves (19), while the swap \((v,w)\mapsto(w,v)\) takes it to its negative. Together with the original gerbe transgression and the evaluation in (12), these are the connection and duality statements on the torus line itself. They remain valid at zeros of a section. They are the geometric input for a line-level comparison with actual fusion; this note does not deduce such a comparison merely from numerical modular identities.

## Review

The author read back the complete final proof, all twenty displays, and the exact source statements used for the global crossed module, its action, and the toral carry-lift normalization. This included the noncommuting product rule, the inverse carry in (11), the dual fusion-arrow line in (12), the explicit exponential Bockstein, the differential-refinement scope, and the canonical-logarithm transitions. A whitespace check passed.

The research lead completed the sole independent whole-file review and directly checked the cited Ludewig–Waldorf and Ganter statements: **PASS**. The author read back the final clarification that the universal torus comparison and its finite torsion restrictions introduce no new monoidal comparison class. The proof is frozen. The exact separate interface with the actual VOA is the rational-lattice half-turn calculation identifying the frame (12) with \(b_g(h)K_g(h)\); the final spectral/physical composition is a separate review.
