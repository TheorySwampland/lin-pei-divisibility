# Root transport and scalar lattice

Status: an explicit correction makes the colored primitive's scalar kernel elliptic in all four marked points, so its geometric root orbit has no residual deck anomaly. The correction has a computed old-current boundary. A separate integral lattice calculation shows why this does not yet define cyclic rotation on the original allowed state lattice: the minimal cyclically stable integral sublattice costs one additional factor of the scalar denominator. After passage to a torsion dual color, that discrepancy becomes an explicit Tor kernel rather than disappearing. No native Connes operator or arithmetic phase cancellation is claimed. Written 2026-10-25.

## Scope

The [entry](../ENTRY.md) was read in full. Retain the actual colored collision diagram, the allowed scalar-state lattice \(I_0=dR\mathbf1\), and the integral dual lift \(v\in U_k\). The main dual color is \(M=U/C\); integrated and auxiliary dual colors initially remain in \(U\). The old current is

\[
E_d=d\mathbf1\,\frac{dz}{z}.
\]

The [colored primitive](colored-unit-current-primitive.md) has scalar kernel

\[
G_t(x,y)=H_t(y)L_t(x,y),
\qquad
H_t(y)=Z(y/t)-Z(y),
\]
\[
L_t(x,y)=Z(x/y)-Z(x/t)+Z(y)-Z(t),
\tag{1}
\]

and boundary

\[
bP(v)=\sigma(\bar v)-i[E_d;\epsilon(T+k)\bar v].
\tag{2}
\]

Here \(b\) denotes the collision differential; \(d\) always denotes the scalar generator. All the full forward node sewing and actual state-coordinate transport in the existing construction are retained.

## A globally unrooted scalar kernel

For arbitrary distinct root, auxiliary and moving points \(r,t,a,b\), put

\[
K_r(a,b)=Z(a/b)-Z(a/r)+Z(b/r).
\tag{3}
\]

The identity \(Z(Qz)=Z(z)-1\) proves that (3) is elliptic in each of \(r,a,b\) separately. It is also unchanged by simultaneous multiplicative rescaling of those points. These assertions concern the full four-point configuration chart, not only a chart in which \(r,t\) are held fixed.

Define

\[
\boxed{
\widehat G_r(x,y;t)
=K_r(y,t)\bigl(K_r(x,y)-K_r(x,t)\bigr).
}
\tag{4}
\]

This is an integral meromorphic coefficient elliptic in all four points separately. Its poles lie on their diagonals, and its Fourier expansions use the same integral \(Z\)-series and separated-mark denominators as the existing kernels. No division by \(d\), two or three occurs. At \(r=1\),

\[
\boxed{
\widehat G_1(x,y;t)=G_t(x,y)+Z(t)L_t(x,y).
}
\tag{5}
\]

Thus the earlier failure of the direct pullback of \(G_t\) is removable at the scalar coefficient level. Namely, the root change

\[
\rho:(r,x,y,t)\longmapsto(y,r,x,t)
\tag{6}
\]

has order three on the four-point chart, and every element of the orbit

\[
\widehat G_r(x,y;t),\qquad
\widehat G_y(r,x;t),\qquad
\widehat G_x(y,r;t)
\tag{7}
\]

is globally elliptic. Applying \(\rho\) three times returns the initial coefficient exactly. The coordinate-normalized substitution is the familiar \((x,y,t)\mapsto(1/y,x/y,t/y)\), but (4) keeps the dependence on the original root which that notation hides.

This is a repair of the scalar geometric deck datum. It is not yet a cyclic map on state-labelled collision chains: the states, their allowed lattices, their dual quotients and the source must still admit the same operation.

## The correction has an explicit old face

Let \(Q(v)\) be the actual two-field chain with labels \((d\mathbf1,\epsilon v)\), vacuum coefficient states and kernel \(L_t(x,y)\). It is available integrally because

\[
L_t(x,y)=K_t(x,y)-H_t(x)
\]

is a difference of existing global kernels. Its complete boundary is

\[
\boxed{bQ(v)=i[E_d;\epsilon\bar v].}
\tag{8}
\]

The faces giving (8) are explicit.

* The first main face vanishes because \(L_t(x,y)\) is regular at \(x=1\).
* The first auxiliary face has residue \(-1\); with the first action sign it contributes \(+d\) times the constant-kernel dual current.
* The diagonal face has residue \(+1\) and contributes the negative of that same current, since \((d\mathbf1)_{-1}\epsilon v=d\epsilon v\). These two terms cancel.
* The second auxiliary face vanishes: \(L_t(x,t)=0\), and there is no additional pole factor in \(y\).
* The second main face has only a simple pole, from \(Z(y)\), with coefficient \(+1\). On the vacuum it gives \(\epsilon v\), leaving the constant scalar current \(E_d\).

The node faces pair under the same linear forward-sewing relation as the two kernels defining \(L_t\). Consequently the corrected actual chain

\[
\widehat P(v)=P(v)+Z(t)Q(v)
\tag{9}
\]

satisfies

\[
\boxed{
b\widehat P(v)=\sigma(\bar v)+i\widehat\Omega(v),\qquad
\widehat\Omega(v)=-[E_d;\epsilon(T+k)\bar v]
+Z(t)[E_d;\epsilon\bar v].
}
\tag{10}
\]

The new old term is essential; replacing the kernel without changing the old component would violate the boundary identity. If the old component in a prospective bar comparison is prescribed to be the original \(\Omega\), (9) does not solve that comparison problem unchanged. It gives the displayed homotopy relating the two old components.

The total right side of (10) has the correct auxiliary deck transformation. At \(t\mapsto Qt\),

\[
H_{Qt}(z)=H_t(z)+1,
\qquad Z(Qt)=Z(t)-1.
\]

Hence \(\sigma\) gains \([E_d;\epsilon\bar v]\), while \(\widehat\Omega\) loses it. Their sum is invariant. The individual endpoint and old term need not be invariant separately. This is the required compensation that is lost if the old source is suppressed.

The lift change remains explicit as well:

\[
\widehat P(v+c)-\widehat P(v)=P(c)+Z(t)Q(c),\qquad c\in C_k.
\tag{11}
\]

Its boundary is zero by (8)–(10). Thus the globally corrected primitive retains a definite lift-period cycle; it does not establish that the normalized pairing descends through it.

## The integral cost of moving the dual color to the root

There is an independent lattice issue even after (4). First make the most favorable root-symmetric **integral lift** comparison: temporarily retain the same free \(U\) in every possible dual slot. This removes the unequal dual-quotient issue and isolates the scalar-state constraint. It is a comparison of integral state lattices, not an assertion that the original main module has been changed.

For the three slots \((r,x,y)\), the original scalar/dual type is

\[
(\mathbf1;d\mathbf1,\epsilon v).
\tag{12}
\]

In the ambient unital tensor space, its scalar coefficient lattice is \(dU\). A rotation with the dual slot at the root has two moving scalar slots. Each is required to lie in \(dR\mathbf1\), so that rooted lattice is \(d^2U\). Ordinary permutation of ambient state factors sends (12) to the ambient coefficient \(dv\), not automatically to \(d^2U\).

The precise discrepancy is

\[
\boxed{dU/d^2U\cong U/dU.}
\tag{13}
\]

This is a calculation on free integral lift modules over the standing DVR; no perfect pairing or residue-field assumption is used. In particular, a strict scalar-sector root permutation with its actual ambient state meaning cannot preserve all these rooted lattices on a general \(v\notin dU\).

The scalar coefficient itself does not hide an extra factor \(d\). In the rotated chart with root \(y\), take successive logarithmic residues first at \(r=t\) and then at \(x=t\). Formula (4) gives

\[
\operatorname{Res}_{r=t}\widehat G_y(r,x;t)\frac{dr}{r}
=-K_y(x,t),
\]
\[
\boxed{
\operatorname{Res}_{x=t}\operatorname{Res}_{r=t}
\widehat G_y(r,x;t)\frac{dr}{r}\frac{dx}{x}=-1.
}
\tag{14}
\]

The first equality uses the residue \(-1\) of \(-Z(r/t)\); the second uses the residue \(+1\) of \(Z(x/t)\). Thus the state coefficient of this scalar-sector operation is detected integrally. Actual coordinate transport on \(v\) is invertible and preserves the integral lattices, so it does not change (13).

The intersection of the three rooted integral lattices in their common ambient tensor space is \(d^2U\). It is the largest sublattice of \(dU\) stable under the indicated ordinary root orbit. Equivalently, multiplying the starting chain by one additional \(d\) supplies a scalar-lattice-compatible orbit. For a chain with any number of moving scalar labels and one moving dual label, the same comparison is \(d^aU\) versus \(d^{a+1}U\): moving the unrestricted scalar root into the moving list costs one further factor of \(d\), independently of \(a\).

This does not rule out a derived root operation involving additional state sectors or homotopies. It proves the exact cost of the direct state permutation on the scalar sector, after its geometric kernel has already been repaired.

## Torsion does not make the comparison flat

For the root-symmetric torsion-color option, replace the dual module by \(M\) everywhere. The scalar inclusions no longer identify the corresponding tensor modules with their images in the ambient state tensor. Tensoring

\[
0\longrightarrow d^aR\longrightarrow R\longrightarrow R/d^aR\longrightarrow0
\]

with \(M\) gives the exact sequence

\[
\boxed{
0\longrightarrow M[d^a]
\longrightarrow d^aR\otimes_R M
\longrightarrow M
\longrightarrow M/d^aM\longrightarrow0.
}
\tag{15}
\]

Under the basis \(d^a\) of the free rank-one module \(d^aR\), the middle map is multiplication by \(d^a\). Its kernel is exactly \(M[d^a]\).

In particular, when \(d\bar v=0\), the selected coefficient remains a nonzero element of the allowed scalar-label tensor module whenever \(\bar v\ne0\), but its image in the unrestricted ambient state tensor is zero. Therefore an ordinary ambient state permutation does not determine its rooted image. Declaring the two ambient expressions equal, both being zero, discards precisely the Tor term (15) that carries the selected state.

This is why the free-lift discrepancy (13) must not be applied as an injective-lattice argument after reduction to \(M\), and why its apparent disappearance there is not a constructed cyclic comparison. A valid derived root operation has to specify its action on these Tor kernels and on the lift-period cycles (11).

The direct repair by restricting to the integral intersection also changes the selected normalization: multiplying the original primitive by \(d\) gives a relative endpoint \(d\sigma(\bar v)=0\). It supplies no primitive with the original source coefficient one and no reason for the selected fractional phase to vanish.

## Remaining comparison

The scalar deck anomaly of the original rooted kernel is now explicitly repaired by (4), with its compensating old-current face (10). This is positive geometric root data beyond a formal pullback of the original coefficient.

The remaining native operation must simultaneously retain the original allowed scalar-state lattice, the Tor term (15), unequal integral/torsion dual positions or their specified comparison, the lift cycle (11), and the cyclic closure of the old source. It must also address the separate unit-insertion square and normal-product associator already calculated in [the native face test](native-cyclic-face-test.md) and [the Cauchy comparison](cauchy-unit-path-comparison.md). None of those is solved by scalar ellipticity alone.

The new corrected relative primitive can be used in a comparison only with its explicitly changed old component. It does not itself fill the prescribed current-bar equation with the original old component, identify the native sewn coefficient bimodule, or annihilate the selected normalized phase.
