# Cotangent cyclic tensor

Status: the integral square-zero extension by the actual dual module supplies a perfect invariant form and an explicit order-three cyclic operation on closed three-input tensors. Its exactly-one-dual-color component retains the selected value \(n\dim V_n\) without division by three. A finite rational kernel gives an actual integral three-input collision homotopy for an ordered state product, including the transformed conformal Cauchy current. This is local higher OPE data, not a Connes operator on the current Chevalley cone or a completed integral comparison with native genus-one sewing. Written 2026-10-23.

## Integral extension and pairing

The [entry](../ENTRY.md) was read in full. Use the coordinate-stable integral vertex algebra \(A\), its dual module \(U=A^\#\), and the invariant form \(B\) on their common fraction-field VOA. Each grade of \(A\) is finite free and pairs perfectly with the corresponding grade of \(U\). The actual \(A\)-module structure on \(U\), divided translations, and divided positive coordinate operators are accepted inputs.

Introduce a square-zero symbol \(\epsilon\) and set

\[
W=A\oplus\epsilon U
\subset V_F\otimes_F F[\epsilon]/\epsilon^2.
\tag{1}
\]

This is an actual integral vertex algebra. Its product is the restriction of the displayed scalar extension:

\[
Y_W(a+\epsilon u,z)(b+\epsilon v)
=Y_A(a,z)b
+\epsilon\bigl(Y_U(a,z)v+e^{zT}Y_U(b,-z)u\bigr).
\tag{2}
\]

The mixed product lies in \(U((z))\) by module stability and integral skew symmetry; the product of two \(\epsilon U\) states is zero. Thus Jacobi and all divided coordinate identities follow from the ambient vertex algebra, with no abstract square-zero extension theorem needed. The vacuum and conformal vector are \(\mathbf1_A\) and \(\omega_A\).

Define

\[
\boxed{
B_W(a+\epsilon u,b+\epsilon v)=B(a,v)+B(u,b).
}
\tag{3}
\]

This form is integral, symmetric, and perfect grade by grade. It is invariant: extend \(B\) over the dual numbers and then extract the \(\epsilon\)-coefficient. In particular, all opposite-coordinate adjoint identities hold for actual \(W\)-fields. The two summands in (1) are isotropic; \(B_W(\mathbf1_A,\mathbf1_A)=0\) and \(B_W(\mathbf1_A,\epsilon\mathbf1)=1\).

## An actual order-three operation

For finite states \(a,b,c\in W\), define the closed three-input tensor

\[
\Theta(a,b,c)=B_W(c,Y_W(a,1)b).
\tag{4}
\]

Evaluation at one means the finite sum of coefficients that can pair with the finitely many grades of \(c\); it is not an unrestricted sum of states. For homogeneous inputs it is simply

\[
\Theta(a,b,c)
=B_W\bigl(c,a_{\mathrm{wt}(a)+\mathrm{wt}(b)-\mathrm{wt}(c)-1}b\bigr).
\tag{5}
\]

Put \(\sigma=(-1)^{L_0}\). The finite divided operator \(e^{\pm L_1}=\sum_{j\ge0}(\pm1)^jL_1^{(j)}\) preserves both integral colors. Define

\[
\boxed{
r(a\otimes b\otimes c)
=\sigma c\otimes e^{-L_1}a\otimes e^{-L_1}\sigma b.
}
\tag{6}
\]

This is the cyclic permutation of the three marked sphere coordinates, with their state-coordinate changes retained. Direct calculation gives

\[
\boxed{r^3=1,\qquad \Theta r=\Theta.}
\tag{7}
\]

For the first identity use \(\sigma e^{-L_1}=e^{L_1}\sigma\). For the second, invariance and skew symmetry give

\[
\begin{aligned}
\Theta(a,b,c)
&=B_W\bigl(b,Y_W(e^{L_1}\sigma a,1)c\bigr)\\
&=B_W\bigl(e^{L_1}b,Y_W(c,-1)e^{L_1}\sigma a\bigr)\\
&=B_W\bigl(e^{-L_1}\sigma b,
Y_W(\sigma c,1)e^{-L_1}a\bigr),
\end{aligned}
\tag{8}
\]

which is (7). Every exponential in (6)–(8) is a finite integral divided-positive-coordinate sum on its input. No residue-characteristic integer is inverted.

## The selected tensor and its color normalization

Let \(p_i\in A_n\), \(w_i\in U_n\) be dual bases. In the exactly-one-dual-color summand of \(W^{\otimes3}\), consider

\[
z_n=\sum_i\omega\otimes p_i\otimes\epsilon w_i.
\tag{9}
\]

Then

\[
\boxed{\Theta(z_n)=\sum_iB(w_i,L_0p_i)=n d_n.}
\tag{10}
\]

This is an actual state-dependent three-point pairing. It does not use the augmentation of the induced vacuum module. The rotated tensors retain every \(L_1\)-descendant in (6), and have the same value by (7).

Write

\[
T^{(1)}=(\epsilon U\otimes A\otimes A)
\oplus(A\otimes\epsilon U\otimes A)
\oplus(A\otimes A\otimes\epsilon U).
\tag{11}
\]

The operation \(r\) permutes these three direct summands freely. Hence the cyclic norm is an integral isomorphism

\[
\boxed{
N:(T^{(1)})_{C_3}\xrightarrow{\sim}(T^{(1)})^{C_3},
\qquad [x]\longmapsto x+rx+r^2x.
}
\tag{12}
\]

Indeed, projection to any one dual-color position determines an invariant uniquely, and identifies the coinvariant module with that position. There is no three-primary averaging obstruction in (12). The functional \(\Theta\) descends to coinvariants and takes \([z_n]\) to \(nd_n\). Its value on the orbit sum \(Nz_n\), viewed as an ordinary tensor, is \(3nd_n\). These are different normalizations; the latter value does not require dividing the former class by three. Equivalently, \(\Theta\circ N^{-1}\) is an integral functional on the invariant module.

The two-color sewing normalization is similarly explicit. The ordered duality tensor

\[
\mathsf c_n^+=\sum_i p_i\otimes\epsilon w_i
\tag{13}
\]

is the coevaluation for the \(A_n,U_n\) color pairing and contracts against \(L_0\) to \(nd_n\). The full perfect form on \(W_n\) instead has coevaluation

\[
\mathsf c_n^W=\mathsf c_n^++\operatorname{flip}(\mathsf c_n^+),
\qquad
B_W((L_0\otimes1)\mathsf c_n^W)=2nd_n.
\tag{14}
\]

The ordered tensor is legitimate colored duality, but does not satisfy the coevaluation zigzag for all of \(W_n\); it recovers only the appropriate color. Thus replacing native colored sewing by the full uncolored \(W\)-sewing changes its trace normalization. Coinvariants of the branch flip can retain the ordered class integrally, but this does not identify that class with the full coevaluation (14).

## A finite three-input collision homotopy

There is a concrete higher OPE calculation underlying the ordered product. Use additive coordinates and the three-input residue differential with the convention

\[
\begin{aligned}
d_2(b\otimes a\otimes c;F)
={}&\sum_j(b\otimes a_jc;F_{23,j})\\
&-\sum_j(a\otimes b_jc;F_{13,j})\\
&-\sum_j(b_ja\otimes c;F_{12,j}).
\end{aligned}
\tag{15}
\]

Here the second index on \(F_{ij,j}\) denotes the Laurent exponent along the indicated collision diagonal. This is the collision differential already recorded in [higher Ward descent](higher-ward-descent.md#the-actual-three-input-differential). The displayed source and faces below form an integral finite subdiagram of that residue construction; a complete integral chiral complex is not inferred from this subdiagram.

Let \(G(s)\in R[s,s^{-1}]\) have no negative power below \(s^{-1}\), and set

\[
\boxed{
F(z_1,z_2,z_3)
=\frac{G(z_1-z_2)}{z_2-z_3}.
}
\tag{16}
\]

Apply (15) to \((b,a,\mathbf1)\). Put \(x=z_1-z_3\), \(y=z_2-z_3\). Along the \(23\) diagonal,

\[
F=\sum_{r\ge0}(-1)^r\partial_x^{[r]}G(x)\,y^{r-1}.
\]

Only \(r=0\) survives, because \(a_{r-1}\mathbf1=0\) for \(r\ge1\). Along the \(13\) diagonal the expansion of \(G(x-y)/y\) has nonnegative powers of \(x\); all its modes annihilate \(\mathbf1\). Along the \(12\) diagonal, the coefficient of \((z_1-z_2)^j\) is \(G_j/y\). Consequently,

\[
\boxed{
d_2(b\otimes a\otimes\mathbf1;F)
=(b\otimes a;G)
-(c_G\otimes\mathbf1;s^{-1}),
\qquad
c_G=\operatorname{Res}_sG(s)Y(b,s)a.
}
\tag{17}
\]

For \(G=s^{-1}\), this is the normal-product relation with \(c_G=b_{-1}a\). The first differential on either displayed face is \(d_1(a\otimes b;f)=\operatorname{Res}_s f(s)Y(a,s)b\); therefore \(d_1d_2=0\) in (17) is already an exact equality of integral states before imposing any additional quotient. Formula (17) is an actual degree-two collision chain for the ordered product versus its fused-state face. It is stronger data than the antisymmetric current commutator. It has no factorial denominators, and its proof uses only the displayed integral Hasse expansion and creation. Inserting a dual-color spectator \(u\) at infinity pairs the two faces to the same value \(B(u,c_G)\). This proves their cancellation by actual OPE, while retaining that value on each face individually.

## The conformal Cauchy current gives a finite kernel

At sewing order \(Q^0\), put \(\delta=t-1\). The conformal Cauchy current in the original global coordinate is

\[
\mathcal D_\omega
=\frac{\delta z^2}{(z-t)(z-1)}\,\omega\,dz.
\tag{18}
\]

The Möbius coordinate

\[
s=\frac{z-t}{z-1}
\tag{19}
\]

sends the auxiliary mark to zero and the main mark to infinity. Since \(\omega\) is quasiprimary and the Schwarzian of (19) vanishes, the weight-two current transforms to \(G_\omega(s)\omega\,ds\), where

\[
\boxed{
G_\omega(s)
=\frac{(t-s)^2(1-s)^2}{\delta^2s}
=\frac1{\delta^2}\left(
\frac{t^2}{s}-2t(t+1)+(t^2+4t+1)s-2(t+1)s^2+s^3
\right).
}
\tag{20}
\]

This follows directly from \(z=(t-s)/(1-s)\) and \(dz/ds=\delta/(1-s)^2\). Therefore (16) with \(G=G_\omega\) is a finite rational collision kernel with only the allowed pairwise diagonal poles. Its fused state is explicitly

\[
\boxed{
c_{G_\omega}(a)
=\frac1{\delta^2}\left(
t^2L_{-2}a-2t(t+1)L_{-1}a
+(t^2+4t+1)L_0a
-2(t+1)L_1a+L_2a
\right).
}
\tag{21}
\]

For \(a=p_i\in A_n\), pairing with \(w_i\in U_n\) selects only the \(L_0\) term, giving the finite selected moment

\[
\sum_iB(w_i,c_{G_\omega}(p_i))
=\frac{t^2+4t+1}{\delta^2}\,nd_n.
\tag{22}
\]

The remaining terms in (21) are retained in the actual chain even though weight orthogonality removes them from (22). If the chosen \(I\)-current problem permits only \(b=\lambda\omega\in I\), every formula (18)–(22) is multiplied by \(\lambda\); the construction does not cancel that factor.

To compare (20) with the original marked-module presentation, the local coordinate maps are also needed. For the original auxiliary coordinate \(v=z/t-1\) and main coordinate \(x=z-1\), they are

\[
s=\frac{tv}{\delta+tv},
\qquad
s^{-1}=\frac{x}{x-\delta}.
\tag{23}
\]

Their linear coefficients are units over \(R[t,t^{-1},\delta^{-1}]\); their state operators consist of geometric-unit scalings and finite divided \(L_1\)-operations. Thus this change is integral, but it is not the identity on either marked state. Formula (22) concerns the explicitly displayed standard states at zero and infinity. Transporting a pre-existing coevaluation requires applying both operators in (23); identical-coordinate diagonal actions cannot replace them.

## What this comparison supplies

In the local induced-vacuum presentation with section \(a\mapsto(a\,s^{-1})v\), the two faces of (17) are exactly the ordered action and its actual fused-state section. Hence (17) supplies the first native collision homotopy for the quadratic relation underlying \(r(\mathcal D_b,a)\). Changing to the global Cauchy section retains old regular currents and the scalar-vacuum relation when \(c_G\) has a scalar component. Neither is silently discarded.

The cyclic tensor (4) and the collision chain (17) are genuine integral vertex-algebra data. They provide more than a cyclic structure declared on the Chevalley complex. They do not yet give an integral Connes operator, a cyclic structure on the actual sewn coefficient bimodule, or a comparison killing the complete selected cone class. Such a comparison must place all main-point action faces and coordinate operators (23) into the native global complex, retain the separate Shapiro defect, and preserve the selected arithmetic pairing.

The cotangent extension itself does not solve that descent: its square-zero ideal is nonzero, its vacuum is isotropic for (3), and its full sewn trace is the doubled value (14). Projection \(W\to A\) kills every exactly-one-dual-color tensor. The integral cyclic data can therefore be used as a colored local comparison, not as a holomorphic replacement for the target. The normalized arithmetic pairing is treated separately in [symmetric cyclic sewing](symmetric-cyclic-sewing.md).
