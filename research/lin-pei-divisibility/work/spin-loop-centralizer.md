# Spin loop centralizer

Status: proved and frozen. Complete author whole-file readback and the research lead's sole independent whole-proof review passed. The Markdown style skill is applied. This note concerns actual operators, centralizer extensions, and logarithm-chart transition lines. It does not prove the full multiplicative anomaly comparison.

## Result

Put \(N=24n\), \(n\geq1\), and let
\[
G=\operatorname{Spin}(2N),\qquad
D=D_N,\qquad
L=D_N^+=D\cup(D+s),\qquad
B=V_L=V_D\oplus V_{D+s}.
\tag{1}
\]
The basic invariant form is \((v,w)=\sum_i v_iw_i\), and \(Q(v)=(v,v)/2\). The cocharacter lattice of \(G\) is \(D\). Its constant action on \(B\) is denoted by \(K\). Both affine summands in (1) have level one.

Let \(g\in G\) have finite order, and choose a Cartan logarithm \(v\) with \(g=\exp(2\pi iv)\). On the underlying vector space \(B\), use the Li module
\[
Y^v(a,z)=Y(\Delta(-v,z)a,z),\qquad
L_0^v=L_0-v_0+Q(v).
\tag{2}
\]
The label \(g\) uses the inverse-monodromy convention of the surrounding notes: Li's literal convention labels \(\Delta(-v)\) by \(\exp(-2\pi iv_0)\). This changes neither the centralizer nor any formula below. No logarithm invariant under \(C_G(g)\) is assumed.

Write \(C=C_G(g)\). The map
\[
\ell_v:C\longrightarrow LG,\qquad
\ell_v(h)(t)=e^{-2\pi itv}h\,e^{2\pi itv}
\tag{3}
\]
is a group homomorphism into smooth periodic loops. Pull back the single basic loop extension:
\[
E_v=\ell_v^*\widehat{LG}.
\tag{4}
\]
There is an actual central-weight-one representation of \(E_v\) on \(B^v\), preserving every \(L_0^v\)-eigenspace and satisfying
\[
U_v(\widehat h)\,Y^v(a,z)\,U_v(\widehat h)^{-1}
=Y^v(K(h)a,z)
\quad\text{for every }a\in B.
\tag{5}
\]
Thus (5) includes all spinor-extension fields. Each lift fibre in (4) identifies with the corresponding line of full-\(B\) intertwiners. Operator composition identifies their multiplication, not only their cohomology class.

The marked lift over \(g\) is
\[
r_v=e^{-\pi i(v,v)}\,\widehat g_{\mathrm{const}},
\qquad
U_v(r_v)=e^{-2\pi iL_0^v},
\tag{6}
\]
where constant Spin loops have their unique splitting. The actual transition lines between different logarithms are lift lines in this same loop extension. They intertwine all fields, compose coherently, and preserve (6). These statements give the operator realization of the loop-model inertia extension, with its marked rotation. Identifying the full VOA fusion anomaly with the basic multiplicative gerbe remains a separate task; it is not inferred from (4)–(6).

Here the loop-model inertia extension means the stabilizer extension obtained from the basic central extension of the circle gauge group. In the trivialization used in (2), the constant connection is \(d+2\pi iv\,dt\); its parallel transport has monodromy \(g^{-1}\), and its stabilizer is exactly (3). The stabilizer equation is \(f'=2\pi i(fv-vf)\), whose solutions are \(f(t)=\ell_v(h)(t)\). Thus (4) is a literal stabilizer pullback, not a name assigned only from an anomaly class.

## Full-field covariance

The Lie algebra of \(C\), after choosing the Cartan containing \(v\), consists of the Cartan and the root spaces with \(\alpha(v)\in\mathbb Z\). For such a root put \(m=\alpha(v)\). The zero modes of the twisted invariant currents are
\[
j_v(e_\alpha)=e_\alpha(-m),
\qquad
j_v(H)=H(0)-(v,H)\,\mathbf1.
\tag{7}
\]
Indeed, the Li operator sends \(e_\alpha\) to \(z^{-m}e_\alpha\), and sends the Cartan current \(H\) to \(H-(v,H)z^{-1}\mathbf1\). The affine bracket gives, with normalized opposite root vectors,
\[
[e_\alpha(-m),e_{-\alpha}(m)]
=h_\alpha(0)-m\,\mathbf1.
\tag{8}
\]
More generally (7) is a Lie algebra homomorphism \(\mathfrak c\to\operatorname{End}(B)\). Its Cartan correction exactly cancels the restricted Kac–Moody cocycle.

[Li, Proposition 5.4](https://arxiv.org/pdf/q-alg/9504022#page=27) constructs (2) for the whole VOA \(B\). For a \(g\)-fixed even current \(x\), taking its zero mode in Li's twisted commutator formula (2.31) gives
\[
[j_v(x),Y^v(a,z)]=Y^v(x(0)a,z)
\qquad(a\in B).
\tag{9}
\]
There is no restriction in (9) to the affine sub-VOA or to primary fields.

These operators preserve shifted energy:
\[
[L_0^v,e_\alpha(-m)]=0,\qquad
[L_0^v,H(0)]=0.
\tag{10}
\]
On a Fock state of charge \(p\in L\) and oscillator degree \(d\geq0\), that energy is \(Q(p-v)+d\). Positivity of the lattice implies a lower bound and finite-dimensional eigenspaces. The usual unitary adjoints pair \(e_\alpha(-m)\) with the normalized \(e_{-\alpha}(m)\); hence the compact real form of \(\mathfrak c\) acts by skew-adjoint matrices on each eigenspace.

Exponentiating on these finite-dimensional spaces integrates \(j_v\) to the universal covering group \(\widetilde C\). Exponentiating (9) proves (5) for this covering action. This assertion is coefficientwise on the algebraic direct sum of energy eigenspaces: each coefficient of a twisted field maps a fixed source eigenspace to a fixed target eigenspace, so differentiation and exponentiation are finite-dimensional at that coefficient. This supplies full-field covariance without an analytic assertion about unsmeared vertex operators.

## Global integration

The centralizer of an element in the compact simply connected group \(G\) is connected; this fact is recalled in [Meinrenken, Section 5.4](https://arxiv.org/pdf/math/0209194#page=16). If \(Q_C\subset D\) denotes the coroot lattice of its root system, then
\[
\pi_1(C)=D/Q_C.
\tag{11}
\]
For \(\lambda\in D\), the torus path \(\exp(2\pi it\lambda)\) closes in \(C\). Its action under the integration of (7) is
\[
\exp\!\bigl(2\pi i(\lambda_0-(v,\lambda))\bigr)
=e^{-2\pi i(v,\lambda)}\,\mathbf1.
\tag{12}
\]
The first factor \(\exp(2\pi i\lambda_0)\) is one on both summands of (1), since every charge in \(L\) pairs integrally with \(D\). For a centralizer coroot \(\alpha^\vee\), the number \((v,\alpha^\vee)=\alpha(v)\) is integral. Consequently the scalar in (12) is a well-defined character \(\rho_v\) of \(D/Q_C\).

The resulting central extension and its representation have the explicit description below. The monodromy description for a compact connected group with a chosen flat splitting is also [Meinrenken, Section 3, equation (3)](https://arxiv.org/pdf/math/0209194#page=8).
\[
E_v\cong
\frac{\widetilde C\times U(1)}
{\{(\lambda,\rho_v(\lambda)^{-1}):\lambda\in\pi_1(C)\}},
\qquad
\rho_v(\lambda)=e^{-2\pi i(v,\lambda)}.
\tag{13}
\]
Here \((c,z)\) acts as \(z\) times the integrated action of \(c\). The graph being divided out therefore acts trivially.

We verify that (13) is the pullback in (4), including its normalization. The tangent map of (3) sends \(e_\alpha\) to the loop \(z^{-m}e_\alpha\) and sends \(H\) to the constant loop \(H\). With the affine convention
\[
[x(a),y(b)]=[x,y](a+b)+a\,\delta_{a+b,0}(x,y)c,
\tag{14}
\]
subtracting \((v,H)c\) gives exactly the splitting (7). Along the torus path in (12), (3) is a path of constant loops. Their canonical Spin splitting has trivial endpoint monodromy; the correction in (7) supplies precisely \(\rho_v(\lambda)\). A central extension of connected \(C\), equipped with this Lie algebra splitting, is obtained from its pullback to \(\widetilde C\) by this monodromy character. This proves (13) for (4), not just equality of Lie algebra cocycles.

Equivalently, the two integrable affine modules in (1) integrate to representations of the same basic \(\widehat{LG}\), with central weight one, and restriction along (3) gives this representation. The required integration theorem is [Toledano Laredo, Theorem 6.1.2](https://arxiv.org/pdf/math/0106195#page=18). The two summands use the same central extension because their levels agree; the constant Spin action is fixed by their zero modes. Equations (7), (12), and (13) also give a finite-dimensional-grade construction of the restriction, independently of Hilbert completion.

The module \(B^v\) is irreducible as a full twisted \(B\)-module: the Li transformation is invertible, and the adjoint \(B\)-module is irreducible. Its endomorphisms are scalars. A nonzero operator in the fibre of (4) over \(h\) satisfies (5); any two full-\(B\) intertwiners implementing the same \(h\) therefore differ by a scalar. Thus (4) gives the entire intertwiner line. This line statement remains valid when a trace vanishes.

## Lattice transition

Choose a normalized bimultiplicative lattice cocycle
\[
\epsilon:L\times L\longrightarrow U(1),
\qquad
\frac{\epsilon(p,q)}{\epsilon(q,p)}=(-1)^{(p,q)}.
\tag{15}
\]
For \(\lambda\in D\), define \(T_\lambda\) on every charge sector by right multiplication:
\[
T_\lambda\bigl(a\,|p\rangle\bigr)
=\epsilon(p,\lambda)\,a\,|p+\lambda\rangle,
\tag{16}
\]
where \(a\) is any monomial in nonzero creation oscillators. Its inverse is the inverse linear operator, with the corresponding cocycle scalar.

The charge shift gives
\[
T_\lambda H(0)T_\lambda^{-1}=H(0)-(\lambda,H),
\qquad
T_\lambda H(k)T_\lambda^{-1}=H(k)\quad(k\ne0).
\tag{17}
\]
Right multiplication commutes with each left lattice multiplication in the vertex operator. Conjugating its charge-power factor therefore gives
\[
T_\lambda Y(e^\beta,z)T_\lambda^{-1}
=z^{-(\lambda,\beta)}Y(e^\beta,z)
\qquad(\beta\in L).
\tag{18}
\]
This is why the order of the arguments in (16) matters. Left multiplication would add the unwanted sign \((-1)^{(\lambda,\beta)}\).

Equations (17) and (18), and the normal-ordered Fock-state formula, imply
\[
T_\lambda Y^v(a,z)T_\lambda^{-1}
=Y^{v+\lambda}(a,z),\qquad
T_\lambda L_0^vT_\lambda^{-1}=L_0^{v+\lambda}
\quad(a\in B).
\tag{19}
\]
In particular (19) holds for all \(\beta\in D+s\), not merely for root-lattice charges. Composition is
\[
T_\lambda T_\mu
=\epsilon(\mu,\lambda)\,T_{\lambda+\mu}.
\tag{20}
\]
Thus the lift cocycle for these translation loops is the transpose of the cocycle in the physical lattice vertex operator.

We identify this particular transition torsor with the actual basic loop extension on both affine summands. For a root \(\alpha\), let \(w_\alpha(z^{-1})\) and \(w_\alpha(1)\) be the standard Chevalley Weyl lifts. Their quotient represents the loop \(z^{-\alpha}\), and put
\[
U_\alpha=w_\alpha(z^{-1})w_\alpha(1)^{-1}.
\tag{21}
\]
Both \(U_\alpha\) and \(T_\alpha\) implement the same affine spectral flow. Their ratio is consequently scalar on each of the two irreducible affine modules in (1); this observation alone would leave an undetermined relative phase.

That phase is fixed explicitly. On the vacuum, the constant Weyl lift is the identity, while \(e_\alpha(-1)\), the normalized opposite mode, and \(h_\alpha(0)-1\) give the two-dimensional \(\mathfrak{sl}_2\)-string of lowest weight \(-1\). Hence \(U_\alpha|0\rangle=|\alpha\rangle=T_\alpha|0\rangle\). Choose a spinor ground weight \(\beta\in D+s\) with \((\alpha,\beta)=0\). Such a weight exists for every \(D_N\) root when \(N\geq3\): for \(\alpha=e_i-e_j\) choose equal signs on those coordinates; for \(\alpha=e_i+e_j\) choose opposite signs, and use another coordinate if needed to impose the spinor parity. The constant root subgroup fixes \(|\beta\rangle\). Its affine \(-1\) string gives
\[
U_\alpha|\beta\rangle
=\epsilon(\alpha,\beta)|\beta+\alpha\rangle
=\epsilon(\beta,\alpha)|\beta+\alpha\rangle
=T_\alpha|\beta\rangle.
\tag{22}
\]
The normalization of the opposite root mode is the one making its bracket with \(e_\alpha\) equal to \(h_\alpha\). It is the same normalization in the Chevalley lift and in the two-dimensional string.

Thus \(U_\alpha=T_\alpha\) on both affine summands. Since roots generate \(D\), (20) identifies the entire \(T_\lambda\)-torsor with the lift torsor of \(z^{-\lambda}\) in the single basic loop extension. No relative phase between \(V_D\) and \(V_{D+s}\) is suppressed.

## Coherent chart transition

For two logarithms \(v,w\) of the same \(g\), define the based loop
\[
a_{w,v}(t)=e^{-2\pi itw}e^{2\pi itv}.
\tag{23}
\]
It is smooth and periodic because \(g\) commutes with both logarithms and \(a_{w,v}(t+1)=a_{w,v}(t)\). We claim that every lift of (23) acts as an isomorphism \(B^v\to B^w\) preserving the \(B\)-state label.

Here is a proof using only the established full-field identities. The maximal tori of connected \(C_G(g)\) are conjugate. Hence
\[
w=\operatorname{Ad}_k(v+\lambda)
\quad\text{for some }k\in C_G(g),\ \lambda\in D.
\tag{24}
\]
Put \(v'=v+\lambda\), and choose a lift in \(E_{v'}\) of \(k\). Then
\[
A_{w,v}
=K(k)\,U_{v'}(\widehat k)^{-1}\,T_\lambda
\tag{25}
\]
intertwines \(Y^v(a,z)\) with \(Y^w(a,z)\) for every \(a\in B\). The middle factor cancels the state action \(K(k)\) introduced by the first factor. At the level of loops, the product in (25) is
\[
k\,\ell_{v'}(k)^{-1}z^{-\lambda}
=e^{-2\pi itw}e^{2\pi itv}
=a_{w,v}(t).
\tag{26}
\]
Thus the actual line of transition operators is precisely the lift line of (23). Different decompositions in (24) give the same line, and lifts differ only by its central scalar.

For a third logarithm \(u\),
\[
a_{u,w}\,a_{w,v}=a_{u,v}.
\tag{27}
\]
Multiplication in \(\widehat{LG}\) therefore gives the transition-line composition, with associative coherence. Equation (20) is its toral-coordinate expression. The same construction is natural under ambient Spin conjugation: constant loops conjugate (3), (23), their lift lines, and their actual operators. A conjugation-invariant choice of logarithm is unnecessary.

## Marked rotation and toral frame

Since \(B\) has integral conformal weights, (2) gives
\[
e^{-2\pi iL_0^v}
=e^{-2\pi iQ(v)}e^{2\pi iv_0}
=e^{-\pi i(v,v)}K(g).
\tag{28}
\]
The loop (3) associated to \(h=g\) is constant, so (28) proves (6) with the stated constant-loop splitting. The operator commutes with the whole centralizer action because that action preserves \(L_0^v\). Equations (19) and (25) carry it to the marked rotation in every other logarithm chart.

This scalar is additional marking data. The unmarked pullback (4), or its cohomology class, would not by itself choose it. Relative to the lift of the path \(\exp(2\pi itv)\) obtained from the Lie algebra splitting \(j_v\), its scalar is \(e^{+\pi i(v,v)}\): that path lift acts as \(\exp(2\pi i(v_0-(v,v)))\). For the central element \(z=-1\) represented by \(v=e_1\), (28) gives the required minus sign. It agrees with the self-braiding computed for the basic String 2-group by [Weis, Corollary 5.2 and Theorem 5.3](https://arxiv.org/pdf/2202.01271#page=19).

For commuting toral logarithms \(v,w\), the corner section in the inverse-inertia convention is
\[
C(v,w)=e^{-\pi i(v,w)}K(h),
\qquad h=e^{2\pi iw}.
\tag{29}
\]
This is the toral half frame, rather than the uncorrected constant-loop section. Its geometric calibration is the same path-corner convention used in [odd Spin inertia half-phase](odd-spin-inertia-half-phase.md): the basic bilinear cocycle integrates over the corner with \(\int_0^1\rho\rho'=1/2\). The [toral lattice carry comparison](toral-lattice-carry-comparison.md) retains the general lattice cocycle and identifies this convention with the actual lattice fusion frame, without the odd-cover simplification. Formula (29) has diagonal (28).

The section itself has a nontrivial chart transformation. For \(\lambda,\mu\in D\), direct conjugation by (16) gives the exact identity
\[
C(v+\lambda,w+\mu)
=e^{\pi i((\lambda,w)-(v,\mu)-(\lambda,\mu))}
\,T_\lambda C(v,w)T_\lambda^{-1}.
\tag{30}
\]
The factor \((-1)^{(\lambda,\mu)}\) must be retained on \(D\). It disappears on the larger even-coordinate cover used in the odd-order calculation, but not in general. On the diagonal \(w=v,\mu=\lambda\), the factor in (30) is \(e^{-\pi i(\lambda,\lambda)}=1\), because \(D\) is even. This verifies marked-rotation gluing directly in lattice coordinates.

## Carry convention and scope

The operator cocycle in (20) fixes the convention needed in the toral carry calculation. If an arrow is represented by a loop lift \(n\), vertical composition is
\[
n_2\circ n_1=n_2n_1.
\tag{31}
\]
Thus the outer carry lift multiplies on the left. To match the toral comparison's notation, put \(c_{g,h}=v_g+v_h-v_{gh}\) and \(d_{g,h}=-c_{g,h}\). The negative-carry arrow is a lift of \(d_{g,h}\), and the two associator composites use respectively
\[
\widehat{d_{gh,k}}\,\widehat{d_{g,h}},
\qquad
\widehat{d_{g,hk}}\,
\mathsf A_{v_g}\bigl(\widehat{d_{h,k}}\bigr).
\tag{32}
\]
With \(\sigma_{\mathrm{loop}}(\lambda,\mu)=\epsilon(\mu,\lambda)\), their carry-product ratio is
\[
\frac{\epsilon(d_{g,h},d_{gh,k})}
{\epsilon(d_{h,k},d_{g,hk})}.
\tag{33}
\]
The path action supplies the separate half-bilinear exponential. In the Fock charts \(J_s(e^p)=\epsilon(p,s)e^{p+s}\), whenever that chosen cocycle has been extended to the rational charge group as in the toral comparison,
\[
J_sT_dJ_{s+d}^{-1}=\epsilon(d,s)\,\mathrm{id}.
\tag{34}
\]
This is the literal carry-frame normalization. It reconciles the right multiplication in (16) with the target-Fock-chart coefficient \(\epsilon(d,s)\); they are not contradictory cocycle orders.

The theorem proves the actual full-\(B\) operator realization, the centralizer extension, its marked lift, and coherent transition lines for logarithms of the same element of \(\operatorname{Spin}(2N)\). It does not identify all VOA fusion associators for noncommuting group elements with the basic multiplicative gerbe. That full anomaly comparison remains an independent hypothesis or theorem before using this result in a global descent argument.

Likewise, a change by \(s\in L\setminus D\) is not a Spin cocharacter. Although an analogous lattice translation operator exists, it is not asserted here to be a lift in \(L\operatorname{Spin}(2N)\). Passing to an ineffective quotient or to a disconnected extension of the loop group requires a separate construction. Throughout this note the group labels are actual Spin elements.

## Universal inertia comparison

We make explicit the passage from the loop-gauge presentation to the conjugation-equivariant inverse-transgression lines of the basic \(\lambda\)-gerbe. This paragraph is in the topological, band-preserving category of gerbes; it does not assert uniqueness of a connection-preserving differential refinement.

Let \(\mathcal A\) be the affine space of smooth circle connections. The relevant central extension is the whole action groupoid
\[
\widehat{LG}\ltimes\mathcal A
\longrightarrow LG\ltimes\mathcal A,
\qquad
(\widehat f_2,f_1\!\cdot A)\circ(\widehat f_1,A)
=(\widehat f_2\widehat f_1,A).
\tag{35}
\]
It is not a separately chosen extension on each centralizer. [Behrend–Xu–Zhang, Corollary 2.2, Proposition 3.2, and Theorem 3.3](https://arxiv.org/pdf/math/0306183#page=5) construct (35), identify its gerbe with the basic conjugation-equivariant gerbe, and give the holonomy Morita functor on arrows as \((f,A)\mapsto(f(0),\operatorname{Hol}(A))\). Their Proposition 3.4 gives the equivalence bibundle \(G\times\mathcal A\). In particular arrow multiplication is the multiplication in the single loop extension. Restricting (35) at the constant connection \(d+2\pi iv\,dt\) gives (4) literally, with its multiplication.

For the convention of (2), use the object coordinate \(g=\operatorname{Hol}(A)^{-1}\). Thus the basic gerbe in the holonomy coordinate is pulled back by inversion. Inversion reverses the primitive degree-three class on \(G\). With the level convention (14), the resulting class is the inverse single transgression of \(+\lambda\); its sign agrees with the toral half frame (29) and the positive-class calibration in the toral carry comparison.

Let \(\mathcal B_{\mathrm{loop}}\) denote the gerbe from (35) on \([G/G]\), in this inverse-holonomy coordinate, and let \(\mathcal I_\lambda^{-}\) be the inverse single transgression of the specified universal basic \(\lambda\)-gerbe. There is one global band-preserving equivalence
\[
\Phi:\mathcal B_{\mathrm{loop}}\xrightarrow{\ \simeq\ }\mathcal I_\lambda^{-}.
\tag{36}
\]
Here is the existence and uniqueness argument, including the relevant degree. The fibration \(G\to EG\times_GG\to BG\) has the identity section. Since \(G\) is simply connected and simple, its Serre spectral sequence gives \(H_G^2(G;\mathbb Z)=0\) and restriction \(H_G^3(G;\mathbb Z)\cong H^3(G;\mathbb Z)\cong\mathbb Z\); the section makes the potential transgression out of degree three zero. The same facts are recorded in [Meinrenken's introduction](https://arxiv.org/pdf/math/0209194#page=1). The generator calculation in the preceding paragraph therefore proves equality of the two global gerbe classes, so a band-preserving equivalence (36) exists. Its isomorphism class is unique because differences of such equivalences are equivariant line bundles, classified by \(H_G^2(G;\mathbb Z)=0\). This is a single comparison on \([G/G]\), before any finite-group restriction.

Restrict the actual equivalence (36) to isotropy at \(g\). After identifying its two objects over the point, it gives line isomorphisms
\[
\iota_v(h):(E_v)_h\xrightarrow{\ \simeq\ }(\mathcal I_\lambda^{-})_g(h),
\qquad
\iota_v(hk)(u_hu_k)
=\iota_v(h)(u_h)\circ\iota_v(k)(u_k).
\tag{37}
\]
The equality is functorial preservation of arrow composition in (35), for all \(h,k\in C_G(g)\); they need not commute with each other. It is not inferred from equality of their row classes in \(H^2(C_G(g);U(1))\).

Changing a representative of (36) introduces a natural two-isomorphism. On an isotropy arrow its component is the same scalar at source and target, and hence cancels. The same applies to the identification of the objects over \(g\). Thus (37) has no independent centralizer-character ambiguity coming from these choices. Because it is obtained from a global equivariant gerbe equivalence, it is natural under ambient conjugation and restriction, and is compatible with the chart transition lines (23)–(27).

The restriction of \(\Phi\) gives the explicit toral insertion comparison, rather than an undetermined toral correction. Use the toral path/carry construction on the smooth torus model \([T/T]\): its logarithm-chart and integral-carry gluing formulas (20), (30), and (33) do not require torsion logarithms. The difference between that comparison and \(\Phi|_{[T/T]}\) is a \(T\)-equivariant line bundle on \(T\), with the conjugation action trivial on the base. Its isotropy character is locally constant in the connected torus \(T\), hence is one fixed weight. At the identity both comparisons preserve the constant Spin splitting: \(\Phi\) does so because a change of that splitting would be a character of \(G\), and the explicit toral comparison has \(v=0\) and \(C(0,w)=K(h)\). Thus this fixed weight is zero. The underlying line bundle contributes the same fibre on both ends of an isotropy arrow and cancels there. The induced toral insertion maps therefore agree.

This supplies the requested identification of the unmarked extension and its multiplication, and identifies the toral corner section and marked lift with (29) and (6). Every \(g\) can be placed in a Cartan, and chart and conjugation naturality transport that calibration. No unique differential connection-preserving comparison is being asserted. Nor does (36), a comparison of single-inertia gerbes, identify the full multiplicative VOA anomaly: the separate scope restriction stated above remains in force.

## Review

The author completed the whole-file readback and checked the necessary universal-inertia supplement after correction. The research lead was the sole independent whole-proof reviewer, read all 37 displays and the toral normalization argument, and passed the proof. That review directly checked the cited Li, Toledano Laredo, Meinrenken, and Behrend–Xu–Zhang passages, including their scope. The final status and this review record received an author metadata readback. The proof is frozen; no additional reviewer was used.
