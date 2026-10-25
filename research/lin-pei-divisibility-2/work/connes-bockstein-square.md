# The first Connes and arithmetic Bockstein square

Research date: 2026-10-25. The [entry](../ENTRY.md) was read in full for this continuation from `9030c89`. This note compares the actual first Connes class of the coupled evaluator source with the arithmetic Bockstein of the prescribed scalar node. It gives an exact first-jet extension criterion and constructs the scalar old-source chain which can carry the discrepancy. The scalar construction does not identify that old chain with the state-labelled old current source, and it does not preserve the critical identity's selected trace by itself.

## The two actual inputs

The [uniform isogeny construction](native-linking-attachment.md#the-first-finite-cyclic-source-is-explicit) supplies actual chains in the vacuum-relative linking category with

\[
\begin{gathered}
ba_0=Ba_0=0,\qquad
bc_0=\delta a_0,\qquad Bc_0=a_1,\\
ba_1=Ba_1=0,\qquad
bc_1=\delta a_1,\qquad Bc_1=2a_2.
\end{gathered}
\tag{1}
\]

Here \(|a_j|=2j\) and \(|c_j|=2j+1\). In the actual additive category,

\[
c_0=\alpha[\beta],\qquad
c_1=\alpha[\beta|\alpha|\beta],
\qquad \alpha\beta=\delta1_P,
\quad\beta\alpha=\delta1_W.
\tag{2}
\]

Thus \(a_1\) is the primary Connes image of a specified integral Hochschild chain. Its geometric interpretation is not inferred from the abstract isomorphism of the first cyclic-jet module with \(R/\delta^2R\).

For the scalar input let \(m=p^a\), \(k=R/mR\), and retain

\[
S_k=k[t,t^{-1},(t-1)^{-1}],\qquad
\mathcal A_k=S_k[e,(1+(t-1)e)^{-1}],
\qquad g=1+(t-1)e.
\tag{3}
\]

The prescribed scalar cycle has leading differential

\[
\alpha_m=d\log g-e^m d\log t.
\tag{4}
\]

Its coefficient Bockstein through \(R/m^2R\) has the first cyclic component

\[
\mathfrak b_m(\Xi_m)=uY_m,
\qquad
[Y_m]_2=-e^{m-1}de\wedge d\log t
\quad\text{modulo exact forms}.
\tag{5}
\]

The [selected Bockstein calculation](selected-tate-bockstein.md#the-actual-cyclic-bockstein-has-a-finite-detector) defines a functional

\[
\Lambda_m:HH_2(\mathcal A_k/k)\longrightarrow k
\tag{6}
\]

by taking the Laurent \(t\)-residue and then the coefficient of \(e^{m-1}\) in the polynomial part of the resulting one-form in \(e\). It satisfies

\[
\boxed{\Lambda_m(Bz)=0\quad(z\in HH_1),
\qquad \Lambda_m([Y_m]_2)=-1.}
\tag{7}
\]

Indeed, the first expression is an exact two-form, and the coefficient of \(e^{m-1}\) in a polynomial derivative is divisible by \(m\). The integral Koszul identification is used in (6); no factor of two from a raw form projection is inserted.

## An exact first-jet comparison criterion

Let \((T,b,B)\) be a target mixed complex. A degree-zero map of negative cyclic complexes through the first cyclic jet has the form

\[
F=F_0+uF_1\pmod{u^2},
\qquad |F_0|=0,\quad |F_1|=2.
\tag{8}
\]

Its two equations are

\[
bF_0=F_0b,
\qquad
\boxed{bF_1-F_1b=F_0B-BF_0.}
\tag{9}
\]

These are equations for the actual chain maps, not only for their induced homology groups. Write

\[
A_0=F_0(a_0),\qquad
C_1=F_0(c_0),\qquad
H_2=F_0(a_1),
\]

and assume the leading comparison is supplied on these cells and satisfies

\[
bC_1=\delta A_0,
\qquad bH_2=0,
\qquad BA_0=0.
\tag{10}
\]

The last condition holds for a constant scalar identity image, including a zero image. It is stated rather than inferred for an arbitrary candidate target.

Put \(A_2=F_1(a_0)\) and \(C_3=F_1(c_0)\). Equations (9) on \(a_0,c_0\) are exactly

\[
bA_2=0,
\qquad
\boxed{H_2-BC_1=bC_3-\delta A_2.}
\tag{11}
\]

The left side is a Hochschild cycle by (10). Consequently the necessary and sufficient condition for filling this first comparison square is

\[
\boxed{[H_2-BC_1]\in\delta H_2(T,b).}
\tag{12}
\]

For sufficiency choose a cycle \(A_2\) representing the negative of the quotient in (12), and then choose \(C_3\) filling the resulting boundary. Necessity is immediate from (11). This fills precisely the square on \(a_0,c_0\). Extending a map on all the coupled source cells also requires their own equations, including \(bF_0(c_1)=\delta H_2\); those equations are not suppressed by (12).

For the scalar target (3), \(b:T_1\to T_0\) is zero because its algebra is commutative. Thus every supplied leading comparison already has \(\delta A_0=0\) and \(C_1\) is a Hochschild cycle. Suppose its specified first Connes image is

\[
[H_2]=r[Y_m]_2\qquad(r\in k).
\tag{13}
\]

Applying (7) to (11) gives the concrete necessary condition

\[
\boxed{r\in\delta k.}
\tag{14}
\]

In particular, if \(\delta=m\), or more generally \(\delta\in mR\), then

\[
\boxed{r=0\quad\text{in }R/mR.}
\tag{15}
\]

The same conclusion holds if the image in (13) differs from \(r[Y_m]_2\) by a Connes image or a Hochschild boundary. It applies to first-jet maps (8), so replacing a strict mixed map by an integral first homotopy does not remove the obstruction. No full tower is needed to detect it.

For general \(\delta\), (14) is a necessary detector consequence, whereas the exact condition is (12), together with the other source-cell equations if a complete map is required. Neither condition identifies \(\delta\) with the native scalar-current denominator automatically.

Thus the arithmetic Bockstein cannot simply be called the image of the coupled first Connes class. The former is a divided arithmetic obstruction whose scalar detector survives exact forms; the latter is a primary Connes image and must satisfy (11).

## The scalar old-source cycle is explicit

There is a positive source-relative construction of the discrepancy. It begins in the old **normalization** algebra

\[
\mathcal O_k=S_k[e]\subseteq\mathcal A_k.
\tag{16}
\]

The coordinate \(e=-1/(z-1)\) has only a pole at the old main mark. It is independent of \(t\). It is not a global function on the nodal old curve: its two branch values are \(1,0\). Accordingly, (16) is not silently identified with the native old current algebra.

The bars here are absolute over \(k\), with \(t\) allowed to vary. In a bar complex relative to \(S_k\), the barred entry \(t\) is zero and the construction below loses its \(d\log t\) factor. Attaching it to the ordinary \(S_k\)-linear old-current presentation therefore also requires the actual parameter-connection enlargement; it is not supplied by changing a scalar coefficient convention.

Choose the elementary negative cyclic power lift in \(k[e]\),

\[
F_m=e^m+uH_m(e)+u^2F_{m,4}+\cdots,
\]
\[
H_m(e)=\sum_{i=1}^{m-1}e^{m-1-i}|e|e^i,
\qquad
bH_m=m(e^{m-1}|e)-1|e^m.
\tag{17}
\]

Its two evaluations are exactly \(F_m(1)=1\), \(F_m(0)=0\), because every positive normalized bar component vanishes under either constant evaluation. Choose an arbitrary componentwise polynomial lift \(\widetilde F_m\) to \(R/m^2R\), preserving these evaluations. The constant component of \(D\widetilde F_m\) is zero, and its other components are divisible by \(m\). Hence

\[
\boxed{Z_m=\frac{D\widetilde F_m}{mu}}
\tag{18}
\]

is a well-defined negative cyclic degree-one chain over \(k\), where division by \(m\) means the inverse of the coefficient inclusion on its image and division by \(u\) removes the zero constant component. Coefficient flatness and \(D^2=0\) imply

\[
DZ_m=0,
\qquad (Z_m)_1=e^{m-1}|e,
\qquad Z_m(1)=Z_m(0)=0.
\tag{19}
\]

Use the integral cyclic shuffle product and the ordinary logarithmic Chern cycle \(\chi(t)\). Set

\[
\boxed{Y_m=-Z_m\star\chi(t)\in CC^-_2(\mathcal O_k/k).}
\tag{20}
\]

It is a cycle, and it is zero on both branches in every component. Its leading chain is the explicit old-normalization cycle

\[
\boxed{
(Y_m)_2
=-\frac{e^{m-1}}t|e|t
+\frac{e^{m-1}}t|t|e.
}
\tag{21}
\]

The Hochschild boundary of (21) is zero by direct cancellation of the three faces in each term. Its Koszul class is the two-form in (5), with detector \(-1\).

Choose the strict-branch representative of the prescribed node in product form,

\[
\Xi_m=\chi(g)-F_m\star\chi(t).
\tag{22}
\]

It has the exact leading chain (3) of [the selected node](selected-tate-bockstein.md) and the same strict branch values. The established higher Hochschild vanishing gives its comparison with any already chosen lift of that leading chain. Lift (22) using the integral \(\chi(g),\chi(t)\) and \(\widetilde F_m\). Then the coefficient Bockstein is the actual identity

\[
\boxed{
\frac1mD\widetilde\Xi_m
=-\frac1mD\widetilde F_m\star\chi(t)
=uY_m.
}
\tag{23}
\]

Thus the arithmetic Bockstein is the image of a specified old-normalization negative cyclic cycle. This is stronger than its leading-form calculation and introduces no factor of two or averaging.

## The relative first-cell map and its price

Let \(j:\mathcal O_k\to\mathcal A_k\) be (16), with the induced maps of normalized mixed complexes. Form their actual mixed cone

\[
\mathcal R=\operatorname{Cone}(j),
\qquad
D(x,y)=(Dx+jy,-Dy).
\tag{24}
\]

The pair \((0,Y_m)\) has degree three and satisfies

\[
\boxed{D(0,Y_m)=(jY_m,0).}
\tag{25}
\]

Over \(k\), assume \(\delta\in mR\), so its reduction is zero. The coupled source (1) then admits the following explicit map on its negative cyclic complex, at least through the first jet and in fact on the displayed full rank-one source:

\[
\boxed{
a_1\longmapsto(jY_m,0),\qquad
c_0\longmapsto u(0,Y_m),
\qquad
a_0,a_j\ (j\ne1),c_j\ (j\ge1)\longmapsto0.
}
\tag{26}
\]

Indeed, \(Dc_0=ua_1\), and (25) gives its image. Every other nonzero source differential is \((j+1)ua_{j+1}\), whose image is zero unless \(j=0\); this is already the checked equation. The map is \(k[[u]]\)-linear and has the correct homological degrees.

Its first-jet component is precisely

\[
F_1(c_0)=(0,(Y_m)_2),
\tag{27}
\]

the old degree-two contribution demanded by (11). Thus an old-source term can account for the discrepancy at chain level, with a coefficient and sign fixed by (23). The comparison is not obtained by equating two modules of the same order.

The price is explicit. First, (26) sends the critical identity \(a_0\) to zero; it is not an attachment preserving its selected normalized trace. Second, \(jY_m\) becomes a relative boundary, so its detector does not descend to a closed cochain on (24) which vanishes on the old source. In the cone it is recorded by the source entry \(Y_m\), not made arithmetically zero. Third, the source in (24) is the scalar old normalization, not the genuine state-labelled old current or collision source.

The branch values of (21) and of the full (20) are zero. They therefore define a class in the strict two-branch kernel of the old scalar normalization, and also in its conductor homotopy-pullback with zero branch component. Descent from that diagram to the actual old global source, its labelled state action and its root operation remains a further comparison. The different branch values of \(e\) itself prevent inferring that descent merely from the notation \(S_k[e]\).

## The exact source-relative requirement

For a general first-jet map into a relative scalar target, the old component in (27) cannot be omitted. In the case \(\delta=0\) over \(k\), write

\[
F_1(c_0)=(C_3,V_2),
\qquad F_0(a_1)=(H_2,O_1),
\qquad F_0(c_0)=(C_1,O_0).
\]

The first component of (9) reads

\[
\boxed{H_2-BC_1=bC_3+jV_2.}
\tag{28}
\]

Whenever the specified scalar components have the indicated Hochschild classes, the detector gives

\[
\boxed{\Lambda_m([H_2])=\Lambda_m([jV_2]).}
\tag{29}
\]

Thus a comparison sending \(a_1\) to \(rY_m\) must supply an actual old degree-two contribution with detector \(-r\). A vacuum-reference source alone has no such positive-degree normalized chains. A genuine old-current source may have them, but their image must be constructed and must agree with the source already prescribed by the colored primitive. Replacing that source by the larger scalar normalization would change the comparison problem.

Equation (29) isolates the missing finite datum. If the required normalization made every permitted old-source contribution have zero detector, it would force \(r=0\). If instead the actual old source supplies the chain (20), it transports the full obstruction into that source. In neither case does the mere existence of a relative primitive prove the selected arithmetic phase zero.

The new results are the exact first-square criterion (12), the primary-image obstruction (15), the old-normalization factorization (23), and the explicit relative map (26). They retain the arithmetic coefficient extension and cyclic-parameter jet as different operations. The original source-cofiber class \(\Gamma\) still has degree two, while its current Connes transgression has degree three; neither has been renamed as \(a_1\) in this calculation. A normalization-preserving native attachment must add those identifications, the actual old-source map and the retained root/Tor data.
