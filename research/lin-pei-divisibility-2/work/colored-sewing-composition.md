# Colored sewing composition

Status: the actual graded mode algebra supplies two composable puncture directions without a unit return between the full lattices. At the selected grade, the canonical mixed coevaluation gives an explicit integral homotopy transporting the existing degree-two and degree-four terms of \(\Xi_n\) to a vacuum endpoint. Keeping only the original state rows produces a new, precisely measured torsion class. A fractional partial-trace cochain realizes the Lin–Pei phase as its linking value whenever the indicated pairing-ideal condition holds, including the accepted conformal-line branch. The remaining holomorphic cancellation is not established.

The [entry](../ENTRY.md) was reread in full. The constructions of [the existing cycle](integral-derived-sewing.md), [its zero-mode and smoothing comparison](cyclic-sewing-comparison.md), and [the midpoint's multiplication defect](module-multiplication-descent.md) are accepted inputs. The scope remains the full strongly rational holomorphic complex VOA class, with no unitarity assumption. All integral statements below refer to the supplied coordinate hull over a characteristic-zero DVR \(R\), with fraction field \(F\).

## The two native mode directions

Let \(\mathcal U=\bigoplus_{s\in\mathbb Z}\mathcal U_s\) be the algebra of finite actual integral mode words, graded by energy shift. Define the left and right ideals

\[
 I=\mathcal U\mathcal U_{<0},\qquad
 J=\mathcal U_{>0}\mathcal U,
 \qquad
 C=\mathcal U_0/
 \sum_{s>0}\mathcal U_s\mathcal U_{-s},
 \qquad
 P^+=\mathcal U/I,\quad P^-=\mathcal U/J.
 \tag{1}
\]

Here \(P^+\) is a left \(\mathcal U\), right \(C\) bimodule and \(P^-\) is a left \(C\), right \(\mathcal U\) bimodule. Multiplication, followed by the degree-zero quotient, gives

\[
 \beta:P^-\otimes_{\mathcal U}P^+\xrightarrow{\ \sim\ }C.
 \tag{2}
\]

Indeed, the tensor product is \(\mathcal U/(I+J)\); every nonzero degree lies in \(I+J\), and the remaining degree-zero relations are exactly those in (1). Consequently

\[
 \mathfrak A_R=P^+\otimes_C P^-,
 \qquad
 (p\otimes q)(p'\otimes q')
   =p\,\beta(q,p')\otimes q'
 \tag{3}
\]

is an associative, possibly nonunital, integral algebra. This composition contracts the two puncture directions. It does not require an inverse map \(M^\#\to M\).

There is a useful exact derived calculation already at this level:

\[
 \boxed{
 I\cap J=JI,\qquad
 \operatorname{Tor}^{\mathcal U}_1(P^-,P^+)=0,\qquad
 \operatorname{Tor}^{\mathcal U}_2(P^-,P^+)
 =\ker(J\otimes_{\mathcal U}I\longrightarrow JI).
 }
 \tag{4}
\]

For the intersection identity, in degree \(d>0\) one has \(J_d=\mathcal U_d\), while every generator of \(I_d\) has the form \(a_{d+s}b_{-s}\), hence belongs to \(JI\). The negative-degree argument is the reverse, and \(I_0=J_0=\sum_{s>0}\mathcal U_s\mathcal U_{-s}\subseteq JI\). The Tor formulas follow from the two quotient exact sequences. Thus the first possible derived correction is explicitly a multiplication syzygy in degree two; the existence of (2) does not discard it.

Let \(\varepsilon\) extract the vacuum coefficient, and write \(j(v)=B(v,-)\) for the invariant-form embedding \(M\to M^\vee\). There are actual surjections

\[
 P^+\longrightarrow M,\quad [a]\longmapsto a\mathbf1,
 \qquad
 P^-\longrightarrow j(M),\quad [b]\longmapsto\varepsilon b.
 \tag{5}
\]

Negative shifts kill the vacuum, and the vacuum functional kills positive shifts, so the maps are well defined. The integral adjoint anti-involution gives \(\varepsilon b=B(b^\dagger\mathbf1,-)\). Conversely, \(v=v_{-1}\mathbf1\) and its adjoint supply every vector and every row in (5). With the vacuum augmentation \(\epsilon_C:C\to R\), their compatibility is

\[
 \epsilon_C\beta(q,p)
 =(\varepsilon q)(p\mathbf1).
 \tag{6}
\]

Therefore (3) maps surjectively as an algebra to the actual pairing algebra \(M\otimes_Rj(M)\), with rank-one composition.

There is also an explicit native Hochschild comparison. Put \(p_0=q_0=[1]\), so \(\beta(q_0,p_0)=1_C\). Then

\[
 b\bigl((p\otimes q_0)|(p_0\otimes q)\bigr)
 =p\otimes q-p_0\beta(q,p)\otimes q_0.
\]

It follows that \(HH_0(\mathfrak A_R)\cong HH_0(C)\): the inverse maps are contraction \([p\otimes q]\mapsto[\beta(q,p)]\) and the vacuum-corner inclusion. Contraction takes commutators to commutators in \(C\). An integral dual frame, when present, is therefore transported to its rank times the vacuum corner. The native composition retains the vacuum value; it does not make that value zero. This calculation uses only Hochschild \(b\).

This is the same puncture-tensor pattern as the mode-transition construction using the completed universal mode algebra. Nafcha identifies the characteristic-zero zeroth puncture and node homology with the corresponding induced modules and mode-transition bimodule. These source results do not identify our finite-word algebra, its integral completion, or the Tor group (4) with the full integral derived sewing object. In particular, no Connes operator on an arbitrary native coefficient bimodule is being assumed. [Nafcha II, Definition 2.15 and Theorem 4.11](https://arxiv.org/html/2606.13986v2#S4.SS2)

## Vacuum-channel composition at the selected grade

Fix \(n>0\), set \(P=M_n\), and let \(d=\operatorname{rank}_R P=d_n\). The case \(P=0\) has zero selected value, so suppose \(d>0\). The actual mixed field with dual label \(f\in N_n=M_n^\#\) maps \(M\) to \(N=M^\#\). Its vacuum output is nevertheless in \(N_0=R\mathbf1\).

Consequently the selected creation and annihilation maps have the genuine types

\[
 C_u:R\mathbf1\longrightarrow P,\quad 1\longmapsto u,
 \qquad
 A_f:P\longrightarrow R\mathbf1,\quad x\longmapsto B(f,x).
 \tag{7}
\]

They are obtained by the creation mode \(u_{-1}\) and the opposite-coordinate annihilation residue, with the vacuum and critical projections at their endpoints. Explicitly the latter residue is the finite sum of modes of \((-1)^nL_1^{(k)}f\) having shift \(-n\). Thus (7) uses actual fields, not an arbitrary isomorphism of lattices.

Choose dual bases \(u_i\in P\), \(f^i\in N_n\), and put \(C_i=C_{u_i}\), \(A_i=A_{f^i}\). Then

\[
 A_iC_j=\delta_{ij}e_0,\qquad
 \sum_i C_iA_i=e,\qquad
 e=P_n,\quad e_0=P_0.
 \tag{8}
\]

The canonical mixed coevaluation is the second equality. Its higher products now compose through the vacuum object. No field with domain all of \(N\) and output all of \(M\) has been introduced.

Add the actual complementary idempotent \(r=1-e_0-e\). The resulting comparison subalgebra of the mode-plus-finitary extension is

\[
 \mathcal B=
 \operatorname{End}_R(R\mathbf1\oplus P)\oplus Rr.
 \tag{9}
\]

Its unit is the original ambient unit. Hence its normalized mixed complex maps to the ambient operator mixed complex. The subcomplex with at least one finitary matrix factor maps to the already constructed relative complex and contains exactly the normalized Chern chains used in \(\Xi_n\). The selected projections in this construction are explicit comparison operators; they are not asserted to belong to the finite ordinary state-zero-mode algebra.

## An explicit homotopy for the existing higher terms

Use matrix units \(E_{ij}\), with index \(0\) for the vacuum, so \(E_{i0}=C_i\) and \(E_{0i}=A_i\) for \(i>0\). The separability tensor

\[
 \sum_{i=0}^{d}E_{i0}\otimes E_{0i}+r\otimes r
 \tag{10}
\]

has product one and commutes with the left and right actions of \(\mathcal B\). It gives the following completely integral normalized Hochschild homotopy:

\[
 \begin{aligned}
 h_k(a_0|\cdots|a_k)
 ={}&\sum_{i=0}^{d}
 E_{i0}\,|\,E_{0i}a_0\,|\,a_1\,|\cdots|\,a_k\\
 &+r\,|\,ra_0\,|\,a_1\,|\cdots|\,a_k .
 \end{aligned}
 \tag{11}
\]

Every position after the first is barred. Direct use of (10) gives \(bh+hb=1\) in positive degree, while in degree zero

\[
 bh_0(a)
 =a-\operatorname{Tr}_{R\oplus P}(a)e_0-a_r r.
 \tag{12}
\]

Write \(\operatorname{ch}^-(e)=\sum_{k\geq0}z^kc_{2k}(e)\), using exactly the previously fixed coefficients \(c_0(e)=e\), \(c_2(e)=(1-2e)|e|e\), and \(c_4(e)=6(2e-1)|e|e|e|e\). Set

\[
 \beta_{2k}=c_{2k}(e)-d\,c_{2k}(e_0),
 \qquad
 y_1=\sum_{i=1}^{d}C_i|A_i,
 \qquad
 y_{2k+1}=h_{2k}(\beta_{2k}-By_{2k-1})\quad(k\geq1).
 \tag{13}
\]

The first boundary is \(by_1=e-de_0=\beta_0\). Each successive argument of \(h\) is a Hochschild cycle, because \(b\beta_{2k}=-B\beta_{2k-2}\). Equations (11)–(13) therefore give the exact integral relation

\[
 \boxed{
 (b+zB)\sum_{k\geq0}z^ky_{2k+1}
 =\operatorname{ch}^-(e)-d\,\operatorname{ch}^-(e_0).
 }
 \tag{14}
\]

In particular \(y_3=h_2(\beta_2-By_1)\) and \(y_5=h_4(\beta_4-By_3)\) are specified finite, integral formulas for the degree-two and degree-four comparison. Multiplying (14) by \(n\) transports the existing \(\Xi_n\) to \(nd\,\operatorname{ch}^-(e_0)\). This is a homotopy for that cycle, rather than a second construction with the same numerical trace.

All chains remain in the relative finitary mixed complex: a matrix factor is finitary, and any complement term retains one of the finitary barred factors. Neither a division by two or three nor an inverse Gram matrix over \(R\) occurs. The full \(z\)-adic homotopy is retained: although the Chern terms of degree at least six vanish modulo twelve, \(By_5\) need not vanish modulo twelve, so truncating the homotopy there is not justified.

The relative trace of the right endpoint is still \(nd\). Formula (14) transports the selected value to the vacuum; it does not annihilate it.

## The physical row order and its exact torsion class

Retain columns \(P=M_n\), but allow only the original state rows

\[
 Q_0=j(M_n)\subseteq P^\vee,\qquad
 T=P\otimes_RQ_0\subseteq\operatorname{End}_R(P),\qquad
 B_0=R\,1_P+T.
 \tag{15}
\]

The selected two-object order generated by these arrows and the two object identities is

\[
 \Lambda(Q_0)=
 \begin{pmatrix}
 R&Q_0\\
 P&B_0
 \end{pmatrix}.
 \tag{16}
\]

Define two different ideals:

\[
 J_n=Q_0(P)=B(M_n,M_n),\qquad
 \mathfrak d_n=\{a\in R:a\,1_P\in T\}
 =\operatorname{Ann}_R(P^\vee/Q_0).
 \tag{17}
\]

If the row lattice has Smith factors \(t^{a_1},\ldots,t^{a_d}\), then \(J_n=(t^{\min a_i})\), whereas \(\mathfrak d_n=(t^{\max a_i})\). The pairing-value ideal and the denominator of a full coevaluation must therefore be distinguished.

There is an exact cocenter calculation:

\[
 \boxed{
 HH_0(\Lambda(Q_0))
 \cong R[e_0]\oplus(R/\mathfrak d_n)\alpha,
 \qquad
 \alpha=[e-de_0].
 }
 \tag{18}
\]

Off-diagonal elements are commutators with the object identities. A cross commutator identifies \(p\otimes q\in T\) with \(q(p)e_0\). Thus the remaining generators are \(e_0,e\); writing the same element of \(B_0\) in two ways imposes exactly \(a(e-de_0)=0\) for \(a1_P\in T\). Conversely the map

\[
 a e_0+b e+t\longmapsto
 (a+bd+\operatorname{Tr}t,\ \bar b)
 \in R\oplus R/\mathfrak d_n
 \tag{19}
\]

is well defined and kills every commutator. This proves that (18) has no additional relation.

Choose a generator \(D\) of \(\mathfrak d_n\). The cleared coevaluation supplies an actual physical bar chain

\[
 c_D=\sum_i C_i\,|\,D A_i\in C_1(\Lambda(Q_0)),
 \qquad
 \boxed{bc_D=D(e-de_0).}
 \tag{20}
\]

Thus (20) is a selected torsion relation whose annihilator is known exactly. Enlarging the rows to all of \(P^\vee\) makes \(D=1\) and gives the first term of the homotopy (14).

For the selected order including the object identities, the recursive homotopy satisfies the denominator bound \(D^{k+1}y_{2k+1}\in C_{2k+1}(\Lambda(Q_0)\oplus Rr)\). Each application of (11) uses at most one additional dual row. This does not give a single denominator clearing the whole negative-cyclic series. It also makes no such bound for a stricter native state order from which the selected object identities have been removed.

## The selected phase as a torsion linking value

Let \(t_P\) be the partial trace of the lower-right \(P\)-block in (16). For \(x,x'\in\Lambda(Q_0)\), with off-diagonal entries \(p,q,p',q'\), one has

\[
 t_P([x,x'])=q'(p)-q(p').
 \tag{21}
\]

Consequently, for a scalar \(\nu\in F\),

\[
 \boxed{
 f_\nu=\nu\,t_P b:C_1(\Lambda(Q_0))\longrightarrow R
 \text{ is integral if and only if }\nu J_n\subseteq R.
 }
 \tag{22}
\]

Under this precise condition \(f_\nu\) kills \(\ker b\), so it induces an integral functional on \(\operatorname{im}b\). Since \(C_0=\Lambda(Q_0)\) is finite free, its failure to extend to an integral functional on \(C_0\) defines a class in

\[
 \operatorname{Ext}^1_R(HH_0(\Lambda(Q_0)),R)
 \cong \operatorname{Hom}_R((R/\mathfrak d_n)\alpha,F/R).
 \tag{23}
\]

The actual cleared primitive (20) computes its linking value:

\[
 \boxed{
 \ell_\nu(\alpha)
 =\frac{f_\nu(c_D)}{D}\bmod R
 =\nu d_n\bmod R.
 }
 \tag{24}
\]

This value is independent of the chosen generator, cleared primitive, and integral representative. In particular, whenever \(nJ_n\subseteq12R\), taking \(\nu=n/12\) realizes the desired obstruction \(nd_n/12\bmod R\) as the linking value of a specified actual selected torsion class.

The premise of that specialization is not asserted for every model. It is already proved for the accepted conformal-line branch \(V_2=F\omega\): the opposite field of \(\omega/(12n)\) gives \(J_n\subseteq12R\). Thus this branch has the canonical integral cochain (22) with precisely the desired normalization. [Module multiplication descent, conformal-line branch](module-multiplication-descent.md#the-conformal-line-branch-retains-a-proper-critical-ideal)

The linking class vanishes exactly when \(\nu d_n\in R\). Under the premise of (22), this is also exactly when \(\nu t_P\) is integral on \(C_0\): the trace of \(T\) lies in \(J_n\), and the extra generator \(e\) has trace \(d_n\). Therefore no divisibility has been proved by merely producing (24).

The full dual-row enlargement has pairing-value ideal \(P^\vee(P)=R\). A nonintegral \(\nu\) then makes (22) nonintegral. Hence the integral homotopy (14) cannot be combined with the fractional linking cochain by silently enlarging the row lattice: the enlargement kills \(\alpha\), but loses the integral normalized cochain. This identifies the exact arithmetic cost of the otherwise valid higher composition.

## The midpoint row filtration

The same calculation accommodates the actual multiplication defect. Use the canonical vertex overorder \(A=\mathcal A(L)\), with

\[
 A\subseteq L=L^\#\subseteq U=A^\#,
 \qquad
 H_n=L_n/A_n,\quad K_n=U_n/L_n.
 \tag{25}
\]

The accepted linking pairing \(K_n\times H_n\to F/R\) is perfect. Keep columns \(P=A_n\), and enlarge their annihilation labels successively from \(A_n\) to \(L_n\) to \(U_n\). Every selected annihilation has integral vacuum output, so the three orders (16) are actual selected field comparisons.

For the intermediate row lattice \(Q_L=B(L_n,-)|_{A_n}\), formula (18) gives

\[
 \boxed{
 \operatorname{Ann}(\alpha_L)
 =\operatorname{Ann}(P^\vee/Q_L)
 =\operatorname{Ann}(U_n/L_n)
 =\operatorname{Ann}(L_n/A_n).
 }
 \tag{26}
\]

Thus the same finite defect that measures the midpoint's failure to be the vacuum algebra measures the exact torsion order of this intermediate selected class. Full \(U_n\)-rows kill it. Equation (26) does not identify the derived multiplication defect with this cyclic class, nor construct a scalar cancellation of (24); it gives an actual common lattice filtration through which such a comparison must pass.

## The smoothing endpoint is retained

The forward local plumbing relation for the creation arrow and a dual row is

\[
 u\otimes f-q^nB(f,u)\mathbf1\otimes\varepsilon.
 \tag{27}
\]

This is the evaluation-oriented relation already obtained from actual regular node currents. In the corresponding twisted first bar, the summed relation is

\[
 \boxed{b_q\sum_i C_i|A_i=e-q^n d_ne_0.}
 \tag{28}
\]

Closing its two endpoints gives the same series \(q^nd_n\). The local insertion \(\nabla_q=D_q+L_0\otimes1\) multiplies both terms of (27) by \(n\); equivalently the \(q\)-derivative of the vacuum endpoint supplies \(nq^nd_n\). Thus a forward comparison does not turn (20) or (14) into a primitive with zero selected value. [Relative sewing insertion](relative-sewing-insertion.md#an-insertion-that-preserves-the-deformed-ward-relation)

The dual annihilation field away from its selected vacuum endpoint still maps \(M_h\) into \(N_{h-n}\). Its positive-energy output need not lie in \(M\). The vacuum-channel construction therefore solves the higher composition at the selected corner while retaining, rather than resolving, the global multiplication and row-descent defect.

## Genuine module-map composition retains a higher obstruction

For comparison, the category of actual \(M\)-module maps has a different pair of arrows. Let \(M\subseteq X\), where \(X=L\) or \(N\), and suppose the global conductor is \(\operatorname{Ann}_R(X/M)=gR\ne0\). Scalar-intertwiner rigidity gives its exact two-object algebra

\[
 A_g=\begin{pmatrix}R&gR\\R&R\end{pmatrix}.
 \tag{29}
\]

Write \(u:M\to X\) for inclusion and \(v:X\to M\) for \(g\,\mathrm{id}\). Then \(vu=ge_0\), \(uv=ge_1\). This category uses module intertwiners; the mixed field coefficients above are generally not such intertwiners.

Normalize its cyclic bar by the two object identities, equivalently over the split separable color algebra \(Re_0\oplus Re_1\). Let \(x_k=(v,u,\ldots,v,u)\) have degree \(2k+1\), and let

\[
 \zeta_k=e_0|(v|u)^k-e_1|(u|v)^k,\qquad
 \zeta_0=e_0-e_1.
 \tag{30}
\]

The relevant exact mixed differentials are

\[
 bx_k=g\zeta_k,\qquad Bx_k=(k+1)\zeta_{k+1},
 \qquad b\zeta_k=B\zeta_k=0.
 \tag{31}
\]

Together with the reversed alternating chains these give
\(HH_0(A_g)=R[e_1]\oplus(R/g)\zeta_0\),
\(HH_{2k}(A_g)=R/g\) for \(k\geq1\), and odd Hochschild homology zero. Already

\[
 (b+zB)(gx_0-zx_1)
 =g^2\zeta_0-2z^2\zeta_2.
 \tag{32}
\]

In the product completion defining negative cyclic chains, the exact annihilator is

\[
 \boxed{
 \operatorname{Ann}_{HC^-_0}(\zeta_0)
 =\left\{a\in R:
 \frac{k!a}{g^{k+1}}\in R\text{ for every }k\geq0\right\}.
 }
 \tag{33}
\]

Indeed the coefficients of a putative primitive satisfy \(ga_0=a\) and \(ga_k+ka_{k-1}=0\). Over an unramified DVR at two or three, every proper conductor makes this annihilator zero: the required valuations \((k+1)v(g)-v_p(k!)\) are unbounded. More generally, with \(v(p)=e_R\), they are unbounded precisely when \(v(g)\geq e_R/(p-1)\), including equality by the unbounded digit sums in Legendre's formula.

This is an actual higher obstruction to replacing a nonunit return by a cyclic inverse. It does not supply the desired phase: on every grade the two module identity traces are equal, so the canonical selected trace kills \(\zeta_0\) and its entire conductor sector. If the global conductor is zero there is no reverse arrow at all; the alternating complex above must not be retained with a formal substitution \(g=0\).

## The remaining holomorphic relation

The new constructions provide both an actual two-direction mode composition and an explicit homotopy for the existing higher \(\Xi_n\) terms. They also identify a selected torsion class with exact annihilator and, under a stated arithmetic premise, an integral cochain whose linking value is precisely \(nd_n/12\bmod R\). The midpoint gives an actual intermediate row filtration with the defect (26).

What remains is a holomorphic relation in the integral derived gluing object that trivializes this selected linking class while retaining its fractional cochain and the smoothing vacuum endpoint. Generic holomorphy only kills these torsion comparisons after extending scalars. Full dual rows provide the homotopy but destroy the fractional cochain's integrality; the forward Ward relation retains the same vacuum value. No comparison accomplishing all three requirements is established, and the universal Lin–Pei proposition remains unresolved.
