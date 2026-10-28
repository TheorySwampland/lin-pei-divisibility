# The selected dual half-rotation homotopy and its Bockstein

Research date: 2026-10-28. On the actual critical module with even \(D\), multiplication by two constructs a homotopy of the half-rotation on every degree of the underlying current cone. The original two-insertion product also has a specified chain nullhomotopy on this module. Its fourth-pole coefficient is exchange invariant, and its class modulo the norm map retains the residual quadratic value. The current homotopy produces the same class as an actual relative coefficient Bockstein. No vanishing theorem is proved. These author derivations await independent review.

The unit [ENTRY.md](../ENTRY.md) was reread in full. The full Ward action, bounded dual module and two-insertion intertwiner are accepted with their original current and Gram data. The scalar coefficient basis is kept distinct from the VOA vacuum.

## Actual selected module

Work over the accepted dyadic DVR \(R\), and let \(D=2d\). Retain

\[
e=\omega/12,\qquad
L_e=S+\frac1{12}I_\omega,\qquad
M_D=S+D L_e,\qquad E_D=M_D/S,
\qquad \tau=De.
\]

Since \(12L_e\subset S\) and \(2D/12=d/3\in R\), there is an actual module map

\[
\mu_2:M_D\longrightarrow S,\qquad v\longmapsto2v.
\]

In particular \(2E_D=0\), and the literal marked lift satisfies

\[
b=2\tau=\frac d3\omega\in S.
\]

## A homotopy on the full current cone

Let \(\mathsf C(S)\to\mathsf C(M_D)\) be the actual current complexes with their accepted natural Ward operator \(\nabla=\nabla_{\rm raw}\). On the homological cone use

\[
d(y,x)=(d_My+\iota x,-d_Sx).
\]

The degree-one operator

\[
\boxed{H(y,x)=(0,\nabla\mu_2(y))}
\]

satisfies \(dH+Hd=2\nabla\) on both components, because \(\mu_2\iota=2\) and \(\iota\mu_2=2\). Thus it is an actual homotopy between \(1+2\nabla\) and the identity on the full underlying \(R\)-complex. It retains all current degrees. Its coefficient defect is explicit:

\[
H(ay)-aH(y)=\Theta(a)\mu_2(y),\qquad\Theta=q\partial_q.
\]

It is not silently an \(R[[q]]\)-linear homotopy identifying the two base actions.

The marked cyclic resolution \([R\xrightarrow{2}R]\) maps to this cone by the actual states \(\tau\) in degree zero and \(b\) in degree one. The restriction of \(H\) has the finite column

\[
h=\nabla b.
\]

The actual raw Ward evaluator gives

\[
[q^n]\mathsf Z(h;q)
=\frac d3[q^n]\Theta^2P(q)
=\frac{2n^2d^2}{3}.
\]

Its mod-four coefficient Bockstein has linking value

\[
\frac14[q^n]\mathsf Z(h;q)
=\frac{n^2D^2}{24}\pmod R.
\]

The following sections realize the last value as a cycle in the actual relative coefficient target and compare it with the two-insertion nullhomotopy. No freely chosen quarter of a scalar is introduced.


## Scope of the full current homotopy

Choose the same actual free current resolution for \(S,M_D,E_D\), as in [dual-node-evaluation.md](dual-node-evaluation.md#an-exact-derived-triangle). The maps \(\iota:S\to M_D\) and \(\mu_2:M_D\to S\) induce maps in every current degree and commute with the accepted Ward action. On the cone the exact calculation is

\[
\begin{aligned}
dH(y,x)&=(\iota\nabla\mu_2y,-d_S\nabla\mu_2y),\\
Hd(y,x)&=(0,\nabla\mu_2d_My+\nabla\mu_2\iota x),\\
(dH+Hd)(y,x)&=(2\nabla y,2\nabla x).
\end{aligned}
\tag{1}
\]

Thus no higher current degree is discarded. The homotopy is \(R\)-linear. Its failure to be \(A_N=R[q]/(q^{N+1})\)-linear is the exact term

\[
H(a(y,x))-aH(y,x)=(0,\Theta(a)\mu_2y).
\tag{2}
\]

This retains the change from \(q\) to \(-q\). It does not identify the two coefficient actions before passage to the two-torsion relative object.

The marked map \(f:K_2=[R\xrightarrow{2}R]\to C_D\) is

\[
f_0(1)=(\tau,0),\qquad f_1(1)=(0,b),\qquad b=2\tau.
\tag{3}
\]

Its homotopy column is the actual finite primal state

\[
h=\nabla b=\frac d3\left(
L_{-2}^2\mathbf1+2T\omega+(2-4S_1)\omega
-4n(S_3-S_1)\mathbf1\right).
\tag{4}
\]

Only weights zero through four occur. The parent construction reduces this column by an actual global Tate current; no such reduction is required for (1)–(4).

## The relative coefficient cycle

The raw evaluator lands in \(A_N\) on \(S\) and in \(\tfrac12A_N\) on \(M_D\). Its actual trace image may be a proper submodule of this ambient half-lattice. Reducing the two source terms modulo four therefore gives a map to

\[
C_{\mathrm{sc}}=
\left[A_N/4A_N\longrightarrow
(\tfrac12A_N)/2A_N\right]
\tag{5}
\]

in homological degrees one and zero. Direct calculation gives

\[
H_1(C_{\mathrm{sc}})=2A_N/4A_N,\qquad
H_0(C_{\mathrm{sc}})=(\tfrac12A_N)/A_N.
\tag{6}
\]

At the critical coefficient put

\[
s=[q^n]\mathsf Z(\tau;q)=\frac{nD^2}{12}
=\frac{nd^2}{3}\in R.
\tag{7}
\]

The cyclic map (3) evaluates to \(s\) in degree zero and \(2s\) in degree one. The selected coefficients of \((\mathcal R-1)f\) are zero in (5): they are \(2ns\in2R\) in degree zero and \(4ns\in4R\) in degree one. Its particular homotopy consequently becomes the actual degree-one cycle

\[
\boxed{[q^n]\mathsf Z(h;q)=2ns
\quad\text{in }H_1(C_{\mathrm{sc}})=2R/4R.}
\tag{8}
\]

The linking embedding \(2R/4R\to K/R\), \(x\mapsto x/4\), sends it to

\[
\boxed{\frac{ns}{2}=\frac{n^2D^2}{24}\pmod R.}
\tag{9}
\]

This is the Bockstein of the specified current homotopy in a specified relative target. A primary nullhomotopy of the half-rotation on the two-torsion quotient therefore coexists with the residual secondary class.

The normalized evaluator gives the same value only with its actual coefficient map:

\[
\Lambda_{n,N}(\pi(h))
=[q^n]\bigl(P(q)\pi(h)\bigr)
=[q^n]\mathsf Z(h;q).
\tag{10}
\]

Neither \(P\) nor the raw phase of \(\nabla\) is dropped. The original vacuum has selected value \(D\), so it maps to \(Du\) in the external scalar pushout.

## Literal physical dual transport

Grade by grade, define \(M_D^\#=\{x:B(x,M_D)\subset R\}\). The accepted cap bound for even \(D\) gives

\[
S\subset M_D\subset M_D^\#\subset S^\#.
\tag{11}
\]

Dualizing the coefficient sequence gives the actual extension

\[
0\longrightarrow M_D^\#
\longrightarrow S^\#
\longrightarrow\operatorname{Hom}_R(E_D,K/R)
\longrightarrow0.
\tag{12}
\]

The dual of \(\mu_2\) is literally

\[
\mu_2^\vee:S^\#\longrightarrow M_D^\#,\qquad x\longmapsto2x,
\tag{13}
\]

because \(B(2x,m)=B(x,2m)\) is integral. The quotient in (12) is the linking dual of \(E_D\); it has not been identified with \(E_D\) itself.

Derived \(R\)-dualization of (1) gives a homotopy between the dual half-rotation and the identity. Its zero-current component is \(\mu_2^\vee\nabla^\vee\), with the ordinary Hom-complex sign convention. This is a construction on the literal dual complex. The physical transpose is not assumed to preserve a single restricted state fiber.

For finite selected inputs, keep both raw vacuum factors and the original form:

\[
W(q)=P(q)P(-q),\qquad H_W=\Theta W/W,
\qquad
\mathcal B_W(u,v)=[q^n]\bigl(W(q)B(u(q),v(-q))\bigr).
\tag{14}
\]

The stress multiplier remains \(12n\). With \(\nabla=\Theta+\mathcal A(q)\), the exact adjoint is

\[
\nabla^{\dagger_W}
=n-\Theta-H_W+\mathcal A(-q)^\star.
\tag{15}
\]

The adjoint homotopy contains twice every term of (15). Its state part has the accepted finite two-endpoint realization. At \(q^2\), this retains \(-\omega_0-\omega_{-1}\), and the spatial half-turn retains \(-\omega_0-\omega_{+1}\). Neither endpoint disappears in (12)–(15).

The cluster correction retains the normalization proved in [half-rotation-sewing-source.md](half-rotation-sewing-source.md#the-two-stress-endpoints-and-their-integral-cluster). Its four-term Hasse polynomial has zero mode \(28L_0\) on \(\omega\). On \(e\), its ordinary trace modulo four is computed by \(7L_0/3\), equivalently the full scalar \(-L_0/27\). A congruence modulo \(4L_e\) is not silently treated as an ordinary scalar congruence modulo \(4R\).

## A chain lift of the actual two-insertion product

The bounded product of [two-marked-stress-cap.md](two-marked-stress-cap.md#a-bounded-module-for-the-actual-two-marked-product) has target \(E_e^{(2)}=L_e/12L_e\). Use the literal flat resolution

\[
C^{(2)}=[L_e\xrightarrow{12}L_e]
\tag{16}
\]

in degrees one and zero. The original intertwiner lifts to a chain map from \([S\to L_e]^{\otimes2}\) by

\[
\begin{aligned}
F_0(a\otimes b)&=12Y(a,z)b,\\
F_1(s\otimes b,a\otimes t)&=Y(s,z)b+Y(a,z)t,\\
F_2&=0.
\end{aligned}
\tag{17}
\]

The first output is in \(L_e((z))\) because \(12L_e\subset S\). The mixed outputs are in \(L_e((z))\) by the actual module action and full skew intertwiner. The target differential times \(F_1\) equals \(F_0d_1\); the two terms of \(F_1d_2\) cancel with the tensor differential sign. Thus this lift retains the mixed boundaries rather than only defining a map on zeroth homology.

For even \(D\), the selected module has the stronger product bound

\[
Y(M_D,z)M_D\subset L_e((z)).
\tag{18}
\]

Expand \(M_D=S+DL_e\). Both mixed terms lie in \(L_e\), while the last lies in \((D^2/12)L_e=(d^2/3)L_e\). Therefore the restriction of (17) to \([S\to M_D]^{\otimes2}\) has the actual nullhomotopy

\[
\boxed{K_0(a\otimes b)=Y(a,z)b,\qquad K_1=0,\qquad F=dK+Kd.}
\tag{19}
\]

This is a nullhomotopy on the selected coefficient complexes. It does not split the full extension \(E_e^{(2)}\to E_e\).

On the cyclic source \(K_2\otimes K_2\) from (3), put \(t(z)=Y(\tau,z)\tau\). The rows of (17) are \(12t\) in degree zero and \(2t,2t\) in degree one. Its nullhomotopy is the actual column \(t(z)\), whose full singular part is

\[
\begin{aligned}
K_3(\tau,\tau)&=\frac{nd^2}{3}\mathbf1,\\
K_2(\tau,\tau)&=0,\\
K_1(\tau,\tau)&=\frac{2d^2}{3}e,\\
K_0(\tau,\tau)&=\frac{d^2}{3}Te.
\end{aligned}
\tag{20}
\]

Here \(K_r\) denotes the mode coefficient of the nullhomotopy field. Its fourth-pole term is the original cap \(B(\tau,\tau)\), and its other poles remain in \(L_e\).

All three current endpoints are retained. The literal identity

\[
c_mY_r(a,b)-Y_r(a,c_mb)
=\sum_{j\ge0}\binom mjY_{m+r-j}(c_ja,b)
\tag{21}
\]

holds for these lifted operations, as do the Hasse identities. The outgoing current and both input actions are not replaced by an action on one leg.

## Exchange symmetry and the secondary norm class

The exact VOA skew symmetry gives

\[
K_r(a,b)=\sum_{j\ge0}(-1)^{r+j+1}
T^{[j]}K_{r+j}(b,a).
\tag{22}
\]

For grade-two inputs and \(r=3\), every term with \(j>0\) has negative output weight. Hence

\[
\boxed{K_3(a,b)=K_3(b,a)=B(a,b)\mathbf1.}
\tag{23}
\]

The fourth-pole projection is an equivariant map to a vacuum coefficient with trivial exchange action. Its norm map is therefore multiplication by two. The actual selected nullhomotopy gives

\[
\boxed{
\eta_\tau=nK_3(\tau,\tau)
=\frac{n^2d^2}{3}\pmod{2R}
\quad\text{in }\widehat H^0(C_2,R)=R/2R.
}
\tag{24}
\]

Under \(x\mapsto x/2\) into \(K/R\), this is exactly the Bockstein (9). It is the symmetry obstruction of the specified product nullhomotopy, not an independently assigned scalar square.

The permitted change of grade-two lift is explicit. For \(s\in S_2\), the refined seed is even and \(B(\tau,S_2)\subset DR\subset2R\). Consequently

\[
B(\tau+s,\tau+s)-B(\tau,\tau)
=2B(\tau,s)+B(s,s)\in2R.
\tag{25}
\]

The current homotopy column changes by \(2\nabla s\). Its Bockstein changes by \(nB(\tau,s)/2\), an integer in \(R\). Thus both constructions retain the same secondary class under these actual primal lift changes.

The class (24) is defined on this selected collision source, and the original linear sphere cap obeys its full paired sphere-current relation. Uncorrected scalar characteristic invariance on the full mixed sphere complex is false: the [literal-dual creator witness, equations (21)–(22)](mixed-characteristic-ward-relation.md#the-physical-gram-factor-and-the-literal-dual-boundary) gives, for \(D\ge2\), two original creator rows with their literal critical duals whose sum has \(e_2=-3\), while its pairing with the characteristic operator has even trace. Their mixed characteristic defect is therefore odd. A coherent selected or derived quadratic correction must retain this explicit nonzero value in its current and collision homotopies. Equations (23)–(25) do not assert its vanishing. Every residue calculation remains over the full ring \(R/2R\).

## Half-rotation covariance of the nullhomotopy

There is a further explicit correction when the same Ward operator is placed on both inputs. Let \(v(z,q)\) be its accepted vector coefficient, with mode action \(\mathcal A(q)\). Holding the collision coordinate fixed, put

\[
\mathscr C_q(a,z)b
=\sum_{j\ge0}\partial_z^{[j]}v(z,q)\,
Y(\omega_ja,z)b-Y(\mathcal A(q)a,z)b.
\tag{26}
\]

The complete mode commutator gives

\[
\nabla Y(a,z)b-Y(\nabla a,z)b-Y(a,z)\nabla b
=\mathscr C_q(a,z)b.
\tag{27}
\]

The coefficient derivative is split between the two input coefficients, without double counting. The \(j=0\) term retains collision-coordinate translation; all higher jets and the central stress term remain.

Thus the difference, modulo four, between transporting the nullhomotopy output and transporting both inputs is twice (26). Its values remain in the bounded source by (18). This identifies the relative correction; it does not declare it a global boundary. Both transpose endpoints and the product \(P(q)P(-q)\) still occur in the physical adjoint comparison.

The established result is a homotopy in every current degree, its literal dual transport, and an actual two-insertion nullhomotopy with the exact exchange-symmetry class (24). The remaining target is a coherent selected or derived quadratic correction through (26) and the full current/Hasse relations, carrying the [explicit odd mixed creator-row defect](mixed-characteristic-ward-relation.md#the-physical-gram-factor-and-the-literal-dual-boundary). Universal uncorrected scalar invariance is excluded by that calculation. The constructed primary nullhomotopies do not force their secondary class to vanish.
