# Native cyclic face test

Status: the cyclic three-point tensor does not yet give the face and degeneracy identities needed for a native Connes operator. Two explicit low-degree calculations identify the failures of the direct constructions: constant unit insertion has zero collision residue, while its global Cauchy repair has the nonzero root-transport defect \(i_t-i_1\); the ordinary normal product has a nonzero associator on an actual one-dual-color conformal tensor. These are concrete chain-level tests, not an assertion that every derived cyclic enhancement is impossible. Written 2026-10-23.

## Required cyclic data

The [entry](../ENTRY.md) was read in full. Keep the actual cotangent vertex algebra and the global colored collision construction of [the unit-current primitive](colored-unit-current-primitive.md). All formulas below use the original vacuum and coordinate-stable integral model. No perfect pairing on the torsion quotient is assumed.

There is a precise general construction against which to test a proposed enhancement. A cyclic operad with multiplication requires

\[
\mu\circ_1\mu=\mu\circ_2\mu,\qquad
\mu\circ_1e=\mu\circ_2e=\mathrm{id},\qquad
\tau_2\mu=\mu.
\tag{1}
\]

An invariant perfect pairing can supply the cyclic operation, but does not supply the first two identities. These are the hypotheses of [Menichi, Theorem 1.3 and Definitions 2.4/3.11](https://arxiv.org/pdf/math/0311276).

The chain-coefficient version additionally requires a root operation \(\bullet_0\). If the cyclic operators are \(t_n\), the actual face and unit operations are

\[
d_i=\mu\bullet_i\quad(i<n),\qquad
d_n=\mu\bullet_0t_n,\qquad
s_j=e\bullet_{j+1},\qquad
s_{-1}=e\bullet_0=t_{n+1}s_n.
\tag{2}
\]

On normalized chains the resulting Connes operator is

\[
\boxed{
B_nx=\sum_{i=0}^{n}(-1)^{ni}s_{-1}t_n^ix.
}
\tag{3}
\]

This construction works over a general commutative coefficient ring and uses no division by two or three. The hypotheses and formula are [Kowalzig, Definition 3.1, Proposition 3.5 and equation (3.8)](https://arxiv.org/pdf/1312.1642).

Already in low degree one must verify

\[
t_1^2=t_2^3=1,\qquad
d_0t_2=d_2,\quad d_1t_2=t_1d_0,\quad d_2t_2=t_1d_1,
\]
\[
s_0t_1=t_2^2s_1,\qquad s_1t_1=t_2s_0.
\tag{4}
\]

Moving-field permutation on configuration space does not include the root operation in (2). For the original colored modules, the main dual state is in \(U/C\), while an auxiliary or integrated dual state is in \(U\); literal root permutation is not even typed on that carrier. Passing to \(U/C\) in all dual positions removes this first module mismatch, but does not establish (4).

## Constant insertion is not the needed degeneracy

Consider the actual local collision operation

\[
d_1(a\otimes b;f)
=\operatorname{Res}_x f(x)Y(a,x)b.
\tag{5}
\]

If a new unit-labelled point is inserted by ordinary pullback of the old coefficient, its kernel in the new relative coordinate is regular. In particular,

\[
\boxed{
d_1(\mathbf1\otimes a;1)
=\operatorname{Res}_x a\,dx=0.
}
\tag{6}
\]

Thus this geometric unit pullback cannot be the simplicial degeneracy satisfying \(d_is_i=\mathrm{id}\). A pole is needed:

\[
d_1(\mathbf1\otimes a;x^{-1})=a.
\tag{7}
\]

On the proper Tate curve an actual global scalar differential cannot have just this one simple residue. The Cauchy repair has the compensating residue at the retained main mark. Its two unit faces therefore land in different rooted coefficient copies. Identifying these copies is an additional operation, not a consequence of (7).

This explains the exact unit-face cancellations in [the global ternary calculation](colored-ternary-unit-rotation.md). Inserting an allowed scalar state together with a Cauchy factor is a genuine collision operation, but its extra main and auxiliary faces prevent it from being declared the extra degeneracy in (3).

## The first mixed identity has a root defect

Use the fully typed torsion-colored option

\[
W'=A\oplus\epsilon M,\qquad
J'=I\oplus\epsilon M,\qquad
W'_{\mathrm{aux}}=A_I^\circ\oplus\epsilon M,\qquad M=U/C.
\tag{8}
\]

These are actual vertex-algebra/module quotients. For a positive homogeneous \(v\in M\), let

\[
i_1(v)=\epsilon v\otimes\mathbf1,\qquad
i_t(v)=\mathbf1\otimes\epsilon v.
\]

The direct analogue of the Hochschild formula \(B_0(v)=1\mid v\) is the actual global color-moving chain

\[
\boxed{
B_0^{\mathrm{Cau}}(v)
=[D_{\epsilon v};\mathbf1\otimes\mathbf1].
}
\tag{9}
\]

Its full differential is

\[
\boxed{
bB_0^{\mathrm{Cau}}(v)
=i_t(v)-i_1(v).
}
\tag{10}
\]

Indeed, the main residue of the Cauchy current on the vacuum is \(-\epsilon v\), and the auxiliary residue is \(+\epsilon v\). Every other mode annihilates the corresponding vacuum. The usual node pairing is retained.

Since the degree-zero differential is zero, (10) is exactly the defect \(bB_0^{\mathrm{Cau}}+B_{-1}^{\mathrm{Cau}}b\) of this candidate. It is nonzero on chains whenever \(v\ne0\): the two terms lie in the distinct direct summands

\[
(\epsilon M\otimes A_I^\circ)\oplus(A\otimes\epsilon M),
\]

and projection to the auxiliary dual summand sends the defect back to \(v\). The failure therefore persists even for a nonzero \(d\)-torsion coefficient. It is not an averaging denominator.

The defect is a root-transport boundary, so it vanishes on ordinary coinvariants. That fact cannot establish the mixed identity on chains. A root coequalizer or a coherent root-transport resolution could repair (10), but its higher faces and its effect on the selected cyclic normalization would have to be specified. Subtracting the same Cauchy transport from (9) merely gives the zero operator; it does not produce a nontrivial Connes comparison.

In the integral-lift version with integrated dual labels in \(U\), (9) is instead a map on a chosen lift \(v\in U\); its two outputs are \(i_t(v)\) and \(i_1(\bar v)\). Thus the lift-period issue appears before the low-degree mixed identity can even be phrased on \(M\).

## A strict state multiplication also fails

A second direct attempt is to use the actual ordinary normal product

\[
a*b=a_{-1}b
\tag{11}
\]

as the multiplication in (1). It has the genuine two-sided vacuum unit. Its associator is nevertheless the explicit OPE expression

\[
\boxed{
(a*b)*c-a*(b*c)
=\sum_{j\ge0}a_{-j-2}(b_jc)
+\sum_{j\ge0}b_{-j-2}(a_jc).
}
\tag{12}
\]

This follows by taking the \((-1,-1)\) case of the integral iterate identity. Both sums are finite on every input, and no division occurs.

There is a uniform nonzero witness in the actual target. Write the central charge as \(c_{\mathrm{Vir}}=24n\), and take the one-dual-color triple \((\omega,\omega,\epsilon\omega)\). Equation (12) gives

\[
\boxed{
\operatorname{Assoc}(\omega,\omega,\epsilon\omega)
=\epsilon\left(
2L_{-3}^{\,2}\mathbf1
+4L_{-4}L_{-2}\mathbf1
+c_{\mathrm{Vir}}L_{-6}\mathbf1
\right).
}
\tag{13}
\]

Only \(\omega_0\omega=T\omega\), \(\omega_1\omega=2\omega\), and \(\omega_3\omega=(c_{\mathrm{Vir}}/2)\mathbf1\) contribute. Apply \(L_6\) to the uncolored state in parentheses. The Virasoro commutator gives

\[
56c_{\mathrm{Vir}}+\frac{35}{2}c_{\mathrm{Vir}}^2
=672n(15n+2)\ne0.
\tag{14}
\]

This proves nonvanishing over the characteristic-zero DVR for every target \(n>0\), without a positivity or unitarity argument. The displayed integer is used only to prove nonvanishing; no division by it is made. Multiplying the conformal labels by allowed nonzero integral scalars retains the same failure on the free model.

For the raw Hochschild formulas built from a possibly nonassociative product,

\[
b_1b_2(a_0,a_1,a_2)
=\operatorname{Assoc}(a_0,a_1,a_2)
+\operatorname{Assoc}(a_1,a_2,a_0)
+\operatorname{Assoc}(a_2,a_0,a_1).
\tag{15}
\]

Hence on \((\epsilon\omega,\omega,\omega)\) this is three times (13), still nonzero over the supplied DVR. The ordinary normal-product bar is not a chain complex on this actual colored state space. Its failure cannot be repaired just by imposing the sphere order-three symmetry.

The higher residue/OPE construction does have \(d^2=0\), because it retains precisely the additional collision, transport, and main-point faces omitted by the strict product (11). Thus (13) is not a defect of the existing global collision diagram. It is an explicit obstruction to replacing that diagram by a strict ordinary cyclic bar with product (11).

## The sphere tensor and the missing root comparison

The actual cotangent pairing gives the finite integral sphere rotation

\[
r(a,b,c)=
\bigl((-1)^{L_0}c,\ e^{-L_1}a,\ e^{-L_1}(-1)^{L_0}b\bigr),
\]
\[
r^3=1,\qquad
B_W(c,Y(a,1)b)=B_W\bigl((r(a,b,c))_3,
Y((r(a,b,c))_1,1)(r(a,b,c))_2\bigr).
\tag{16}
\]

This is genuine cyclicity of a closed vertex operation. Equations (6), (10), and (13) show why it does not establish the additional requirements (1)–(4). In particular, the cyclic operator of a Hochschild coefficient complex must move the rooted coefficient state into the field list and restore its coordinate and scalar kernel. Permuting only the already moving variables does not do that.

There is also a structural difference in the differential. With three moving fields and one rooted coefficient, the full chiral boundary has all six pairwise collision types. A four-slot cyclic Hochschild boundary has only the four adjacent types. The middle-main and nonadjacent moving-field collisions remain actual terms in the global formulas. A native cyclic construction must encode those extra faces through its geometric/derived multiplication data, rather than omit them to match the ordinary bar face count.

These calculations provide specific first tests for a construction based on the native derived chiral Zhu algebra or on a cyclic resolution of the rooted configuration diagram. It must supply coherent root transport correcting (10), actual unit degeneracies with all compensating residues, and associative composition up to the explicit OPE homotopies behind (12). The source result for a generic sewn coefficient bimodule does not supply those structures automatically.

No \(B(\mathcal P(v))\) is assigned by this note. The scalar-slot mixed complex of [the geometric normalization calculation](colored-cyclic-normalization.md) remains an honest separate comparison, while (10) is the first direct mixed-identity defect in the rooted chiral carrier itself.
