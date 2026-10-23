# Scalar current saturation and its relative class

Research date: 2026-10-23. The [entry](../ENTRY.md) was reread in full, continuing from `5238d08`. The [global product homotopy](global-product-cone-homotopy.md) leaves a scalar-current cycle whose coefficient is killed by the scalar denominator. Adjoining the divided unit current makes that cycle zero as a chain, but the comparison has an explicit degree-two relative class. This note computes that class and the exact ordinary-current criterion for the original cycle to be a boundary. It does not identify the current complex with native derived sewing or construct the missing normalized cyclic functional.

The calculation is direct on the Chevalley complex. The familiar low-degree central-extension sequence is background; see [Weibel, §7.5, especially 7.5.3](https://math.mit.edu/~hrm/palestine/weibel/07-lie_algebra_homology_and_cohomology.pdf#page=18). The formulas below retain arbitrary torsion coefficients and state explicitly where flatness would be needed for a simpler description.

## The actual scalar line

Use the separated-mark coefficient ring and notation of the global homotopy. Write

\[
\nu=u_0/d,\qquad I_0=dR\mathbf1,
\qquad z_d=D_{d\mathbf1}.
\tag{1}
\]

The vacuum field has no singular products, so this current is central. In the compatible paired-operator presentation it acts as \((-d,+d)\) at the main and auxiliary marks. Its total action on their tensor product is zero. The presentation retaining the two marked actions therefore contains this central line even though the presentation quotienting only the total action would erase it.

The selected endpoint is

\[
z_d\otimes v_n,\qquad
v_n=\frac{\lambda f_{2,n+1}}d
T^{(n-2)}\omega\pmod C,
\qquad dv_n=0,
\tag{2}
\]

with the auxiliary vacuum understood. The conditions \(\lambda\omega\in I\) and \(A_n\subseteq I_n\) are retained. Formula (2) is the actual endpoint for \(n\ge2\); the \(n=1\) contraction is zero.

For the scalar comparison, adjoin a central symbol \(z\) with \(dz=z_d\), acting by \((-1,+1)\) separately and by zero on the tensor product. This is a comparison algebra, not an assertion that the original \(I\)-labelled presentation already contains \(D_{\mathbf1}\). In the enlarged degree-one chain module,

\[
z_d\otimes v_n\longmapsto z\otimes dv_n=0.
\tag{3}
\]

That statement alone concerns a noninjective map of chain modules. It does not prove that the original cycle is a boundary.

## A central extension calculation

Let \(S\) be the coefficient ring, let \(d\in S\) be the scalar in (1), and suppose a current presentation \(\mathfrak g_d\) has a central line with an \(S\)-module splitting

\[
0\longrightarrow Sz_d\longrightarrow\mathfrak g_d
\longrightarrow\mathfrak q\longrightarrow0.
\tag{4}
\]

No Lie splitting is required. Let \(M\) be a coefficient module on which \(z_d\) acts by zero. It is therefore a \(\mathfrak q\)-module. In a current presentation where scalar residue at the auxiliary vacuum is defined and has image \(dS\), division of that residue by \(d\) gives the module splitting in (4). If a different presentation does not retain such a splitting, the argument below applies to its split presentation; descent from it is an additional comparison.

Choose a module section and write its bracket defect as a scalar two-cocycle. Put

\[
A_\bullet=C_\bullet(\mathfrak q,M),
\qquad \partial:A_j\longrightarrow A_{j-1}.
\]

Exterior expansion along the central line gives

\[
C_j(\mathfrak g_d,M)=A_j\oplus A_{j-1}.
\tag{5}
\]

The second summand denotes a wedge with \(z_d\). Define \(\tau:A_j\to A_{j-2}\) to be the central component of the Chevalley differential on the first summand, including its differential-convention sign. Then the entire differential is

\[
\boxed{\partial_d(x,y)=(\partial x,\tau x-\partial y).}
\tag{6}
\]

The relation \(\partial_d^2=0\) says \(\tau\partial=\partial\tau\). Thus \(\tau\) induces the usual central transgression on homology, with the specified sign. Formula (6) follows by expanding a wedge; it does not require that the coefficient module be flat.

Define the saturated central extension \(\mathfrak g_1\) by replacing \(z_d\) with \(dz\). Its bracket defect relative to \(z\) is multiplied by \(d\). Accordingly,

\[
\partial_1(x,y)=(\partial x,d\tau x-\partial y),
\qquad
\boxed{j(x,y)=(x,dy).}
\tag{7}
\]

These formulas prove directly that \(j\) is a chain map. They also show that central saturation changes more than a notation for the same exterior generator.

## Kernel, cokernel and relative degree

Let \(A[d]\) denote the degreewise kernel of multiplication by \(d\) on \(A\). For the homological shift \(A[1]_j=A_{j-1}\), with negative differential, (7) gives an exact sequence of complexes

\[
\boxed{
0\longrightarrow A[d][1]\longrightarrow
C_\bullet(\mathfrak g_d,M)
\xrightarrow{j}C_\bullet(\mathfrak g_1,M)
\longrightarrow(A/dA)[1]\longrightarrow0.
}
\tag{8}
\]

On the cokernel, the term \(d\tau\) vanishes. This proves exactness and compatibility with differentials without a freeness hypothesis. There is always an identification

\[
A/dA=C_\bullet(\mathfrak q,M/dM).
\tag{9}
\]

If the exterior powers of \(\mathfrak q\) are flat over \(S\), one can also identify

\[
A[d]=C_\bullet(\mathfrak q,M[d]).
\tag{10}
\]

Without that extra flatness, (8) remains the correct statement and (10) is not substituted. In degree zero, \(A_0[d]=M[d]\) holds in either case. When \(S=R\) is a DVR and \(d\ne0\), this degree-zero module is the familiar \(\operatorname{Tor}_1^R(R/dR,M)\). The formula at a separated-mark coefficient ring is still (8), rather than an unproved flat-base replacement.

Use the homological mapping cone

\[
\operatorname{Cone}(j)_k
=C_k(\mathfrak g_1,M)\oplus C_{k-1}(\mathfrak g_d,M),
\quad
\partial(b,a)=(\partial_1b+j(a),-\partial_da).
\tag{11}
\]

For every \(v\in M[d]\), the central chain \((0,v)\in C_1(\mathfrak g_d,M)\) is a cycle. Equations (7) and (11) give an explicit degree-two relative cycle

\[
\boxed{\gamma_v=(0,(0,v))\in Z_2\operatorname{Cone}(j).}
\tag{12}
\]

Its connecting image is the original class \([z_d\otimes v]\in H_1(\mathfrak g_d,M)\). Hence a nonzero original scalar class forces \([\gamma_v]\ne0\). The converse need not hold: a relative class can come from the saturated second homology. Adjoining the unit current has transferred the comparison problem to (12); it has not supplied an integral contraction of it.

## The exact ordinary boundary criterion

Formula (6) computes precisely when the original scalar cycle vanishes. It is a boundary exactly when there exist

\[
x\in A_2,\qquad y\in A_1,
\qquad \partial x=0,\qquad v=\tau x-\partial y.
\tag{13}
\]

Equivalently,

\[
\boxed{
[z_d\otimes v]=0\text{ in }H_1(\mathfrak g_d,M)
\iff
[v]\in\operatorname{im}\!left(
\tau:H_2(\mathfrak q,M)\longrightarrow H_0(\mathfrak q,M)
\right).
}
\tag{14}
\]

This criterion uses actual current coinvariants and the actual central bracket cocycle. It does not follow from \(dv=0\), nor from nonvanishing of a linking pairing on \(v\) before taking current coinvariants. A change of section in (4) changes \(\tau\) by a chain homotopy, leaving (14) unchanged.

For (2), a sufficient ordinary-current primitive is therefore an explicit quotient-current two-cycle whose central transgression equals \([v_n]\). A higher collision primitive can provide a different route, since it is not confined to the ordinary Chevalley complex. These alternatives should not be identified without a comparison.

## The cost for a normalized functional

Let \(f\) be any degree-one functional on the original chain module. A necessary condition for it to be the pullback of a functional on the saturated module is

\[
\boxed{f(z_d\otimes v)=0\qquad(v\in M[d]).}
\tag{15}
\]

This follows immediately from (3), and remains necessary for cocycles or cyclic functionals on a larger complex. Injectivity of \(F/R\) can extend a functional on an image module only after it vanishes on the kernel. It cannot remove condition (15); extension as a cocycle can impose further conditions.

Suppose a proposed global normalized cyclic functional assigns the desired value \(\nu d_n\bmod R\) to the selected product class, respects the global homotopy relating that class to (2), and factors through the saturated comparison. Then (15) forces \(\nu d_n=0\bmod R\). This is a valid conditional route, but existence of that normalized functional is exactly the remaining substantive step. Defining the larger current algebra alone does not establish it.

The scalar endpoint has three explicit possible resolutions: the ordinary transgression (14), an allowed higher collision primitive, or a normalized functional annihilating the relative class (12). The [colored unit-current construction](colored-unit-current-primitive.md) now supplies the second in a specified enlargement: moving the one dual color into an integrated field gives a genuine global collision primitive while retaining the label \(d\mathbf1\). It introduces neither \(D_{\mathbf1}\) nor division by \(d\). Its lift-dependent degree-two periods and the normalized pairing still require a comparison, as recorded in [the global cyclic-period note](global-unit-cyclic-period.md).

Thus scalar saturation and the colored primitive are different operations. Formula (8) computes the torsion lost by the first; the second kills the endpoint by an actual higher boundary in its enlarged complex. Neither operation alone extends the selected fractional functional. This calculation does not prove that the endpoint survives the native complex or that the Lin–Pei phase vanishes.
