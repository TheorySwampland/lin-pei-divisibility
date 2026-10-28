# Differential duality of the selected quadratic carrier

Research date: 2026-10-28. The finite differential carrier admits exact adjoint constructions that retain its boundary torsion. At three, an adjoint-stable common cover adds the missing critical-weight partner of the original cusp class; its regular algebra nevertheless has a precise Frobenius obstruction. At two, an explicit symmetric linking construction is available on finite operator jets, but its adjoint sends \(q\) to \(-q\). Its physical comparison must therefore retain a half-period change and the vacuum product \(P(q)P(-q)\).

The selected scalar coefficient has a different Euler weight from its literal dual. Its physical rank-one linking form cannot be identified with a self-dual differential scalar quotient merely from coefficient duality. These calculations give concrete remaining compatibilities in the actual finite carrier. They do not construct a holomorphic quadratic null-bordism or prove divisibility. The new deductions await independent review.

The unit [ENTRY.md](../ENTRY.md) was reread in full. The actual full Ward source, scalar phase and added evaluation rows are adopted from [the finite differential construction](cofinite-logarithmic-operator.md). The companion [adjoint closure note](differential-adjoint-closure.md) proves the exact ideal identities and all three vacuum gauges.

## The actual finite source

Let

\[
A=R[[q]],\qquad \Theta=q\partial_q,\qquad
\mathscr D=A[\delta;\Theta],\qquad
G(t)=t(t-1)(t-2)(t-3).
\tag{1}
\]

The original raw Ward operator is
\[
\nabla_{\mathrm{raw}}=\Theta_{\mathrm{coeff}}+\mathcal A(q),
\qquad \nabla_{\mathrm{raw}}\mathbf1=\omega,
\]
with the complete state and current formula retained in the source. The raw evaluator satisfies
\[
\mathsf Z\nabla_{\mathrm{raw}}=\Theta\mathsf Z,
\qquad \mathsf Z(\mathbf1)=P(q),\qquad P(0)=1.
\]

The genuine derived quotient is

\[
\mathsf Q_{12}
=(\mathscr D/\langle12,G(\delta)\rangle)
\otimes_{\mathscr D}^{\mathbf L}\mathsf C_A(S).
\tag{2}
\]

Its \(H_0\) is finite over \(A/12A\), with the accepted uniform state-generator bound. The selected bounded module still maps to it. The marked state is the actual column \(\omega=\delta\mathbf1\), and its selected raw value is

\[
[q^n]\overline{\mathsf Z}(\omega)=nD\bmod12R.
\tag{3}
\]

The polynomial rows in (2) annihilate the scalar evaluator. They are not asserted Ward boundaries. Replacing the universal quotient by its scalar matrix image or by a further restricted quotient changes its retained torsion.

The physical quadratic comparison remains [the rank-one Gram source](selected-extension-linking.md): where \(n\) is a unit, the actual selected form \(nB\) splits off \([R\xrightarrow{12}R]\), and the complete OPE map has scalar components \(n\operatorname{Tr}\) and \(nB(u,v)/12\). Its mark is \(nD\). The differential carrier and that physical seed need not be the same integral order; no cofiniteness property is transported across an arbitrary physical-dual refinement.

## The coefficient adjoint and its two scalar legs

Put \(A_n=R[q]/(q^{n+1})\) and
\[
\epsilon_n(f)=[q^n]f,\qquad B_0(f,g)=\epsilon_n(fg).
\]
The pairing is perfect, with monomial degrees \(i\) and \(n-i\) paired. Its exact adjoint is

\[
\boxed{\Theta^\dagger=n-\Theta.}
\tag{4}
\]

Thus the Ore algebra has the anti-involution
\[
\tau_n(a)=a,\qquad \tau_n(\delta)=n-\delta.
\]

The actual raw scalar row \(c_n=\epsilon_n\) obeys \(c_n\Theta=nc_n\). Its literal adjoint is \(c_n^\dagger(1)=1\), of Euler weight zero. The monomial \(q^n\), of weight \(n\), is its section, not its adjoint.

There is already an \(A_n\)-linearity obstruction to replacing this row by a differential scalar quotient: \(c_n(q^{n-1})=0\), while \(c_n(q\cdot q^{n-1})=1\). This contradicts \(A_n\)-linearity for every possible scalar action of \(q\). The row is \(R\)-linear and is equivariant for the Euler subalgebra alone.

Even under only that Euler subalgebra, a further self-duality obstruction remains. Suppose the scalar \(R/12R\) carries its actual selected weight \(n\), and require its physically normalized linking form \(b(a,b)=ab/12\bmod R\) to satisfy the same adjoint rule. Then

\[
n\,b(a,b)=b(\delta a,b)=b(a,(n-\delta)b)=0.
\tag{5}
\]

For a local unit \(n\), this is incompatible with nonsingularity. The selected scalar therefore needs its opposite weight-zero leg, or an explicit twist whose physical normalization is retained.

The full coefficient module does have a genuine linking presentation: equip \(A_n\) with the even lattice form \(12B_0\). Its discriminant is \(A_n/12A_n\), with

\[
b_0(f,g)=\frac{\epsilon_n(fg)}{12}\pmod R,\qquad
q_0(f)=\frac{\epsilon_n(f^2)}{24}\pmod R.
\tag{6}
\]

This preserves (4), but its norm of the actual raw marked series \(w=\Theta P\) is

\[
q_0(w)=\frac1{24}\sum_{i=0}^n i(n-i)d_i d_{n-i}\pmod R.
\tag{7}
\]

It contains no \(d_n\) term: both endpoint derivative factors vanish. The selected physical norm is instead \((nD)^2/24\). The coefficient self-norm cannot be substituted for it.

The rank-one pullback of that selected scalar norm is represented in \(B_0\) by the explicit operator

\[
E(f)=\epsilon_n(f)\mathbf1,\qquad E^\dagger=E,\qquad E^2=0
\quad(n\ge1).
\tag{8}
\]

Indeed \(B_0(Ef,g)=\epsilon_n(f)\epsilon_n(g)\), and \(\epsilon_n(1)=0\). This operator lowers \(q\)-degree by \(n\), whereas the positive Ore action is triangular in the opposite direction. It is absent from that operator image. Extracting the scalar mark is an additional residue operation, not an orthogonal projection already supplied by the differential algebra.

The original VOA vacuum has raw scalar value \(P\), so the actual vacuum-return operator is instead \(P\epsilon_n\), whose square is \(D\) times itself. Its full source lift is constructed in [the critical genus-two pairing](critical-genus-two-pairing.md). In normalized coordinates it is \(1\cdot\Lambda_{n,n}\), self-adjoint for the selected one-\(P\) Frobenius pairing. Equation (8) concerns the literal raw coefficient adjoint; it does not replace this actual vacuum-return column or its factor \(D\).

## The vacuum gauges remain distinct

Let \(H=\Theta P/P\in qA\). For the actual pairings

\[
B_r(f,g)=[q^n](P^rfg),\qquad r=0,1,2,
\]
the exact coefficient adjoint is

\[
\boxed{\tau_{n,r}(\delta)=n-\delta-rH.}
\tag{9}
\]

The raw pairing is \(r=0\). The selected Frobenius pairing with one restored vacuum factor is \(r=1\). Transporting both raw trace legs to normalized \(\pi=\mathsf Z/P\) gives \(r=2\).

The source generator changes as well. With \(\delta_{\mathrm{norm}}=\nabla_{\mathrm{raw}}-H\), its original evaluation row is

\[
G(\delta_{\mathrm{raw}})
=G(\delta_{\mathrm{norm}}+H)
=P^{-1}G(\delta_{\mathrm{norm}})P.
\tag{10}
\]

This is an explicit integral conjugation witnessing equality of the two-sided ideals. It does not identify the individual rows or their original current witnesses. The [companion calculation](differential-adjoint-closure.md#three-exact-vacuum-gauges) keeps all these terms.

## Ternary adjoint closure with the original torsion retained

Modulo three, write \(\psi=\delta^3-\delta\). It is central, and the original ideal is

\[
I_3=\psi(q,\delta).
\tag{11}
\]

The original quotient retains a nonzero cusp line generated by \(\psi\), with
\[
q\psi=\delta\psi=\psi^2=0.
\]
For \(3\nmid n\), its adjoint is \(\tau_n(I_3)=\psi(q,\delta-n)\). Adding that ideal deletes the cusp line and produces the restricted quotient \((\psi)\).

The companion constructs a finite common cover instead:

\[
\widehat I_3=I_3\cap\tau_n(I_3)
=\psi(q,\delta(\delta-n)).
\tag{12}
\]

This ideal is adjoint stable. The quotient retains two specified cusp classes

\[
k_0=\left(1-\frac{\delta}{n}\right)\psi,\qquad
k_n=\frac{\delta}{n}\psi,
\]

\[
\delta k_0=0,\quad \delta k_n=nk_n,\quad
qk_0=qk_n=0,\quad
\tau_n(k_0)=-k_n,\quad\tau_n(k_n)=-k_0.
\tag{13}
\]

Their linking pairing is

\[
\ell(x_0k_0+x_nk_n,y_0k_0+y_nk_n)
=\frac{x_0y_n+x_ny_0}{3}\pmod R.
\tag{14}
\]

It pairs the exact two differential weights identified in (5). The original cusp line survives, and its missing adjoint partner is added. The cover has \(5s\) actual differential generators of weights at most \(B_0+8\), and its derived tensor product with the original current source retains the same evaluator (3). These are algebraic boundary-module pairings; tensoring does not assert that every displayed algebra-torsion class survives inside a particular VOA current module.

There is a further precise limitation. Reduce to the residue field \(k\), retain \(3\nmid n\), and truncate at any \(q^{N+1}\), \(N\ge1\). The resulting finite-dimensional regular algebra is

\[
\widehat B_{3,N}
=k[q,\delta]/(q^{N+1},[\delta,q]-q,\ q\psi,\
\delta(\delta-n)\psi).
\]

Its radical is \((q,\psi)\), and its semisimple quotient is \(k[\delta]/(\delta^3-\delta)\), of dimension three. Its left socle is

\[
\boxed{
\operatorname{Soc}(\widehat B_{3,N})
=q^N\bigl(k[\delta]/(\psi)\bigr)
\oplus k k_0\oplus k k_n,
\qquad \dim_k\operatorname{Soc}=5.
}
\tag{15}
\]

To see this, write the normal form as three polynomial-\(q\) components plus the two cusp lines. Left multiplication by \(q\) kills exactly the top \(q^N\) components and the cusp lines. Multiplication by \(\psi\) kills all of those, because \(N\ge1\), \(q\psi=0\), and \(\psi^2=0\).

A finite-dimensional Frobenius regular algebra has socle dimension equal to that of its semisimple quotient: a perfect associative pairing identifies the regular module with its vector-space dual, whose socle is dual to the semisimple quotient. Equation (15) therefore excludes such a Frobenius pairing here. The adjoint-stable retained cover needs a relative or derived pairing; its anti-involution and the perfect boundary pairing (14) do not make the whole regular module self-dual.

This is an obstruction for this regular operator algebra. It is not a theorem excluding a suitable derived self-duality of the actual VOA module. Conversely, the [restricted projectivity construction](azumaya-selected-carrier.md) shows that passing to \(\psi=0\) does not force the marked scalar either.

## A dyadic symmetric linking form introduces a half-period twist

Let \(C=R/4R\), assume \(n\) is odd, and use the actual critical jet algebra

\[
B_{n,4}=
C[q,\delta]/(q^{n+1},[\delta,q]-q,G(\delta)).
\tag{16}
\]

Since \(G(t+1)-G(t)=4t(t-1)(t-2)\), the monic relation is central modulo four. Hence (16) is free over \(C\), with basis \(q^i\delta^j\), \(0\le i\le n\), \(0\le j\le3\). Define

\[
\varepsilon(x)=[q^n\delta^3]x
\tag{17}
\]

in this unique normal form.

The product pairing \(\varepsilon(xy)\) is perfect. Pair \(q\)-degree \(i\) with degree \(n-i\); the remaining polynomial block is the coefficient-of-\(\delta^3\) pairing modulo a monic quartic, after an integral translation of \(\delta\). Its matrix is triangular relative to reversed polynomial degree, with unit antidiagonal. The translations preserve \(G\) modulo four.

For the critical adjoint \(\tau_n\),

\[
\varepsilon(\tau_n x)=-\varepsilon(x).
\tag{18}
\]

Indeed \(\tau_n(q^n f(\delta))=q^n f(-\delta)\), and only the cubic coefficient contributes. Consequently

\[
b_-(x,y)=\varepsilon(\tau_n(x)y)
\tag{19}
\]

is perfect and skew-symmetric, with the exact adjoint identity
\[
b_-(ax,y)=b_-(x,\tau_n(a)y).
\]
It is alternating for odd \(n\): every basis self-product has \(q\)-degree \(2i\ne n\), and skew symmetry cancels all cross terms.

There is a canonical algebraic symmetrizer,

\[
a=2\delta-n,\qquad a^2=1,\qquad \tau_n(a)=-a.
\tag{20}
\]

It gives the perfect symmetric pairing

\[
\boxed{b_+(x,y)=\varepsilon(\tau_n(x)a y).}
\tag{21}
\]

Its adjoint, however, changes:

\[
\boxed{
\sigma=\operatorname{Ad}(a^{-1})\tau_n,\qquad
\sigma(\delta)=n-\delta,\qquad \sigma(q)=-q.
}
\tag{22}
\]

For example \(a q=q(a+2)\), and \(a^2=1\), \(2a\equiv2\pmod4\), give \(a^{-1}qa=-q\). Symmetry follows by applying (18) and \(\tau_n(a)=-a\); the left-adjoint identity follows from \(\tau_n(d)a=a\sigma(d)\).

The \(q\)-degree halves \(i<n/2\) and \(i>n/2\) are isotropic for (21), pair perfectly with each other, and are specified by the original jet grading. Write \(x=x_-+x_+\) accordingly. The finite torsion module has the explicit symmetric linking form and quadratic refinement

\[
\boxed{
\ell_+(x,y)=\frac{b_+(x,y)}4\pmod R,\qquad
Q_+(x)=\frac{b_+(x_-,x_+)}4\pmod R.
}
\tag{23}
\]

All quotients in (23) are well defined from \(C\)-values: changing a lift by four changes the value integrally. Polarization gives \(\ell_+\). This is a concrete quadratic structure on the finite operator carrier, with its exact new adjoint (22).

It is not yet the physical VOA quadratic form. In particular, (23) has values in \(4^{-1}R/R\), whereas the full physical rank-one discriminant has \(q_{\mathrm{sc}}(1)=1/24\), of dyadic order eight. There can be no isometry of that entire physical scalar form into (23). Its even marked subgroup can carry the residual half-class, but a source-compatible transport of that subgroup is additional data.

The half-period in (22) also fixes the vacuum normalization that such a transport must use:

\[
\sigma(P(q))=P(-q).
\tag{24}
\]

Transporting both raw trace legs therefore introduces \(P(q)P(-q)\), not \(P(q)^2\). Its odd coefficients vanish, but that cancellation does not remove the individual selected coefficient \(nD\). A geometric comparison must retain the two arguments and their endpoint terms.

## The full physical adjoint has an additional stress endpoint

Coefficient adjunction is only one part of the actual source transpose. The parallel [physical adjoint calculation](physical-critical-adjoint.md) gives, under the selected coefficient pairing with one \(P\),

\[
\nabla_{\mathrm{raw}}^\dagger
=n-\Theta-H+\mathcal A(q)^\dagger,
\]

\[
\mathcal A(q)^\dagger
=L_2+2L_1+L_0-\sum_{j\ge0}\kappa_j(q)L_{1-j}.
\tag{25}
\]

The coefficient involution alone does not replace the state operator in (25). Its opposite expansion has infinite state support already at \(q^2\). The actual resummation is

\[
[q^2]\mathcal A(q)^\dagger\mathbf1
=-\omega-e^{-L_{-1}}\omega.
\tag{26}
\]

More positively, the same branch realizes every finite \(q\)-jet by an integral rational stress vector field with poles at \(0,-1,\infty\). It therefore supplies a finite two-marked residue source, rather than an arbitrary completion. The extra translated stress insertion in (26) is its explicit endpoint term.

Transporting that two-marked source back into the original one-marked finite differential carrier requires the opposite-node and propagation comparison. It is not furnished by the scalar ideal closure. The dyadic symmetry (22) additionally requires its actual half-period and the vacuum product (24).

## The remaining physical compatibility

There are now concrete finite structures available on both sides. The physical source has its rank-one symmetric Gram map to \([R\xrightarrow{12}R]\). The differential source has the adjoint-stable ternary cover with its paired cusp torsion, and the dyadic quadratic form (23) with a specified half-period adjoint. The actual physical transpose is a finite two-marked residue operation with the explicit added stress endpoint.

The missing holomorphic relation must compare these structures while retaining the scalar pushout, the original \(P\)-gauge, the added evaluation rows and their derived torsion. The scalar Euler-weight obstruction (5), the ternary socle obstruction (15), and the dyadic twist (22) specify three places where an unproved self-identification would change the source. No ordinary coefficient duality, removal of the \(\psi\)-layer, or unmarked hyperbolic form forces the selected value to vanish.
