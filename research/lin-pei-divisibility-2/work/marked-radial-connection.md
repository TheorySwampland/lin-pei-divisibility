# The marked radial Ward connection

Status: explicit retained-mark coordinates, an integral genus connection on the resolved \(I_r\) current lattice, exact marked-point transport, and their commuting two-stage construction through order \(r=3,4\). The non-diagonal translation term is retained rather than removed by an invalid coordinate change. Cyclic identity-reselection and the norm comparison are separate. Written 2026-10-23.

## The retained coordinate

Accept the active-cycle normalization and the Tate Euler connection already constructed in [global plumbing comparison](global-plumbing-comparison.md) and [the Tate Euler lift](tate-global-euler-lift.md). Write

\[
t_i=a_i(\lambda)q,\qquad
P_0=1,\quad P_j=t_1\cdots t_j,\quad
S_j=\sum_{\nu=0}^{j-1}P_\nu,\qquad
Q=P_r=A_r(\lambda)q^r.
\tag{1}
\]

The shape coefficients in use are units. On component \(i\), the original coordinate \(z_i\) has outgoing, incoming, and retained branches at \(1,\infty,0\). Put

\[
c=\frac{1-Q}{S_r}.
\]

The normalized multiplicative Tate coordinate and retained point are

\[
z=p_i-cP_{i-1}z_i,
\qquad
p_i=1-cS_{i-1}.
\tag{2}
\]

In particular \(p_1=1\). There are integral units \(U_i\equiv1\pmod q\) such that

\[
p_i=P_{i-1}U_i.
\tag{3}
\]

Indeed,
\[
S_r-(1-Q)S_{i-1}
=\sum_{\nu=i-1}^{r-1}P_\nu
+Q\sum_{\nu=0}^{i-2}P_\nu,
\]
and division by \(P_{i-1}\) leaves a power series with constant term one.

The centered multiplicative coordinate at \(p_i\) is

\[
u_i=\frac z{p_i}-1=\beta_i z_i,
\qquad
\beta_i=-\frac{cP_{i-1}}{p_i}=-\frac c{U_i}.
\tag{4}
\]

Thus its conversion to the original component coordinate is an actual unit scaling, with \(\beta_i\equiv-1\pmod q\). No unit translation of an algebraic state is required for this coordinate comparison.

Let \(H_i=L_0^{(i)}\), \(T_i=L_{-1}^{(i)}\), \(K_i=H_i+T_i\), and \(D_q=q\partial_q\). Set

\[
k_i=i-1,\qquad
\alpha_i=D_q\log p_i=k_i+D_q\log U_i.
\tag{5}
\]

The shape factor in \(P_{i-1}\) is held fixed by \(D_q\).

## The actual marked radial operator

Use the global Tate lift with its pole at \(p_1=1\). At mark \(i\), define

\[
F_i(u_i,Q,p_i)
=(1+u_i)Z\bigl(p_i(1+u_i),Q\bigr),
\qquad
A_i=\operatorname{Res}_{u_i=0}
F_iY_i(\omega,u_i)\,du_i.
\tag{6}
\]

Since the base derivative moves both the point and its centered coordinate, the radial connection is

\[
\boxed{
\nabla_{\mathrm{rad}}
=D_q+\sum_i\alpha_iK_i+r\sum_i A_i.
}
\tag{7}
\]

Indeed, \(D_qu_i=-\alpha_i(1+u_i)\), while the vertical part of the ramified Tate lift contributes \(-r(1+u_i)Z\partial_{u_i}\). The negative of this local vector coefficient supplies the state correction in (7).

For \(0<k_i<r\), every coefficient of \(Z(p_i(1+u_i),Q)\) is integral and has positive \(q\)-valuation. More precisely, with \(p_i=q^{k_i}v_i\) and \(v_i\) a unit,

\[
Z\bigl(q^{k_i}v_i(1+u),A_rq^r\bigr)
\in q^{\min(k_i,r-k_i)}R_{\mathrm{shape}}[[q,u]].
\tag{8}
\]

This follows from the three kinds of exponents \(k_is\), \((rj+k_i)s\), and \((rj-k_i)s\), with \(j\geq1\). Negative powers of \(1+u\) have integral binomial expansions. The same assertion holds after any number of \(D_Q\)-derivatives with the \(p_i\) held fixed. At \(p_1=1\), the accepted integral Laurent expansion supplies the single external pole.

In original coordinates \(z_i\), conjugate by the unit scaling \(\prod_i\beta_i^{H_i}\). The non-\(Z\) part becomes

\[
D_q+\sum_i
\left(
(k_i+b)H_i+\frac{\alpha_i}{\beta_i}T_i
\right),
\qquad
b=D_q\log c.
\tag{9}
\]

All coefficients are integral. At \(q=0\), the correction at \(i>1\) is \(k_i(H_i-T_i)\).

This explains a limit of the proposed diagonal form. In \(u_i\)-coordinates the leading vector field is \(k_i(1+u_i)\partial_{u_i}\). When \(k_i\) is nonzero modulo the residue characteristic, its value at the mark is nonzero. A centered invertible coordinate change preserves that property, whereas \(H_i\) alone corresponds to a vector field vanishing at the mark. Therefore a centered coordinate gauge cannot in general turn (7) into \(D_q+H_{\mathrm{diag}}+rA\). Using \(e^{T_i}\) as an algebraic change of basis would not repair this: it is not defined on the finite-support state module.

## A regular genus variation on the resolved cycle

For the genus step, enlarge the base and write

\[
Q=a q^r
\tag{10}
\]

with \(a\) a unit. Hold \(q\) and the marked multiplicative positions fixed while differentiating \(a\). Then \(D_a=a\partial_a\) is the required \(D_Q\), and there is no division by \(r\).

The global pointed Tate connection is

\[
\nabla_Q=D_a+\sum_iA_i.
\tag{11}
\]

Its external coefficients are integral by (8). To prove preservation of the new semistable current lattice, rather than merely its smooth restriction, use the \(I_r\) node charts

\[
z=q^j x,\qquad
w=a q^{r-j-1}y,\qquad
xy=q,\qquad 0\leq j<r.
\tag{12}
\]

Shape units can be absorbed into the branch coordinates. The old node coefficient pulls back to

\[
Z_j=Z_B\bigl(q^jx,a q^{r-j-1}y\bigr),
\tag{13}
\]

which is regular on the corresponding node open. Its regularity also follows monomialwise from the expansion of \(Z_B\); both exponents \(j\) and \(r-j-1\) are nonnegative.

The ordinary coordinate for this chart is \(x\), not the old \(z\). Since \(q^j\) is fixed during \(D_a\), the ordinary Virasoro coefficient is exactly

\[
F_x=xZ_j.
\]

Now pass directly to the new standard logarithmic state frame \(x^{L_0}\). Put \(\delta_j=x\partial_x-y\partial_y\). The state and current operators are

\[
\boxed{
P_\ell^{(j)}
=D_a-Z_j\delta_j
+(\delta_jZ_j)(L_0-\ell)
+\sum_{m\geq2}
\binom{\delta_j+1}{m}(Z_j)L_{m-1},
\quad \ell=0,1.
}
\tag{14}
\]

The binomial operator acts on \(x^by^c\) by the integer \(\binom{b-c+1}{m}\). Hence every coefficient is regular and integral. There is no term \(q^{-j}L_m\): the ordinary scaling is performed before choosing the new logarithmic frame.

Exactly as for the explicit node formula,

\[
P_1^{(j)}(\delta_j+T+L_0)
=(\delta_j+T+L_0)P_0^{(j)}.
\tag{15}
\]

Thus (14) preserves the actual standard current lattice at every new node. This proves the needed statement directly; it does not identify that lattice with a saturation of a pulled-back one-gon lattice without calculation.

At the final wrap one may use \(y'=ay\), so \(xy'=aq\). The base lift is specified by

\[
\widetilde D_a(a)=a,\qquad
\widetilde D_a(y')=y',\qquad
\widetilde D_a(x)=\widetilde D_a(q)=0.
\]

It commutes with \(x\partial_x-y'\partial_{y'}\), and the same formula and relation proof apply. Unit coordinate changes on overlaps are integral; the ordinary-coordinate formulas in (14) give their compatibility.

Consequently (11) preserves global regular-current Ward relations on the semistable \(I_r\) model with its retained marks. No flatness or integral sewing isomorphism is used.

## Exact transport of a marked point

Temporarily treat the retained positions \(x_i\), \(i>1\), as independent pointed-Tate parameters, while \(x_1=1\) stays fixed. In the local coordinate \(u_i=z/x_i-1\), their connections are

\[
\nabla_i=x_i\partial_{x_i}+K_i.
\tag{16}
\]

For a formal unit \(a_i\equiv1\pmod\epsilon\), their transport is the explicit semilinear operator

\[
\mathcal M_{\mathbf a}
=
\left(\bigotimes_i
e^{(a_i-1)T_i}a_i^{H_i}\right)
U_{\mathbf a},
\qquad
U_{\mathbf a}:x_i\longmapsto a_ix_i.
\tag{17}
\]

This fixes the direction convention: the substitution in the parameters is followed by the displayed positive translation and scaling on states.

The operator is integral coefficientwise in \(\epsilon\), using divided translations. Its covariance can be checked on a homogeneous current of weight \(h\). Before the state operation, its local coefficient is

\[
(a_ix_i)^{1-h}
f\bigl(a_ix_i(1+u_i)\bigr).
\]

Conjugation transforms its field to \(a_i^hY(a,a_i(1+u_i)-1)\). Changing the residue variable to \(v_i=a_i(1+u_i)-1\) returns the coefficient to

\[
x_i^{1-h}f\bigl(x_i(1+v_i)\bigr).
\]

This proves the exact current-image covariance, and therefore preservation of the global Ward relation submodule. Translated poles are expanded in the formal parameter; each coefficient remains regular away from the same marked divisor. This is an actual moving-point transport, rather than an assertion that an arbitrary module gauge preserves Ward relations.

For the radial path \(q\mapsto uq\), \(u=1+\epsilon\), use

\[
a_i(u,q)=\frac{p_i(uq)}{p_i(q)}
=u^{k_i}\frac{U_i(uq)}{U_i(q)}.
\tag{18}
\]

The ratio is an integral unit and equals one modulo \(\epsilon\). It has the same \(q\)-valuation at both endpoints. Thus every mark stays on its designated component of the semistable cycle and away from its two attaching nodes. Different retained marks lie on different components of the central fibre, so the formal motion does not create a collision. Formula (4) transfers this transport to the original component coordinates by actual unit scalings.

## Commutation with the genus direction

The genus and marked-point connections commute exactly in this trivialization:

\[
[\nabla_i,\nabla_Q]=0,\qquad
[\nabla_i,\nabla_j]=0.
\tag{19}
\]

For the first identity, only \(A_i\) contributes. With \(c(u)=1+u\),

\[
x_i\partial_{x_i}F_i
=x_i(1+u)^2Z'\bigl(x_i(1+u),Q\bigr).
\]

The Virasoro commutator is

\[
[\operatorname{Vir}(c),\operatorname{Vir}(F_i)]
=\operatorname{Vir}\bigl(F_i-(1+u)F_i'\bigr)
=-\operatorname{Vir}\bigl(x_i\partial_{x_i}F_i\bigr).
\tag{20}
\]

The central term is zero because \(c'''=0\). This proves (19), with all nonprimary and central effects of the genus operator already retained in its definition.

Thus genus transport with the marks fixed and subsequent marked-point transport describe the pullback connection along the same endpoint path. Their first-order operator is exactly (7); they are not two unrelated changes of coefficients.

## The selected finite-order transport

Take \(r=3\) over the three-primary DVR or \(r=4\) over the dyadic DVR. Use the arithmetic fact that

\[
\binom{rX}{j}\in R[X]\qquad(0\leq j\leq r).
\tag{21}
\]

It gives the genus transport through order \(r\),

\[
\mathcal B_u
=\sum_{j=0}^r
\epsilon^j\binom{r\nabla_Q}{j}
\pmod{\epsilon^{r+1}},
\qquad Q\longmapsto u^rQ,
\tag{22}
\]

with the \(x_i\) held fixed. Each coefficient is an integral polynomial in an operator already proved to preserve the actual semistable global Ward submodule. The same construction applies to its global current derivative. Therefore (22) is a semilinear transport of the actual quotient, with no cancellation of \(j!\) in a torsion quotient.

Compose (22) with (17), using (18), and pull back the universal parameter family along (1)–(3). The genus stage leaves the \(q\)-valuations of all \(x_i\) unchanged; the mark stage multiplies their component positions by formal units. Both stages are therefore defined on the resolved family described above.

The commutation (19) makes this composition the order-\(r\) jet of the radial connection. Over the fraction field its coefficient is \(\binom{\nabla_{\mathrm{rad}}}{j}\). The composition supplies that coefficient integrally and shows that it preserves the actual global Ward relation submodule for \(j\leq r\). This establishes the selected divided Ward operation without asserting a full divided Tate connection.

On the sector with vacuum states at all retained marks, the marked-point factor acts as the identity, since \(T_i\mathbf1=H_i\mathbf1=0\). For \(i>1\), \(F_i\) is regular at the mark, so its Virasoro operator also annihilates that vacuum. Genus iterates can create states at the fixed identity mark, but leave every other retained factor in the vacuum. Thus the two-stage construction reduces to the ramified genus transport on that sector while retaining all marked-family data in its definition.

## Divided global translation on the vacuum-generated sector

There is an exact current presentation that removes the remaining simultaneous-translation ambiguity on the sector used by the selected insertion. It does not assert triviality on the whole colored module tensor product.

At each retained mark choose a vacuum-like vector \(v_i\) and an integral \(M\)-module map

\[
\iota_i:M\longrightarrow E_i,\qquad
\iota_i(\mathbf1)=v_i.
\]

For \(E_i=M\), use the identity map. For \(E_i=N\), use the invariant-form inclusion and the dual vacuum. Only its image \(\iota_i(M)\) is used; no surjectivity onto \(N\) is assumed. Creation gives

\[
Y_{E_i}(a,u_i)v_i
=\sum_{\ell\geq0}u_i^\ell T_i^{(\ell)}\iota_i(a).
\tag{23}
\]

Fix a distinguished mark \(s\), and let \(\mathcal V_s\) be the submodule of external tensors whose \(s\)-th entry lies in \(\iota_s(M)\) and whose other entries are \(v_i\). Write \(\delta=z\partial_z\) on the multiplicative cover. For \(j\geq1\), the function

\[
f_{j,s}(z,Q)
=\binom{\delta}{j}Z(z/p_s,Q)
\tag{24}
\]

is integral and elliptic: its deck difference is zero because \(\binom{\delta}{j}\) kills the constant quasiperiod. It has poles only at the distinguished mark and is regular at the semistable nodes. To see the latter for a mark on any component, cyclically reindex the \(I_r\) charts and reduce the exponent of \(z/p_s\) into the range \(0,\ldots,r-1\) by a deck shift. Such a shift changes \(Z\) only by an integer constant, annihilated in (24). The regular node expansion and its integral binomial-\(\delta\) derivatives then apply.

Use the logarithmic state frame for a homogeneous \(a\in M_h\). The corresponding global current is represented, in the coordinate \(\zeta=z/p_s\), by

\[
a\,\zeta^{h-1}f_{j,s}\,d\zeta.
\]

This notation includes the ordinary state-frame transformation: logarithmic state frames are unchanged by multiplicative coordinate scaling, so no factor \(p_s^{-h}\) is introduced into the integral state lattice.

At the distinguished mark, \(u_s=\zeta-1\). The principal part of (24) is exactly

\[
(-1)^j\frac{(1+u_s)^j}{u_s^{j+1}}.
\tag{25}
\]

Indeed, it is the coefficient of \(\epsilon^j\) in
\[
\frac{(1+\epsilon)(1+u_s)}
{(1+\epsilon)(1+u_s)-1};
\]
the positive-\(Q\) part of \(Z\) is regular at \(u_s=0\). All other marked-point expansions of the current are regular, so their nonnegative modes annihilate the corresponding vacuum-like vectors.

Apply this global current to the tensor of all \(v_i\). By (23)–(25), its sole nonzero contribution is

\[
(-1)^j
\sum_{\ell=0}^j
\binom{h+j-1}{j-\ell}
T_s^{(\ell)}\iota_s(a)
\otimes\!\bigotimes_{i\ne s}v_i
\in I,
\tag{26}
\]

where \(I\) is the actual global Ward relation submodule. Put \(K_s=H_s+T_s\). The integral operator identity

\[
\binom{K_s+j-1}{j}\iota_s(a)
=
\sum_{\ell=0}^j
\binom{h+j-1}{j-\ell}
T_s^{(\ell)}\iota_s(a)
\tag{27}
\]

identifies (26). It follows inductively that

\[
\boxed{
\binom{K_s}{j}\mathcal V_s\subseteq I
\qquad(j\geq1).
}
\tag{28}
\]

For the induction, use
\[
\binom{K_s+j-1}{j}
=\sum_{\ell=1}^j
\binom{j-1}{j-\ell}\binom{K_s}{\ell}.
\]
The top coefficient is one. This argument includes \(h=0\): then \(a\) is a multiple of the vacuum, and (26) is zero because \(\binom{j-1}{j}=0\) and positive divided translations annihilate the vacuum.

For every formal unit \(b=1+\eta\),

\[
e^{(b-1)T_s}b^{H_s}
=\sum_{j\geq0}(b-1)^j\binom{K_s}{j}.
\tag{29}
\]

Both sides have the same integral finite coefficient formula
\(\sum_{\ell\leq j}T_s^{(\ell)}\binom{H_s}{j-\ell}\). Thus the formal translation and scaling in (29) acts as the identity modulo \(I\) on \(\mathcal V_s\). The simultaneous state operator
\[
\bigotimes_i e^{(b-1)T_i}b^{H_i}
\]
has the same property, since every other factor fixes \(v_i\).

This addresses changes of the distinguished Tate identity in a precise scope. Reselecting \(p_s\) uses \(\zeta=z/p_s\); the centered coordinates at all retained points satisfy

\[
\frac{\zeta}{p_i/p_s}-1=\frac z{p_i}-1=u_i.
\tag{30}
\]

Deck representatives may be changed on the two sides together, leaving the centered coordinates unchanged. Unit transformations to the original component coordinates are those already recorded in (4). After making this actual coordinate identification, if two finite-jet constructions differ by a simultaneous formal multiplicative translation \(b(\epsilon)\equiv1\pmod\epsilon\), their difference is a Ward relation on each \(\mathcal V_s\), by (28)–(29).

The selected genus jets of the vacuum tensor lie in \(\mathcal V_s\) for their chosen distinguished identity: every other marked Virasoro coefficient is regular and kills its vacuum-like factor. Therefore this lemma removes the divided global-translation ambiguity on those selected vacuum-generated outputs, and on sums of their cyclicly relabelled sectors. It does not prove that the same formal group acts trivially on arbitrary inputs in \(E_1\otimes\cdots\otimes E_r\).


## Selected cyclic comparison

For the selected all-vacuum source, the change of distinguished identity can now be compared completely. Let

\[
X_s=D_Q+\sum_i
\operatorname{Res}_{u_i=0}
(1+u_i)Z\bigl(p_i(1+u_i)/p_s,Q\bigr)
Y_i(\omega,u_i)\,du_i
\]

be the genus connection whose pole is at mark \(s\), with the multiplicative positions held fixed in this genus direction. For two choices \(s,t\),

\[
\boxed{
X_s-X_t
=\rho\!\left(
\omega\,z\,[Z(z/p_s,Q)-Z(z/p_t,Q)]\,dz
\right).
}
\tag{31}
\]

The coefficient in brackets is elliptic because its two quasiperiods cancel. It is integral and regular at every \(I_r\) node by the same reindexing and expansion used for (24), and its poles occur only at the retained marks \(s,t\). Thus (31) is an actual global Ward current. Both \(X_s\) and \(X_t\) preserve the Ward submodule, so their induced operators on the quotient are equal.

The genus jet
\[
B_u(X_s)=\sum_{j=0}^r\epsilon^j\binom{rX_s}{j}
\]
is an \(R\)-polynomial operator through the selected order. Hence, on the vacuum tensor \(\mathbf v=\bigotimes_i v_i\),

\[
[B_u(X_s)\mathbf v]=[B_u(X_t)\mathbf v].
\tag{32}
\]

Every iterate on the left lies in \(\mathcal V_s\), and its coefficients depend only on \(Q\): all other local Virasoro coefficients are regular and annihilate their vacuum factors. In the reselected coordinate \(z/p_s\), the active identity is fixed, so the marked-point stage fixes this output. If one instead performs that stage in the original absolute coordinate, its active-point factor may be nontrivial on the state module, but (28)–(29) show that it is trivial modulo Ward relations. Thus the full selected radial jet has the class (32), independently of the distinguished identity.

There is one further coordinate detail when reordering the components. Resetting a retained point's deck representative can multiply its position by \(Q^m\). The genus direction holding the new positions fixed then differs by integral multiples of the marked-point connections \(\nabla_i\). The active identity has no such change. The other \(\nabla_i\) annihilate the vacuum and all genus iterates, and commute with the genus connection by (19). Consequently these deck resets also leave (32) unchanged.

For the actual cyclic relabelling of the marked cycle, \(Q\) is invariant and the radial base change \(q\mapsto uq\) commutes with the cyclic action. The centered coordinates transform by the exact identity (30), together with their specified component unit changes. Equations (31)–(32) and the sector translation lemma therefore give

\[
g\,[\mathcal T_u(\mathbf v)]
=[\mathcal T_u(g\mathbf v)]
\pmod{\epsilon^{r+1}},
\tag{33}
\]

for the selected all-vacuum source and its vacuum-generated outputs. This assertion uses the specified cyclic relabelling of those factors; it does not identify all of \(M\) with \(N\).

Thus the selected vacuum-source finite jet has the required cyclic compatibility. The statement is narrower than equivariance of the full transport on arbitrary colored inputs, and it does not assert that its boundary class is a norm.


## Scope

The direct form \(D_q+H_{\mathrm{diag}}+rA\) is generally unavailable by a centered coordinate gauge. The concrete replacement is the commuting genus and marked-point transport above. It gives a selected integral radial divided operation on the specified semistable marked-family Ward model.

This construction starts with the chosen identity \(p_1=1\). Equations (24)–(33) remove the identity-choice and simultaneous divided global-translation ambiguity on the selected vacuum-generated outputs, and establish their cyclic compatibility under the specified relabelling. They do not prove equivariance of the full transport on arbitrary colored inputs. Nor do they identify the fixed-direction boundary class or make the selected class a cyclic norm.
