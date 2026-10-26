# Mixed field coordinate certificate

Research date: 2026-10-27, batch 41. The [entry](../ENTRY.md) and current next step were read in full. A finite realization of the coordinate vacuum by actual mixed fields gives a finite rational-parameter matrix certificate. The proof reduces each field by an explicit uniform family of full generalized circles and then uses the [finite mixed Zhu envelope](finite-mixed-zhu-envelope.md). A square-parameter realization of the Joukowski coordinate also suffices; its transfer to the fixed certificate coordinate needs no division by two.

The finite realization is an additional selected-model hypothesis. No such realization is constructed for every target. The field reduction, matrix construction, square-parameter transfer, and conductor qualifications below are proved independently of that missing input. All state outputs are retained, including when \(V_1=0\).

## Exact mixed field reduction

Let \(A\) be the actual fully coordinate-stable order over the prescribed characteristic-zero DVR \(R\), with uniformizer \(\pi\) and residue field \(k_R=R/\pi R\). Put \(O=O^{\mathrm{pres}}_0(A)\) and \(Q_A=A/O\). For homogeneous \(a\in A_h\), \(b\in A_k\), define

\[
\begin{aligned}
\mathsf C_q(a,b)&=\sum_{i=0}^{h}\binom hi a_{i-q-2}b,
&&q\ge0,\\
A_j(a,b)&=\sum_{i=0}^{h}\binom hi a_{i+j-1}b,
&&0\le j\le h+k.
\end{aligned}
\tag{1}
\]

These are finite actual states. In particular \(A_0(a,b)=a*b\) and \(A_{h+k}(a,b)=a_{h+k-1}b\). Negative conformal weights vanish, so the latter is the last possible pole coefficient.

Splitting the Laurent series \((1+z)^hY(a,z)b\) at exponent zero gives the exact state identity

\[
\boxed{
(1+z)^hY(a,z)b
=\sum_{j=0}^{h+k}z^{-j}A_j(a,b)
+\sum_{q\ge0}z^{q+1}\mathsf C_q(a,b).
}
\tag{2}
\]

Thus all negative-mode tails have one uniform circle witness, rather than separate denominator-cleared witnesses. Normalize the collision by its possible pole order:

\[
\mathcal B_{a,b}(z)=z^{h+k}Y(a,z)b\in A[[z]],
\qquad
P_{a,b}(z)=\sum_{j=0}^{h+k}z^{h+k-j}A_j(a,b).
\tag{3}
\]

The coefficient of \(z^d\) in \(\mathcal B_{a,b}\) has conformal weight \(d\). Equation (2) becomes

\[
\boxed{
\mathcal B_{a,b}(z)
-\frac{P_{a,b}(z)}{(1+z)^h}
=\frac1{(1+z)^h}
\sum_{q\ge0}z^{h+k+q+1}\mathsf C_q(a,b).
}
\tag{4}
\]

Every coefficient is integral. If \(\zeta(s)\in sR[[s]]\), substitution \(z=\zeta(s)\) is legitimate: each fixed \(s\)-coefficient on the right uses finitely many circles. The same remains true after multiplication by an integral formal scalar series. If \(\zeta\) is rational with a denominator that is a unit at zero, the scalar coefficients on the left of (4) are rational functions with that property.

No primarity is needed for (1)–(4). In particular, the finite output list can include actual nonprimary mixed products; there is no passage to a rational primary decomposition.

## Two primary fields with one coordinate insertion

There is a more explicit comparison with the [primary coordinate kernel](primary-coordinate-zhu-return.md). Let \(a,b\) now be actual primaries of weights \(h,k>0\), and let

\[
Z_g=U(g)\mathbf1,\qquad
\lambda=-g(-1),\qquad
K_g(z)=\frac{g'(z)}{g(z)-g(-1)}.
\tag{5}
\]

Primary covariance and translation give

\[
Y(a,z)Y(b,w)Z_g
=U(g)g'(z)^h g'(w)^k
e^{g(w)T}Y(a,g(z)-g(w))b.
\tag{6}
\]

For a homogeneous coefficient \(c\in A_d\), the full first-jet transport and the Hasse relation imply

\[
[U(g)e^{vT}c]=(\lambda+v)^{-d}[Z_g*c].
\tag{7}
\]

Apply (7) to every actual coefficient \(a_n b\) in (6), and use (2) with
\(\xi=(g(z)-g(w))/(\lambda+g(w))\). The result is the finite mixed formula

\[
\boxed{
[Y(a,z)Y(b,w)Z_g]
=K_g(z)^hK_g(w)^k
\sum_{j=0}^{h+k}
\left(
\frac{g(w)-g(-1)}{g(z)-g(w)}
\right)^j
[Z_g*A_j(a,b)].
}
\tag{8}
\]

The expansion is the usual iterated Laurent expansion with \(z\) outside \(w\), followed coefficientwise in the nilpotent coordinate parameters. At each parameter order, the coordinate substitutions have bounded negative Laurent order. The increasing powers in the circle tail of (2) then ensure finite extraction of every coefficient.

If \(a_{h+k-1}b=\epsilon\mathbf1\), the \(j=h+k\) term in (8) is the actual vacuum contraction \(\epsilon Z_g\). It has not been obtained by projecting the other outputs away. Nevertheless all terms still have the common coordinate multiplier \(Z_g\), whose constant parameter coefficient is the identity. Transporting a fixed mixed relation by this formula therefore does not itself produce an annihilating polynomial for \(Z_g\).

The useful additional input below realizes the coordinate family by a bounded list of mixed fields with fixed labels. It supplies information that is absent from (8).

## Finite realization hypothesis

Assume the selected model has the finite binomial spanning data used in the [finite-envelope theorem](finite-mixed-zhu-envelope.md): finitely many actual representatives span \(A/O\) over the coordinate binomial algebra, with the actual finite multiplication and source-circle expansions required there. The selected rescaled coordinate hulls have the established finite binomial span. This assumption is not inferred for arbitrary maximal orders.

Choose one of the actual coordinate families

\[
\mathcal Z(s)=Z(s)
=U\bigl(z+s(z^{-1}+z^{-2})\bigr)\mathbf1,
\quad\text{or}\quad
\mathcal Z(s)=Q(\kappa s^2)
=U(z+\kappa s^2/z)\mathbf1,
\qquad \kappa\in R^\times.
\tag{9}
\]

The additional finite data are:

* A finite list of fixed actual homogeneous positive-weight pairs \(a_\nu,b_\nu\in A\).
* Integral scalar series \(r_\nu(s)\) and \(\zeta_\nu(s)\), with \(\zeta_\nu(s)\in sR[[s]]\), given by finite formulas.
* A unit \(c\in R^\times\) and a uniform actual relation

\[
\boxed{
c\,\mathcal Z(s)
-\sum_\nu r_\nu(s)\mathcal B_{a_\nu,b_\nu}(\zeta_\nu(s))
\in O[[s]]+\pi A[[s]].
}
\tag{10}
\]

The relation in (10) must come with a finite uniform circle or Hasse witness. An equality of actual state series is a stronger sufficient input. The fixed labels in (10) cannot stand for an unspecified infinite family of coordinate coefficients.

Write \(a_{\nu,h_\nu+k_\nu-1}b_\nu=\epsilon_\nu\mathbf1\). The physical vacuum augmentation of (10) gives the necessary scalar check

\[
\overline c=\sum_\nu\overline r_\nu(s)\,\overline\epsilon_\nu.
\tag{10a}
\]

In particular, at least one displayed mixed contraction is a unit. Generic nondegeneracy of the pairing does not provide this normalization in an arbitrary selected order.

Finally, require the finitely many scalar functions

\[
f_{\nu,j}(s)
=c^{-1}r_\nu(s)
\frac{\zeta_\nu(s)^{h_\nu+k_\nu-j}}
     {(1+\zeta_\nu(s))^{h_\nu}},
\qquad 0\le j\le h_\nu+k_\nu,
\tag{11}
\]

to belong to a supplied finite free commutative scalar algebra \(T\) over

\[
B=R[s,D(s)^{-1}],\qquad D(0)\in R^\times.
\tag{12}
\]

The algebra \(T\) has a specified basis containing \(1\), a specified multiplication table over \(B\), and an evaluation homomorphism \(T\to R[[s]]\) realizing these scalar functions. For rational \(r_\nu,\zeta_\nu\) regular at zero with unit denominators, one may take \(T=B\), after adjoining their finitely many denominator factors to \(D\).

Equation (4) converts (10) into

\[
\boxed{
[\mathcal Z(s)]
=\sum_{\nu,j}f_{\nu,j}(s)[A_j(a_\nu,b_\nu)].
}
\tag{13}
\]

This conversion has the explicit additional circle witness in (4). It introduces no new arithmetic denominator.

## Finite matrix consequence

**Theorem.** Under the finite realization hypothesis, the actual fixed family \(Z(t)\) admits a primitive whole-series polynomial relation and a finite rational-parameter matrix closure containing the vacuum, at both two and three.

First apply the finite-envelope theorem to the finite actual output list in (13). It gives a finite \(R\)-module \(\mathcal D\subseteq A/O\), containing the vacuum and those outputs, closed under the descended state product. Choose actual spanning representatives

\[
d_0=\mathbf1,\ d_1,\ldots,d_{m-1}\in A
\tag{14}
\]

and retain its finite multiplication table with actual circle witnesses. Independence is unnecessary, and no associativity of the entire target presentation is invoked.

Let \(\theta_0=1,\theta_1,\ldots,\theta_{\ell-1}\) be the supplied basis of \(T\). The actual formal families

\[
W_{\alpha i}(s)=\theta_\alpha(s)d_i
\tag{15}
\]

include the literal vacuum \(W_{00}=\mathbf1\). Use (13), the finite table of \(\mathcal D\), and the finite table of \(T\) to express

\[
\mathcal Z(s)*W_{\alpha i}(s)
\equiv
\sum_{\beta,j}M_{\alpha i,\beta j}(s)W_{\beta j}(s)
\pmod{O[[s]]+\pi A[[s]]},
\qquad M(s)\in\operatorname{Mat}_{\ell m}(B).
\tag{16}
\]

This is an explicit finite construction. Its witnesses consist of (10), the circle family (4), the finite envelope table, and the integral circle-ideal formulas for multiplying those relations. Algebraic scalar coefficients only enlarge the carrier by restriction of scalars.

Choose \(E(s)\in R[s]\), \(E(0)\in R^\times\), such that \(E(s)M(s)\) is polynomial. The [coordinate operator theorem](coordinate-stabilizer-zhu.md#rational-parameter-matrix) and its adjugate argument give

\[
F(s,\mathcal Z(s))\in O[[s]]+\pi A[[s]],
\qquad
F(s,Y)=\det(E(s)YI-E(s)M(s)).
\tag{17}
\]

The leading coefficient in \(Y\) is \(E(s)^{\ell m}\); it is a formal unit. In particular \(F\) is primitive modulo \(\pi\). All powers in (17) are the explicitly iterated coordinate multiplier, whose binomial action is already proved.

If \(\mathcal Z(s)=Z(s)\), (16) is the required matrix directly. The second option in (9) is handled next.

## Square parameter without division by two

Suppose (17) holds with \(\mathcal Z(s)=Q(\kappa s^2)\). Form

\[
F(s,Y)F(-s,Y)=G(s^2,Y),
\qquad G(u,Y)\in R[u,Y].
\tag{18}
\]

The odd powers cancel by pairing terms in the product; defining \(G\) uses no averaging and no factor \(1/2\). Applying the coordinate operator polynomial \(F(-s,\mathcal Z(s))\) to the relation in (17) gives

\[
G(s^2,Q(\kappa s^2))
\in O[[s]]+\pi A[[s]].
\tag{19}
\]

Extracting the even coefficients yields the corresponding relation for \(G(u,Q(\kappa u))\). Substitute \(u=-\kappa^{-1}t\) and use the integral universal identity \([Q(-t)]=[Z(t)]\). This proves

\[
\boxed{
\widetilde F(t,Z(t))\in O[[t]]+\pi A[[t]],
\qquad
\widetilde F(t,Y)=G(-\kappa^{-1}t,Y).
}
\tag{20}
\]

The product of two nonzero reductions in \(k_R[s,Y]\) is nonzero, including at \(p=2\); the even-coefficient substitution is injective. Hence \(\widetilde F\) remains primitive. Its leading coefficient has unit constant term \(E(0)^{2\ell m}\).

Divide by that leading coefficient in the ring obtained by inverting this polynomial, which is permitted because its constant term is a unit. The companion matrix on

\[
\mathbf1,\ Z(t),\ Z(t)^{*2},\ldots,
Z(t)^{*(\deg_Y\widetilde F-1)}
\tag{21}
\]

is therefore a finite rational-parameter closure of the required form. It uses actual coordinate state families and the uniform witness already constructed in (19)–(20).

The unit condition on \(\kappa\) is substantive. If \(\kappa\in\pi R\), then \(Q(\kappa s^2)\equiv\mathbf1\pmod\pi\), and a relation for it need not constrain any positive coordinate coefficient. Substitution by \(\kappa^{-1}\) would lose the claimed integral primitivity.

## Scalar type and effective bound

In the rational case \(T=B\), choose a common denominator \(D\) for the functions in (11), and let \(N\) bound the degrees of their numerators after reduction. The entries of the resulting matrix in (16) have degree at infinity at most

\[
B_0=N-\deg\overline D.
\tag{22}
\]

Consequently the [matrix-cycle bound](coordinate-stabilizer-zhu.md#degree-bound-from-a-matrix-cycle) gives an absolute residual bottom bound

\[
h_{\mathrm{bottom}}\le B_0
\quad\text{for a realization of }Z(s),
\qquad
h_{\mathrm{bottom}}\le\left\lfloor B_0/2\right\rfloor
\quad\text{for a realization of }Q(\kappa s^2).
\tag{23}
\]

The second bound follows directly from the degree \(2h_{\mathrm{bottom}}\) of \((1-\overline\kappa s^2)^{h_{\mathrm{bottom}}}\); it need not wait for the possibly larger companion matrix in (21). The sharper cycle mean may replace the entry bound \(B_0\). A valid closure contains the physical vacuum, so its corresponding bound cannot be negative.

Rational scalar realization is stronger than arbitrary algebraic scalar realization. The matrix theorem first makes the actual coordinate spectrum finite. For a spectral point \(\lambda\), apply its coordinate idempotent \(e_\lambda\) to (13), and then a \(k_R\)-linear functional on \(e_\lambda(Q_A/\pi Q_A)\) sending the nonzero vector \(e_\lambda\mathbf1=e_\lambda\) to \(1\). This is legitimate even though the mixed labels \(A_j\) need not belong to the coordinate algebra. In the rational case it makes the character a rational linear combination of the scalar functions in (11). Thus \((1+t)^\lambda\) is rational; for the square-parameter version this follows by multiplying a common denominator by its value at \(-s\) and extracting even coefficients. A rational function \(R(x)\) satisfying \(R(xy)=R(x)R(y)\) and \(R(1)=1\) has zeros and poles only at \(0,\infty\), hence is \(x^n\) for an integer \(n\). Thus all such spectral points are integers.

Finite free algebraic coefficient rings also permit rational nonintegral exponents. For example, if \(b>0\) is a unit in \(R\), the branch

\[
u(t)=(1+t)^{a/b},\qquad u(0)=1,
\tag{24}
\]

is integral by the coefficient recursion for \(u^b=(1+t)^a\). It is supplied by the finite free algebra
\(R[t,(1+t)^{-1},u]/(u^b-(1+t)^a)\), with basis \(1,u,\ldots,u^{b-1}\). This is a valid coefficient algebra for (12). It does not authorize fractional state weights, charged circles, or a root with nonunit denominator.

## Arithmetic and charged qualification

The unit \(c\) in (10) cannot be replaced silently by a denominator-clearing conductor. A proved relation for \(\pi^e\mathcal Z(s)\), \(e>0\), only controls a series whose reduction is zero. It does not yield the primitive relation in (17). Any inverse Gram matrix entering a proposed realization must therefore be accounted for in the actual coefficients of (10).

There is a useful necessary check for the stronger single-collision equality of actual states. Suppose \(a,b\in A_h\) are primaries, \(a_{2h-1}b=\epsilon\mathbf1\) with \(\epsilon\in R^\times\), and

\[
Q(\kappa s^2)=\epsilon^{-1}s^{2h}Y(a,s)b
\quad\text{as actual state series}.
\tag{25}
\]

The weight-two coefficient gives
\(a_{2h-3}b=-\kappa\epsilon\omega\).
The primary commutator and \(L_2\omega=12n\mathbf1\) give

\[
L_2(a_{2h-3}b)=h\epsilon\mathbf1,
\qquad
\boxed{\kappa=-\frac{h}{12n}.}
\tag{26}
\]

Thus the proposed parameter scale already has a prescribed valuation. This check retains the whole weight-two state and uses no Virasoro projection. It applies to the actual equality (25); weight components cannot be extracted from an arbitrary relation modulo the inhomogeneous module \(O\).

For a permutation-twist or other charged realization, the fields need not be fields of states in \(A\). Then the expressions called circles in (1) are not automatically defining relations of \(O^{\mathrm{pres}}_0(A)\). Such a realization additionally needs an actual integral return of the full charged remainder to this relation module. Integrality of opposite charged products alone is insufficient.

The available [permutation top lattice](permutation-top-lattice.md) and [charged conductor record](charged-necklace-conductor.md) retain precisely this distinction: the canonical top data do not supply a universal integral full two-point realization, and a nonperfect seed leaves selected returns into a discriminant quotient. No omitted charged circle witness or inverse-Gram conductor is assumed in the theorem here.

## Scope and verification

The proved advance is a finite mixed-field-to-matrix construction with explicit circle tails, actual output labels, an algebraic-coefficient option, and a division-free square-parameter transfer. The selected model still has to supply (10), its unit normalization and parameter scale, and its actual uniform relation witness. Neither generic holomorphicity nor the two-primary covariance identity (8) supplies that input.

The Laurent split (2), the normalized tail (4), the two-primary factors (8), the square-parameter norm and primitivity at two, and the weight-two commutator in (26) were checked directly. Symbolic checks of the new finite Laurent split and the rational prefactor identity agree with these formulas. No unchanged family audit, divisibility scan, rational primary projection, or saturation was performed. The universal Lin–Pei assertion remains unresolved.
