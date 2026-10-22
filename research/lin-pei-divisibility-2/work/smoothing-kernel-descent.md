# Smoothing kernel descent

Status: explicit integral nodal germs realize the unit cocycles needed to compensate both Lefschetz kernels. The compensated forms are invariant, but their smoothing residues retain the exact order-three and order-four norm obstructions. The normalized Ward connection transforms by the same cocycle. This is an actual relative calculation on the specified plumbing germs; no comparison with the full global VOA sewing family or cancellation from holomorphicity is asserted. Written 2026-10-22.

## Scope and notation

The exploration entry was reread in full, starting from the clean batch \(d8172f7\). The [Lefschetz calculation](lefschetz-boundary-kernel.md) supplies actual graph–diagonal kernels

\[
K_3=\beta_3=\frac{\lambda\,d\lambda}{\lambda^2-\lambda+1},
\qquad
K_4=-\beta_4=\frac{\lambda\,d\lambda}{\lambda^2-1}.
\tag{1}
\]

Their scalar fixed-divisor residues are both one. At three, \(g_3(\lambda)=1/(1-\lambda)\), and
\(g_3^*K_3-K_3=-e_1\), where \(e_1=d\lambda/(\lambda-1)\). At two, the abstract \(C_4\)-action has \(g_4(\lambda)=-1/\lambda\), and \(g_4^*K_4-K_4=-e\), where \(e=d\lambda/\lambda\).

Let \(R\) be the characteristic-zero DVR at the prime under discussion. Write

\[
\tau=d\log q.
\tag{2}
\]

The smoothing parameter is permitted to transform by a unit \(u(\lambda)\):

\[
g^*q=u(\lambda)q,\qquad
g^*\tau=\tau+d\log u.
\tag{3}
\]

Thus \(K+\tau\) is invariant precisely when \(g^*K-K=-d\log u\). The units below satisfy the full group cocycle identity, and arise from explicit maps of \(xy=q\). These are stronger data than choosing a logarithm with the desired derivative.

The relation between changes of branch coordinates and the smoothing normal line is standard: for \(x'=F(x)\), \(y'=G(y)\), the first-order parameter changes by \(F'(0)G'(0)\). See Wolpert, [§5, Theorem 16](https://arxiv.org/html/1204.3680v1#S5). The following formulas give exact maps of formal nodal germs, so their integral assertions do not rely on an integral version of that analytic theorem.

## The Ward connection has the required transformation law

Use the normalized twisted Ward presentation from the [relative sewing construction](relative-sewing-insertion.md). Let \(A_s\) be an actual mode of energy shift \(s\), let \(v\in M_h\), and put

\[
r_s(q)=
q^{(-s)_+}A_sv\otimes\phi
-q^{s_+}v\otimes A_s^t\phi,
\qquad
\nabla=D_q+H_1,
\tag{4}
\]

where \(D_q=q\partial_q\), \(H_1=L_0\) on the first state factor, and \(a_+=\max(a,0)\).

The two terms of \(r_s\) have the same \(\nabla\)-weight \(h+s_+\). In particular, \(\nabla\) preserves the relation submodule. On the balanced quotient, the sewing trace has

\[
\operatorname{ev}_q(v\otimes\phi)
=q^h\phi(v),\qquad
\operatorname{ev}_q\nabla=D_q\operatorname{ev}_q.
\tag{5}
\]

Now change the parameter by \(q'=u(\lambda)q\). There is a semilinear map of the actual presentation,

\[
S_u\bigl(F(q')v\otimes\phi\bigr)
=F(uq)\,u^h v\otimes\phi.
\tag{6}
\]

It sends

\[
S_u(r_s(q'))=u^{h+s_+}r_s(q).
\tag{7}
\]

Hence (6) is integral whenever \(u\) is a unit, and its inverse is obtained from the inverse coordinate change. The equality of the exponents in (7) is
\((-s)_++h+s=s_++h\); no division or nondegenerate integral form enters.

Differentiating (6) in the shape direction gives the exact connection cocycle

\[
d_\lambda S_u
=S_u d_\lambda+(d\log u)\,\nabla S_u.
\tag{8}
\]

For a cyclic action with \(g^*K-K=-d\log u\), the operator

\[
\mathcal D=d_\lambda-K\nabla
\tag{9}
\]

therefore commutes with the semilinear action. After the balanced trace, it becomes \(d_\lambda-KD_q\). The dual logarithmic form annihilating this horizontal lift is

\[
\Theta=K+\tau.
\tag{10}
\]

Thus the logarithmic correction is forced by the transformation of the normalized Ward connection. This calculation supplies a genuine relative cochain for the specified unit action. It does not assert that the complete cyclic action on the original multistate sewing complex is (6).

## An exact threefold plumbing germ

Work over the open shape locus where \(\lambda\) and \(1-\lambda\) are units. Put \(z=\lambda+x\) on the first branch and begin with \(xy=q_0\). The Möbius map \(z\mapsto1/(1-z)\) induces

\[
\begin{aligned}
g^*\lambda&=\frac1{1-\lambda},\\
g^*x&=\frac{x}{(1-\lambda)(1-\lambda-x)},\\
g^*y&=\frac{1-\lambda-x}{1-\lambda}\,y,\\
g^*q_0&=(1-\lambda)^{-2}q_0.
\end{aligned}
\tag{11}
\]

The product of the second and third lines is the fourth. On the central fiber, the first branch is the actual Möbius coordinate change and the second branch has identity linear action. The formulas compose to the identity after three steps: the first branch does so, the product of the parameter units is one, and \(y=q_0/x\) gives the same conclusion for the second branch. All denominators are units in the relevant formal germ.

Make the legitimate base-unit rescaling

\[
q=\frac{q_0}{\lambda(\lambda-1)}.
\tag{12}
\]

Since
\[
\frac{g^*\bigl(1/(\lambda(\lambda-1))\bigr)}
{1/(\lambda(\lambda-1))}
=(\lambda-1)^3,
\]
equation (11) becomes

\[
\boxed{g^*q=(\lambda-1)q.}
\tag{13}
\]

The cocycle condition is explicit:

\[
(\lambda-1)\,g^*(\lambda-1)\,(g^2)^*(\lambda-1)=1.
\tag{14}
\]

Consequently

\[
\boxed{\Theta_3=\beta_3+\tau,\qquad g^*\Theta_3=\Theta_3.}
\tag{15}
\]

This repairs the failure of the primitive kernel to admit an invariant integral logarithmic lift on the shape curve alone. It does so by retaining the smoothing logarithm.

## An exact fourfold plumbing germ

The primitive two-primary correction needs

\[
\boxed{g^*q=\lambda q.}
\tag{16}
\]

This is a \(C_4\)-cocycle, with

\[
g^2q=-q,\qquad g^4q=q,
\tag{17}
\]

even though \(g^2\lambda=\lambda\).

There is an explicit integral nodal germ with this action. Again put \(z=\lambda+x\), now with \(xy=q\), and define

\[
\begin{aligned}
g^*\lambda&=-\lambda^{-1},\\
g^*x&=\frac{x}{\lambda(\lambda+x)},\\
g^*y&=\lambda^2(\lambda+x)y,\\
g^*q&=\lambda q.
\end{aligned}
\tag{18}
\]

The first branch is exactly \(z\mapsto-1/z\). The second and third lines multiply to \(\lambda xy\). Applying the formulas twice gives

\[
g^2x=x,\qquad g^2y=-y,\qquad g^2q=-q.
\tag{19}
\]

Therefore (18) has order four. Its coefficients are integral on the formal locus where \(\lambda\) is a unit, including at the merged divisor \(\lambda^2-1=0\) above two. It realizes the needed central involution on the second branch.

The standard lift that fixes the second branch to first order instead has

\[
g^*y=\frac{\lambda+x}{\lambda}y,
\qquad g^*q_0=\lambda^{-2}q_0.
\tag{20}
\]

That lift factors through order two. No rescaling \(q_0\mapsto b(\lambda)q_0\) by a shape unit can change its \(g^2\)-action from \(+1\) to \(-1\), because \(g^2\) fixes the base. Thus the central character in (18) is actual extra plumbing data. The formulas establish a formal nodal action; they do not show that the original global four-state family has this action on its smoothing normal line.

For the actual Lefschetz kernel \(K_4=-\beta_4\), equations (16) and \(g^*K_4-K_4=-e\) give

\[
\boxed{\Theta_4=-\beta_4+\tau,\qquad g^*\Theta_4=\Theta_4.}
\tag{21}
\]

Equivalently, the convention \(\beta_4-\tau\) gives the negative of (21).

## The norm of the compensated class

The invariant extension does not annihilate the norm obstruction. The full integral calculation is finite.

At three, set

\[
e_0=\frac{d\lambda}{\lambda},\quad
e_1=\frac{d\lambda}{\lambda-1},\quad
\alpha_3=\frac{d\lambda}{\lambda^2-\lambda+1},\quad
\eta_3=e_0+e_1-3\beta_3,
\]

and enlarge the preceding logarithmic module by the smoothing logarithm:

\[
\widetilde L_3
=Re_0\oplus Re_1\oplus R\alpha_3\oplus R\beta_3\oplus R\tau.
\tag{22}
\]

The additional action is \(g^*\tau=\tau+e_1\). Combining it with the established shape action gives

\[
\widetilde L_3^{C_3}
=R\alpha_3\oplus R\eta_3\oplus R\Theta_3,
\qquad
N_3\widetilde L_3
=3R\alpha_3\oplus R\eta_3\oplus3R\Theta_3.
\tag{23}
\]

For completeness, an element
\(Ae_0+Be_1+C\alpha_3+D\beta_3+E\tau\)
is invariant exactly when \(A=B\) and \(3A=E-D\), giving the displayed invariant basis. The norms of \(e_0,e_1\) vanish, while

\[
N_3\alpha_3=3\alpha_3,\qquad
N_3\beta_3=-\eta_3,\qquad
N_3\tau=3\Theta_3+\eta_3.
\tag{24}
\]

In particular, \([\Theta_3]\) has exact order three.

At two, use the preceding basis \(e,\alpha_4,\beta_4\) of \(L_4\), with \(g^*e=-e\), \(g^*\alpha_4=-\alpha_4\), and \(g^*\beta_4=\beta_4+e\). Put

\[
\eta_4=e+2\beta_4,\qquad
\widetilde L_4=Re\oplus R\alpha_4\oplus R\beta_4\oplus R\tau.
\]

Here \(g^*\tau=\tau+e\). The logarithmic module action factors through order two because \(d\log(-q)=d\log q\); the norm is still the norm for the abstract group of order four. One obtains

\[
\widetilde L_4^{C_4}
=R\eta_4\oplus R\Theta_4,
\qquad
N_4\widetilde L_4
=2R\eta_4\oplus4R\Theta_4.
\tag{25}
\]

Indeed, invariance of \(Ae+B\alpha_4+C\beta_4+D\tau\) is equivalent to \(B=0\), \(2A=C+D\). Also

\[
N_4\beta_4=2\eta_4,\qquad
N_4\tau=2\eta_4+4\Theta_4,\qquad
N_4e=N_4\alpha_4=0.
\tag{26}
\]

Thus \([\Theta_4]\) has exact order four. Equations (23) and (25) prove the sharp scalar statements

\[
\boxed{
m\Theta_3\in N_3\widetilde L_3\iff m\in3R,\qquad
m\Theta_4\in N_4\widetilde L_4\iff m\in4R.
}
\tag{27}
\]

The obstruction has moved from horizontal extension to the logarithmic smoothing class. It has not vanished.

## The smoothing residue and the critical coefficient

There is a simple actual detector of the surviving obstruction:

\[
\operatorname{Res}_{q=0}:\widetilde L_i\longrightarrow R,
\qquad
\tau\longmapsto1,\qquad
L_i\longmapsto0.
\tag{28}
\]

It is equivariant because \(g^*\tau-\tau=d\log u\) is a shape differential. Hence

\[
\operatorname{Res}_{q=0}(\Theta_i)=1,\qquad
\operatorname{Res}_{q=0}(N_i x)
=|C_i|\operatorname{Res}_{q=0}(x).
\tag{29}
\]

This directly detects the full scalar obstruction in (27). In the convention \(\beta_4-\tau\), its value is \(-1\), with the same norm criterion.

The calculation retains the genuine smoothing derivative. Let

\[
Z(q)=\sum_{h\geq0}d_hq^h,\qquad
\chi(q)=q^{-n}Z(q).
\]

The balanced trace of the normalized Ward connection is \(D_qZ\), and therefore

\[
q^{-n}D_qZ=(D_q+n)\chi,\qquad
[q^0]\bigl((D_q+n)\chi\bigr)=n d_n.
\tag{30}
\]

For an action \(q\mapsto u(\lambda)q\), the \(q\)-degree is preserved. On each degree \(k\), the coefficient has the corresponding multiplier \(u^k\). Consequently the constant-coefficient map on the shifted Laurent module is equivariant, and commutes with the cyclic norm. The degree-zero component of the compensated derivative is

\[
[q^0]\bigl((D_q+n)\chi\cdot\Theta_i\bigr)
=n d_n\,\Theta_i.
\tag{31}
\]

The construction of \(\Theta_i\) in (8)–(10) supplies its connection correction; (31) is its precise remaining critical moment. Applying the smoothing residue gives \(n d_n\). If an actual full sewing class with this degree-zero component were a norm, (28)–(31) would prove the required prime divisibility. The local coordinate correction itself does not prove that norm statement.

Since the present action preserves \(q\)-degree, other \(q\)-coefficients cannot cancel this particular Tate class. This statement concerns the exact linear-rescaling germs constructed above. It is not a claim that every integral global sewing-coordinate action can be reduced to this form; more general substitutions with higher \(q\)-terms or additional OPE cochains require their own comparison.

## Pullback to a shape section

An invariant smoothing parameter, or a parameter transforming only by a constant root of unity, has \(d\log u=0\). It therefore supplies no correction to either kernel cocycle.

The nonconstant threefold action admits an explicit equivariant shape section:

\[
b(\lambda)=\frac{\lambda^2-\lambda+1}{\lambda(\lambda-1)},
\qquad
g^*b=(\lambda-1)b.
\tag{32}
\]

Let \(t\) be an invariant auxiliary parameter and pull back by \(q=t\,b(\lambda)\). A direct logarithmic derivative gives

\[
\begin{aligned}
d\log b&=2\beta_3-\alpha_3-e_0-e_1,\\
\Theta_3\big|_{q=tb}
&=d\log t-\eta_3-\alpha_3.
\end{aligned}
\tag{33}
\]

The scalar residue at \(D_3\) of this pullback is \(3\), because \(b\) has a simple zero at each of the two generic fixed points. Thus the pullback has created the factor three in its residue; it has not retained the primitive fixed-divisor value one.

More generally, at a generic fixed point \(a\), the tangent eigenvalue of \(g_3\) equals the fiber multiplier \(a-1\), a primitive cube root of unity. If a nonzero meromorphic section satisfies \(g^*b=(\lambda-1)b\), its order \(k\) at \(a\) obeys
\((a-1)^k=a-1\), so \(k\equiv1\pmod3\). In particular, an equivariant section cannot be a unit along \(D_3\).

For the primitive fourfold lift, a nonzero equivariant shape section does not exist at all. If \(q=b(\lambda)\) obeyed (16), applying \(g\) twice would give \(b=-b\), whereas \(g^2\) fixes the shape. Characteristic zero forces \(b=0\). A pullback must therefore retain the nontrivial central action on the smoothing line, pass to additional geometric data, or alter the intended equivariance.

## Remaining comparison

The normalized smoothing derivative now has an integral connection correction whose cyclic cocycle is realized by exact nodal maps. Its fixed-divisor component is the genuine Lefschetz kernel, and its additional component is the logarithmic smoothing residue. This is more than an external product with an unexplained denominator.

The finite norm computation nevertheless retains the original arithmetic: the critical class is a norm precisely when \(3\mid n d_n\) or \(4\mid n d_n\). Holomorphicity has not supplied that norm or identified the constructed germ with the full cyclic sewing class. A successful continuation must produce the additional global or OPE relation that kills the smoothing-residue class while preserving the critical comparison (31).
