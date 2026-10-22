# Torsion-vacuum Ward comparison

Status: the fractional third leg now has a canonical dual torsion-vacuum module, and the selected relative bar class maps to an actual global Ward chain in that module. The full comparison is finite modulo \(Q^{n+1}\), with conformal weights at most \(4n\), and retains the vacuum coefficient \(-d_n[\mathbf1]\) and its pairing \(-\nu d_n\). A further actual connecting class measures extension of the vacuum functional across the nonvacuum Ward relation. Its vanishing would still leave a specified nonvacuum correction. No holomorphic vanishing of that correction is proved.

The [entry](../ENTRY.md) was reread in full. The baseline \(d4ddb47\), the [marked defect and its torsion-vacuum extension](marked-defect-characteristic.md), and the [global periodized current and divided Ward comparison](ward-linking-comparison.md) are accepted inputs. Their proofs are not repeated. The midpoint hypothesis is stated wherever it is used; the final section explains the compatible extension to the original row lattice.

## The dual torsion-vacuum module

Use the coefficient DVR \(S\), fraction field \(F\), uniformizer \(t\), and actual lattices

\[
 A\subseteq L=L^\#\subseteq U=A^\#.
 \qquad H=L/A,\quad K=U/L.
 \tag{1}
\]

Here \(A=\mathcal A(L)\) is the genuine vertex overorder. Write
\(\nu=u/a\notin S\), where \(u\in S^\times\) and \(a=t^s\), \(s>0\). The already constructed torsion-vacuum module is
\(\mathcal E_\nu=(\nu A+L)/A\). Define

\[
 \boxed{
 C_\nu=(\nu A+L)^\#
       =L\cap\nu^{-1}U,\qquad
 \mathcal K_\nu=U/C_\nu.
 }
 \tag{2}
\]

The intersection \(C_\nu\) is stable under every \(A\)-mode and the supplied coordinate distributions. Thus \(\mathcal K_\nu\) is an actual graded \(A\)-module. In every grade, invariant duality gives a perfect finite linking pairing

\[
 \mathcal K_{\nu,h}\times\mathcal E_{\nu,h}
 \longrightarrow F/S,\qquad
 (X+C_\nu,y+A)\longmapsto B(X,y)\bmod S.
 \tag{3}
\]

Indeed, the annihilator of \(A_h\) is \(U_h\), while the annihilator of \((\nu A+L)_h\) is exactly \(C_{\nu,h}\). The kernel and quotient in the dual extension are therefore

\[
 \boxed{
 0\longrightarrow T_\nu=L/C_\nu
 \longrightarrow\mathcal K_\nu
 \longrightarrow K\longrightarrow0.
 }
 \tag{4}
\]

This is dual to \(0\to H\to\mathcal E_\nu\to A/\mathcal D_\nu\to0\), where
\(\mathcal D_\nu=A\cap\nu^{-1}L=A\cap aL\).

The degree-zero terms are especially important:

\[
 C_{\nu,0}=aS\mathbf1,\qquad
 (\mathcal K_\nu)_0=S/aS\,[\mathbf1],
 \qquad
 v_\nu=\nu\mathbf1+A\in(\mathcal E_\nu)_0,
 \tag{5}
\]

\[
 B([\mathbf1],v_\nu)=\nu\bmod S.
 \tag{6}
\]

The quotient \(K=U/L\) has zero degree-zero part. The extension (4) restores the torsion vacuum that this quotient had removed.

## The exact selected midpoint condition

Fix \(n>0\), put \(P=A_n\), and suppose \(d_n=\operatorname{rank}_S P>0\). The selected midpoint premise is

\[
 \nu P\subseteq L_n,
 \quad\text{equivalently}\quad
 \nu B(A_n,L_n)\subseteq S.
 \tag{7}
\]

It has an additional exact interpretation:

\[
 \boxed{
 C_{\nu,n}=L_n
 \iff \nu L_n\subseteq U_n
 \iff \nu A_n\subseteq L_n.
 }
 \tag{8}
\]

The first equivalence follows from (2). For the second, use
\(U_n=A_n^\#\) and \(L_n=L_n^\#\). Consequently (7) identifies
\[
 (\mathcal K_\nu)_n=K_n
\]
canonically. This is only an identification in the specified grade, not a splitting of (4).

Let \(p_i\) be a basis of \(P\), and let \(p^i\in U_n\) be its invariant-form dual basis. The previously constructed relative identity tensor is

\[
 \chi_n=\sum_i p_i\otimes(p^i+L_n)\in P\otimes_SK_n.
 \tag{9}
\]

Under (7), equation (8) gives it a canonical lift to
\(P\otimes_S(\mathcal K_\nu)_n\). The lift is independent of representatives. Applying \(\iota_n=(-1)^ne^{L_1}\) to its second factor remains well defined: coordinate stability of \(C_\nu\) handles every lower-weight descendant, even in grades where \(C_{\nu,h}\ne L_h\).

The original-row condition \(\nu B(A_n,A_n)\subseteq S\) is weaker than (7). It is not substituted for (7) in this midpoint statement.

## The canonical selected Ward chain

Use the actual global Tate current already constructed:

\[
 J_n(p)=\mathcal P_n(z,Q)z^{n-1}p\,dz,
 \quad
 \mathcal P_n=
 \frac{z^{n+1}}{(z-1)^{2n+1}}
 +\sum_{r\geq n}\frac{Q^r}{1-Q^r}
 \left(w_rz^{-r}-w_{r-1}z^r\right),
 \tag{10}
\]

where \(w_r=\binom{n+r}{2n}\) and \(w_{n-1}=0\). Its global regularity at the node and exact first-smoothing state identity are accepted from the preceding note.

For any actual \(A\)-module \(X\), write \([J;x]\) for a current-presentation generator with differential
\(d[J;x]=\rho_X(J)x\). The map

\[
 \boxed{
 \Theta_n^\nu:
 P\otimes_SK_n\longrightarrow\mathcal C_1^{\mathrm{Ward}}(\mathcal K_\nu),
 \qquad
 p\otimes(X+L_n)\longmapsto[J_n(p);\iota_n(X+C_\nu)]
 }
 \tag{11}
\]

is canonical under (7). It uses actual module fields. Its projection to the \(K\)-presentation is the analogous map \(\Theta_n\).

The actual multiplication defect \(\mu:\mathcal F_n\to K_n\) from the marked note is surjective. Hence every finite OPE presentation
\(\chi_n=\sum_s p_s\otimes\mu_{m_s}(x_s,y_s)\)
maps by (11) to exactly the same current chain. Changes of that presentation vanish already in the selected row module; no averaging or division by a permutation order enters the comparison.

Define

\[
 \theta_\nu=\Theta_n^\nu(\chi_n),\qquad
 \eta_\nu=d\theta_\nu.
 \tag{12}
\]

Its projection to \(K\) is
\(\eta_K=d\Theta_n(\chi_n)\). Neither of these boundaries is being declared zero as a state.

Let \(\widetilde S_n=\sum_iS_n(p_i,p^i)\), and let
\(\widetilde G_r=\sum_iG_r(p_i,p^i)\), with the actual OPE states \(S_n,G_r\) fixed in the preceding note. Their classes in \(\mathcal K_\nu\) give

\[
 \eta_\nu
 =\overline{\widetilde S_n}
  -\sum_{r\geq n}\frac{Q^r}{1-Q^r}
     \overline{\widetilde G_r}.
 \tag{13}
\]

The bar in (13) means the actual quotient by \(C_\nu\), not a formal replacement of an OPE state by a scalar.

## The complete finite comparison

Put \(S_n^{Q}=S[Q]/Q^{n+1}\). The exact truncated boundary is

\[
 \boxed{
 \eta_\nu
 =\overline{\widetilde S_n}
  -Q^n\left(d_n[\mathbf1]+\overline{\widetilde G_n^+}\right)
 \quad\bmod Q^{n+1},
 }
 \tag{14}
\]

where \(\widetilde G_n^+=\widetilde G_n-d_n\mathbf1\) has positive conformal weight.

This calculation has a finite state range. In the \(k\)-th term of \(\iota_n(X)\), the second input has weight \(n-k\). A summand of \(S_n(p,X)\) has weight \(4n-k-i\), \(0\leq i\leq2n\); it is positive and at most \(4n\). A singular-product summand of \(G_r\) has weight \(2n-k-j-1\), \(j\geq0\), so its nonzero terms have weights at most \(2n-1\). It follows that

\[
 \overline{\widetilde S_n}\in(\mathcal K_\nu)_{1,\ldots,4n},
 \qquad
 \overline{\widetilde G_n^+}
 \in(\mathcal K_\nu)_{1,\ldots,2n-1}.
 \tag{15}
\]

Thus the complete selected presentation is the finite two-term complex

\[
 \begin{aligned}
 \mathcal V_1&=(P\otimes_SK_n)\otimes_SS_n^{Q},\\
 \mathcal V_0^\nu&=(\mathcal K_\nu)_{\leq4n}\otimes_SS_n^{Q},\\
 d_\nu(p\otimes x)&=
 \overline{S_n(p,x)}-Q^n\overline{G_n(p,x)}.
 \end{aligned}
 \tag{16}
\]

Its map to the actual Ward presentation is (11), followed by taking the indicated coefficients. The corresponding \(K\)-complex has the same degree-one module and degree-zero module
\(\mathcal V_0^K=K_{\leq4n}\otimes_SS_n^Q\).
Consequently (4) gives a short exact sequence of finite complexes

\[
 \boxed{
 0\longrightarrow
 (T_\nu)_{\leq4n}\otimes_SS_n^{Q}[0]
 \longrightarrow\mathcal V^\nu
 \longrightarrow\mathcal V^K
 \longrightarrow0.
 }
 \tag{17}
\]

This is a selected finite presentation, not a claim that cutting all module weights at \(4n\) preserves every current action. Each grade here is a finite torsion \(S\)-module, so some finite exponent kills this entire displayed carrier; no bound over all conformal grades is required.

## The vacuum endpoint and the existing linking

Define the degree-zero functional by the actual linking pairing:

\[
 \varepsilon_\nu(x)=B(x,v_\nu)\bmod S.
 \tag{18}
\]

It is supported in conformal weight zero. Equations (5), (14), and (15) give the coefficient-one identity

\[
 \boxed{
 [Q^n]\operatorname{pr}_0(\eta_\nu)
 =-d_n[\mathbf1],\qquad
 [Q^n]\varepsilon_\nu(\eta_\nu)
 =-\nu d_n\bmod S.
 }
 \tag{19}
\]

Under the same premise (7), the marked and colored comparison already identifies
\(\nu d_n\bmod S\) with the existing linking value
\(\ell_\nu(\alpha_L)\). Hence (19) realizes that particular linking value as the vacuum endpoint of the actual chain (12), with the displayed minus sign. It does not define a new invariant by assigning it that value.

Because \(\eta_\nu\) is a Ward boundary, a Ward cocycle would annihilate the whole of \(\eta_\nu\). The functional (18) has not yet been shown to be such a cocycle. Its next obstruction is computed explicitly below.

## The actual adjoint creation term

For a current \(J\), define its adjoint on the linking-dual module by

\[
 B(\rho_{\mathcal K_\nu}(J)x,y)
 =B(x,\rho(J)^\dagger y).
 \tag{20}
\]

The adjoint need not be the residue of a global regular current. It is the transpose of an actual residue operator, which suffices for this identity.

At the external point \(z=1+u\), the \(Q^0\)-coefficient of the current \(J_n(p)\) is
\((1+u)^{2n}u^{-2n-1}\). It has only negative powers of \(u\), so its adjoint kills the vacuum. The \(Q^n\)-coefficient is exactly \((1+u)^{-1}\). Using

\[
 (p_m)^\dagger
 =(-1)^n\sum_{j\geq0}
 (L_1^{(j)}p)_{2n-m-j-2}
 \tag{21}
\]

and the actual creation formula gives

\[
 \boxed{
 \rho(J_n(p))^\dagger v_\nu
 =Q^n\nu(-1)^{n-1}e^{-T}e^{-L_1}p
 \quad\bmod Q^{n+1}.
 }
 \tag{22}
\]

Equation (22) is read in the product of the conformal weights on the dual side. To pair it with (16), project to weights at most \(4n\); the resulting sum is finite. Explicitly its weight-\(\leq b\) expression is
\[
 \nu(-1)^{n-1}
 \sum_{j\geq0}\ \sum_{\substack{k\geq0\\n-j+k\leq b}}
 (-1)^{j+k}T^{(k)}L_1^{(j)}p.
\]
Thus there is no use of an exponential on an uncontrolled state completion.

Under (7), the right side of (22) lies in the completed copy of \(H=L/A\subseteq\mathcal E_\nu\), because \(L\) is coordinate stable. Pairing with the actual row input gives

\[
 \boxed{
 [Q^n]B\bigl(\iota_n(X),\rho(J_n(p))^\dagger v_\nu\bigr)
 =-\nu B(X,p)\bmod S.
 }
 \tag{23}
\]

To see the sign and normalization, use
\(\iota_n^\dagger=(-1)^ne^T\), cancel \(e^T e^{-T}\), and retain the weight-\(n\) part of \(e^{-L_1}p\). Thus the failure of the vacuum functional to annihilate the selected Ward relation is an explicit coordinate transform of the actual fractional creation leg.

## A genuine current connecting class

The domain on which (22) takes values in \(H\) has an intrinsic global meaning. The actual vertex ideal
\[
 \mathcal D_\nu=A\cap\nu^{-1}L
\]
annihilates \(A/\mathcal D_\nu\) through every mode. By duality it also annihilates \(T_\nu=L/C_\nu\). This can be checked directly: if \(a\in\mathcal D_\nu\) and \(l\in L\), then \(a_ml\in L\), and invariance shows \(\nu a_ml\in U\), so \(a_ml\in C_\nu\).

Let \(\mathfrak g_{\mathcal D}\) be the Lie algebra generated by the actual global residue operators with states in \(\mathcal D_\nu\). This uses operator commutators, not an assumed Lie structure on an unsaturated abstract current quotient. It acts trivially on \(T_\nu\).

On the linking-dual completion, use the contragredient action
\[
 \sigma(J)=-\rho(J)^\dagger.
\]
The exact sequence
\[
 0\longrightarrow\widehat H
 \longrightarrow\widehat{\mathcal E_\nu}
 \longrightarrow\widehat{A/\mathcal D_\nu}
 \longrightarrow0
\]
therefore has an invariants connecting class

\[
 \boxed{
 \beta_\nu=\delta([\mathbf1])
 \in H^1(\mathfrak g_{\mathcal D},\widehat H),
 \qquad
 c_\nu(J)=-\rho(J)^\dagger v_\nu.
 }
 \tag{24}
\]

The completion here is the algebraic linking dual of the direct sum of weight spaces, after the finite \(Q\)-truncation. The transpose of each actual residue operator acts on it. Only its finite weight-\(\leq4n\) part enters the selected calculations.

The representative (24) is an actual Lie cocycle by the module identity. Its pairing is exactly the vacuum coboundary:

\[
 (d^*\varepsilon_\nu)(J;x)
 =B(x,\rho(J)^\dagger v_\nu)
 =-B(x,c_\nu(J)).
 \tag{25}
\]

The midpoint premise implies \(P\subseteq(\mathcal D_\nu)_n\), so every selected current \(J_n(p)\) belongs to this domain. Equations (22)–(23) are therefore selected coefficients of the genuine connecting class (24), rather than an arbitrary linear functional on the bar.

This gives the next concrete operator in the argument. The class vanishes precisely when there is a nonvacuum correction \(h(Q)\in\widehat H\) such that

\[
 \rho(J)^\dagger(v_\nu-h)=0
 \quad\text{for every }J\in\mathfrak g_{\mathcal D}.
 \tag{26}
\]

The correction does not change the degree-zero vacuum value, since \(H_0=0\). No consequence of generic holomorphy proving (26) is asserted.

## The finite connecting operator and its correction

The same obstruction has a completely finite selected form. Pair coefficient series by taking \([Q^n]\) of their linking pairing. The perfect degreewise pairing identifies the \(S\)-dual of the finite state carrier with the corresponding truncation of \(\mathcal E_\nu\).

Restrict the vacuum functional to
\((T_\nu)_{\leq4n}\otimes S_n^Q\), and call this restriction \(f_0\). Since this kernel in (17) is concentrated in degree zero, it is a cocycle. The cohomological connecting map for (17) is represented by

\[
 \boxed{
 \partial_{\mathrm{fin}}(f_0)
 =[d_\nu^*\varepsilon_\nu]
 \in H^1\bigl(\operatorname{Hom}_S(\mathcal V^K,F/S)\bigr).
 }
 \tag{27}
\]

It evaluates on a constant selected generator \(p\otimes(X+L_n)\) as
\(-\nu B(X,p)\bmod S\); positive powers of \(Q\) on that generator give zero after extracting \(Q^n\). Its representative on \(\chi_n\) is \(-\nu d_n\). Unless \(\eta_K=0\), the chain \(\chi_n\) is not a cycle in \(\mathcal V^K\), so that last evaluation is not being called a homology-cohomology pairing.

There is an exact finite solvability criterion. Let
\[
 I_{\mathrm{sel}}=\operatorname{im}
 (d_\nu:\mathcal V_1\to\mathcal V_0^\nu),
 \qquad
 T_{\mathrm{fin}}=(T_\nu)_{\leq4n}\otimes S_n^Q.
\]
Then

\[
 \boxed{
 \partial_{\mathrm{fin}}(f_0)=0
 \iff f_0(T_{\mathrm{fin}}\cap I_{\mathrm{sel}})=0.
 }
 \tag{28}
\]

Indeed, an extension of \(f_0\) annihilating \(I_{\mathrm{sel}}\) is well defined on \(T_{\mathrm{fin}}+I_{\mathrm{sel}}\) exactly under the right-hand condition. It then extends to the finite carrier because \(F/S\) is an injective \(S\)-module. This criterion concerns the specified actual selected boundary image. It does not replace the full Ward presentation by a weight-truncated module.

Even if (26), or its selected finite version (28), is solved, the full endpoint must still be retained. Pairing (14) with the corrected invariant functional gives

\[
 \boxed{
 [Q^n]B(\eta_\nu,h)=-\nu d_n\bmod S.
 }
 \tag{29}
\]

Write \(h(Q)=\sum_{j=0}^nQ^jh_j\). Since \(h_j\) has no weight-zero part, (29) is precisely the finite nonvacuum equation

\[
 \boxed{
 B(\overline{\widetilde S_n},h_n)
 -B(\overline{\widetilde G_n^+},h_0)
 =-\nu d_n\bmod S.
 }
 \tag{30}
\]

Only weights at most \(4n\) in \(h_n\) and at most \(2n-1\) in \(h_0\) can contribute. Thus constructing an invariant vacuum lift would transfer the selected value into this explicit nonvacuum pairing; it would not by itself prove that the value is zero.

One may also retain the endpoint in a genuine relative Ward complex: in the operator Chevalley complex, place the positive-weight zero-chains only in degree zero and quotient by that subcomplex. Its first differential is the vacuum projection of the actual Ward action. The selected chain has boundary \(-d_n[\mathbf1]\) at \(Q^n\) there. This construction preserves \(d^2=0\); it does not declare the whole weight truncation to be stable under all current actions.

## The original-row extension

The current map itself accepts arbitrary elements of
\(P\otimes(\mathcal K_\nu)_n\). Under the weaker original-row premise

\[
 \nu P\subseteq U_n
 \quad\Longleftrightarrow\quad
 \nu B(A_n,A_n)\subseteq S,
 \tag{31}
\]

one has \(A_n\subseteq C_{\nu,n}\). Therefore the original-row identity tensor in
\(P\otimes(U_n/A_n)\) maps canonically to

\[
 \chi_\nu=\sum_i p_i\otimes(p^i+C_{\nu,n}).
 \tag{32}
\]

Applying the same actual current map gives the state identity (13), the finite state bound and truncation (14)–(15), the vacuum identity (19), and the adjoint formulas (22)–(23), with source \(P\otimes(\mathcal K_\nu)_n\), without requiring (7). The same-degree-one short exact sequence (17) remains a midpoint statement. The [fractional-leg descent construction](fractional-leg-descent.md#the-canonical-corrected-row-module) describes the exact correction by \(L/C_\nu\) when this tensor is compared with a midpoint OPE presentation.

What does require (7) is factoring canonically through \(K_n=U_n/L_n\), and placing the selected currents inside \(\mathfrak g_{\mathcal D}\) for the connecting class (24). Under (31) alone, the additional quotient action is the actual module correction; it must be retained before applying that invariants argument. Thus the chain-level improvement does not silently strengthen the available pairing premise.

## The remaining holomorphic relation

The selected linking now has an actual torsion-vacuum Ward carrier, a finite current comparison with every state endpoint retained, and an explicit connecting operator. The latter is given both by the actual extension cocycle (24) and by the finite criterion (28). The nonvacuum quantity that an invariant lift would leave is exactly (30).

A new holomorphic input must control that connecting problem and its displayed nonvacuum pairing, or provide a different actual relative boundary that annihilates it. Generic holomorphy does not by itself make these finite torsion modules disappear. No such vanishing relation is established here, and the universal Lin–Pei proposition remains unresolved.
