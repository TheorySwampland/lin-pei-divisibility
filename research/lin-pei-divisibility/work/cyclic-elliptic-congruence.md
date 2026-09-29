# Cyclic elliptic congruence

The full [entry](../ENTRY.md), [fixed problem](../input/problem.md), and current checkpoint were read. The Markdown style skill is applied. This note replaces the small-prime restriction on the internal prime-component congruences by an argument using integral twisted-trace values at elliptic points. It does not prove the missing component when the cyclic order is divisible by the same prime.

## Result

Let \(V\) satisfy the fixed VOA hypotheses, with central charge \(24n\), and let \(g\) have finite order \(N\) and type zero. Assume the canonical cyclic orbifold \(W=V^{\operatorname{orb}(g)}\) is an actual VOA in the same class, with the usual compatible type-zero sector normalization. Positivity of every nonvacuum fixed-point module is a sufficient hypothesis for this existence statement. Write

\[
d=\dim V_n,\qquad d'=\dim W_n.
\]

Then

\[
\boxed{N\text{ odd}\quad\Longrightarrow\quad Nd'\equiv d\pmod4,}
\tag{1}
\]

and

\[
\boxed{3\nmid N\quad\Longrightarrow\quad Nd'\equiv d\pmod3.}
\tag{2}
\]

Since \(N\) is a unit modulo the relevant modulus, each congruence preserves the corresponding Lin–Pei prime component in both directions. In particular, if \(\gcd(N,6)=1\),

\[
\boxed{Nd'\equiv d\pmod{12},\qquad
12\mid nd'\ \Longleftrightarrow\ 12\mid nd.}
\tag{3}
\]

There is no restriction to prime order or to modular curves of genus zero. The earlier [small-prime congruences](involution-route.md) remain valid, including their stronger modulus eight where proved. The result here supplies precisely the factors four and three needed for Lin–Pei.

## Integral twisted traces

Use the canonical irreducible fixed-point modules \(X_{ab}\), with \(a,b\in\mathbb Z/N\mathbb Z\), and put \(\chi_{ab}=\operatorname{ch}X_{ab}\). Type zero gives fusion labels \(\mathbb Z_N^2\), conformal-weight form \(ab/N\), and the Fourier \(S\)-matrix. These are [van Ekeren–Möller–Scheithauer, Theorem 5.13](https://arxiv.org/html/1507.08142v3#S5); their Theorem 5.16 supplies the actual extension under the stated positivity hypothesis.

Let \(\zeta_N=e^{2\pi i/N}\), and define the twisted traces

\[
T_{ab}=\sum_{r\bmod N}\zeta_N^{br}\chi_{ar}.
\tag{4}
\]

Thus \(T_{00}=Z_V\), and canonical projection gives

\[
N Z_W=\sum_{a,b\bmod N}T_{ab}.
\tag{5}
\]

The trace functions are holomorphic on the upper half-plane. Their Laurent expansions belong to \(\mathbb Z[\zeta_N]((q^{1/N}))\): each coefficient in (4) is a finite sum of dimensions times roots of unity, and the exponents follow from the conformal-weight form. They have only finite-order poles at the cusps.

The same \(S\)-matrix and the scalar \(T\)-factor \(e^{-2\pi i c/24}=1\) give the exact transformations

\[
T_{ab}(-1/\tau)=T_{b,-a}(\tau),\qquad
T_{ab}(\tau+1)=T_{a,a+b}(\tau).
\tag{6}
\]

For example, substituting the finite Fourier formula for \(\chi_{ar}(-1/\tau)\) into (4) sums the root-of-unity character to \(N\) when its first label is \(b\), and to zero otherwise. The surviving expression is \(T_{b,-a}\). No unexamined phase or extra factor \(1/N\) remains in (6). The full modular group therefore permutes the finite family of traces, and all transformed cusp expansions retain algebraic-integer coefficients.

## A monic polynomial lemma

Let \(f_1,\ldots,f_m\) be a finite family of functions holomorphic on the upper half-plane, permuted by the weight-zero action of \(\mathrm{SL}_2(\mathbb Z)\). Suppose each has a Laurent expansion in a common fractional power of \(q\), with coefficients in the ring of integers \(\mathcal O\) of a number field and only finitely many negative powers. Then each \(f_i\) is integral over \(\mathcal O[j]\).

Indeed, form

\[
F(X,\tau)=\prod_{i=1}^m(X-f_i(\tau)).
\tag{7}
\]

Every coefficient is a scalar modular function, holomorphic away from the cusp. It is consequently a polynomial in \(j\). Its Laurent expansion has coefficients in \(\mathcal O\): products of the fractional Laurent series are well defined coefficient by coefficient, and invariance under \(\tau\mapsto\tau+1\) removes all nonintegral exponents. To show the polynomial coefficients belong to \(\mathcal O\), subtract its leading Laurent coefficient times the corresponding power of \(j=q^{-1}+744+\cdots\). This preserves integrality of the Laurent series and lowers the pole order. Induction ends with an integral constant. Thus

\[
F(X,\tau)\in\mathcal O[j(\tau)][X]
\]

and it is monic in \(X\). This proves the lemma without an integral-model assumption or any division by the index of a congruence subgroup. Repeated functions in the family cause no problem.

Apply this to all \(N^2\) functions in (4), with \(\mathcal O=\mathbb Z[\zeta_N]\). If \(j(\tau_0)\) is an algebraic integer, every \(T_{ab}(\tau_0)\) satisfies the specialized monic polynomial with algebraic-integer coefficients, and hence is an algebraic integer. In particular,

\[
\boxed{T_{ab}(\mathrm i),\ T_{ab}(\rho)
\text{ are algebraic integers},\qquad
\rho=\frac{-1+\sqrt{-3}}2,\quad
j(\mathrm i)=1728,\quad j(\rho)=0.}
\tag{8}
\]

The monic polynomial can have much smaller degree after removing duplicate functions, but no such reduction is needed.

## The order-four elliptic point

At \(\tau=\mathrm i\), equation (6) makes the values constant on label orbits under

\[
S:(a,b)\longmapsto(b,-a),\qquad S^2(a,b)=(-a,-b).
\]

Suppose \(N\) is odd. A label fixed by \(S^2\) satisfies \(2a=2b=0\), hence is zero. Every nonzero orbit therefore has exactly four elements. Evaluating (5), and removing its zero label, gives

\[
N P_W(1728)-P_V(1728)
=4\sum_{\mathcal O_S\ne\{0\}}T_{a_{\mathcal O_S},b_{\mathcal O_S}}(\mathrm i),
\tag{9}
\]

where \(Z_V=P_V(j)\), \(Z_W=P_W(j)\), and the sum uses one representative per orbit. Its right side is four times an algebraic integer by (8). Its left side is a rational integer. Since a rational algebraic integer is an integer, the left side is divisible by four in \(\mathbb Z\).

Both character polynomials have integer coefficients, so \(P(1728)\equiv P(0)\pmod4\). The reviewed [constant coefficient congruence](modular-route.md), \(\operatorname{CT}P(j)\equiv P(0)\pmod{24}\), now gives (1).

## The order-six elliptic point

The matrix \(A=ST\) fixes \(\rho\) and acts on labels by

\[
A:(a,b)\longmapsto(b,b-a),\qquad A^3=-I.
\]

Its possible orbit lengths divide six. If a label is fixed by \(A^2\), then

\[
(b-a,-a)=(a,b),
\]

which implies \(b=-a\) and \(3a=0\). When \(3\nmid N\), only the zero label is fixed by \(A^2\). Thus every nonzero label orbit has length three or six; length one is excluded as well. Equivalently, \(\det(A-I)=1\) and \(\det(A^2-I)=3\).

Equation (6) makes the corresponding trace values equal at \(\rho\). By (5) and (8),

\[
N P_W(0)-P_V(0)
=\sum_{\mathcal O_A\ne\{0\}}|\mathcal O_A|
 T_{a_{\mathcal O_A},b_{\mathcal O_A}}(\rho)
\in3\overline{\mathbb Z}\cap\mathbb Z=3\mathbb Z.
\tag{10}
\]

The same polynomial-constant congruence proves (2). If \(N\) is also odd, these orbits all have length six, but the factor three is all that is needed here.

## Lattice consequence

Let \(L\) be positive definite even unimodular of rank \(24n\), and let \(g\) be any actual type-zero automorphism of \(V_L\) of order \(N\). Then

\[
\boxed{
\bigl(v_2(N)\le2\ \text{or}\ 4\mid n\bigr)
\quad\text{and}\quad
\bigl(v_3(N)\le1\ \text{or}\ 3\mid n\bigr)
\quad\Longrightarrow\quad
12\mid n\dim V_L^{\operatorname{orb}(g)}{}_n.
}
\tag{11}
\]

In particular every lattice order \(N\) with \(v_2(N)\le2\) and \(v_3(N)\le1\) is covered, with unrestricted powers of every other prime. This strictly extends the earlier mixed-order and power-of-five family.

To prove (11), use the [canonical cyclic factor lemma](lattice-mixed-order.md#canonical-cyclic-factor), retaining its specific quotient automorphism. If \(4\nmid n\), put \(a=v_2(N)\le2\). The subgroup of order \(2^a\) has lattice input. Its canonical orbifold \(U\) satisfies \(4\mid n\dim U_n\) by the lattice theorem for order one, two, or four. Its residual quotient has odd order \(m=N/2^a\), so (1) gives \(4\mid n\dim W_n\). If \(4\mid n\), this component is automatic.

Similarly, if \(3\nmid n\), put \(b=v_3(N)\le1\). The subgroup of order \(3^b\) has lattice input and supplies \(3\mid\dim U_n\) by the lattice or prime-order theorem. Its residual order \(m=N/3^b\) is prime to three, so (2) gives \(3\mid\dim W_n\). If \(3\mid n\), the component is automatic. Combining the two components proves (11).

All powers of an actual type-zero lattice action have positive nonvacuum sectors, as checked in the cyclic factor lemma. That lemma also establishes the actual intermediate extensions and quotient phases, without treating a nonlattice intermediate as a lattice VOA. Rational shifts and lift-doubling cancellation are included through the existing lattice theorems.

More generally, the same argument reduces the lattice problem at every order to its prime-power components: sufficient two-primary control for the subgroup of order \(2^{v_2(N)}\), and sufficient three-primary control for the subgroup of order \(3^{v_3(N)}\), transfer separately to the full cyclic orbifold. This does not solve those remaining prime-power problems.

## Boundary and check

When \(N\) is even, nonzero two-torsion labels can have shorter \(S\)-orbits. When \(3\mid N\), nonzero three-torsion labels can have \(A\)-orbit length two. The proof deliberately retains these exclusions. It does not supply the missing order-eight parity or the general order-nine three-primary condition, and it does not construct a violating VOA from those shorter orbits.

The [finite orbit check](cyclic_elliptic_check.py) verifies both elliptic cycle decompositions for every order from one through 128, including composite orders and both excluded prime-power boundaries. Run it with `uv run research/lin-pei-divisibility/work/cyclic_elliptic_check.py`. The proof for arbitrary order is the explicit fixed-label calculation above, not an extrapolation from these finite counts.

## Review

Independent arithmetic and modular reviewers passed the complete proposed argument, including exact type-zero modular phases, integral Laurent coefficients, monic polynomial integrality, elliptic orbit lengths, and passage back to ordinary integer congruences. The modular reviewer then passed the assembled note through (10), its full-family polynomial proof, and its boundary statement. The arithmetic reviewer passed the full assembled note, including the separate canonical towers in (11) and every scope boundary. No correction was required.
