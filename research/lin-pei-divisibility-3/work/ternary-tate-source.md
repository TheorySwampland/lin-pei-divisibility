# Ternary Tate image of the complete trace source

Research date: 2026-10-28. The complete mixed primal-dual trace source has a finite, canonical \(C_3\)-Tate image whose marked class vanishes **exactly** when \(3\mid n\dim V_n\). This construction uses the actual descendant-corrected OPE map and needs no perfect integral invariant form. It also gives an explicit scalar residue comparison with the normalized electric \(C_3\) Jacobi moment.

The construction is a source reformulation, not a proof of vanishing. On the forbidden branch the marked class has exact annihilator \(3R\), and a canonical pairing detects it. Thus ordinary tensor Frobenius, ordinary Tate norms, and removal of the inherited conformal vector do not themselves supply the missing relation. The [companion source investigation](ternary-tate-moonshine.md) finds that the stronger modular-moonshine contractions use additional Monster-specific integral structure. The universal ternary assertion remains unresolved. These are author derivations without an independent-review claim.

## Arithmetic model

Use the [same-character arithmetic specialization](arithmetic-finite-presentation.md#statement) and [global conformal seed](conformal-dvr-seed.md#global-model-over-a-number-field). They allow every original target character to be represented by an eligible number-field VOA with a graded, mode-closed, divided-Möbius-stable integral model. Localize at a prime over three. Write \(R\) for the resulting characteristic-zero DVR, \(K\) for its fraction field, and

\[
A=R/3R,\qquad F:A\longrightarrow A,\quad a\longmapsto a^3.
\tag{1}
\]

The ring \(A\) may be nonreduced. No inverse or flatness of Frobenius is assumed. Let \(S\) be the local seed, with normalized integral invariant form \(B\), and set

\[
P=S_n,\qquad M=S_2,\qquad Q=S_2^\#,
\qquad D=\operatorname{rank}_R P.
\tag{2}
\]

The generic form is nondegenerate, so all three modules are finite free and \(M\subseteq Q\) has finite-length cokernel. The dual \(S^\#\) is an \(S\)-module; it is not assumed to be a vertex algebra.

Retain the literal complete map from [the discriminant trace construction](discriminant-trace.md#scope-and-source):

\[
\begin{aligned}
\Phi_n(u,v)
&=(-1)^n\sum_{j,k\geq0}(-1)^j
\bigl(L_1^{[k]}u\bigr)_{2n-j-k-3}L_1^{[j]}v,\\
\Phi_n:P\otimes_RP^\#&\longrightarrow Q,
\qquad \Phi_n(P\otimes_RP)\subseteq M.
\end{aligned}
\tag{3}
\]

Every sum is finite. For the canonical mixed coevaluation

\[
\mathsf c_n=\sum_i e_i\otimes e^i\in P\otimes_RP^\#,
\]

the accepted complete trace identity is

\[
\Phi_n(\mathsf c_n)=\tau,
\qquad
\tau=\frac D{12}\omega\in Q,
\qquad
B(\tau,\omega)=nD.
\tag{4}
\]

No dual input in (3) is replaced by a primal input.

## Finite Tate carrier

For a finite free \(R\)-module \(L\), let \(C_3=\langle g\rangle\) rotate \(L^{\otimes3}\), and let \(N=1+g+g^2\). A basis tensor has orbit length one or three. The fixed basis tensors are precisely the cubes \(e_i^{\otimes3}\). Thus

\[
\widehat H^1(C_3,L^{\otimes3})=0,
\qquad
\widehat H^0(C_3,L^{\otimes3})
\simeq F_A^*(L/3L),
\tag{5}
\]

where \(F_A^*X=A\otimes_{A,F}X\). The canonical semilinear diagonal is

\[
\Gamma_L(x)=[x^{\otimes3}].
\tag{6}
\]

Additivity follows because all mixed terms in \((x+y)^{\otimes3}\) are norms. Scalar multiplication is cubed. This is valid over \(R/3R\), including its nilpotent layers. The general Tate vertex-algebra framework is recalled in [Urano, *A Composite Order Generalization of Modular Moonshine*, §3](https://sigma-journal.com/2021/110/sigma21-110.pdf); the explicit permutation proof and full product formula are in the [companion note](ternary-tate-moonshine.md).

Define the finite carrier

\[
\boxed{
\mathcal C_n=
\operatorname{coker}\!\left(
\widehat H^0(C_3,M^{\otimes3})
\longrightarrow
\widehat H^0(C_3,Q^{\otimes3})
\right).
}
\tag{7}
\]

The Tate long exact sequence and (5) give a second canonical description:

\[
\mathcal C_n\simeq
\widehat H^0\!\left(C_3,Q^{\otimes3}/M^{\otimes3}\right).
\tag{8}
\]

Right exactness of Frobenius base change, rather than flatness, gives

\[
\mathcal C_n\simeq
F_A^*\bigl((Q/M)/3(Q/M)\bigr).
\tag{9}
\]

For example, if \(Q=\bigoplus_iRq_i\) and \(M=\bigoplus_iR\pi^{a_i}q_i\) are Smith coordinates, then

\[
\mathcal C_n\simeq
\bigoplus_iR/(3,\pi^{3a_i})\,[q_i^{\otimes3}].
\tag{10}
\]

The construction retains the actual discriminant but caps the carrier at the rational prime (3). It does not discard ramification by replacing \(R/3R\) with \(R/\pi R\).

Define the marked class

\[
\boxed{\Theta_n=n[\tau^{\otimes3}]\in\mathcal C_n.}
\tag{11}
\]

Because an integer obeys \(n^3\equiv n\pmod3\), (11) is also the Frobenius image of the original marked class \(n[\tau]\in Q/M\).

## Actual six-input source

Put \(E=P\otimes_RP^\#\) and \(E_0=P\otimes_RP\). The map (3) yields an equivariant map

\[
\Phi_n^{\otimes3}:E^{\otimes3}\longrightarrow Q^{\otimes3},
\qquad
\Phi_n^{\otimes3}(E_0^{\otimes3})\subseteq M^{\otimes3}.
\tag{12}
\]

Consequently it induces an actual map of the relative Tate complexes for

\[
E^{\otimes3}/E_0^{\otimes3}
\longrightarrow Q^{\otimes3}/M^{\otimes3}.
\tag{13}
\]

The canonical input is \(\mathsf c_n^{\otimes3}\), and its image is exactly \(\tau^{\otimes3}\). This is a finite six-input source with three original mixed coevaluations and every descendant in (3).

The factor \(n\) has an integral grading realization. On \(E^{\otimes3}\), let \(H_P\) sum \(L_0\) on the three primal \(P\)-slots, leaving the three dual slots unchanged. Then

\[
\binom{H_P}{3}\mathsf c_n^{\otimes3}
=\binom{3n}{3}\mathsf c_n^{\otimes3},
\qquad
\binom{3n}{3}\equiv n\pmod3.
\tag{14}
\]

The operator is integral and commutes with the cyclic action. Combining (12)–(14) realizes (11) before taking a scalar trace. No ordinary total Euler operator is divided by three.

## Exact detection of the ternary condition

There is a canonical functional on (7) which works without a case split. Equation (4) implies

\[
D\,B(\omega,M)
=12B(\tau,M)\subseteq3R.
\tag{15}
\]

Pairing \(Q^{\otimes3}\) with \((D\omega)^{\otimes3}\in M^{\otimes3}\) therefore gives

\[
\ell_n:\mathcal C_n\longrightarrow R/3R,
\qquad
\ell_n([x])=B^{\otimes3}\!\left(x,(D\omega)^{\otimes3}\right)\pmod{3R}.
\tag{16}
\]

To check descent, an integral norm pairs to three times an integral scalar. A tensor in \(M^{\otimes3}\) pairs into \(27R\) by (15). Thus both relation modules in (7) are killed. The definition uses only the mixed evaluation \(Q\otimes_RM\to R\).

On the marked class,

\[
\ell_n(\Theta_n)
=nD^3 B(\tau,\omega)^3
=n^4D^6
\equiv n^2D^2\pmod3.
\tag{17}
\]

If \(3\nmid nD\), the right side is a unit, indeed the image of \(1\in\mathbb Z/3\). Since \(3\mathcal C_n=0\), this proves

\[
\operatorname{Ann}_R(\Theta_n)=3R
\qquad(3\nmid nD).
\tag{18}
\]

On this branch, \(\Theta_n\) and \(\ell_n\) split a copy of \(R/3R\) off the carrier. Conversely, if \(3\mid n\), (11) is zero because the carrier is killed by three. If \(3\mid D\), then \(\tau=(D/12)\omega\in M\), since four is a unit in \(R\), so its class in (7) is zero. Hence

\[
\boxed{\Theta_n=0\quad\Longleftrightarrow\quad3\mid nD.}
\tag{19}
\]

Equivalently, the sought holomorphic relation has the finite norm form

\[
n\tau^{\otimes3}=Nz+m,
\qquad z\in Q^{\otimes3},\quad m\in(M^{\otimes3})^{C_3}.
\tag{20}
\]

Equation (19) proves the exact strength of this norm statement. It does not construct \(z,m\) from holomorphicity. When the target fails, (16) is a direct obstruction to constructing them using only universally valid tensor identities.

## Comparison with the electric Jacobi residue

The [order-three Jacobi construction](jacobi-extraction.md#the-collision-and-its-normalization) has electric collision

\[
\Phi_{\mathrm e}(\tau,0)=C_n a Z_V(\tau)^3,
\qquad a=P_V(0),\qquad Z_V=P_V(j).
\tag{21}
\]

Its second charged constant-term moment, divided by the same cubic normalization \(C_n\), has the exact value derived in that branch:

\[
\mathcal J_n=\frac{2n}{3}a B_3,
\qquad B_3=\operatorname{CT}(E_2Z_V^3)\in\mathbb Z.
\tag{22}
\]

Here \(C_n\) is retained; it is not declared to be a three-adic unit. We compare the rational number (22), not an unproved integral normalization of the intertwiner lattice.

The accepted character congruence is \(a\equiv D\pmod3\). Also \(E_2\equiv1\pmod3\), and Frobenius on Laurent series gives \(B_3\equiv D^3\equiv D\pmod3\). Therefore

\[
\mathcal J_n\equiv\frac{2nD^2}{3}\pmod{\mathbb Z}.
\tag{23}
\]

Define the secondary evaluation

\[
\epsilon_n:\mathcal C_n\longrightarrow\frac{\tfrac13R}{R},
\qquad
\epsilon_n([x])
=\frac{2n}{3}B^{\otimes3}\!\left(x,(D\omega)^{\otimes3}\right)\pmod R.
\tag{24}
\]

The same calculation as for (16) proves that (24) is well defined. Its marked value is

\[
\epsilon_n(\Theta_n)
=\frac{2n^5D^6}{3}\pmod R.
\tag{25}
\]

Since \(n^5D^6\equiv nD^2\pmod3\) for integers \(n,D\), (23)–(25) give the exact residue identity

\[
\boxed{[\mathcal J_n]=\epsilon_n(\Theta_n)\quad\text{in }K/R.}
\tag{26}
\]

Thus the selected Jacobi residue has an explicit finite evaluator on the complete mixed-coevaluation Tate source. This is a scalar-residue comparison. It does not identify the full three-twist intertwiner chain with (13), prove three-integrality of the selected polar slice, or control \(C_n\). Those remain additional tasks. In particular, replacing the three original dual coevaluations by perfect ones would change the comparison being sought.

## What the ordinary conformal norm omits

For the actual tensor vertex algebra \(S^{\otimes3}\), the inherited conformal vector is

\[
\Omega=\omega\otimes\mathbf1\otimes\mathbf1
+\mathbf1\otimes\omega\otimes\mathbf1
+\mathbf1\otimes\mathbf1\otimes\omega
=N(\omega\otimes\mathbf1\otimes\mathbf1).
\tag{27}
\]

It is zero in degree-zero Tate cohomology. Nevertheless, the full OPE Frobenius formula is

\[
\Gamma(a)_{3m+2}\Gamma(b)=\Gamma(a_mb).
\tag{28}
\]

After dividing the state grading by three and replacing \(z^3\) by the field variable, \(Gamma(\omega)\) is a conformal vector of weight two. Its zero mode on the compressed grade \(n\) is \(nI\), so its trace is \(nD\bmod3\). The ordinary vector (27) has original weight two, whereas \(Gamma(\omega)\) has original weight six. They are different states. Their distinction is precisely why the conformal norm does not erase (17).

The [earlier actual collision map](../../lin-pei-divisibility-2/work/tate-ope-differential.md#explicit-trace-one-cancellation) supplies an integral moving-origin primitive for all OPE images, but its fixed-origin relative class survives under the connecting homomorphism. The positions \((0,z,-z)\) used by the Jacobi triple are especially relevant: in characteristic three, translation by \(z\) cyclically permutes the three points. In the collision coordinates \((0,x,y)\), the locus \(y=-x\) is fixed modulo three by \((x,y)\mapsto(y-x,-x)\); the output state still transforms by the actual translation \(E(x)\). This supplies a local geometric place for the relative class, not a vanishing of it.

## A scalar infinitesimal descent is not supplied by cyclicity

The second jet at the multiplicative torus origin lies on the characteristic-three group scheme

\[
\mu_3=\operatorname{Spec}A[y,y^{-1}]/(y^3-1),
\qquad y=1+s,\quad s^3=0.
\tag{29}
\]

On this locus the three positions \((1,y,y^{-1})\) are cyclically permuted by multiplication by \(y\). The [full-coordinate model](integral-coordinate-action.md) supplies an integral action on nilpotent coordinate jets. It still does not supply an integral three-twist fusion map or a scalar invariance of the electric row.

Indeed, in the [Jacobi branch's pointed-category convention](jacobi-extraction.md), cyclic trace reordering shifts the intermediate label by

\[
x\longmapsto x-A,\qquad
A=(1,-n)\in(\mathbb Z/3)^2,\qquad q(a,j)=aj/3.
\tag{30}
\]

The electric labels \(\{(0,j)\}\) are consequently moved to the flux-two row and then the flux-one row. Keeping only the electric row drops this actual sector transport.

There is a sharper obstruction when \(3\nmid n\). A vector fixed by the modular \(T\)-operator is supported on labels with \(q(x)=0\). A vector invariant under translation by \(A\) has constant coefficients on each affine \(A\)-orbit. Such an orbit cannot lie in the zero locus of \(q\): after multiplying the quadratic form by three,

\[
3q(x+tA)
=3q(x)+3t\,b(x,A)+3t^2q(A)
\quad\text{in }\mathbb F_3,
\qquad 3q(A)=-n\ne0.
\tag{31}
\]

A degree-two polynomial with nonzero quadratic coefficient cannot vanish at all three elements of \(\mathbb F_3\). Hence there is no nonzero vector simultaneously fixed by \(A\)-translation and modular \(T\). This calculation uses the already fixed type-zero normalization of that branch.

Thus the proposed cyclic \(\mu_3\) argument is a relation among three sector rows, rather than an automatic scalar descent of the electric second jet. This obstruction is separate from the opposite-moving-point elliptic translation used to construct the scalar Jacobi function. It leaves open a vector-valued integral comparison whose selected residue could map to (11); it does not produce that comparison.

## Holomorphic input still required

The construction (3), the Tate operation, and the entire proof through (20) use the complete trace identity but no further holomorphic relation. The [actual affine countermodel](cubic-ope-identity.md) has that trace identity, all VOA products, a global conformal integral seed, \(n=7\), and \(D\equiv2\pmod3\). Its class (11) is therefore nonzero by (18). This rules out deriving (20) from those operations alone; it is not a counterexample to the target, since the affine VOA has additional irreducible modules.

The [companion investigation](ternary-tate-moonshine.md#primary-theorem-and-its-scope) identifies the extra hypotheses in the known stronger constructions. Borcherds–Ryba's Tate vanishing uses specific transfers from Leech-lattice forms to Monster forms. Borcherds's integral Hodge contraction uses self-dual homogeneous Monster Lie pieces. Carnahan's integral intertwining-algebra gluing assumes self-dual generating forms and inversion of the relevant intertwining denominator. The global seed theorem supplies none of these additional structures at three, and generic holomorphicity does not make its special fiber simple or its Zhu algebra flat.

The next genuine source step is consequently precise: a holomorphic three-twist relation must either produce (20), or identify its selected integral return with an operation whose evaluation (24) vanishes. The finite carrier, the original OPE source, the exact three-primary order, and the Jacobi scalar residue are now all explicit. Their vanishing is not established.
