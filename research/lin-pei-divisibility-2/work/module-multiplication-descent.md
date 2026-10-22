# Module multiplication descent

Research date: 2026-10-23. Status: the self-dual midpoint module gives a canonical genuine vertex overorder, obtained by retaining exactly the states whose fields preserve that module. Its discriminant is measured by the original multiplication defect. A nonclosed self-dual lattice cannot be repaired by enlargement or scalar extension: the vertex algebra it generates already contains the fraction field. Normalized intertwiner descent is rigid. Finally, an accepted actual holomorphic VOA has a nonintegral current theta contraction, excluding every perfect integral vertex lattice for that VOA at two, including after ramification. Thus universal elimination of the midpoint's cubic defects is false; the midpoint module theorem remains valid.

The [entry](../ENTRY.md) was reread in full. The target remains the specified full strongly rational holomorphic complex VOA class, without unitarity. The [midpoint theorem](self-dual-module-interpolation.md) is an accepted input. The actual charge-216 example used below comes from the already reviewed [genus-two nonintegrality result](../../lin-pei-divisibility/work/genus-two-nonintegrality.md); its construction and family are not rechecked here. The obstruction concerns a stronger arithmetic premise, not the Lin–Pei conclusion.

## The fixed module and its product image

Use \(S\) for the ramified coefficient DVR supplied by the midpoint theorem, \(F=\operatorname{Frac}(S)\), and \(t\) for a uniformizer. Suppress the base-change prime on the original model. Thus

\[
 M\subseteq L=L^\#\subseteq N=M^\#,
 \qquad L_0=M_0=N_0=S\mathbf1.
 \tag{1}
\]

Every grade is finite free, and the normalized invariant form is denoted \(B\). The midpoint is stable under every \(M\)-mode and the supplied coordinate distributions. The actual generic state-field map satisfies

\[
 Y(M,z)L\subseteq L((z)),\qquad
 Y(L,z)M\subseteq L((z)),\qquad
 Y(L,z)L\subseteq N((z)).
 \tag{2}
\]

Define the graded product lattice

\[
 U=\operatorname{span}_S\{u_mv:u,v\in L,\ m\in\mathbb Z\}.
 \tag{3}
\]

The vacuum gives \(L\subseteq U\), while (2) gives \(U\subseteq N\). Hence every \(U_h\) is finite free of the original rank. Although (3) has arbitrarily many possible inputs, only finitely many generators are required in each grade, since \(N_h\) is a finite module over a DVR. This does not provide a uniform finite generating bound over all grades.

The actual commutator identity shows that \(U\) is an \(M\)-module. For \(a\in M\),

\[
 a_r(u_mv)
 =u_m(a_rv)+\sum_{j\geq0}\binom rj(a_ju)_{r+m-j}v,
 \tag{4}
\]

and every input on the right lies in \(L\). Divided translations and divided positive Möbius operations preserve the span (3) by their integral covariance formulas and the corresponding stability of \(L\). These are the additional coordinate operations used below.

## A canonical vertex overorder

Put

\[
 \mathcal A(L)=
 \{a\in V_F:Y(a,z)L\subseteq L((z))\}.
 \tag{5}
\]

This is the set of actual states whose every mode preserves \(L\). It is not an arbitrary enlargement of an operator algebra.

**Theorem.** There are canonical equalities and inclusions

\[
 \boxed{\mathcal A(L)=U^\#,\qquad
 M\subseteq\mathcal A(L)\subseteq L,\qquad
 \mathcal A(L)^\#=U.}
 \tag{6}
\]

Moreover \(\mathcal A(L)\) is a graded vertex subalgebra of \(V_F\), with the original vacuum and conformal vector, finite free grades, and integral invariant pairing. It is the largest actual-field algebra preserving the fixed module \(L\).

**Proof.** A state \(a\) preserving \(L\) belongs to \(L\), because its \((-1)\)-mode sends the vacuum to \(a\). For \(a\in L\), invariance and the integral mode-adjoint formula give

\[
 B(a,u_mv)=B(u_m^\dagger a,v).
 \tag{7}
\]

The adjoint modes of states in \(L\) are finite integral combinations of modes of their divided positive Möbius transforms, which remain in \(L\). Conversely those adjoint modes span the ordinary mode family integrally: the adjoint transformation is involutive, or equivalently triangular in the finite list of positive Möbius descendants with unit leading coefficient.

Since \(L=L^\#\), condition \(a\in U^\#\) is therefore equivalent to

\[
 Y(L,z)a\subseteq L((z)).
 \tag{8}
\]

Skew symmetry and divided-translation stability identify (8) with \(Y(a,z)L\subseteq L((z))\). This proves the first equality in (6). No separate integrality assumption on coordinate transforms of \(a\) is needed: one first moves the known \(L\)-input across the pairing, then uses skew symmetry.

If \(a,b\in\mathcal A(L)\), then \(a_mb\in L\). The iterate identity

\[
 (a_mb)_r=
 \sum_{j\geq0}(-1)^j\binom mj
 \left(a_{m-j}b_{r+j}-(-1)^m b_{m+r-j}a_j\right)
 \tag{9}
\]

is locally finite on each vector. Every operator on the right preserves \(L\). Thus \(a_mb\in\mathcal A(L)\), proving vertex closure. The vacuum and the original conformal vector belong to \(M\), whose fields preserve \(L\). The grade lattices lie between \(M_h\) and \(L_h\), so they are finite free; the pairing is integral because they lie in \(L\). Dualizing the finite lattice equality \(\mathcal A(L)=U^\#\) gives \(\mathcal A(L)^\#=U\). The asserted maximality follows directly from (5). \(\square\)

The maximality is among actual-field algebras preserving \(L\). A different vertex lattice contained in \(L\) need not act on all of \(L\), so no stronger maximality assertion is made.

## Exact discriminant reduction

There is a perfect finite linking pairing in every grade:

\[
 \boxed{
 (U_h/L_h)\times(L_h/\mathcal A(L)_h)
 \longrightarrow F/S,\qquad
 (\bar x,\bar y)\longmapsto B(x,y)\bmod S.
 }
 \tag{10}
\]

Its two annihilators are \(L_h^\#=L_h\) and \(U_h^\#=\mathcal A(L)_h\). Hence the two finite modules have the same length.

Let

\[
 c_h=\operatorname{length}_S(U_h/L_h),\qquad
 m_h=\operatorname{length}_S(L_h/M_h).
 \tag{11}
\]

Then

\[
 \boxed{
 \begin{aligned}
 \operatorname{length}_S(\mathcal A(L)_h/M_h)&=m_h-c_h,\\
 \operatorname{length}_S(\mathcal A(L)_h^\#/\mathcal A(L)_h)&=2c_h.
 \end{aligned}}
 \tag{12}
\]

The original discriminant length is \(2m_h\). Thus (5) is a canonical genuine vertex overorder whose discriminant is reduced exactly to twice the remaining product-defect length. It preserves the perfect module \(L\). If the defect vanishes in every grade, then \(\mathcal A(L)=L\) and the desired perfect vertex lattice is obtained. If \(c_h=m_h\) in every grade, this construction returns \(M\); strict progress is not automatic.

In terms of the midpoint's finite closure maps, the images of all maps

\[
 (L_a/M_a)\otimes_S(L_b/M_b)
 \longrightarrow N_h/L_h
 \tag{13}
\]

with output grade \(h\) generate \(U_h/L_h\). Their annihilator under the previously constructed linking pairing is exactly \(\mathcal A(L)_h/M_h\). Equivalently, the new state lattice retains the common radical of the actual trilinear closure defects. Equations (10)–(12) quantify the loss of perfectness rather than discarding that defect.

## Enlargement cannot repair a nonclosed self-dual lattice

There is a sharp obstruction to the opposite procedure, namely adjoining all missing products to \(L\).

**Proposition.** The vertex \(S\)-subalgebra of \(V_F\) generated by \(L\) is

\[
 \boxed{
 \langle L\rangle_{\mathrm{vertex}}=
 \begin{cases}
 L,&L\text{ is mode-closed},\\
 V_F,&L\text{ is not mode-closed}.
 \end{cases}}
 \tag{14}
\]

In the second case its vacuum component is \(F\mathbf1\), so it is not an integral model with vacuum \(S\mathbf1\).

**Proof.** If \(x=u_mv\notin L_h\), with \(u,v\in L\), self-duality supplies \(w\in L_h\) with

\[
 \alpha=B(w,x)\notin S.
\]

The finite annihilation operator

\[
 q_w=(-1)^h\sum_{k\geq0}
 \left(\frac{L_1^kw}{k!}\right)_{2h-k-1}
 \tag{15}
\]

uses only states already in \(L\), and satisfies \(q_wx=\alpha\mathbf1\). Thus the generated vertex algebra contains a scalar vacuum of negative valuation. Its repeated \((-1)\)-products give \(S[\alpha]\mathbf1=F\mathbf1\). Since it contains \(L\), it then contains \(F L=V_F\). \(\square\)

In particular, no normalized vertex overorder containing the entire nonclosed \(L\) exists. The obstruction uses only the supplied divided positive Möbius operators on \(L\), not an assumption that an arbitrary proposed overorder has a perfect form.

Nor does extension of scalars repair this same lattice. For a finite DVR extension \(S\to S'\),

\[
 U_{S'}/L_{S'}\cong(U/L)\otimes_S S'.
 \tag{16}
\]

Faithful flatness preserves nonvanishing. Further ramification can change a subsequent choice of lattice; it cannot make the original base-changed \(L\) mode-closed.

More generally, two self-dual lattices for the same normalized form cannot be properly nested. Dualizing \(L\subseteq K=K^\#\) gives \(K\subseteq L^\#=L\). A genuine repair retaining self-duality must therefore replace \(L\) by an incomparable lattice, not enlarge or shrink it.

## Normalized multiplication and vacuum rigidity

The intertwining operator cannot be altered to bypass the fixed-lattice obstruction. Over \(F\), every intertwiner of type \(\binom{V_F}{V_F\ V_F}\) is \(\lambda Y\).

For a direct proof, the derivative axiom makes \(\mathcal I(\mathbf1,z)\) constant, since \(T\mathbf1=0\). Intertwiner Jacobi makes that constant a module endomorphism. Its value on the one-dimensional grade-zero space is scalar, and the vacuum generates the generic adjoint module, so the endomorphism is \(\lambda I\). Weak associativity then determines \(\mathcal I(a,z)=\lambda Y(a,z)\). This argument does not require an additional integral fusion-category theorem.

Consequently the actual integral intertwiner spaces are

\[
 \boxed{
 \begin{aligned}
 \mathcal I\binom{M}{L\ L}
 &=\operatorname{Ann}_S(U/M)\,Y,\\
 \mathcal I\binom{L}{L\ L}
 &=\operatorname{Ann}_S(U/L)\,Y,\\
 \mathcal I\binom{N}{L\ L}
 &=S\,Y.
 \end{aligned}}
 \tag{17}
\]

The annihilators here refer to all grades. They can be zero if the required denominator exponents are unbounded; no such unboundedness is asserted for every target. Equation (17) is an exact criterion, including that possibility.

A normalized product has \(\lambda=1\). Thus normalized output \(L\) exists exactly when the original multiplication closes \(L\). Normalized output \(M\) exists exactly when \(L=M\), because the vacuum input already gives

\[
 Y(\mathbf1,z)L=L\subseteq M.
 \tag{18}
\]

Multiplying by a nonunit scalar clears some denominators only by changing vacuum normalization. A torsion correction with values in a lattice inside \(V_F\) cannot change this conclusion: a map that vanishes generically has zero value in that torsion-free lattice.

The corresponding module rigidity is equally exact:

\[
 \operatorname{Hom}_M(X,Y)
 =\{\lambda\in F:\lambda X\subseteq Y\}
 \tag{19}
\]

for lattice forms of the generic adjoint module. Grade zero forces the scalar of an isomorphism to be a unit. In particular, \(L\cong M\) as integral \(M\)-modules only when \(L=M\). Generic holomorphicity therefore does not identify the midpoint with the integral vacuum object. Its self-duality is relative to the contragredient pairing; that does not supply evaluation with output equal to the integral fusion unit \(M\).

## A coordinate-free current obstruction

There is an actual obstruction to eliminating all defects by choosing a different self-dual lattice. On the current Lie algebra \(V_1\), write

\[
 \kappa(a,b)\mathbf1=a_1b,\qquad [a,b]=a_0b.
 \tag{20}
\]

The normalized invariant VOA form restricts to \(-\kappa\), so perfectness is equivalent for these two forms. For any basis \(e_i\), set

\[
 f_{ijk}=\kappa([e_i,e_j],e_k),\qquad
 (\kappa^{ij})=(\kappa(e_i,e_j))^{-1}.
 \tag{21}
\]

The invariant scalar

\[
 C=\sum_i\operatorname{Tr}_{V_1}
 \bigl(\operatorname{ad}(e_i)\operatorname{ad}(e^i)\bigr)
 \tag{22}
\]

has the closed cubic-tensor expression

\[
 \boxed{
 C=-\sum_{i,j,k,p,q,r}
 f_{ijk}f_{pqr}\kappa^{ip}\kappa^{jq}\kappa^{kr}.
 }
 \tag{23}
\]

This is a theta contraction: two trivalent vertices joined by three inverse-pairing edges. To verify the sign, expand the trace in a dual basis and move the first adjoint action across the invariant pairing; adjoint actions are skew for \(\kappa\).

**Proposition.** If a current lattice is \(\kappa\)-self-dual and closed under the actual Lie bracket, then \(C\in S\). Therefore \(C\notin S\) excludes every graded vertex lattice with perfect normalized invariant pairing and integral state modes.

Indeed, in a basis of a self-dual bracket-closed lattice, both \(f_{ijk}\) and \(\kappa^{ij}\) are integral. Equation (23) proves the claim. The obstruction is invariant under change of basis and choice of integral model.

For the fixed actual target \(V_8\) in the accepted [nonintegrality result](../../lin-pei-divisibility/work/genus-two-nonintegrality.md#actual-seed-and-cyclic-extension),

\[
 c=216,\qquad n=9,\qquad
 (V_8)_1=A_{1,32}^{12},\qquad C=\frac92.
 \tag{24}
\]

Since \(9/2\) is nonintegral in every characteristic-zero DVR above two, including after every finite ramified extension, the proposition excludes a perfect integral graded vertex lattice for this specified holomorphic VOA. Its Lin–Pei divisibility is already known to hold, as recorded in the accepted source. No new family verification is involved.

Thus a universal construction that removes every midpoint cubic defect is false. This is stronger than the absence of a proof of such a construction. It does not affect the self-dual \(M\)-module theorem, because the latter does not make \(L_1\) bracket-closed.

## Quantitative defect that must remain

The same scalar gives a bound on the unavoidable defect of any self-dual midpoint for that target. If \(t^e\) annihilates \(U_1/L_1\), then

\[
 t^e[L_1,L_1]\subseteq L_1.
 \tag{25}
\]

In a basis of the perfect current lattice \(L_1\), equation (25) implies \(t^ef_{ijk}\in S\), while the inverse Gram entries are integral. Therefore

\[
 t^{2e}C\in S,\qquad
 \boxed{e\geq
 \left\lceil\frac{-v_t(C)}2\right\rceil
 \quad\text{if }v_t(C)<0.}
 \tag{26}
\]

The trilinear defect in weight one is exactly

\[
 (L_1/M_1)^{\otimes3}\longrightarrow F/S,\qquad
 (\bar u,\bar v,\bar w)\longmapsto\kappa([u,v],w)\bmod S,
 \tag{27}
\]

up to the harmless sign between \(B\) and \(\kappa\). Hence (23) detects the impossibility of making all of these actual cubic coefficients integral in a self-dual lattice.

If \(e\) is the largest elementary-divisor exponent of \(U_1/L_1\), then its length is at least \(e\). The genuine vertex overorder \(\mathcal A(L)\) from (5) consequently satisfies

\[
 \boxed{
 \operatorname{length}_S
 \bigl(\mathcal A(L)_1^\#/\mathcal A(L)_1\bigr)
 \geq2\left\lceil\frac{-v_t(C)}2\right\rceil.
 }
 \tag{28}
\]

For (24), \(-v_t(C)=v_t(2)>0\). The canonical repair necessarily retains a nonzero weight-one discriminant, regardless of how much ramification was used to construct the perfect module.

## The conformal-line branch retains a proper critical ideal

There is a further restriction on the actual repair when the generic target has

\[
 V_2=F\omega,\qquad c=24n.
 \tag{29}
\]

Let \(P\) be any coordinate-hull type graded vertex model of this target over the coefficient DVR \(S\), with finite free grades, the original conformal vector, normalized vacuum, and the divided coordinate operations used for the contragredient and opposite fields. The [conformal-line saturation lemma](integral-zhu-defect.md#the-conformal-line-is-saturated) gives

\[
 P_2=S\omega,\qquad
 P_2^\#=\frac{1}{12n}S\omega.
 \tag{30}
\]

This applies in particular to the canonical genuine vertex overorder \(P=\mathcal A(L)\). Its grade-two space is still the same conformal line, and the divided translations and positive Möbius operations are inherited through \(U\) and the adjoint description \(\mathcal A(L)=U^\#\).

The [actual opposite-intertwiner construction](primary-sewing-relation.md#the-holomorphic-casimir-transports-the-pairing) has coefficients in the contragredient module:

\[
 Y^{\mathrm{op}}:P^\#\otimes_S P\longrightarrow P^\#((z)),
 \qquad
 Y^{\mathrm{op}}(f,z)a=e^{zT}Y(a,-z)f.
 \tag{31}
\]

After generic extension it is the ordinary field \(Y(f,z)a\), by skew symmetry. Applying it to the dual conformal state from (30) gives

\[
 \frac{L_m}{12n}P_r\subseteq P^\#_{r-m}.
 \tag{32}
\]

In particular, the zero mode yields

\[
 \frac r{12n}P_r\subseteq P_r^\#.
 \tag{33}
\]

Writing \(J_r(P)=B(P_r,P_r)\), the exact consequence is

\[
 \boxed{rJ_r(P)\subseteq12nS,\qquad
 J_n(P)\subseteq12S.}
 \tag{34}
\]

The cancellation of \(n\) in the second inclusion takes place in the characteristic-zero fraction field. It does not invert \(n\) in the coefficient ring. The map in (33) lands in the dual lattice; it is not an assertion that \(L_0/(12n)\) preserves \(P\), and it supplies no divided-trace conclusion by itself.

At either residue characteristic two or three, the critical pairing-value ideal is therefore proper for every such model and every canonical overorder \(\mathcal A(L)\). When \(P_n\ne0\), the [pairing-order projective-dimension theorem](critical-order-descent.md#the-complete-augmentation-tor-calculation) forces infinite projective dimension for the vacuum augmentation of \(S\oplus(P_n\otimes j_n(P_n))\). This concerns that specified pairing suborder; it is not a projective-dimension assertion about the full state order.

The branch (29) is nonempty in the target class: the inherited [one-dimensional weight-two construction](../../lin-pei-divisibility/work/one-dimensional-weight-two-voa.md#result) supplies an actual strongly rational holomorphic example with \(n=2^{10414}\), \(V_1=0\), and \(V_2=F\omega\). Its existence and its own divisibility conclusion are accepted prior results, not reverified here. Thus the canonical repair cannot universally improve the critical pairing-value ideal to a unit ideal, independently of the current-theta obstruction above.

The resulting structure is therefore precise: \(\mathcal A(L)\) is a canonical actual vertex overorder with a quantified discriminant reduction; \(L\) supplies its perfect module pairing; \(U=\mathcal A(L)^\#\) is the natural output of the two-\(L\) intertwiner. The remaining distinction among these three objects is unavoidable in actual members of the target class. A universal divisibility argument must accommodate it rather than replace the integral vacuum algebra by the self-dual module or assume a unit critical pairing-value ideal.
