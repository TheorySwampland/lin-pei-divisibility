# The higher binary marked physical cap

Fourteenth-batch author derivation, awaiting independent review. The [entry](../ENTRY.md) was reread in full. The actual binary curve, its mixed-characteristic CM order and conductor, the original \(12n\) cap, and the first scalar normal source are accepted inputs from [the preceding physical comparison](binary-physical-cap.md). This note constructs an actual marked physical propagator for the retained \(q_b\) column and its regular half-Hasse endpoint. It does not identify either with an unmarked node-weight coefficient.

## The original finite physical propagator

Retain the original graded seed \(S\), invariant form \(B\), physical dual \(S^\#\), and bounded module
\[
e=\omega/12,\qquad
S\subset L=L_e\subset S^\#.
\]
No Gram matrix of \(S\) is assumed perfect. For an original basis \(v_{h,i}\) and Gram matrix \(\Gamma_h\), put
\[
\Omega_h=\sum_i v_{h,i}\otimes v_h^i,\qquad
v_h^i=\Gamma_h^{-1}v_{h,i}^\vee,\qquad
\Omega_{\le6}(\epsilon)=\sum_{h=0}^6\epsilon^h\Omega_h.
\tag{1}
\]
The original invariant norm remains \(B(\omega,\omega)=12n\).

For a bounded inhomogeneous physical state \(v=\sum_{h=0}^d v_h\), define the weighted left mark
\[
\ell_{d,v}(\epsilon)(x_h)
=\epsilon^{d-h}B(v_h,x_h),\qquad x_h\in S_h.
\tag{2}
\]
Because \(v_h\in S^\#\), this is an integral linear functional on the original seed, with the displayed nonnegative normal powers. Direct contraction of the original Gram tensor proves
\[
\boxed{
(\ell_{d,v}(\epsilon)\otimes1)\Omega_{\le d}(\epsilon)
=\epsilon^d v.
}
\tag{3}
\]
Equation (3) is not a replacement of \(S^\#\) by \(S\). The physical inverse Gram matrix is what sends the integral functional back to the possibly nonprimal state \(v\). Its coefficient class in \(L/S\) remains.

The construction is compatible with the original coefficient inclusion. It identifies the two complexes
\[
[B(S)\longrightarrow B(L)]
\xrightarrow{\ \Omega\ }
[S\longrightarrow L]
\tag{4}
\]
grade by grade, with their actual inclusions, rather than replacing either by a perfect residual pairing. Thus the original coefficient boundary and its higher Tor are retained by this marked contraction.

## The fourth normal mark is an actual physical row

Use the literal column from [the divided normal calculation](binary-normal-divided-current.md):
\[
q_b=\frac{\mathcal C_4(b)}2,\qquad
4q_b=2\mathcal C_4(b)\in S,\qquad q_b\in L.
\]
Write \(\Delta=b^3-27\), \(A=L_{-2}^2\mathbf1\), and
\[
\Gamma(b)=-486nb+(72n^2-6n)b^4+\frac{12nb^4}{\Delta}.
\]
Then
\[
q_b=\frac{81}{4}A-\frac{135b}{4}T\omega
+b^2\left(\frac{117-216n}{4}-\frac9{2\Delta}\right)\omega
+\frac{\Gamma(b)}2\mathbf1.
\tag{5}
\]

There is an explicit positive-mode realization of (2). Let \(\pi_0\) project the left state to the original vacuum line and define
\[
\boxed{
\begin{aligned}
\mathsf M_q(\epsilon,b)
={}&\frac{81}{4}L_2^2
-\frac{135b\epsilon}{4}L_3\\
&+b^2\epsilon^2
\left(\frac{117-216n}{4}-\frac9{2\Delta}\right)L_2
+\frac{\Gamma(b)}2\epsilon^4 I.
\end{aligned}}
\tag{6}
\]
The original adjoints \(L_m^\dagger=L_{-m}\) give the exact two-marked physical identity
\[
\boxed{
(\pi_0\mathsf M_q\otimes1)\Omega_{\le4}(\epsilon)
=\epsilon^4\mathbf1\otimes q_b.
}
\tag{7}
\]
For example the first term contracts \(\Omega_4\) with \(L_2^2\), the translated stress term contracts \(\Omega_3\) with \(L_3\) and its additional \(\epsilon\), and the conformal term contracts \(\Omega_2\) with \(L_2\) and \(\epsilon^2\). All four normal powers in (6) are required. No division by \(n\) or adjustment of the \(12n\) norm occurs.

Although (6) has quarters, its selected vacuum-projected functional is integral on the original seed by \(q_b\in L\subset S^\#\). The unprojected operator is not asserted to preserve \(S\). Its physical output remains the actual order-four coefficient mark: at \(b=0\), \(q_0=81A/4\) has exact order four in \(L/S\), as established in the accepted divided-column calculation. Therefore the integral left functional in (7) does not prove primality or integral scalar evaluation of the right output.

## The regular sixth endpoint has a physical mark

The retained half-Hasse endpoint is
\[
\widehat H_3(b)=\frac{\nabla_b^3\mathbf1}{12}\in L.
\tag{8}
\]
It has state weights at most six. Applying (3) with \(d=6\) gives a canonical original physical map to the entire \(b\)-dependent endpoint:
\[
\boxed{
(\ell_{6,\widehat H_3}(\epsilon)\otimes1)
\Omega_{\le6}(\epsilon)
=\epsilon^6\widehat H_3(b).
}
\tag{9}
\]
This retains the original parameter-dependent Ward state, including its scalar phase.

At \(b=0\), the complete endpoint has the explicit state expression
\[
\widehat H_3(0)
=\frac{L_{-2}^3\mathbf1}{324}
-\frac2{81}T\omega-\frac n3\mathbf1.
\tag{10}
\]
Hence its literal opposite mark is
\[
\boxed{
\mathsf M_H(\epsilon)
=\frac1{324}L_2^3
-\frac{2\epsilon^3}{81}L_3
-\frac n3\epsilon^6 I,
}
\tag{11}
\]
and
\[
\boxed{
(\pi_0\mathsf M_H\otimes1)\Omega_{\le6}(\epsilon)
=\epsilon^6\mathbf1\otimes\widehat H_3(0).
}
\tag{12}
\]
The grade-three and vacuum endpoints in (10) are therefore physical lower-grade contractions with additional normal powers. Replacing (12) by a lone grade-six coevaluation deletes those terms.

The full varying-\(b\) mark can also be written explicitly, without an unspecified physical dual. Put
\[
C=L_{-2}^3\mathbf1,\quad
D=L_{-3}L_{-2}\mathbf1,\quad
E=L_{-5}\mathbf1,\quad
F=L_{-4}\mathbf1,\quad B_3=T\omega.
\]
The original Ward vector field has, on states of weight at most four, the exact finite action
\[
N(b)=\frac1\Delta\left(
-9L_{-2}+15bL_{-1}-5b^2L_0+9L_1
+3bL_2+3b^2L_3+(3b^3+9)L_4
\right).
\tag{12a}
\]
Higher positive modes annihilate these inputs. This follows by expanding the actual local equation
\(bq\,x+q^2x^2-x+q=0\) in the accepted Ward field
\(H(q)=(9xq+5b^2q+6bq/x-6b)/\Delta\).

Define
\[
\begin{aligned}
p_B&=5832+(4455-4860n)b^3,\\
p_\omega&=(26244n-9234)b
+(-3888n^2+4536n-1638)b^4,\\
p_0&=78732n+(8424n-34992n^2)b^3
+(1728n^3-432n^2+24n)b^6.
\end{aligned}
\]
Directly applying \(\nabla_b/6\) to the actual \(H_2\) column gives
\[
\boxed{
\begin{aligned}
12\Delta^3\widehat H_3(b)
={}&-729C+3645bD+2430bE\\
&+b^2\bigl((2916n-3159)A-4050F\bigr)\\
&+p_BB_3+p_\omega\omega+p_0\mathbf1.
\end{aligned}}
\tag{12b}
\]
For traceability, write
\[
P=81A-135bB_3+(117-216n)b^2\omega
+\bigl(-972nb+(144n^2-12n)b^4\bigr)\mathbf1,
\quad H_2=P/(2\Delta^2).
\]
Then the numerator in (12b) is exactly
\[
\Delta\,\partial_bP+(12n-6)b^2P+\Delta N(b)P.
\]
This calculation retains the coefficient derivative, all positive-mode central terms, and the scalar Ward phase \(12nb^2/\Delta\). Its polynomial arithmetic was performed directly in the displayed finite basis.

The corresponding opposite mark in (9) is therefore
\[
\boxed{
\begin{aligned}
12\Delta^3\mathsf M_H(\epsilon,b)
={}&-729L_2^3
+\epsilon b(3645L_2L_3+2430L_5)\\
&+\epsilon^2b^2\bigl((2916n-3159)L_2^2-4050L_4\bigr)\\
&+\epsilon^3p_BL_3+\epsilon^4p_\omega L_2
+\epsilon^6p_0I.
\end{aligned}}
\tag{12c}
\]
Here \(L_2L_3\), in that order, is the original adjoint of \(L_{-3}L_{-2}\). Vacuum projection of (12c) followed by the original propagator gives (9) for every retained \(b\), not only its selected scalar residue or the \(b=0\) specialization.

After evaluating the other original vacuum, (12) has exactly the accepted scalar value
\[
f_0\,\sigma_0(\widehat H_3)
=\frac{(-27)^{2n-1}a_n}{2}
\left(na_n-13824a_{n-1}\right).
\tag{13}
\]
On \(n\equiv2\pmod4\), its residue is \((n/2)a_n^2\) modulo two. Equation (12), rather than this scalar residue alone, identifies the endpoint with an actual original-Gram marked physical node source.

## The evaluated quotient needed by the finite detector

The finite scalar criterion does not require integrality of the entire canonical normal-six coefficient. Its actual generator observations are the noncentral defects through normal degree four and the central defect through degree six. This gives an explicit mixed-precision map.

Work first on the full lifted formal chart \(\mathscr B=R[[a,b,s]]\), with its actual integral projective maps and Hodge units. For a generic scalar germ \(F\), put
\[
\delta_\gamma F
=F(a_\gamma,b_\gamma,s_\gamma)-M_\gamma^{12n}F(a,b,s),
\]
\[
\boxed{
\operatorname{Def}_{\rm sel}(F)
=\left(
(\delta_{g_r}F\bmod s^5)_r,\ \delta_\iota F\bmod s^7
\right).
}
\tag{13a}
\]
Here the \(g_r\) are the noncentral generators and \(\iota\) is the actual central involution. The formula uses the full moved parameters; the unchanged characteristic-two CM ideal is not imposed on the mixed-characteristic source.

For every possibly fractional coefficient germ \(H(a,b)\), the actual top row satisfies
\[
\boxed{\operatorname{Def}_{\rm sel}(s^6H)=0.}
\tag{13b}
\]
The noncentral truncations cannot see normal degree six. On the central boundary,
\[
a_\iota=a+O(s),\quad b_\iota=b+O(s),\quad
s_\iota=-s+O(s^2),\quad M_\iota^{12n}=1+O(s).
\]
Consequently its coefficient in degree six is
\((-1)^6H-H=0\), exactly over the generic field and before reduction. Thus (13a) factors through the actual evaluated two-term quotient
\[
\boxed{
\left(\mathscr B_K/(s^7)\right)\ \big/\
\left(s^6\mathscr B_K/(s^7)\right)
\longrightarrow
\prod_r\mathscr B_K/(s^5)\ \oplus\ \mathscr B_K/(s^7),
}
\tag{13c}
\]
where \(\mathscr B_K\) denotes the retained meromorphic generic germs. The same construction preserves the original integral lattices and therefore their relative coefficient classes. It is an evaluated defect quotient, not a VOA-state quotient or a replacement for the physical pairing.

There is a specified original source for the potentially fractional row removed by this quotient. The companion [complete sixth-node calculation](binary-sixth-node-cap.md) gives
\[
\Theta_6=\Theta_6^{\rm vac}
+\mathcal D_2^\vee u_2+\mathcal D_4^\vee u_4+u_6,
\]
\[
B(u_2,p_2)=\mathscr D^2F_{p_2}(E_0),\quad
B(u_4,p_4)=\mathscr DF_{p_4}(E_0),\quad
B(u_6,p_6)=F_{p_6}(E_0).
\tag{13d}
\]
Its displayed operators and matrices use the original Gram form. The raw contribution is the actual contraction of \(\epsilon^6\Omega_6\), with left representative \(\Theta_6\). After the leading coordinate and Hodge comparison, it is a degree-zero top row \(s^6H\). Equation (13b) removes that row from this selected detector without asserting that any individual physical primary contraction is integral.

This quotient does not discard lower-normal contacts. In particular, a lower primary trace can vanish at \(c_4=0\) while its derivative under the moving \(a\)-parameter is nonzero. Such terms occur from lower sewing grades and still contribute below normal degree six. The actual drift of the CM order, coefficient derivatives, opposite mark, and Hodge multiplier remain in (13a). Nor does the quotient remove the separate degree-one group-cochain return \(r s^6\Delta^3\widehat H_3\): that is an already formed noncentral current endpoint, not the defect of a degree-zero scalar addition \(s^6H\).

## The cubic physical correction feeding the central sixth jet

The new [integral higher projective calculation](binary-higher-projective-jet.md#a-bounded-cubic-scalar-consequence) determines an actual lower-normal row needed by the central part of (13a). At source \(a=0\), set
\[
\alpha_2=[s^2]a_\iota,\qquad
\beta_3=[s^3]b_\iota,\qquad
\mu_3=[s^3]M_\iota^{12n}.
\]
The complete characteristic-zero relation is
\[
2F_3(0,b)
=\beta_3\,\partial_bF_0(0,b)
-\alpha_2\,\partial_aF_1(0,b)
-\mu_3F_0(0,b).
\tag{13e}
\]
There is no suppressed \(F_2\) term: the relevant first central moved-modulus terms and the quadratic term of \(s_\iota\) vanish at this source chart. The moving-\(a\) and Hodge terms in (13e) are retained.

The achieved finite geometric precision gives
\[
\beta_3\equiv4b+6b^4,\qquad
\alpha_2\equiv\mu_3\equiv0
\pmod{8,b^7}.
\tag{13f}
\]
These coefficients have integral halves in the retained range. With the actual first-normal primal row \(\mathcal W_1\) from [the preceding cap calculation](binary-physical-cap.md#an-actual-integral-first-normal-source), define the bounded primal source
\[
\boxed{
\mathcal N_3
=\frac{\beta_3}{2}(\mathbf1\otimes\nabla_b\mathbf1)
-\frac{\alpha_2}{2}\left.\nabla_a\mathcal W_1\right|_{a=0}
-\frac{\mu_3}{2}\mathbf1\otimes\mathbf1.
}
\tag{13g}
\]
Its original evaluator is the actual \(F_3(0,b)\) at this precision. The derivative includes the state connection as well as the coefficient derivative. In this particular row \(\mathcal W_1|_{a=0}=0\), so the retained derivative is explicitly
\[
\left.\nabla_a\mathcal W_1\right|_0
=\frac{b^2}{\Delta_b}\mathbf1\otimes\omega
-36nb\left(-\frac1{27}+\frac1{\Delta_b}\right)
\mathbf1\otimes\mathbf1.
\tag{13h}
\]
Both scalar Ward endpoints remain before reduction. Equations (13f)–(13h) imply the source congruence
\[
\mathcal N_3
\equiv\mathbf1\otimes(2b+3b^4)\nabla_b\mathbf1
\pmod{4,b^7}.
\tag{13i}
\]

This row has an explicit comparison to the original raw cubic cap. The latter is represented, modulo its literal outgoing-translation boundary, by
\[
\mathbf1\otimes\mathcal Q_3,\qquad
\mathcal Q_3=b\omega+12n\mathbf1.
\]
The outgoing current was
\(\mathsf J_{\eta^{-1}}(\omega/2)=T\omega/2-b\omega-12n\mathbf1\);
thus its dual half and vacuum endpoint are retained. Since the original leading node parameter is \(\epsilon=-s\), the raw contribution to \(F_3\) is \(-\mathcal Q_3\). The actual Ward identity gives the state equality
\[
\mathcal Q_3
=-\frac{b\Delta_b}{9}\nabla_b\mathbf1
+\frac{4n}{3}(b^3+9)\mathbf1.
\tag{13j}
\]
Combining (13i) and (13j) identifies the complete retained correction:
\[
\boxed{
\mathcal N_3+\mathbf1\otimes\mathcal Q_3
\equiv
\mathbf1\otimes(b+2b^4)\nabla_b\mathbf1
\pmod{4,b^7}.
}
\tag{13k}
\]
This is a bounded primal current comparison, not merely equality of two parity observations. Its evaluated \(b^3,b^6\) coefficients are respectively
\(3na_n^2\) and \(n(n+1)a_n^2\) modulo four. The scalar normal row itself has coefficients \(2na_n^2\) and \(na_n^2\), as the geometric central relation requires.

The higher geometric Hodge contacts are also nonzero:
\[
[b^4s^4]M^{12n}=2n,\qquad
[b^3s^6]M^{12n}=4n\pmod8.
\]
They belong to the still-needed quartic/opposite-mark comparison. Neither (13k) nor the top-row kernel (13b) discards them.

## The opposite mark and its retained frame endpoint

The complementary [opposite-frame construction](binary-opposite-frame-comparison.md) now applies the actual left coordinate operator to the marked source (3). Original Gram adjunction gives the exact identity
\[
\boxed{
(\ell_{d,v}\otimes1)(U(f)\otimes1)\Omega(\epsilon)
=\epsilon^d\,
\epsilon^{L_0}U(f)^\dagger\epsilon^{-L_0}v.
}
\tag{13l}
\]
For the actual residual first-node germ \(f_r(t)=t+r^2t^2+0t^3+\cdots\), its bounded target is
\[
\epsilon^4q_b+r^2\epsilon^5Tq_b
+r\epsilon^6(L_{-2}q_b+T^{[2]}q_b)
\pmod{\epsilon^7}.
\tag{13m}
\]
Thus the original \(\Omega_5,\Omega_6\) participate in the selected marked row even though \(q_b\) has state weights at most four. These are actual original-dual columns. They are not the arbitrary unmarked scalar top row removed in (13b).

The already-contracted highest-normal endpoint has a different, explicitly known transport. The original new-to-old node/Hodge factor is \(K_j=T^jM^{-12n}\). At the lifted CM boundary,
\[
K_6=-3^{2n+1},\qquad y_b=4\widehat H_3(b)\in S,
\]
\[
\boxed{
K_6\widehat H_3
=\widehat H_3+\frac{-3^{2n+1}-1}{4}\,y_b.
}
\tag{13n}
\]
The last coefficient is a dyadic unit. After the original left vacuum is contracted, the corresponding exact correction is
\[
K_6f_{a_r}\widehat H_3
=-3f_0\widehat H_3=f_0\widehat H_3-f_0y_b.
\tag{13o}
\]
These are transition identities on the specified lifted branch, not replacement of the CM order by its branch product.

The primal correction has an actual opposite-leg transfer in the original coefficient cone:
\[
d(\mathbf1_S\otimes y_{b,S})
=\mathbf1_L\otimes y_{b,S}-\mathbf1_S\otimes y_{b,L}.
\tag{13p}
\]
Both degree-one outputs have the same regular physical target \(y_b\). The transfer preserves that endpoint; it does not make it zero.

There is also a forced quartic frame contribution at normal order six. Write
\[
TM^{-3n}=u^{3n+1}(1+\alpha s+\beta s^2+\cdots),
\qquad \alpha=\frac{(5-12n)b}{3\theta}.
\]
For the actual second unit coefficient \(\beta\),
\[
(6\alpha^2+4\beta)q_b
=\alpha^2\mathcal C_4+(\alpha^2+\beta)(4q_b),
\qquad \alpha^2\equiv b^2\pmod2.
\tag{13q}
\]
The first term is a retained half-column frame contribution; the second is a named primal endpoint. Neither is the parameter return (14). Equation (13q) does not require guessing \(\beta\), but does not authorize dropping its primal image.

For the exact opposite positive germ, the completed five-jet state formula has
\[
U(f)q_b-a_1^4q_{b'}
=A_\gamma Te+B_\gamma e+C_\gamma\mathbf1.
\]
The [full-curve current](binary-complete-divided-return.md#a-global-vertical-current-with-both-node-endpoints)
\[
V=x^{-1}\left((2y+h)\partial_x+(3x^2-h'y)\partial_y\right)
\]
fills the weighted translated-stress term and retains the right residual
\[
\boxed{
s^4\left((B_\gamma+2bA_\gamma)e
+(C_\gamma+2nA_\gamma)\mathbf1\right)
+2abn\,s^5A_\gamma\mathbf1.
}
\tag{13r}
\]
Its opposite-node and two auxiliary stress endpoints remain in the same current row. In particular the full smoothing current has right translation coefficient \(s\), not a unit, so dividing away that factor is not allowed. Before contraction it also acts on the original left mark.

Equations (13l)–(13r) are achieved source maps. The raw marked-frame path (13m), the already-contracted path (13n), and the parameter path (14) are kept distinct until the actual geometric conjugation identifies their complete difference.

## The normalized finite opposite germ

The newly completed [physical opposite transport](binary-higher-normal-overlap.md#the-achieved-finite-transport), with its [geometric normalization](binary-higher-normal-overlap.md#the-actual-right-elliptic-normalization) and [finite extraction](binary-opposite-normal-jet.json), resolves the specific finite positive-germ input left open above. Its scope is the source chart \(a=0\), with the full moved target retained, modulo eight through normal order two, point degree five, and \(b\)-degree four. After the actual integral right-Weierstrass normalization, moving-point translation, and normalized Ward parameter face, it gives
\[
\boxed{f_{\rm res}(q)=q}
\]
at that precision. For the \(r=1\) branch, the separate displacement data are
\[
\boxed{
\bar b'-b=(3-b^3)s^2\equiv-\Delta_b s^2\pmod8,
\qquad
\tau=-\theta s-bs^2\pmod8.
}
\tag{13s}
\]
The right-normalization Hodge power is one at this precision. This does not remove the scalar phase of the Ward connection or the global genus-two multiplier \(M^{12n}\).

The [old-from-new direction](binary-higher-normal-overlap.md#the-translation-and-ward-face) is
\[
q_{\rm old}=\mathsf T_\tau\bigl(q-(\bar b'-b)H_b(q)\bigr).
\]
The actual integral order-three conjugations retain both quaternion characters:
\[
\bar b_r'-b=r(3-b^3)s^2,\qquad
\tau_r=-\theta r^2s-rbs^2.
\]
The \(r\)-parameter and \(r^2\)-translation faces are not merged.

The finite source implication is precise. Since the bounded positive-coordinate representation preserves \(L\),
\[
(U(f_{\rm res})-1)q_b\in8L\subset2S
\tag{13t}
\]
in the stated retained range. Thus there is no remaining independent fractional five-jet positive-frame return at this precision. The raw \(A_\gamma,B_\gamma,C_\gamma\) faces must first be composed with the normalization and translation faces; they are not individually discarded.

The effective parameter contribution is still the actual column
\[
-r s^6\Delta_b\,\nabla_bq_b
\tag{13u}
\]
at the corresponding precision, before reducing its coefficient cone. Its full expression retains the \(H_1,H_2\) terms in \(\nabla_bq_b\), the Ward scalar, and the half-Hasse term. The moving-point translation in (13s), the weighted marked adjunction (13l), the global node/Hodge factors (13n)–(13q), the left vacuum and \(\mathcal W_1,\mathcal N_3\) sources, and the opposite and auxiliary current endpoints must still be combined. The completed germ computation does not identify those whole transport paths or annihilate the regular target-degree-one return.

## The comparison still required

The achieved map specifies the exact opposite mark on which the geometric transport must act. The already constructed parameter face
\[
(\mathcal T_r-1)(s^4q_b)
=r s^6\Delta^3\widehat H_3
\pmod{(2L,s^7)}
\tag{14}
\]
therefore has the original physical realization (7)–(12). It remains a regular target-degree-one endpoint; neither the coefficient-cone filling nor the marked cap identity sets it to zero.

For the actual binary family, \(\epsilon\) and its two mark coordinates must be compared with the original \(s\), the moving \(a,b\), and the Hodge frame. The exact node germ is \(u_{\rm old}=u\chi\), \(v_{\rm old}=v/(T\chi)\), with \(T=s'/s\); its two relative positive-coordinate maps are opposite conjugates. Thus the next comparison is the full geometric conjugation of the concrete marks (6) and (11), including coefficient pullback and the original vacuum projection. It cannot be replaced by a family derivative acting only on \(b\).

The unmarked scalar node coefficient
\[
C_6(a,b)=(\sigma_a\otimes\sigma_b)\Omega_6
\tag{15}
\]
is a different source. Its left weight-six covector contains the actual primary observations in (13d). The companion calculation [binary-sixth-node-cap.md](binary-sixth-node-cap.md) computes those components with their original Gram matrices. Its unmarked degree-zero top contribution is in the selected detector kernel (13b), so the selected comparison does not require integrality of the entire \(C_6\). Lower-grade moving-parameter and frame contributions remain, including the explicit cubic correction (13k). An equality between (15) and the marked endpoint (13) is not assumed.

The formerly missing finite opposite positive germ is now supplied by (13s)–(13t). The remaining normal-four/six comparison is to combine its actual translation and parameter faces with the weighted marked-coevaluation, global Hodge/node factors, moving left source, and full-current opposite/auxiliary endpoints in the original coefficient cone. The right normalization's trivial Hodge power does not trivialize these other factors. The explicit cubic correction (13k) supplies the lower scalar row, and the quotient (13b) removes the need to prove integral regularity of the entire unmarked \(C_6\). The regular target-degree-one half-Hasse return still requires that compatible full-current relation and a selected scalar evaluator whose regularity is proved. The mixed-characteristic CM conductor, the nonflat node, and higher Tor remain part of this comparison. No whole-transport identity, selected vanishing, full genus-two integrality, or blanket mixed-cap regularity has been inferred from the completed finite germ.
