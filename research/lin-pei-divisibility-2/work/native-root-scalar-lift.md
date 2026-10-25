# Native root scalar lift

Research date: 2026-10-25. The [entry](../ENTRY.md) and current next step were read in full for batch 33 from `ad4ed3f`. The actual root-correction kernel supplies a native relative two-cycle whose old scalar connecting period is nonzero. Its free scalar relation is an explicit collision chain, not a zero relation. This gives a concrete obstruction to identifying the newly constructed scalar unary Moore class, including the pole-stress cycle, with the required native kernel component merely by matching its value. The same root cycle has an exact marked derivative represented by ordinary current products. This supplies a useful compatibility test for an actual bar comparison.

The companion [integrated-tail calculation](integrated-tail-kernel-class.md) constructs actual cycles in the current bar with the right free dual-label placement. Their comparison with the geometric cycle below remains unconstructed. No scalar source cone is treated as a cancellation of the original selected period.

## The root correction gives an actual relative cycle

Retain the standing scalar lattice \(I_0=dR\mathbf1\), free dual lattice \(U\), and main quotient \(M=U/C\). Let

\[
E_d=d\mathbf1\,\frac{dz}{z},
\qquad
L_t(x,y)=Z(x/y)-Z(x/t)+Z(y)-Z(t).
\tag{1}
\]

For a homogeneous free label \(v\in U\), let \(\mathcal Q(v)\) be the actual two-field chain with labels \((d\mathbf1,\epsilon v)\), vacuum coefficients, and scalar kernel \(L_t\). The complete face computation in [root transport](root-transport-resolution.md#the-correction-has-an-explicit-old-face) gives

\[
\boxed{b\mathcal Q(v)=i\mathsf e(\bar v),
\qquad
\mathsf e(\bar v)=[E_d;\epsilon\bar v].}
\tag{2}
\]

The first auxiliary and diagonal faces cancel through the actual state product \((d\mathbf1)_{-1}\epsilon v=d\epsilon v\). The second main face is the displayed old current. In particular (2) retains the fused face and is not inferred from the zero total scalar action.

Use the original ordinary old-current source \(O\), with its ordinary unary relations retained, and the actual collision enlargement \(Y\). Its relative cone has differential

\[
\partial(y,o)=(by+io,-b_Oo).
\tag{3}
\]

Since \(\mathsf e(\bar v)\) is closed, (2) supplies the genuine relative two-cycle

\[
\boxed{\mathcal R_v=(\mathcal Q(v),-\mathsf e(\bar v)).}
\tag{4}
\]

This is not a newly assigned formal source generator. Both entries in (4) are actual specified chains. It is also the cycle that controls the old-component change when the original colored primitive is replaced by its globally unrooted scalar kernel: the replacement is \(\widehat P(v)=P(v)+Z(t)\mathcal Q(v)\), together with the compensating change of the old term. Thus \(Z(t)\mathcal R_v\), rather than \(Z(t)\mathcal Q(v)\) alone, is the corresponding relative cycle.

## The scalar old period proves nonvanishing

Take the free scalar dual state \(v=\mathbf1\). Its main coefficient is \(\bar{\mathbf1}\in M_0=R/dR\). The [nodal old scalar-period calculation](nodal-old-scalar-period.md) constructs an actual detector on the whole ordinary old-current module bar, not only its Virasoro subalgebra. At the node it combines the vacuum coefficient projection with the scalar-current residue character normalized by the allowed basis \(E_d\).

More precisely, the old current coefficient at the retained node has the mode bound preserving the positive-weight part of the main module. The vacuum projection to \(R/dR\) is therefore equivariant with trivial target. The scalar residue character sends \(E_d\) to one and kills actual old brackets. On a module-bar one-chain its first augmentation derivative gives a closed functional with

\[
\boxed{\mathcal D_{\rm old}(\mathsf e(\bar{\mathbf1}))=1\pmod d.}
\tag{5}
\]

Ordinary unary images have zero scalar residue, so they are also killed. The state \(\bar{\mathbf1}\) is already annihilated by \(d\). Hence \([\mathsf e(\bar{\mathbf1})]\) has exact order \(d\) in this old homology, meaning annihilator ideal \(dR\). A hypothetical full-sewing boundary would specialize to a nodal boundary and contradict (5).

The connecting map of (3) sends (4) to \(-[\mathsf e(\bar{\mathbf1})]\). Consequently

\[
\boxed{[\mathcal R_{\mathbf1}]\ne0.}
\tag{6}
\]

The conclusion concerns the specified source \(O\). If the old source is enlarged by additional state-product collision chains, extension of (5) to those chains is an additional requirement. No assertion that the detector automatically extends to the full old collision complex is used here.

Equation (6) also does not prove that \(\mathcal R_{\mathbf1}\) has exact order \(d\). Its image under the connecting map has that order; its own \(d\)-multiple retains the free integrated label, as follows.

## The free scalar relation is a collision lift period

The primitive \(\mathcal Q\) is linear on the actual free lattice. Thus for every \(c\in C\),

\[
\mathcal R_{v+c}-\mathcal R_v=(\mathcal Q(c),0),
\qquad b\mathcal Q(c)=0.
\tag{7}
\]

In particular,

\[
\boxed{d\mathcal R_{\mathbf1}
=(\mathcal Q(d\mathbf1),0).}
\tag{8}
\]

The right side is an actual free-\(C\)-labelled lift cycle. It is not erased by the fact that the main coefficient \(d\bar{\mathbf1}\) vanishes. This is exactly the distinction between the free integrated label and the torsion main coefficient.

Now consider the actual scalar constant Moore pair in the [ordinary unary source](old-unary-source-period.md#the-constant-kernel-in-the-free-source-cone): after its integrated-field shift it has generators

\[
u_2=\epsilon\mathbf1,\qquad
c_3=d\epsilon\mathbf1,\qquad
\partial c_3=d u_2.
\tag{9}
\]

A chain map from this source to (3) that sends its scalar generator to the actual cycle \(\mathcal R_{\mathbf1}\) must send the relation generator to an actual degree-three chain \(W\) satisfying

\[
\boxed{\partial W=(\mathcal Q(d\mathbf1),0).}
\tag{10}
\]

Conversely, such a chain supplies this particular two-cell map. The obstruction is therefore precisely the displayed native lift period, rather than a failure to choose a numerical scalar representative. There is no supplied chain \(W\) in this note.

The same test applies to a scalar multiple \(r\mathcal R_{\mathbf1}\): its required relation is a filling of \(r\mathcal Q(d\mathbf1)\). Multiplying by a geometric unit does not remove that condition. Multiplying by a positive power of the sewing parameter retains it as an actual parameter-dependent relation; no inverse sewing parameter is licensed.

## The pole-stress cycle has a different annihilator obligation

The [actual pole-current construction](pole-quarter-source-transgression.md) uses integral old kernels \(F_j=\binom DjZ\). For the dyadic pair \(F_2,F_4\), its scalar normalization defect has

\[
\Lambda(F_2,F_4)=Q^2u(Q),\qquad u(0)=-5\in R^\times.
\tag{11}
\]

The corresponding total current–Spencer cycle is homologous to an explicit scalar multiple of the constant zero-form. Thus it lies in the scalar Moore source (9), with its literal \(d\)-relation retained. The same statement applies to the ternary pole defect on its stated scalar source. This is substantive actual multiplication data, but it does not change (10).

In particular, an image of that Moore class in any homology group is annihilated by \(d\). Suppose a proposed identification is intended to supply a class \(\eta\) with the prescribed original relation

\[
Z=a\eta.
\tag{12}
\]

If \(d\mid a\), every homomorphism from the Moore quotient forces \(a\eta=0\). It therefore cannot preserve a known nonzero \(Z\). At the ternary scalar order three and at the quarter scalar order four with the corresponding relation coefficient, this is a genuine annihilator obstruction, not merely a mismatch of names or degrees. In other cases one must retain the actual ideals \((a)\) and \((d)\); no uniform replacement of them is made.

The free constant zero-form before passing through its Moore relation is different. It can in principle map to a class with nonzero \(d\)-multiple, but its free-\(C\) relation must then be represented by a nontrivial extension. Equation (8) is an actual geometric instance of exactly that retained extension. Matching a pole-stress scalar to the constant generator is not a construction of its relation chain.

## The marked derivative is an actual current product

There is a further direct identity on the geometric cycle. Hold the state label \(v\) fixed in its given frame and differentiate with \(D_t=t\partial_t\). Since \(P(z)=-D_zZ(z)\), the actual root kernel satisfies

\[
\boxed{D_tL_t(x,y)=P(t)-P(x/t).}
\tag{13}
\]

The right side is independent of \(y\). It has no moving-diagonal pole. Define the genuine scalar current and old dual current

\[
A_t=J_{d\mathbf1}\bigl(P(t)-P(z/t)\bigr),
\qquad K_v=J_{\epsilon v}(1).
\tag{14}
\]

On the scalar family \(v=\mathbf1\), both currents are central and have zero total vacuum action. Their external product is therefore an actual two-current cycle. Formula (13) identifies

\[
\boxed{D_t\mathcal R_{\mathbf1}
=\bigl([A_t,K_{\mathbf1};\mathfrak v],0\bigr),}
\tag{15}
\]

with the same ordered external-product convention as (2). The old component has derivative zero. Every face in (15) is accounted for: no diagonal residue remains; the scalar double-pole differential has zero marked residue; and the old logarithmic dual scalar has its retained, cancelling node action. The two sides use the accepted full node representatives. This calculation does not introduce a quasiperiodic primitive of \(P\).

The right side of (15) has its established current-to-bar image in the Hopf section. Consequently any actual horizontal native comparison extending that current map would make the retraction-kernel component of the image of \(\mathcal R_{\mathbf1}\) horizontal in the marked parameter: differentiating \(p-J\rho p\) kills the image of (15). This is a necessary compatibility test, not the construction of the comparison or its initial value.

The kernel \(L_t\) is also invariant under \(t\mapsto Qt\): the two constant changes in its \(Z\)-terms cancel. The cycle (4) therefore has its specified deck behavior before any current-bar comparison. Equal horizontality or deck behavior of two candidate classes is insufficient to identify them.

## An actual free-tail candidate retains the same relation type

The [integrated-tail calculation](integrated-tail-kernel-class.md) gives a complementary actual bar class. Write \(\mathsf A=U(\mathfrak g)\), \(\mathsf N=\mathsf M\otimes\mathsf A\), and let \(\mathfrak v\) be the vacuum coefficient. The old dual logarithmic current

\[
K_{\mathbf1}=\epsilon\mathbf1\,dz/z
\]

is retained as an integrated dual label, rather than a main coefficient. Then

\[
\boxed{\eta_{\log}
=B\bigl((\mathfrak v\otimes K_{\mathbf1})[E_d]\bigr)}
\tag{16}
\]

is a literal two-cycle in the actual one-coefficient mixed bar, annihilated by both \(\rho\) and \(\rho e\). The scalar current is central with zero total action, so the chain inside \(B\) is already closed. Its marked derivative is zero. Its free relation is

\[
d\eta_{\log}
=B\bigl((\mathfrak v\otimes K_{d\mathbf1})[E_d]\bigr),
\tag{17}
\]

which retains the free integrated \(d\epsilon\mathbf1\) label. It is not zero merely because \(d\bar{\mathbf1}=0\) in the main coefficient.

This avoids the explicit failure of coefficient-color tail candidates: moving that color between the two marked coefficients gives an actual bar boundary, and their relevant annihilator multiple is then zero. The integrated tail in (16) lies in a different actual summand. Its nonvanishing is detected in the specified scalar/dual current subdiagram; extension of that detector through all stress and noncentral returns is still required.

There are now actual chains on both sides with the correct free-label issue: (8) geometrically, and (17) in the bar. They have not been identified. A map on \(\mathcal Q\) must first satisfy its old-current boundary (2), then compare the free-label cycle \(\mathcal Q(d\mathbf1)\) with (17), and finally preserve the original selected \(\Gamma\) and \(Z\). The nonzero old period (5) prevents simply declaring the old component irrelevant. The marked derivative (15) supplies an additional exact check of such a map.

The full original root resolution \(Q_M=(C\to U)\) remains in place; its \((dv,-v)\) cycles are not replaced by multiplication on the main quotient. The actual candidates and the explicit obstruction (10) narrow the missing native attachment. Neither the root correction, the scalar Moore cycle, nor the free-tail class alone establishes the original period-preserving cyclic comparison or Lin–Pei divisibility.
