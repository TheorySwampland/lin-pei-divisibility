# Colored current action cone

Research date: 2026-10-25. The [entry](../ENTRY.md) was read in full. The actual module bar with one physical dual color has an explicit integral reduction to a cone of the actual dual-current action. This gives exact ordinary-bar criteria for both the absolute endpoint and the degree-two lift-change cycle. The reduction retains the auxiliary \(\epsilon U\)-states and the integrated \(\epsilon C\)-labels. It uses a contracting regular-module bar, not a PBW or coefficient-flatness assertion.

## The split current algebra and its actual coefficient

Work over the standing separated-mark coefficient ring \(S\), at a fixed sewing truncation or coefficientwise in the specified completion. Retain the labelled physical colored current algebra. Its physical-color decomposition is

\[
\mathfrak g=\mathfrak l\ltimes\mathfrak k,
\tag{1}
\]

where \(\mathfrak l\) consists of the ordinary \(I\)-labelled currents and \(\mathfrak k\) of the integrated \(\epsilon U\)-labelled currents. The second summand is an abelian ideal, because the actual cotangent products of two dual labels vanish. The current and translation relations preserve this decomposition. Neither summand is replaced by its operator image.

Write the actual coefficient module, truncated above physical color one, as

\[
\mathsf M=\mathsf M_0\oplus\mathsf M_1,
\]
\[
\mathsf M_0=A\otimes A_I^\circ,\qquad
\mathsf M_1=(\epsilon M\otimes A_I^\circ)
\oplus(A\otimes\epsilon U),\qquad M=U/C.
\tag{2}
\]

Thus \(\mathfrak k\mathsf M_0\subseteq\mathsf M_1\) and \(\mathfrak k\mathsf M_1=0\). In particular a dual \(C\)-current need not vanish on the auxiliary coefficient module. Only its main action factors through \(U/C\).

Put

\[
\mathsf A=U_S(\mathfrak l),\qquad
\mathsf V=\mathfrak k\otimes_S\mathsf M_0.
\tag{3}
\]

Give \(\mathsf V\) the actual diagonal \(\mathfrak l\)-action

\[
a\cdot(k\otimes m)=[a,k]\otimes m+k\otimes am.
\]

The current action gives an \(\mathsf A\)-linear map

\[
\boxed{\mu:\mathsf V\longrightarrow\mathsf M_1,\qquad
\mu(k\otimes m)=km.}
\tag{4}
\]

Its equivariance is precisely the actual module Jacobi identity. The map includes both marked actions, with their signs.

## The degree-one enveloping algebra needs no PBW premise

The part of \(U_S(\mathfrak g)\) through physical color one is the square-zero algebra

\[
\boxed{\mathsf A\ltimes\mathsf N,\qquad
\mathsf N=\mathfrak k\otimes_S\mathsf A,}
\tag{5}
\]

with regular right action and Hopf-diagonal left action:

\[
a\cdot(k\otimes v)=\sum a_{(1)}k\otimes a_{(2)}v,
\qquad (k\otimes v)a=k\otimes va.
\tag{6}
\]

This identification follows from the universal property. The map \(k\mapsto k\otimes1\), together with the ordinary inclusion of \(\mathfrak l\), respects the semidirect Lie bracket. Conversely \(k\otimes a\mapsto ka\) defines the inverse in the quotient of \(U(\mathfrak g)\) by physical color at least two. Moving an ordinary generator past \(k\) uses exactly \(ak-ka=[a,k]\); induction gives (6). The two maps are inverse on their algebra generators. No basis theorem or flatness of \(\mathfrak k\) is used.

The square-zero ideal in (5) counts the **physical** dual label in this calculation. It is different from the auxiliary coefficient ideal used to put the actual module bar into a cyclic algebra. The latter comparison is handled only after the following reduction.

## An explicit projection to the action cone

For an \(\mathsf A\)-module \(W\), use the actual augmented module bar

\[
\mathcal B_q(\mathsf A,W)=W\otimes_S\overline{\mathsf A}^{\otimes q}
\]

with the established differential

\[
\begin{aligned}
\beta(w[a_1|\cdots|a_q])
={}&\varepsilon(a_1)w[a_2|\cdots|a_q]\\
&+\sum_{j=1}^{q-1}(-1)^j
w[a_1|\cdots|a_ja_{j+1}|\cdots|a_q]\\
&+(-1)^qa_qw[a_1|\cdots|a_{q-1}].
\end{aligned}
\tag{7}
\]

Let \(\mathcal T\) be the part of \(\mathcal B(U(\mathfrak g),\mathsf M)\) with exactly one physical dual color, including its coefficient position. Define

\[
\mathcal Q_q=
\mathcal B_q(\mathsf A,\mathsf M_1)
\oplus\mathcal B_{q-1}(\mathsf A,\mathsf V),
\]
\[
\boxed{d_{\mathcal Q}(x,y)=(\beta x+\mu y,-\beta y).}
\tag{8}
\]

Here \(\mu\) acts coefficientwise on the ordinary bar. The following formula is an actual chain projection \(\mathcal R:\mathcal T\to\mathcal Q\):

* On a color-one coefficient with only ordinary bar entries, it is the identity into the first summand.
* On a color-zero coefficient, it vanishes unless the unique \(\mathsf N\)-entry is last.
* On that last-entry term, it is

\[
\boxed{
\mathcal R_q\bigl(m[a_1|\cdots|a_{q-1}|k\otimes a]\bigr)
=\bigl(0,(-1)^q(k\otimes am)[a_1|\cdots|a_{q-1}]\bigr).
}
\tag{9}
\]

All bar entries preceding the displayed \(\mathsf N\)-entry are ordinary. Formula (9) is compatible with normalization and scalar balancing.

The differential check is direct. If the dual entry is not last, the two faces that can move it to the last position cancel after applying (9), by \((aa')m=a(a'm)\). If it is last, the preceding ordinary faces give the negative module-bar differential with the diagonal action in (3). Its final action on the coefficient is exactly \(\mu\), with sign \((-1)^q\). These are the two components of (8).

For example,

\[
\mathcal R_1(m[k\otimes a])=-(k\otimes am),
\qquad
\beta(m[k\otimes a])=-(k\otimes a)m=-\mu(k\otimes am),
\tag{10}
\]

which verifies the degree-one action face without setting it to zero.

## A finite integral inverse construction

The projection (9) is a chain homotopy equivalence. The proof supplies a finite algorithm for lifting fillers.

For a term with its dual entry in position \(l+1\), write the factors following it as the regular right-module bar

\[
\mathfrak k\otimes_S
\bigl(\mathsf A\otimes_S\overline{\mathsf A}^{\otimes r}
\otimes_S\mathsf M_0\bigr),
\qquad l+r=q-1.
\tag{11}
\]

The bracketed complex contracts onto \(\mathsf M_0\) by multiplication of its first \(\mathsf A\)-factor on the last module. Its standard extra-unit homotopy is

\[
a_0[a_1|\cdots|a_r]\otimes m
\longmapsto
1[\overline a_0|a_1|\cdots|a_r]\otimes m,
\qquad \overline a_0=a_0-\varepsilon(a_0)1.
\tag{12}
\]

Tensoring this literal contraction with \(\mathfrak k\) and with the ordinary prefix retains the identity, regardless of coefficient flatness.

Let \(d_0\) consist of these tail boundaries, with their actual sign \((-1)^{l+1}\), and let \(h_0\) be (12) with that same sign. The initial inclusion \(\mathcal I_0\) sends the first summand of (8) to itself and sends

\[
(k\otimes m)[a_1|\cdots|a_{q-1}]
\longmapsto
(-1)^qm[a_1|\cdots|a_{q-1}|k\otimes1].
\tag{13}
\]

Then

\[
d_0h_0+h_0d_0=1-\mathcal I_0\mathcal R.
\tag{14}
\]

The remaining boundary \(\delta=\beta-d_0\) decreases the ordinary prefix length, or maps the final dual action into the color-one coefficient summand. Count a dual-entry word with prefix length \(l\) by \(l+1\), and a color-one coefficient word by its ordinary bar length. The operator \(\delta\) decreases this count, while \(h_0\) preserves it. Therefore the following geometric series are finite on every chain:

\[
\boxed{
\mathcal I=(1+h_0\delta)^{-1}\mathcal I_0,
\qquad
\mathcal H=h_0(1+\delta h_0)^{-1}.
}
\tag{15}
\]

Moreover \(\mathcal R\delta h_0=0\): the homotopy creates a nonempty tail, and the remaining prefix faces cannot remove it; the dual coefficient-action face is then absent. Thus the transferred projection remains exactly (9), and the transferred differential is \(\mathcal R\delta\mathcal I_0\), exactly (8). Expanding (14) proves

\[
\boxed{
\beta\mathcal I=\mathcal I d_{\mathcal Q},\quad
\mathcal R\mathcal I=1,\quad
\beta\mathcal H+\mathcal H\beta=1-\mathcal I\mathcal R.
}
\tag{16}
\]

This verifies the equivalence at the chain level. For a cycle \(z\in\mathcal T\), any solution \(d_{\mathcal Q}w=\mathcal Rz\) gives the actual filler

\[
\boxed{r=\mathcal Iw+\mathcal Hz,\qquad \beta r=z.}
\tag{17}
\]

Every coefficient of (17) is a finite word in genuine allowed currents and their actual actions.

## The lift-change cycle has two precise obstructions

Use the horizontal old current \(O_c\), scalar current \(E_d\), and vacuum coefficient \(\mathfrak v\) from [the horizontal primitive](horizontal-old-current-primitive.md). If \(c\in C\), then

\[
O_c\mathfrak v=0,\qquad E_d\mathfrak v=0,
\qquad [E_d,O_c]=0.
\tag{18}
\]

The first equality uses the main quotient and the actual regular auxiliary vacuum action. It does not identify the integrated label \(O_c\) with zero.

The module-bar lift-change cycle is

\[
q_0(c)=\mathfrak v[E_d|O_c]-\mathfrak v[O_c|E_d].
\]

Formula (9) gives its exact image:

\[
\boxed{
\mathcal Rq_0(c)=(0,\zeta_c),
\qquad
\zeta_c=(O_c\otimes\mathfrak v)[E_d]
\in\mathcal B_1(\mathsf A,\mathsf V).
}
\tag{19}
\]

Both \(\beta\zeta_c=0\) and \(\mu\zeta_c=0\) hold. The former retains the central label \(E_d\); the latter is only its specified coefficient action.

Consequently an actual degree-three filler exists exactly when there are finite chains

\[
y\in\mathcal B_2(\mathsf A,\mathsf V),\qquad
x\in\mathcal B_3(\mathsf A,\mathsf M_1)
\]

with

\[
\boxed{\beta y=-\zeta_c,\qquad \beta x=-\mu y.}
\tag{20}
\]

The construction (17) then gives a filler of \(q_0(c)\), and the established Hopf section gives a filler of \(p_0(c)\) in the actual one-coefficient Hochschild bar. Conversely the Hopf retraction and (9) send every such Hochschild filler to a solution of (20). Hence (20) is an exact reduction of the requested equation \(br(c)=p_0(c)\), not merely a sufficient Chevalley condition.

There are two successive obstruction classes. First,

\[
[\zeta_c]\in H_1\mathcal B(\mathsf A,\mathsf V)
\tag{21}
\]

must vanish. After choosing \(y\) with \(\beta y=-\zeta_c\), the second obstruction is

\[
\boxed{
[\mu y]\ \bmod\
\mu_*H_2\mathcal B(\mathsf A,\mathsf V)
\quad\text{in}\quad
\frac{H_2\mathcal B(\mathsf A,\mathsf M_1)}
{\mu_*H_2\mathcal B(\mathsf A,\mathsf V)}.
}
\tag{22}
\]

Changing \(y\) by a cycle changes its image by precisely the displayed denominator. No claim that either class is nonzero for the full current algebra is made.

## The absolute endpoint has a different action criterion

The endpoint \(z_\sigma\) retracts to

\[
\xi_\sigma=-i_1(\bar v)[D_{d\mathbf1}],
\]

which has its dual color in the coefficient, rather than in a current entry. Therefore its image in (8) is

\[
\boxed{(\xi_\sigma,0).}
\tag{23}
\]

It is a boundary exactly when there are

\[
x\in\mathcal B_2(\mathsf A,\mathsf M_1),\qquad
y\in\mathcal B_1(\mathsf A,\mathsf V)
\]

such that

\[
\boxed{\beta y=0,\qquad
\xi_\sigma=\beta x+\mu y.}
\tag{24}
\]

Equivalently,

\[
\boxed{
[\xi_\sigma]\in
\operatorname{im}\bigl(
\mu_*:H_1\mathcal B(\mathsf A,\mathsf V)
\longrightarrow H_1\mathcal B(\mathsf A,\mathsf M_1)
\bigr).
}
\tag{25}
\]

Thus the missing ordinary endpoint filling is exactly an action transgression from integrated dual currents. The lift-change problem (20) instead starts in the shifted source of that same action cone and has the further compatibility (22). Their different placements are retained.

The original old source has only \(I\)-labels. On its physical color-one part it maps into the first summand of (8), by its actual coefficient inclusion and auxiliary vacuum insertion. It does not acquire an integrated-dual summand merely because the new complex has one. The formulas above are natural for those actual inclusions, so the old component can be kept in the relative cones throughout.

## A concrete family of allowed degree-three relations

There is a useful direct current formula inside this reduction. Let \(\mathfrak k_C^{\mathrm{old}}\) be the old integrated dual-\(C\) currents, let \(m\) lie in the old main coefficient with auxiliary vacuum, and let \(a\) be an ordinary old \(I\)-current. Then \(\mathfrak k_C^{\mathrm{old}}\) annihilates that coefficient submodule, and \(E_d\) is central and acts by zero.

Write

\[
A_2(m;e,k)=m[e|k]-m[k|e],
\]

and let \(\operatorname{Alt}_3(m;e,a,k)\) be the signed sum of the six bars obtained by permuting the three displayed current entries. A direct use of (7) gives

\[
\boxed{
\beta\bigl(\operatorname{Alt}_3(m;E_d,a,k)\bigr)
=A_2(am;E_d,k)+A_2(m;E_d,[a,k]).
}
\tag{26}
\]

Thus the associated degree-two classes factor through the actual diagonal ordinary-current coinvariants of
\(\mathfrak k_C^{\mathrm{old}}\otimes\mathsf M_{\mathrm{old},0}\).
An explicit finite expression

\[
O_c\otimes\mathfrak v
=\sum_j\bigl([a_j,k_j]\otimes m_j+k_j\otimes a_jm_j\bigr)
\tag{27}
\]

therefore yields the explicit filler \(\sum_j\operatorname{Alt}_3(m_j;E_d,a_j,k_j)\). This is a usable sufficient construction with actual labels. It neither asserts (27) universally nor replaces the full criterion (20) by coinvariants: the full complex permits the actual auxiliary dual action recorded in \(\mu\).

The [native three-field collision relation](old-collision-lift-transgression.md) fills a \(d\)-multiple of the lift cycle using a scalar state-product face. That is additional collision data, not automatically a word \(r\) in this ordinary current bar. The action cone records exactly what an ordinary-bar image of that collision would have to solve.

The new result is the finite integral reduction (9), (15)–(17), with the distinct exact criteria (20) and (24). It retains the integrated dual-\(C\) label, the auxiliary \(\epsilon U\)-coefficient, the old source, and the source degree of the lift period. A linear family of solutions on the actual coefficient resolution, together with its prescribed cyclic and root homotopies, remains necessary for descent; solving individual scalar or operator images is not that family.
