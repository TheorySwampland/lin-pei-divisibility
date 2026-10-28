# The divided center on the normal current carrier

Thirteenth-batch author derivation, 2026-10-28; awaiting independent review. The entry was reread in full. The completed finite-precision source, compensated node action, and actual two-variable horizontal carrier are inputs. This note studies the first divided-center action on the original coefficient triangle \(S\to L_e\to E_e\), rather than replacing it by ordinary restricted flatness.

There is a new exact finite coefficient block. Put
\[
C=L_{-2}^3\mathbf1,\quad
D_5=C_5/3,\quad
A=L_{-2}^2\mathbf1,\quad B=T^{[2]}\omega,
\quad \eta_A=[A/3],\quad\eta_B=[B/3]\in E_e[3].
\]
Then
\[
\boxed{D_5\eta_A=\eta_B,\qquad D_5\eta_B=-\eta_A.}
\]
The second class has an actual relative-current primitive, with a retained primal vacuum:
\[
\boxed{d\bigl(2\gamma_{D_E}(Te)\bigr)=B/3+16n\mathbf1,\qquad e=\omega/12.}
\]
Consequently an unqualified assertion that the local divided mode preserves every outgoing boundary would erase the desired \(\eta_A\) class. The full global current completion, its other marked residues, and its normalized vacuum must therefore be retained.

The complementary binary calculation is [binary-normal-divided-current.md](binary-normal-divided-current.md), using the actual quaternion family and its bounded original-dual second Hasse column. No scalar genus-two evaluator, ideal-nonpreservation assertion, good integral order, or arithmetic vanishing is assumed.

## The exact coefficient matrix

The completed polar action preserves \(S\subset L_e\) and hence \(E_e[3]\). New finite normal ordering on the weight-four Virasoro space gives
\[
\begin{aligned}
D_5A&=156(2n+1)A+2(12n+1)(12n+41)B,\\
D_5B&=40(3n+2)A+6(252n+31)B.
\end{aligned}
\tag{1}
\]
Dividing the inputs by three and reducing modulo \(S\) gives the displayed two-state action. In particular its square is \(-1\) on the span of \(\eta_A,\eta_B\). This is a statement on the actual coefficient module before applying the full current functor; no injection into current homology is inferred.

The calculation used the exact normal-product recursions already recorded in [ternary-divided-center-action.md](ternary-divided-center-action.md#exact-selected-singular-action), applied only to the two new input states \(A,B\). No completed certificate or prior proof was rerun.

## A literal relative-current primitive

On \(E_0:y^2=x^3-x\), retain \(z=-x/y\) and the integral global invariant vector
\[
D_E=2y\partial_x+(3x^2-1)\partial_y.
\tag{2}
\]
Its exact local coefficient is
\[
D_Ez=\frac{x^2+1}{x^2-1}
=1+\frac{2z^2}{x}
=1+2z^4+O(z^8).
\tag{3}
\]
Let \(\gamma_{D_E}(u)\) denote the corresponding actual current-chain generator, with the sign chosen so its differential is \((T+2L_3+\cdots)u\). Since \(L_2e=n\mathbf1\), \(L_3e=0\), and
\[
L_3Te=4L_2e=4n\mathbf1,
\]
all higher terms in (3) annihilate \(Te\). Therefore
\[
d\gamma_{D_E}(Te)=T^2e+8n\mathbf1.
\]
Multiplication by two gives
\[
\boxed{d\bigl(2\gamma_{D_E}(Te)\bigr)=4T^{[2]}e+16n\mathbf1
=B/3+16n\mathbf1.}
\tag{4}
\]
Every coefficient is integral above three. Passing to the relative insertion \(E_e\) kills the primal vacuum, so \(\eta_B\) is a relative outgoing-current boundary. In the full original cone that vacuum is retained; it is not a zero scalar or a substitute vacuum normalization.

## The complete local commutator

Put
\[
u=40(3n+2),\qquad v=6(252n+31),\qquad r=432n+71.
\tag{5}
\]
The accepted selected table and \([D_5,T]=5D_4\) give
\[
D_5(Te)=rTe.
\]
Let \(W\) denote the actual action of \(J_{D_E}\) at the node. Its relevant terms are \(T+2L_3\); all higher terms kill both \(Te\) and \(D_5Te\). The [complete local transgression](noninner-separating-trace.md#the-complete-local-current-contact) is
\[
\boxed{
\mathcal R_D=2[D_5,W]Te
=uA/3+(v-r)B/3-16nr\mathbf1.
}
\tag{6}
\]
No term in the current commutator has been omitted. In \(E_e[3]\) this becomes
\[
\overline{\mathcal R_D}=-\eta_A+\eta_B.
\tag{7}
\]
Using the genuine primitive (4), one obtains the actual relative current identity
\[
\boxed{[\eta_A]=-[\overline{\mathcal R_D}].}
\tag{8}
\]
The omitted term in deriving (8) would be \(W D_5(2Te)\), which is an original outgoing-current boundary. No assertion that \(D_5\) sends every boundary to a boundary is required.

The original relative evaluator retains the selected value in this contact. Since (4) makes the relative value of \(B/3\) integral,
\[
\epsilon_{\rm rel}(\mathcal R_D)
=u[\epsilon(A)/3].
\tag{9}
\]
After the other original elliptic vacuum and the specified numerator map
\[
\operatorname{num}_3:(3^{-1}R)/R\longrightarrow R/3R,
\qquad [b/3]\longmapsto b\bmod3R,
\]
the residue-field supersingular value is \(+na_n^2\), the negative of the original \(\eta_A\) numerator. This is the original scalar return of a named state/current contact, not a new trace normalization.

## A global divided-current normalizer on the normalization component

The local mode now has a genuine global completion on the fixed normalization component \(E_0\). Retain the node \(O\), the three branch marks
\[
P_0=(0,0),\qquad P_\pm=(\pm1,0),
\]
and the original local coordinates: \(z=-x/y\) at \(O\), and \(y\) at the branch marks. This is the marked elliptic component occurring in the actual separating normalization source.

Use the actual elliptic difference map to trivialize the formal-coordinate torsor by translation. If \(F(z,t)\) is the formal group in the chosen origin coordinate, the local increment map is
\[
f_z(t)=F(z,t)-z.
\tag{10}
\]
The convention is the forward state action \(U(f_z)\), as fixed by the original covariance. Let \(q=d_3=C/3\), and take the global module-valued current section
\[
\boxed{\mathfrak q=z^5\eta\cdot q_{\rm tr},}
\tag{11}
\]
where \(q_{\rm tr}\) is constant in this translation trivialization and \(\eta=dx/(2y)\). The rational function \(z^5=(-x/y)^5\) has poles only at \(P_\pm\); it is regular at \(P_0\) and the node. Thus no additional marked pole is introduced.

The section (11) is not declared to be a primal outgoing current or to have zero scalar evaluation. What is sufficient is its exact normalizer property. For every \(s\in S\),
\[
q_js\in S,\qquad s_jq\in S\quad(j\geq0).
\tag{12}
\]
The first assertion follows from actual centrality of \(C\bmod3S\); skew symmetry with all Hasse terms gives the second. Moreover \(U(f)q-a_1^6q\in S\). Hence the mixed singular bracket of (11) with an original \(S\)-current is a globally defined integral \(S\)-current. Every Hasse relation and the vacuum current term remains in that assertion.

In particular,
\[
\boxed{\mathfrak j=[\mathfrak q,J_{D_E}]\in\mathfrak l(S)}
\tag{13}
\]
is an actual original outgoing current. This is the mechanism that supplies the full marked relation below. It does not require declaring \(\mathfrak q\) itself a Ward boundary.

## The complete translated node coefficient

The translation frame and density contribute a genuine vacuum correction to the raw \(D_5\) row. The formal group coefficients needed here are
\[
F(z,t)=z+t+2z^4t+4z^3t^2+4z^2t^3+2zt^4
+\text{terms of higher total degree},
\tag{14}
\]
and
\[
\frac{\eta}{dz}=1-2z^4+O(z^8).
\]
These follow from \(D_Ez=1+2z^4+O(z^8)\), or from the first formal-logarithm coefficient. Only these finitely many coefficients can act on the weight-four input under consideration.

The exact positive-mode rows of \(q\) are
\[
L_1q=3L_{-2}T\omega-L_{-5}\mathbf1,\qquad
L_2q=(\kappa+8)A,\qquad
L_3q=5T\omega,\qquad \kappa=12n.
\tag{15}
\]
The completed node action \(\mathscr Q_O\) of (11), on \(A/3\) or \(B/3\), is therefore
\[
\boxed{
\mathscr Q_O
=D_5+10D_9+4(L_1q)_8+4(L_2q)_7+2(L_3q)_6.
}
\tag{16}
\]
The coefficient ten includes both the weight-six frame term and the \(\eta/dz\) term. Higher frame terms annihilate these inputs by their actual weights; they are not omitted on the basis of an evaluated zero.

The new bounded returns are

| Input \(x\) | \(D_9x\) | \(A_7x\) | \(L_4x\) |
| --- | --- | --- | --- |
| \(A/3\) | \(48n(12n+31)\mathbf1\) | \(32n(3n+10)\mathbf1\) | \(24n\mathbf1\) |
| \(B/3\) | \(2304n\mathbf1\) | \(504n\mathbf1\) | \(40n\mathbf1\) |

Using \(L_{-2}T\omega=(TA+L_{-5}\mathbf1)/2\), formula (16) reduces to
\[
\boxed{
\begin{aligned}
\mathscr Q_O(A/3)&=D_5(A/3)+\chi_A\mathbf1,\\
\mathscr Q_O(B/3)&=D_5(B/3)+\chi_B\mathbf1,
\end{aligned}}
\tag{17}
\]
where the coefficients are the following actual elements of \(R\):
\[
\boxed{
\chi_A=128n(36n^2+153n+44),\qquad
\chi_B=32n(756n+253).
}
\tag{18}
\]
Thus \(\chi_A\equiv n\) and \(\chi_B\equiv-n\pmod{3R}\). These are integral vacuum coefficients, not relative \(1/3\)-values or their numerator images.

The same completed operator agrees with \(D_5\) on \(Te\) and kills the vacuum; its higher terms cannot act in those weights. Consequently its node commutator on the primitive input is
\[
2[\mathscr Q_O,W]Te=\mathcal R_D+\chi_B\mathbf1.
\tag{19}
\]
The frame correction is invisible after quotienting the coefficient module by \(S\), but remains in the full original cone and its vacuum channel.

## The literal other-mark creation terms

The other poles of (11) cannot be deleted. They are completely specified finite residues. Let \(x_i(w)\), for \(i=\pm\), be the root near \(i\) of
\[
w^2=x^3-x.
\]
Let \(P_i(w)=(x_i(w),w)\), and let
\[
f_{i,w}(t)=y(P_i(w)+T(t))-w
\]
be the actual elliptic translation germ, where \(z(T(t))=t\). Define
\[
\boxed{
\mathcal B_i
=\operatorname{Res}_{w=0}
\frac{(-x_i(w)/w)^5}{3x_i(w)^2-1}
Y\!\left(U(f_{i,w})d_3,w\right)\mathbf1\,dw.
}
\tag{20}
\]
This definition includes the full density, coordinate frame and Hasse creation series. The pole order is five, so only creation coefficients through order four occur; all resulting states have weight at most ten. They lie in the original \(L_e\). The corresponding residue at \(P_0\) is zero because the scalar kernel there has positive order.

Let \(W_i\) be the actual \(D_E\)-current action at \(P_i\). Since \(D_E\) is regular at those marks, its modes have indices \(L_m\), \(m\geq-1\). Equations (12), their Hasse translates, and the coordinate law of \(d_3\) imply
\[
\boxed{W_i\mathcal B_i\in S.}
\tag{21}
\]
This does not make the other marked insertion disappear. It will still be paired with the original divided \(Te\) at the node.

For notation, let \(\iota_O(x)\) insert \(x\) at the node and vacua at the three branch marks. Let \(\iota_i(s;u)\) insert \(s\in S\) at \(P_i\), \(u\in L_e\) at the node, and vacua at the remaining marks.

Act with the actual original current (13) on \(\iota_O(2Te)\). The mixed terms in which the same branch creation is followed by the node \(D_E\)-action cancel between the two orders of the commutator. What remains is the literal outgoing-current boundary
\[
\boxed{
d\mathfrak H
=\iota_O(\mathcal R_D+\chi_B\mathbf1)
-2\sum_{i=\pm}\iota_i(W_i\mathcal B_i;Te),
\qquad
\mathfrak H=\mathfrak j\otimes\iota_O(2Te).
}
\tag{22}
\]
Every insertion on the right belongs to the original one-selected-leg coefficient domain \(S^{\otimes3}\otimes L_e\). This is the full marked completion of the named local commutator on the normalization component.

Subtract the actual primitive (4) with coefficient \(v-r\). Then
\[
\boxed{
d\bigl(\mathfrak H-(v-r)p_B\bigr)
=\iota_O\!\left(uA/3+(\chi_B-16nv)\mathbf1\right)
-2\sum_{i=\pm}\iota_i(W_i\mathcal B_i;Te).
}
\tag{23}
\]
Here \(p_B\) is the global \(D_E\)-current primitive with the node input \(2Te\); the other vacuum inputs contribute no extra term to its differential.

Only after passing to the relative insertion at the node may the primal vacuum in (23) be removed. The resulting exact relative current relation is
\[
\boxed{
u[\iota_O(\eta_A)]
=2\sum_{i=\pm}[\iota_i(W_i\mathcal B_i;[Te])].
}
\tag{24}
\]
The coefficient \(u\) is a unit above three. Thus the divided center identifies the selected class with concrete extra marked returns; it does not annihilate it. The original relative multipoint evaluator, followed by \(\operatorname{num}_3\), is the required observation of the right side. A one-point trace of the primal factor \(W_i\mathcal B_i\) is not a substitute for it.

The intermediate action of \(\mathfrak q\) can have two bounded dual legs. The accepted finite-precision construction can retain that original observation at ternary precision twenty-seven, with any required finite weight cutoff. Equation (22) itself returns to the original one-selected-leg domain. This precision statement does not turn the module-valued current \(\mathfrak q\) into a primal one.

## The actual normal horizontal carrier

The [two-variable current source](separating-current-jet.md#the-actual-horizontal-vacuum-carrier) has the actual horizontal columns
\[
h_0=\Pi v,\qquad h_1=\delta v-\alpha\delta^2v,\qquad
h_2=\delta^2v,
\qquad
\Pi=1-\alpha\delta+\frac{\alpha^2}{2}\delta^2.
\tag{25}
\]
Their complete normal relation is
\[
(g-1)h_1=-z^2h_2
\tag{26}
\]
in the actual current source, with its specified current-chain homotopy. Its boundary observation is
\[
\epsilon_0(h_1)=0,\qquad \epsilon_0(h_2)=2na_n^2.
\]
At the closed boundary, \(h_2\) maps to the original \(1\otimes A\) channel. Equations (8) and (24) are genuine relations on the corresponding divided coefficient class \(\eta_A\).

They do not automatically extend the translated current (11) through the genus-two family: the translation trivialization belongs to the fixed elliptic normalization component. A normal lift must keep its current/coordinate correction and every extra marked return. The completed boundary row is therefore distinct from a scalar smoothing evaluator or a normal current filling of \(h_2\).

The exact coefficient-domain issue can be stated without suppressing that missing comparison. Use
\[
0\longrightarrow L_e\longrightarrow\tfrac13S
\longrightarrow Q_\omega\longrightarrow0,
\qquad
Q_\omega\simeq S/(3S+I_\omega).
\tag{27}
\]
For the actual primal chain
\[
(g-1)h_1+z^2h_2=dk,
\]
the positive stress columns admit selected lifts \(b_i=h_i/3\). But \(k/3\), although a genuine chain with coefficients in \(\tfrac13S\), need not lie in the \(L_e\) current domain. Its image in \(Q_\omega\) is a cycle. The [actual domain connecting map](selected-tor-trace-relation.md#the-divided-horizontal-homotopy-has-a-domain-component) gives, after the original relative projection,
\[
\boxed{
\partial_{\rm dom}[\overline{k/3}]
=[(g-1)b_1+z^2b_2].
}
\tag{28}
\]
All divisions here are performed on actual characteristic-zero/free-resolution lifts. If their integral equation is \(\widetilde a=d\widetilde k+3r\), the connecting representative is \(\widetilde a/3-r\). Only the subsequent relative projection removes the primal term \(r\); no chain is divided inside characteristic three.

This is the lifted horizontal relation with its retained current-domain component. Neither ordinary \(\delta^3=0\) nor the central multiplication law makes that component zero.

For a limited concrete check on its boundary, the stress field \(J=(2y)^{-1}D_E\) satisfies
\[
J=[yD_E,y^{-1}D_E]\qquad\text{in characteristic three}.
\tag{29}
\]
The functions are regular on the actual punctured normalization component. Thus a *pure* \(J\)-current on the trivial Virasoro quotient coefficient in (27) has the explicit antisymmetric two-bar filling. This does not fill the differentiated normal terms of \(k\), nor the action on the nontrivial vacuum carrier. It is not substituted for the full relation (28).

## Binary higher compensation

The completed child [binary-normal-divided-current.md](binary-normal-divided-current.md) uses the actual quaternion family and the whole-family Hasse column
\[
\mathcal C_4(b)=\Delta^2\frac{\nabla_b^2\mathbf1}{2}
+b^2\nabla_b\mathbf1,\qquad \Delta=1+b^3.
\]
It proves the stronger coefficient statement
\[
\mathcal C_4\in2L_e,\qquad
q_b=\mathcal C_4/2\in L_e,\qquad
4q_b=2\mathcal C_4\in S.
\tag{30}
\]
At \(b=0\), \(q_0=81A/4\) has exact order four in the original coefficient quotient. The finite zero-mode eigenvalue test uses the actual grade-three Virasoro line and does not assume that coefficient Tor injects into current homology.

Keeping the actual Hasse compensation before reduction gives
\[
\boxed{
(\mathcal T_r-1)(s^4q_b)
=r s^6\Delta^3\widehat H_3,\qquad
\widehat H_3=\frac{\nabla_b^3\mathbf1}{12}\in L_e.
}
\tag{31}
\]
The full \(r\)- and \(r^2\)-terms, central involution, first elliptic modulus shift, and original scalar phase remain in the child calculation. On \(n\equiv2\pmod4\), the original selected value of the compensation is \((n/2)a_n^2\), although the undivided third jet has zero ordinary modulo-two value.

Equation (31) is an actual relation on the transported original boundary carrier. It is not an identification of that transported vacuum with the invariant vacuum of the full geometric current source. Its original \(S\to L_e\) cone and numerator/half-target observation remain, rather than an unsupported integral evaluator on all of \(L_e/2L_e\).

## Remaining selected relation

The new full-current relation (24) reduces the ternary selected coefficient to explicit other-mark returns, with the integral vacuum correction (18) and the original normalization retained. The normal carrier still has the actual domain component (28). At two the higher compensation (31) exposes genuine order-four coefficient data and its retained half coefficient.

What remains is a current or physical trace relation annihilating these complete marked observations. No local nonzero commutator has been used to claim ideal nonpreservation, no normal parameter has been divided away, and no scalar smoothing evaluator or arithmetic vanishing is inferred.
