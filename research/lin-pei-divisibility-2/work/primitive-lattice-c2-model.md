# Primitive lattice C2 model

Research date: 2026-10-25. The [entry](../ENTRY.md) and current checkpoint were reread in full. The standard integral vertex algebra of every positive-definite even lattice has a finitely generated **full** \(C_2\)-quotient over \(\mathbb Z\), with an explicit integral spanning set. The proof uses primitive exponential operator products to truncate both complete and elementary symmetric functions. An integral coefficient argument then identifies ordinary Fock multiplication with the quotient product, giving a bounded Schur rectangle in every oscillator direction.

The result gives a better model for the same actual \(V_{E_8^{\oplus3}}\) used in the [minimal-hull countermodel](minimal-coordinate-countermodel.md). It also gives a sufficient condition for an integral extension admitting a finite presentation by standard lattice modules. This is an additional model property; neither its existence for every holomorphic VOA nor Lin–Pei follows.

## Integral input and statement

Let \(\Lambda\) be a positive-definite even lattice with basis \(\alpha_1,\ldots,\alpha_\ell\), and set

\[
d_i=(\alpha_i,\alpha_i)\in2\mathbb Z_{>0}.
\tag{1}
\]

Use the standard integral lattice vertex algebra \(V_{\Lambda,\mathbb Z}\). For \(\alpha\in\Lambda\), write

\[
S_\alpha(t)
=\exp\left(\sum_{n\ge1}\frac{\alpha(-n)}n t^n\right)
=\sum_{n\ge0}h_n(\alpha)t^n,
\qquad
S_{-\alpha}(t)=\sum_{n\ge0}(-1)^n e_n(\alpha)t^n.
\tag{2}
\]

The equality \(S_{-\alpha}(t)=S_\alpha(t)^{-1}\) defines the elementary symmetric functions with the usual sign convention. The standard integral form has the \(\mathbb Z\)-basis

\[
\left\{
\left(\prod_{i=1}^{\ell}s_{\lambda_i}(\alpha_i)\right)e^\gamma:
\lambda_i\text{ a partition},\ \gamma\in\Lambda
\right\}.
\tag{3}
\]

Here the symmetric functions use the power sums \(\alpha_i(-n)\); multiplication in (2)–(3) is ordinary multiplication in the Fock symmetric algebra. This basis, the integral mode closure, and generation by \(e^{\pm\alpha_i}\) are standard lattice input; see Huang–Jing, [*Lattice structure of modular vertex algebras*, §2–3, especially Theorem 3.1](https://arxiv.org/html/2104.05223). The rational expressions in (2) specify integral states and do not authorize division of arbitrary integral states.

Throughout, use the same full negative-product span as in the [coordinate-character theorem](negative-coordinate-c2-character.md):

\[
\mathcal C_2(V)
=\operatorname{span}_{\mathbb Z}
\{a_{-j}b:a,b\in V,\ j\ge2\},
\qquad
R(V)=V/\mathcal C_2(V).
\tag{4}
\]

Integral iterate and skewsymmetry identities make \(R(V)\) a commutative associative algebra under the \((-1)\)-product. The argument does not replace (4) by the span of the \((-2)\)-products alone and does not saturate it.

Define the finite charge set

\[
Q_\Lambda=
\{\gamma\in\Lambda:
|(\alpha_i,\gamma)|\le d_i\text{ for every }i\}.
\tag{5}
\]

**Theorem.** The classes of the states

\[
\left(\prod_{i=1}^{\ell}s_{\lambda_i}(\alpha_i)\right)e^\gamma,
\qquad
\gamma\in Q_\Lambda,\qquad
\lambda_i\subseteq d_i\times d_i,
\tag{6}
\]

span \(R(V_{\Lambda,\mathbb Z})\) over \(\mathbb Z\). In particular, this quotient has at most

\[
|Q_\Lambda|\prod_{i=1}^{\ell}\binom{2d_i}{d_i}
\ \le\
\prod_{i=1}^{\ell}(2d_i+1)\binom{2d_i}{d_i}
\tag{7}
\]

generators. Put

\[
B_\Lambda=
\max_{\gamma\in Q_\Lambda}\frac{(\gamma,\gamma)}2
+\sum_{i=1}^{\ell}d_i^2.
\tag{8}
\]

Every homogeneous state of weight greater than \(B_\Lambda\) lies in \(\mathcal C_2(V_{\Lambda,\mathbb Z})\). All these conclusions survive arbitrary base change, including reduction at every prime.

The proof below is integral. It neither deduces special-fiber finiteness from generic cofiniteness nor imposes an additional relation on the target.

## Fock multiplication in the full quotient

The needed point is that ordinary multiplication by the integral oscillator states in (2) agrees with the quotient product. This needs a coefficient argument because ordinary creation monomials divided by factorials cannot be handled by an ordinary-translation argument in small characteristic.

Write \(T^{(r)}v=v_{-r-1}\mathbf1\) for divided translation. Let

\[
\mathscr B(\mathbf u)
=\left(\prod_{j=1}^{s}S_{\beta_j}(u_j)\right)e^\gamma,
\qquad \beta_j\in\Lambda,\quad\gamma\in\Lambda.
\tag{9}
\]

Its coefficients span the standard integral form: it suffices to take the \(\beta_j\) from the chosen basis. Normal ordering the Heisenberg exponential gives the exact identity

\[
Y(S_\alpha(t),z)\mathscr B(\mathbf u)
=C(z,t,\mathbf u,\gamma)
\bigl(E(z)S_\alpha(t)\bigr)\mathscr B(\mathbf u),
\qquad
E(z)=\sum_{r\ge0}z^rT^{(r)},
\tag{10}
\]

where the product on the right after the scalar \(C\) is ordinary Fock multiplication, and

\[
C(z,t,\mathbf u,\gamma)
=\left(1+\frac tz\right)^{(\alpha,\gamma)}
\prod_{j=1}^{s}
\left(
\frac{(z+t-u_j)z}{(z+t)(z-u_j)}
\right)^{(\alpha,\beta_j)}.
\tag{11}
\]

For completeness, the creation part of the field in (10) is

\[
E(z)S_\alpha(t)
=\exp\left(
\sum_{n\ge1}\frac{\alpha(-n)}n
\bigl((z+t)^n-z^n\bigr)
\right).
\tag{12}
\]

The zero mode gives the first factor of (11). Commuting the annihilation part across \(S_{\beta_j}(u_j)\) gives the corresponding factor in its product. This derives (10) over \(\mathbb Q\). Both sides have integral coefficients: (12) is the divided-translation series of integral states, and all exponents in (11) are integers.

Expand (11) at \(z=\infty\), with \(t,\mathbf u\) formal. Its constant term is \(1\). Every other monomial has positive \(t\)-degree and strictly negative \(z\)-degree. More precisely it has the form

\[
c\,t^a\mathbf u^{\boldsymbol\delta}z^{-j},
\qquad
c\in\mathbb Z,\quad
a\ge1,\quad
\boldsymbol\delta\ge0,\quad
j=a+|\boldsymbol\delta|\ge1.
\tag{13}
\]

This follows directly from the factors in (11): each becomes \(1\) at \(t=0\), and each is homogeneous of total degree zero in \(z,t,\mathbf u\). Negative integral exponents have integral binomial expansions. For fixed \(t\)- and \(\mathbf u\)-degrees, only finitely many terms in (13) contribute.

Let \(B\) be a coefficient of (9). Taking the coefficient of \(t^n z^r\), together with its specified \(\mathbf u\)-coefficient, in (10) gives

\[
(h_n(\alpha))_{-r-1}B
=\bigl(T^{(r)}h_n(\alpha)\bigr)B
+\sum c\,
\bigl(T^{(r+j)}h_{n-a}(\alpha)\bigr)B',
\tag{14}
\]

where every correction has \(a,j\ge1\), and \(B'\) is another coefficient of (9). The sum is finite and all its coefficients are integers.

Induct on \(n\). For \(n=0\), \(T^{(r)}h_0=0\) when \(r>0\). For \(r\ge1\), the left side of (14) is in \(\mathcal C_2(V)\); each correction is in \(\mathcal C_2(V)\) by induction, since \(n-a<n\) and \(r+j>0\). Thus

\[
\bigl(T^{(r)}h_n(\alpha)\bigr)B
\in\mathcal C_2(V)
\qquad(r\ge1).
\tag{15}
\]

Taking \(r=0\) in (14), its correction terms vanish by the same induction. Therefore

\[
\boxed{
(h_n(\alpha))_{-1}B
\equiv h_n(\alpha)B
\pmod{\mathcal C_2(V)}.
}
\tag{16}
\]

The coefficients \(B\) span \(V_{\Lambda,\mathbb Z}\), so (15)–(16) hold for every integral \(B\). In particular, multiplication by every polynomial in the \(h_n(\alpha_i)\) agrees in the quotient with ordinary Fock multiplication. The same applies to the \(e_n(\alpha_i)=(-1)^nh_n(-\alpha_i)\).

## Primitive opposite exponentials bound the oscillator

The actual lattice operator product is

\[
Y(e^{\alpha_i},z)e^{-\alpha_i}
=\varepsilon_i z^{-d_i}S_{\alpha_i}(z),
\qquad \varepsilon_i\in\{1,-1\}.
\tag{17}
\]

If \(n>d_i\), its coefficient \(h_n(\alpha_i)\) is, up to the unit \(\varepsilon_i\), the negative product with index \(-(n-d_i)-1\le-2\). The opposite exponential product gives the same assertion for \(h_n(-\alpha_i)\). Consequently

\[
h_n(\alpha_i),\,e_n(\alpha_i)\in\mathcal C_2(V)
\qquad(n>d_i).
\tag{18}
\]

No scalar is inverted here. The unit in (17), together with the actual inclusion of both exponential states, is the property lost under the overscaling in the minimal countermodel.

By (16) and the quotient ideal property, every ordinary Fock product containing one of the factors in (18) also lies in \(\mathcal C_2(V)\). The two integral Jacobi–Trudi formulas are

\[
s_\lambda
=\det(h_{\lambda_a-a+b})_{1\le a,b\le \ell(\lambda)},
\qquad
s_\lambda
=\det(e_{\lambda'_a-a+b})_{1\le a,b\le\lambda_1}.
\tag{19}
\]

If \(\lambda_1>d_i\), every entry in the first row of the first determinant has index greater than \(d_i\). If \(\ell(\lambda)>d_i\), the same holds in the first row of the second determinant. Hence a factor \(s_{\lambda_i}(\alpha_i)\) makes the state vanish in the quotient unless \(\lambda_i\subseteq d_i\times d_i\). There are \(\binom{2d_i}{d_i}\) such partitions, and each has size at most \(d_i^2\).

## Primitive charge transfer bounds the charge

Suppose \(\gamma\notin Q_\Lambda\). For some \(i\), choose \(\delta=\alpha_i\) or \(-\alpha_i\) so that

\[
r=(\delta,\gamma)-d_i>0.
\tag{20}
\]

Then

\[
Y(e^\delta,z)e^{\gamma-\delta}
=\varepsilon(\delta,\gamma-\delta)\,
z^rS_\delta(z)e^\gamma.
\tag{21}
\]

Its leading coefficient gives \((e^\delta)_{-r-1}e^{\gamma-\delta}=\varepsilon(\delta,\gamma-\delta)e^\gamma\), with unit sign. Thus \(e^\gamma\in\mathcal C_2(V)\). Equation (16) then puts every oscillator multiple of \(e^\gamma\) in \(\mathcal C_2(V)\).

The map \(\gamma\mapsto((\alpha_i,\gamma))_{i=1}^{\ell}\) is injective because the Gram matrix is nonsingular. It sends \(Q_\Lambda\) into \(\prod_i([-d_i,d_i]\cap\mathbb Z)\). This proves the finite bound for its cardinality in (7).

Together with the Schur basis (3), the oscillator and charge bounds prove (6)–(8). In fact, every basis state outside the displayed bounds lies in the full \(C_2\)-span; it is not merely congruent to a combination of lower-weight states. The generators of \(\mathcal C_2\) base change to the corresponding generators over any commutative coefficient ring, so the quotient and all these spanning conclusions base change without a flatness assumption. This proves the theorem.

## Finite integral extension criterion

The same argument works for the standard integral lattice module \(M_{\mu,\mathbb Z}=V_{\Lambda+\mu,\mathbb Z}\), where \(\mu\in\Lambda^*\). The integral module structure is part of the same standard lattice construction cited above. Define

\[
\mathcal C_2^\Lambda(M)
=\operatorname{span}_{\mathbb Z}
\{a_{-j}m:a\in V_{\Lambda,\mathbb Z},\
m\in M,\ j\ge2\}.
\tag{22}
\]

This submodule is stable under the \((-1)\)-action of \(V_{\Lambda,\mathbb Z}\). Integral iterate identities also give \((\mathcal C_2(V_{\Lambda,\mathbb Z}))_{-1}M\subseteq\mathcal C_2^\Lambda(M)\): in the iterate for \((u_{-j}v)_{-1}m\), \(j\ge2\), every outer mode has index at most \(-2\). These statements use the full span (22).

Now allow \(\gamma\in\Lambda+\mu\) in (9)–(21). All pairings \((\alpha,\gamma)\) remain integral. The proof of (15)–(16) applies modulo (22), and (18) acts trivially in that quotient by the preceding iterate observation. Charge transfer in (21) remains inside the same coset. Therefore

\[
M_{\mu,\mathbb Z}/\mathcal C_2^\Lambda(M_{\mu,\mathbb Z})
\text{ is spanned by }
\left(\prod_i s_{\lambda_i}(\alpha_i)\right)e^\gamma,
\quad
\begin{cases}
\lambda_i\subseteq d_i\times d_i,\\
\gamma\in\Lambda+\mu,\quad
|(\alpha_i,\gamma)|\le d_i.
\end{cases}
\tag{23}
\]

The charge set in (23) has at most \(\prod_i(2d_i+1)\) elements, by the same injective pairing map. Thus its rank bound is again (7), with the corresponding coset charge set.

**Integral extension criterion.** Let \(A\) be a commutative ring, and let \(H\) be an actual integral vertex algebra containing \(V_{\Lambda,A}\). Suppose there is a surjective \(V_{\Lambda,A}\)-module map

\[
\bigoplus_{a=1}^{N}M_{\mu_a,A}\longrightarrow H,
\qquad N<\infty.
\tag{24}
\]

Then \(H/\mathcal C_2(H)\) is a finite \(A\)-module. Indeed, (24) sends the sum of the spans (22) into \(\mathcal C_2(H)\), so the finite spanning sets (23) map onto a spanning set of this quotient. A graded conformal version of (24) also supplies an explicit finite weight bound.

The required presentation is integral and uses the actual module action. A finite decomposition after passing to the fraction field does not imply (24); denominators in arbitrarily high weights cannot be cleared by an unproved uniform scalar.

## Consequence for model selection

Take the same \(\Lambda=E_8^{\oplus3}\) and \(A=\mathbb Z_{(p)}\) as in the minimal countermodel. Its standard form \(L=V_{\Lambda,A}\) already has the accepted original conformal vector, integral normalized pairing, and full coordinate stability used there. The theorem now supplies the missing finiteness property for this **different choice of model**:

\[
L/\mathcal C_2(L)\ \text{is finite over }A,
\qquad
q_{p^r}\in\mathcal C_2(L)
\quad\text{whenever }2p^r>B_\Lambda.
\tag{25}
\]

Here \(q_m\) is the actual negative-coordinate vacuum state of weight \(2m\) used in the [binomial Zhu theorem](coordinate-binomial-zhu.md). Equation (25) is an actual integral boundary relation, stronger than vanishing modulo \(p\). It holds at two and three, with the same full \(C_2\)-convention.

The allowed overscaled minimal hull \(H_{\mathrm{small}}\subseteq L\) from the countermodel still has every \(q_{p^r}\) nonzero modulo \(\mathcal C_2(H_{\mathrm{small}})+pH_{\mathrm{small}}\). There is no contradiction: the boundary witnesses supplied here use primitive exponential states in \(L\), and their membership in the smaller hull is precisely what overscaling prevents. The inclusion need not induce an injection on \(C_2\)-quotients.

Finite full \(C_2\) also makes the native Zhu **presentation** finite by its usual filtered leading-term reduction. At three the established native associativity hypotheses then give an actual finite native algebra and finite coordinate spectrum. The separate native-associativity qualification at two is unchanged; the full \(C_2\)-finiteness assertion itself is unconditional.

Thus primitive opposite products together with the stated integral Fock structure are a sufficient all-height replacement for the disproved automatic-finiteness premise. A unit vacuum coefficient in isolation, an arbitrary perfect pairing, or generic holomorphicity does not supply this structure. The remaining universal model-selection problem is to construct an additional property of comparable strength for every target VOA, or to bypass this finiteness route. No new divisibility-family verification is asserted.
