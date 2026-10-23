# Node jet algebra

Status: the regular two-branch node ring has an exact finite jet cokernel over the two smoothing parameters. Its highest jet has annihilator exactly the corresponding power of the node ideal. The cokernel has an explicit length-two free resolution, and its scalar dual is concentrated in cohomological degree two. These are local algebra statements; they do not identify the cokernel with the complete derived VOA sewing complex or prove divisibility. Written 2026-10-23.

## Local coefficient map

The [entry](../ENTRY.md) was read in full. Let \(R\) be the coefficient DVR and put

\[
B=R[[a,b]],\qquad
\mathcal O=B[[X,Y]]/(XY-ab).
\tag{1}
\]

At the section \(X=a,\ Y=b\), write the stabilized coordinate as \(x=1+v\). The regular coefficient map into the jet algebra of length \(D+1\) is

\[
\mathcal O\longrightarrow J_D=B[v]/v^{D+1},
\qquad X\longmapsto ax,\quad Y\longmapsto bx^{-1}.
\tag{2}
\]

The relation in (1) is respected. Its image as a \(B\)-module is

\[
I_D=\langle 1,\ a^jx^j,\ b^jx^{-j}:j\geq1\rangle_B.
\tag{3}
\]

Every mixed monomial reduces using \(XY=ab\); conversely every displayed generator comes from a regular monomial. Formal series cause no additional generator: the recurrence \((x-1)^{D+1}=0\), and the analogous recurrence for \(x^{-1}\), express every term with \(j>D\) in the generators with \(j\leq D\), with integral coefficients and additional powers of the appropriate smoothing parameter. These convergent reductions also describe the image of the completed ring.

Let

\[
Q_D=J_D/I_D.
\tag{4}
\]

For the current label of weight \(h\) in the [proper-node defect](origin-nonvacuum-sewing.md#the-proper-node-defect-has-the-same-evaluation), use \(D=n+h-1\). Multiplication by \(x^{h-1}\) identifies (4) with the quotient by the actual logarithmic coefficient image. It fixes the highest jet \(v^D\), since \(x^{h-1}v^D=v^D\) modulo \(v^{D+1}\). The accompanying [bubble calculation](bubble-current-descent.md) supplies the local plumbing interpretation. A global regular current need not exhaust this local image, so (4) gives a necessary local obstruction for global interpolation, without a global surjectivity claim.

## Exact coefficient decomposition

The coefficient of a fixed monomial \(a^rb^s\) in the image (3) is exactly the integral span

\[
W_{r,s}=\langle x^{-s},x^{-s+1},\ldots,x^r\rangle_R
\subset R[v]/v^{D+1}.
\tag{5}
\]

When \(r+s\leq D\), multiplying by \(x^s\) identifies this span with the polynomials in \(v\) of degree at most \(r+s\). Indeed, the change of basis between \(1,x,\ldots,x^{r+s}\) and \(1,v,\ldots,v^{r+s}\) is integral triangular with diagonal entries one. When \(r+s\geq D\), the span already contains \(D+1\) consecutive Laurent powers and hence all jets. Therefore

\[
(Q_D)_{r,s}\cong
\begin{cases}
R^{D-r-s},&r+s<D,\\
0,&r+s\geq D.
\end{cases}
\tag{6}
\]

The notation records smoothing monomials, not conformal weight. In particular \(Q_D\) is finite free as an \(R\)-module, with

\[
\operatorname{rank}_R Q_D
=\sum_{t=0}^{D-1}(t+1)(D-t)
=\binom{D+2}{3}.
\tag{7}
\]

Its closed-node fiber is the previously obtained free rank-\(D\) jet quotient. Equation (6) also determines its entire infinitesimal thickening in the two smoothing directions.

## Exact annihilator of the selected jet

Put \(\mathfrak m=(a,b)\) and \(e_D=[v^D]\). Then

\[
\boxed{\operatorname{Ann}_B(e_D)=\operatorname{Ann}_B(Q_D)=\mathfrak m^D.}
\tag{8}
\]

Equation (6) proves \(\mathfrak m^DQ_D=0\). To see the reverse inclusion for \(e_D\), consider a coefficient \(c_{r,s}\) with \(r+s<D\). If \(c_{r,s}v^D\) lies in (5), multiplication by \(x^s\) gives a polynomial of degree at most \(r+s\), while

\[
x^sv^D=v^D\pmod{v^{D+1}}.
\]

Its degree-\(D\) coefficient forces \(c_{r,s}=0\). Thus every annihilator has zero coefficient below total smoothing degree \(D\).

There is also an explicit expression for every degree-\(D\) annihilator. For \(r+s=D\),

\[
v^D=x^{-s}(x-1)^D
=\sum_{k=0}^D(-1)^{D-k}\binom Dk x^{k-s}
\pmod{v^{D+1}}.
\tag{9}
\]

Multiplying (9) by \(a^rb^s\) makes every positive exponent divisible by its corresponding generator \(a^jx^j\), and every negative exponent divisible by \(b^jx^{-j}\). No factorial denominator occurs. Consequently the selected jet generates an actual copy of \(B/\mathfrak m^D\) inside \(Q_D\). The same statements remain true after reduction modulo any nonzero scalar of \(R\), because the coefficient comparisons are integral and triangular.

## Explicit free resolution

Remove the constant jet and use \(v,\ldots,v^D\) as the \(D\) generators. The \(2D\) defining relations are the columns

\[
r_j^+=a^j(x^j-1),\qquad
r_j^-=b^j(x^{-j}-1),\qquad 1\leq j\leq D.
\tag{10}
\]

For \(0\leq s\leq D-1\), expand

\[
a^{D-s}b^{s+1}x^{-s-1}(x-1)^{D+1}=0
\quad\text{in }J_D.
\tag{11}
\]

The Laurent exponents in (11) run from \(-s-1\) to \(D-s\). Each coefficient is divisible by the corresponding power of \(a\) or \(b\), so it gives a relation among (10). The constant terms cancel because the Laurent polynomial vanishes at \(x=1\). These \(D\) syzygies define an exact free resolution

\[
\boxed{
0\longrightarrow B^D
\xrightarrow{\partial_2} B^{2D}
\xrightarrow{\partial_1} B^D
\longrightarrow Q_D\longrightarrow0.
}
\tag{12}
\]

For exactness, work coefficientwise at \(a^rb^s\). Write \(r'=\min(r,D)\), \(s'=\min(s,D)\). A relation among the nonconstant Laurent powers \(x^{-s'},\ldots,x^{r'}\) is, after multiplication by \(x^{s'}\), a polynomial divisible by the monic polynomial \((x-1)^{D+1}\). The possible quotient polynomials have degree at most \(r'+s'-D-1\). The syzygies (11) available in that bidegree form a consecutive monomial basis of precisely those quotients. They therefore span the kernel freely, over \(R\) itself. This also proves injectivity of \(\partial_2\), without a characteristic-zero argument.

Under the total smoothing grading, the first relation degrees are \(1,1,2,2,\ldots,D,D\), and all second relation degrees are \(D+1\). Thus the resolution has the Hilbert numerator

\[
D-2\sum_{j=1}^D t^j+Dt^{D+1},
\]

in agreement with (6).

## Scalar dual in degree two

Let \(d\in R\) be nonzero, put \(\bar R=R/dR\), \(\bar B=\bar R[[a,b]]\), and \(\bar Q_D=Q_D/dQ_D\). The resolution (12) remains exact over \(\bar R\). The scalar dual satisfies

\[
\boxed{
\operatorname{Hom}_{\bar B}(\bar Q_D,\bar B)=0,
\qquad
\operatorname{Ext}_{\bar B}^1(\bar Q_D,\bar B)=0,
}
\tag{13}
\]

and, with the chosen ordering of parameters and coefficient-extraction normalization,

\[
\boxed{
\operatorname{Ext}_{\bar B}^2(\bar Q_D,\bar B)
\cong\operatorname{Hom}_{\bar R}(\bar Q_D,\bar R).
}
\tag{14}
\]

There is a direct proof by a possibly nonminimal free resolution. Write \(A_0,B_0\) for the commuting nilpotent actions of \(a,b\) on the finite free \(\bar R\)-module \(\bar Q_D\). On \(\bar B\otimes_{\bar R}\bar Q_D\), the Koszul complex for \(a-A_0,b-B_0\) resolves \(\bar Q_D\). Indeed, formal evaluation at the nilpotent matrix \(A_0\) identifies the first cokernel with \(\bar R[[b]]\otimes\bar Q_D\), and the analogous evaluation at \(B_0\) gives the final cokernel. Both operators are injective in the required successive modules: the coefficient recurrence for a kernel element forces its coefficients to lie in every power of the nilpotent matrix and therefore to vanish. Dualizing gives the same regular sequence with the transposed actions \(A_0^t,B_0^t\). Its cohomology is concentrated in degree two and is the dual \(\operatorname{Hom}_{\bar R}(\bar Q_D,\bar R)\), with those transposed parameter actions. This proves (13)–(14) without a smoothness assumption on \(\bar R\). These are also the groups \(\operatorname{Ext}_B^i(Q_D,B/dB)\), since the displayed resolution and its reduction agree and \(Q_D\) is \(R\)-free.

In particular, the special-fiber functional selecting the coefficient of \(v^D\) has no \(B\)-linear extension from \(Q_D\) to the flat smoothing scalar module \(B/dB\). Already \(a^D\)-torsion in the source and injectivity of multiplication by \(a^D\) in the target force every such map to vanish. Its natural local scalar dual instead has cohomological degree two, as (14) shows.

The normalization survives explicitly in that degree-two target. Let \(\phi_D\) first take smoothing bidegree \((0,0)\) in (6), then take the coefficient of \(v^D\), reduced modulo \(d\). This is a well-defined \(\bar R\)-linear functional with \(\phi_D(e_D)=1\). Under (14) it specifies an Ext class annihilated by both \(a\) and \(b\), because multiplication by either parameter increases smoothing degree. Thus the coefficient-level derived replacement has a specified coefficient-one class; only the comparison with actual VOA sewing remains unconstructed.

This identifies a precise requirement for any proposed coefficient-preserving bubble comparison: an ordinary scalar cochain over the two-smoothing base cannot carry the closed-node evaluation. A derived comparison must account for the two boundary directions and their degree-two dual. The calculation does not supply that VOA comparison, does not identify its normalized selected class, and does not show its vanishing.
