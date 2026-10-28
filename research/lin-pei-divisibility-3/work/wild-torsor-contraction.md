# Explicit torsor contraction and its wild boundary

The completed affine good cover has an integral normal basis and an explicit contracting homotopy for every semilinear module, even though three is not invertible. The homotopy extends meromorphically with double poles at two ramification sections. At the wild infinity cluster, the exact obstruction to an integral trace-one element is the finite module \(R[[s]]/(\beta,s)^2\). For current complexes, a further explicit derivative correction has triple poles.

These constructions supply positive local maps and a bounded boundary source. They do not assert that the original VOA sheet lattice or vacuum projection admits these maps.

## Integral normal basis

Retain the good-model notation

\[
\beta^2=-3,\quad \zeta=\frac{-1+\beta}{2},\quad
Q(X)=X^3+\beta X^2-X,
\]

and put

\[
A=R[[Y]],\qquad
B=A[X]/(Q(X)-Y^2),\qquad
G=\langle\sigma\rangle\cong C_3.
\]

The action is

\[
\sigma(X)=\zeta X+r_1,\qquad
r_j=\frac{1-\zeta^j}{\beta},\qquad \sigma(Y)=Y.
\tag{1}
\]

By [the local-duality calculation](elliptic-local-duality.md), \(B/A\) is a finite étale \(G\)-torsor with discriminant
\(\mathcal D=(1+3\beta Y^2)^2\).

Set

\[
h=\frac{X^2}{Q'(X)},\qquad
h_j=\sigma^j(h),\qquad
d_j=\frac{\zeta^{-j}-1}{\beta}.
\]

Since \(Q'(\sigma^jX)=\zeta^{2j}Q'(X)\),

\[
\boxed{h_j=\frac{(X+d_j)^2}{Q'(X)}.}
\tag{2}
\]

The identities
\(\sum_jd_j=\beta\) and \(\sum_jd_j^2=-1\) give

\[
\boxed{h_0+h_1+h_2=1.}
\tag{3}
\]

All \(h_j\) lie in \(B\), because \(Q'(X)\) is a unit.
More strongly, they form an integral normal basis. In the ordered basis \(1,X,X^2\), the numerators \((X+d_j)^2\) have determinant \(2\), while multiplication by \(Q'(X)^{-1}\) has determinant
\[
\operatorname{Norm}(Q')^{-1}=-\mathcal D^{-1}.
\]
Consequently,

\[
\boxed{
\det(h_0,h_1,h_2)=-\frac2{(1+3\beta Y^2)^2}\in A^\times.
}
\tag{4}
\]

At \(Y=0\), the values of \(h\) at the three attachment sections are
\((0,-\zeta^2,-\zeta)\). Their sum is one.

## Contracting homotopy

Let \(M\) be any \(B\)-module with a semilinear \(G\)-action:
\(g(bm)=g(b)g(m)\). Use homogeneous equivariant cochains

\[
C^r(G,M)=
\{f:G^{r+1}\to M:
f(gg_0,\ldots,gg_r)=g f(g_0,\ldots,g_r)\},
\]

with the alternating omission differential \(\delta\).
For \(r\ge1\), define

\[
\boxed{
(Hf)(g_0,\ldots,g_{r-1})
=\sum_{g\in G}g(h)\,f(g,g_0,\ldots,g_{r-1}).
}
\tag{5}
\]

Semilinearity shows that \(Hf\) is equivariant. In the augmented degree zero, (5) is the map

\[
\boxed{
P_h(m)=\sum_{g\in G}g(hm)\in M^G.
}
\tag{6}
\]

It restricts to the identity on \(M^G\), by (3). Expanding the omission differential proves

\[
\boxed{\delta H+H\delta=1}
\tag{7}
\]

on the augmented complex: the terms containing the inserted first argument cancel pairwise, and the remaining coefficient is \(\sum_g g(h)=1\).

Thus \(H^r(G,M)=0\) for \(r>0\), and taking invariants is exact on semilinear \(B\)-modules. These are explicit integral maps, not averaging by \(1/3\).

## Explicit matching-sheet projector and descent inverse

For \(b_0=1,b_1=X,b_2=X^2\), the ordinary trace-dual basis is

\[
b_0^\vee=\frac{X^2+\beta X-1}{Q'(X)},\qquad
b_1^\vee=\frac{X+\beta}{Q'(X)},\qquad
b_2^\vee=\frac1{Q'(X)}.
\tag{8}
\]

Indeed, \(\operatorname{Tr}(b_i b_j^\vee)=\delta_{ij}\).
The separability idempotent is therefore

\[
\boxed{
e=
\frac{X_1^2+X_1X_2+X_2^2+\beta(X_1+X_2)-1}
{Q'(X_2)}
\in B\otimes_A B.
}
\tag{9}
\]

On the component \(X_1=X_2\) it is one; on the two other graph components of the torsor it is zero. This follows from the divided difference of \(Q(X)-Y^2\).

If \(N=M^G\), the natural map \(B\otimes_A N\to M\) has the following integral inverse:

\[
\boxed{
m\longmapsto
\sum_{i=0}^2 b_i\otimes
\sum_{g\in G}g(b_i^\vee m).
}
\tag{10}
\]

To check this, use
\(\sum_i b_i g(b_i^\vee)=\delta_{g,1}\), which is (9). On elements \(b\otimes n\), the reverse composition is the ordinary trace-dual expansion of \(b\). This is the explicit form of [finite étale Galois descent](https://stacks.math.columbia.edu/tag/0CDQ) for this cover.

## Pole of the trace-one element

Use the integral infinity coordinates from the local-duality note,

\[
z=-X/Y,\quad s=1/Y,\qquad
z^3-\beta sz^2-s^2z+s=0.
\tag{11}
\]

Since \(Q'(X)=-(\beta z+s)^2/s^2\),

\[
\boxed{
h=-\frac{z^2}{(\beta z+s)^2}
=-\frac{(1-sz)^2}{(z^2-\beta)^2}.
}
\tag{12}
\]

The second equality uses
\((\beta z+s)(1-sz)=-z(z^2-\beta)\).
Let \(P_\pm\) be the two sections \(z=\pm\gamma\), with \(\gamma^2=\beta\). Then \(h\) has exactly a double pole at each of \(P_\pm\), and no generic pole at the third fixed point \(O\). Its value at \(O\) is \(1/3\).

Thus, on the whole good curve,

\[
h_j\in\Gamma(E_R,\mathcal O(2P_++2P_-)).
\tag{13}
\]

One use of (5) increases the allowed pole divisor by the fixed effective divisor \(2P_++2P_-\), of degree four. The two sections collide with \(O\) in the special fiber. Accordingly, (13) must be handled as a combined Cartier pole divisor; splitting it into independent integral Laurent expansions at \(P_+\) and \(P_-\) would introduce denominators.

The intersection cost at the vacuum section is exact: \(v_3(\gamma)=1/4\), so restricting \(2P_++2P_-\) to \(O\) gives valuation \(2(1/4)+2(1/4)=1\). This is precisely the denominator in \(h(O)=1/3\).

No alternative integral trace-one element can be regular at the wild closed point. Reduction there makes every regular trace a multiple of three, hence zero in the residue field. A trace-one function cannot therefore be obtained merely by allowing poles at the three attachment nodes, which are disjoint from this closed point.

## Exact wild trace obstruction

Put

\[
A_\infty=R[[s]],\qquad
B_\infty=A_\infty[z]/(z^3-\beta sz^2-s^2z+s).
\]

The ordinary trace, in the basis \(1,z,z^2\), is

\[
\boxed{
N(a_0+a_1z+a_2z^2)=3a_0+\beta s a_1-s^2a_2.
}
\tag{14}
\]

Hence

\[
\boxed{
N(B_\infty)=(3,\beta s,s^2)=(\beta,s)^2
\subsetneq A_\infty.
}
\tag{15}
\]

The exact boundary module is not just a nonzero unspecified obstruction. For the cyclic cochain complex, the odd cohomology vanishes and

\[
\boxed{
H^{2m+1}(G,B_\infty)=0\quad(m\ge0),\qquad
H^{2m}(G,B_\infty)=A_\infty/(\beta,s)^2\quad(m\ge1).
}
\tag{16}
\]

Here is a direct calculation. Since \(3=-\beta^2\), the kernel of (14) is freely generated by

\[
k_1=(s,\beta,0),\qquad k_2=(0,s,\beta).
\]

The deck action is \(\sigma(z)=\zeta z-r_1s\), so

\[
(\sigma-1)z=-r_1k_1,\qquad
(\sigma-1)z^2=r_1^2s\,k_1-r_2k_2.
\tag{17}
\]

Both \(r_1=(-\beta-1)/2\) and \(r_2=(-\beta+1)/2\) are units. Therefore \(\operatorname{im}(\sigma-1)=\ker N\), while the invariant module is \(A_\infty\). This proves (16). As an \(R\)-module the nonzero even obstruction is

\[
A_\infty/(\beta,s)^2
\cong R/(\beta^2)\ \oplus\ (R/(\beta))\,s.
\tag{18}
\]

It is killed by three and supported at the single wild closed point.

## Current connection and the finite correction

The positive contraction (5) acts on semilinear modules before taking a current quotient. It does not automatically descend through a connection. If \(\nabla\) is an equivariant connection, then

\[
\boxed{
(\nabla H-H\nabla)f
=\sum_{g\in G}d(g(h))\,f(g,\ldots).
}
\tag{19}
\]

This term is explicit. On the good affine chart,

\[
\boxed{
dh=\frac{2X(\beta X-1)}{Q'(X)^2}\,dX.
}
\tag{20}
\]

It has at most triple poles at \(P_\pm\). Equivalently, in the original \(U\)-coordinate,

\[
h=\frac13-\frac{2\alpha}{3U}+\frac{\alpha^2}{3U^2},
\qquad
dh=\frac{2\alpha(U-\alpha)}{3U^3}\,dU.
\tag{21}
\]

The identity \(\sum_gd(g(h))=0\) holds, but it does not remove (19) for an arbitrary cochain because the accompanying states need not coincide.

At the level of geometric pole bookkeeping, adding the ramification-vacuum insertions permits a finite negative-mode correction: the required additional scalar pole orders are two for \(h\) and three for \(dh\). This bounds the required source; it does not establish integrality of its VOA state coefficients or membership in the original source. A source allowing poles only at the attachment nodes cannot absorb it. Also, in a quotient by \(\operatorname{im}\nabla\), the Leibniz relation
\(h\nabla v=\nabla(hv)-(dh)v\) shows exactly why the \(dh\) row must be kept.

The next global comparison must therefore use (5), (10), and the correction (19), together with the boundary module (18). These maps remove division by three on the free node torsor but do not erase the wild ramification source or identify its image under the original VOA vacuum functional.
