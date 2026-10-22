# Origin boundary extension

Status: an exact integral calculation of the finite orbit-divisor lattice and its boundary pole extension. At four, the normalized finite origin algebra has norm cokernel exactly \(R/2R\); the old trace-one polynomial requires a finite rank-four boundary layer. This is a restriction of the polynomial origin model, not of the full elliptic current ring. The actual simple-pole construction in [origin Ward transport](origin-ward-transport.md) passes outside that model. Written 2026-10-23.

## Scope

The [entry](../ENTRY.md) was read in full. The accepted [moving-origin construction](tate-ope-differential.md), [finite residue pushforward](collision-residue-pushforward.md), and [cyclic global transport](cyclic-global-transport.md) are inputs, not subjects of another review. Let \(R\) be the supplied mixed-characteristic integral DVR at the relevant prime. No unramifiedness or perfect integral VOA pairing is assumed.

Write \(x=q,\ y=\lambda q,\ t=q\tau\). The two actions on the normalized auxiliary origin are

\[
\begin{array}{c|ccc}
 r&g\lambda&gq&g\tau\\ \hline
 3&(1-\lambda)^{-1}&(\lambda-1)q&(\tau+1)/(\lambda-1)\\
 4&-\lambda^{-1}&\lambda q&(\tau+1)/\lambda.
\end{array}
\tag{1}
\]

The corresponding old trace-one polynomials are

\[
u_3=\frac{\tau^2}{\lambda},\qquad
u_4=-\frac{\tau^3}{\lambda(1+\lambda)}.
\tag{2}
\]

At three, put \(A_3=R[\lambda,\lambda^{-1},(\lambda-1)^{-1}]\). At four, put \(A_4=R[\lambda,\lambda^{-1}]\), retaining the divisor \(D=(\lambda^2-1)\). The latter is a collision-direction divisor on the original configuration line; its interpretation on the new cyclic plumbing plane is the one specified in [the global plumbing comparison](global-plumbing-comparison.md#the-actual-fourfold-deformation-plane). It is not assumed to be an additional node of the pointed Tate curve.

## The absolute and normalized finite lattice

Set \(C_r=A_r[[q]]\), and let

\[
(b_i)_{i=0}^{r-1}=
\begin{cases}
(0,1,\lambda),&r=3,\\
(0,1,1+\lambda,\lambda),&r=4.
\end{cases}
\]

There are two finite flat orbit algebras,

\[
B^{\rm abs}_r=C_r[t]/\prod_i(t+qb_i),\qquad
B^{\rm nor}_r=C_r[\tau]/\prod_i(\tau+b_i).
\tag{3}
\]

The first carries \(gt=t+q\); the second carries (1). The substitution \(t=q\tau\) is an equivariant injection. In the monic polynomial bases, its image and cokernel are exactly

\[
B^{\rm abs}_r=
\bigoplus_{k=0}^{r-1}C_r q^k\tau^k
\subset B^{\rm nor}_r,
\]

\[
B^{\rm nor}_r/B^{\rm abs}_r
\simeq\bigoplus_{k=1}^{r-1}C_r/(q^k)\,\tau^k.
\tag{4}
\]

The direct-sum display of the cokernel is a \(C_r\)-module description; the cyclic action can mix these displayed generators. Its length in the radial direction is (3) for \(r=3\) and (6) for \(r=4\). Thus the change to a normalized origin is a specific enlargement of a finite lattice, even before considering output-weight completion.

The dual residue calculation sees exactly the opposite powers. If \(F_q(t)=\prod_i(t+qb_i)\), the dual of \(B^{\rm abs}_r/C_r\) is represented by

\[
\frac{t^j\,dt}{F_q(t)},\qquad 0\leq j\leq r-2.
\tag{5}
\]

Indeed, the residue functional on \(C_r[t]/F_q\) takes a polynomial to the coefficient of \(t^{r-1}\) in its remainder. Its pairing is perfect because \(F_q\) is monic, and the annihilator of the constant submodule consists of numerator degree at most \(r-2\). This proof remains valid when the orbit divisor is nonreduced. With the base held fixed, (5) becomes

\[
q^{j+1-r}\frac{\tau^j\,d\tau}{F_1(\tau)}.
\tag{6}
\]

Consequently a comparison that merely replaces \(t\) by \(q\tau\) must account for these radial powers. A finite origin pushforward alone does not identify the two integral lattices.

This observation does **not** obstruct the actual elliptic substitution constructed below: there the geometrically defined origin function is itself divisible by \(q\). That divisibility supplies the missing powers before substitution.

## The ternary fixed direction

The normalized threefold algebra is already a disjoint union of three sections over \(A_3\). Equation (2) therefore extends across the fixed-direction divisor

\[
\lambda^2-\lambda+1=0.
\]

The exact polynomial degree needed for its trace-one element can be seen directly. On

\[
E_3=R[\lambda]/(\lambda^2-\lambda+1),\qquad
\zeta=\lambda-1,
\]

the shape is fixed, \(\zeta^2+\zeta+1=0\), and

\[
N_3(1)=3,\qquad
N_3(\tau)=\zeta^2-1,\qquad
N_3(\tau^2)=\lambda.
\tag{7}
\]

The first two norm values generate the proper ideal \((\zeta-1)\): use \(\zeta^2-1=\lambda(\zeta-1)\) and \((\zeta-1)^2=-3\zeta\). Degree two is therefore necessary and sufficient within this polynomial basis for a norm equal to one.

The absolute algebra has a different special fiber. At \(q=0\), it is \(E_3[t]/t^3\), and the cyclic action fixes both \(E_3\) and \(t\). Its norm is multiplication by three. The constant class has exact order three there, whereas it is a norm in the normalized algebra by (7). Formula (4) identifies the finite lattice change responsible for this difference.

## The fourfold finite norm calculation

For this section suppress \(q\), put \(A=R[\lambda,\lambda^{-1}]\), and use the finite algebra

\[
B=A[\tau]/F(\tau),\qquad
F=\tau(\tau+1)(\tau+\lambda)(\tau+1+\lambda).
\tag{8}
\]

Define

\[
s=1+\lambda,\qquad
Q_0=\tau(\tau+s),\qquad
e=-Q_0/\lambda,
\]

\[
\Lambda=(1-e)\lambda-e\lambda^{-1},\qquad
T=\lambda-\lambda^{-1}.
\tag{9}
\]

Because \(F=Q_0(Q_0+\lambda)\), \(e\) is an idempotent. Direct substitution gives

\[
ge=1-e,\qquad g\Lambda=\Lambda,\qquad
T=\Lambda-\Lambda^{-1}.
\tag{10}
\]

Thus the two quadratic components are exchanged by the generator. This is an integral decomposition; it does not separate the two roots within either quadratic component.

**Finite norm proposition.** One has

\[
\boxed{B^{C_4}=R[\Lambda,\Lambda^{-1}],\qquad
N_4(B)=(2,\Lambda+1).}
\tag{11}
\]

In particular,

\[
\widehat H^0(C_4,B)\simeq R/2R,\qquad
\widehat H^{-1}(C_4,B)=0.
\tag{12}
\]

**Proof.** Restriction to \(e=0\) identifies the \(C_4\)-invariant problem with the \(C_2=\langle g^2\rangle\)-invariant problem on

\[
C=A[\tau]/\tau(\tau+s),\qquad
g^2\tau=-s-\tau.
\]

This identification comes from the direct sum of two exchanged components, so its Tate cohomology is also the corresponding \(C_2\) Tate cohomology. An element \(a+b\tau\) is fixed only when \(b=0\), since its coefficient of \(\tau\) changes from \(b\) to \(-b\) and \(R\) is torsion-free. Its \(C_2\)-trace is \(2a-sb\). On this component \(\Lambda=\lambda\), which proves (11).

For odd Tate cohomology, \(2a=sb\) implies \(b=2c, a=sc\): multiplication by \(s\) is injective on \(A/2A\), including when \(R\) is ramified. The trace kernel is therefore generated by \(s+2\tau\), which is also \((1-g^2)\tau\). This proves (12). ∎

Explicit norm generators are

\[
N_4(e)=2,\qquad
N_4(-(1-e)\tau)=\Lambda+1,\qquad
N_4(e\tau/\lambda)=\Lambda-1.
\tag{13}
\]

For clarity, the norm is semilinear over \(A\); it is linear over the invariant ring in (11). Its values on the original polynomial basis are

\[
\begin{aligned}
N_4(1)&=4,\\
N_4(\tau)&=-T-2,\\
N_4(\tau^2)&=T^2+2\Lambda+4,\\
N_4(\tau^3)&=-T^3-3T-3(T+1)\Lambda-5.
\end{aligned}
\tag{14}
\]

The invariant subring of the original shape ring is \(A^{C_4}=R[T]\). Intersecting (11) with it gives

\[
N_4(B)\cap R[T]=(2,T).
\tag{15}
\]

Thus among scalar constants, exactly the multiples of two are norms in \(B\).

## The retained shape boundary

The relation between the original divisor \(D=\lambda^2-1\) and the invariant parameter is

\[
\Lambda^2-1
=(\lambda^2-1)\bigl((1-e)-e\lambda^{-2}\bigr),
\tag{16}
\]

where the second factor is a unit. Repeating the preceding quadratic-component argument over \(R[\lambda]/(\lambda^2-1)\) gives

\[
(B/DB)^{C_4}
=R[\Lambda,\Lambda^{-1}]/(\Lambda^2-1),
\]

\[
\widehat H^0(C_4,B/DB)\simeq R/2R.
\tag{17}
\]

In particular, the constant class has exact order two even with this collision divisor retained. This is stronger than the earlier norm calculation on the configuration with all diagonals inverted: adjoining the normalized origin itself already supplies a trace-two polynomial without a shape pole.

By contrast, the absolute algebra at \(q=0\) on this same divisor is

\[
R[\lambda,t]/(\lambda^2-1,t^4),\qquad
g\lambda=-\lambda,\quad gt=t.
\tag{18}
\]

Its invariant submodule is \(R[t]/t^4\), and its norm on \(a(t)+\lambda b(t)\) is \(4a(t)\). Its constant class has exact order four. This comparison again concerns the two explicitly different lattices in (4).

## The minimal pole extension

The prescribed trace-one element has the decomposition

\[
u_4=\frac{e\tau}{s}-\frac{s\tau}{\lambda}-e.
\tag{19}
\]

It has a pole only on the \(e\)-component over \(s=0\). On that component \(\tau\) is a unit, since \((\tau+1)(\tau+\lambda)=0\) has invertible constant coefficient. Adjoining \(u_4\) as a \(B\)-module therefore adds \(eB/s\). Its cyclic translate adds \((1-e)B/(\lambda-1)\). Together these are precisely

\[
\boxed{P=(\Lambda-1)^{-1}B.}
\tag{20}
\]

This is the smallest \(C_4\)-stable \(B\)-submodule of the localized algebra containing both \(B\) and \(u_4\). Its generated algebra is \(B[(\Lambda-1)^{-1}]\), which is smaller than localizing both components along the entire base divisor \(D\).

A simpler trace-one representative in \(P\) is

\[
v=-\frac{e\tau}{s}
=\frac{e\tau/\lambda}{\Lambda-1},\qquad
N_4v=1.
\tag{21}
\]

Equation (13) proves the norm identity. Moreover \(u_4+v=\tau^2/\lambda\in B\), so both primitives occupy the same single principal-part layer.

The resulting finite boundary module is

\[
K=P/B\simeq B/(\Lambda-1).
\tag{22}
\]

It is finite free of rank four over \(R\): its two exchanged components set \(\lambda=1\) and \(\lambda=-1\), respectively, and each remains a monic quadratic algebra in \(\tau\).

The connecting map gives an exact description of its relative norm class:

\[
\boxed{\widehat H^{-1}(C_4,K)\simeq R/2R,
\qquad [\overline{u_4}]\longmapsto[1].}
\tag{23}
\]

Indeed, multiplication by the invariant non-zero-divisor \(\Lambda-1\) identifies \(P\) with \(B\). Under this identification \(B\hookrightarrow P\) becomes multiplication by \(\Lambda-1\). On (12), \(\Lambda=-1\) and \(2=0\), so this inclusion induces zero in even Tate degree. Both odd Tate groups vanish by (12), and the long exact sequence proves (23). This records a concrete rank-four boundary obstruction for the old finite model, rather than only asserting that an invariant need not be a norm.

## The actual elliptic substitution and its limit

The [actual origin Ward construction](origin-ward-transport.md) supplies an elliptic function

\[
t(a)=q\Theta(a),\qquad
\Theta=Z(a/p_1,Q)+\lambda Z(a/p_2,Q)
-Z(a/p_3,Q)-\lambda Z(a/p_4,Q),
\tag{24}
\]

with \(gt=t+q\). Here \(Q=\lambda^2q^4\) and the actual retained positions satisfy \(p_i=q^{i-1}U_i\), with \(U_i\) units. Thus (24) directly supplies the radial divisibility needed in (4)–(6). No independent assertion that an arbitrary absolute-origin polynomial extends to the normalized lattice is needed.

It does not remove the literal shape pole of the old cubic expression. In the centered coordinate \(v_i=a/p_i-1\),

\[
\Theta=\frac{a_i}{v_i}+O(1),
\qquad (a_1,a_2,a_3,a_4)=(1,\lambda,-1,-\lambda).
\tag{25}
\]

At \(\lambda=-1\), these leading coefficients remain units. The marks have distinct radial valuations \(0,1,2,3\), so this shape specialization does not merge them on the Tate generic fiber. In particular,

\[
-\frac{\Theta^3}{\lambda(1+\lambda)}
\]

has a genuine simple pole along \(1+\lambda=0\), with cubic principal coefficient \(-1/\lambda\) at \(p_1\). Its shape residue is \(\Theta|_{\lambda=-1}^3\). This is a failure of the literal scalar coefficient to extend; it does not preclude a different cochain or a Ward-equivalent expression from extending.

There is already a polynomial trace-two expression that does extend:

\[
e(\Theta)=-\frac{\Theta(\Theta+1+\lambda)}{\lambda},
\qquad ge(\Theta)=1-e(\Theta),\qquad
N_4e(\Theta)=2.
\tag{26}
\]

The identity \(ge=1-e\) holds in the polynomial ring before imposing \(F=0\). Thus (26) is valid for the actual elliptic function, has pole order at most two at the retained marks, and has no pole on \(D\). The idempotence used in (9), however, depends on the finite relation \(F=0\); it is not asserted for \(e(\Theta)\). In particular, substitution \(\tau\mapsto\Theta\) does not factor through the finite orbit algebra (8).

The larger elliptic function ring supplies the stronger repair recorded in [origin Ward transport](origin-ward-transport.md): the cyclic list

\[
f_i=Z(a/p_{i+1},Q)-Z(a/p_i,Q),
\]

with its final quasiperiod correction, consists of elliptic functions with only simple poles at the retained marks and satisfies \(N_r f_1=1\). It has no \(1+\lambda\) denominator. This construction lies outside the polynomial origin algebra. After reduction to characteristic two and \(\lambda=1\), the action on \(\Theta\) is \(g\Theta=\Theta+1\), so \(g^2\Theta=\Theta\). Hence \(N_4\) is zero on every rational function of \(\Theta\) defined on that fiber. A function whose norm is one cannot belong to that subfield.

The finite algebra calculation therefore identifies what the old model forgot: its normalized origin can retain only the quotient of the cyclic action visible in \(\Theta\) on this fiber. Adding more polynomial powers, or completing them, cannot recover the missing orbit action there. The simple Tate-kernel differences retain additional actual origin data.

## Finite and infinite scope

The modules \(B\) and \(P\) are finite over the shape ring \(A\), and \(K\) is finite free of rank four over the DVR. This does not make a VOA-valued module \(M\otimes_A B\) finite over \(R\): the shape parameter and the completed output state space remain. Conversely, the obstruction in (23) already occurs in a rank-four \(R\)-module, so it is not explained away by those larger dimensions.

The actual elliptic repair avoids the polynomial shape obstruction. Its further finite pushforward and the role of \(H^1(\mathcal O)\) belong to [origin Ward transport](origin-ward-transport.md); the required comparison with the selected global Ward insertion belongs to [the global norm comparison](global-norm-comparison.md). No vanishing of that selected class is inferred from (21), (26), or the simple-pole trace-one identity alone.
