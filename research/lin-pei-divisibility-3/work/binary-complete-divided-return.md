# The binary frame return and its original coefficient cone

Fourteenth-batch author derivation, 2026-10-28; awaiting independent review. The entry and input boundary were reread. The completed binary parameter face, actual \(Q_8\) family, full relative node germ, and first-mark cone filling are inputs and are not rechecked.

The new calculation gives an exact five-jet return formula for the original bounded column \(q_b=\mathcal C_4(b)/2\). Its translated-stress part has an actual global current filling on the opposite elliptic component; the remaining coefficient is a specified original stress-dual column, with its scalar endpoint retained. The boundary Hodge and node factors also change the half-Hasse endpoint by an explicit primal kernel state. Moving that state to the opposite leg is an actual degree-two cone operation, but preserves its regular target endpoint.

No equality between the transported parameter carrier and the invariant full geometric vacuum carrier is assumed. The nonconstant opposite-germ coefficients must still be inserted into the return formula. No scalar genus-two evaluator, perfect pairing, new integral vertex order, or arithmetic vanishing is claimed.

## Original bounded column

Retain
\[
e=\omega/12,\qquad L=L_e=S+\frac1{12}I_\omega,\qquad
C=[S\longrightarrow L],\qquad C^{(2)}=[L\xrightarrow{12}L].
\]
The actual column from [binary-normal-divided-current.md](binary-normal-divided-current.md) is
\[
q_b=81d_2+243T^{[2]}e-405bTe+F(b)e+G(b)\mathbf1,
\]
\[
d_2=\frac{(L_{-2}^2-L_{-4})\mathbf1}{4},\qquad
\Delta=b^3-27,
\]
\[
F(b)=b^2\left(351-648n-\frac{54}{\Delta}\right),\qquad
G(b)=-243nb+(36n^2-3n)b^4+\frac{6nb^4}{\Delta}.
\]
It satisfies \(q_b\in L\), \(4q_b=2\mathcal C_4(b)\in S\). Its original order-four coefficient class and numerator map are retained.

## Exact five-jet frame return

Write \(f(t)=a_1t+a_2t^2+\cdots\), and put
\[
u=a_2/a_1,\quad v=a_3/a_1,\quad w=a_4/a_1,\quad x_5=a_5/a_1,\quad
\beta=v-u^2,
\]
\[
\beta_1=4w-8uv+4u^3,\qquad
P=-5u^4+16u^2v-12uw-5v^2+6x_5,\qquad \kappa=12n.
\]
Use the physical state germ, or its inverse when that is the prescribed pullback convention; no direction is silently changed. The exact original state identity is
\[
\boxed{U(f)q_b-a_1^4q_{b'}=
A_\gamma Te+B_\gamma e+C_\gamma\mathbf1,}
\tag{1}
\]
where
\[
A_\gamma=729a_1^2a_2+405a_1^3(a_1b'-b),
\]
\[
B_\gamma=486\bigl((\kappa+4)a_1a_3-(\kappa+1)a_2^2\bigr)
-1620ba_1a_2+a_1^2F(b)-a_1^4F(b'),
\]
\[
C_\gamma=243nP+2916n^2\beta^2-405nb\beta_1
+nF(b)\beta+G(b)-a_1^4G(b').
\tag{2}
\]
This follows by substituting the complete coordinate laws for \(d_2,e,Te,T^{[2]}e\) into the displayed formula for \(q_b\); the exact divided-center and stress laws are recorded in [divided-restricted-ward-action.md](divided-restricted-ward-action.md#the-exact-dyadic-coordinate-defect). In the vacuum coefficient, the two polynomials from \(U(d_2)\) and \(U(T^{[2]}e)\) combine to \(P\). Thus (1) retains all five-jet vacuum terms, not only the leading weight character.

If the actual node/Hodge factor is \(\Lambda_\gamma\) instead of \(a_1^4\), the additional term is explicitly
\[
(a_1^4-\Lambda_\gamma)q_{b'}.
\tag{3}
\]
It is not dropped. The actual projective germs and multipliers from [binary-lifted-overlap.md](binary-lifted-overlap.md) can be substituted into (1)–(3). Their finite integral coefficients, including the composed central map, are now supplied through normal degree six by [binary-higher-projective-jet.md](binary-higher-projective-jet.md) and its linked script and JSON. That geometric extraction does not perform the state substitution in (1)–(3).

## An actual invariant-vector filling and its residual stress

On the opposite elliptic component, in the original parameter \(z\), the invariant vector field has coefficient \(1-b'z-2w(z)\), with \(w(z)=z^3+\cdots\). Its global stress current \(\gamma_{b'}\) acts on the original selected insertion by
\[
\boxed{d(\gamma_{b'}\otimes e)=Te-2b'e-2n\mathbf1.}
\tag{4}
\]
Every higher positive mode annihilates this weight-two input. The scalar \(2n\) is the original vacuum return, not a new normalization.

Consequently (1) has the literal decomposition
\[
A_\gamma Te+B_\gamma e+C_\gamma\mathbf1
=d(A_\gamma\gamma_{b'}\otimes e)
+\Xi_\gamma e+V_\gamma\mathbf1,
\]
\[
\boxed{\Xi_\gamma=B_\gamma+2b'A_\gamma,\qquad
V_\gamma=C_\gamma+2nA_\gamma.}
\tag{5}
\]
The vacuum term has its original coefficient-cone filling \(V_\gamma\mathbf1_S\). The remaining stress-dual column is exactly \(\Xi_\gamma e\). Its scalar coefficient is not canceled or declared an outgoing boundary. Equations (4)–(5) are on the actual separated component; extending that current through the sewn node requires the following endpoints.

## A global vertical current with both node endpoints

For the actual full curve \(y^2+h(x)y=x^3\), with \(h(x)=1+ax+bsx^2+s^3x^3\) as in [lifted-binary-separating-source.md](lifted-binary-separating-source.md), define
\[
D_X=(2y+h)\partial_x+(3x^2-h'y)\partial_y,\qquad
\boxed{V=x^{-1}D_X.}
\tag{6}
\]
This is a vertical derivation of the original equation. Its only poles are simple poles at the smooth sections \((x,y)=(0,0),(0,-1)\), with marked stress coefficients \(+1,-1\). They can be retained together with their \(Q_8\) orbits in a common vacuum-marked refinement. No identification of that refinement with a smaller current complex is assumed without the corresponding propagation map.

At infinity put \(X=1/x,Y=y/x^3\). Direct substitution gives
\[
VX=-(2Y+s^3+bsX+aX^2+X^3),\qquad
VY=-3X^2+(bs+2aX+3X^2)Y,
\]
so no unrecorded infinity pole occurs.

In the original node chart \(uv=s\), \(x=1/(u^2R)\), \(y=1/(u^3R)\), with \(R\) denoting the node unit called \(Q\) in that source, the exact coefficients are
\[
\boxed{V(u)=-u^2\Phi,\qquad V(v)=s\Phi,\qquad
\Phi=1-bv-\frac{2v^3}{R}+u^3R^2.}
\tag{7}
\]
They are integral in the full node ring and preserve \(uv=s\). In particular the right invariant-vector translation acquires an actual factor \(s\). An unscaled translation with \(V(v)\) a unit cannot extend as a regular vertical node derivation: \(V(u)v+uV(v)=0\) would require a pole in the other branch.

The right coefficient is also
\[
V(v)=s\left(1-bv-\frac{2v^3}{R}\right)+\frac{s^4R^2}{v^3}.
\tag{8}
\]
The last expression is a branch Laurent expansion of the integral formula (7), not division of a state relation by \(s\).

For clarity, the actual selected local endpoint rows through normal degree two are
\[
\boxed{
\rho_v(V)e
=s(Te-2be-2n\mathbf1)-2abn\,s^2\mathbf1+O(s^3),
}
\tag{9}
\]
\[
\boxed{
\rho_u(V)e=2bs\,e-nb^2s^2\mathbf1+O(s^3).
}
\tag{10}
\]
On a left vacuum the first nonzero term starts in normal degree three. To obtain (9), compare \(R\) with its right boundary value \(R_0\):
\[
R-R_0=-\frac{as}{v}\frac{R_0^2}{2R_0+bv-1}+O(s^2).
\]
The resulting \(v^2\) term kills \(e\), while its \(v^3\) coefficient gives the retained \(-2abn\) vacuum return. Equation (10) uses the \(v^2\) coefficient \(b^2\) of \(R^2|_{u=0}\). These are local node actions; their physical sum must use the original opposite-residue convention.

For the actual opposite germ, \(A_\gamma\) vanishes at \(s=0\). Multiplying the global current by \(s^3A_\gamma\) therefore supplies the weighted right \(s^4A_\gamma Te\) row through normal degree six. It also retains the two auxiliary primal stress endpoints and the opposite/vacuum corrections (9)–(10). Those endpoints are the concrete extra source terms; they cannot be removed by treating (4) as an unchanged full smoothing current.

## Boundary frame correction in the original cone

The physical new-to-old factor is
\[
K_j=T^jM^{-12n}.
\tag{11}
\]
At the lifted CM boundary, \(T=u\), \(M=u^{-1}\), \(u^2=-c\), \(c^3=3\). Hence
\[
K_4=c^{6n+2},\qquad K_6=-3^{2n+1}.
\]
Put \(x_4=4q_b\in S\) and \(y_6=4\widehat H_3\in S\). Then
\[
\boxed{K_4q_b=q_b+\kappa_4x_4,\qquad
K_6\widehat H_3=\widehat H_3+\kappa_6y_6,}
\tag{12}
\]
where
\[
\kappa_4=(K_4-1)/4\in2R,\qquad
\kappa_6=(-3^{2n+1}-1)/4\in R^\times.
\]
Indeed \(v_2(K_4-1)=3+v_2(3n+1)\), while \(v_2(K_6-1)=2\). Both active branches are covered without division by \(n\).

The primal endpoint correction can be moved to the opposite leg by the actual degree-two row
\[
d(\mathbf1_S\otimes y_{6,S})
=\mathbf1_L\otimes y_{6,S}-\mathbf1_S\otimes y_{6,L}.
\tag{13}
\]
Under the original two-input map, both degree-one terms have the **same** regular target \(y_6\). Thus (13) relocates the endpoint and preserves its value; it does not annihilate it. The target still has its original differential \(12\) and both reduced degree copies.

## Exact remaining comparison

The arbitrary-frame return is now the explicit triple (2), with its actual current filling and residual stress coefficient (5). The global current (6) supplies a genuine smoothing-compatible replacement at the cost of its displayed opposite and auxiliary endpoints. The physical frame adds the primal kernel corrections (12)–(13). None is merely a scalar trace comparison.

The remaining operation is to insert the complete nonconstant geometric germs and Hodge multiplier now recorded in [binary-higher-projective-jet.md](binary-higher-projective-jet.md), combine those source rows with both physical legs, and show that the resulting \(\Xi_\gamma e\) and regular target endpoint have the required full-current relation. The raw node-frame action alone does not identify a physical marked input with its weighted sewing frame. No such final relation is claimed here.

The original \(S\to L\to E\) coefficient cone, \(\operatorname{num}_4\), the half-valued observation and the actual stable mixed-characteristic coefficient ring remain. In particular the rank-sixty-four residual ideal is not lifted unchanged modulo four. The completed parameter face is not repeated or promoted to a scalar smoothing evaluator. These explicit returns refine the source comparison while leaving the selected arithmetic value unresolved.
