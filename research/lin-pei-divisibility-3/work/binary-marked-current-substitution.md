# The binary marked current substitution

Fifteenth-batch author derivation, 2026-10-28; awaiting independent review. The [entry](../ENTRY.md) was reread in full. The completed [divided return](binary-complete-divided-return.md), [physical opposite germ](binary-higher-normal-overlap.md), and [opposite marked-frame map](binary-opposite-frame-comparison.md) are inputs and are not re-audited. This note computes the original state/current substitution. The companion two-input coefficient-cone assembly retains both physical legs.

The actual point translation is an elliptic group translation. Its state generator is the original invariant-vector stress current, not bare translation by \(L_{-1}\). Consequently its second coefficient also retains the positive Virasoro modes and original scalar return. The full current has its opposite-node and auxiliary marked endpoints; no power of the smoothing parameter is cancelled.

## The retained coefficient domain

Work at two in the original \(S\subset L=L_e=S+12^{-1}I_\omega\), with \(e=\omega/12\), \(C=[S\to L]\), and the original two-input target \([L\xrightarrow{12}L]\). The geometric input is on the source chart \(a=0\), keeping the complete moved target, modulo eight through normal order two, point order five, and \(b\)-degree four. Multiplication by \(s^4\) gives the selected normal orders through six. Errors in \(8L\subset2S\) are even primal rows, with their coefficient and regular target endpoints retained.

Write \(\Delta=b^3-27\), \(\theta^2=-3\), and \(r^3=1\). The accepted old-from-new physical decomposition is
\[
q_{\mathrm{old}}=\mathsf T_{\tau_r}\bigl(q-\delta\bar b_r H_b(q)\bigr),
\qquad
\tau_r=-\theta r^2s-rbs^2,
\qquad
\delta\bar b_r=-r\Delta s^2\pmod8.
\]
The normalized positive residual germ is the identity at the stated precision. The Ward scalar \(h_b=12nb^2/\Delta\) and the global factors \(K_j=T^jM^{-12n}\) remain.

## The actual elliptic translation operator

Let \(w_b(q)(1-bq-w_b(q))=q^3\), and set
\[
D_b(q)=1-bq-2w_b(q),\qquad
\mathscr D_b=\operatorname{Res}_qD_b(q)Y(\omega,q)\,dq.
\]
For the bounded input of weight at most four,
\[
\mathscr D_b=L_{-1}-bL_0-2L_2-2bL_3-2b^2L_4,
\]
with the higher modes reinstated after the first action whenever its weight rises. The actual elliptic group law gives
\[
\mathsf T_\tau(q)=q+\tau D_b(q)-\tau^2(3q^2+bw_b(q))+O(\tau^3).
\]
Its state/current action on the retained bounded input therefore has coefficients
\[
\mathsf U_\tau=1+\tau\mathscr D_b+\tau^2\mathscr H_b+O(\tau^3),
\qquad
\mathscr H_b=\frac{\mathscr D_b^2+b\mathscr D_b}{2}.
\]
The fraction denotes the second coefficient of this actual integral geometric translation on the bounded selected input; it does not introduce a divided ordinary connection on arbitrary modules. Substitution of the actual point parameter gives
\[
\mathsf U_{\tau_r}=1-\theta r^2s\mathscr D_b-rs^2\bigl(b\mathscr D_b+3\mathscr H_b\bigr)+O(s^3).
\]

## The complete translated state

Retain the original expression
\[
q_b=81d_2+243T^{[2]}e-405bTe+F(b)e+G(b)\mathbf1,
\]
\[
F=b^2\left(351-648n-\frac{54}{\Delta}\right),\qquad
G=-243nb+(36n^2-3n)b^4+\frac{6nb^4}{\Delta}.
\]
The new first translation row is
\[
\boxed{
\begin{aligned}
P_b:=\mathscr D_bq_b={}&Tq_b-324b d_2-972bT^{[2]}e+1215b^2Te\\
&-\bigl(2bF+3888(3n+1)\bigr)e
+\bigl(324nb^2-2nF\bigr)\mathbf1.
\end{aligned}}
\tag{1}
\]
The genuine second translation coefficient is
\[
\boxed{
\begin{aligned}
H_b^{\mathrm{tr}}:=\mathscr H_bq_b={}&T^{[2]}q_b-324bTd_2-2916bT^{[3]}e
+486b^2d_2+3888b^2T^{[2]}e\\
&-\bigl(2bF+1215b^3+11664n+6075\bigr)Te\\
&+\bigl(b^2F+(5832n+6804)b\bigr)e\\
&+\bigl(486nb^3-3nbF+11664n^2-4860n\bigr)\mathbf1.
\end{aligned}}
\tag{2}
\]
Every displayed column belongs to the original \(L\), including its Hasse translations. This proves integrality of this particular second coefficient without installing an arbitrary divided-current action.

For example, the positive modes used in (1) are
\[
L_1q_b=729Te-1620be,\quad
L_2q_b=(5832n+1944)e+nF\mathbf1,
\]
\[
L_3q_b=-1620nb\mathbf1,\qquad L_4q_b=1458n\mathbf1.
\]
In applying \(\mathscr D_b\) a second time, its \(L_5\) term is reinstated. Dropping it would change the vacuum coefficient in (2).

## The complete Ward row

Write \(W_b=\Delta\nabla_bq_b\). The accepted original Ward field gives the exact bounded operator
\[
\boxed{
W_b=\left[\Delta\partial_b-9L_{-2}+15bT-5b^2L_0+9L_1
+3bL_2+3b^2L_3+(3b^3+9)L_4+12nb^2\right]q_b.
}
\tag{3}
\]
The last term is the original scalar phase. In particular its vacuum coefficient is
\[
\boxed{[\mathbf1]W_b=\Delta G'+12nb^2G+3nbF-486nb^3+13122n.}
\tag{4}
\]
The equivalent original family expression remains
\[
W_b=\Delta\left(\Delta\Delta'H_2+3\Delta^2\widehat H_3+bH_1+b^2H_2\right).
\tag{5}
\]
Thus the parameter term \(-rs^6W_b\) retains its actual \(-3rs^6\Delta^3\widehat H_3\) regular endpoint and the other three columns. Reduction gives the accepted half-Hasse coefficient; it does not erase that endpoint.

The resulting right physical substitution, before multiplying the global frame factor, is
\[
\boxed{
q_b\longmapsto q_b-\theta r^2sP_b
-rs^2\bigl(bP_b+3H_b^{\mathrm{tr}}+W_b\bigr)
}
\tag{6}
\]
at the accepted geometric precision. This includes the actual parameter coefficient pullback, not just the positive formal-coordinate action.

For the already-contracted path, the supplied frame input is
\[
K_4/K_{4,0}=1+4\theta r^2bs+r(2+4n)b^2s^2\pmod8,
\quad K_{4,0}\equiv1\pmod8.
\]
Writing \(x_b=4q_b\in S\), multiplication **once** gives the specified weighted return
\[
\boxed{
\theta r^2s^5(bx_b-P_b)
+rs^6\left(b^2\mathcal C_4+nb^2x_b+11bP_b-3H_b^{\mathrm{tr}}-W_b\right).
}
\tag{7}
\]
The \(11bP_b\) coefficient includes the cross term \(4\theta bs\cdot(-\theta sP_b)\). Formula (7) is the already-contracted right path; it is not added a second time to the marked-coevaluation path below.

## The two-leg ordered marked row

The cone-assembly branch supplied the lifted **boundary** left weighted-mark operator
\[
\mathsf A_{L,\partial}
=1+\theta r^2sT-rs^2\bigl(L_{-2}+3T^{[2]}\bigr).
\tag{8}
\]
Use one explicit ordering: apply (8), then the Ward displacement, the actual right translation, and finally \(K_4\). Its return is
\[
s^5\theta r^2R_{1,b}+s^6rR_{2,b},
\tag{9}
\]
where
\[
R_{1,b}=(T-\mathscr D_b+4b)q_b,
\]
\[
\begin{aligned}
R_{2,b}={}&-L_{-2}q_b-3T^{[2]}q_b-bP_b-3H_b^{\mathrm{tr}}
+3\mathscr D_b(Tq_b)-W_b\\
&-12b(T-\mathscr D_b)q_b+(2+4n)b^2q_b.
\end{aligned}
\tag{10}
\]
These are literal substitutions with both boundary legs, not an asserted semilinear group action. The first row is explicitly
\[
\boxed{
\begin{aligned}
R_{1,b}={}&648bd_2+1944bT^{[2]}e-2835b^2Te\\
&+\bigl(6bF+3888(3n+1)\bigr)e
+\bigl(4bG-324nb^2+2nF\bigr)\mathbf1.
\end{aligned}}
\tag{11}
\]
For a transparent complete second row, put
\(A=L_{-2}^2\mathbf1\), \(C=L_{-2}^3\mathbf1\), and \(D=L_{-3}L_{-2}\mathbf1\). Direct simplification gives
\[
\boxed{
\begin{aligned}
R_{2,b}={}&162C-\frac{2079}{2}bD-\frac{2619}{4}bL_{-5}\mathbf1
+\frac{2565}{2}b^2L_{-4}\mathbf1\\
&+\left(\frac{2F}{3}-162(n+5)b^2\right)A\\
&+\left(-\frac{19bF}{12}+\left(270n+\frac{1755}{2}\right)b^3-\frac{8019}{4}\right)T\omega\\
&+\Xi_{2,b}e+C_{2,b}\mathbf1,
\end{aligned}}
\tag{12}
\]
with the exact stress and vacuum remainders
\[
\boxed{\Xi_{2,b}=96G-(8n+13)b^2F-(303264n+71928)b-\Delta F',}
\tag{13}
\]
\[
\boxed{C_{2,b}=(2-8n)b^2G-\Delta G'-40nbF-1296nb^3-34992n^2-51030n.}
\tag{14}
\]
The corresponding first-row values are \(\Xi_{1,b}=6bF+3888(3n+1)\) and \(C_{1,b}=4bG-324nb^2+2nF\). These are coefficients in the complete state rows, not claims that the higher-weight terms vanish.

The nonconstant left **marked** operator is still required to identify (9) with the complete physical two-leg return. If it is written
\(\mathsf A_L=\mathsf A_{L,\partial}+sJ_1+s^2J_2\), its exact missing contribution in this chosen ordering is
\[
\boxed{
s^5J_1q_b+s^6\bigl(J_2q_b+\theta r^2(4b-\mathscr D_b)J_1q_b\bigr).
}
\tag{15}
\]
Here the coefficients are understood after the same physical frame and mark normalization as (8). Constancy of the moved left **vacuum** does not prove \(J_1=J_2=0\) on this marked input. No such inference is made.

## The actual global-current endpoint

Retain the full-curve field from the accepted divided-return note,
\[
V=x^{-1}\bigl((2y+h)\partial_x+(3x^2-h'y)\partial_y\bigr),
\]
whose node coefficients are \(V(v)=s(1-bv-2v^3/R)+s^4R^2/v^3\) and \(V(u)=-u^2\Phi\). On the source \(a=0\), its right bounded action is
\[
\rho_v(V)q_b=sP_b+O(s^4).
\tag{16}
\]
Thus the \(P_b\) part of (7) has the literal current filling
\[
\bigl(-\theta r^2s^4+11rbs^5\bigr)V\otimes q_b.
\tag{17}
\]
The same current produces its opposite-node action and the two auxiliary primal stress insertions \(+\omega_+-\omega_-\), with the full coefficient in (17). Before the marked-coevaluation contraction, the left action on that mark remains; it is not replaced by its later vacuum specialization. An explicit larger vacuum-marked refinement contains these auxiliary sections and their quaternion orbits. Descending from that refinement still requires the actual propagation map.

The formal attempted filling of \(H_b^{\mathrm{tr}}\) by \(V\otimes(P_b+bq_b)/2\) is not justified in the original coefficient domain. Formula (2) proves that \(H_b^{\mathrm{tr}}\in L\); it does not prove \((P_b+bq_b)/2\in L\). No division of a current relation by two or by \(s\) has been used. Any cancellation of this row must be supplied by the complete other leg or an actual integral current-chain operation.

The residual positive formal germ has \(A_\gamma,B_\gamma,C_\gamma\equiv0\pmod8\) after all accepted normalizations and the Ward/translation decomposition. In particular its \(\Xi_\gamma=B_\gamma+2bA_\gamma\) gives an even primal row at this precision. This removes that named positive-coordinate obstruction, while (1)–(17) retain the physical translation, parameter, scalar and mark remainders.

## The retained cone endpoint and remaining implication

The \(\widehat H_3\) endpoint still has \(K_6=-3^{2n+1}\), \(y_b=4\widehat H_3\in S\), and
\[
K_6\widehat H_3=\widehat H_3+\frac{K_6-1}{4}y_b.
\]
This is a transition on the regular sixth-order target, not another generator term to add to (9). Its original degree-two transfer
\[
d(\mathbf1_S\otimes y_{b,S})
=\mathbf1_L\otimes y_{b,S}-\mathbf1_S\otimes y_{b,L}
\]
has the same regular physical endpoint \(y_b\) on both degree-one terms. Neither term is set to zero. The original target differential \(12\), numerator map, both reduced degree copies and coefficient/current Tor remain.

The remaining implication is an actual integral full-current comparison: after inserting the missing marked-left correction (15), the regular image of the complete row (9), with (17), its auxiliary/opposite endpoints and the retained \(\widehat H_3\) transition, must have zero selected trace at the original conductor. The completed positive germ and a scalar left-vacuum identity do not supply that implication. The displayed \(\Xi_{i,b}\), \(C_{i,b}\) and higher-weight terms specify the current state remainder on which it must act; no unscaled selected trace relation is proved here.

## The exact finite calculation

The new bounded Virasoro algebra was evaluated by [binary-marked-current-substitution.py](binary-marked-current-substitution.py), with [coefficient output](binary-marked-current-substitution.json). The executed command was

    uv run --with sympy python research/lin-pei-divisibility-3/work/binary-marked-current-substitution.py

The exact calculation uses central charge \(24n\) and verifies the displayed \(P_b\), \(H_b^{\mathrm{tr}}\) and ordered second row (12). It also records the complete eight-word PBW expansion of \(W_b\). These checks concern the new substitution algebra; they neither repeat the accepted geometric checks nor verify the missing full-current relation.

The fifteenth batch stopped at Owner's quota threshold with this bounded record saved. Its status is author derivation awaiting review. The geometric scope remains modulo eight, source \(a=0\), normal order two before multiplication by \(s^4\), and \(b\)-degree at most four; the symbolic algebra is exact before that projection. No group-coherence identity, scalar genus-two evaluator or arithmetic vanishing is claimed.
