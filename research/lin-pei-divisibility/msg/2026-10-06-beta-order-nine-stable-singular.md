# Stable ternary singular subspace

This is an independent finite-form calculation for the balanced order-nine branch. The construction was derived before reading any new stable-neighbor proof. Only afterward was the sign convention compared with the frozen [cube-fixed companion](../work/order-nine-cube-companion.md#equivariant-finite-form). No literature search, classification of \(B\), theta inventory, or predecessor-file edit is used. The Markdown style skill is applied.

## Finite form and operator

Let \(r=8a>0\), and set

\[
V=\mathbb F_3^{\,3r},\qquad
Q(x)=\sum_{j=1}^{r}\sum_{k=0}^{2}x_{j,k}^2.
\]

Choose the cyclic convention

\[
\tau(x_0,x_1,x_2)=(x_2,x_0,x_1)
\]

on every triple. Reversing this cycle gives the same conclusions. Put \(D=\tau-1\). The polar form is

\[
\mathrm b(x,y)=Q(x+y)-Q(x)-Q(y)
=2\sum_{j,k}x_{j,k}y_{j,k}.
\tag{1}
\]

Since the characteristic is three,

\[
D^2=\tau^2+\tau+1,\qquad D^3=0.
\]

For a single triple, let

\[
u=(1,1,1),\qquad v=(1,-1,0).
\]

Then

\[
D^2(x_0,x_1,x_2)=(x_0+x_1+x_2)u,
\qquad \tau u=u,\qquad \tau v=v-u.
\tag{2}
\]

Write \(u_j,v_j\) for these vectors in triple \(j\).

## Image and orthogonal quotient

Equation (2) gives

\[
\boxed{
I=\operatorname{im}D^2
=\bigoplus_{j=1}^{r}\mathbb F_3u_j,
\qquad \dim I=r.
}
\tag{3}
\]

Each \(u_j\) has \(Q(u_j)=3=0\), and distinct triples are orthogonal. Thus \(I\) is totally singular. By (1), its orthogonal complement is

\[
\boxed{
I^\perp=
\{x:x_{j,0}+x_{j,1}+x_{j,2}=0\text{ for every }j\}
=\operatorname{im}D=\ker D^2.
}
\tag{4}
\]

The two vectors \(u_j,v_j\) form a basis of the plane in triple \(j\). Therefore \(I^\perp/I\) has basis \(\bar v_1,\ldots,\bar v_r\), and

\[
\boxed{
\bar Q\!\left(\sum_jt_j\bar v_j\right)
=2\sum_jt_j^2=-\sum_jt_j^2.
}
\tag{5}
\]

Its polar form is \(\sum_jt_jt'_j\), since \(2\cdot2=1\) in \(\mathbb F_3\). In particular the quotient is nondegenerate. Equation (2) also proves

\[
\boxed{\bar\tau=1\quad\text{on }I^\perp/I.}
\tag{6}
\]

No division by three enters this finite-vector-space calculation.

## Explicit maximal subspace

Group the \(r\) triples into blocks of four. In each block, suppressing its common index offset, define

\[
w_1=v_1+v_2+v_3,\qquad
w_2=v_1-v_2+v_4.
\tag{7}
\]

These satisfy

\[
Q(w_1)=Q(w_2)=6=0,\qquad
\mathrm b(w_1,w_2)=2(2-2)=0.
\tag{8}
\]

They are orthogonal to \(I\), and vectors from distinct blocks are orthogonal. Their classes are independent in the quotient: the fourth coordinate distinguishes \(\bar w_2\), and the third distinguishes \(\bar w_1\). Taking the vectors (7) from every block, put

\[
\boxed{
H=I\oplus
\operatorname{span}_{\mathbb F_3}
\{w_{b,1},w_{b,2}:1\le b\le r/4\}.
}
\tag{9}
\]

The displayed sum is direct because these quotient classes are independent. Equations (5), (7), and (8) prove that \(H\) is totally singular and

\[
\dim H=r+2(r/4)=\frac{3r}{2}.
\tag{10}
\]

The ambient polar form (1) is nondegenerate, so \(H\subset H^\perp\) and both dimensions equal \(3r/2\). Consequently \(H=H^\perp\), and \(H\) is a maximal totally singular subspace.

Finally \(D I=0\), and (2) gives, in each block,

\[
Dw_1=-(u_1+u_2+u_3),\qquad
Dw_2=-(u_1-u_2+u_4).
\]

Thus \(DH\subset I\subset H\), proving

\[
\boxed{\tau H=H,\qquad I\subset H.}
\tag{11}
\]

This explicit construction already works whenever \(4\mid r\); the required \(r=8a\) satisfies that condition.

## Discriminant normalization

For the actual complement discriminant, the prescribed convention is

\[
q_C(x)=\frac{Q(x)}3\pmod{\mathbb Z}.
\]

Its discriminant bilinear form is therefore

\[
b_C(x,y)=\frac{2\sum x_{j,k}y_{j,k}}3\pmod{\mathbb Z}.
\tag{12}
\]

The frozen companion identifies the ordinary bilinear form of \(B/3B\) with the dot product. Its lattice quadratic numerator is consequently
\(Q_B=\tfrac12\sum x_{j,k}^2=2Q\) in \(\mathbb F_3\). Since \(F=B(3)\),

\[
q_F=\frac{Q_B}3=\frac{2Q}3,\qquad
-q_F=\frac Q3=q_C\pmod{\mathbb Z}.
\tag{13}
\]

This verifies both the factor one half and the complement sign. Under the basis of (5), the reduced complement form is

\[
\bar q_C(t)=\frac{2\sum_jt_j^2}3,\qquad
\bar b_C(t,t')=\frac{\sum_jt_jt'_j}3
\pmod{\mathbb Z}.
\tag{14}
\]

The opposite reduced form is
\(\bar q_F(t)=\sum_jt_j^2/3\).
The same subspace \(H\) is totally singular for either sign. Its full inverse image in \(C^*\) is therefore the usual even unimodular overlattice of \(C\) associated with a maximal isotropic subgroup, and is stable under the actual lattice action inducing \(\tau\). This last statement uses only the given actual discriminant identification and the construction above; it makes no assertion about a theta coefficient or orbifold transfer.

## Review

The author independently derived (1)–(11) before consulting the frozen scaling convention, and then checked (12)–(14). A separate focused reviewer independently obtained the same image, quotient form, quotient action, and an equivalent explicit four-triple construction, with a further independent normalization check. That reviewer then read this complete saved note and the complete frozen cube companion, confirming every factor and sign and the stable even unimodular overlattice consequence. The author read back this complete note. Final saved-source review: **PASS**. No new stable-neighbor proof was consulted.
