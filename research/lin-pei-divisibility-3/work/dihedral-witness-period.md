# Dihedral action on the literal witness period

The signed periodic resolution has an explicit integral inversion map. Combined with the graded leg reflection and the actual opposite-source involution, it sends the cubic period \(z^{\otimes3}\) in bidegree \((2,3)\) to its negative. This sign has three separate contributions: the opposite-source action, the graded transposition, and the degree-two resolution map. Pure leg reflection with its resolution correction fixes this period instead.

The same chosen resolution map sends the complete coherent primitive \(P_H\) exactly to \(P_{\Theta H}\), with no change of \(\alpha\). The cycle comparison and its cubic period remain explicit below. None of these source identities supplies reflection invariance of the original selected evaluator or its point coefficient.

The [entry](../ENTRY.md) was read in full. The input is the actual same-scalar opposite witness from [ternary-adjoint-current-return.md](ternary-adjoint-current-return.md#an-opposite-witness-at-the-same-clearing-scalar), together with the [signed coherent cube](ternary-cyclic-cube-homotopy.md#full-cyclic-primitive). These are author derivations awaiting independent review.

## The actual source involution

Let \(C\) be the retained literal circle-source complex. On degree zero its involution is \(\Theta_0=\theta=e^{L_1}(-1)^{L_0}\); on a labelled degree-one pair it is
\[
\Theta_1[a,b]=-[\theta a,\theta b].
\tag{1}
\]
All expressions mean the original finite homogeneous expansion. The exact state identity \(\theta(a\circ b)=-(\theta a)\circ(\theta b)\) gives
\[
\Theta^2=1,
\qquad d\Theta=\Theta d.
\tag{2}
\]
Thus this is an actual involution of the retained two-term source, not merely an action on its Zhu quotient.

Write
\[
|h|=1,\quad |x|=0,\quad dh=\alpha x,\quad dx=0,
\quad \Theta x=x,
\]
with \(h=H_\alpha\), \(x=\omega\), and the original possibly nonunit \(\alpha\). Since two is a unit above three, put
\[
h_+=\frac12(h+\Theta h),
\qquad
z=h_+-h=\frac12(\Theta h-h).
\tag{3}
\]
Then \(dh_+=\alpha x\), \(dz=0\), \(\Theta h_+=h_+\), and \(\Theta z=-z\). There is no rescaling of \(\alpha\).

## Signed leg reflection

On \(C^{\otimes3}\), use the stated signed right cycle
\[
g(a\otimes b\otimes c)
=(-1)^{|c|(|a|+|b|)}c\otimes a\otimes b,
\qquad \mathsf N=1+g+g^2.
\tag{4}
\]
Choose the graded reflection fixing the first leg and interchanging the second and third:
\[
J(a\otimes b\otimes c)
=(-1)^{|b||c|}a\otimes c\otimes b.
\tag{5}
\]
These actual graded permutations obey
\[
g^3=J^2=1,
\qquad JgJ=g^{-1},
\qquad dg=gd,
\qquad dJ=Jd.
\tag{6}
\]
Let \(\vartheta=\Theta^{\otimes3}\). It is a chain involution commuting with both graded permutations. Hence
\[
A=J\vartheta
\quad\text{satisfies}\quad
A^2=1,
\quad Ag=g^{-1}A,
\quad Ad=dA.
\tag{7}
\]
The ungraded transposition is not used; it would lose the essential sign on three odd source legs.

## Integral periodic inversion map

Use group cochain degree \(p\in\mathbb Z\), internal homological degree \(q\), total degree \(q-p\), and exactly the differential
\[
\delta^p=
\begin{cases}
g-1,&p\text{ even},\\
\mathsf N,&p\text{ odd},
\end{cases}
\qquad
\mathbb D=d+(-1)^q\delta.
\tag{8}
\]
Define the following group-ring units, for every integer \(p\):
\[
\begin{array}{c|rrrr}
p\bmod4&0&1&2&3\\ \hline
a_p(g)&1&-g&-1&g.
\end{array}
\tag{9}
\]
The explicit dihedral map on bidegree \((p,q)\) is
\[
\boxed{\mathcal R_{p,q}=a_p(g)J\Theta^{\otimes3}.}
\tag{10}
\]
Every entry is integral, and the formula applies also in negative Tate degrees. It uses only a sign and an actual cyclic permutation; there is no division or group average.

The group-direction chain identity is
\[
\boxed{\delta^p\mathcal R_{p,q}=\mathcal R_{p+1,q}\delta^p.}
\tag{11}
\]
For example, at \(p\equiv0\), its right side is
\[
-gA(g-1)=-g(g^{-1}-1)A=(g-1)A.
\]
At \(p\equiv2\), the same calculation has both opposite signs. At the two odd degrees, (11) follows from \(\mathsf Ng=\mathsf N\) and \(A\mathsf N=\mathsf NA\). Since the internal degree is unchanged and \(\mathcal R\) commutes with \(d\), this proves
\[
\boxed{
\mathcal R\mathbb D=\mathbb D\mathcal R,
\qquad
\mathcal R^2=1,
\qquad
\mathcal Rg\mathcal R=g^{-1}.
}
\tag{12}
\]
For the involution assertion, use \(a_p(g)a_p(g^{-1})=1\). Equations (10)–(12) are a strict integral dihedral lift on the supplied periodic total complex.
The two-step periodicity changes this lift's sign: \(a_{p+2}=-a_p\). Thus an identification that shifts the target by two Tate degrees must retain its orientation character.

## The cubic period sign

Place
\[
\zeta=(z\otimes z\otimes z)_{(p,q)=(2,3)}.
\tag{13}
\]
Its internal differential is zero. The signed three-cycle fixes it, because the last odd factor crosses two odd factors. The even group differential \(g-1\) is therefore also zero, so \(\mathbb D\zeta=0\).

The three factors in (10) act as follows:
\[
\vartheta(z^{\otimes3})=-z^{\otimes3},
\qquad
J(z^{\otimes3})=-z^{\otimes3},
\qquad a_2(g)=-1.
\tag{14}
\]
Consequently
\[
\boxed{\mathcal R\zeta=-\zeta.}
\tag{15}
\]
The internal combination \(J\vartheta\) actually fixes this tensor; the final minus sign in (15) is the degree-two resolution correction. Calling the tensor odd only from \(\Theta z=-z\) would not establish the total-complex assertion.

For comparison, the pure inversion lift \(\mathcal I_{p,q}=a_p(g)J\), without the opposite-source involution, satisfies
\[
\boxed{\mathcal I\zeta=+\zeta,\qquad \vartheta\zeta=-\zeta,
\qquad \mathcal R=\mathcal I\vartheta.}
\tag{16}
\]
The distinctions are necessary when comparing this algebraic reflection with a specified geometric point or physical reflection.

The norm still gives the explicit finite torsion relation. Put
\[
b_z=-(z^{\otimes3})_{(1,3)}.
\]
Since \((-1)^q=-1\) and \(\delta^1=\mathsf N\),
\[
\boxed{\mathbb Db_z=3\zeta.}
\tag{17}
\]
Neither (15) nor (17) proves that \([\zeta]\) is zero. The precise source comparison with the coherent witness primitive is given next.

## The commuting involution is a different map

There is also the direct map in every bidegree
\[
\boxed{
\mathcal T_{p,q}=\Theta^{\otimes3},
\qquad
\mathcal T\mathbb D=\mathbb D\mathcal T,
\qquad
\mathcal Tg=g\mathcal T,
\qquad
\mathcal T\zeta=-\zeta.
}
\tag{18}
\]
It needs no resolution correction because it commutes with the cyclic action. The three actual maps therefore have distinct descriptions:

| Map | Cyclic action | Value on \(\zeta\) |
| --- | --- | --- |
| \(\mathcal T=\Theta^{\otimes3}\) | Commutes with \(g\) | \(-\zeta\) |
| \(\mathcal I_{p,q}=a_p(g)J\) | Sends \(g\) to \(g^{-1}\) | \(+\zeta\) |
| \(\mathcal R=\mathcal I\mathcal T\) | Sends \(g\) to \(g^{-1}\) | \(-\zeta\) |

No geometric action is identified with one of these solely from its name as a reflection. In particular, on the actual holomorphic cover \(y^3=x(x-1)\), the map
\[
(x,y)\longmapsto(x^{-1},-y/x)
\]
commutes with \((x,y)\mapsto(x,\zeta_3y)\). It cannot be declared to implement the inversion of that deck generator. Whether the relevant source action is (18), (10), or a further coefficient-conjugate operation requires the original source-to-cover comparison.

## Exact reflection of the coherent primitive

Keep the original primitive, with its three specified bidegrees:
\[
\begin{aligned}
P_h={}&\alpha^2hxx &&\text{in }(0,1)\\
&+\alpha hhx &&\text{in }(1,2)\\
&-hhh &&\text{in }(2,3),
\qquad \mathbb DP_h=\alpha^3x^{\otimes3}.
\end{aligned}
\tag{19}
\]
Let \(h'=\Theta h=h+2z\). The choice (9) gives the literal equality
\[
\boxed{
\mathcal R P_h=P_{h'},
\qquad
\mathcal T P_h=P_{h'},
\qquad
\mathcal I P_h=P_h.
}
\tag{20}
\]
For the only nontrivial middle sign,
\[
J\vartheta(hhx)=h'xh',
\qquad
g(h'xh')=-h'h'x,
\qquad
a_1(g)J\vartheta(hhx)=(-g)(h'xh')=h'h'x.
\tag{21}
\]
On the last component the graded transposition changes \(-h'^{\otimes3}\) to \(+h'^{\otimes3}\), and \(a_2=-1\) restores the minus. The first component has no odd crossing. Thus no unspecified homotopy or scalar rescaling is hidden in (20).

For any actual degree-one cycle \(t\), retain the finite variation chain
\[
\begin{aligned}
Q(h,t)={}&-\alpha^2txx
&&\text{in }(-1,1)\\
&-\alpha(htx+hxt+ttx)
&&\text{in }(0,2)\\
&+(hht+htt)
&&\text{in }(1,3).
\end{aligned}
\tag{22}
\]
The original [variation identity](ternary-conformal-transgression.md#primitive-variation-retains-a-nonlinear-period) is
\[
\mathbb DQ(h,t)=P_{h+t}-P_h+(t^{\otimes3})_{(2,3)}.
\]
Applying it to the actual \(t=2z\), with its coefficient cubed, gives
\[
\boxed{
\mathcal RP_h-P_h
=\mathbb DQ(h,2z)-8\zeta.
}
\tag{23}
\]
This is the full source comparison at the same \(\alpha\). The eight is a unit at three and has not been suppressed before the comparison.

The anti-invariant part of the primitive is an actual cycle:
\[
P_h^-:=\frac12(P_h-\mathcal RP_h),
\qquad
\mathbb DP_h^-=0,
\qquad
\mathcal RP_h^-=-P_h^-.
\]
Combining (17) and (23) gives an exact finite comparison with the original cubic period,
\[
\boxed{
P_h^- -\zeta
=\mathbb D\left(b_z-\frac12Q(h,2z)\right).
}
\tag{24}
\]
In particular \([P_h^-]=[\zeta]\), retaining the actual source and every power of \(\alpha\). This does not prove either class vanishes.

## Cubing the averaged witness versus averaging its cube

The linear witness \(h_+=h+z\) is fixed by \(\Theta\), so \(P_{h_+}\) is fixed by both \(\mathcal R\) and \(\mathcal T\). The averaged coherent primitive
\[
P_h^+=\frac12(P_h+\mathcal RP_h)
\]
is also fixed. Their difference has an explicit integral boundary. Define the total-degree-two chain
\[
\boxed{
A(h,z)
=(\alpha zzx)_{(0,2)}
-\bigl((h+z)zz\bigr)_{(1,3)}.
}
\tag{25}
\]
Then
\[
\boxed{\mathbb DA(h,z)=P_{h_+}-P_h^+.}
\tag{26}
\]
For a direct finite expansion, the difference in bidegree \((1,2)\) is \(-\alpha zzx\). The difference in bidegree \((2,3)\) is
\[
hzz+zhz+zzh+3zzz=\mathsf N(hzz)+3zzz.
\]
Those are exactly the two components of \(\mathbb DA\), using \(g(zzx)=xzz\) and \(d(h+z)=\alpha x\). Equivalently,
\[
A(h,z)=Q(h,z)-\frac12Q(h,2z)+b_z.
\]
This construction compares two complete coherent primitives. It does not identify the diagonal higher-circle sum or its fixed \(\Xi_\alpha\) with a linear half-average; their mode and witness-orbit correction remains necessary in the original selected source.

## What an equivariant evaluator would imply

Let \(F\) be an actual observation of the relevant degree-one source, annihilating its supplied degree-two boundaries, and let \(\rho\) be the corresponding involution on its value module. If a source-to-target comparison proves
\[
F\mathcal R=\rho F
\quad\text{or}\quad
F\mathcal T=\rho F,
\]
then (15) or (18) gives only
\[
\boxed{\rho(F\zeta)=-F\zeta.}
\tag{27}
\]
If that actual target action is the identity and two acts invertibly, (27) would force \(F\zeta=0\). Neither hypothesis about the selected evaluator is supplied by the resolution map.

In particular a coefficient-conjugate target may retain a nonzero anti-invariant three-torsion value. If \(\beta^2=-3\), \(\beta\in R\), and the coefficient involution sends \(\beta\) to \(-\beta\), then
\[
\left[\frac1\beta\right]\in K/R
\quad\text{is nonzero},\qquad
3\left[\frac1\beta\right]=[-\beta]=0,
\qquad
\rho\left[\frac1\beta\right]=-left[\frac1\beta\right].
\tag{28}
\]
Thus the sign and the norm relation are compatible with such a value. Equation (28) is not an evaluation of the actual period; it shows why a semilinear reflection does not imply \(2F\zeta=0\).

The explicit outputs are the two distinct involutions (10) and (18), the calculated period signs (15)–(16), and the fixed-normalization source comparisons (23)–(26). The original physical-dual evaluation, geometric coefficient action, polar/Hasse contacts, node normalization, and vacuum seam remain to be compared in their actual source. No universal divisor is deduced here.

## Scalar and relative target orientation

Apply the same inversion lift (9) to a trivial coefficient module in internal degree \(q=0\), with no additional coefficient conjugation or orientation line. Its internal involution is the identity, \(g\) acts as one, and the lift acts in degree \(p\) by the augmentation of \(a_p(g)\). In particular,
\[
\boxed{
\widehat H^2(C_3,R)=R/3R,
\qquad \mathcal I|_{(2,0)}=-1.
}
\tag{29}
\]
Here \(R\) is torsion-free and \(\delta^{2}=0\), while \(\delta^{1}=3\). The degree-two scalar target therefore has the negative inversion character, despite its trivial underlying group module.

For the original relative value module \(M=K/R\), multiplication by three is surjective. In degree \((p,q)=(-1,0)\),
\[
\boxed{
\widehat H^{-1}(C_3,K/R)=(K/R)[3]
=\frac{(1/3)R}{R}\cong R/3R,
\qquad
\mathcal I|_{(-1,0)}=+1.
}
\tag{30}
\]
Indeed \(\delta^{-1}=3\), \(\delta^{-2}=0\), and \(a_{-1}=g\) acts as one. This target has total degree one, the same total degree as the source period \((2,3)\). Its resolution character is positive; it must not be replaced by the negative character in (29) solely because both groups are abstractly \(R/3R\).

The coefficient sequence \(0\to R\to K\to K/R\to0\) gives the explicit connecting map
\[
\boxed{
\partial:\widehat H^{-1}(C_3,K/R)
\longrightarrow\widehat H^0(C_3,R),
\qquad
\partial\left[\frac a3\right]=[a].
}
\tag{31}
\]
Lift \(a/3+R\) to \(a/3\in K\) in degree \(-1\). Since \(q=0\), the stated total differential is \(+\delta\), and its boundary is \(3(a/3)=a\) in degree zero. This determines the sign in (31). Both source and target have positive inversion character, because \(a_{-1}\) and \(a_0\) augment to \(+1\). Hence this Bockstein is equivariant without an extra minus sign.

The ordinary periodicity identification \(\widehat H^0(C_3,R)\to\widehat H^2(C_3,R)\), implemented by the identity on the repeated coefficient module, changes that character. On cochains, if \(P_2\) denotes this two-step shift, then
\[
\boxed{\mathcal I_{p+2}P_2=-P_2\mathcal I_p.}
\tag{32}
\]
Thus composing (31) with periodicity uses the negative target line of (29), with its explicit orientation twist. Additional physical orientation, internal shift, or coefficient conjugation must likewise be recorded in the target action. Neither (29) nor (30) identifies which line receives a particular component of the original selected evaluator; that remains an actual source-to-target comparison.
