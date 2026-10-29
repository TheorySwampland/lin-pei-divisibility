# The original binary node cap at weight six

Fourteenth-batch construction, 2026-10-28. The weight-six left covector on the binary CM curve has a complete finite decomposition. Its vacuum Virasoro row and marked-coordinate correction are explicit. Three actual primary observations remain: the second modular derivative of a weight-two primary trace, the first modular derivative of a weight-four primary trace, and the value of a genuine weight-six primary trace. The original physical Gram pairing is retained in every row. In particular, the full node coefficient is not determined by the vacuum character or by the family half-Hasse column alone.

The [entry](../ENTRY.md) and the Markdown style instruction were reread in full. The [binary cap through weight four](binary-elliptic-cap-jet.md) is an accepted input. The present calculation is new and bounded to node weight six; it does not reconstruct the quaternionic geometry, moving CM mark, or opposite-node transport. New derivations await independent review.

## Original frame and normalization

Use the original invariant form \(B\), central charge \(c=24n\), seed \(S\), and physical coevaluation. The left component is

\[
E_0:\quad y^2+y=x^3,\qquad
q=-x/y,\qquad \eta=\frac{dx}{2y+1}.
\tag{1}
\]

Write

\[
f=\Delta^n Z_V
=\sum_{i=0}^n a_i c_4^{3(n-i)}\Delta^i,
\qquad f_L=f(E_0)=(-27)^n a_n.
\tag{2}
\]

Thus \(c_4(E_0)=0\), \(c_6(E_0)=-216\), and \(\Delta(E_0)=-27\), in the original differential frame. No unit is removed from \(f_L\).

Let \(\sigma_q\) be the actual left one-point functional in (1), and let \(\sigma_{\rm Ab}\) denote its auxiliary expression in the normalized formal Abel coordinate over the fraction field. Neither the original lattice nor the marked coordinate is replaced by that auxiliary coordinate.

## Complete marked-coordinate correction

The accepted exact differential is

\[
\eta=(1-4q^3)^{-1/2}dq
=(1+2q^3+6q^6+O(q^9))dq.
\]

Hence the formal Abel parameter and its positive-mode coordinate operator through state weight six are

\[
x_{\rm Ab}=q+\frac12q^4+\frac67q^7+O(q^{10}),
\]

\[
\boxed{
U=\exp\left(\frac12L_3+\frac5{14}L_6+\cdots\right)
=1+\frac12L_3+\frac5{14}L_6+\frac18L_3^2
\quad\text{through weight six}.
}
\tag{3}
\]

Indeed, the coefficient of \(q^7\) in the exponential of the coordinate vector field is \(v_6+2v_3^2\), so \(v_3=1/2\) and \(v_6=6/7-1/2=5/14\). The half and eighth are retained; this is not an integral Abel-coordinate change.

The entire weight-three Abel-frame covector is zero by the elliptic involution. Thus for every original state \(v\in V_6\),

\[
\boxed{
\sigma_q(v)=\sigma_{\rm Ab}(v)
+f_L\left(\frac5{14}L_6+\frac18L_3^2\right)v.
}
\tag{4}
\]

The last expression means its vacuum scalar. In physical-state language the universal coordinate vector is exactly

\[
\boxed{
\Theta_6^{\rm coord}
=f_L\left(\frac5{14}L_{-6}
+\frac18L_{-3}^2\right)\mathbf1.
}
\tag{5}
\]

This correction pairs to zero with every Virasoro descendant of a positive-weight primary, since its positive adjoints would have to reach weight zero in that highest-weight module. It changes only the vacuum Virasoro block.

## Actual primary functionals retained

For a true primary \(p\) of weight \(h\), let \(F_p\) be its actual one-point modular form, normalized by the same \(\Delta^n\) and Hodge frame as (2). Let \(\mathscr D\) be the geometric Serre derivative,

\[
\mathscr D c_4=c_6/3,\qquad
\mathscr D c_6=c_4^2/2,\qquad
\mathscr D\Delta=0.
\]

The three required observations are

\[
\boxed{
\begin{aligned}
J_2(p)&=(\mathscr D^2F_p)(E_0),&&p\in\mathcal P_2,\\
J_4(p)&=(\mathscr D F_p)(E_0),&&p\in\mathcal P_4,\\
A_6(p)&=F_p(E_0),&&p\in\mathcal P_6.
\end{aligned}}
\tag{6}
\]

These are actual state functionals, not arbitrary elements of spaces of modular forms. Their coefficients and their physical representing vectors remain determined by the original VOA and its original invariant form.

For an explicit coefficient description of those same functionals, weight congruences give

\[
F_p=c_4^2c_6G_p\quad(h=2),\qquad
F_p=c_4G_p\quad(h=4),\qquad
F_p=c_6G_p\quad(h=6).
\tag{7}
\]

Here \(G_p\) is the quotient of the actual trace form. Its weights are respectively \(12n-12,12n,12n\). If \(\kappa_h(p)\) is its actual surviving coefficient of \(\Delta^{n-1}\), \(\Delta^n\), or \(\Delta^n\), then

\[
\boxed{
\begin{aligned}
J_2(p)&=-2239488\,(-27)^{n-1}\kappa_2(p),\\
J_4(p)&=-72\,(-27)^n\kappa_4(p),\\
A_6(p)&=-216\,(-27)^n\kappa_6(p).
\end{aligned}}
\tag{8}
\]

The first coefficient is \((2/9)(-216)^3\). Formula (8) identifies precisely which coefficient of each actual trace is observed; it does not assert that these coefficient maps are surjective or zero. For an actual integral primary, its corresponding \(\kappa_h\) is integral in the retained scalar modular lattice. An arbitrary physical primary dual is not thereby primal.

## Finite descendant reduction

Use the characteristic-zero Virasoro decomposition only to express the original functional. The relevant even-primary descendant bases are

\[
\begin{aligned}
\mathcal D_4&=(L_{-2},T^2),\\
\mathcal D_2&=(L_{-4},L_{-3}T,L_{-2}^2,L_{-2}T^2,T^4),
\qquad T=L_{-1}.
\end{aligned}
\tag{9}
\]

The complete Abel-frame Ward recursion and translation relation give

\[
\boxed{
\begin{array}{c|ccccc}
\text{primary weight}&\multicolumn{5}{c}{\text{values on the ordered basis in (9)}}\\ \hline
4&J_4&0&&&\\
2&0&0&J_2&0&0.
\end{array}}
\tag{10}
\]

For the weight-two row, the \(L_{-2}^2\) Ward correction is proportional to \(c_4F_p\), and vanishes at \(E_0\). The \(L_{-4}\) row is proportional to \(c_4F_p\) as well. The remaining entries reduce to these or to total translations. The weight-four row is the first stress Ward derivative, with its positive-mode terms zero by primariness. Equation (5) adds no correction to either row.

Every current one-point form and every odd-primary one-point form is identically zero. Applying the full negative Virasoro recursion preserves that zero. Thus the current, primary-three, and primary-five descendant modules contribute zero at node weight six. A genuine primary-six insertion contributes exactly \(A_6\), with no positive-mode coordinate correction.

In particular, the lower-primary rows in (10) cannot be dropped merely because \(F_p(E_0)=0\). Their actual transverse modular derivatives can be nonzero.

## The complete vacuum Virasoro row

Set

\[
v_1=L_{-6}\mathbf1,\quad
v_2=L_{-4}L_{-2}\mathbf1,\quad
v_3=L_{-3}^2\mathbf1,\quad
v_4=L_{-2}^3\mathbf1,
\]

\[
J_0=(\mathscr D^3 f)(E_0)
=-2239488\,(-27)^{n-1}a_{n-1},
\tag{11}
\]

with \(a_{n-1}=0\) when absent. Write \(\mathcal E_6=c_6/30240\), so \(\mathcal E_6(E_0)=-1/140\). The actual Abel-frame values on this basis are

\[
\sigma_{\rm Ab}(v_1,v_2,v_3,v_4)
=\left(0,-\frac{6n}{7}f_L,\frac{12n}{7}f_L,
J_0-\frac{12n}{7}f_L\right).
\tag{12}
\]

The last entry retains the full recursion: \(\sigma_{\rm Ab}(L_{-2}^3\mathbf1)
=\mathscr D^3f+240n\mathcal E_6f\) at CM. The terms \(168n\mathcal E_6f\) from differentiating the previous \(12n\mathcal E_4f\) contact and \(72n\mathcal E_6f\) from the positive \(L_4\) mode both remain.

The positive-mode columns for the coordinate correction (4) are

\[
\begin{array}{c|rrrr}
&v_1&v_2&v_3&v_4\\ \hline
L_6&420n&120n&432n&576n\\
L_3^2&432n&336n&864n+4608n^2&720n.
\end{array}
\tag{13}
\]

Combining (12) and (13) gives the actual original-coordinate row

\[
\boxed{
\begin{aligned}
\sigma_q(v_1)&=204n f_L,\\
\sigma_q(v_2)&=84n f_L,\\
\sigma_q(v_3)&=(576n^2+264n)f_L,\\
\sigma_q(v_4)&=294n f_L+J_0.
\end{aligned}}
\tag{14}
\]

All numbers in (14) are in the original marked and Hodge frames. The scalar denominators in the auxiliary Abel recursion have canceled in this vacuum row; no physical Gram denominator has yet been canceled by that fact.

## Explicit original physical dual

All decompositions in this section are over \(K\). They express the original physical coevaluation; none is asserted to split the seed integrally. Let \(u_2,u_4,u_6\) be the physical representatives in the true primary spaces for the three actual functionals (6):

\[
\boxed{
B(u_2,p)=J_2(p),\qquad
B(u_4,p)=J_4(p),\qquad
B(u_6,p)=A_6(p).
}
\tag{15}
\]

The original primary Gram inverses are part of these definitions. Their vectors are not assumed primal, nor is their contraction with a right physical insertion automatically integral.

For the two basis vectors above a weight-four primary, the actual relative Shapovalov matrix is

\[
M_4=
\begin{pmatrix}16+c/2&24\\24&144\end{pmatrix}.
\]

The dual of the nonzero row in (10) is the explicit operator

\[
\boxed{
\mathcal D_4^\vee
=\frac{2L_{-2}-T^2/3}{c+24}.
}
\tag{16}
\]

Thus \(B(\mathcal D_4^\vee u_4,L_{-2}p)=J_4(p)\) and
\(B(\mathcal D_4^\vee u_4,T^2p)=0\).

On the ordered five-vector basis \(\mathcal D_2\) in (9), the original relative matrix is

\[
M_2=
\begin{pmatrix}
5c+16&28&3(c+16)&72&240\\
28&8(c+9)&60&200&864\\
3(c+16)&60&(c+16)(c+24)/2&12(c+24)&1152\\
72&200&12(c+24)&4(5c+196)&3840\\
240&864&1152&3840&20160
\end{pmatrix}.
\tag{17}
\]

Put \(d_2=(c+15)(5c+44)(35c-34)\). The dual of its third row is

\[
\boxed{
\begin{aligned}
\mathcal D_2^\vee=\frac1{d_2}\bigg(&
-6(35c+153)L_{-4}+930L_{-3}T
+10(35c+29)L_{-2}^2\\
&-42(5c+13)L_{-2}T^2
+\frac92(5c+13)T^4\bigg).
\end{aligned}}
\tag{18}
\]

It obeys \(B(\mathcal D_2^\vee u_2,D_jp)=\delta_{j3}J_2(p)\) for the actual ordered operators \(D_j\) in (9). Equations (16) and (18) were obtained from the literal Virasoro commutator, by solving the indicated finite Gram rows. They retain their scalar denominators. If expressed using state Hasse translations, \(T^r=r!T^{[r]}\) is applied with that exact factor; no division of the original seed is inferred from the displayed rational operators.

For the vacuum block, its original Gram matrix on \((v_1,v_2,v_3,v_4)\) is

\[
\boxed{
G_0=
\begin{pmatrix}
35c/2&5c&18c&24c\\
5c&c(5c+16)/2&14c&3c(3c+16)/2\\
18c&14c&4c(2c+9)&30c\\
24c&3c(3c+16)/2&30c&3c(c+8)(c+16)/4
\end{pmatrix}.
}
\tag{19}
\]

Define its exact physical vector by

\[
\boxed{
\Theta_6^{\rm vac}
=(v_1,v_2,v_3,v_4)\,G_0^{-1}
\begin{pmatrix}
(17c/2)f_L\\
(7c/2)f_L\\
(c^2+11c)f_L\\
(49c/4)f_L+J_0
\end{pmatrix}.
}
\tag{20}
\]

This specifies every universal vacuum coefficient by a displayed four-by-four matrix and a displayed actual trace column. It is equivalent to adding the coordinate vector (5) to the dual of the flat row (12).

The matrices used here are nondegenerate for \(c=24n\), \(n\ge1\). For example,

\[
\det G_0=\frac34c^4(2c-1)(5c+22)^2(7c+68),
\]

\[
\det M_2=9216c(c+15)(5c+44)^2(35c-34),
\qquad \det M_4=72(c+24).
\]

The analogous relative determinants for current, primary-three, and primary-five descendants at the required levels are respectively
\(14929920000c(c-1)^2(c+2)^4(c+7)\),
\(1728(c+2)(7c+114)\), and \(10\), also nonzero. Inductively, their actual highest-weight subspaces and descendant spaces therefore give the needed orthogonal characteristic-zero decomposition through weight six. This finite argument does not require unitarity or an integral Virasoro decomposition.

The complete physical representing vector is now

\[
\boxed{
\Theta_6=
\Theta_6^{\rm vac}
+\mathcal D_2^\vee u_2
+\mathcal D_4^\vee u_4
+u_6.
}
\tag{21}
\]

There are no suppressed current or odd-primary terms. Equations (6), (15)–(21) are a sharp functional decomposition: each surviving datum is a specified actual trace observation and each propagation to weight six is a specified actual mode operator with its original pairing.

## Original node coefficient

Let \(\sigma_b\) be the actual right one-point map on
\(E_b:y^2+bxy+y=x^3\) in the same original good marked and Hodge frames as in the accepted binary calculation. If \(\Gamma_6\) is the full original seed Gram matrix, then its raw physical node coefficient is

\[
C_6^{\rm node}(b)
=\sigma_0^{\mathsf t}\Gamma_6^{-1}\sigma_b
=\sigma_b(\Theta_6).
\]

Substituting (21) gives the explicit complete answer

\[
\boxed{
C_6^{\rm node}(b)
=\sigma_b(\Theta_6^{\rm vac})
+\sigma_b(\mathcal D_2^\vee u_2)
+\sigma_b(\mathcal D_4^\vee u_4)
+\sigma_b(u_6).
}
\tag{22}
\]

Every term uses the original physical dual. In particular, the genuine primary-six remainder is exactly \(\sigma_b(u_6)\), where \(u_6\) represents \(p\mapsto F_p(E_0)\) through the original primary-six pairing. The lower-primary remainders are also genuine actual data; their first or second transverse derivative is specified in (6). No assertion that these rows are zero or integral follows from the scalar factors in (8).

The full vector \(\Theta_6\) is the physical representative of the original integral primal covector and therefore belongs to \(S_6^\#\). Its separate characteristic-zero projections need not lie in the corresponding projections of that lattice. Their possible conductors, and the original coefficient-resolution or node Tor terms, are not removed by writing (21). No componentwise reduction or quotient-dual replacement is performed.

Formula (22) is a raw node contraction in the stated component coordinates. It is not the coefficient of a scalar genus-two section without the actual plumbing, Hodge, opposite-mark, and moved-CM comparison. Those source comparisons remain with the parent branch.

## Comparison with the supplied family half-Hasse column

The accepted bounded family construction supplies the original insertion

\[
\left.\widehat H_3\right|_{b=0}
=\frac{L_{-2}^3\mathbf1}{324}
-\frac2{81}T\omega-\frac n3\mathbf1,
\qquad \widehat H_3=\frac{\nabla_b^3\mathbf1}{12}\in L_e.
\tag{23}
\]

Its coefficient and lower endpoints are unchanged. Applying the new vacuum row (14), together with the accepted original value \(\sigma_q(T\omega)=24nf_L\), gives

\[
\boxed{
\sigma_q(\widehat H_3|_0)
=\frac{J_0}{324}-\frac{n f_L}{54}
=\frac{(-27)^{n-1}}2
\left(n a_n-13824a_{n-1}\right).
}
\tag{24}
\]

This displays exactly how the node-weight-six vacuum state occurs in the supplied family coefficient. The coefficient \(324=4\cdot81\) retains its dyadic factor four; the \(T\omega\) and vacuum terms in (23) are needed for (24). For instance,

\[
\sigma_q(L_{-2}^3\mathbf1)\equiv2n f_L\pmod{4R},
\tag{25}
\]

whereas on \(n\equiv2\pmod4\) the divided and compensated value in (24) is integral and reduces to \((n/2)a_n\) modulo two. Reduction before the actual division and lower endpoints would lose this distinction.

The state \(L_{-2}^3\mathbf1\) belongs wholly to the vacuum Virasoro block, so its evaluation does not test any of \(J_2,J_4,A_6\). The family insertion (23) is inhomogeneous in node state weight and is evaluated on one original component. The node coefficient (22), by contrast, contracts the complete grade-six coevaluation between two physical maps. Equality of the top state label therefore does not identify the two sources or determine the missing primary rows.

No new current endpoint or cone filling for \(\widehat H_3\) is claimed here. Its original bounded module, conductor, coefficient resolution, and higher Tor remain the parent branch's inputs. The result is the complete physical weight-six covector and its actual raw cap, with the precisely delimited family comparison (23)–(25).
