# Discriminant sewing invariant

Research date: 2026-10-23. Status: the actual OPE produces a minimal cubic defect and an associated graded vertex algebra whose third filtration layer supplies the required torsion-vacuum trace. An actual finite cyclic subquotient retains any fixed critical range without assuming a global denominator bound. A denominator-cleared defect is also an actual ideal in a residue vertex algebra when a common annihilator exists. Ordinary unmarked Witt reduction loses the physical polarization and does not control the selected trace. No comparison proving \(12\mid n\dim V_n\) is obtained.

The [entry](../ENTRY.md) was reread in full. The [midpoint module](self-dual-module-interpolation.md), [canonical state overorder](module-multiplication-descent.md), and their limitations are accepted inputs. No perfect vertex lattice, unit critical pairing-value ideal, or finite projective resolution is assumed. The known current-theta obstruction and the conformal-line bound \(J_n\subseteq12S\) remain in force.

## The minimal actual defect

Let \(S\) be the coefficient DVR after the accepted midpoint extension, \(F\) its fraction field, and write

\[
 A=\mathcal A(L),\qquad
 A\subseteq L=L^\#\subseteq U=A^\#,
 \qquad
 U=\operatorname{span}_S Y(L)L.
 \tag{1}
\]

The expression \(\operatorname{span}_S Y(L)L\) means the span of every mode coefficient. All three lattices have finite free conformal grades and normalized grade zero \(S\mathbf1\). The actual fields of \(A\) preserve \(L\) and \(U\). Put

\[
 H=L/A,\qquad K=U/L,\qquad D=U/A.
 \tag{2}
\]

These are genuine torsion \(A\)-modules with finite grades. There is an exact sequence

\[
 0\longrightarrow H\longrightarrow D\longrightarrow K\longrightarrow0
 \tag{3}
\]

and a perfect graded linking pairing

\[
 \lambda:K_h\times H_h\longrightarrow F/S,\qquad
 \lambda(\bar x,\bar y)=B(x,y)\bmod S.
 \tag{4}
\]

The product defect descends from the earlier \(L/M\) presentation to this smaller quotient in every input:

\[
 \mu_m:H_a\otimes_S H_b\longrightarrow K_{a+b-m-1},
 \qquad
 \mu_m(\bar u,\bar v)=u_mv+L,
 \tag{5}
\]

\[
 \beta_m(\bar u,\bar v,\bar w)
 =\lambda(\mu_m(\bar u,\bar v),\bar w)
 =B(u_mv,w)\bmod S.
 \tag{6}
\]

Changing the first input by \(A\) gives a product in \(L\), by definition of \(A\). Changing the second does so by skew symmetry. Changing the third by \(A=U^\#\) gives an integral pairing. Thus all three slots descend.

The images of (5) span \(K\). The full family (6) has zero common radical: a lift \(u\in L\) annihilating all values \(\beta_m(u,v,w)\) has \(u_mv\in L\) for every \(v\in L\), by \(L=L^\#\), and therefore belongs to \(A\). This is a minimal actual defect, not a numerical phase assigned to the critical rank.

## Ordinary discriminant Witt data vanish

The finite module \(D_h\) has its nonsingular symmetric linking pairing

\[
 \ell_D(\bar x,\bar y)=B(x,y)\bmod S.
 \tag{7}
\]

Its submodule \(H_h=L_h/A_h\) is a canonical Lagrangian:

\[
 \boxed{H_h^\perp=H_h.}
 \tag{8}
\]

Indeed, \(B(L_h,L_h)\subseteq S\), and an element \(x\in U_h\) pairs integrally with \(L_h\) exactly when \(x\in L_h^\#=L_h\). Thus the ordinary bilinear linking Witt class is zero, independently of whether (5) vanishes.

At residue three, \(2\) is invertible, so the natural quadratic refinement \(B(x,x)/2\bmod S\) is defined on \(D_h\), and \(H_h\) is also a quadratic Lagrangian. This quadratic Witt class is zero as well.

At residue two there is a precise separation. The scaled form \(2B\) gives the finite quadratic module

\[
 \widetilde D_h=\frac{\frac12U_h}{A_h},\qquad
 q(\bar x)=B(x,x)\bmod S.
 \tag{9}
\]

It is well-defined because changing \(x\) by \(a\in A_h\) changes \(q\) by \(2B(x,a)+B(a,a)\in S\). Its bilinear polarization is \(2B(x,y)\bmod S\). The same \(H_h=L_h/A_h\) is isotropic, and

\[
 H_h^\perp/H_h
 =\frac{\frac12L_h}{L_h},
 \qquad q(\bar x)=B(x,x)\bmod S.
 \tag{10}
\]

Hence isotropic reduction removes the discriminant defect and leaves the scaled unimodular form on \(L_h\). It does not force that remaining quadratic module to vanish. Neither (8) nor (10) uses a relation involving the critical trace \(n\dim V_n\).

## An actual vertex algebra carrying the cubic defect

Define an increasing filtration \(F_rV_F\) by the span of all binary iterated mode products having at most \(r\) inputs from \(L\), with arbitrarily many inputs from \(A\) assigned filtration degree zero. Then

\[
 F_0=A,\qquad F_1=L,\qquad F_2=U,
 \qquad
 (F_p)_mF_q\subseteq F_{p+q}.
 \tag{11}
\]

The first two equalities use that \(A\) is a vertex algebra and \(L\) is its module, including the opposite action supplied by skew symmetry. For \(F_2=U\), the commutator identity shows that \(A\)-modes preserve the span of products of two \(L\)-states; skew symmetry handles the opposite ordering. The last inclusion follows from the definition by binary products.

The original conformal vector belongs to \(F_0\), and translation preserves the filtration. Therefore

\[
 G=\operatorname{gr}_F V_F
 \tag{12}
\]

is an actual vertex \(S\)-algebra. All identities are inherited from the generic VOA using integral mode identities. No associativity theorem for an unsaturated Zhu presentation is involved.

The sum of filtration degrees at least three is a vertex ideal. Its quotient is

\[
 \boxed{E_{\leq2}=A\oplus H\oplus K.}
 \tag{13}
\]

Here the positive-degree ideal \(I=H\oplus K\) satisfies

\[
 Y(H)H=\mu(H,H)\subseteq K,\qquad
 Y(H)K=Y(K)H=Y(K)K=0,\qquad I^3=0.
 \tag{14}
\]

The notation \(I^3=0\) means every iterated product with three ideal inputs vanishes. Each conformal grade of (13) is finite over \(S\), and its generic fiber is the original \(V_F\), since \(H\) and \(K\) are torsion. It is nonflat when \(H\ne0\). This is an actual nonflat vertex extension recording the cubic defect; it is not claimed to be another permitted free integral VOA model.

The higher \(F_r\) need not have finite conformal grades. That issue is irrelevant to (13), which uses only the already finite lattices \(A,L,U\). No flatness statement about a Rees family is asserted.

## Why two layers cannot carry the linking trace

The perfect linking pairing (4) cannot be the restriction of an invariant bilinear form on \(E_{\leq2}\), even one valued in \(F/S\), unless \(H=K=0\).

Indeed, let \(h\in H_r\), \(k\in K_r\). Invariance and creation would give

\[
 P(h,k)=P(h_{-1}\mathbf1,k)
 =P\bigl(\mathbf1,(h_{-1})^\dagger k\bigr).
 \tag{15}
\]

The adjoint is a finite sum of modes of divided positive Möbius descendants of \(h\), still in filtration degree one. Every such mode annihilates \(K\) in (14). Hence \(P(h,k)=0\). A choice of value on the vacuum cannot repair this failure.

The lost operation is therefore explicit: the truncated algebra has deleted the \(H\)-\(K\) product whose vacuum coefficient must realize the linking evaluation.

## The third layer restores actual linking evaluation

Keep one more filtration degree:

\[
 J=F_3/U,\qquad
 E_{\leq3}=A\oplus H\oplus K\oplus J.
 \tag{16}
\]

There is a canonical symmetric \(F/S\)-valued invariant form on this actual vertex algebra. On homogeneous filtration degrees, set

\[
 \boxed{
 P_3(\bar x,\bar y)=
 \begin{cases}
 B(x,y)\bmod S,&\deg_Fx+\deg_Fy=3,\\
 0,&\deg_Fx+\deg_Fy\ne3.
 \end{cases}}
 \tag{17}
\]

This is well-defined because

\[
 B(F_i,F_j)\subseteq S\qquad(i+j\leq2):
 \tag{18}
\]

the only new cases are \(B(A,U)\subseteq S\) and \(B(L,L)\subseteq S\). Changing a representative in (17) lowers the total filtration degree, so changes the pairing integrally. Actual invariance of \(B\) descends to (17) whenever the total filtration degree is three; for other total degrees both sides are zero. The adjoint coordinate operations preserve the filtration.

The \(H\)-\(K\) component of \(P_3\) is exactly (4). Its vacuum trace is the inclusion

\[
 \boxed{
 J_0=F_3V_0/S\mathbf1\ \longrightarrow\ F/S,
 }
 \tag{19}
\]

where \(V_0=F\mathbf1\). For \(x\in U_h\), \(w\in L_h\), the actual annihilation operator

\[
 q_w=(-1)^h\sum_{k\geq0}
 \left(\frac{L_1^kw}{k!}\right)_{2h-k-1}
 \tag{20}
\]

gives \(q_wx=B(w,x)\mathbf1\). Its class in (19) is the linking value \(\lambda(x+L,w+A)\). Thus this torsion vacuum is generated by actual mode coefficients, not by assigning the selected numerical phase to a new element.

The radical of (17) has no component in \(H\), \(K\), or \(J\). The first two pair perfectly. A class \(x+U\in J\) pairing integrally with \(A\) has \(x\in A^\#=U\), so it is zero. The degree-zero radical is exactly

\[
 A\cap F_3^\#.
 \tag{21}
\]

The third layer has a precise finiteness criterion. Let \(e_h\) be the largest elementary-divisor exponent of \(H_h\), with \(e_h=0\) when \(H_h=0\), and put \(E=\sup_h e_h\), allowing \(E=\infty\). Then

\[
 F_3V_0=
 \begin{cases}
 t^{-E}S\mathbf1,&E<\infty,\\
 F\mathbf1,&E=\infty.
 \end{cases}
 \tag{22}
\]

To see this, \(F_3\) is the span of products of \(L\) and \(U\); skew symmetry handles their opposite ordering and the \(A\)-module identity handles extra degree-zero inputs. Its vacuum coefficients are exactly the scalar span of \(B(U_h,L_h)\), using the annihilation operators (20) and invariance in the reverse direction. The perfect linking pairing (4) has scalar image \(t^{-e_h}S/S\) in grade \(h\). Taking their sum proves (22).

If \(E<\infty\), then \(t^EL\subseteq A\), so multiplying a triple product by \(t^E\) moves one of its \(L\)-inputs to filtration degree zero. Thus

\[
 t^EF_3\subseteq U,
 \tag{23}
\]

and every conformal grade of \(F_3\) and \(J\) is finite. If \(E=\infty\), (22) and \(A\)-stability imply \(F A\subseteq F_3\), hence

\[
 \boxed{E=\infty\quad\Longrightarrow\quad
 F_3=V_F,\qquad F_r=V_F\ (r\geq3).}
 \tag{24}
\]

In that case \(E_{\leq3}\) is the full associated graded algebra. The failure of a uniform bound already puts the whole fraction-field vacuum in the third filtration step.

There is also an exact conductor description:

\[
 F_3^\#=
 \{a\in A:Y(a,z)L\subseteq A((z))\}
 =\operatorname{Ann}_A(H).
 \tag{25}
\]

Pairing with products of \(L\) and \(U\), then using \(U^\#=A\), the integral adjoint family, and skew symmetry proves the first equality. The second is the actual \(A\)-module annihilator. In degree zero this is \(\operatorname{Ann}_S(H)\mathbf1\). Integral finite generation of \(L\) as an \(A\)-module would give a global nonzero annihilator of \(H\), by clearing denominators of finitely many module generators. Generic vacuum cyclicity does not imply that integral finite-generation premise.

Whenever \(J_h\) is finite, its induced pairing with
\(A_h/(A_h\cap F_3^\#)\) is perfect. After quotienting the radical, the direct sum of filtration degrees zero and two is then an isotropic Lagrangian subalgebra: degree-two products among themselves vanish, and degree zero preserves degree two. In contrast, the physically marked degrees zero and one, corresponding to \(A\subset L\), fail to be a subalgebra exactly when \(\mu\ne0\).

Thus an unmarked Witt theory that declares the former Lagrangian subalgebra metabolic again discards the actual physical polarization. Retaining the marked midpoint filtration is essential if a sewing invariant is to retain the cubic defect.

## A finite marked cyclic subquotient

A fixed critical range does not require the global boundedness in (22). For any integer \(e\geq1\), take the actual vertex subalgebra of \(E_{\leq3}\)

\[
 E'_e=A\oplus H[t^e]\oplus K\oplus J[t^e].
 \tag{26}
\]

It is closed because an input killed by \(t^e\) gives an output killed by \(t^e\). In particular \(H[t^e]\cdot K\subseteq J[t^e]\). The submodule

\[
 I_e=t^eA\oplus0\oplus t^eK\oplus0
 \tag{27}
\]

is a vertex ideal of \(E'_e\): its products with \(H[t^e]\) or \(J[t^e]\) vanish when they could leave the displayed ideal, while \(A\) preserves its two nonzero components. Consequently

\[
 \widehat E_e=E'_e/I_e
 =A/t^eA\oplus H[t^e]\oplus K/t^eK\oplus J[t^e]
 \tag{28}
\]

is an actual vertex algebra over \(S/t^eS\). The form (17) descends and takes values in \((F/S)[t^e]\), identified with \(S/t^eS\) after the already chosen uniformizer is fixed.

Every conformal grade in (28) is finite. For the only potentially new case, \(J_h\) injects into \(\operatorname{Hom}_S(A_h,F/S)\), so \(J_h[t^e]\) injects into the finite module \(\operatorname{Hom}_S(A_h,S/t^eS)\). The \(H[t^e]\)-\(K/t^eK\) pairing is perfect. The only remaining radical is in degree zero of the filtration:

\[
 C_e/t^eA,\qquad
 C_e=\{a\in A:B(a,J[t^e])=0\text{ in }F/S\}.
 \tag{29}
\]

Here the notation \(B(a,J[t^e])\) uses the well-defined pairing (17). An invariant-form radical is a vertex ideal. Quotienting it gives a finite-per-conformal-grade vertex algebra

\[
 \boxed{
 E_e^{\mathrm{cyc}}
 =A/C_e\oplus H[t^e]\oplus K/t^eK\oplus J[t^e]
 }
 \tag{30}
\]

with a perfect invariant pairing valued in \(S/t^eS\). Perfectness of the degree-zero/degree-three pairing follows by duality from the finite inclusion
\(J_h[t^e]\subseteq\operatorname{Hom}_S(A_h,S/t^eS)\).
The module \(F/S\) is injective over a DVR, so restriction of the finite dual pairing is surjective.

Writing \(C=F_3^\#\), one can equivalently take \(C_e=C+t^eA\). In the bounded case this follows from finite duality between \(J_h\) and \(A_h/C_h\); in the unbounded case \(F_3=V_F\), so \(C=0\), \(J_h=V_h/U_h\), and the annihilator is exactly \(t^eA_h\).

If \(e\geq\max_{h\leq n}e_h\), this object retains the complete \(H_h,K_h\) and their linking pairings through the critical weight. For a specified OPE identity one also includes the finitely many source and output weights occurring in that identity. Thus the actual selected cubic defect can be preserved without a global denominator bound.

The torsion vacuum is retained, not normalized away: conformal weight zero can include the degree-three summand \(J_0[t^e]\) as well as the degree-zero unit. This is not a CFT-type free lattice or a new strongly rational VOA.

The marked submodule \(A/C_e\oplus H[t^e]\) is maximal isotropic. Its failure of vertex closure is exactly the residual product \(\mu\bmod t^eK\). The alternative \(A/C_e\oplus K/t^eK\) is a closed Lagrangian subalgebra. Therefore the ordinary unmarked Witt class still vanishes, while the marked actual OPE defect remains visible.

## Unscaled Jacobi has a definite third-layer output

The third layer supplies the missing output for nesting the defect without clearing denominators. Its actual products are

\[
 \gamma_m^L:H\otimes K\longrightarrow J,\qquad
 \gamma_m^R:K\otimes H\longrightarrow J.
\]

They are independent of lifts because changing an input to a lower filtration degree puts the product in \(U=F_2\). The actual commutator identity descends to

\[
\begin{aligned}
 \gamma_m^L\bigl(x,\mu_k(y,z)\bigr)
 -\gamma_k^L\bigl(y,\mu_m(x,z)\bigr)
 =\sum_{i\geq0}\binom mi
 \gamma_{m+k-i}^R\bigl(\mu_i(x,y),z\bigr)
 \quad\text{in }J.
\end{aligned}
\]

This is a canonical unscaled relation among actual OPE defects. Pairing its output with \(A\) using (17) gives corresponding Ward relations for the cubic linking tensor (6). The relation takes values in \(J\); it is not an associativity assertion for a fictitious \(H\)-valued product.

## Denominator-cleared products and an actual residue ideal

The extension (3) also supplies exact nonlinear relations. Suppose a nonzero \(d\in S\) annihilates \(H\) and \(K\), either globally or in the finitely many intermediate grades of a selected identity. Then

\[
 dL\subseteq A,\qquad dU\subseteq L
 \tag{31}
\]

in those grades. Multiplication by \(d\) on (3) induces the canonical map

\[
 r_d:K\longrightarrow H,\qquad
 X+L\longmapsto dX+A.
 \tag{32}
\]

Define \(\nu_{d,m}=r_d\mu_m\). The actual commutator identity gives

\[
\begin{aligned}
 \mu_m\bigl(x,r_d\mu_k(y,z)\bigr)
 -\mu_k\bigl(y,r_d\mu_m(x,z)\bigr)
 =\sum_{i\geq0}\binom mi
 \mu_{m+k-i}\bigl(r_d\mu_i(x,y),z\bigr).
\end{aligned}
 \tag{33}
\]

For verification, lift \(x,y,z\) to \(L\); both sides are the corresponding actual commutator identity multiplied by \(d\), then reduced modulo \(L\). Only finitely many nonzero terms occur on fixed vectors. The full iterate and Borcherds identities follow in the same way. This is an actual relation among the finite cubic defects, not a condition imposed on an arbitrary cubic tensor.

When one nonzero \(d\) works in all grades, there is a concrete realization:

\[
 \boxed{
 (H,\nu_d)\ \xrightarrow{\sim}\ dL/dA
 \ \subseteq\ A/dA,\qquad
 u+A\longmapsto du+dA.
 }
 \tag{34}
\]

The right side is a genuine vertex ideal. It is stable under \(A\), and \(d^2Y(L)L\subseteq dL\) by (31). Injectivity of the displayed map uses torsion-freeness of \(L\); its product is
\((du)_m(dv)=d^2u_mv\), exactly the image of \(r_d\mu_m(u,v)\). Thus the denominator-cleared linking algebra is an actual ideal in a residue vertex algebra. If there is no global common annihilator, (33) remains a bounded identity but (34) is not asserted globally.

The contraction in (33) is encoded by the symmetric linking form

\[
 q_d(X+L,Y+L)=dB(X,Y)\bmod S
 =\lambda(X+L,r_d(Y+L)).
 \tag{35}
\]

It is well-defined by \(dU\subseteq L\), and its radical is exactly \(\ker r_d\). The form depends on the specified \(d\); no canonical generator of an annihilator ideal or universal denominator twelve is supplied by this construction.

## The same row filtration controls a selected cyclic class

There is a direct connection with the independently constructed [actual colored row order](colored-sewing-composition.md#the-midpoint-row-filtration). Fix the critical grade \(n\), keep creation columns \(P=A_n\), and use annihilation labels successively from \(A_n\), \(L_n\), and \(U_n\). These are actual opposite-field comparisons with integral vacuum output.

For the intermediate row lattice

\[
 Q_L=B(L_n,-)|_{A_n}\subseteq P^\vee,
 \qquad
 \Lambda_L=
 \begin{pmatrix}
 S&Q_L\\
 P&S1_P+P\otimes Q_L
 \end{pmatrix},
 \tag{36}
\]

the marked cocenter class \(\alpha_L=[e_P-d_ne_{\mathrm{vac}}]\) has exact annihilator

\[
 \boxed{
 \operatorname{Ann}_S(\alpha_L)
 =\operatorname{Ann}_S(P^\vee/Q_L)
 =\operatorname{Ann}_S(K_n)
 =\operatorname{Ann}_S(H_n).
 }
 \tag{37}
\]

Thus the exponent \(e_n\) of the midpoint's actual multiplication defect is also the exact exponent of this selected cyclic torsion class. The global supremum of these exponents is exactly the torsion-vacuum bound (22). The finite construction (30), with \(e\) large enough for the critical grades, retains the same finite \(H_n,K_n\) controlling (37).

This comparison concerns the common actual row filtration. It does not identify \(\alpha_L\) with a particular class in the cubic complex or assign it a scalar value. The colored-order linking cochain has its own precise integrality condition. With

\[
 J_L=B(A_n,L_n),
\]

its fractional partial-trace cochain at scalar \(\nu\) is integral exactly when \(\nu J_L\subseteq S\); only under that condition does its canonical linking evaluation give \(\nu d_n\bmod S\). Enlarging further to all \(U_n\)-rows kills the cyclic torsion but changes the pairing-value ideal to

\[
 B(A_n,U_n)=S.
 \tag{38}
\]

A fractional \(\nu\) then loses that integral cochain. Consequently the actual cubic torsion-vacuum construction does not justify transporting the selected fractional linking functional across the row enlargement for free.

## What is still needed for the selected trace

The actual data now include a minimal cubic defect with no common radical, an honest associated graded vertex extension, its necessary torsion vacuum, finite marked cyclic subquotients, and both unscaled and denominator-cleared Jacobi relations. The row comparison (37) puts the same finite defect in the selected colored-order torsion calculation. These constructions use all state fields. They neither turn the midpoint into the integral vacuum object nor assume that the pairing-order augmentation has finite projective dimension.

The generic holomorphic fiber is retained in (13) and (16), but that fact alone supplies no equation identifying the critical class with a null class of the marked linking construction. Ordinary discriminant Witt data are already metabolic, while the third layer's invariant form has a different Lagrangian from the physically marked midpoint. Forgetting that distinction loses the multiplication defect.

The finite object (30) itself has zero generic fiber. Any use of generic holomorphicity must therefore retain its actual comparison with the original filtered VOA; it cannot be recovered by applying a generic semisimplicity assertion to the finite torsion object alone. The construction and its cyclic identities are not, by themselves, a rank-divisibility theorem.

A successful comparison would have to produce a specified marked cyclic or quadratic characteristic class from this actual filtered object and prove that its evaluation on the raw critical coevaluation is \(n\dim V_n/12\) with the required integral normalization. No such comparison or vanishing is proved here. In particular, no arbitrary linking element has been assigned that value, and the established vertex-algebra identities do not by themselves furnish the factor twelve.
