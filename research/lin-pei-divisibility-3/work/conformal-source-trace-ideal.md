# The saturated conformal source and its trace ideal

Research date: 2026-10-28. The selected quasiprimary lattice from the corrected trace-form construction is closed under the actual symmetrized half-product. It is a finite commutative unital, generally nonassociative, algebra with an integral invariant form \(B/12\). At an odd-\(n\) dyadic prime, its conformal unit has unit norm for this rescaled form, giving a canonical integral splitting of the conformal source.

The exact selected trace ideal is nevertheless \(12n\nu R\), whereas the conformal state image has coefficient ideal \(\nu R\). The newly proved source saturation does not remove that evaluator factor. In the branch \(V_1=\mathcal P_2=0\), the full weight-two source is already \(R\omega\); even its rescaled pairing is perfect. Thus this branch isolates a remaining evaluator problem, rather than a failure to find a sufficiently saturated weight-two source.

These are author derivations awaiting independent review. The [entry](../ENTRY.md) was reread in full. The sixth-batch corrected operator and finite integral source are accepted inputs; no family scan, independent audit, or git mutation is used.

## The actual source algebra

Let \(S\) be the conformal integral seed of an eligible arithmetic representative, over a DVR \(R\) of fraction field \(K\). Put

\[
c=24n,\qquad T=L_{-1},\qquad
J=2I-TL_1,\qquad
\mathcal Q_2=\ker L_1\subset V_2.
\]

Use the actual source lattice

\[
L=R\omega+6J(S_2)\subset S_2\cap\mathcal Q_2,
\qquad
m(a,b)=\frac14(a_1b+b_1a).
\tag{1}
\]

The preceding [trace-form construction](trace-form-characteristic.md#the-corrected-operator-and-its-integral-half-product) proves \(m(L,L)\subset S_2\). There is a stronger closure:

\[
\boxed{m(L,L)\subset L,\qquad m(\omega,a)=a.}
\tag{2}
\]

To prove it, take \(u=Jx\), \(v=Jy\), with \(x,y\in S_2\), and write \(\xi=L_1x,\eta=L_1y\in S_1\). For quasiprimary weight-two \(u,v\), skew symmetry gives

\[
u_1v-v_1u=T(u_2v),
\qquad L_1(u_1v)=u_2v,
\]

and hence

\[
J(u_1v)=u_1v+v_1u.
\tag{3}
\]

Expanding the actual product of \(u=2x-T\xi\) and \(v=2y-T\eta\),

\[
u_1v=
4x_1y-2x_1(T\eta)-2(T\xi)_1y
+(T\xi)_1(T\eta).
\]

The last term is \(-T[\xi,\eta]\), and \(J\) kills every derivative current. Therefore

\[
\boxed{
J(u_1v)=2J\!\left(
2x_1y-x_1(T\eta)-(T\xi)_1y
\right)\in2J(S_2).
}
\tag{4}
\]

For \(a=r\omega+6u\), \(b=t\omega+6v\), the exact half-product is

\[
m(a,b)=rt\omega+6rv+6tu+9(u_1v+v_1u).
\]

Equations (3)–(4) put its last term in \(18J(S_2)\subset6J(S_2)\), proving (2). Every current term and the derivative-current cancellation are explicit.

The product \(m\) takes values in \(\mathcal Q_2\): \(L_1(u_1v+v_1u)=u_2v+v_2u=0\). It is commutative by definition. It need not be associative or Jordan, and no representation of this algebra on a VOA grade is inferred merely from zero modes.

## Integral invariant form and conformal splitting

The physical form is invariant under \(m\) on \(\mathcal Q_2\):

\[
B(m(a,b),c)=B(a,m(b,c)).
\tag{5}
\]

Indeed quasiprimary adjointness makes each \(a_1\) self-adjoint, and the difference between the two orderings of the Griess product is a derivative current, orthogonal to \(\mathcal Q_2\).

The source construction gives \(B(L,L)\subset12R\), so

\[
\mathfrak b=\frac1{12}B|_L
\tag{6}
\]

is an integral invariant form, nondegenerate over \(K\). Its unit has norm

\[
\mathfrak b(\omega,\omega)=n.
\]

Assume now that \(R\) is dyadic and \(n\) is odd. Define

\[
\epsilon(a)=\frac{\mathfrak b(\omega,a)}n
=\frac{B(\omega,a)}{12n}\in R.
\tag{7}
\]

Then \(\epsilon(\omega)=1\), and

\[
\boxed{
L=R\omega\perp L_0,\qquad
L_0=\ker\epsilon=L\cap\mathcal P_2,
\qquad
p_\omega(a)=\epsilon(a)\omega.
}
\tag{8}
\]

This is an integral direct sum, with a perfect rank-one conformal summand for \(\mathfrak b\). The functional \(\epsilon\) is not generally an algebra character: invariance and the unit give

\[
\epsilon(m(a,b))=\frac{\mathfrak b(a,b)}n.
\tag{9}
\]

In particular products of primary states can have a conformal component. Equation (8) is a saturated linear source splitting, not an algebra quotient that discards that component.

The conformal line cannot be enlarged by a fractional unit inside any finite \(m\)-closed overorder. If such an order contains \(q\omega\), its multiplication operator is \(qI\), since \(\omega\) is the unit. Preservation of a nonzero finite free lattice forces \(q\in R\). Thus the unit line is already saturated even in the category of finite half-product orders.

## The selected operator block

Retain the actual corrected operator and its character quantities:

\[
\begin{aligned}
K_n&=\Phi_n\rho_n,\qquad
B(K_na,b)=\operatorname{Tr}_{V_n}\rho_n(a)\rho_n(b),\\
\Sigma_n&=\sum_{r=1}^n\sigma_1(r)\dim V_{n-r},
\qquad
\beta=D-24\Sigma_n,\\
H_n&=2K_n+\frac{\beta}{12}I,
\qquad
H_n\omega=\nu\omega,\qquad
\nu=\frac{(2n+1)D}{12}-2\Sigma_n.
\end{aligned}
\tag{10}
\]

The state map \(\Phi_n\) keeps the entire original critical coevaluation and all divided Möbius descendants. The corrected operator kills \(TV_1\), so the present source retains all its remaining weight-two components.

Self-adjointness and \(H_n\omega=\nu\omega\) show that \(H_n\) preserves the two generic summands of (8). Relative to that integral source splitting, its rational block is

\[
\boxed{
H_n=
\begin{pmatrix}\nu&0\\0&H_{n,0}\end{pmatrix}
\quad\text{on }L\otimes_RK.
}
\tag{11}
\]

Neither block is being declared integral. The importance of (8) is that the selected line itself is no longer obscured by a nonintegral projection.

For odd \(n\) at two, \(\nu\in R\) is equivalent to \(nD/12\in R\). The remaining problem is precisely the integrality of the selected block in (11).

## Exact trace ideals of the original source

The complete holomorphic trace state gives, on every \(a\in L\),

\[
\operatorname{Tr}_{V_n}\rho_n(a)
=\frac D{12}B(\omega,a)
=nD\,\epsilon(a).
\tag{12}
\]

Since \(\epsilon(L)=R\), this identifies the exact actual trace ideal

\[
\boxed{
\operatorname{Tr}_{V_n}\rho_n(L)=nD\,R.
}
\tag{13}
\]

There is also an exact half-product trace identity,

\[
\operatorname{Tr}_{V_n}\rho_n(m(a,b))
=D\,\mathfrak b(a,b).
\tag{14}
\]

Its value ideal is \(DR\) on the odd-\(n\) dyadic branch: \(\mathfrak b(\omega,\omega)=n\) is a unit. Thus half-product closure has made both the trace source and its exact value ideal explicit. It has not converted the critical zero-mode map into a multiplicative representation of \(m\).

Let \(\Omega_n(a,b)\) be the [finite integral super-operator](trace-form-characteristic.md#a-finite-integral-operator-valued-realization) on the original critical grade and the specified lower grades. Its exact evaluation is

\[
h_L(a,b)=\operatorname{str}\Omega_n(a,b)
=B(H_na,b).
\tag{15}
\]

The conformal row now has a primitive source coordinate:

\[
\boxed{
h_L(\omega,a)=12n\nu\,\epsilon(a),
\qquad
h_L(\omega,L)=12n\nu R.
}
\tag{16}
\]

Meanwhile the actual conformal state component of the image is

\[
p_\omega H_n(L)=\nu R\omega.
\tag{17}
\]

Equations (16)–(17) distinguish two specific ideals of the same actual source. The finite super-operator proves integrality of \(12n\nu R\). It does not identify that trace ideal with \(\nu R\).

In the basis from (8), the rescaled and physical Gram maps and the trace form have selected blocks

\[
\mathfrak b=
\begin{pmatrix}n&0\\0&\mathfrak b_0\end{pmatrix},
\qquad
B=
\begin{pmatrix}12n&0\\0&12\mathfrak b_0\end{pmatrix},
\qquad
h_L=
\begin{pmatrix}12n\nu&0\\0&h_{L,0}\end{pmatrix}.
\tag{18}
\]

Thus replacing \(B\) by the integral form \(\mathfrak b\) does not normalize the evaluator away: the operator associated to the unchanged actual trace form \(h_L\) becomes \(12H_n\). To retain \(H_n\), its evaluator would also have to be divided by twelve, and that division is exactly what has not been established.

## A sharper source choice when there are no currents

Suppose \(V_1=0\). In the accepted [weight-scaling seed construction](conformal-dvr-seed.md#finite-quasiprimary-generator), choose the weight-two generator basis to consist of \(\omega\) and Virasoro primaries. Because there are no weight-one generators or nonzero vacuum derivatives, its negative-word span in grade two is exactly

\[
S_2=R\omega\oplus P_R,\qquad
P_R=S_2\cap\mathcal P_2.
\tag{19}
\]

This is a permitted source choice within that construction, not a statement that every integral seed has this splitting. Extra arithmetic refinements must be checked for compatibility if imposed separately.

Mode closure has an immediate consequence for this unshrunk source. For \(a,b\in P_R\), the coefficient of \(\omega\) in \(a_1b\) is \(B(a,b)/(6n)\). Since (19) is an integral direct sum,

\[
\boxed{B(P_R,P_R)\subset6nR.}
\tag{20}
\]

The smaller half-product order

\[
\mathcal A=R\omega\oplus2P_R
\tag{21}
\]

is therefore closed under \(m(a,b)=a_1b/2\), with unit \(\omega\). Indeed

\[
m(2a,2b)=2a_1b
\in R\omega\oplus2P_R.
\]

In this source,

\[
\boxed{
\frac{B}{12n}\text{ is integral on }\mathcal A,\qquad
\frac{B(\omega,\omega)}{12n}=1,\qquad
\frac{B(2P_R,2P_R)}{12n}\subset2R.
}
\tag{22}
\]

This provides an integral conformal splitting before the larger \(12\)-refinement, and an even primary pairing after rescaling. It still does not assert that the critical trace-form evaluator is divisible by \(12n\).

## The stress-only branch

If \(V_1=0\) and \(\mathcal P_2=0\), then

\[
V_2=K\omega,\qquad S_2=L=\mathcal A=R\omega.
\tag{23}
\]

There is no missing primary or current direction to saturate. The half-product is the ordinary rank-one unit algebra,

\[
m(r\omega,t\omega)=rt\omega,
\]

and \(B/(12n)\) is already perfect. The exact trace and corrected evaluator are

\[
\operatorname{Tr}_{V_n}\rho_n(r\omega)=rnD,
\qquad
h_L(r\omega,t\omega)=rt\,12n\nu.
\tag{24}
\]

The selected physical Gram complex is still

\[
[R\omega\xrightarrow{\,12n\,}R\omega^*].
\tag{25}
\]

At odd \(n\) over two its torsion is \(R/12R\). Replacing its differential by the unit pairing in (22) changes the physical normalization; it does not change the actual source value \(12n\nu\) in (24) to \(\nu\).

The ordinary regular representation of the half-product algebra sees multiplication by \(\omega\) as the identity. The critical zero-mode representation sees \(nI_{V_n}\). Neither supplies an integral multiplication operator with eigenvalue \(\nu\). Any finite half-product overorder containing \(\nu\omega\) would contain all \(\nu^k\omega\), and its finiteness would imply \(\nu\in R\); no construction of that overorder is provided by the rank-one source itself.

Consequently the stress-only branch remains part of the unresolved target. It cannot be removed by a source argument requiring a nonzero primary correction or an odd norm in a larger primary lattice.

## The precise arithmetic cofiniteness boundary

The [arithmetic refinement](cofinite-integral-model.md#construction-with-all-nonconformal-classes-nilpotent) does not prove a universal finite-\(R\) ordinary \(C_2\)-quotient. Its stated scope is a quotient by the full negative-mode span

\[
C_2^{\mathrm{full}}(S)
=\operatorname{span}_R\{u_{-r}v:r\geq2\}
\]

that is finite over \(R[\omega]\), with all nonconformal strong-generator classes nilpotent and a fixed nonzero scalar annihilating sufficiently high grades. Its [exact criterion](cofinite-integral-model.md#exact-criterion-for-cofiniteness) still requires primitive nilpotence of the unscaled class of \(\omega\), equivalently its nilpotence after reduction modulo the uniformizer in the stated graded Nakayama argument. No finite-\(R\) cofiniteness or coherence of the dual module is assumed here.

This unresolved direction is itself conformal. It must not be replaced by the half-product unit algebra above: the \(C_2\) product comes from the \((-1)\)-mode and adds conformal weights, whereas the half-product uses the \(1\)-mode and satisfies \(m(\omega,\omega)=\omega\). Nilpotence of the former class and saturation of the latter unit are different source relations.

## Remaining selected relation

The positive result is a canonical finite unital half-product order, its integral invariant form, and an integral projection onto its selected conformal unit. The exact ideals (13), (16), and (17) locate the arithmetic that remains after that source saturation. The same issue persists when the entire weight-two algebra is just \(R\omega\).

A proof still needs an actual full holomorphic Ward, sphere-period, or arithmetic cofiniteness relation that makes the selected divided evaluator integral, or constructs a finite integral order containing its conformal image \(\nu\omega\). No such monic relation for \(\nu\) has been obtained in this note.
