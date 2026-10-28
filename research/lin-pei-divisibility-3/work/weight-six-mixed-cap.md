# A weight-six primary against the grade-three physical dual

For a true integral primary \(b\) of weight six and an arbitrary grade-three state \(u\), the actual good-CM two-point function has the exact form
\[
\boxed{
\mathcal F_{\mathrm{CM}}(u(P),b(O))
=Y(P)\,\mathcal R_b(u),\qquad
\mathcal R_b(u)=\epsilon_z(b_2u).
}
\tag{1}
\]
The original resonant coefficient is therefore an actual one-point OPE value, rather than an unspecified coefficient of an ambient modular-form space.

There is an evaluated cancellation of the known current-descendant Gram denominator. The current level-two matrix has determinant \(12(12n+1)\), or \(3(12n+1)\) in a divided-translation basis. Its denominator-three direction multiplies an identically zero CM block. The surviving current row retains the original current Gram inverse; the primary-weight-two and primary-weight-three physical duals remain as well.

## Original source and exact CM block

Fix the accepted good curve and differential
\[
Y^2=X^3+\beta X^2-X,\qquad
\beta^2=-3,\qquad
\eta=\frac{dX}{2Y},\qquad z=-X/Y.
\]
Retain \(c_6=-96\beta\) as the geometric convention. Let \(G_3\) be the original physical Gram matrix on \(S_3\). A literal functional \(\varphi\in S_3^\vee\) gives the original physical-dual state
\[
u_\varphi=G_3^{-1}\varphi\in S_3^\#.
\tag{2}
\]
No integral inverse of \(G_3\) is assumed. All blocks below use the same fixed Hodge normalization and translated good coordinates as the preceding mixed-block calculation.

First compute over the generic field in a flat Abel coordinate \(x\). The CM stabilizer and the elliptic involution kill every homogeneous flat one-point value whose weight is not divisible by six. The singular OPE of a grade-three state with \(b\) has output weights \(8-j\). Thus only \(j=2\), of output weight six, can contribute a nonvacuum pole.

The possible vacuum coefficient \(u_8b\) is zero. Invariant adjointness writes its vacuum pairing as a pairing of the primary \(b\) with positive translations of states of weight at most three; primariness kills these terms. The remaining elliptic constant is zero because the total weight is nine. Therefore the actual flat block is
\[
\mathcal F_{\mathrm{flat}}(u,b;x)
=-\frac12\wp'(x)\,
\epsilon_{\mathrm{flat}}(u_2b).
\tag{3}
\]
This uses the actual finite OPE and its elliptic continuation, as in the genus-one recursion of [Mason–Tuite, Theorems 5.7 and 5.10](https://library.slmath.org/books/Book57/files/40mason.pdf).

The coordinate correction does not introduce an additional row. Indeed,
\[
x=z+\frac{\beta}{3}z^3+O(z^5),\qquad
U(x)u=u+\frac{\beta}{3}L_2u.
\]
The correction is a current. For every current \(a\), the entire CM block with \(b\) is zero: its only potentially nonzero positive-weight pole is the simple pole \(a_0b\), whose one-point trace is a zero-mode commutator; its vacuum pole is zero by primariness; and its constant has odd weight seven. Hence
\[
\mathcal F_{\mathrm{CM}}(a,b)=0
\tag{4}
\]
before applying any Gram inverse.

Flat translation invariance and skew symmetry give
\[
\epsilon_{\mathrm{flat}}(b_2u)
=-\epsilon_{\mathrm{flat}}(u_2b).
\]
Passing the output \(b_2u\) from the flat to the good coordinate leaves this value unchanged. Lower outputs have weights four and two and hence zero flat CM value. Every possible vacuum term is also zero: commuting positive Virasoro modes through the true primary \(b\) reduces it to a vacuum coefficient of \(b\) acting on a state of weight at most three, which vanishes. Finally \(\wp'=2Y\), proving (1).

Thus (1) includes the original \(j=2\) OPE coefficient with all coordinate corrections. It is not obtained by extracting a coefficient from an unframed scalar function.

## Exact grade-three decomposition

Write \(T=L_{-1}\), \(D_2=T^{[2]}=T^2/2\). Over \(K\), decompose
\[
u=t\,T\omega+Tp+L_{-2}a+D_2d+q,
\qquad
p\in\mathcal P_2,\quad a,d\in V_1,\quad q\in\mathcal P_3.
\tag{5}
\]
The following formulas keep the actual denominators:
\[
t=\frac{B(u,T\omega)}{48n},\qquad
A_u=L_2u,\qquad B_u=L_1^{[2]}u,
\]
\[
\boxed{
a=\frac{A_u-B_u}{12n+1},\qquad
d=\frac{B_u}{3}-a,\qquad
p=\frac14(L_1u-TB_u)-t\omega.
}
\tag{6}
\]
The remainder \(q\) is defined by (5). Direct positive-mode calculation shows \(L_1p=L_2p=0\) and \(L_1q=L_2q=L_3q=0\). For the physical-dual input (2), \(B(u,T\omega)=\varphi(T\omega)\); all other positive-mode images in (6) likewise retain their original adjoint pairings.

The current Shapovalov matrices are
\[
\begin{pmatrix}12n+4&6\\6&12\end{pmatrix}
\quad\text{on }(L_{-2}a,T^2a),\qquad
\det=12(12n+1),
\]
\[
\boxed{
\begin{pmatrix}12n+4&3\\3&3\end{pmatrix}
\quad\text{on }(L_{-2}a,D_2a),\qquad
\det=3(12n+1).
}
\tag{7}
\]
These are multiplied by the original current pairing. Divided translation removes a factor four, but not the factor three.

The remaining descendant pairings are
\[
B(T\omega,T\omega)=48n,\qquad
B(Tp,Tp')=4B(p,p').
\tag{8}
\]
Equations (5)–(8) are characteristic-zero decompositions of the original state. They do not replace \(S_3\) by an integrally split direct sum.

## Actual component functionals

Define the following actual OPE observations, with the flat-coordinate expressions used only to compute the same good-CM values:
\[
\begin{aligned}
\mathcal A_b&=\epsilon_z(b),\\
\mathcal C_b(p)&=\epsilon_{\mathrm{flat}}(b_1p),\\
\mathcal J_b(a)&=\epsilon_{\mathrm{flat}}((L_{-2}a)_2b),\\
\mathcal K_b(q)&=\epsilon_{\mathrm{flat}}(q_2b).
\end{aligned}
\tag{9}
\]
The corresponding exact resonant values are
\[
\boxed{
\begin{aligned}
\mathcal R_b(T\omega)&=12\mathcal A_b,\\
\mathcal R_b(Tp)&=2\mathcal C_b(p),\\
\mathcal R_b(L_{-2}a)&=-\mathcal J_b(a),\\
\mathcal R_b(D_2d)&=0,\\
\mathcal R_b(q)&=-\mathcal K_b(q).
\end{aligned}}
\tag{10}
\]
For example, \(b_2T\omega=12b\). The fourth row is stronger than a divisibility bound: \((D_2d)_2b=d_0b\), whose trace is a zero-mode commutator, or equivalently it is a position descendant of the identically zero block (4).

Combining (5) and (10) gives the complete original physical-dual coefficient
\[
\boxed{
\epsilon_z(b_2u_\varphi)
=\frac{\mathcal A_b}{4n}\varphi(T\omega)
+2\mathcal C_b(p)
-\mathcal J_b(a)
-\mathcal K_b(q),
}
\tag{11}
\]
with \(a,p,q\) exactly as in (5)–(6). The global elliptic block is \(Y\) times (11).

## Evaluated current saturation

Let \(G_1\) denote the original current Gram matrix. Define the literal current functional
\[
\lambda_\varphi(x)
=\varphi(L_{-2}x-D_2x),\qquad x\in S_1.
\]
Then (6) gives
\[
\boxed{
a=\frac1{12n+1}G_1^{-1}\lambda_\varphi.
}
\tag{12}
\]
The current component of the original cap is therefore
\[
-\frac1{12n+1}\,
\mathcal J_b(G_1^{-1}\lambda_\varphi).
\tag{13}
\]
The denominator three from (7) has disappeared because its other state row has zero full block. This is an evaluated cancellation with the original physical dual retained. It does not assume a perfect current pairing, and it does not remove \(G_1^{-1}\).

The vacuum component in (11) is also explicit. Actual integral primary modularity gives \(\mathcal A_b\in3\beta R\), up to the fixed unit Hodge normalization. Hence, on the branch \(3\nmid n\), that component lies in \(3\beta R\). For the other terms, the primary pairings and the original current Gram still matter; entrywise primal integrality does not prove their physical-dual contraction integral.

## The surviving current Ward row

The row \(\mathcal J_b\) need not vanish merely because (4) vanishes at CM. The transverse modular derivative must be retained.

In geometric square-bracket coordinates, define the actual one-point functions
\[
Z_j(a,b;\tau)
=\Delta^n\operatorname{Tr}_V o(a[j]b)q^{L_0-n},
\qquad j=2,4.
\]
If the fixed evaluator removes a unit from this Hodge normalization, multiply every \(Z_j\) here by that same unit. The identities use one common normalization throughout.
The exact generic current–primary block is
\[
\mathcal F_{\mathrm{flat}}(a,b;\tau,x)
=P_3(x,\tau)Z_2(a,b;\tau)
+P_5(x,\tau)Z_4(a,b;\tau).
\tag{14}
\]
The other singular terms vanish by the current zero-mode commutator, odd weight, or the primary vacuum pairing. The odd elliptic constant vanishes. Both coefficients in (14) vanish at CM, but their transverse derivatives have not been set to zero.

The complete normal-order identity is
\[
(L[-2]a)[2]b
=\sum_{m=2}^{5}L[-m](a[m]b)
+L[-1](a[1]b)+7a[0]b.
\tag{15}
\]
The translation and current-zero-mode terms have zero trace. Applying the full Virasoro recursion to the remaining four terms gives
\[
\boxed{
\mathcal J_b(a)
=\left(
\mathcal D_{12n+4}Z_2+
13\,\frac{c_4}{720}Z_4
\right)(E,\eta)
=\bigl(\mathcal D_{12n+4}Z_2\bigr)(E,\eta).
}
\tag{16}
\]
The coefficient \(13\) is the complete sum \(-2+9+6\) from the \(m=2,3,4\) terms of (15); the \(m=5\) term is a current descendant with zero trace. The derivative uses the geometric convention \(\mathcal D c_4=c_6/3\), \(c_6=-96\beta\). Equation (16) is a calculation of the actual row, not an assertion that its square-bracket state has an integral primary projection.

For primal \(a\in S_1\), \(\mathcal J_b(a)\in R\), because it equals the evaluation of the actual primal state \(-b_2L_{-2}a\). Let \(j_b\in S_1^\#\) be its physical representing vector:
\[
B(j_b,a)=\mathcal J_b(a).
\]
The retained current contribution (13) is therefore
\[
-\frac{\lambda_\varphi(j_b)}{12n+1}.
\tag{17}
\]
The known Shapovalov factor three is canceled. The remaining integrality question is the original physical-current evaluation of \(j_b\), not the integrality of its primal functional.

There is also a direct original-grade-three description. Let \(\Theta_6\in S_6^\#\) represent the actual good-coordinate one-point functional on \(S_6\). Primariness of \(b\) gives
\[
\boxed{
v_b=b_8\Theta_6\in S_3^\#,\qquad
\mathcal R_b(u)=B(v_b,u),\qquad
\mathcal R_b(u_\varphi)=\varphi(v_b).
}
\tag{18}
\]
The zero row in (10) says \(L_1^{[2]}v_b=0\). Accordingly, its current component lies in the actual quasiprimary direction
\[
(L_{-2}-T^{[2]})V_1,
\]
whose relative Gram factor is \(12n+1\), a unit above three. Formula (18) retains the complete original \(G_3\) cap; it does not infer \(v_b\in S_3\).

## Full attachment-frame jet

The translated-good block (1) must still be changed to the actual attachment state frame. At the node \(A_j\), put
\[
\eta=e_j(Y)\,dY,\qquad
e_j(Y)=-\zeta^{-2j}(1+3\beta Y^2)^{-2/3}.
\]
Set \(D_Y=1+3\beta Y^2\). The exact identities needed for the frame correction are
\[
e_j(Y)^3=-D_Y^{-2},\qquad
e_j(Y)^2\wp=\frac{\beta}{3D_Y},
\]
\[
\mathcal P_Y=S\left(\int\eta,Y\right)
=-\frac{4\beta(1-\beta Y^2)}{D_Y^2}.
\tag{19}
\]
The second equality follows from
\((X+\beta/3)^3=-(\beta/9)D_Y\) and the chosen attachment branch. The projective connection in (19) is computed directly from the differential; no integral Abel logarithm is assumed.

For the decomposition (5), abbreviate
\[
A=\mathcal A_b,\quad C=\mathcal C_b(p),\quad
J=\mathcal J_b(a),\quad K=\mathcal K_b(q).
\]
The complete block in the raw \(Y\) state frame is
\[
\boxed{
\begin{aligned}
\mathcal F_Y(u,b)
={}&
\frac{tAY}{D_Y^3}
\left(36-336n+(108+144n)\beta Y^2\right)\\
&+\frac{Y}{D_Y^2}(6C+J+K).
\end{aligned}}
\tag{20}
\]
All lower-state frame contacts are included:

* The primary-three and current \(L_{-2}\) rows contribute \(YK/D_Y^2\) and \(YJ/D_Y^2\). The latter's lower-state coordinate terms are current or current-translation blocks, hence zero by (4).
* The \(Tp\) row is the actual position derivative of \(C e_j^2\wp\), giving \(6CY/D_Y^2\).
* The \(T\omega\) row is the derivative of
    \[
    A\left(6e_j^2\wp+\frac c{12}\mathcal P_Y\right),
    \]
    which gives the first line of (20), including its central-charge term.
* The \(T^{[2]}d\) row remains identically zero in the full attachment frame.

In particular,
\[
\mathcal F_Y(u,b)
=Y\,\mathcal J_Y(u,b)+O(Y^3),
\]
\[
\boxed{
\mathcal J_Y(u,b)
=(36-336n)tA+6C+J+K.
}
\tag{21}
\]
This differs from the translated-good resonant value
\[
\mathcal R_b(u)=12tA+2C-J-K.
\]
Keeping only the derivative of the scalar \(Y\mathcal R_b(u)\) would omit the \(L_1u\) and stress-projective frame terms in (20).

## Original node and marked-pole cost

Retain the original unramified-node coordinate
\[
q_{\mathrm{node}}=a_{\mathrm{node}}Y,\qquad
a_{\mathrm{node}}^2=-3\beta,\qquad
a_{\mathrm{node}}^4=-27.
\]
With the grade-three moving state in its raw \(q_{\mathrm{node}}\) frame, and the fixed primary \(b\) still in the stated good \(z\) frame, linear coordinate transport gives
\[
\mathcal F_q(u,b;q_{\mathrm{node}})
=a_{\mathrm{node}}^{-3}
\mathcal F_Y\left(u,b;\frac{q_{\mathrm{node}}}{a_{\mathrm{node}}}\right).
\]
Consequently its complete first jet is
\[
\boxed{
[q_{\mathrm{node}}]\mathcal F_q(u,b)
=a_{\mathrm{node}}^{-4}\mathcal J_Y(u,b)
=-\frac1{27}\mathcal J_Y(u,b).
}
\tag{22}
\]
If other state legs or the matching physical-dual tensor are transported, their original factors must be retained as well. Equation (22) specifies this one moving-leg comparison.

The separate [collective ternary pole calculation](ternary-regular-current-evaluation.md) retains another coefficient \(1/27\): its marked double pole, together with the differential \(dt/(1+t)\), evaluates a regular fully framed test by \(F_1/27\). The present calculation does not identify that Tate jet parameter with \(q_{\mathrm{node}}\), replace the collective divisor by separate integral \(\mu_3\) discs, or cancel either normalization.

The exact zero row \(T^{[2]}V_1\) survives every operation above, so its current Shapovalov denominator is canceled before these costs. The remaining current, primary-two, and primary-three rows in (11), together with the complete first jet (21), retain their original physical pairings and the original pole/frame comparison. No further higher-weight extension or universal mixed-cap integrality is asserted.
