# Scalar unary Cartier criterion

Research date: 2026-10-25. The [entry](../ENTRY.md) and [current next step](status.md#next-step) were read for batch 35. The actual scalar old unary differential has exact global image criteria modulo two, three, and four. They retain the integral primitive problem, rather than replacing it by rational de Rham exactness. A resulting Cartier functional excludes repair of one specified unit-period candidate by the raw product syzygies \(E_{ij}\). This is not an obstruction to every product cycle or a lower bound on the conductor of the full old source.

## The actual scalar differential

Put \(S=R[[Q]]\), with \(R\) the standing coefficient DVR above two or three. Use the integral old Tate algebra \(A\), with its accepted coefficientwise completion, and coordinates

\[
Y^2+XY=X^3+aX+b,
\qquad
DX=-X-2Y,
\qquad
DY=Y-3X^2-a,
\tag{1}
\]

where \(a=a_4\), \(b=a_6\), and \(D=z\partial_z\). The scalar ordinary Spencer map is

\[
g\longmapsto (Dg)\lambda,
\qquad \lambda=dz/z.
\tag{2}
\]

Thus a scalar form \(f\lambda\) is a scalar unary boundary modulo \(d\) exactly when \(Dg\equiv f\pmod{dA}\) for an actual old function \(g\in A\). The primitive must belong to \(A\); a rational primitive in \(A\otimes_R\operatorname{Frac}(R)\) is insufficient. The vacuum projection in the [ordinary unary source](old-unary-source-period.md) also makes this a necessary condition for a state-valued unary primitive of a purely scalar current.

The integral Hasse operator already appearing in the actual stress action is

\[
L=\frac{D^3-D}{6}=\binom{D+1}{3}:A\longrightarrow A.
\tag{3}
\]

Its integrality is the established ordinary-coordinate Hasse operation, not division by six in the coefficient ring.

## Exact prime-order criterion

On \(A/pA\),

\[
\boxed{D^p=D\qquad(p=2,3).}
\tag{4}
\]

In characteristic \(p\), \(D^p\) is a derivation, so it suffices to check (4) on the two generators in (1). At two, \(DX=X\), \(DY=Y+X^2+a\), whence \(D^2X=DX\), \(D^2Y=DY\). At three, \(DX=-X+Y\), \(DY=Y-a\); then \(D^2X=X-a\), \(D^3X=DX\), and \(D^3Y=DY\). These identities hold also when \(R/pR\) is nonreduced.

It follows that

\[
\boxed{
f\lambda\text{ is unary modulo }p
\iff (1-D^{p-1})f=0\pmod{pA}.
}
\tag{5}
\]

The criterion is sufficient globally: when it holds, the actual function \(D^{p-2}f\) is a primitive modulo \(p\). Thus at two the primitive can be \(f\), and at three it can be \(Df\). Necessity follows by applying \(1-D^{p-1}\) to \(Dg\).

The operator

\[
\Pi_p=1-D^{p-1}
\tag{6}
\]

is the corresponding Cartier obstruction projector. On the accepted Tate Laurent expansion, it retains precisely the exponents divisible by \(p\). In particular, a positive power of \(Q\) does not make a nonzero obstruction vanish: \(Q\) is a coefficient, and \(A/pA\) is \(Q\)-torsion-free in the actual flat normal-monomial presentation.

## Exact quarter-order criterion

Define integral operators

\[
E=1-D^2,
\qquad N=\frac{D-D^3}{2}=-3L.
\tag{7}
\]

For \(f\in A\), the full quarter-order criterion is

\[
\boxed{
Dg\equiv f\pmod{4A}
\iff
\begin{cases}
Ef\in2A,\\
\overline{Ef/2}\in\operatorname{im}
\bigl(\overline N:A/2A\to A/2A\bigr).
\end{cases}}
\tag{8}
\]

The quotient in the second line is taken only after the first divisibility has been established in the free coefficient model. Its value modulo two is independent of replacing \(f\) by \(f+4r\).

The proof uses the exact identity

\[
ED=DE=2N.
\tag{9}
\]

If \(f=Dg+4r\), then \(Ef=2Ng+4Er\), proving necessity. Conversely, choose an actual \(h\in A\) with \(Nh\equiv Ef/2\pmod{2A}\). Then

\[
\boxed{g=Df+Eh}
\tag{10}
\]

satisfies \(Dg=D^2f+2Nh\equiv f\pmod{4A}\). Thus (8) is an exact criterion in the actual global algebra. It does not assume that a coefficientwise antiderivative on a Laurent cover descends globally.

On Laurent coefficients, \(\overline N\) retains exponents congruent to two modulo four, because \((k-k^3)/2\) is odd exactly for \(k\equiv2\pmod4\). Consequently every actual primitive must satisfy

\[
[z^k]f\in kS+4S
\quad\text{for every integer }k.
\tag{11}
\]

The exponent-zero condition is \([z^0]f\in4S\). These are useful local Hasse tests; the second line of (8) retains the actual global membership condition. In particular a nonzero coefficient \(c(Q)\lambda\) with \(c\notin4S\) is not a unary boundary merely because \(c\) is divisible by \(Q^2\).

## A selected product-cycle obstruction

For the product cycles

\[
T_m=T(X,X,X^mY),
\qquad
T(f,g,h)=f\wedge gh+g\wedge hf+h\wedge fg-1\wedge fgh,
\tag{12}
\]

their actual scalar terms are

\[
H_m=2L(X)X^{m+1}Y+L(X^mY)X^2.
\tag{13}
\]

The Tate inversion \(\iota:z\mapsto z^{-1}\) fixes \(X,a,b\), sends \(Y\) to \(-X-Y\), and satisfies \(\iota D=-D\iota\). Thus the exact identity is

\[
\iota H_m-H_m
=2L(X)X^{m+2}+X^2L(X^{m+1}).
\tag{14}
\]

To reduce this identity integrally, write \(y=DX\), \(s=D^2X=X+6X^2+2a\). The ordinary product rule gives

\[
L(X^r)
=\binom r3X^{r-3}y^3
+\binom r2X^{r-2}ys
+2rX^ry,
\tag{15}
\]

omitting zero terms for small \(r\). Therefore

\[
L(X^r)\equiv\binom{r+1}{3}X^r\pmod{2A}.
\tag{16}
\]

The binomial coefficient is odd exactly when \(r\equiv2\pmod4\). Equations (14)–(16) imply

\[
\iota H_1-H_1=X^4,\qquad
\iota H_3-H_3=0,\qquad
\iota H_{2j}-H_{2j}=0
\quad\pmod{2A}.
\tag{17}
\]

Consider the specified unit-period candidate

\[
\mathcal H=13u_1H_3-u_3H_1,
\qquad u_1\equiv u_3\equiv1\pmod{2S},
\tag{18}
\]

with the coefficients from the product-cycle calculation. Then

\[
\iota\mathcal H-\mathcal H=X^4\pmod{2A}.
\tag{19}
\]

The raw exact-product syzygies being tested are

\[
E_{ij}=2T(X^i,X^j,Y)+ijT_{i+j-2},\qquad i,j\ge1.
\tag{20}
\]

Their scalar terms modulo two are \(ijH_{i+j-2}\). If \(ij\) is odd, its index is even; otherwise the term is zero. Thus every scalar term from an \(S\)-integral combination of the raw \(E_{ij}\) is inversion invariant modulo two.

Suppose such corrections and any scalar coefficient \(c(Q)\) made

\[
f=\mathcal H-c(Q)+\sum_{i,j}r_{ij}(Q)H_{E_{ij}}
\tag{21}
\]

a unary boundary modulo two. Then \(\Pi_2f=0\) by (5). Modulo two the operators \(\Pi_2\) and \(\iota\) commute, whereas

\[
(\iota-1)\Pi_2f
=\Pi_2X^4=X^4\ne0.
\tag{22}
\]

The last nonvanishing follows from the actual monic normal presentation of \(A/2A\) over \((S/2S)[X]\). This contradiction proves that the proposed raw-syzygy repair cannot produce an integral unary primitive, even modulo two. The same argument survives multiplication of (18) by a positive power of \(Q\) and a coefficient unit. It applies in particular to the attempted residual coefficient \(c(Q)=\Delta^2\), where \(\Delta=Q\) times a unit.

## Scope

The obstruction in (22) concerns the raw \(S\)-integral span (20). It does not include its saturation: if \(ij\) is even, \(E_{ij}/2\) can itself be an integral chain outside that raw span. Nor does it include other product cycles such as \(T(X,Y,XY)\), whose scalar Cartier contribution can change this obstruction. It therefore supplies neither a universal conductor-four lower bound nor \(Q\)-torsion-freeness for the full old source.

The exact criteria (5) and (8) remain available for those larger candidates. They distinguish an actual integral unary filler from a rational primitive with surviving prime denominators, and they retain the positive-sewing coefficient instead of dividing it away.
