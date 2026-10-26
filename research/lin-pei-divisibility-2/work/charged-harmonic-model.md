# Charged harmonic model

Author derivation, 2026-10-27. The [entry](../ENTRY.md) was read in full. This note gives an integral semistable model at two for the harmonic four-charge curve used in the [cover stabilizer calculation](charged-cover-stabilizer.md). The node parameter is an exact \(m\)-th root of two. The extra automorphism extends to this model, with a nontrivial wild action on the two components. No integral model of conformal blocks or sewing pairing is asserted.

## Harmonic curve and coefficient ring

Let \(m>3\) be an odd prime, write \(m=2g+1\), and choose a characteristic-zero complete DVR \(S\) above \(\mathbb Z_2\) containing \(\zeta_m\) and \(\lambda\), with

\[
\lambda^m=2.
\tag{1}
\]

For example, first adjoin \(\zeta_m\) unramifiedly and then an Eisenstein root of \(X^m-2\). The latter extension is tame; \(\lambda\) is a uniformizer. Its residue field has characteristic two.

The harmonic generic curve is

\[
D_m:\qquad y^m=\frac{x(x-1)}{x-1/2}
=\frac{2x(x-1)}{2x-1}.
\tag{2}
\]

The four marked points lie over \(x=0,1,1/2,\infty\), with fluxes \((1,1,-1,-1)\). In the hyperelliptic coordinates

\[
w=2x-1-y^m,
\qquad w^2=y^{2m}+1,
\tag{3}
\]

the extra involution is \(k(y,w)=(-y,w)\). The other two involutions retained below are \(h(y,w)=(y,-w)\) and \(j(y,w)=(y^{-1},w/y^m)\).

## Two component chart

On the generic curve put

\[
\begin{aligned}
x_+&=x,& Z_+&=-y/\lambda,\\
x_-&=(2x)^{-1},& Z_-&=-(\lambda y)^{-1}.
\end{aligned}
\tag{4}
\]

Both pairs satisfy the same integral equation:

\[
\boxed{Z_\pm^m(1-2x_\pm)=x_\pm^2-x_\pm.}
\tag{5}
\]

Their transition identities are

\[
x_+x_-=\frac12,
\qquad Z_+Z_-=\lambda^{-2}.
\tag{6}
\]

Modulo \(\lambda\), each finite component chart is

\[
x_\pm^2-x_\pm=Z_\pm^m.
\tag{7}
\]

It is smooth because the derivative in \(x_\pm\) is \(-1\) in characteristic two. Its smooth projective completion has genus \(g=(m-1)/2\) and a single point at infinity, as in [the three-charge arithmetic carrier](charged-sewing-reduction.md#a-smooth-arithmetic-carrier).

The four marks remain disjoint on these components. The positive marks are \((x_+,Z_+)=(0,0),(1,0)\); the negative marks are \((x_-,Z_-)=(0,0),(1,0)\), corresponding respectively to original \(x=\infty,1/2\). The coordinate \(Z_\pm\) is a uniformizer at each marked point. Thus the stable partition is the same-sign partition \(++\mid--\).

## Exact node parameter

Near the infinities of (7), put

\[
u_\pm=Z_\pm^{-1},
\qquad
v_\pm=x_\pm Z_\pm^{-(g+1)}.
\tag{8}
\]

The transition identities (6), with \(2g+2=m+1\), give

\[
\boxed{u_+u_-=\lambda^2,\qquad v_+v_-=\lambda.}
\tag{9}
\]

The second equality has no unspecified unit. It is the exact cover smoothing parameter.

To see the integral node chart without assuming a normalization theorem, let

\[
\mathscr A=S[[v_+,v_-]]/(v_+v_--\lambda).
\tag{10}
\]

There is a unique unit \(a\equiv1\pmod{(v_+,v_-)}\) satisfying

\[
\boxed{
a-1+v_+^m a^{g+1}-v_-^m a^{-g}=0.
}
\tag{11}
\]

Existence and uniqueness follow by the formal implicit-function recursion: the derivative in \(a\) at \((v_+,v_-,a)=(0,0,1)\) is one. In particular no division by two, or by any nonunit of \(S\), occurs. Set

\[
u_+=v_+^2a,
\qquad u_-=v_-^2a^{-1},
\qquad
x_\pm=v_\pm u_\pm^{-(g+1)},
\qquad Z_\pm=u_\pm^{-1}.
\tag{12}
\]

Substitution of (11) verifies (5) in the fraction field and recovers (6), (8), and (9). For example, the plus equation becomes exactly (11) after multiplying by the common power of \(v_+\) and the unit power of \(a\).

The base node coordinates \(s_\pm=x_\pm^{-1}\) are

\[
s_+=v_+^m a^{g+1},
\qquad
s_-=v_-^m a^{-(g+1)},
\qquad s_+s_-=2.
\tag{13}
\]

Thus this is a degree-\(m\) admissible-cover node over the four-pointed rational base node, with ramification \(m\) on each branch. The deck action is balanced:

\[
\sigma(v_+)=\zeta_m^g v_+,
\qquad
\sigma(v_-)=\zeta_m^{-g}v_-,
\qquad \sigma(a)=a.
\tag{14}
\]

The two finite component charts and (10) describe the normalization of the proper four-pointed base model in the generic function field (2). Away from the node the finite charts are smooth along the special fiber by (7); at the node (10) is semistable. They therefore give a proper semistable curve with special fiber consisting of the two smooth genus-\(g\) curves (7), joined at their points at infinity. Its arithmetic genus is \(2g=m-1\), equal to the genus of (2).

## Integral automorphism action

Write

\[
H(z)=\frac{1-z}{1-2z}.
\tag{15}
\]

In the component charts the three involutions have the exact formulas

\[
\begin{array}{c|cc}
& (x_+,Z_+)&(x_-,Z_-)\\ \hline
h&(H(x_+),Z_+)&(H(x_-),Z_-)\\
k&(-x_+/(1-2x_+),-Z_+)&(1-x_-,-Z_-)\\
j&(H(x_-),Z_-)&(H(x_+),Z_+).
\end{array}
\tag{16}
\]

The denominators are units even on the whole finite component chart: equation (5) gives

\[
(1-2x_\pm)\bigl(1-2x_\pm-4Z_\pm^m\bigr)=1.
\]

The following node formulas show regularity at the remaining point. Put

\[
B=1-v_-^m a^{-(g+1)}=1-s_-,
\qquad \varepsilon=(-1)^g.
\tag{17}
\]

Then

\[
\boxed{
\begin{aligned}
h(v_+)&=-a v_+,&h(v_-)&=-a^{-1}v_-,\\
j(v_+)&=-a^{-1}v_-,&j(v_-)&=-a v_+,\\
k(v_+)&=\varepsilon B^{-1}v_+,&k(v_-)&=\varepsilon Bv_-.
\end{aligned}
}
\tag{18}
\]

All multipliers are integral units. Every product of the two images in a row is \(\lambda\). Formula (11), rewritten as

\[
aB=1-v_+^m a^{g+1},
\tag{19}
\]

gives the first row of (18); the other rows follow from (16) and (12). In particular the automorphisms preserve the exact smoothing parameter and introduce no extra node conductor.

On the special fiber, let \(\iota\) denote the wild hyperelliptic involution

\[
\iota(x,Z)=(1-x,Z)
\tag{20}
\]

of (7). The reductions of (16) are:

* \(h\) acts as \(\iota\) on both components.
* \(k\) acts as the identity on the positive component and as \(\iota\) on the negative component.
* \(j\) exchanges the two components and applies \(\iota\) during each exchange.

The exact generic relation is

\[
jk=hkj,
\qquad (jk)^2=h.
\tag{21}
\]

It remains nontrivial on the special fiber: the order-four element exchanges the components, and its square is the nontrivial wild involution on each component. Thus reduction at two does not turn the order-four symmetry into an ordinary order-two component exchange.

At the node of either special component, the integral coordinate \(v\) satisfies

\[
\iota(v)=-v+O(v^{m+1}).
\tag{22}
\]

This follows directly from (11) with the other branch variable zero. For the critical seed grade \(n<m\), the positive coordinate operators in the remainder have indices at least \(m\), hence kill \(V_n\). The induced operation on that finite grade is therefore exactly the linear sign \((-1)^n\), with no need to linearize the wild involution by dividing by two. Its full coordinate action on higher grades is retained by (18).

## Sewing scope

The geometric degeneration is an actual same-sign channel. Its two components have branch patterns \((1,1,-2)\) and \((-1,-1,2)\). With critical external seed grades \(n,n\), the [deck selection rule](charged-cover-stabilizer.md#general-cyclic-selection-rule) allows only internal grades

\[
s\equiv n\pmod m.
\tag{23}
\]

The first possible seed grade is \(s=n\). Consequently the node does not expose a vacuum intermediate state. The formal seed sewing weights, before any universal anomaly/frame normalization, are

\[
\lambda^{n+km}=\lambda^n2^k,
\qquad k\ge0.
\tag{24}
\]

Equations (9), (18), and (24) keep the arithmetic parameter and the automorphism action explicit. They do not imply convergence or integrality of the conformal-block sewing series, the inverse pairing, or its selected trace. A use of the harmonic relation in an arithmetic proof still needs control of those actual marked channel coefficients. The supplied integral node geometry removes a coordinate ambiguity; it does not remove that multiplication datum.

## Hodge lattice and marked slope

The integral Hodge lattice can also be exhibited. Put

\[
W_\pm=2x_\pm-1+2Z_\pm^m,
\qquad
\eta_i^\pm=\frac{Z_\pm^{i-1}dZ_\pm}{W_\pm},
\qquad 1\le i\le g.
\tag{25}
\]

On the finite charts these are the usual dualizing differentials \(Z^{i-1}dZ/(\partial F/\partial x)\) for the equation (5). The denominator specializes to \(-1\) on the special fiber. Their extension over the node can be checked without dividing by two. Define

\[
\begin{aligned}
P&=v_+^m a^{g+1},&
Q&=v_-^m a^{-g},\\
D&=1+(g+1)v_+^m a^g+g v_-^m a^{-g-1},&
\theta&=\frac{dv_+}{v_+}=-\frac{dv_-}{v_-}.
\end{aligned}
\tag{26}
\]

Here \(D\) is a unit, and \(\theta\) generates the relative dualizing module at (10). Differentiating (11) relative to \(S\) gives

\[
da=-\frac{m(P+Q)}D\theta,
\qquad
\frac{du_+}{u_+}=\frac{a+1}{aD}\theta,
\qquad
\frac{du_-}{u_-}=-\frac{a+1}{aD}\theta.
\tag{27}
\]

Use \(P-Q=1-a\), \(PQ=2a\), and

\[
W_+=\frac{a+1}{P},\qquad W_-=\frac{a+1}{Q}.
\tag{28}
\]

The apparent factor \(a+1\), which is not a unit at two, cancels identically. The resulting exact formulas are

\[
\boxed{
\begin{aligned}
\eta_i^+&=-v_+^{m-2i}a^{g-i}D^{-1}\theta,\\
\eta_i^-&=v_-^{m-2i}a^{i-g-1}D^{-1}\theta.
\end{aligned}
}
\tag{29}
\]

Since \(m-2i\ge1\), these are regular relative dualizing sections. The plus forms reduce to the holomorphic differential basis on the positive component and zero on the negative component; the minus forms have the reverse behavior. In the ordinary differential coordinate on their nonzero component, their node vanishing orders are \(m-2i-1\ge0\).

The node is separating, so global dualizing sections of the special fiber are exactly the direct sum of the holomorphic differentials on its two components: a possible residue at the sole node branch on either complete component is zero. Hence the \(2g\) reductions in (29) form a basis. Relative duality and base change for this proper nodal family, together with Nakayama, show that

\[
\{\eta_1^+,\ldots,\eta_g^+,\eta_1^-,\ldots,\eta_g^-\}
\tag{30}
\]

is an \(S\)-basis of \(H^0(\mathscr D_m,\omega_{\mathscr D_m/S})\). The needed relative-dualizing base-change statement is recorded in [Stacks, §109.19](https://stacks.math.columbia.edu/tag/0E6N); the regularity and the special-fiber basis here are the explicit calculation above.

For comparison with the hyperelliptic generic frame, let

\[
\omega_j=\frac{y^{j-1}dy}{w},\qquad 1\le j\le m-1.
\tag{31}
\]

The coordinate identities give

\[
\boxed{
\eta_i^+=(-1)^i\lambda^{-i}\omega_i,
\qquad
\eta_i^-=(-1)^i\lambda^{-i}\omega_{m-i}.
}
\tag{32}
\]

Indeed \(W_+=w\), whereas \(W_-=-w/y^m\). If \(\Omega_{\rm old}=\omega_1\wedge\cdots\wedge\omega_{m-1}\) and \(\Omega_{\rm st}\) is the wedge in the order (30), then

\[
\boxed{
\Omega_{\rm old}
=(-1)^{g(g-1)/2}\lambda^{g(g+1)}\Omega_{\rm st}.
}
\tag{33}
\]

At each of the two positive marks the original eigenparameter is \(y\), and at each negative mark it is \(1/y\). The exact comparison with the integral parameters in (4) is

\[
y=-\lambda Z_+,
\qquad
y^{-1}=-\lambda Z_-.
\tag{34}
\]

Thus every one of the four marked slopes has valuation one in \(S\). For a covacua evaluation on four seed inputs of grade \(n\), write its scalar coefficients in these respective state and Hodge frames as \(F_{\rm old}\) and \(F_{\rm st}\). The state fiber has the inverse weight character, while the target is \(\lambda_{\rm Hodge}^{12n}\). Equations (33)–(34) therefore give the exact frame change

\[
\boxed{
F_{\rm st}
=\lambda^{12n g(g+1)+4n}F_{\rm old}
=\lambda^n2^{3nm}F_{\rm old}.
}
\tag{35}
\]

This is an identity of coefficients in the specified geometric frames. It asserts no integrality of \(F_{\rm st}\), and it does not identify \(F_{\rm old}\) with a different sewing or rational-block normalization without its additional frame comparison. The coordinate and Hodge conductors are now explicit; the VOA multiplication and pairing conductors remain separate.

The automorphism matrices on this integral Hodge basis are also explicit:

\[
\begin{aligned}
h(\eta_i^\pm)&=-\eta_i^\pm,\\
k(\eta_i^+)&=(-1)^i\eta_i^+,&
k(\eta_i^-)&=-(-1)^i\eta_i^-,\\
j(\eta_i^+)&=-\eta_i^-,&
j(\eta_i^-)&=-\eta_i^+.
\end{aligned}
\tag{36}
\]

Consequently the order-four element has integral two-dimensional blocks squaring to \(-I\), each of determinant one. This description uses no division by two to diagonalize the action. In residue characteristic two its square acts trivially on differentials even though the square remains the nontrivial wild automorphism of the special curve in (20).
