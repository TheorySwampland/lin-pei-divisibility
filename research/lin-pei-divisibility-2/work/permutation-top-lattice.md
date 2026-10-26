# Permutation top lattice

Author derivation, 2026-10-27, batch 40. The [entry](../ENTRY.md) was reread in full. Canonical permutation twisting does preserve a fixed critical seed lattice under the twisted neutral action, when the seed has the required integral coordinate structure. It does not by itself give an integral magnetic extension. There is, however, an actual construction sufficient for the new trace bounds from a self-dual seed form. For a nonperfect form, the exact missing map lands in the neutral discriminant. A finite vacuum-cycle tensor also gives an obstruction to extending a prescribed charged top to any normalized vertex order, independently of intermediate-sector normalizations.

These results separate a sufficient construction from two definite arithmetic dependencies. They do not establish a uniform top conductor for every eligible VOA.

## Canonical top

Fix a characteristic-zero DVR \(\mathcal O\), with fraction field \(K\), uniformizer \(\pi\), and residue characteristic \(p\in\{2,3\}\). Let \(S\subset V_K\) be a normalized graded seed vertex order with finite free weight spaces and integral invariant form. In this note, full coordinate stability includes the supplied divided positive and negative coordinate operators, and their coefficientwise covariance identities. A plain mode-closed integral form without this coordinate structure is not enough for the construction below.

Let \(m>\max(2n,3)\) be prime, and make the finite unramified scalar extension needed to contain \(\zeta_m\). When a larger field is needed for actual full-extension products, compare its valuations using the fixed seed normalization \(v(p)=1\). Put

\[
T=S^{\otimes m},\qquad U_{\mathcal O}=T^{C_m},\qquad
h=nm,\qquad N=2h,\qquad P^\pm=U_{\pm1,0}.
\tag{1}
\]

The permutation-twisted module is the underlying seed vector space, with

\[
L_0^{\rm tw}=\frac{L_0^V}{m}+n\left(m-\frac1m\right).
\tag{2}
\]

Its charge-zero constituent has the canonical lattice

\[
M^+_{h+i}=S_{n+mi},\qquad i\ge0,
\qquad L=M^+_h=S_n.
\tag{3}
\]

Thus this top is literally a fixed seed lattice in the canonical twisted module, for every \(m\). An embedding of that module into the fixed magnetic extension still has a scalar normalization; the full-extension test below retains that choice. The fractional coordinate transformation in [Barron–Dong–Mason, §2 and Theorem 3.9](https://arxiv.org/html/math/9803118#S2) is the representation of the formal coordinate

\[
f_m(x)=\frac{(1+x)^m-1}{m}.
\tag{4}
\]

Both \(f_m\) and its inverse lie in \(x\mathcal O[[x]]\), with unit linear coefficient. Consequently the apparent denominators in its exponential Virasoro presentation do not cost a conductor on a fully coordinate-stable seed order. The factor \(m^{-L_0}\) is also a unit on each seed grade.

For completeness, this controls tensor states as well as the one-factor generators. Their twisted matrix coefficients are seed matrix coefficients at the distinct points \(\zeta_m^j z^{1/m}\), with the coordinate operators retained. Multiply by the ordinary locality denominators before making this substitution. All resulting coefficients are integral, and every difference \(\zeta_m^j-\zeta_m^k\), \(j\ne k\), is a unit because \(p\nmid m\). Dividing back therefore preserves coefficientwise integrality. Equivalently, twisted reconstruction uses generalized binomial coefficients with upper argument in \(\mathbb Z[1/m]\), which are integral at \(p\).

The divided translation on this module is the representation of

\[
w\longmapsto(w^m+t)^{1/m},\qquad
e^{tL_{-1}^{\rm tw}}=e^{(t/m)L_{-m}^{V}}.
\tag{5}
\]

Its integrality uses the stated negative-coordinate premise on \(S\). Integrality of the positive formal coordinate (4) alone would not prove (5). The same observation applies to the positive divided operators needed for contragredient duality.

## Integral three-sector construction

Assume in this section that the seed form is self-dual in every weight:

\[
S=S^\#,
\qquad S^\#_j=\{x\in V_j:B_V(x,S_j)\subseteq\mathcal O\}.
\tag{6}
\]

Then \(T\) is self-dual. The cyclic average
\(e=m^{-1}\sum_{g\in C_m}g\) is a self-adjoint integral idempotent, so its image \(U_{\mathcal O}\) is an orthogonal direct summand and is self-dual. The physical reflection \(r_0\) preserves this order.

Take \(M^+\) from (3), and let \(M^-\) be its actual graded \(\mathcal O\)-dual with the contragredient \(U_{\mathcal O}\)-action. This dual action and its coordinate distributions are integral. Over \(K\), the module is \(P^-\). Embed it in the fixed magnetic extension by the unique normalization for which the extension pairing is the literal evaluation pairing

\[
B:M^+\otimes M^-\longrightarrow\mathcal O.
\tag{7}
\]

This specifies actual lattices in the existing complex sectors. It constructs no different vertex product.

The modes of a charged lattice state on the neutral order are integral. Indeed, skew symmetry writes them using the integral neutral module action and the divided translations (5):

\[
Y(u,z)b=e^{zL_{-1}}Y(b,-z)u,
\qquad u\in M^\pm,\ b\in U_{\mathcal O}.
\tag{8}
\]

For the opposite map, let \(v\in M^-_h\), \(w\in M^+\), and \(b\in U_{\mathcal O}\) have the matching weights. Since \(v\) is primary, actual adjointness gives

\[
B(b,v_r w)=(-1)^h B(v_{2h-r-2}b,w)\in\mathcal O.
\tag{9}
\]

The right side is integral by (7)–(8). Self-duality of \(U_{\mathcal O}\) then gives

\[
v_r w\in U_{\mathcal O}.
\tag{10}
\]

The opposite orientation has the same proof. Thus the actual neutral-to-charged and charged-to-neutral maps needed in the [two-mode trace identity](charged-positive-level-reciprocity.md#actual-trace-of-two-charged-modes) preserve these lattices at every grade. No product \(P^+P^+\to P^{+2}\) was used.

Choose a basis \(u_k\) of the fixed top \(L=S_n\), and its literal dual basis \(v^j\in M^-_h\). With mode indices \(r=N-a+i-1\), \(s=a-i-1\), the two operators

\[
r_0^\epsilon(v^j)_r(u_k)_s
\in\operatorname{End}_{\mathcal O}((U_{\mathcal O})_a),
\qquad\epsilon=0,1,
\tag{11}
\]

are integral. Their traces prove

\[
\boxed{
\mathcal C_{a,i},\mathcal R_{a,i}
\in\operatorname{End}_{\mathcal O}(S_n)
\quad\text{for every }a,i,m,
\qquad E_0/m\in\mathcal O.
}
\tag{12}
\]

This has zero top-pairing cost and is uniform in \(m\). The reflection lift is used over \(K\) to identify the original reflected kernels with their twined traces; it need not preserve the two chosen charged lattices. The reflection occurring in (11) acts only on the integral neutral lattice. In particular, (12) is a construction under the weaker sufficient lattice premise of the trace theorem, not a claim that a full dihedrally stable magnetic vertex order has been constructed with this top.

Self-duality of a fully coordinate-stable seed order has not been established for the complete target class. Equation (12) supplies an actual sufficient construction, not that missing universal hypothesis. It also supplies integrality only, not the further factors required for Lin–Pei divisibility.

## Nonperfect seed

Retain the coordinate-stable order \(S\) but drop (6). The same construction still gives the fixed top \(S_n\), its literal charged dual, and integral creation maps. Equation (9) now proves only

\[
v_rM^+\subseteq U_{\mathcal O}^\#,
\qquad
\boxed{
U_{\mathcal O}^\#=
\bigl((S^\#)^{\otimes m}\bigr)^{C_m}.
}
\tag{13}
\]

The equality follows from the self-adjoint projector \(e\): the dual of its image inside the invariant generic subspace is the invariant part of the tensor dual. It does not require a perfect seed pairing.

Here is the exact missing selected map, for actual top states \(u\in L\), \(v\in L^\vee\):

\[
\boxed{
\varepsilon^{(m)}_{a,i}(v,u):
(U_{\mathcal O})_a
\xrightarrow{\ u_s\ }M^+_{h+i}
\xrightarrow{\ v_r\ }(U_{\mathcal O}^\#)_a
\longrightarrow
(U_{\mathcal O}^\#/U_{\mathcal O})_a.
}
\tag{14}
\]

Vanishing of (14) makes the original trace operator integral. More generally, a common annihilator \(\pi^{D_m}\) of these images gives

\[
\pi^{D_m}\mathcal C_{a,i},\qquad
\pi^{D_m}\mathcal R_{a,i}\in\operatorname{End}_{\mathcal O}(L)
\tag{15}
\]

for the indicated indices. For the original defect, only the finite ranges \(a,i\le2h\), together with \(i=0,a\le4h\), are needed. A common \(D_m\) for those ranges gives \(\pi^{2D_m}E_0/m\in\mathcal O\). This is an explicit actual return in a specified discriminant quotient; no extra charged multiplication normalization is hidden in its definition.

The ambient discriminant can genuinely grow with \(m\). Suppose \(x\in S_j^\#\) has exact denominator \(d>0\), so \(y=\pi^d x\) is primitive in \(S_j\). Then

\[
x^{\otimes m}=\pi^{-md}y^{\otimes m}
\in(U_{\mathcal O}^\#)_{mj},
\qquad
\operatorname{ord}_{U_{\mathcal O}}(x^{\otimes m})=md.
\tag{16}
\]

The tensor \(y^{\otimes m}\) is cyclically invariant and primitive in \(S^{\otimes m}\), hence also primitive in \(U_{\mathcal O}\). This proves the exact denominator in (16). When \(j\le4n\), the weight \(mj\) already lies in the neutral range used by the original defect. If the seed has a global bound \(\pi^dS^\#\subseteq S\), tensoring gives the ambient upper bound \(\pi^{md}U_{\mathcal O}^\#\subseteq U_{\mathcal O}\); (16) shows that this linear bound is sharp whenever that seed exponent is attained.

It is not proved that the selected images (14) meet the directions (16). Consequently (16) is not a lower bound on the new top conductor or on the selected trace conductor. It does prove that replacing the neutral order by its full dual is not a uniform zero-cost construction. A uniform bound from a nonperfect seed must control the selected returns (14), instead of invoking \(m\in\mathcal O^\times\) to suppress the tensor discriminant.

## Vacuum cycle obstruction

There is also a definite obstruction to a *full* magnetic vertex order with a prescribed top. Fix an embedding of the canonical lattice \(L=S_n\) into \(P^+_h\) once, including its scalar normalization. For \(m\) such top states, consider the actual vacuum function

\[
\Psi_m(u_1,\ldots,u_m;z_1,\ldots,z_m)
=B\bigl(\mathbf1,
Y(u_1,z_1)\cdots Y(u_m,z_m)\mathbf1\bigr).
\tag{17}
\]

The total charge is zero. Each collision pole has order at most \(2h\), by the nonnegative grading. Therefore

\[
Q_m=\prod_{r<s}(z_r-z_s)^{2h}\Psi_m
\tag{18}
\]

is a polynomial, homogeneous of total degree \(hm(m-2)\). Taking a fixed finite basis of \(L\), let \(\mathfrak p_m(L)\subset K\) be the fractional ideal generated by all coefficients of (18) on basis tuples. It is a finite, actual tensor invariant of the specified top and the fixed extension product. It is equivalently the ideal generated by all vacuum coefficients of the iterated modes in (17): both multiplication by (18)'s denominator and its expansion in an ordered Laurent region use integer coefficients.

Any normalized vertex order containing this prescribed top must satisfy

\[
\boxed{\mathfrak p_m(L)\subseteq\mathcal O.}
\tag{19}
\]

This follows by applying its integral modes successively and then reading the vacuum coefficient. It is independent of the choices of lattices in all intermediate charged sectors. If the ideal is nonzero and \(v_\pi(\mathfrak p_m(L))=\nu_m\), a homothetic replacement obeys

\[
\mathfrak p_m(\pi^sL)=\pi^{ms}\mathfrak p_m(L),
\qquad
\boxed{ms+\nu_m\ge0}
\tag{20}
\]

whenever that replacement extends to a normalized vertex order. Thus a negative \(\nu_m\) cannot be corrected solely by rescaling intermediate charge sectors while keeping the given top fixed. On an integral reflection-stable top model, shrinking both opposite tops by \(\pi^s\) multiplies the Gram matrix by \(\pi^{2s}\), and increases its inverse-pairing conductor by \(2s\). Changing the reflection lift by a grading character does not change (17), since its \(m\) scalar factors multiply to one.

Under the [permutation-cover correspondence](charged-sewing-reduction.md#cover-and-genus-threshold), (17) is a seed conformal block with \(m\) full-cycle branch marks, all of flux \(1\). Its connected cover has

\[
g=\frac{(m-1)(m-2)}2.
\tag{21}
\]

Thus (19) is a specific higher-sewing period condition, with an explicit finite coefficient ideal and a measurable normalization cost. The first nonopposite charged product already uses the three-mark cover of genus \((m-1)/2\); the closed cycle (17) removes the possibility of hiding its eventual normalization cost in an unobserved intermediate lattice. No negative valuation or unbounded growth of \(\nu_m\) is asserted here.

## Source scope

[Carnahan, Proposition 2.40](https://arxiv.org/html/1710.00737#S2.SS3) glues compatible supplied self-dual forms on generating abelian intertwining subalgebras. [Proposition 2.48](https://arxiv.org/html/1710.00737#S2.SS5) assumes forms of both the original VOA and its cyclic orbifold. These results do not construct the required magnetic form from the electric tensor seed alone; in this application that would require supplying the missing side of the hypothesis.

The uniform conclusion currently proved is (12) under a self-dual coordinate-stable seed form. For a general supplied seed order, (14) records the exact extra selected-return cost, while (19) is a necessary condition for a full extension with the prescribed top. Canonical tame twisting establishes the fixed top and the neutral action; it does not establish either missing arithmetic assertion universally.
