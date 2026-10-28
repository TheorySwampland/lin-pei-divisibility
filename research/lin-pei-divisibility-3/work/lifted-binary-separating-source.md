# The lifted binary separating source

Thirteenth-batch construction, 2026-10-28. This record supplies an integral stable model and Hodge frame for the binary separating family, an actual moving CM coefficient order, a physical grade-two cap class in its normalization quotient, and an integral primal evaluator for the first scalar normal coefficient. The first moved-CM channel and both selected Hasse precisions are also compared with the original physical source. The exact characteristic-two quaternion criterion is accepted from [binary-genus-two-overlap.md](binary-genus-two-overlap.md), without re-audit. The missing comparison is the complete binary physical-to-Hodge evaluator through normal degree four and six. New derivations await independent review.

The [entry](../ENTRY.md) and [input convention](../input/README.md) govern the task. No unitarity, perfect original cap, integral genus-two form, or fixed characteristic-zero quaternion CM fiber is assumed.

## The integral stable family

Let \(R\) be a complete DVR of mixed characteristic \((0,2)\), with residue field containing \(\mathbb F_4\). Consider
\[
\boxed{
C_{a,b,s}:\quad y^2+h(x)y=x^3,\qquad
h(x)=1+a x+b s x^2+s^3x^3.
}
\tag{1}
\]
This is an integral lift of the actual characteristic-two family. Set
\[
u=x/y,\qquad v=s y/x,\qquad uv=s,\qquad 1/x=u^2Q.
\]
A direct substitution gives
\[
\boxed{
Q^2+(bv-1)Q+a uQ^2+u^3Q^3+v^3=0.
}
\tag{2}
\]
At \(u=v=a=b=0,Q=1\), the derivative in \(Q\) is \(2-1=1\). Thus (2) has a unique formal solution \(Q\equiv1\). This gives the actual semistable node \(uv=s\), integrally, without dividing by two.

At \(v=0\), the component is
\[
E_a:\quad y^2+(a x+1)y=x^3.
\]
At \(u=0\), putting \(X=-v,Y=-Q\) gives
\[
E_b:\quad Y^2+(bX+1)Y=X^3.
\tag{3}
\]
The attaching point on the latter is \((X,Y)=(0,-1)\). Translation by \((0,0)\) is the actual map
\[
(X,Y)\longmapsto(-Y/X^2,-Y/X^3).
\tag{4}
\]
It sends that point to the origin and preserves the invariant differential. The resulting standard marked parameter is exactly
\[
q_2=-X'/Y'=v,
\qquad q_1=-x/y=-u
\tag{5}
\]
on the two boundary components. Hence the smoothing parameter agrees with \(-s\) to first normal order in the original marked coordinates.

Equation (5) is a boundary marked-coordinate identification. It is not yet an assertion that the entire family is exact plumbing of fixed \(E_a,E_b\) in those coordinates. Higher component-modulus and coordinate corrections remain part of the physical comparison.

The smooth charts away from the node lift the corresponding smooth characteristic-two charts. Together with (2), they give an integral formal stable family near the supersingular separating point. Equivalently, after completing at that point, the semistable model of the generic hyperelliptic equation is fixed by these charts.

## The integral Hodge frame

The actual relative differentials are
\[
\omega_1=\frac{dx}{2y+h(x)},\qquad
\omega_2=\frac{s x\,dx}{2y+h(x)}.
\tag{6}
\]
Differentiating (1) and \(u=x/y\) yields
\[
\boxed{
\omega_1=
-\frac{du}{1+2u^3Q+a u-v^3/Q^2}.
}
\tag{7}
\]
Its denominator is a unit at the node. Using \(uv=s\), one sees that both differentials are regular dualizing differentials. On the second component,
\[
\omega_2=\frac{dv}{2Q+bv-1}
=\frac{dX}{2Y+bX+1}.
\tag{8}
\]
On the first component, \(\omega_1=dx/(2y+a x+1)\). Thus the basis specializes exactly to the original two invariant elliptic differentials, with no factor of two.

Consequently
\[
\boxed{\lambda=\omega_1\wedge\omega_2}
\tag{9}
\]
is the fixed integral Hodge determinant frame. Reduction gives precisely the binary frame in the preceding note. A genus-two scalar correction relative to this frame must still be constructed; it is not supplied by the existence of the basis.

The elliptic invariants in the original differential are
\[
\boxed{
b_2=a^2,\quad
c_4=a^4-24a,\quad
c_6=-a^6+36a^3-216,\quad
\Delta=a^3-27.
}
\tag{10}
\]

## The actual moving elliptic overlap

The quaternion lifts cannot be required to fix \(a=0\) in characteristic zero. The elliptic boundary overlap can instead be constructed by an integral Hensel system. Write
\[
x_{\rm old}=u_0^2x+B,\qquad
y_{\rm old}=u_0^3y+Q_0+Q_1x.
\]
The required equations are
\[
\begin{aligned}
u_0^3&=1+aB+2Q_0,\\
Q_1^2+a u_0^2Q_1-3u_0^4B&=0,\\
2Q_0Q_1+(1+aB)Q_1+a u_0^2Q_0-3u_0^2B^2&=0,\\
Q_0^2+(1+aB)Q_0-B^3&=0.
\end{aligned}
\tag{11}
\]
For a residual order-four automorphism, take \(r\in\mathbb F_4^\times\), \(\eta^2+\eta=1\), and residue values
\[
(u_0,B,Q_0,Q_1)=(1,r,\eta,r^2).
\]
The Jacobian of (11) has unit pivots in \(u_0,B,Q_1,Q_0\). Hence there is a unique integral formal lift. Its target parameter is
\[
\boxed{a'=\frac{a u_0^2+2Q_1}{u_0^3}.}
\tag{12}
\]
The explicit solution and full genus-two normalization are developed in [binary-lifted-overlap.md](binary-lifted-overlap.md).

At \(a=0\), choose \(\zeta^2+\zeta+1=0\), \(\theta=1+2\zeta\), and \(c^3=3\) with \(c\equiv1\pmod2\). For a Teichmüller \(r^3=1\), one solution is
\[
u_0=-\theta/c,\quad B=-r,\quad Q_0=\zeta,\quad
Q_1=c\theta r^2.
\]
It satisfies \(u_0^3=\theta\) and
\[
\boxed{a'=2cr^2,\qquad (a')^3=24.}
\tag{13}
\]
Thus the lift moves among the four equianharmonic Weierstrass chart values \(a=0\) and \(a^3=24\). The original Hodge differential pulls back by \(u_0^{-1}\). In weight \(12n\), its factor is \(9^{-n}\), a unit congruent to one modulo eight.

This is an actual moving-base overlap. It is not a quaternion subgroup of the automorphism group of one fixed characteristic-zero elliptic curve.

## The actual first scalar normal evaluator

The lifted central involution has been computed through first normal order in [binary-lifted-overlap.md](binary-lifted-overlap.md#the-central-first-normal-coefficient). With its original boundary action retained, it gives
\[
\begin{aligned}
a'&=a-\frac{2a^2b}{9}s+O(s^2),\\
b'&=b-\frac{2ab^2}{9}s+O(s^2),\\
s'&=-s+\frac{5ab}{9}s^2+O(s^3),\\
M^{12n}&=1-\frac{16nab}{3}s+O(s^2).
\end{aligned}
\tag{13a}
\]
Here \(M\) is the actual Hodge determinant multiplier. Let \(F=F_0+sF_1+\cdots\) be the actual characteristic-zero vacuum coefficient in the fixed frame (9), with \(F_0=f(E_a)f(E_b)\). Its equivariance under this actual overlap forces
\[
\boxed{
F_1=-\frac{ab}{9}(a\partial_a+b\partial_b)F_0
+\frac{8nab}{3}F_0.
}
\tag{13b}
\]
This is integral at two. It vanishes at \(a=0\). Both boundary derivatives and the Hodge term remain; no division by \(F_0\) is used.

The companion [physical comparison](binary-physical-cap.md) gives an actual integral primal source for (13b). Using the accepted original Ward column
\[
\nabla_t\mathbf1=-\frac9{\Delta_t}\omega
+\frac{12nt^2}{\Delta_t}\mathbf1,
\]
one obtains
\[
\boxed{
W_1=
\frac{a^2b}{\Delta_a}\omega\otimes\mathbf1
+\frac{ab^2}{\Delta_b}\mathbf1\otimes\omega
-36nab\left(\Delta_a^{-1}+\Delta_b^{-1}\right)
\mathbf1\otimes\mathbf1.
}
\tag{13c}
\]
The original external product evaluator sends \(W_1\) to \(F_1\). Only unit discriminants and three are inverted. This constructs the actual first normal scalar row from primal insertions, not just a scalar-equivalence criterion.

The order (14) below is a boundary coefficient order. It cannot be held fixed unchanged throughout the normal deformation: on \(a^4=24a\), the actual first equation of (13a) gives
\[
c_4(E_{a'})=-16a^2b\,s+O(s^2).
\tag{13d}
\]
This drift is retained in higher mixed-characteristic comparisons.


## The mixed CM coefficient order

The first equianharmonic locus in this marked family is the finite order
\[
\boxed{\mathcal O=R[a]/(a^4-24a).}
\tag{14}
\]
It is finite free of rank four. Its discriminant \(\Delta=a^3-27\) is a unit, and its special fiber is \(k[a]/(a^4)\). This order retains the collision of all four CM chart values at two.

After the harmless coefficient extension already used in (13), its normalization is
\[
\widetilde{\mathcal O}=R^4
\]
by evaluation at \(0,2c,2c\zeta,2c\zeta^2\). The evaluation matrix on \(1,a,a^2,a^3\) factors as
\[
V\,\operatorname{diag}(1,2,4,8),
\tag{15}
\]
where \(V\) is the Vandermonde matrix of \(0,c,c\zeta,c\zeta^2\). Its determinant is a unit, since these four points have distinct residue values. Thus the exact Smith factors and quotient are
\[
\boxed{
1,2,4,8,\qquad
\widetilde{\mathcal O}/\mathcal O
\simeq R/2R\oplus R/4R\oplus R/8R.
}
\tag{16}
\]
The conductor is \(8R^4\): interpolation of a primitive branch idempotent has a degree-three denominator equal to a unit times eight.

In particular,
\[
\boxed{\frac{a^2}{4}\in\widetilde{\mathcal O},
\qquad
\left[\frac{a^2}{4}\right]\in\widetilde{\mathcal O}/\mathcal O
\text{ has exact order four}.}
\tag{17}
\]
It is integral on every separate CM branch but does not belong to the original order. Replacing the order by its normalization can therefore erase a genuine dyadic coefficient defect.

## An original physical cap on this order

Retain the original normalized VOA pairing \(B(\omega,\omega)=12n\), and write
\[
f=\sum_{i=0}^n a_i c_4^{3(n-i)}\Delta^i,\qquad
A=a_n=P_V(0)\equiv D\pmod{24}.
\tag{18}
\]
The capital \(A\) here is the selected integer character coefficient, distinct from the elliptic parameter \(a\).

The accepted original one-point identity in the good marked coordinate, retained in the [physical cap calculation](binary-physical-cap.md), is
\[
\Psi_a(\omega)=n b_2 f(E_a)+\mathscr Df(E_a),
\qquad
\mathscr Dc_4=c_6/3,\quad \mathscr D\Delta=0.
\tag{19}
\]
On the CM order \(c_4=0\), one has
\[
f(E_a)=A\Delta_a^n,\qquad
\mathscr Df(E_a)=0,\qquad
\Psi_a(\omega)=n a^2A\Delta_a^n.
\tag{20}
\]
The original current and translated-current rows vanish. A true primary-two row is divisible by \(c_4^2\), so it vanishes on this CM order. Hence contracting the first covector with the **original** grade-two coevaluation leaves exactly the stress pairing. This is a characteristic-zero identity of the original covectors, without a perfect integral Gram matrix or an integral primary projection.

Divide the boundary row by the units \(\Delta_a^n\Delta_b^n\), only to express its coefficient ideal. The original grade-two contraction is then
\[
\widehat C_2(a,b)
=\frac{a^2A}{12}
\left(n b^2\frac{f(E_b)}{\Delta_b^n}
+\frac{\mathscr Df(E_b)}{\Delta_b^n}\right).
\tag{21}
\]
The second term is retained. At \(b=0\),
\[
\frac{f(E_b)}{\Delta_b^n}=A+O(b^3),\qquad
[b^2]\frac{\mathscr Df(E_b)}{\Delta_b^n}
=4608a_{n-1}.
\]
Indeed, only the \(a_{n-1}c_4^3\Delta^{n-1}\) term contributes: \(c_4^2\) has coefficient \(576b^2\), \(c_6(0)=-216\), and \(\Delta(0)=-27\). Consequently
\[
\boxed{
[b^2]\widehat C_2
=a^2\left(\frac{nA^2}{12}+384A a_{n-1}\right).
}
\tag{22}
\]
The correction is integral. Thus the original physical coefficient has the exact normalization-descent class
\[
\boxed{
\left[\frac{nA^2a^2}{12}\right]
=\frac{nA^2}{3}\left[\frac{a^2}{4}\right]
\quad\text{in }\widetilde{\mathcal O}/\mathcal O.
}
\tag{23}
\]
Its vanishing is equivalent to \(4\mid nA^2\), hence to the dyadic part of \(\mathcal T_2=nD^2/12\in\mathbb Z\). Both \(n\) odd and \(n\equiv2\pmod4\) are retained: for odd \(A\), the displayed class has order four in the former case and order two in the latter.

This is an original physical grade-two cap over a concrete CM coefficient order. It is not yet the finite quaternion Hodge obstruction. The discriminant normalization in (21) is a boundary unit and does not authorize changing the full scalar Hodge frame or dropping its overlap multiplier.

The comparison \(D\leftrightarrow A\) also retains the actual bounded dual mark: \((D-A)e=((D-A)/12)\omega\in S\), where \(e=\omega/12\). Thus the relative physical cap class is unchanged.

## The moved-CM physical displacement

The [original cap comparison](binary-physical-cap.md#first-lifted-quaternion-cap) fixes the first moved-CM channel with every unit retained. For \(a_r=2cr^2\), the actual elliptic boundary lift has
\[
u_0^2=-c,\qquad M^{12n}=9^{-n},\qquad
f(E_{a_r})=9^{-n}f(E_0).
\]
The first partial contraction of the original grade-two propagator is \(a_r^2 f(E_{a_r})\omega/12\). Combining its actual node scale and Hodge multiplier gives
\[
\boxed{
u_0^2M^{-12n}\frac{a_r^2f(E_{a_r})}{12}\omega
=-r f(E_0)\omega.
}
\tag{23a}
\]
Thus the original \(12n\) Gram contraction produces the actual \(r s^2(\mathbf1\otimes\omega)\) displacement after reduction. This is a first-channel physical comparison, not an identification of the entire lifted overlap with a scalar evaluator.

The two coefficient precisions also retain their original physical maps. If \(\chi\in(1/4)R/R\) is the scalar coefficient multiplying \(a^2\) in (22), then
\[
12\chi\bmod2R=nA^2\bmod2R.
\tag{23b}
\]
On the branch \(n\equiv2\pmod4\), one has \(\chi\in(1/2)R/R\), and the additional well-defined map is
\[
\boxed{6\chi\bmod2R=\frac n2A^2\bmod2R.}
\tag{23c}
\]
These maps do not divide a source relation by \(n\). Their integral correction from (22) vanishes under both observations.

The original bounded family column
\[
\mathcal H_2=\nabla_b^2\mathbf1/2\in L_e,\qquad
\mathcal C_4=\Delta_b^2\mathcal H_2+b^2\nabla_b\mathbf1
\]
has the actual evaluation
\[
\sigma_b(\mathcal C_4)
=\Delta_b^2D_b^{[2]}f_b+b^2f_b'.
\tag{23d}
\]
As recorded in [binary-physical-cap.md](binary-physical-cap.md#original-coefficient-precision), its selected \(b^4\) value on \(n\equiv2\pmod4\) matches (23c), with the original first vacuum and discriminant units retained. This is a comparison of actual evaluator observations. It does not identify the full family-Hasse column with a node-grade-four insertion or remove the coefficient Tor.


## The finite-base and Hodge gap

The residual rank64 carrier cannot simply be tensored with \(R/4R\). Its ideal contains \(as\), but the actual lifted overlap has \(a'=2cr^2+O(s)\) and \(s'=u_0s+O(s^2)\), so \(a's'\) has a nonzero \(2cr^2u_0s\) term modulo four. The full formal base remains available, and finite quotients by powers of its maximal ideal provide stable mixed-characteristic carriers.

The still-needed comparison must retain the original \(q_i\) node frames, all component-modulus corrections, the scalar Hodge gauge, and the normal terms through the order detecting the second Hasse coefficient. It must explain how the original cap class (23) maps to the actual binary quaternion obstruction, rather than declare them equal because their vanishing conditions agree.

No integral scalar VOA evaluator is constructed here. In particular, integrality on all four normalized CM branches does not prove descent to (14), and the existence of the integral stable family and Hodge basis does not give an integral physical sewing contraction.
