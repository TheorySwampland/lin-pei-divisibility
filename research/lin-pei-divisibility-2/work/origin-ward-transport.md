# Origin Ward transport

Status: an actual extra point of the retained marked Tate curve realizes the affine moving-origin action. Its integral simple-pole functions provide a finite induced carrier and a proper two-step principal-part complex. Vacuum insertion puts that construction in the actual global Ward quotient. The two-step connecting map returns the selected class with coefficient unchanged; it does not prove its vanishing. Written 2026-10-23.

## Scope

The [entry](../ENTRY.md) was read in full. The integral VOA model \(M\), its actual module dual \(N\), the [global Tate connection](tate-global-euler-lift.md), and the [selected cyclic Ward transport](cyclic-global-transport.md) are accepted inputs. This note constructs the additional moving origin and its finite pushforward. It does not revisit the accepted selected transport or assert a propagation-of-vacua isomorphism over the integral base.

Let \(S\) be the shape ring completed in the radial parameter \(q\). The actual active parameters are
\[
(t_1,\ldots,t_r)=
\begin{cases}
(q,(\lambda-1)q,-\lambda q),&r=3,\\
(q,\lambda q,-q,-\lambda q),&r=4.
\end{cases}
\tag{1}
\]
Thus \(\sum_i t_i=0\). For \(r=3\), \(\lambda\) and \(\lambda-1\) are units. For \(r=4\), only \(\lambda\) must be inverted; the divisor \(\lambda^2-1=0\) is retained. Put \(Q=\prod_i t_i\).

Write \(\pi:C\to\operatorname{Spf}S\) for the proper semistable \(I_r\) Tate family obtained in the accepted plumbing comparison. Its retained sections are denoted \(P_i\), with Tate representatives \(p_i\), and \(D=\sum_iP_i\). These sections remain disjoint at the retained shape divisor. All statements about functions on \(C\) use the proper semistable model, not only the smooth Tate generic fiber.

## Exact marked coordinate action

Define
\[
P_0=1,\qquad P_j=\prod_{k=1}^j t_k,\qquad
S_j=\sum_{k=0}^{j-1}P_k,\qquad
c=\frac{1-Q}{S_r},
\]
\[
p_i=1-cS_{i-1},\qquad 1\leq i\leq r+1.
\tag{2}
\]
Here \(S_0=0\), \(p_1=1\), and \(p_{r+1}=Q\). Moreover
\[
p_i=P_{i-1}U_i,\qquad U_i\in 1+qS.
\tag{3}
\]
The same positions can be written \(p_i=q^{i-1}\widetilde U_i\), with \(\widetilde U_i\) a unit. The distinction retains the actual leading shape factors.

Let \(g\) cyclically permute the active parameters. Directly from (2), with the first identity used for \(0\leq j<r\) and the second for \(0\leq j\leq r\),
\[
gP_j=\frac{P_{j+1}}{t_1},\qquad
gS_j=\frac{S_{j+1}-1}{t_1},
\]
\[
p_2=\frac{S_r-1+Q}{S_r},\qquad
gc=\frac{t_1c}{p_2},\qquad
gp_i=\frac{p_{i+1}}{p_2}.
\tag{4}
\]
Consequently an additional actual origin point with Tate coordinate \(a\) transforms by \(ga=a/p_2\). These are exact formulas, including the units in (3).

Use the integral Tate kernel
\[
Z(z,Q)=\frac{z}{z-1}
-\sum_{s\geq1}\frac{Q^s}{1-Q^s}(z^s-z^{-s}),
\qquad
Z(Qz,Q)=Z(z,Q)-1,
\tag{5}
\]
whose proper node expansions were established in the global Tate connection. Set \(Z_i(a)=Z(a/p_i,Q)\). Equation (4) gives
\[
gZ_i=Z_{i+1}\quad(i<r),\qquad
gZ_r=Z_1+1.
\tag{6}
\]

The function
\[
\tau(a)=\sum_{i=1}^r t_iZ_i(a)
\tag{7}
\]
is elliptic because the coefficients sum to zero. Equations (1) and (6) imply
\[
g\tau=\tau+t_1.
\tag{8}
\]
Thus substitution \(t\mapsto\tau(a)\) realizes the scalar affine action of the [old moving-origin complex](tate-ope-differential.md) on the actual marked curve.

Write \(t_i=q\epsilon_i\) and \(\tau=q\Theta\). With the old \(x=q,\ y=\lambda q\), its trace-one polynomials become
\[
u_3(\tau)=\frac{\Theta^2}{\lambda},
\qquad
u_4(\tau)=-\frac{\Theta^3}{\lambda(1+\lambda)}.
\tag{9}
\]
The radial negative powers cancel. The second expression still has its literal shape pole at \(\lambda=-1\): in \(v_1=a/p_1-1\), the principal part of \(\Theta\) is \(v_1^{-1}\). This polynomial pole is computed separately in [the origin boundary extension](origin-boundary-extension.md).

Equations (7)–(9) give a scalar semilinear chain map for the cyclic Tate differential. They do not identify the full state-valued old gauge \(E(t)\mu_r\) with a translation on the Tate curve. Such an identification on arbitrary colored inputs would require an additional comparison.

## A simple-pole integral primitive

Define
\[
f_i=
\begin{cases}
Z_{i+1}-Z_i,&i<r,\\
Z_1+1-Z_r,&i=r.
\end{cases}
\tag{10}
\]
Then
\[
gf_i=f_{i+1},\qquad
\sum_i f_i=1,\qquad N_rf_1=1.
\tag{11}
\]
Each \(f_i\) is elliptic, with simple poles only at the two adjacent retained marks.

These functions are integral and regular at every semistable node, including the retained shape divisor. To see the regularity directly, write \(a=q^jx\) on a chart \(xy=q\) and \(p_s=q^{k_s}\widetilde U_s\). If \(j\geq k_s\), both \(a/p_s\) and \(Q/(a/p_s)\) have regular node expressions. If \(j<k_s\), use
\[
Z(\zeta,Q)=1-Z(\zeta^{-1},Q),\qquad
\zeta^{-1}=q^{k_s-j-1}\widetilde U_s y.
\tag{12}
\]
The expansions in (5) are then regular away from the retained marked pole. The changes of representative contribute only integral constants. There is no \(q^{-1}\), \((1+\lambda)^{-1}\), or \((1-\lambda)^{-1}\) in (10).

The literal polynomial primitive in (9) can be compared with \(f_1\) on its original domain. If \(w=u_r(\tau)-f_1\), then \(N_rw=0\). Put
\[
s_i=\sum_{j=0}^{i-1}g^jw,\qquad
v=\sum_{i=0}^{r-1}g^i(f_1)s_i.
\]
A telescoping calculation gives
\[
(1-g)v=w.
\tag{13}
\]
This is a finite scalar Tate homotopy. Its origin pole order is at most \(r\); it can retain the old shape pole, whereas the replacement \(f_1\) itself extends across that divisor.

## Finite proper-origin pushforward

For \(d\geq1\), put
\[
F_d=\pi_*\mathcal O_C(dD),\qquad
P_d=\pi_*(\mathcal O_C(dD)/\mathcal O_C).
\tag{14}
\]
Both modules are finite free of rank \(rd\). A concrete cyclic basis of \(F_d\) is
\[
f_1,\ldots,f_r,\qquad
B_{i,j}=\binom{\delta_a}{j}Z_i,
\quad 1\leq i\leq r,\quad 1\leq j\leq d-1,
\qquad \delta_a=a\partial_a.
\tag{15}
\]
Here \(\binom{\delta_a}{j}F\) is defined integrally as the coefficient of \(s^j\) in \(F((1+s)a)\). For \(j>0\), this kills the quasiperiod constant of \(Z_i\), so \(B_{i,j}\) is elliptic. It has a pole only at \(P_i\), of order \(j+1\), with highest principal coefficient \((-1)^j\). The cyclic action permutes the \(i\)-index in each row of (15).

For completeness, principal-part subtraction proves the basis assertion integrally. The highest pole at each mark is eliminated by the corresponding \(B_{i,j}\), using its unit leading coefficient. The remaining simple-pole coefficient vector has sum zero, by pairing with the invariant dualizing differential \(da/a\). Adjacent differences of the principal parts of the \(f_i\) generate every such vector. The remaining global regular function is in \(S\), and \(\sum_i f_i=1\). The same argument proves independence. On the central \(r\)-gon, \(\mathcal O(dD)\) has degree \(d\) on every component; the normalization sequence and surjectivity of evaluation at its two nodes show \(H^1(\mathcal O(dD))=0\). This vanishing lifts formally in \(q\), supplying the proper principal-part exact sequence used here.

Let \(\eta_i\) be the principal part \(v_i^{-1}\) at \(P_i\), where \(v_i=a/p_i-1\). The coordinate identity in (4) makes these principal parts cyclically permuted. For \(d=1\),
\[
\operatorname{pp}(f_i)=\eta_{i+1}-\eta_i.
\]
Therefore the actual proper-origin sequence is
\[
0\longrightarrow S
\xrightarrow{\,1\mapsto\sum_i f_i\,}
F_1
\xrightarrow{\operatorname{pp}}
P_1
\xrightarrow{\,\sum\operatorname{res}\,}
S
\longrightarrow0.
\tag{16}
\]
The last term is \(H^1(C,\mathcal O_C)\), identified with \(S\) by the invariant differential. In the displayed cyclic bases this is
\[
0\longrightarrow S
\longrightarrow S[C_r]
\xrightarrow{\,g-1\,}
S[C_r]
\longrightarrow S
\longrightarrow0.
\tag{17}
\]
Both middle terms are induced, including for the semilinear action on the shape base. Every short exact sequence obtained by breaking (16) at its image splits as a sequence of \(S\)-modules. Tensoring with an arbitrary integral Ward quotient therefore preserves exactness; its flatness is unnecessary.

The higher rows in (15) map by their principal parts isomorphically onto the corresponding higher-pole rows of \(P_d\). They supply contractible summands. Thus allowing the original order-two or order-three primitive does not remove the simple-pole two-step term (16).

## Actual Ward insertion and selected scalar extension

Let \(W\) be the accepted retained-mark global regular-current Ward quotient. On \(U=C^{\mathrm{sm}}\setminus D\), add an \(M\)-module marked point at the actual origin \(a\), with state \(\mathbf1\). There is a forward map
\[
\pi^*W\longrightarrow W_{+,U},\qquad
[v]\longmapsto[v\otimes\mathbf1_a].
\tag{18}
\]
Indeed, an old global current is regular at the additional point, so its extra residue contains only modes annihilating the vacuum. Every old Ward relation maps to a new Ward relation. The construction is equivariant under (4). In particular
\[
f_i\otimes[v]\longmapsto[f_i(a)v\otimes\mathbf1_a]
\tag{19}
\]
places the finite scalar construction in the actual marked Ward presentation.

No inverse to (18) is used. Nor is a full integral propagation theorem across the boundary asserted. The selected scalar sewing comparison does have an explicit extension across the stabilization bubbles relevant here. If the new point meets a retained mark, its inserted field is \(Y(\mathbf1)=\operatorname{id}\). If it reaches a node, the stabilization inserts a vacuum bubble with two parameters \(u,v\) whose product is the original parameter. On grade \(h\), canonical evaluation and coevaluation give
\[
C_h(u)\circ C_h(v)=C_h(uv).
\tag{20}
\]
The contraction is between \(M_h\) and \(N_h=M_h^\vee\), so it needs no perfect invariant pairing on \(M_h\). It introduces neither an extra dimension factor nor a change in the critical degree.

Apply the accepted selected divided Ward operation first, giving an invariant \(m\in W^{C_r}\), and then use (19). In \(F_1\otimes_SW\),
\[
b=f_1m,\qquad N_rb=m.
\tag{21}
\]
Its defect in the proper principal-part sequence is
\[
\operatorname{pp}(b)
=(\eta_2-\eta_1)m=(g-1)(\eta_1m).
\tag{22}
\]
With Tate differential \(1-g\), a lift is \(c=-\eta_1m\), and its final augmentation is
\[
\sum\operatorname{res}(c)=-m.
\tag{23}
\]
This is the explicit two-step connecting map. Changing the Hodge orientation changes the sign. Its coefficient has absolute value one.

Consequently the accepted critical scalar
\[
\binom{rn}{r}\dim V_n\equiv n\dim V_n\pmod r
\tag{24}
\]
is retained by (23), including after tensoring with the fixed-direction residue generator used in the global comparison. The construction gives a norm after adjoining the origin meromorphic functions, while proper forgetting returns the same coefficient in the actual \(H^1(\mathcal O_C)\) term. No norm cancellation in \(W\) follows.

## Finite evaluation on the old configuration open

There is also a direct finite realization of the old orbit divisor, on the open where its original pairwise differences are units after normalization. Set
\[
A_1=0,\qquad A_{i+1}=A_i+\epsilon_i,\qquad A_{r+1}=A_1.
\tag{25}
\]
Thus the old absolute vertices are \(qA_i\). On the \(j\)-th central component, use \(a=q^{j-1}s\) and write \(p_j=q^{j-1}\widetilde U_j\). Formula (7) has reduction
\[
\Theta=
\epsilon_j\frac{s}{s-\widetilde U_j}-A_{j+1}.
\tag{26}
\]
For \(i\neq j,j+1\), the equation \(\Theta=-A_i\) has the solution
\[
s=\widetilde U_j
\frac{A_i-A_{j+1}}{A_i-A_j}.
\tag{27}
\]
Its coordinate, its distance from the retained mark, and the derivative of (26) are units on this open. Choosing \(j=i+1\) cyclically gives unique \(q\)-adic lifts \(O_i\). They form an equivariant degree-\(r\) divisor \(D'_r\), disjoint from the retained marks and nodes, and satisfy
\[
\tau(O_i)=-qA_i.
\tag{28}
\]

Evaluation identifies the normalized algebra
\[
S[T]/\prod_i(T+A_i)\ \simeq\ \Gamma(D'_r,\mathcal O)=S^r.
\tag{29}
\]
The absolute algebra \(S[t]/\prod_i(t+qA_i)\) instead maps to the \(q\)-weighted sublattice obtained by \(t=qT\). It is not identified with all of \(S^r\) at \(q=0\); the finite lattice difference is exactly the one recorded in the origin boundary extension.

Vacuum insertion at each \(O_i\) gives the forward Ward maps (18) on this finite divisor. Moreover
\[
u_r(\tau(O_i);q,\lambda q)=u_r(-qA_i;q,\lambda q)
\tag{30}
\]
is independent of \(q\). These particular coefficients commute with the selected radial jet. Coordinate motion and the connection at the new, unretained origin leave its vacuum factor unchanged. This realizes the old finite scalar cochain on the actual selected Ward sector, with its critical coefficient intact.

This construction is confined to the original configuration open. It does not supply an extension of \(D'_4\) through \(\lambda^2-1=0\). The simple-pole functions (10) provide the separate extension that remains available there. Nor does (29) upgrade the scalar comparison to the old completed state-valued OPE module.

## Origin distributions and the pole filtration

The finite module \(F_1\) is not stable under all origin coordinate distributions. At \(P_1\), write \(v=a/p_1-1\). Then
\[
f_1=-v^{-1}+\text{regular},
\]
and the actual multiplicative origin transport has
\[
[s^j]\,f_1((1+s)a)
=
(-1)^{j+1}\frac{(1+v)^j}{v^{j+1}}
+\text{regular}.
\tag{31}
\]
Its highest coefficient is a unit in every positive order, including modulo two and three. The accompanying state-coordinate operator
\[
e^{sT_a}(1+s)^{L_0^{(a)}}
\]
fixes the inserted vacuum. It therefore does not cancel (31).

Origin distributions preserve the full ring of functions with poles on \(D\), and send \(F_d\) into the finite larger piece \(F_{d+j}\) in order \(j\). They introduce no fixed-shape denominator and remain regular at the semistable nodes. They do not preserve the simple-pole carrier by itself.

Similarly, the general functions \(f_i(a,Q,p_\bullet)\) depend on the radial parameters and retained positions. Commuting the selected radial operation through multiplication by them would produce coefficient derivatives. Equations (18)–(24) avoid that unsupported interchange: the selected jet is applied first, and the equivariant scalar primitive is multiplied afterward. The finite evaluation (30) supplies a stronger commutation statement only on its stated configuration open.

Finally, \(\tau\) is an equivariant meromorphic function, not an additive local coordinate on the entire Tate curve. Transporting \(\partial_t\) through (7) would require division by \(\delta_a\tau\), with possible ramification poles. No such transport is needed for the scalar cyclic chain map proved here.

The remaining problem is now explicit: a further integral global Ward or derived sewing comparison must kill the image (23), while preserving the critical extraction (24). Neither the simple-pole norm-one identity nor vacuum insertion alone provides that differential.
