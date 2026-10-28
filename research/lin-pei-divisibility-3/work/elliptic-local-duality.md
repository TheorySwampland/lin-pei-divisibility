# Integral residue duality on the equianharmonic tail

The nonunit node-coordinate scale cancels exactly in a complete residue-paired jet coevaluation. It does not define a finite-map trace on the coordinate rings. The correct integral degree-three quotient is instead the quotient of the good elliptic model; it is étale at the three attachment nodes and has an explicit codifferent at the ramification cluster.

These calculations identify an integral local source for a completed three-node construction. They do not prove that the VOA vacuum projection preserves this source or the selected genus-three arithmetic.

## Fixed model and the nonfinite coordinate change

Use the choices from [the differential calculation](equianharmonic-differential.md):

\[
\beta^2=-3,\quad
\alpha^3=-\frac14,\quad
u^2=-\beta\alpha,\quad
\zeta=\frac{-1+\beta}{2},\quad
a=2u^3.
\]

Let \(R\) be the valuation ring of the degree-twelve good-reduction field, with fraction field \(K\) and \(v_3(3)=1\). Then

\[
v_3(u)=\frac14,\qquad v_3(a)=\frac34,
\]

and the good curve is

\[
E:\quad Y^2=Q(X)=X^3+\beta X^2-X.
\tag{1}
\]

At an attachment node the original base coordinate is exactly \(q=aY\). The continuous map

\[
A=R[[q]]\longrightarrow B=R[[Y]],\qquad q\longmapsto aY
\tag{2}
\]

is neither finite nor flat. Its closed fiber is \(k[[Y]]\), which is not finite over \(k\). Flatness also fails because the \(A\)-regular sequence \((\pi,q)\) becomes \((\pi,0)\) on \(B/\pi B\).

In fact,

\[
\boxed{\operatorname{Hom}_A(B,A)=0.}
\tag{3}
\]

For an \(A\)-linear map \(T\) and any \(b\in B\),
\(q^mT(b)=a^mT(Y^mb)\). Since \(q\) is prime to \(\pi\), this forces \(T(b)\) to be divisible by \(a^m\) for every \(m\); separation gives \(T(b)=0\). Thus there is no nonzero \(A\)-linear trace on (2).

The completed cotangent complex, from
\(B=A[[Y]]/(q-aY)\), is

\[
\boxed{
\widehat L_{B/A}\simeq[B\xrightarrow{-a}B\,dY],
\qquad
\widehat\Omega_{B/A}\cong(B/aB)\,dY.
}
\tag{4}
\]

There is an lci determinant line and a generic Jacobian factor \(a^{-1}\), but these must not be substituted for a finite codifferent or finite trace. The substitution becomes an isomorphism only after passing to \(K\) and completing in the curve parameter. Simply inverting \(\pi\) in \(R[[q]]\) does not allow series with unbounded denominators, such as \(\sum_{m\ge0}(q/a)^m\).

## Exact cancellation in the residue complex

For \(N\ge0\), define the free \(R\)-modules

\[
J_N(q)=\bigoplus_{j=0}^{N}Rq^j,\qquad
P_N(q)=\bigoplus_{j=0}^{N}Rq^{-j-1}\,dq,
\]

paired by \(\langle f,\eta\rangle=\operatorname{Res}_{q=0}(f\eta)\).
The generic coordinate substitution has the two diagonal maps

\[
q^j\longmapsto a^jY^j,\qquad
q^{-j-1}dq\longmapsto a^{-j}Y^{-j-1}dY.
\tag{5}
\]

The first map has cokernel \(\bigoplus_{j=1}^NR/(a^j)\), while the second need not preserve its displayed lattice. Nevertheless, their complete coevaluation has exact cancellation:

\[
\boxed{
\sum_{j=0}^{N}q^j\otimes q^{-j-1}dq
\longmapsto
\sum_{j=0}^{N}Y^j\otimes Y^{-j-1}dY.
}
\tag{6}
\]

Equivalently, the formal Cauchy kernel satisfies

\[
\boxed{\frac{dq_2}{q_2-q_1}=\frac{dY_2}{Y_2-Y_1}.}
\tag{7}
\]

No estimate or additional scalar clearing is used. For three attachment nodes, take the direct sum of these complexes and coevaluations. This retains all jets and their residue-dual polar parts. An isolated jet, an unpaired principal part, or an arbitrary operator inserted between the two maps does not enjoy the conclusion (6) automatically.

In particular, a completed source which really uses this canonical paired coevaluation has no residual \(a\)-cost from the linear node-coordinate change. This statement is about the coordinate residue complex, not about perfection of a VOA Gram lattice.

## Finite duality at the three attachment nodes

The correct finite integral quotient near the nodes uses the good base coordinate \(Y\):

\[
A_Y=R[[Y]],\qquad
B_Y=A_Y[X]/(f),\qquad
f=X^3+\beta X^2-X-Y^2.
\tag{8}
\]

It is finite free of rank three. Direct computation gives

\[
\boxed{\operatorname{disc}_X(f)=(1+3\beta Y^2)^2\in A_Y^\times.}
\tag{9}
\]

Hence it is finite étale. The roots at \(Y=0\) are

\[
r_j=\frac{1-\zeta^j}{\beta},
\qquad j=0,1,2,
\]

with pairwise unit differences. Hensel lifting gives the integral splitting
\(B_Y\cong A_Y^3\).

The dualizing trace is especially explicit:

\[
\boxed{
\tau_Y(b)=\operatorname{Tr}_{B_Y/A_Y}\!\left(\frac b{Q'(X)}\right),
\qquad
\tau_Y(b_0+b_1X+b_2X^2)=b_2.
}
\tag{10}
\]

The second identity follows by partial fractions or Lagrange interpolation. It proves directly that the pairing
\((b,c)\mapsto\tau_Y(bc)\) is perfect over \(A_Y\). Since \(Q'(X)\) is a unit, the codifferent equals \(B_Y\); (10) chooses its distinguished monogenic generator.

For absolute differentials,

\[
\omega_{\mathrm{good}}=\frac{dY}{Q'(X)},
\qquad
\pi_{Y*}(b\,\omega_{\mathrm{good}})=\tau_Y(b)\,dY.
\tag{11}
\]

Thus the three exact identities are

\[
\pi_{Y*}(\omega_{\mathrm{good}})=
\pi_{Y*}(X\omega_{\mathrm{good}})=0,\qquad
\pi_{Y*}(X^2\omega_{\mathrm{good}})=dY.
\tag{12}
\]

These traces are integral and include all three nodes.

The deck action is

\[
\boxed{\sigma(X,Y)=(\zeta X+r_1,Y).}
\tag{13}
\]

It cyclically permutes the three node sections and fixes their algebraic parameter \(Y\) exactly. Modulo the maximal ideal it is \(X\mapsto X+1\) on \(Y^2=X^3-X\). Hence the completed coordinate-jet block is an integral permutation block. No division by three is needed for the action or for (10). The normalized averaging projector remains nonintegral in general.

The finite-trace and codifferent conventions in (10) agree with the [Stacks Project, Chapter 49](https://stacks.math.columbia.edu/tag/0DWH): for a finite monogenic generically separable algebra, the trace-dual module is generated by the inverse derivative. Here the interpolation calculation also supplies a direct proof.

## Comparison with the original finite order

There is a genuine finite degree-three order over the original \(q\)-disc,

\[
C_q=R[[q]][U]\big/\left(U^3+\frac{1-q^2}{4}\right).
\tag{14}
\]

Its different is generated by \(3U^2\), and its cubic discriminant is
\(-27(1-q^2)^2/16\). This order is not the split good node algebra.

After the base change \(q=aY\), the embedding
\(U=\alpha+u^2X\) identifies its image in \(B_Y\) with

\[
\boxed{
A_Y\oplus u^2A_YX\oplus u^4A_YX^2.
}
\tag{15}
\]

The determinant of this inclusion is \(u^6\), of valuation \(3/2\). The equation transforms as

\[
U^3+\frac{1-a^2Y^2}{4}
=u^6\left(X^3+\beta X^2-X-Y^2\right).
\]

Passing to the good algebra involves adjoining \((U-\alpha)/u^2\) and removing this factor; it is not an innocuous relabeling of an integral basis. The derivatives satisfy

\[
3U^2=u^4Q'(X).
\tag{16}
\]

Thus the old inverse derivative contributes \(u^{-4}\), while the node-coordinate differential contributes \(dq=a\,dY\). The exact differential relation remains
\(\omega_{\min}=u^{-1}\omega_{\mathrm{good}}\), as in the earlier note. The paired cancellation (6) does not erase this independent change of the curve's dualizing generator.

## Finite quotient at the ramification cluster

At good-model infinity use the integral parameters

\[
z=-\frac XY,\qquad s=\frac1Y.
\]

The quotient has the monic equation

\[
\boxed{
F(z,s)=z^3-\beta sz^2-s^2z+s=0.
}
\tag{17}
\]

Since \(F_s=1-\beta z^2-2sz\) is a unit at the closed point, this is a finite free rank-three map
\(R[[s]]\to R[[z]]\). Unlike (2), it has a true codifferent.

The deck transformation is

\[
\sigma(z)=\zeta z-r_1s,\qquad \sigma(s)=s,
\]

and its derivative calculation gives

\[
\boxed{
F_z=3z^2-2\beta sz-s^2=-(\beta z+s)^2
=(z-\sigma z)(z-\sigma^2z).
}
\tag{18}
\]

An identity in the quotient ring makes the ramification sections visible:

\[
(\beta z+s)(1-sz)=-z(z^2-\beta).
\]

Therefore

\[
\boxed{
\mathfrak D=(F_z)
=(z^2(z^2-\beta)^2),\qquad
\mathfrak D^{-1}=F_z^{-1}R[[z]].
}
\tag{19}
\]

The three generic branch sections are \(z=0,\pm\gamma\), where \(\gamma^2=\beta\); they all specialize to zero. The special-fiber different has order six. Correspondingly, \(\sigma(z)-z\) has order three after reduction, so the lower ramification break is two.

The differential comparison is also exact:

\[
\boxed{
\omega_{\mathrm{good}}
=\frac{dz}{1-\beta z^2-2sz}
=\frac{ds}{(\beta z+s)^2}.
}
\tag{20}
\]

The codifferent trace

\[
\tau_s(b)=\operatorname{Tr}\!\left(\frac b{F_z}\right)
\]

again reads the coefficient of \(z^2\) in the basis \(1,z,z^2\). In particular it is integral, and

\[
\boxed{
\pi_{s*}(b\,\omega_{\mathrm{good}})
=-\tau_s(b)\,ds.
}
\tag{21}
\]

This is the appropriate integral residue trace across the actual wild ramification cluster. On a generic branch, the abstract coordinate \(x=t^3\) has inverse different \(1/(3t^2)\); its field trace cancels the factor three in the usual residue identity. The previous branch-coordinate calculation shows why that \(R[[t]]\) presentation must not be identified with the good integral model without its coordinate corrections.

For the generic finite cover, trace of differentials satisfies

\[
\operatorname{Res}_{s=0}\operatorname{Tr}(\eta)
=\sum_{P\mid s=0}\operatorname{Res}_P(\eta).
\tag{22}
\]

At the unramified nodes the right side is the sum over the three integral discs; at a ramified generic branch it is the single branch residue. The normalization in (22) includes the derivative in the codifferent and has no extra degree-three multiplier.

## Equivariant tangent and scope

At each of the three generic fixed points of the order-three deck map, the tangent eigenvalue is \(\zeta\). For (17), this follows directly from
\(\sigma'(z)=\zeta-r_1\,ds/dz\), because \(ds/dz=0\) at the ramification sections. Thus

\[
v_3(1-\zeta)=\frac12,\qquad
\sum_{\text{three fixed points}}\frac1{1-\zeta}
=\frac3{1-\zeta}=1-\zeta^2.
\tag{23}
\]

For comparison, on \(y^2=x^3-x\) the order-four automorphism
\((x,y)\mapsto(-x,iy)\) has tangent eigenvalue \(i\) at its two fixed points, and
\(2/(1-i)=1+i\). These integral sums do not establish the required VOA divisibility; they only fix the local Euler-factor normalization.

The usable local result is the combination of (6), the integral node trace (10), and the wild codifferent trace (21). It provides an exact integral coordinate-residue complex and removes artificial tangent losses when all dual partners are retained. A global marked-vacuum index still needs an integral map from the actual VOA sewing data to this complex, with its original vacuum projection, state-pairing denominators, and Hodge normalization. No such map is asserted here.
