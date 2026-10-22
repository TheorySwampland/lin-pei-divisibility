# Fractional leg descent

Research date: 2026-10-23. Status: the original row-integrality premise suffices for a canonical corrected row module and an actual global current chain carrying the original linking value. The difference from midpoint descent is a finite module dual to the fractional-leg defect. An actual mode presentation records all its relation corrections; its pairing requires a quartic term when that defect is nonzero. A separate exact criterion describes descent of the linking class after an integral coboundary correction. No holomorphic cancellation or universal Lin–Pei divisibility is proved.

The [entry](../ENTRY.md) was reread in full. The [marked defect comparison](marked-defect-characteristic.md), [actual midpoint module](self-dual-module-interpolation.md), [colored row order](colored-sewing-composition.md), and [global periodized current](ward-linking-comparison.md#an-actual-global-current-for-the-selected-collision) are accepted inputs. This note addresses their original-row versus midpoint premise gap. Prior proofs are not independently re-audited.

## The fractional-leg defect

Work over the coefficient DVR \(S\), with fraction field \(F\), uniformizer \(t\), and actual lattices

\[
 A\subseteq L=L^\#\subseteq U=A^\#,\qquad
 U=\operatorname{span}_S Y(L)L.
 \tag{1}
\]

Write

\[
 H=L/A,\qquad K=U/L,\qquad D=U/A.
 \tag{2}
\]

The full actual mode defect and the perfect linking pairing are

\[
 \mu_m:H_a\otimes H_b\longrightarrow K_{a+b-m-1},
 \qquad
 \lambda:K_h\times H_h\longrightarrow F/S,
 \tag{3}
\]

\[
 \beta_m(x,y,z)=\lambda(\mu_m(x,y),z).
 \tag{4}
\]

Fix a nonzero critical lattice \(P=A_n\) of rank \(d_n\). Let \(\nu=u/a_\nu\notin S\), where \(u\) is a unit and \(a_\nu=t^s\), \(s>0\). Integral \(\nu\) has zero selected value in \(F/S\) and needs no correction of this kind.

Assume only the original row premise

\[
 \boxed{\nu B(P,P)\subseteq S
 \quad\Longleftrightarrow\quad \nu P\subseteq U_n.}
 \tag{5}
\]

The precise failure of the stronger midpoint premise is the actual map

\[
 \boxed{
 \delta_\nu:P\longrightarrow K_n,\qquad
 p\longmapsto\nu p+L_n.
 }
 \tag{6}
\]

It vanishes exactly when \(\nu P\subseteq L_n\). Its image \(T_\nu\) is killed by \(a_\nu\), because \(a_\nu\nu P=uP\subseteq L_n\).

## The canonical corrected row module

Define actual graded \(A\)-modules

\[
 \boxed{
 C_\nu=L\cap\nu^{-1}U=L\cap a_\nu U,\qquad
 \mathcal Q_\nu=U/C_\nu,\qquad
 \mathcal E_\nu=(\nu A+L)/A.
 }
 \tag{7}
\]

The equality of the two intersections uses that \(u\) is a unit. Intersections, sums, and quotients of the indicated actual modules preserve every \(A\)-mode. Their supplied divided coordinate operators are preserved as well. In particular, these are external modules for the actual current construction, not arbitrary finite coefficient modules.

The invariant form gives a perfect graded linking pairing

\[
 \mathcal Q_{\nu,h}\times\mathcal E_{\nu,h}
 \longrightarrow F/S,\qquad
 (X+C_\nu,\nu a+l+A)\longmapsto B(X,\nu a+l)\bmod S.
 \tag{8}
\]

Indeed, \(U=A^\#\), and
\((\nu A+L)^\#=\nu^{-1}U\cap L=C_\nu\). These finite lattice dualities prove both well-definedness and perfectness.

Under (5), in the selected grade there are inclusions

\[
 A_n\subseteq C_{\nu,n}\subseteq L_n,\qquad
 H_n\subseteq\mathcal E_{\nu,n}\subseteq D_n,
 \tag{9}
\]

and dual short exact sequences

\[
 0\longrightarrow H_n
 \longrightarrow\mathcal E_{\nu,n}
 \longrightarrow T_\nu
 \longrightarrow0,
 \tag{10}
\]

\[
 \boxed{
 0\longrightarrow R_\nu:=L_n/C_{\nu,n}
 \longrightarrow\mathcal Q_{\nu,n}
 \longrightarrow K_n
 \longrightarrow0.
 }
 \tag{11}
\]

For (9), condition (5) is equivalent to \(A_n\subseteq\nu^{-1}U_n\); the other inclusion follows from \(\nu P\subseteq U_n\). The last map of (10) takes \(\nu p+l+A\) to \(\nu p+L\), so its image is exactly \(T_\nu\).

The duality of the correction is explicit:

\[
 \boxed{
 R_\nu\times T_\nu\longrightarrow F/S,\qquad
 (l+C_{\nu,n},\delta_\nu p)
 \longmapsto\nu B(l,p)\bmod S.
 }
 \tag{12}
\]

This is perfect. It is the restriction of the perfect \(H_n\)-\(K_n\) pairing; the annihilator in \(L_n\) is exactly \(C_{\nu,n}\). Thus

\[
 R_\nu=0\iff\delta_\nu=0,\qquad a_\nu R_\nu=0.
 \tag{13}
\]

The correction has an exact denominator bound. If
\(\operatorname{Ann}_S(K_n)=t^{e_n}S\), then

\[
 \boxed{
 \operatorname{Ann}_S(\mathcal Q_{\nu,n})
 =\operatorname{Ann}_S(K_n)\cap a_\nu S
 =t^{\max(e_n,s)}S.
 }
 \tag{14}
\]

For a scalar \(b\), the inclusion \(bU_n\subseteq L_n\cap a_\nu U_n\) is equivalent to the two separate inclusions. Since \(U_n\) is nonzero and free, \(bU_n\subseteq a_\nu U_n\) is equivalent to \(b\in a_\nu S\). This proves (14).

## The largest midpoint row enlargement retaining the cochain

For a row lattice \(W\) between \(A_n\) and \(U_n\), let

\[
 Q(W)=B(W,-)|_P,\qquad
 \Lambda_W=
 \begin{pmatrix}
 S&Q(W)\\
 P&S1_P+P\otimes Q(W)
 \end{pmatrix}.
 \tag{15}
\]

Its fractional partial-trace cochain \(\nu t_Pb\) is integral exactly when
\(\nu B(P,W)\subseteq S\). Among all \(W\subseteq L_n\), this is precisely the condition

\[
 W\subseteq L_n\cap\nu^{-1}U_n=C_{\nu,n}.
 \tag{16}
\]

Therefore \(C_{\nu,n}\) is the unique largest row lattice inside the midpoint on which the original fractional cochain remains integral. Under (5), there is an actual inclusion

\[
 \Lambda_{A_n}\subseteq\Lambda_{C_{\nu,n}}\subseteq\Lambda_{L_n},
 \tag{17}
\]

and the original cochain is literally the restriction of the cochain on \(\Lambda_{C_{\nu,n}}\).

Choose a basis \(p_i\) of \(P\) and its \(B\)-dual basis \(p^i\in U_n\). The free-lattice coevaluation gives the canonical element

\[
 \boxed{
 \chi_\nu=\sum_i p_i\otimes(p^i+C_{\nu,n})
 \in P\otimes\mathcal Q_{\nu,n}.
 }
 \tag{18}
\]

It is the image of the original-row coevaluation in \(P\otimes D_n\), and it projects to the midpoint coevaluation \(\chi_L\in P\otimes K_n\). No splitting of (11) is needed.

The column-row tensor block embeds in the relative Hochschild complex for
\(\Lambda_{C_{\nu,n}}\subseteq\Lambda_{U_n}\). The chain represented by (18) is a relative cycle because its full-order lift has boundary

\[
 b\sum_i C_{p_i}|A_{p^i}=e_P-d_ne_{\mathrm{vac}}
 \in\Lambda_{C_{\nu,n}}.
 \tag{19}
\]

Its connecting class is consequently

\[
 \alpha_{C_\nu}=[e_P-d_ne_{\mathrm{vac}}],
 \qquad
 \operatorname{Ann}_S(\alpha_{C_\nu})
 =\operatorname{Ann}_S(\mathcal Q_{\nu,n}).
 \tag{20}
\]

The original \(\alpha_A\) maps to \(\alpha_{C_\nu}\), and the integral cochain is preserved by restriction. Hence its previously defined linking value is preserved:

\[
 \ell_\nu(\alpha_A)
 =\ell_\nu(\alpha_{C_\nu})
 =\nu d_n\bmod S.
 \tag{21}
\]

This is descent along an actual allowed row enlargement. It does not assume that the same raw cochain is integral on all midpoint rows.

## An actual mode presentation retains every relation correction

The torsion module \(\bigoplus H_a\otimes H_b\) cannot be lifted linearly into the free lattice \(U_n\). To retain actual product lifts, use the free coefficient-module presentation

\[
 \widetilde{\mathcal W}_n
 =\bigoplus_{a+b-m-1=n}L_a\otimes_SL_b,\qquad
 \varepsilon:\widetilde{\mathcal W}_n\twoheadrightarrow U_n,
 \quad u\otimes v\longmapsto u_mv.
 \tag{22}
\]

Surjectivity is the definition of \(U\). Direct sums have finite-support elements, so all expressions below use finitely many actual products. No finiteness claim about this entire presentation is needed.

Put

\[
 Z_L=\varepsilon^{-1}(L_n),\qquad
 Z_C=\varepsilon^{-1}(C_{\nu,n}),\qquad
 \rho_\nu:Z_L\longrightarrow R_\nu,\quad
 z\longmapsto\varepsilon z+C_{\nu,n}.
 \tag{23}
\]

Then (11) is the exact presentation

\[
 K_n=\widetilde{\mathcal W}_n/Z_L,\quad
 \mathcal Q_{\nu,n}=\widetilde{\mathcal W}_n/Z_C,\quad
 R_\nu=Z_L/Z_C.
 \tag{24}
\]

Equivalently, it is the pushout of the coefficient-module presentation
\(Z_L\hookrightarrow\widetilde{\mathcal W}_n\) along \(\rho_\nu\):

\[
 \boxed{
 \mathcal Q_{\nu,n}
 \cong
 (\widetilde{\mathcal W}_n\oplus R_\nu)/
 \{(z,-\rho_\nu z):z\in Z_L\}.
 }
 \tag{25}
\]

This records every relation, not merely those obtained from a chosen list of Borcherds identities. It is a coefficient-module presentation of the already actual module (7); no tensor-product vertex-module structure is asserted on (22).

The usual \(\mu\)-presentation is obtained by reducing the inputs of (22) modulo \(A\), and then reducing the output modulo \(L\). Relations with an \(A\)-input have output in \(L\), but that output need not lie in \(C_{\nu,n}\). Thus discarding those relations would discard \(\rho_\nu\), exactly the correction in (25).

More precisely, choose any lift
\(\kappa\in P\otimes\widetilde{\mathcal W}_n\) of the midpoint coevaluation \(\chi_L\). Such a lift exists because \(P\) is free. Let
\(\mathbf c=\sum_i p_i\otimes p^i\in P\otimes U_n\). Then

\[
 h_\kappa=\mathbf c-(1\otimes\varepsilon)\kappa
 \in P\otimes L_n.
 \tag{26}
\]

Reducing the two terms modulo \(C_{\nu,n}\) gives

\[
 \boxed{
 \chi_\nu=\widetilde\kappa+\overline h_\kappa,
 \qquad
 \overline h_\kappa\in P\otimes R_\nu.
 }
 \tag{27}
\]

Changing \(\kappa\) by \(z\in P\otimes Z_L\) changes the first term by
\((1\otimes\rho_\nu)z\) and the second by its negative. The same cancellation holds after applying the actual column-row bar map. Thus a \(\mu\)-presentation plus its relation correction gives the canonical relative chain (18), independently of all product choices.

The scalar attached to a relation is itself an actual cubic value:

\[
 \boxed{
 B(\varepsilon z,\nu p)\bmod S
 =\lambda(\delta_\nu p,\varepsilon z+A_n).
 }
 \tag{28}
\]

Any actual \(\mu\)-presentation of \(\delta_\nu p\) converts the right side into a sum of the original \(\beta_m\). Equation (28) is the precise pairing of the fractional-leg defect with the relation correction. It vanishes for every relation when \(\delta_\nu=0\), but is retained in general.

## A cubic and quartic chain pairing

There is a useful direct model before quotienting the rows by \(C_\nu\). Write \(Z=Z_L\) and
\(\sigma(z)=\varepsilon z+A_n\in H_n\). The two-term coefficient complex

\[
 \boxed{
 \mathcal P_1=Z
 \ \xrightarrow{\ \partial z=(-\sigma z,z)\ }
 \mathcal P_0=H_n\oplus\widetilde{\mathcal W}_n
 }
 \tag{29}
\]

has zero first homology and zeroth homology \(D_n\). The map to \(D_n\) sends
\((h,\xi)\) to \(\widetilde h+\varepsilon\xi+A_n\); it is independent of the lift \(\widetilde h\in L_n\). Its kernel is exactly the displayed image.

Define the actual pairings

\[
 b(\xi,h)=B(\varepsilon\xi,\widetilde h)\bmod S,
 \qquad
 q(\xi,\eta)=B(\varepsilon\xi,\varepsilon\eta)\bmod S.
 \tag{30}
\]

The first is the sum of the corresponding cubic tensors \(\beta_m\). The second uses two actual products of two \(L\)-states. It is a bilinear four-point coefficient; no quadratic refinement or division by \(2\) is intended.

For \(z,z'\in Z\), the exact relation identities are

\[
 \boxed{
 b(z,h)=0,\qquad
 q(z,\eta)=b(\eta,\sigma z),\qquad
 q(z,z')=0.
 }
 \tag{31}
\]

They follow respectively from \(B(L_n,L_n)\subseteq S\) and the definitions. Therefore the degree-zero chain pairing

\[
 \boxed{
 G((h,\xi),(h',\eta))
 =b(\xi,h')+b(\eta,h)+q(\xi,\eta)
 }
 \tag{32}
\]

annihilates boundaries in either argument. It descends to the original perfect linking form on \(D_n\), with coefficient one.

This is an actual two-term comparison carrying the cubic tensor, all product relations, and their quartic correction. It is not a fictitious bilinear form on \(K_n\times K_n\): in general \(q\) alone does not descend to that quotient, and the second identity of (31) states its exact failure.

Quotienting the \(H_n\)-summand of (29) by \(C_{\nu,n}/A_n\) gives the presentation

\[
 Z_L\longrightarrow R_\nu\oplus\widetilde{\mathcal W}_n
 \longrightarrow\mathcal Q_{\nu,n}\longrightarrow0
 \tag{33}
\]

of (25). Pairing (32) against the submodule
\(\mathcal E_{\nu,n}\subseteq D_n\) descends through that quotient, since
\(\mathcal E_{\nu,n}\) is exactly the annihilator of \(C_{\nu,n}/A_n\). Thus the chain pairing realizes (8) and the corrected comparison (27).

## The corrected evaluation is the original linking value

Under only (5), the fractional leg has the canonical actual value

\[
 \widetilde r_\nu:P\longrightarrow\mathcal E_{\nu,n},
 \qquad p\longmapsto\nu p+A_n.
 \tag{34}
\]

Combining (8), (18), and (34) gives

\[
 \boxed{
 \sum_i\left\langle p^i+C_{\nu,n},\widetilde r_\nu(p_i)\right\rangle
 =\nu d_n\bmod S
 =\ell_\nu(\alpha_A).
 }
 \tag{35}
\]

The equality on the right is the earlier colored linking, transported by (17)–(21). The form and the module on the left are defined independently by the actual lattices.

The expression in actual OPE coefficients is explicit. Choose, separately for each basis vector, finite product lifts

\[
 p^i=l_i+X_i,\qquad
 \nu p_i=h_i+Y_i,\qquad l_i,h_i\in L_n,
 \tag{36}
\]

where \(X_i,Y_i\) are finite sums of actual products of two \(L\)-states. Their classes modulo \(L_n\) are respectively \(p^i+L_n\) and \(\delta_\nu p_i\). Then

\[
 \boxed{
 \nu d_n
 \equiv
 \sum_i\left(
 B(X_i,h_i)+B(Y_i,l_i)+B(X_i,Y_i)
 \right)\pmod S.
 }
 \tag{37}
\]

The first two terms are sums of \(\beta_m\); the third is the actual quartic coefficient (30). The omitted \(B(l_i,h_i)\) is integral. Formula (31) proves independence of both product presentations: adding \(w\in L_n\) to \(X_i\) subtracts it from \(l_i\), and the change in the quartic term cancels the change in the second cubic term. The analogous statement holds for \(Y_i\). The remaining changes lie in \(B(L_n,L_n)\).

When \(\delta_\nu=0\), one may take \(Y_i=0\), and (37) reduces to the earlier cubic formula. In general the quartic term is required; discarding it is exactly an unjustified passage from \(D_n\) to \(K_n\).

These quartic values still obey the actual OPE identities. For example, pair the commutator identity for \(u,v,z,w\in L\) with \(w\). If \(r_i=m+k-i\), invariance and skew symmetry give

\[
\begin{aligned}
&B(v_kz,u_m^\dagger w)-B(u_mz,v_k^\dagger w)\\
&=\sum_{i,j\geq0}
 \binom mi(-1)^{r_i+j+1}
 B\left(u_iv,\,
 (z_{r_i+j})^\dagger L_1^{(j)}w\right).
\end{aligned}
\tag{38}
\]

Every pairing is between actual products of two \(L\)-states, and the sums are finite on fixed inputs. Here \(L_1^{(j)}=L_1^j/j!\) is the supplied integral divided operator, and the dagger is the actual invariant-form adjoint. No assertion that such displayed Jacobi relations generate all of \(Z_L\) is needed: the presentation retains the full kernel from the outset.

## The actual global current chain

The corrected comparison also has a global current realization. Use the already constructed integral periodized current

\[
 J_n(p)=\mathcal P_n(z,q)z^{n-1}p\,dz,
 \qquad
 \iota_n(X)=(-1)^ne^{L_1}X.
 \tag{39}
\]

The periodized kernel and its global regularity are the accepted [actual collision current](ward-linking-comparison.md#an-actual-global-current-for-the-selected-collision). Since \(C_\nu\) is an actual \(A\)-module stable under the coordinate operators, there is a well-defined map

\[
 \Theta_\nu:P\otimes\mathcal Q_{\nu,n}
 \longrightarrow\mathcal C_1^{\mathrm{Ward}}(\mathcal Q_\nu),
 \qquad
 p\otimes(X+C_\nu)\longmapsto
 [J_n(p);\iota_n(X)+C_\nu].
 \tag{40}
\]

Define the canonical chain and its boundary by

\[
 \boxed{
 z_\nu=\Theta_\nu(\chi_\nu),\qquad
 \eta_\nu=d_{\mathrm{Ward}}z_\nu.
 }
 \tag{41}
\]

Applying (40) to (27) transports the actual \(\mu\)-presentation and its correction together. Their relation changes cancel before taking the Ward boundary. Thus the global chain does not require a canonical splitting \(K_n\to\mathcal Q_{\nu,n}\).

The residue identity for (39), now applied to the actual external module \(\mathcal Q_\nu\), gives

\[
 \eta_\nu
 =\widetilde S_n-q^n\widetilde G_n+O(q^{n+1}),
 \qquad
 \pi_0\widetilde G_n=d_n[\mathbf1].
 \tag{42}
\]

The nonvacuum component and all higher coefficients are retained. At weight zero,

\[
 (\mathcal Q_\nu)_0=S/a_\nu S,\qquad
 v_\nu=\nu\mathbf1+A\in(\mathcal E_\nu)_0,
 \tag{43}
\]

and the pairing gives the exact endpoint

\[
 \boxed{
 \left\langle [q^n]\pi_0\eta_\nu,v_\nu\right\rangle
 =-\nu d_n\bmod S.
 }
 \tag{44}
\]

The sign is the sign of the smoothing endpoint in the accepted current residue identity. The module \(\mathcal E_\nu\) realizes the same fractional leg by
\(p_{-1}v_\nu=\nu p+A=\widetilde r_\nu(p)\).

The accompanying [torsion-vacuum Ward construction](torsion-vacuum-ward.md#the-original-row-extension) gives this module-current comparison and its finite selected jets. The midpoint premise was needed only to identify \(\mathcal Q_{\nu,n}\) with \(K_n\). Equations (7)–(18) remove that premise for the canonical selected chain itself.

Being a Ward boundary does not make the selected endpoint (44) zero: the vacuum pairing is not asserted to descend to the Ward quotient. Its actual current coboundary is paired with the corresponding current-adjoint action on \(v_\nu\).

## Descent of the linking class after a cochain correction

There is a weaker scalar descent condition than raw midpoint-cochain integrality. It is useful to separate this from the module correction above.

Let \(\Delta_n\) generate \(\operatorname{Ann}_S(K_n)\), and set
\(v=\nu d_n\bmod S\). The original fractional functional

\[
 \overline g_A=\nu t_P\bmod S:\Lambda_{A_n}\longrightarrow F/S
 \tag{45}
\]

is a trace under (5). It is zero on the vacuum object and takes \(\alpha_A\) to \(v\). The exact cocenter of the midpoint order is

\[
 HH_0(\Lambda_{L_n})
 =S[e_{\mathrm{vac}}]\oplus(S/\Delta_nS)\alpha_L.
 \tag{46}
\]

Therefore there exists a trace on \(\Lambda_{L_n}\) extending (45) if and only if

\[
 \boxed{\Delta_n\nu d_n\in S.}
 \tag{47}
\]

When it exists, the trace with zero vacuum value and value \(v\) on \(\alpha_L\) is unique. This is extension of the already specified trace, not an independent assignment of a phase.

The actual relation correction explains the condition. On a rank-one midpoint operator,

\[
 \eta\bigl(p\otimes B(l,-)\bigr)
 =\nu B(l,p)\bmod S
 =\lambda(\delta_\nu p,l+A_n).
 \tag{48}
\]

By (28), this is a cubic defect evaluation after an actual \(\mu\)-presentation. To extend this correction to \(S1_P+P\otimes Q(L_n)\) while setting \(\eta(1_P)=0\), one must also respect the unit relation
\(\Delta_n1_P\in P\otimes Q(L_n)\). Its value is
\(\Delta_n\nu d_n\bmod S\). Thus the relation obstructing (47) is the cleared coevaluation relation; correcting product relations alone cannot remove it.

For completeness, (47) really preserves the original integral linking class. Let \(\overline g_L\) be the extended trace and put

\[
 \eta=(\nu t_P\bmod S)-\overline g_L.
 \tag{49}
\]

It vanishes on \(\Lambda_{A_n}\). Since \(\Lambda_{L_n}\) is finite free over \(S\), choose an \(S\)-linear lift \(h:\Lambda_{L_n}\to F\). Its restriction to \(\Lambda_{A_n}\) is integral. Then

\[
 \boxed{
 f'=(\nu t_P-h)b:C_1(\Lambda_{L_n})\longrightarrow S
 }
 \tag{50}
\]

is integral, because \(\overline g_L\) kills commutators. On the original order it differs from the original cochain by the integral degree-zero coboundary
\(-h|_{\Lambda_{A_n}}b\). Hence it represents the same linking class. Literal equality of the raw cochains is a stronger requirement and still requires the midpoint premise.

For full dual rows, the cocenter has no \(\alpha\)-torsion. The analogue of (47) becomes \(\nu d_n\in S\), exactly the desired vanishing itself. Thus corrected trace descent to all dual rows does not furnish a shortcut to the divisibility theorem.

## What the comparison resolves

The original premise (5) now suffices for an actual module carrier, a canonical corrected relative bar chain, and the actual global Ward chain (41). The module \(R_\nu\) measures the entire midpoint gap, its dual is the image of the explicit map (6), and every mode-presentation relation is controlled by (25) and the actual cubic formula (28). The pairing comparison requires the quartic correction (30) when the fractional leg leaves \(L_n\).

The construction uses the actual fields and their global current, rather than an arbitrary finite defect with a prescribed scalar. It does not establish that the scalar (44) vanishes. The module \(\mathcal E_\nu\), its dual, and the selected corrections are torsion and disappear after extending scalars to \(F\). Generic holomorphicity alone therefore forgets precisely these integral comparison classes.

A further holomorphic relation must act on this integral module-current comparison and cancel its selected vacuum pairing while retaining the actual current coboundary. Neither the corrected \(\mu\)-presentation nor the degree-zero trace extension criterion (47) supplies that relation. The universal proposition \(12\mid n\dim V_n\) remains unresolved.
