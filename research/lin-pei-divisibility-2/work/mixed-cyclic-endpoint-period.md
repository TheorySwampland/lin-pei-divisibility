# Mixed cyclic endpoint period

The explicit colored primitive forces the selected period to vanish for an ordinary degree-one cocycle. A total cyclic cocycle has a different equation: its degree-three component may absorb that period on the Connes image of the primitive. This is a precise formal possibility, not a construction of a Connes operator on the chiral collision complex. The negative completion, scalar pairing, and unit normalization must each be specified before using it.

## The actual input and the conditional enhancement

The [entry](../ENTRY.md) was reread in full. The [global unit cyclic period](global-unit-cyclic-period.md) supplies an actual relative collision chain

\[
P=(\mathcal P(v_n),-\Omega(v_n)),\qquad
bP=\sigma\in C_1,
\tag{1}
\]

where \(P\) has collision degree two, \(\sigma\) has degree one, and the current label is the actual \(d\mathbf1\). Its proposed selected value is

\[
\mu=\lambda n\dim V_n/12\pmod R.
\tag{2}
\]

No \(B(P)\) is currently defined by (1). For the following algebra, assume a specified enhancement to a nonnegative homological mixed complex, with

\[
b:C_j\longrightarrow C_{j-1},\qquad
B:C_j\longrightarrow C_{j+1},\qquad
b^2=B^2=bB+Bb=0.
\tag{3}
\]

This enhancement must include the actual colored primitive and its old correction. An independently constructed scalar Hochschild complex does not define \(B\) on (1) without a comparison.

Put \(|u|=-2\) and \(D=b+uB\). The negative and periodic chain modules are

\[
CC^-_k(C)=\prod_{j\geq0}u^jC_{k+2j},\qquad
CC^{\mathrm{per}}(C)=CC^-(C)[u^{-1}].
\tag{4}
\]

All statements below are integral over the coefficient DVR. At a finite sewing order one can equally work with the corresponding coefficient modules over \(R\); no injectivity of a Laurent-polynomial extension of \(F/R\) is presumed.

## The distinction between an endpoint and its cyclic lift

The unconditional mixed identity, once (3) exists, is

\[
\boxed{DP=\sigma+uBP.}
\tag{5}
\]

The right side is always a total boundary. The bare chain \(\sigma\) is a total cycle precisely when \(B\sigma=0\). If that condition holds, \(BP\) is a \(b\)-cycle and

\[
\boxed{[\sigma]=-[uBP]\quad\text{in }HN_1(C).}
\tag{6}
\]

Thus a \(b\)-boundary can retain a cyclic class. It can do so only through the extra component in (6); the canonical lift (5) has zero total period.

More generally let

\[
x=\sigma+ux_1+u^2x_2+\cdots\in CC^-_1(C),
\qquad x_j\in C_{1+2j},\qquad Dx=0.
\]

Then the exact equality

\[
x-DP=u\bigl((x_1-BP)+ux_2+u^2x_3+\cdots\bigr)
\tag{7}
\]

exhibits the parenthesized expression as a negative cyclic cycle of degree three. Every possible lift of this \(b\)-boundary therefore obtains its homology class from the higher negative cyclic filtration. Specifying only the leading endpoint does not specify that class or its period.

## A scalar total cochain and its topology

Give \(T=F/R\) the discrete topology and the chain product (4) its \(u\)-adic topology. A continuous scalar functional of degree one has a finite expression

\[
\Phi\!\left(\sum_{j\geq0}u^jx_j\right)
=\sum_{j=0}^{N}\phi_j(x_j),
\qquad \phi_j:C_{1+2j}\longrightarrow T.
\tag{8}
\]

Continuity gives a uniform cutoff \(N\), since an open neighborhood of zero must lie in the kernel. An arbitrary infinite list of component maps does not define a scalar pairing into \(F/R\). Additional convergence or a different complete target would be extra data. A uniform torsion exponent can sometimes make a specified infinite formula eventually zero, but this has to be checked for that formula.

The exact cocycle equations for (8) on the negative complex are

\[
\boxed{
\phi_jb+\phi_{j+1}B=0\quad(0\leq j<N),
\qquad \phi_Nb=0.
}
\tag{9}
\]

Consequently

\[
\boxed{\phi_0(\sigma)=-\phi_1(BP),}
\tag{10}
\]

where the right side is zero if there is no degree-three component. Equation (10), rather than \(\phi_0(\sigma)=0\), is the necessary condition for a general total cochain. It also gives

\[
\Phi(DP)=\phi_0(\sigma)+\phi_1(BP)=0.
\tag{11}
\]

A nonzero value of the leading component alone is not a nonzero period of the boundary (5).

Because \(C_j=0\) for \(j<0\), the degree-one periodic and negative chain modules coincide, while

\[
CC^{\mathrm{per}}_2(C)
=u^{-1}C_0\oplus CC^-_2(C).
\]

Hence the additional condition for the same continuous functional to be a periodic cocycle is exactly

\[
\boxed{\phi_0B=0\quad\text{on }C_0.}
\tag{12}
\]

There is a separate convention that must not be conflated with (8). If one defines cohomological negative cochains as \(C^\bullet[[v]]\), with \(C^r=\operatorname{Hom}_R(C_r,T)\), \(|v|=2\), and differential \(b^*+vB^*\), their total degree one contains only \(C^1\). A degree-three correction would occur as \(v^{-1}\phi_1\), and so is excluded from that particular negative cochain complex. The continuous dual of negative chains in (8) has a different completion convention. All component equations here have been derived directly from the stated chain complex, avoiding an identification of those two dualizations.

## Finite extension and primitive condition

For one higher correction, fix \(\phi_0:C_1\to T\). There exists \(\phi_1:C_3\to T\) satisfying

\[
\phi_0b+\phi_1B=0,\qquad \phi_1b=0
\tag{13}
\]

if and only if

\[
\boxed{
Bx\in bC_4\ \Longrightarrow\ \phi_0(bx)=0
\qquad(x\in C_2).
}
\tag{14}
\]

Indeed, prescribe \(\phi_1([Bx])=-\phi_0(bx)\) on the image of \(B:C_2\to C_3/bC_4\). Condition (14) is precisely well-definedness. Injectivity of \(F/R\) over the DVR extends that prescription to the quotient. This sufficiency statement concerns \(R\)-linear scalar cochains; a family required to be linear over a larger parameter ring needs its own extension argument. For periodic cochains add (12). If normalization requires \(\phi_1\) to vanish on a submodule \(N_3\), replace \(bC_4\) in (14) by \(bC_4+N_3\).

In particular, \(BP\in bC_4+N_3\) forces \(\mu=0\) for every such one-correction extension. This is an exact obstruction on the permitted higher component, not an assertion that unit normalization automatically gives that inclusion.

For more components, (9) is the complete finite system. Equivalently one can use the finite chain complex \(CC^-/u^{N+1}\), divide its degree-one module by its degree-two boundaries, and ask whether the prescribed selected and normalization values define a linear functional on that quotient. Injectivity of \(T\) then supplies the remaining extension. This formulation keeps all simultaneous compatibility conditions; the separate existence of each component is not enough.

For the bare endpoint to be a negative cyclic boundary with constant primitive \(P\), the necessary and sufficient condition is a compatible sequence

\[
P_0=P,\quad P_j\in C_{2+2j},\qquad
\boxed{bP_j=-BP_{j-1}\quad(j\geq1).}
\tag{15}
\]

The primitive is \(\sum_{j\geq0}u^jP_j\). At finite truncation \(u^{N+1}=0\), only the first \(N\) equations are required. A finite polynomial primitive additionally requires \(BP_N=0\). Every next obstruction is the class of \(BP_{j-1}\) in the appropriate odd \(b\)-homology, after the preceding choices have been made. In particular (15) implies \(B\sigma=0\).

A compatible infinite sequence is stronger than unrelated solutions at every finite length; an inverse-limit assertion needs its own hypothesis. Every continuous scalar cocycle with cutoff \(N\) already kills the endpoint if the first \(N\) equations in (15) can be solved. This follows either from the truncated primitive or directly by telescoping (9).

A general periodic primitive of degree two can also have a term \(u^{-1}P_{-1}\), \(P_{-1}\in C_0\). Its constant equation is

\[
\boxed{bP_0+BP_{-1}=\sigma,}
\tag{16}
\]

followed by (15) for \(j\geq1\). If the constant term is required to remain the actual \(P\), then \(BP_{-1}=0\), and the extra periodic term does not remove any of its higher obstruction. Without that restriction, (16) is an additional comparison to be supplied. In homology, periodic vanishing is equivalently vanishing after some multiplication by \(u\) in negative cyclic homology; it does not follow just from \(bP=\sigma\).

## What unit and relative normalization actually impose

The actual cotangent vertex algebra has the split unital projection

\[
W=A\oplus\epsilon U\longrightarrow A.
\tag{17}
\]

It kills the exactly-one-dual-color part. If a genuine cyclic construction is functorial for (17) and preserves color, its relative mixed complex contains \(P,\sigma,BP\) in that part. Normalization on the color-zero unit fixes no value on \(BP\). Relative normalization therefore does not, by itself, turn (10) into zero. The projection (17) must also be distinguished from scalar vacuum projection: scalar vacuum projection is not a homomorphism for all OPE products, since singular products of positive states can have nonzero vacuum output.

For any actual normalized bar comparison, the exact requirement is that each \(\phi_j\) factor through the specified unit-degeneracy quotient. In ordinary normalized Hochschild notation, \(1|a|b\) is allowed: only the barred slots are reduced modulo the scalar unit. For example,

\[
B(a|b)=1|a|b-1|b|a.
\tag{18}
\]

Thus the unit inserted by \(B\) in its leading slot is not automatically a degenerate chain. If a comparison sends the actual \(P\) to a normalized Hochschild tensor containing a literal scalar-unit input, its Connes image is zero: every summand of \(B\) puts that input into a barred slot. But the field label \(d\mathbf1\) with a nonconstant collision kernel has not been identified with such a tensor. A vacuum label alone does not establish this degeneracy in the chiral carrier.

An even stronger requirement that every higher component vanish whenever any input, including the leading one, is the unit would kill (18). That is an additional normalization, and cannot be substituted for ordinary Hochschild normalization. Likewise requiring each component separately to be an ordinary closed cyclic cochain removes the cancellation allowed by (9); a general total mixed cocycle does not have that property.

## A minimal formal alternative

The following mixed complex shows that \(bP=\sigma\), a split augmentation, and unit normalization alone do not force the leading period to vanish. Let

\[
C_0=R\mathbf1,\qquad C_1=T_d\sigma,\qquad
C_2=T_dP,\qquad C_3=T_dq,
\qquad T_d=R/dR,
\]

with all other groups zero, and define

\[
bP=\sigma,\qquad BP=q,
\]

with every other \(b\) and \(B\) zero. The mixed identities hold. Projection to \(R\mathbf1\) is a split mixed augmentation. For every \(\mu\in F/R\) with \(d\mu=0\), the two components

\[
\phi_0(\sigma)=\mu,\qquad \phi_1(q)=-\mu
\tag{19}
\]

give a continuous negative and periodic cocycle. Unit normalization on the direct scalar summand can be imposed independently. The bare endpoint is a total cycle and represents \(-uq\); the boundary \(DP=\sigma+uq\) has total value zero. This is a mixed-complex example only, not a claimed realization by the actual vertex-algebra collision diagram.

The viable next alternative is therefore specific: construct a genuine mixed enhancement containing (1), calculate \(BP\) and the permitted normalization quotient, and produce the component required by (10). If a selected total cycle is meant to retain \(\mu\), its higher correction in (7) must also be identified. Conversely, proving a tower (15), or proving that the allowed higher cochains kill \(BP\), supplies a genuine no-go. Neither outcome follows from the colored primitive alone, and an ordinary cotangent sphere functional still does not supply the selected normalization.
