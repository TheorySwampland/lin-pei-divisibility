# The marked determinant and its conformal sewing contact

Research date: 2026-10-28. A genuine conformal refinement embeds a cyclic group of order twelve in the arithmetic discriminant. The actual marked determinant restricted to this subgroup is the determinant of the original coordinate rotation \(e^{2\pi iL_0/12}\) on the critical grade. On the weaker integral genus-two branch, that same character is the marked Gaussian phase. This gives a source comparison with an actual coordinate action, rather than an identification of the discriminant with the VOA module category.

The insertion also has a finite Clifford realization on the filled-vacuum line of the actual critical vector space. Radial-to-cylinder transport makes its determinant trace-free, but leaves exactly the original vacuum-energy contact. The accompanying [Pfaffian calculation](marked-determinant-pfaffian.md) identifies a nonzero chain-map defect at the physical Gram differential; an ordinary square root of the determinant character is already available before the remaining quadratic phase vanishes. No equivariant holomorphic vacuum comparison removing that contact is constructed. The universal proposition remains unresolved, and the new deductions await independent review.

The unit [ENTRY.md](../ENTRY.md) was reread in full. The source is the character-preserving arithmetic representative and its [full coordinate-stable conformal seed](integral-coordinate-action.md). No unitarity or perfect physical pairing is assumed.

## A physical cyclic subgroup inside the marked discriminant

Let \(S\subset V_K\) be the global source over \(\mathcal O=\mathcal O_K\), with normalized invariant form \(B\). Write

\[
P=(V_K)_n,\qquad D=\dim_KP,\qquad
\tau=\frac D{12}\omega,\qquad
B(\tau,x)=\operatorname{Tr}_P o(x).
\tag{1}
\]

Apply the genuine conformal refinement

\[
S'=(S\cap\operatorname{Vir}(\omega)_K)+12S,
\qquad M=S'_2=\mathcal O\omega+12S_2.
\tag{2}
\]

The proof of the existing even refinement works with twelve: modes, divided Möbius operators and the full formal-coordinate action preserve (2), and its grades remain full finite projective lattices. The conformal line remains saturated. Its grade-two form is even because

\[
B(r\omega+12s,r\omega+12s)
=12nr^2+24rB(\omega,s)+144B(s,s)\in2\mathcal O.
\]

There are now two actual dual states,

\[
\xi=\frac{\omega}{12}\in M^\#,
\qquad \tau=D\xi\in M^\#.
\tag{3}
\]

Indeed \(B(\xi,r\omega+12s)=rn+B(\omega,s)\in\mathcal O\). Saturation gives the exact additive order

\[
\operatorname{ord}(\xi+M)=12.
\tag{4}
\]

The arithmetic branch realizes these [two bounded marks in the actual Serre residue complex](integral-elliptic-duality.md#two-actual-bounded-marks). The second mark is a specified conformal state, not an arbitrary vector added to a quadratic form.

Choose a trace-one codifferent coefficient \(\alpha\), and form the full ordinary trace discriminant as in [the global construction](global-quadratic-reciprocity.md#trace-transfer-without-loss-of-the-mark):

\[
f_\alpha(x,y)=\operatorname{Tr}_{K/\mathbb Q}(\alpha B(x,y)),
\qquad F=L^\vee/L,\qquad L=M\text{ as a }\mathbb Z\text{-lattice}.
\tag{5}
\]

Let \(u=[\xi]\) and \(t=[\tau]\). Then

\[
t=Du,\qquad Q(u)=\frac n{24},\qquad
b(t,u)=\frac{nD}{12}\pmod{\mathbb Z}.
\tag{6}
\]

The [actual determinant insertion](marked-gauss-source.md#the-insertion-is-an-actual-critical-determinant) is

\[
\chi_t([x])
=\det\exp\left(2\pi i\,o(\alpha x)
\big|_{\operatorname{Res}_{K/\mathbb Q}P}\right)
=e(b(t,[x])).
\tag{7}
\]

Adjoin \(\zeta_{12}\) to the coefficient ring if necessary. The full integral coordinate action supplies the genuine finite-order operator

\[
g=U(\zeta_{12}z)=\zeta_{12}^{L_0},\qquad g^{12}=1.
\tag{8}
\]

It preserves each critical lattice and acts on \(P\) by \(\zeta_{12}^n I\). Thus the following is an equality of actual characters of \(\mathbb Z/12\):

\[
\boxed{
\phi:\mathbb Z/12\hookrightarrow F,\quad\phi(k)=ku,
\qquad
\chi_t\circ\phi(k)
=e\left(\frac{k nD}{12}\right)
=\det(g^k|_P).
}
\tag{9}
\]

The weighted restricted-scalar operator in (7) need not equal the operator (8). Equation (9) compares their determinants using \(\operatorname{Tr}\alpha=1\); it does not replace a codifferent-weighted matrix by an integral one.

Consequently the physical cyclic restriction has exactly the required strength:

\[
\chi_t|_{\langle u\rangle}=1
\quad\Longleftrightarrow\quad12\mid nD.
\tag{10}
\]

By contrast, triviality on the entire nonsingular discriminant would imply \(t=0\), hence \(12\mid D\). That stronger assertion already fails for the inherited eligible \(n=3,D=200\) example. A valid vacuum comparison should therefore retain (9), or another specified \(n\)-dependent evaluation, rather than trivialize the unpowered character on all of \(F\). Equivalently, the diagonal power \(\chi_t^n=\chi_{nt}\) has the target strength; an external tensor product over \(F^n\) still has the original order.

The order-four and order-three restrictions of (9) are

\[
\chi_t(3u)=i^{nD},\qquad
\chi_t(4u)=\zeta_3^{nD}.
\tag{11}
\]

These are the stabilizer characters of the actual energy-marked elliptic determinant in [the finite elliptic index construction](elliptic-automorphism-index.md#elliptic-fixed-point-calculation). The present map identifies their insertion directly inside the marked arithmetic source.

## The quadratic phase on the weaker branch

The marked Gaussian ratio on \(n\) orthogonal copies is

\[
\Gamma_n(V)=e\left(-\frac{n^2D^2}{24}\right).
\tag{12}
\]

Assume only for the following phase equality that

\[
\mathcal T_2=\frac{nD^2}{12}\in\mathbb Z.
\tag{13}
\]

The established valuation argument gives \(6\mid nD\). Put \(nD=6k\). Then

\[
\frac{(nD)^2}{24}+\frac{nD}{12}
=\frac{3k^2+k}{2}\in\mathbb Z,
\]

and therefore

\[
\boxed{\Gamma_n(V)=\chi_t(u)=\det(g|_P).}
\tag{14}
\]

In the residual dyadic branch, \(n\) is odd and \(D\) is even. Its order-four version is

\[
\det U(iz)|_P=i^{nD}=(-1)^{D/2}.
\tag{15}
\]

This is the same coefficient of the half-class retained by [the actual four-fold sphere transgression](dyadic-sphere-transgression.md). Equation (14) retains its premise (13); equation (9) and the target test (10) do not need that premise.

The quarter rotation is an anti-isometry on the critical physical form when \(n\) is odd:

\[
B(i^n v,i^n w)=-B(v,w).
\tag{16}
\]

Thus (15) is not forced to be one by orthogonal orientation. This is the finite-order counterpart of the infinitesimal adjoint-sign obstruction below.

## A finite Clifford realization retaining the insertion

The actual critical projective module \(P_R=S'_n\) gives a finite Clifford module

\[
\mathcal F(P_R)=\bigwedge_R^{\bullet}P_R.
\tag{17}
\]

Creation by \(v\in P_R\) and contraction by \(\varphi\in P_R^*\) satisfy

\[
\varepsilon(v)\iota(\varphi)+\iota(\varphi)\varepsilon(v)
=\varphi(v)I.
\tag{18}
\]

For an actual critical endomorphism \(A\), define its exterior action

\[
\widehat A=\sum_j\varepsilon(Ae_j)\iota(e^j).
\tag{19}
\]

The expression is independent of dual frames, so it is defined for projective modules. The elementary anticommutation relation (18) gives

\[
[\widehat A,\widehat B]=\widehat{[A,B]},
\qquad
\widehat A|_{\wedge^0P}=0,
\qquad
\widehat A|_{\det P}=\operatorname{Tr}(A)I.
\tag{20}
\]

After restriction of scalars, (7) is the action on the filled-vacuum line \(\det_{\mathbb Q}(\operatorname{Res}_{K/\mathbb Q}P)\); its empty-vacuum line has trivial action. For the physical cyclic subgroup, the original \(\mathcal O\)-linear construction (17) suffices: the honest operator \(g\) acts functorially on it, and its original filled-vacuum line \(\det_K P\) has the same character (9). Thus these two determinant presentations are compared at their stated scalar level, rather than by identifying their underlying vector spaces.

This constructs the determinant insertion inside an actual algebraic Clifford module built from the critical state lattice. It does not identify that module, or its filled vacuum, with the holomorphic VOA vacuum. The critical grade is not a module under all vertex modes. An equivariant identification of its filled line with the holomorphic vacuum line must still be constructed; on the subgroup (9), that identification would have exactly the target consequence.

The actual particle-hole identification is

\[
\bigwedge^rP\simeq\bigwedge^{D-r}P^*\otimes\det P.
\tag{20a}
\]

It exchanges empty and filled degrees while retaining the determinant twist. Over the characteristic-zero fiber, centering the infinitesimal action by \(\widehat A-\frac12\operatorname{Tr}(A)I\) gives opposite half-trace weights on those two lines. This explains why a Pfaffian or spin description naturally introduces a half-determinant, but it does not show that its marked quadratic phase is trivial. The [source refinement theorem](marked-determinant-pfaffian.md#a-descended-half-determinant-already-exists-on-the-unresolved-branch) already constructs a descended half-determinant whenever \(nD\) is even, including every unresolved case under (13).

## Radial-to-cylinder transport retains the vacuum contact

There is an exact local coordinate comparison for the insertion. Work in the characteristic-zero generic fiber, and use

\[
f(z)=e^z-1.
\]

The accepted coordinate action has logarithmic coefficients \(b_1=1/2\) and \(b_2=-1/12\) through weight two. Since \(L_1V_1=0\), \(L_1^2V_2=0\), and \(L_2x=B(\omega,x)\mathbf1\), it gives

\[
\boxed{
U(f)x=x+\frac12L_1x-\frac{B(\omega,x)}{12}\mathbf1
\qquad(x\in V_2).
}
\tag{21}
\]

For \(x=\omega\), this is the original stress shift \(\omega\mapsto\omega-n\mathbf1\). The same normalization is used in [Addabbo–Keller, arXiv:2411.08008v2, equation (5.2.1)](https://arxiv.org/html/2411.08008v2).

Weight-one zero modes are skew-adjoint for the invariant form and therefore have trace zero. Equations (1) and (21) imply

\[
\operatorname{Tr}_{P}o(U(f)x)
=\operatorname{Tr}_{P}o(x)-\frac{D B(\omega,x)}{12}=0.
\tag{22}
\]

It follows that the normalized determinant is one, with exact transition factor

\[
\boxed{
\det\exp\bigl(2\pi i\,o(\alpha U(f)x)\bigr)=1,
\qquad
\det\exp\bigl(2\pi i\,o(\alpha x)\bigr)=\chi_t([x]).
}
\tag{23}
\]

The determinants in (23) are on \(\operatorname{Res}_{K/\mathbb Q}P\). The first equality does not trivialize the second: their difference is the central vacuum-energy contact in (21). In the physical conformal direction,

\[
U(f)\xi=\frac{\omega-n\mathbf1}{12},\qquad
o(U(f)\xi)|_P=0,
\]

while the omitted vacuum factor is precisely \(e(nD/12)\). For the complete relative sphere chain \(dh_n=c_n-Dc_0\), cylinder energy transfers the same mark to the retained reference vacuum, as shown in [the elliptic source comparison](elliptic-automorphism-index.md#cylinder-energy-keeps-a-vacuum-contribution). The arithmetic [formal-logarithm contact](integral-elliptic-duality.md#formal-logarithm-contact) places that contribution in the actual residue complex.

The exponential coordinate has nonintegral coefficients at two and three. Full stability under integral formal coordinates does not assert that (21) preserves the arithmetic lattice. Nor is (21) conjugation of a fixed endomorphism inside the finite critical grade: it is the actual state-coordinate transformation, including its lower-weight terms. These distinctions prevent the transition factor from being discarded as an integral change of basis.

## The determinant quadratic form and the physical quadratic form

There is a second exact source comparison that a fermionic determinant argument must retain. Put

\[
\rho(a)=o(a)|_P,
\qquad
T_n(a,b)=\operatorname{Tr}_{P}\bigl(\rho(a)\rho(b)\bigr).
\tag{24}
\]

The determinant's mixed second variation is

\[
[st]\log\det\bigl(I+s\rho(a)+t\rho(b)\bigr)=-T_n(a,b).
\tag{25}
\]

Thus its natural quadratic trace form is \(T_n\), whereas the marked arithmetic Gaussian uses the original invariant form \(B\). The complete OPE adjoint from [the marked relation](marked-holomorphic-relation.md) supplies the actual comparison

\[
K_n=\Phi_n\rho,\qquad B(K_na,b)=T_n(a,b),
\qquad K_n\omega=n\tau.
\tag{26}
\]

No replacement by an arbitrarily chosen perfect trace pairing is being made. For example, the trace functional has the following representatives in the two forms:

\[
B(\tau,a)=\operatorname{Tr}\rho(a),
\qquad
T_n(\omega/n,a)=\operatorname{Tr}\rho(a).
\tag{27}
\]

Their respective half-norms are \(nD^2/24\) and \(D/2\). The latter is already integral on the residual even-\(D\) branch. If \(T_n\) is degenerate, (27) is still an equality of functionals and descends through its radical; no nonsingular trace-form discriminant is assumed.

A determinant or Clifford calculation based on \(T_n\) therefore needs the actual comparison \(K_n\) to recover the requested physical quadratic refinement. On the conformal column this comparison is multiplication by \(nD/12\). Proving that this one column is integral would prove the target, but its integrality is not supplied by the integral matrices \(\rho(a)\) alone. Codifferent-weighted operators also need not preserve an integral matrix lattice, so an ordinary integral Newton or Wu identity cannot silently be transferred through (5).

## The Pfaffian and elliptic boundary

The companion [Pfaffian source theorem](marked-determinant-pfaffian.md#the-exact-obstruction-at-the-gram-differential) gives a direct test on the actual Gram complex

\[
C_b=[P_R\xrightarrow{b}P_R^*].
\]

For a quasiprimary weight-two operator \(A\), physical adjointness says \(A^{\mathsf T}b=bA\). The physical action \((A,A^{\mathsf T})\) is a chain action with zero supertrace. The duality-sign action \((A,-A^{\mathsf T})\), which would retain the determinant as a Pfaffian half-supertrace, instead has the exact defect

\[
[d,(A,-A^{\mathsf T})]=2bA.
\tag{28}
\]

For \(A=nI\), this is nonzero already over the generic field. The ordinary Pfaffian theorem for canonical-bundle-valued quadratic bundles, [Laszlo–Sorger, §7](https://www.math.sciences.univ-nantes.fr/~sorger/assets/pdf/g-bundles_published.pdf), requires a compatible shifted duality and duality-preserving chain maps. The VOA invariant form does not provide those conditions for this action.

Similarly, tensoring a coefficient complex with \(R\Gamma(E,\mathcal O_E)\) cancels the determinant of an action that is identical in both geometric cohomological degrees. A Pfaffian of a connected exponential family normalized at the identity cannot recover a sign from that cancellation: its square is one throughout the family. The physical Gram cone still retains its discriminant torsion in both degrees. Selecting one Hodge summand to recover the marked insertion requires a new equivariant duality comparison; it is not ordinary Serre duality alone.

The remaining construction is now specific. It must connect the actual cyclic determinant line in (9), or the corresponding marked quadratic evaluator on the original sphere homotopy, with holomorphic vacuum sewing while preserving the contact (21), the physical comparison (26), and the required duality sign. The available coordinate action, finite Clifford realization and Pfaffian presentation supply these objects and their normalization, but do not construct that equivariant comparison. No unmarked metabolicity argument is used to infer its existence.
