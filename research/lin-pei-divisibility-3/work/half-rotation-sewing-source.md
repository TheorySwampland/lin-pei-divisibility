# A half-rotation source at the original node

Research date: 2026-10-28. The actual grading involution gives an integral half-rotation of one original propagator leg and an exact involution of the weighted mode-bar chain source. Its comparison with absolute energy is literal. A local stress-current Cartan homotopy compares the two node lifts, but does not provide the missing global comparison. The two physical transpose endpoints admit a finite integral comparison through the cluster at \(\pm1\); after retaining the original division by twelve, its correction still has a unit multiple of the selected dyadic trace. No marked cancellation is proved. These are author derivations awaiting independent review.

The unit [ENTRY.md](../ENTRY.md) was reread in full. The accepted node, Ward, and physical transpose constructions are used with their stated scope. The parent [physical half-rotation note](physical-half-rotation-duality.md) constructs the involution on the full Ward source.

## Original propagator and grading involution

Let \(S\) be the accepted conformal seed, and let \(S_m^*=\operatorname{Hom}_R(S_m,R)\). Keep the canonical coevaluation

\[
c_m=\sum_i e_{m,i}\otimes e_m^i,
\qquad \Delta_N(q)=\sum_{m=0}^Nq^m c_m.
\]

Under the original invariant form the second factor is \(S_m^\#\), with its original inverse Gram matrix. Define \(J=(-1)^{L_0}\), which preserves both the seed and its physical dual. Then

\[
(J\otimes1)\Delta_N(q)=\Delta_N(-q)
=(1\otimes J^{\mathsf t})\Delta_N(q).
\]

This changes one leg. Applying \(J\) to both legs would cancel the required sign.

## Exact weighted chain involution

Use the actual weighted cyclic-bar source of [nodal-twisted-trace.md](nodal-twisted-trace.md#a-weighted-cyclic-bar-complex-of-the-actual-mode-category). A cyclic path with maximum grade \(M\) has a face coefficient \(q^{M-M_{\rm face}}\). Define

\[
\mathcal J\bigl(f(q)x\bigr)=(-1)^M f(-q)x.
\]

The face weights give \(\mathcal Jd=d\mathcal J\) and \(\mathcal J^2=1\). With the original absolute-energy chain operator \(\mathcal E=\Theta+M\), for every odd \(n\) one has the exact modulo-four identity

\[
\boxed{2\mathcal E-n=-n\mathcal J\pmod4.}
\]

On a monomial of absolute energy \(r+M\), this is the integer identity \(2(r+M)-n\equiv-n(-1)^{r+M}\pmod4\). If a face has maximum grade \(M'\), its factor \(q^{M-M'}\) supplies exactly the extra sign needed for the chain identity. On a path cut at grade \(m\), the original cut factor \(q^{M-m}\) supplies the same sign: the operation is one propagator-leg insertion of \(J\), with the coefficient substitution, independently of the cut.

This uses the full integral mode-category source before passage to its matrix image. The further map from the global current complex, with \(\nabla_{\rm raw}\), to this mode-bar complex, with \(\mathcal E\), is not established by their common scalar trace. A degree-one return primitive by itself also does not provide a homotopy through every chain degree.

## Actual paired node transport

Write \(\sigma f(q)=f(-q)\). The local plumbing map is

\[
(x,y,q)\longmapsto(-x,y,-q),\qquad xy=q.
\tag{1}
\]

It preserves \(dx/x=-dy/y\). The state action on the first branch is \(J\), while the full divided-\(L_1\) opposite branch is transported with it. The original physical form obeys \(B(Ju,Jv)=B(u,v)\), so the physical dual and its Gram denominator are unchanged.

For an actual mode word \(T\) of degree \(d\), one has \(JTJ^{-1}=(-1)^dT\). Its paired residue is

\[
D_T(q)=q^{d_+}(T\otimes1)-q^{d_-}(1\otimes T^{\mathsf t}),
\qquad d_\pm=\max(\pm d,0).
\tag{2}
\]

The combined semilinear map \(\mathcal R_{\rm nd}=(J\otimes1)\sigma\) fixes \(\Delta_N(q)\) and gives

\[
\boxed{\mathcal R_{\rm nd}D_T(q)\mathcal R_{\rm nd}^{-1}
=(-1)^{d_-}D_T(q).}
\tag{3}
\]

Equivalently, inserting \(J\) alone sends \(\Delta_N(q)\) to \(\Delta_N(-q)\), which is killed by \(D_T(-q)\). These two descriptions must not be combined by inserting the sign twice. All finite-cutoff terms retain the original nonnegative powers of \(q\).

Formula (3) transports the actual paired current Lie algebra and its literal relation complex. It does not treat independent branch residues as global currents. The same substitution applies to a mixed dual insertion, retaining both output dual legs and the full intertwining commutator. For a constant inserted state \(v\), its raw trace is

\[
\mathsf Z_-(v;q)=\operatorname{Tr}_V(Jo(v)q^{L_0})
=\mathsf Z(v;-q),\qquad
\mathsf Z_-(\mathbf1;q)=P(-q).
\tag{4}
\]

For a coefficient-valued state the semilinear comparison also substitutes \(-q\) in its coefficients. In particular, the actual divided stress mark \(e=\omega/12\) has negative mixed trace \(\Theta P(-q)/12\), with its relative-trace meaning retained.

## A local inner-current comparison

The accepted Ward vector field on the node is

\[
\mathcal Hx=-\zeta x,\qquad
\mathcal Hy=(1+\zeta)y,\qquad
\mathcal Hq=q,
\qquad
\zeta=\sum_{r\ge1}\frac{y^r-x^r}{1-q^r}.
\tag{5}
\]

Let \(\mathcal D_0x=x\), \(\mathcal D_0y=0\), and \(\mathcal D_0q=q\). Modulo four, \(1+2\mathcal D_0\) is the one-branch coefficient map (1). The difference of the lifts is

\[
\mathcal D_0-\mathcal H
=(1+\zeta)(x\partial_x-y\partial_y).
\tag{6}
\]

It is a relative vector field regular on the formal node. Its actual matched stress current is

\[
\xi=(1+\zeta)E_\omega\,d\log x.
\tag{7}
\]

The complete Virasoro commutator identifies the difference of local current derivations with the inner derivation of (7), including the central term. On the literal current chain complex, inserting \(\xi\) in the first current slot gives the Cartan formula

\[
d\iota_\xi+\iota_\xi d=\mathcal L_\xi.
\tag{8}
\]

The right side includes the action on the coefficient module and brackets with every current slot. Hence the two local modulo-four lifts differ by the homotopy \(2\iota_\xi\), with opposite residues retained; the sign convention is immaterial because \(2=-2\) modulo four. This is a literal local current-complex statement, not an assertion that an underived Chevalley complex computes all derived groups over the DVR. The inner operation also has its standard derived implementation through the enveloping-algebra unit \(1+2\xi\), whose augmentation is one.

This comparison does not globalize for free. On the multiplicative cover, \(\zeta(qx,q)=\zeta(x,q)-1\). Thus (6) is not periodic and is not a global relative current. At the marked point \(z=x-1\), it has the retained simple pole. Declaring (7) a global Ward boundary would discard the missing external stress correction.

The universal Tate geometry independently excludes a global curve isomorphism covering this substitution. Its normalized invariant has

\[
j(q)=q^{-1}+744+O(q),\qquad
j(-q)=-q^{-1}+744+O(q).
\tag{9}
\]

Their leading difference \(2q^{-1}\) is nonzero even over \(R/4R\). The local node map and the punctured infinitesimal Ward map therefore cannot extend to an isomorphism of the complete Tate curves. This does not exclude a more general chain comparison. The normalization in (9) is [Silverman, *The Arithmetic of Elliptic Curves*, Appendix C, §14](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf).

## Both vacuum factors and the physical adjoint

Let \(H=\Theta P/P\). Normalizing on the negative family gives \(\sigma\pi\); comparing in the fixed positive normalization introduces

\[
c(q)=\frac{P(-q)}{P(q)},\qquad c(q)c(-q)=1.
\tag{10}
\]

On the integral primal source, the actual Ward involution \(\mathcal R=1+2\nabla_{\rm raw}\) and scalar intertwining give

\[
\pi(\mathcal Rv)\equiv c(q)\sigma(\pi(v))\pmod4.
\tag{11}
\]

Here \(1+2\Theta=\sigma\) on integral scalar series modulo four. On a bounded dual insertion the analogous congruence is initially in its fractional coefficient lattice; it cannot be silently reduced modulo \(4R\). On the vacuum, (11) retains \(\pi(\mathcal R\mathbf1)=1+2H\); it does not replace the actual state \(\mathbf1+2\omega\) by the vacuum.

With two raw trace legs the complete factor is

\[
\boxed{W(q)=P(q)P(-q),\qquad
\Theta W/W=H(q)+H(-q).}
\tag{12}
\]

Its odd coefficients vanish. At odd critical degree the two stress contractions \([q^n](\Theta P(q))P(-q)\) and \([q^n]P(q)\Theta P(-q)\) are negatives of each other; neither has separately been shown to vanish.

Keeping the original physical form as the second factor gives the explicit coefficient-state pairing

\[
\mathcal B_W(u,v)=[q^n]\bigl(W(q)B(u(q),v(-q))\bigr).
\tag{13}
\]

On the stress summand its multiplier remains \(12n\). A coefficient \(a(q)\) has adjoint \(a(-q)\), and \(\Theta^\dagger=n-\Theta-\Theta W/W\). Therefore, for the raw state operator \(\nabla_{\rm raw}=\Theta+\mathcal A(q)\),

\[
\boxed{\nabla_{\rm raw}^{\dagger}
=n-\Theta-H(q)-H(-q)+\mathcal A(-q)^\star.}
\tag{14}
\]

The star is the original invariant-form transpose. The state operator is not replaced by a scalar logarithmic derivative. Normalizing the source operator itself adds its corresponding displayed \(H\)-term as in the earlier gauge comparison.

## The two stress endpoints and their integral cluster

The accepted [physical transpose source](physical-critical-adjoint.md#a-finite-integral-two-point-realization) has, for every \(r\mid m\), the \(q^m\)-coefficient endpoints

\[
-\mathcal F_r(T)\omega\text{ at }w=0,
\qquad -\mathcal F_r(-T)\omega\text{ at }w=-1,
\quad
\mathcal F_r(T)\omega=
\sum_{a=0}^{r-2}\binom{r+1}{a+3}T^{[a]}\omega.
\tag{15}
\]

The sphere half-turn \(w\mapsto-w\) sends these to \(-\mathcal F_r(-T)\omega\) at zero and \(-\mathcal F_r(T)\omega\) at \(+1\). Including \(q\mapsto-q\) supplies the further coefficient \((-1)^m\). This is a map of the two rational-normalization sources, not the global Tate isomorphism excluded by (9). At \(q^2\), the actual pairs are \(-\omega_0-\omega_{-1}\) and \(-\omega_0-\omega_{+1}\).

The endpoints \(\pm1\) meet in residue characteristic two. Their common finite-flat divisor has algebra

\[
B_\pm=R[w]/(w^2-1),\qquad \varepsilon(a+bw)=b.
\tag{16}
\]

Over the generic field this functional is the sum of residues of \(f(w)dw/(w^2-1)\), namely \((f(1)-f(-1))/2\). Its integral product pairing has Gram matrix \(\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)\). The separate endpoint idempotents \((1\pm w)/2\) are not integral. Consequently an argument requiring two disjoint integral markings cannot split this cluster without recording the factor two.

The actual Hasse translation supplies a finite comparison at every dyadic precision:

\[
\mathcal D_2=\frac{e^{2T}-1}{2}
=\sum_{a\ge1}2^{a-1}T^{[a]}.
\tag{17}
\]

Modulo any fixed power of two only finitely many terms occur, so no infinite state sum is required here. On the primal source modulo four it is \(T+2T^{[2]}\). Since

\[
o(T^{[a]}\omega)=(-1)^a(a+1)L_0,
\tag{18}
\]

the primal two-term polynomial has zero mode \(4L_0\), which vanishes modulo four.

The original physical division changes that conclusion. For \(e=\omega/12\), this two-term polynomial has zero mode \(L_0/3\), and reduction modulo \(4L_e\) is not a reduction of its ordinary trace modulo \(4R\). To compute the latter, retain (17) modulo sixteen on the state source, through \(a=4\). Its primal zero mode is

\[
o\bigl((T+2T^{[2]}+4T^{[3]}+8T^{[4]})\omega\bigr)
=(-2+6-16+40)L_0=28L_0.
\tag{19}
\]

After dividing by twelve this is \(7L_0/3\). Every omitted state coefficient is divisible by sixteen, and the selected evaluator has denominator at most twelve, so its omitted ordinary trace is divisible by four at the dyadic prime. The completed scalar sum confirms the same normalization:

\[
\boxed{o(\mathcal D_2\omega)=-\frac49L_0,
\qquad o(\mathcal D_2e)=-\frac1{27}L_0.}
\tag{20}
\]

Equation (19) suffices at finite precision, since \(-1/27\equiv7/3\pmod{4R}\). The critical trace of the actual dual endpoint correction is a unit multiple of \(nD\). The integral cluster correction therefore does not eliminate the selected dyadic obstruction. Its primal modulo-four vanishing cannot be divided by the original stress normalization.

## Remaining global comparison

The one-leg node map, weighted mode-bar involution, and exact energy identity are actual constructions with the original coevaluation retained. Equation (8) gives the local inner-current comparison. Equations (12), (14), and (15)–(20) fix the vacuum and endpoint data that must be carried globally.

The remaining assertion is a chain map or homotopy through all degrees from the full global current source to the weighted mode-bar source, carrying \(\nabla_{\rm raw}\) to absolute energy and transporting both endpoint fibers. A degree-one return primitive is a useful component but does not establish the higher compatibility. The local node homotopy, the even product \(P(q)P(-q)\), and the finite-flat residue pairing do not independently prove the marked quadratic cancellation.
