# Physical determinant jet and the missing quadratic diagonal

Research date: 2026-10-25. The [entry](../ENTRY.md) was reread in full. This note tests a concrete determinant-functor route to the [marked quadratic bar class](selected-quadratic-bar-extension.md). Nilpotent units in the actual critical state order give a multiplicative two-jet extension. Pushing its second-jet kernel through the actual matrix trace produces exactly the symmetric polar cocycle \(\operatorname{Tr}(XY)\), with a canonical determinant-one splitting.

The resulting extension has exponent two and zero commutator. The required quadratic extension instead has commutator \(\operatorname{Tr}(XY)\) and marked square \(c_2(I)\). Thus ordinary two-jet determinant coherence does not supply the needed refinement. The normalization that splits the determinant extension changes the marked second jet by precisely the selected phase. A different actual evaluation functional does realize the complete quadratic extension on an actual rank-two circle block, but a three-channel relation obstructs gluing these realizations through one linear functional. All units and their products below come from the actual finite physical order; no matrix saturation or unit evaluator is introduced.

## Actual state-order unit

Retain odd \(n\), even critical rank \(d\), and

\[
P=A_n,\qquad C=C_n\subseteq\operatorname{End}_R(P),
\qquad k=R/2R,\qquad \nu=n/12.
\tag{1}
\]

Let \(D\subseteq\operatorname{End}_k(P/2P)\) be the actual reduction image of \(C\). Write

\[
\mathfrak l=\{X\in D:\operatorname{Tr}X=0\},
\qquad G=(\mathfrak l,+).
\tag{2}
\]

The physical order has its integral critical identity and actual state representatives. By the common-cutoff projector and higher-star composition formula, every expression

\[
1+tX+t^2Y\in\operatorname{End}_k(P/2P)[t]/(t^3),
\qquad X,Y\in D,
\tag{3}
\]

is an actual finite state-order operator after nilpotent coefficient extension. It may be represented by the vacuum state plus critical-localized states in the coefficients of \(t\) and \(t^2\); its old-grade action is the identity. Products are represented by the corresponding actual higher-star state products through the cutoff. Its inverse is the finite expression

\[
(1+tX+t^2Y)^{-1}=1+tX+t^2(X^2+Y)
\tag{4}
\]

in characteristic two. These are units in the physical operator order, not asserted automorphisms of the entire vertex algebra.

Let \(\mathcal U\) be the group of (3) with \(X\in\mathfrak l\) and \(Y\in D\). Its multiplication is

\[
\boxed{
(X,Y)(Z,W)=(X+Z,Y+W+XZ).
}
\tag{5}
\]

The first-jet projection gives a central extension of actual groups

\[
0\longrightarrow(D,+)\longrightarrow\mathcal U
\longrightarrow G\longrightarrow0,
\tag{6}
\]

where \(Y\) in the kernel denotes \(1+t^2Y\). Centrality follows because every cross term with this kernel has degree at least three.

## Pushing the kernel through the actual trace

Push the central kernel of (6) along \(\operatorname{Tr}:D\to k\). This pushout is defined whether or not that trace is surjective. Equivalently, it is the group

\[
\mathcal V=G\times k,
\qquad
(X,a)(Z,b)=(X+Z,a+b+\operatorname{Tr}(XZ)).
\tag{7}
\]

The actual map from the unit group is

\[
\boxed{1+tX+t^2Y\longmapsto(X,\operatorname{Tr}Y).}
\tag{8}
\]

Thus this determinant-compatible central extension has the polar cocycle

\[
B(X,Z)=\operatorname{Tr}(XZ).
\tag{9}
\]

Its class is zero. The actual second exterior coefficient satisfies

\[
c_2(X+Z)+c_2(X)+c_2(Z)=\operatorname{Tr}(XZ),
\qquad X,Z\in\mathfrak l.
\tag{10}
\]

Consequently

\[
\boxed{
G\longrightarrow\mathcal V,
\qquad X\longmapsto(X,c_2(X))
}
\tag{11}
\]

is a group-homomorphic splitting. There is no division by two in this construction.

The group (7) is abelian: the trace in (9) is symmetric. Moreover

\[
(X,a)^2=(0,\operatorname{Tr}(X^2))=(0,0),
\tag{12}
\]

because \(\operatorname{Tr}(X^2)=(\operatorname{Tr}X)^2=0\). Every lift of every first jet therefore has order at most two after the trace pushout.

At the unpushed level, the commutator is

\[
[1+tX,1+tZ]=1+t^2[X,Z].
\tag{13}
\]

Its trace is zero. This records why the ordered crossed term in the quadratic extension cannot be recovered by tracing the matrix commutator in the unit-jet group.

## The splitting is exactly determinant normalization

The determinant on the actual free carrier gives

\[
\det(1+tX+t^2Y)
=1+t\operatorname{Tr}X
+t^2\bigl(\operatorname{Tr}Y+c_2(X)\bigr)
\pmod{t^3}.
\tag{14}
\]

For \(X\in\mathfrak l\), this is a character of \(\mathcal U\) with values in \(1+t^2k\). Its coefficient is precisely

\[
\boxed{\operatorname{Tr}Y+c_2(X).}
\tag{15}
\]

The splitting (11) sets (15) to zero. Thus the abstract coboundary in (10) has been identified with a specific physical determinant-one normalization of the second jet.

Under the actual circle-witness premise of [the reflection calculation](selected-reflection-obstruction.md#a-witness-in-the-actual-circle-order), there is an actual operator \(e\in C\) with \(e^2=e\) and \(\operatorname{Tr}e=1\). Its reduction gives an explicit actual second-jet representative of (11):

\[
\boxed{
\widehat s(X)=1+tX+t^2c_2(X)\overline e.
}
\tag{16}
\]

It has determinant one modulo \(t^3\). Products of these representatives agree with \(\widehat s(X+Z)\) after quotienting the second-jet kernel by its trace-zero part, because the trace of their difference is (10). No claim of equality of the full matrices is needed or made. Every term of (16) is in the actual state-order image.

The normalization changes the selected mark. Put \(m=d/2\). For the literal first-jet lift of the actual critical identity,

\[
g_I=1+tI,
\qquad
\det(g_I)=1+m t^2\pmod{t^3}.
\tag{17}
\]

The determinant-one representative is

\[
\widehat s(I)=1+tI+m t^2\overline e.
\tag{18}
\]

The added second-jet trace is \(m\). Under the fixed physical normalization its value is exactly

\[
\boxed{2\nu m=\nu d\pmod R.}
\tag{19}
\]

Thus setting this determinant to one has absorbed the marked phase by a definite additional actual second-jet term. It has not shown the literal mark's phase to vanish. In particular, an argument which treats (17) and (18) as the same normalized marked lift omits precisely the required second bit.

Even without a physical trace-one operator, the pushout splitting (11) exists and the same difference is the central scalar \(m\). The circle witness is used only to realize that central correction by the explicit physical operator in (16).

## Comparison with the required quadratic extension

The [quadratic bar construction](selected-quadratic-bar-extension.md) gives a different central extension \(\mathcal Q\) of the same actual label group. In a basis its cocycle is

\[
c(X,Z)=\sum_{i<j}(x_{ii}z_{jj}+x_{ij}z_{ji}).
\tag{20}
\]

Its central coefficient is normalized by multiplication by \(2\nu\). The exact identities are

\[
[(X,0),(Z,0)]_{\mathcal Q}
=(0,\operatorname{Tr}(XZ)),
\qquad
(X,0)^2_{\mathcal Q}=(0,c_2(X))
\tag{21}
\]

before that fixed coefficient identification. In particular, its marked lift over \(I\) has square \(m\).

Equations (12) and (21) prove two distinct obstructions to identifying the determinant jet extension with the quadratic extension while preserving its central coefficient and operator labels:

* If \(m=1\), the quadratic marked lift has order four, whereas every lift over \(I\) in \(\mathcal V\) has order at most two.
* If actual trace-zero circle operators satisfy \(\operatorname{Tr}(XZ)=1\), the quadratic lifts have nonzero central commutator, whereas \(\mathcal V\) is abelian.

The second witness is available under the normalized-pairing residual-rank-at-least-two premise. The first concerns the selected residual branch independently of that extra premise. These are statements about the displayed extensions and actual maps, not claims that every determinant-line or \(K_2\) construction must factor through (8).

The marked square in (21) is the Bockstein for the coefficient sequence

\[
0\longrightarrow(\tfrac12R)/R
\longrightarrow(\tfrac14R)/R
\xrightarrow{\,2\,}(\tfrac12R)/R
\longrightarrow0.
\tag{22}
\]

The parameter \(t\) in (3) is an independent nilpotent operator parameter. It is not the arithmetic factor two in (22), nor the cyclic parameter of a negative cyclic complex. The explicit exponent calculation shows why merely giving an operator two-jet does not provide that arithmetic Bockstein. A comparison between them must supply additional ordered or secondary data.

## An actual rank-two quadratic realization

Ordinary trace is not the only possible pushout of the central kernel in (6). For a linear functional \(\lambda:D\to k\), the corresponding extension has cocycle

\[
c_\lambda(X,Z)=\lambda(XZ).
\tag{23}
\]

Its square and commutator are

\[
(X,0)^2=(0,\lambda(X^2)),
\qquad
[(X,0),(Z,0)]=(0,\lambda([X,Z])).
\tag{24}
\]

To retain the quadratic refinement, the required condition is

\[
\boxed{\lambda(X^2)=c_2(X)\quad(X\in\mathfrak l).}
\tag{25}
\]

Polarizing (25) gives \(\lambda([X,Z])=\operatorname{Tr}(XZ)\), so the crossed condition is already included. If two bilinear cocycles have the same diagonal, their difference is symmetric alternating and is an additive-bar coboundary after choosing a binary coordinate basis. Thus (25) also gives the desired extension class, with an explicit coordinate coboundary as in the preceding quadratic-bar note. A canonical choice of all these primitives is not inferred.

There is a positive actual case. Suppose the normalized pairing \(S=\nu B\) has a unimodular rank-two summand. Its literal circle order contains all matrix units on that summand. Write \(e_{11}\) for one of its actual rank-one circle idempotents, and take the actual evaluation functional

\[
\boxed{\lambda(Z)=\operatorname{Tr}(e_{11}Z).}
\tag{26}
\]

On the trace-zero two-by-two block, write

\[
X=\begin{pmatrix}a&b\\c&a\end{pmatrix},
\qquad
Z=\begin{pmatrix}d&e\\f&d\end{pmatrix}.
\]

Then

\[
X^2=(a^2+bc)I_2,
\qquad c_2(X)=a^2+bc,
\qquad
\boxed{\lambda(XZ)=ad+bf=c(X,Z).}
\tag{27}
\]

Here \(c\) is exactly the quadratic cocycle (20) in this block, not only a cohomologous representative. Therefore the actual physical unit-jet group, pushed through the actual evaluation (26), realizes the full quadratic extension on this channel. For the actual rank-two identity \(e=e_{11}+e_{22}\), the lift \(1+te\) has square \(1+t^2e\), whose image is \(\lambda(e)=1\). It has the required order four after pushout. Its normalized marked square is \(2\nu\), the actual rank-two circle phase.

This construction uses a distinguished rank-one evaluator, not an ordinary cyclic trace: \(\lambda([e_{12},e_{21}])=1\). That failure of cyclicity is precisely what allows it to retain the crossed term that ordinary trace lost. The two-by-two block identity is not being substituted for the full critical identity unless that block is the full critical module.

## The three-channel gluing obstruction

The rank-two construction cannot in general be extended by choosing one linear evaluator for all actual channels. Suppose the normalized pairing has a unimodular summand of rank at least three. Its circle order contains three mutually orthogonal integral rank-one idempotents \(e_1,e_2,e_3\). Put

\[
f_{12}=e_1+e_2,\qquad
f_{23}=e_2+e_3,\qquad
f_{31}=e_3+e_1.
\tag{28}
\]

Each reduced \(f_{ij}\) is an actual trace-zero idempotent with \(c_2(f_{ij})=1\). They obey the actual additive relation

\[
\boxed{f_{12}+f_{23}+f_{31}=0\quad\text{modulo two}.}
\tag{29}
\]

Condition (25) would require \(\lambda(f_{ij})=1\) for all three, since \(f_{ij}^2=f_{ij}\). Applying \(\lambda\) to (29) would give \(0=1+1+1=1\), a contradiction. Thus

\[
\boxed{
\text{An actual normalized-pairing rank-three block prevents any single}
\ \lambda\text{ satisfying (25) on all trace-zero physical labels.}
}
\tag{30}
\]

Equivalently, the actual commuting pair \(f_{12},f_{23}\) has \(\operatorname{Tr}(f_{12}f_{23})=1\). Its unit-jet lifts commute already in the full group \(\mathcal U\), so no pushout of that group's central second-jet kernel can make their commutator equal the required nonzero quadratic one. This is a physical three-channel relation, without replacing the order by all matrices.

The obstruction concerns one linear central pushout of these ordinary unit jets. It does not exclude a further Steinberg extension or coherent higher correction. Such a construction must retain the relation (29) together with its nonadditive quadratic contribution, instead of gluing the rank-two evaluator choices as if they were one cyclic trace.

## Consequence for the native comparison

The actual state order, its higher-star products, the finite free critical module, and determinant multiplicativity produce the extension (6), the physical map (8), and the determinant splitting (11) without any dual-state substitution. This is a genuine multiplicative construction from actual mode operators.

Its ordinary-trace pushout realizes the already exact polar cocycle, not the marked quadratic refinement. The difference is measured concretely by the phase-changing normalization (18)–(19), the marked square, and the crossed commutator. A native collision comparison factoring only through this trace-pushed ordinary determinant-jet extension would therefore need extra data to recover either part of (21). The actual rank-two evaluator (26) is a positive quadratic realization, while the physical relation (29) identifies the first obstruction to assembling these channels through one linear functional.

An actual Steinberg or secondary determinant relation might retain data discarded by (8); none is excluded by this calculation. It must preserve the original marked lift rather than silently apply the determinant-one correction, and it must retain the ordered crossed contraction rather than trace only the commutator (13). The determinant return \(h=d!\det B_P\) and the energy-weighted traces in [the coupled determinant construction](determinant-twist-relative-order.md) remain unchanged. No unit evaluator or annihilation of the selected phase has been obtained.
