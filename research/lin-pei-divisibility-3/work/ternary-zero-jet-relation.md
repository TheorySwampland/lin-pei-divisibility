# The complete ternary zero-jet and frame relation

Research date: 2026-10-28. The actual good-CM stress vector gives a new combined zero-jet, coefficient-derivative and moving-frame identity. For the original weight-four/current-dual block, its complete moving weight-three Ward norm is an explicit integral polynomial. The separate zero-jet norm has a \(1/\beta^3\) coefficient, so this cancellation requires the actual vector and its full frame correction.

The finite resonant return grid also has an explicit integral mode-path primitive. Its unmarked evaluation telescopes; its zero-frequency and marked Ward defects remain. These are author derivations without an independent-review claim. The entry was reread in full. The original \(\alpha^3\), the \(1/27\) cap coefficient, the physical pairing, the node scale, and all other global Ward faces are retained.

## Fixed actual block

Use the good curve and original mixed block from [the convention-fixed calculation](mixed-chiral-collision-evaluation.md#exact-global-mixed-block):

\[
Y^2=Q(X)=X^3+\beta X^2-X,\qquad
\beta^2=-3,\qquad
\eta=\frac{dX}{2Y}=\frac{dY}{Q'(X)}.
\tag{1}
\]

Let \(a=P_V(0)\), \(g\in S_4\), and let \(\varphi\in S_1^\vee\) be an original current functional. Write

\[
u=\varphi(L_1^{[3]}g),\qquad
w=\varphi(L_1L_2g),\qquad v=u+w.
\]

The actual block with its physical-dual current is

\[
F(P)=aY\left(Xu-\frac v\beta\right).
\tag{2}
\]

Its inverse current Gram matrix cancels only through the original pairing
\(B(a_\varphi,b)=\varphi(b)\). Thus \(u,w,v\in R\), without an integral physical-dual state or a perfect seed.

The three moving currents are genuine weight-one primary fields. Their product \(G=F^3\) is the coefficient of a weight-three moving density. The three fixed weight-four insertions at the origin retain their actual nonprimary Ward actions; they are not included in the moving face computed below.

The actual cube has the integral decomposition

\[
\boxed{
G=a^3Y^3\left(\mathcal P(X)-\frac{v^3}{\beta^3}\right),
\qquad
\mathcal P(X)=u^3X^3+\beta u^2vX^2-uv^2X\in R[X].
}
\tag{3}
\]

Here \(3/\beta^2=-1\) and \(-3/\beta=\beta\). Every mixed binomial coefficient is retained. The entire nonconstant \(X\)-part is integral; the remaining displayed fraction is the actual constant part of this mixed block.

## Norm-compatible complete derivative

On the good affine node use the actual finite étale torsor

\[
A=R[[Y]],\qquad B=A[X]/(Q(X)-Y^2).
\]

The base derivation extends integrally to \(B\):

\[
\partial_YX=\frac{2Y}{Q'(X)},\qquad
\partial_\eta=Q'(X)\partial_Y.
\tag{4}
\]

For every actual coefficient \(k\) and scalar block \(H\), including their permitted poles,

\[
\boxed{
\operatorname{Tr}_{B/A}
\frac{k\,\partial_\eta H+(\partial_\eta k)H}{Q'}
=\partial_Y\operatorname{Tr}_{B/A}(kH).
}
\tag{5}
\]

This is the complete integration-by-parts identity
\(p_*d(kH)=d\operatorname{Tr}(kH)\), since
\(p_*(H\eta)=\operatorname{Tr}(H/Q')\,dY\).
It keeps the coefficient derivative and the differential frame. In particular the unweighted trace of \(\partial_\eta H\) is not the derivative of \(\operatorname{Tr}H\).

For an actual integral coefficient \(k\), write \(c(Y)=\operatorname{Tr}k\). Applying (5) to (3), or retaining a coefficient-frame weight \(\lambda\), gives the exact fractional row

\[
-\frac{a^3v^3}{\beta^3}
\left(3Y^2c+\lambda Y^3c'\right)
\tag{6}
\]

in
\(\operatorname{Tr}(k\partial_YG+\lambda(\partial_Yk)G)\).
Its regular part is explicitly

\[
a^3\left[
3Y^2\operatorname{Tr}(k\mathcal P)
+Y^3\operatorname{Tr}
\bigl(k\partial_Y\mathcal P+\lambda(\partial_Yk)\mathcal P\bigr)
\right].
\tag{7}
\]

For \(k\in B\), (7) is integral in \(A\). For a global meromorphic coefficient its original pole divisor and ramification faces remain. This affine assertion is not separate-disc integrality at wild infinity.

The density frame of the actual vector must still be used. Equations (6)–(7) do not permit substituting a \(Y\)-frame weight into an \(\eta\)-frame block.

## The original norm-one selector

Use the established good-CM selector

\[
h=-\frac{4XY^2}{Q'(X)}-\zeta^2X^2+\zeta X,\qquad
\zeta=\frac{-1+\beta}{2},\qquad
\operatorname{Tr}h=1.
\tag{8}
\]

Its values at the three original attachment roots are \((0,0,1)\). It is not replaced by averaging with \(1/3\). The finite weighted Newton sums are

\[
\begin{aligned}
H_1:=\operatorname{Tr}(hX)&=(3\zeta-1)Y^2-\zeta,\\
H_2:=\operatorname{Tr}(hX^2)&=\zeta^2+\zeta(3-4\beta)Y^2,\\
H_3:=\operatorname{Tr}(hX^3)&=-1+6(1-\zeta)Y^2.
\end{aligned}
\tag{9}
\]

They follow from the ordinary cubic Newton sums and
\(\operatorname{Tr}(1/Q')=\operatorname{Tr}(X/Q')=0\),
\(\operatorname{Tr}(X^2/Q')=1\),
\(\operatorname{Tr}(X^3/Q')=-\beta\), and
\(\operatorname{Tr}(X^4/Q')=-2\).

Put

\[
\rho=\zeta^2u+w,\qquad
J=u^3+\frac{3\beta-11}{2}u^2w
+\frac{5-3\beta}{2}uw^2.
\]

The complete weighted zero jet is therefore

\[
\boxed{
T_h:=\operatorname{Tr}(hF^3)
=a^3Y^3\left(-\frac{\rho^3}{\beta^3}+Y^2J\right).
}
\tag{10}
\]

The leading coefficient is the cube of the original third attachment value \(F/Y=-a\rho/\beta\). All other terms of this weighted norm are the displayed integral \(a^3Y^5J\).

The scalar norm-compatible derivative alone retains a fraction:

\[
\boxed{
\operatorname{Tr}
\frac{h\partial_\eta(F^3)+(\partial_\eta h)F^3}{Q'}
=\partial_YT_h
=a^3\left(\frac{Y^2\rho^3}{\beta}+5Y^4J\right).
}
\tag{11}
\]

Thus a generic norm-one coefficient does not remove the zero-jet obstruction. Dividing (10) by \(Y^3\) and differentiating would lose the constant \(-a^3\rho^3/\beta^3\); no such changed normalization is used here.

## The actual global vector and complete frame

The new cancellation uses the actual stress vector from [the good-CM selector construction](wild-fay-projector-current.md):

\[
\boxed{
\mathscr V=-\frac{(1-\beta X)h}{Y}\,\eta^{-1}.
}
\tag{12}
\]

This is the established vector with its original poles and Ward endpoints. Put

\[
b=1-\beta X,\qquad
\Delta=1+3\beta Y^2.
\]

On the curve one has the exact identities

\[
Q'=-b^2,\qquad b^3=\Delta,\qquad
(Q')^3=-\Delta^2,\qquad
\mathscr V=h\,t(Y)\,\partial_Y,\quad
t(Y)=\frac{\Delta}{Y}.
\tag{13}
\]

In particular the actual moving density transforms by

\[
G\,\eta^3=G_Y(dY)^3,\qquad
G_Y=-\Delta^{-2}G.
\tag{14}
\]

For a weight-three density the full Ward operator is
\(ht\,\partial_YG_Y+3\partial_Y(ht)G_Y\).
Returning to the \(\eta\)-frame gives the complete norm

\[
\boxed{
\mathcal N_\eta
=\operatorname{Tr}\left[
ht\,\partial_YG+
\bigl(3\partial_Y(ht)-12\beta h\bigr)G
\right],
\qquad
\mathcal N_Y=-\Delta^{-2}\mathcal N_\eta.
}
\tag{15}
\]

The term \(-12\beta hG\) is required:
\(\partial_Y\log Q'=4\beta Y/\Delta\).
It is the full moving frame correction, not an optional regular contact.

Substituting (3) into (15) yields

\[
\boxed{
\mathcal N_\eta
=a^3\left[
Y^2\Delta\operatorname{Tr}
\bigl(h\,\partial_Y\mathcal P+3(\partial_Yh)\mathcal P\bigr)
+6\beta Y^3\operatorname{Tr}(h\mathcal P)
+2v^3Y^3
\right].
}
\tag{16}
\]

Every term is integral on the affine torsor. The last term is the complete fractional-part cancellation:

\[
-\frac{a^3v^3}{\beta^3}
\left(3Y^2t+3Y^3t'-12\beta Y^3\right)
=-\frac{6\beta\,a^3v^3Y^3}{\beta^3}
=2a^3v^3Y^3.
\tag{17}
\]

Thus the actual coefficient and frame combine to remove the \(1/\beta\) left in (11). Keeping only the derivative, or keeping the coefficient derivative while omitting (14), would give a different row.

## Explicit bounded polynomial

The remaining traces in (16) can all be evaluated. The result is

\[
\boxed{
\mathcal N_\eta=a^3Y^3(P_0+Y^2P_2),\qquad
\mathcal N_Y=-\frac{a^3Y^3(P_0+Y^2P_2)}{(1+3\beta Y^2)^2},
}
\tag{18}
\]

where

\[
\boxed{
\begin{aligned}
P_0(u,w)
={}&4u^3+8(\beta-4)u^2w+(14-10\beta)uw^2+2w^3,\\
P_2(u,w)
={}&12\beta u^3-8(11\beta+9)u^2w
+10(5\beta+9)uw^2.
\end{aligned}
}
\tag{19}
\]

These are polynomials in the actual current images \(u,w\). There are no remaining trace symbols or vertical \(\beta\)-denominators. The denominator in the \(Y\)-density frame is the actual ramification divisor \(\Delta=0\), and its polar rows are retained.

For a finite derivation, put
\(K=\operatorname{Tr}(h\mathcal P)|_{Y=0}\).
From (9),

\[
\operatorname{Tr}(h\mathcal P)=K+Y^2J,\qquad
K=-u^3+\beta\zeta^2u^2v+\zeta uv^2.
\]

Also \(1/Q'=-b/\Delta\). Define the actual finite polynomial

\[
B_{\mathcal P}
=-3\beta u^3H_3+(3u^3+6u^2v)H_2
+\beta uv(2u+v)H_1-uv^2.
\]

Then
\(\operatorname{Tr}(h\,\partial_Y\mathcal P)
=-2YB_{\mathcal P}/\Delta\), and differentiating the previous weighted norm gives

\[
\operatorname{Tr}
\bigl(h\,\partial_Y\mathcal P+3(\partial_Yh)\mathcal P\bigr)
=6YJ+4YB_{\mathcal P}/\Delta.
\]

Substitution into (16) gives
\(a^3Y^3[6\Delta J+4B_{\mathcal P}+6\beta(K+Y^2J)+2v^3]\).
Expanding with \(\beta^2=-3\) gives exactly (18)–(19). This is a bounded calculation using the fixed selector and the complete original mixed block.

Equation (18) proves integrality of this complete moving face in the good coordinate. It does not prove divisibility by three. It also does not remove the fixed-origin nonprimary Ward actions, the ramification endpoints of the actual vector, or the original cap normalization.

## The complete mixed polarization

The equal-input hypothesis in (3) is material. For three separately labelled blocks
\(F_i=aY(Xu_i-(u_i+w_i)/\beta)\), put

\[
U=\prod_i u_i,\qquad W=\prod_iw_i,\qquad
E_{21}=\sum_iw_i\prod_{j\ne i}u_j,\qquad
E_{12}=\sum_i u_i\prod_{j\ne i}w_j.
\]

The same actual moving Ward operator is linear in the product block. Its exact mixed norm is

\[
\mathcal N_\eta(F_1F_2F_3)
=a^3Y^3(P_0^{\mathrm{mix}}+Y^2P_2^{\mathrm{mix}}),
\tag{19a}
\]

where

\[
\boxed{
\begin{aligned}
P_0^{\mathrm{mix}}
={}&4U+
\frac{8(\beta-4)E_{21}+(14-10\beta)E_{12}}3+2W,\\
P_2^{\mathrm{mix}}
={}&12\beta U+
\frac{-8(11\beta+9)E_{21}+10(5\beta+9)E_{12}}3.
\end{aligned}
}
\tag{19b}
\]

This follows either by substituting the full mixed product in (15), or by the unique symmetric trilinear polarization of (18) over the fraction field. It is an exact value of the original physical-dual block. Its denominators are retained; integrality of the equal cube does not imply integrality of every mixed tensor.

Three times (19a) is integral. Hence a coherent cube expansion with the original three-element mixed orbits has the integral factor it actually carries. This does not remove the ordered-point/sheet comparison or replace an unmultiplied mixed row by such an orbit.

The raw mixed row can see the unit layer of the ternary obstruction. Under the constant Bockstein
\([c/3]\mapsto[c]\in R/3R\), and then reduction modulo \(\beta\), its fractional numerator is

\[
\boxed{
a^3Y^3(E_{21}-E_{12})\pmod\beta.
}
\tag{19c}
\]

The \(Y^2P_2^{\mathrm{mix}}\) numerator is divisible by \(\beta\). This is different from the single weight-four/current resonant slot, whose fractional image lay only in \(\beta R/3R\).

There is a concrete actual-state test. If \(S_1\ne0\), choose a primitive current \(b\) and its literal functional \(\varphi\) with \(\varphi(b)=1\). Since two is a unit at three, the original integral states

\[
g_+=-L_{-3}b+\frac54T^{[3]}b,\qquad
g_-=\frac12(L_{-3}b-T^{[3]}b)
\tag{19d}
\]

are allowed in the same seed. Their positive-Virasoro images give respectively
\((u,w)=(1,0)\) and \((0,1)\), using the actual column matrix
\(\bigl(\begin{smallmatrix}4&4\\10&8\end{smallmatrix}\bigr)\)
of determinant \(-8\).
For the fixed mixed product \(F_+^2F_-\),

\[
\boxed{
\mathcal N_\eta(F_+^2F_-)
=\frac{8a^3}{3}Y^3
\left((\beta-4)-(11\beta+9)Y^2\right).
}
\tag{19e}
\]

Its third Hasse coefficient at the good node is \(8a^3(\beta-4)/3\). This is a literal mixed OPE/current-dual contact with a unit numerator when \(a\) is a unit. No integral extension across its three original physical-dual caps is assumed, and the separate \(1/27\) and original node scales have not been inserted or cancelled. Formula (19e) is a test for the full polar primitive, not a counterexample or a universal vanishing assertion.

## Current coefficient inside the norm

The coincident current source also has powers of the differential frame, such as the actual \(\eta^{-2}\) coefficient. These must remain inside the trace. The [complete global polar comparison](global-mixed-polar-comparison.md#current-frame-inside-the-norm) computes

\[
c_e=\operatorname{Tr}(b^eh),\qquad
\begin{aligned}
c_0&=1,\\
c_1&=\zeta^2+\frac{9+5\beta}{2}Y^2,\\
c_2&=\zeta-\frac{9+11\beta}{2}Y^2.
\end{aligned}
\tag{19f}
\]

In particular \(c_e'\in\beta R[Y]\). Since
\(\partial_Yb/b=2\beta Y/\Delta\), one has

\[
\operatorname{Tr}(b^e\partial_Yh)
=c_e'-\frac{2e\beta Y}{\Delta}c_e.
\]

Thus the full weighted trace of the constant fractional part of the equal cube in (15) is exactly

\[
\boxed{
-\frac{a^3v^3}{\beta^3}
\left(3Y^2\Delta c_e'
+6(1-e)\beta Y^3c_e\right),
\qquad e=0,1,2.
}
\tag{19g}
\]

This is integral. The derivative of \(c_e\) supplies the necessary additional \(\beta\), while \(3=-\beta^2\). Powers of \(Q'=-b^2\) reduce to these three cases with the actual base factor \(\Delta\) retained. The regular part remains the weighted trace of the explicit integral polynomial (3). This proves the required equal-cube bound with the current frame inside the norm; it is not a cancellation after taking an unweighted trace.

The actual mixed test remains visible with this current frame. Let
\(\mathcal O_\eta(G)=ht\,\partial_YG+(3\partial_Y(ht)-12\beta h)G\)
be the full operator in (15). For the fixed source \(G=F_+^2F_-\) in (19d),

\[
\boxed{
[Y^3]\operatorname{Tr}(b^e\mathcal O_\eta(G))
=\frac{a^3}{3}
\begin{cases}
8(\beta-4),&e=0,\\
10,&e=1,\\
13-11\beta,&e=2.
\end{cases}
}
\tag{19h}
\]

All three numerators have the same nonzero reduction modulo \(\beta\). In particular, the actual coincident \(\eta^{-2}\) current coefficient contributes
\((Q')^2=\Delta b\) inside the trace. Its third good-node Hasse coefficient is exactly \(10a^3/3\); conversion to the complete \(Y\)-density adds the common sign from \(-\Delta^{-2}\). This is a current-frame calculation, not multiplication of an unweighted trace by its value at one point.

There is a bounded original-attachment proof of (19h). Put
\(h_0(X)=-\zeta^2X^2+\zeta X\), and write \(G=a^3Y^3S(X)\). At the three roots of \(Q(x)=0\), the full third coefficient is

\[
\boxed{
a^3\sum_{Q(x)=0}b(x)^e
\left\{
-2b(x)h_0(x)S'(x)
\bigl(6\beta h_0(x)+24x\,b(x)-6b(x)h_0'(x)\bigr)S(x)
\right\}.
}
\tag{19i}
\]

Indeed \(X_Y=-2Yb/\Delta\) and
\(h=h_0+4Y^2Xb+O(Y^4)\).
Expanding the complete coefficient and frame in (15) gives (19i); its order-\(Y\) terms cancel before the third coefficient is taken. Substituting the roots \(0,\zeta^2,-\zeta\) and
\(S(X)=-(X-1/\beta)^2/\beta\)
gives (19h). The first two roots contribute through the coefficient derivative even though \(h_0\) itself has values \((0,0,1)\). They cannot be discarded as unselected attachments.

## Complete resonant mode-path boundary

The [child source construction](ternary-resonant-boundary-relation.md#primitive-for-the-complete-kernel-row) supplies the finite comparison on the Tate side. Keep

\[
X^3=X_0^3+3S_3(q)X_0+\sum_{m\ge1}q^mL_m(x),
\quad
\ell_{m,k}=[x^k]L_m,\quad
c_k=\binom{k+2}{5}.
\]

Elliptic periodicity gives the exact recurrence, for \(k>0\),

\[
\boxed{
(1-q^k)\sum_{m\ge1}\ell_{m,k}q^m
=q^k(c_k+3kS_3(q)).
}
\tag{20}
\]

Consequently
\(\ell_{3\ell,3s}\equiv s\,\mathbf1_{s\mid\ell}\pmod9\) for \(s>0\).
This strengthens the previous coefficient reduction. The constant Laurent coefficient \(\ell_{m,0}\) is not determined by (20) and remains the coefficient of the original kernel.

In the actual weighted mode-path carrier put

\[
R_{r,k}=(V_{-k}\mid U_k)-(U_{-k}\mid V_k),\qquad
dR_{r,k}=q^kE_{r,k}-C_{r+k,k},
\]

where
\(E_{r,k}=[V_{-k}U_k-U_{-k}V_k]_r\) and
\(C_{r,k}=[U_kV_{-k}-V_kU_{-k}]_r\).
Also \(p_{r,0}=(U_0\mid V_0)\), with
\(dp_{r,0}=[U_0,V_0]_r\).

Let
\((c_k+3kS_3)/(1-q^k)=\sum_{m\ge0}a_{m,k}q^m\).
The complete higher-circle, ordinary-circle and Laurent row \(\mathcal Z_N\) has the actual finite primitive

\[
\boxed{
\Psi_N=
-\sum_{k=1}^{N}\sum_{m=0}^{N-k}
a_{m,k}q^mR_{N-m-k,k}
+\sum_{m=1}^{N}\ell_{m,0}q^mp_{N-m,0},
\qquad
d\Psi_N=\mathcal Z_N.
}
\tag{21}
\]

Every path stays in grades \(0,\ldots,N\). The terms \(m=0\) retain the original higher-circle zero jet; \(N-m-k=0\) retains the original vacuum cut. For cubic invariant inputs this is also a boundary in the associated finite periodic Tate carrier. No equivalence with the complete global chiral source is inferred.

The evaluated resonant grid telescopes by (20)–(21). Thus its unmarked scalar relation supplies no additional vanishing beyond periodicity and rectangular cyclicity. Its useful new content is the complete labelled primitive and its marked defect.

## Marked interface and retained normalization

For an actual retained insertion \(B_r\) on each grade, the marked trace of the path boundary is

\[
\boxed{
\begin{aligned}
\operatorname{tr}^{B}(dR_{r,k})
=q^{r+k}\operatorname{Tr}_{U_r}\bigl(
&(B_rV_{-k}-V_{-k}B_{r+k})U_k\\
&-(B_rU_{-k}-U_{-k}B_{r+k})V_k
\bigr).
\end{aligned}
}
\tag{22}
\]

The complete zero-frequency defect is

\[
\boxed{
\operatorname{tr}^{B}(dp_{r,0})
=q^r\operatorname{Tr}_{U_r}([B_r,U_0]V_0).
}
\tag{23}
\]

These formulas retain the original functional-dual and, where specified, physical-dual insertions. A scalar energy mark has its exact cut-change term; a noncommuting state-frame insertion also sees (23). Neither is removed by the ordinary trace zero of \([U_0,V_0]\).

The original witness still supplies

\[
\sum_i(a_i^{\otimes3})\circ_2(b_i^{\otimes3})
=\alpha^3\omega^{\otimes3}+N\Xi_\alpha.
\tag{24}
\]

Applying (21) to its original pairs changes neither \(\alpha\) nor \(\Xi_\alpha\). Every physical return keeps
\(q^m q^k q^{3n-m-k}q^{-3n}=1\), including the vacuum endpoint. The ordinary/cyclic coevaluation difference retains its original \(D^3-D\) contact.

Equations (15)–(19) now provide an actual combined CM zero-jet/frame row to compare with the defects (22)–(23). The remaining comparison must transport the original state labels, ordered collision faces, fixed-origin Ward rows and residue pairing. It must also retain the separate \(1/27\) three-torsion cap coefficient and the original nonunit attachment scale. The good-CM orbit is not identified with the Tate \(\mu_3\) divisor by these calculations.

The [actual polar multiplication calculation](polar-primitive-residue.md#complete-finite-correction-for-both-primitives) now gives that source comparison for each retained sphere primitive in the form
\(d\Phi_{i,K}=KQ_i+\mathcal R_i(K)\), where \(\mathcal R_i(K)\) is the full five-residue endpoint and coefficient correction. The derived point/sheet differential adds its own \(\delta\Phi_{i,K}\) face. Therefore the complete replacement is

\[
KQ_i=D\Phi_{i,K}-\mathcal R_i(K)-\delta\Phi_{i,K}.
\tag{25}
\]

The original \(T\omega\) and \(Tx\) state actions, the Hasse derivative rows, the identity pole through order six, and the two \(1/27\) caps are explicitly retained there. Our moving-vector polynomial supplies one evaluated component of this full replacement. It is not substituted for the other terms of (25).

There is now a stronger cofinite source available on the characteristic-three side. The [actual restricted Ward relation](cofinite-current-comparison.md#an-actual-restricted-ward-relation) on \(B_1=(S/3)/(C_3)\), with the original evaluator, constructs a valid own-current resolution satisfying \(\partial^3-\partial=0\) after augmentation. Thus the old cubic/stress cusp correction vanishes in that specified quotient source, beyond scalar evaluation. Its original-to-own-current Tor correction remains. This does not extend the evaluator to our physical-dual mixed caps, and it does not annihilate \([q^n]\Theta P=nD\). The parent calculation therefore uses it only as a source-level cubic/stress identification within its stated scope.

## Result

The new fixed-source cancellation is (18): the actual selector stress vector, with the full moving weight-three density correction, turns the previously fractional zero/first-jet combination into an explicit integral polynomial. Its remaining quotient-density poles are specified, so their complete origin, ramification and infinity faces can be computed without an ambient unknown trace.

The full mixed polarization retains the actual \(1/3\) row (19b), and the original-state test (19d)–(19e) shows that it can reach the unit Bockstein layer. Its actual coincident current frame retains the precise third coefficient \(10a^3/3\) in (19h). Coherent equal cubes and their three-element mixed orbits carry a factor which an isolated mixed tensor does not have.

The complementary source relation is (21), with marked defects (22)–(23) and the global polar replacement (25). It explains the resonant grid while preserving the zero-frequency, vacuum and frame contacts. The universal ternary target remains unproved: the remaining global faces and original normalization must still yield a marked vanishing, and no cancellation of \(\alpha^3\) or \(1/27\) has occurred.
