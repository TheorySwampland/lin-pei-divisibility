# Order-nine elliptic boundary

The later [quadratic trace theorem](lattice-order-nine-quadratic.md) completes Lin–Pei for every actual fixed-point-free type-zero order-nine lattice normal form, with the stronger divisor 24 when the primitive third-root multiplicity is positive. The reductions and additional formulas below remain valid; any remaining obstruction within that fixed-point-free target is superseded by the later theorem. Nonzero fixed spaces are not covered by that completion.

The full [entry](../ENTRY.md), [cyclic elliptic argument](cyclic-elliptic-congruence.md), and [canonical factor lemma](lattice-mixed-order.md#canonical-cyclic-factor) were read. This note determines the exact order-nine tower phases and the remaining three-primary condition. It supplies a formal obstruction to deriving that condition from the stated modular sector data alone, not an actual VOA counterexample.

## Canonical tower

Let \(V=V_L\) have central charge \(24n\), and let \(g\) have actual order nine and type zero. Use the canonical sectors \(X_{ab}\), \(a,b\in\mathbb Z/9\mathbb Z\), with characters \(\chi_{ab}\), fusion addition, and conformal-weight form \(ab/9\pmod1\). These are the compatible labels of [EMS, Theorem 5.13](https://arxiv.org/html/1507.08142v3#S5). The lattice positivity argument in the factor lemma makes every extension below actual.

Put \(\zeta=e^{2\pi i/9}\) and

\[
T_{ab}=\sum_{r\bmod9}\zeta^{br}\chi_{ar}.
\tag{1}
\]

Then

\[
U=V^{\operatorname{orb}(g^3)}
=\bigoplus_{x,y\bmod3}X_{3x,3y},
\qquad
W=V^{\operatorname{orb}(g)}=\bigoplus_{a\bmod9}X_{a0}.
\tag{2}
\]

The specific residual automorphism \(k\) acts on \(X_{3x,3y}\) by \(e^{2\pi i y/3}\), and \(U^{\operatorname{orb}(k)}\cong W\). Its canonical fixed-point modules and twisted traces are

\[
Y_{cd}=\bigoplus_{z\bmod3}X_{c+3z,3d},
\qquad
R_{cd}=\sum_{y\bmod3}e^{2\pi i dy/3}\operatorname{ch}Y_{cy}.
\]

Finite Fourier inversion in (1) gives the exact formula

\[
\boxed{R_{cd}=\frac13\sum_{z,t\bmod3}T_{c+3z,d+3t}.}
\tag{3}
\]

Indeed the sum over \(y\) retains precisely the insertion labels congruent to \(d\pmod3\). There is no extra root of unity. In particular

\[
3Z_U=\sum_{x,y\bmod3}T_{3x,3y},
\qquad 9Z_W=\sum_{a,b\bmod9}T_{ab},
\qquad 3Z_W=\sum_{c,d\bmod3}R_{cd}.
\tag{4}
\]

## Elliptic orbit

At \(\rho=(-1+\sqrt{-3})/2\), the values of \(T_{ab}\) are constant on orbits of

\[
A(a,b)=(b,b-a).
\]

Besides zero, there is exactly one orbit of length two, \(\{(3,6),(6,3)\}\), and thirteen orbits of length six. One length-six orbit consists of the other nonzero labels with both coordinates divisible by three. The remaining twelve orbits have primitive labels, meaning that their coordinates are not both divisible by three.

Write

\[
v=P_V(0),\quad u=P_U(0),\quad w=P_W(0),\quad
t=T_{3,6}(\rho),\quad e=T_{0,3}(\rho).
\]

Let \(Q\) be the sum of one value from each of the twelve primitive length-six orbits. Equation (4) gives

\[
3u=v+2t+6e,
\qquad
9w=v+2t+6e+6Q=3u+6Q,
\tag{5}
\]

and therefore \(3w=u+2Q\).

The primitive orbit splits further under reduction modulo three. Exactly three primitive orbits reduce to the quotient short pair \(\{(1,2),(2,1)\}\); representatives are

\[
(1,2),\qquad(1,5),\qquad(2,4).
\]

Each contributes three labels to the average defining \(R_{12}\). Consequently

\[
r:=R_{12}(\rho)=R_{21}(\rho)
=T_{12}(\rho)+T_{15}(\rho)+T_{24}(\rho).
\tag{6}
\]

The quotient short orbit is thus formed from primitive order-nine orbits; it is not the original short orbit with value \(t\). The other nine primitive orbits reduce to the quotient length-six orbit. If their value sum is \(Q_{\mathrm{long}}\), then

\[
s:=R_{01}(\rho)=\frac13Q_{\mathrm{long}},
\qquad Q=r+3s,
\qquad
\boxed{3w=u+2r+6s.}
\tag{7}
\]

For reproducibility, representatives for these nine orbits are \((0,1),(0,2),(0,4),(1,3),(1,4),(1,6),(1,7),(2,5),(2,6)\). Each contributes one label to the numerator for \(R_{01}\).

Every \(T_{ab}(\rho)\) and \(R_{cd}(\rho)\) is an algebraic integer by the monic-polynomial lemma in the cyclic elliptic note. Choose a number field containing these values and let \(\mathcal O\) be its ring of integers. The exact missing elliptic condition is

\[
\boxed{
3\mid w
\quad\Longleftrightarrow\quad
3u+6r+18s\in27\mathcal O
\quad\Longleftrightarrow\quad
u+2r+6s\in9\mathcal O.
}
\tag{8}
\]

The equivalences use (7) and \(\mathbb Q\cap\mathcal O=\mathbb Z\). Integrality alone gives \(Q_{\mathrm{long}}\in3\mathcal O\). If \(3\nmid n\), the first lattice order-three step gives \(24\mid\dim U_n\), hence \(24\mid u\) by the polynomial-constant congruence. Equation (7) then also gives \(r\in3\mathcal O\). These facts do not imply (8). Likewise (5) gives \(t\in3\mathcal O\), since \(3\mid v,u\), but this does not control the primitive quotient short value to the additional precision needed.

## Integer-grade criterion

Set

\[
d_U=\dim U_n,\qquad d_W=\dim W_n,\qquad
b=\dim(U^k)_n
=\dim\left(\bigoplus_{x\bmod3}X_{3x,0}\right)_n.
\]

The [internal order-three congruence](involution-route.md#odd-prime-complement), applied to this canonical quotient, gives

\[
\boxed{d_W\equiv3d_U-4(d_U-b)=4b-d_U\pmod{24}.}
\tag{9}
\]

For \(3\nmid n\), the first lattice step has \(24\mid d_U\). Thus the missing three-primary condition is exactly

\[
\boxed{3\mid d_W\quad\Longleftrightarrow\quad3\mid b.}
\tag{10}
\]

For \(3\mid n\), the three-primary part of Lin–Pei is automatic. Equation (9) remains valid, but no three-divisibility of \(d_U\) is required by that target.

## Formal obstruction

In the quadratic module \(D=(\mathbb Z/9\mathbb Z)^2\), put

\[
H=\{(3x,3y):x,y\bmod3\},\qquad
B=\{(0,j):j\bmod9\},\qquad
C=\{(i,0):i\bmod9\}.
\]

All three are maximal isotropic subgroups. Their indicators are fixed by the diagonal \(T\)-matrix and the Fourier \(S\)-matrix: a Fourier sum over a subgroup is its orthogonal-complement indicator, and each subgroup equals its orthogonal complement. Hence the constant character-vector perturbation

\[
\boxed{\delta\chi=3\mathbf1_H-\mathbf1_B}
\tag{11}
\]

preserves full sector modular covariance, integral coefficients, and the allowed exponent congruences. In the trace basis it is

\[
\delta T_{ab}
=9\mathbf1_{\{3\mid a,\,3\mid b\}}
-9\mathbf1_{\{(a,b)=(0,0)\}}.
\tag{12}
\]

It is therefore nine on the eight nonzero labels divisible by three and zero elsewhere. The resulting scalar changes are

\[
\boxed{\delta Z_V=0,\qquad\delta Z_U=24,\qquad\delta Z_W=8,\qquad\delta b=8.}
\tag{13}
\]

Equation (3) gives the stronger statement

\[
\delta R_{00}=24,\qquad \delta R_{cd}=0\quad((c,d)\ne(0,0)).
\tag{14}
\]

Thus every nonzero quotient trace, including its short elliptic orbit, can remain unchanged while the first-step divisor is retained and the output changes modulo three. The numerator in the first condition of (8) changes by \(72\), which is nonzero modulo \(27\). This obstruction preserves the exact actual seed character if applied to actual sector data, but it does not provide vertex operators or an extension realizing the modified sectors.

### Nonnegative coefficient example

Nonnegative sector coefficients can also be retained. Let \(A=V_{E_8^3}\), let \(V=A^{\otimes10}\), and let \(g\) cycle the first nine factors and fix the tenth. This is an actual order-nine lattice permutation at central charge \(240\), so \(n=10\). The permutation twisted-energy formula gives

\[
\rho_g=\frac{24}{24}\left(9-\frac19\right)=\frac{80}{9},
\qquad 9^2\rho_g=720\equiv0\pmod9,
\]

so the action has type zero. The same formula gives positive energy for every nonidentity power; untwisted nonvacuum eigenspaces also have positive weights. The actual cycle formula \(L_g(0)=L(0)/k+c(k^2-1)/(24k)\) is proved in [Barron–Dong–Mason, Theorem 3.9, proof of part (3)](https://arxiv.org/pdf/math/9803118), page 23 of the preprint. The corresponding rescaled Virasoro operator is also recorded in the [permutation note](permutation-general.md#virasoro-extension).

Choose a nonzero weight-one vector of \(A\) and a nonzero weight-nine vector in the fixed tenth factor. Placing the first vector in each of the nine permuted positions gives nine linearly independent weight-ten vectors forming the regular representation of \(C_9\). Thus every untwisted eigenlabel has positive multiplicity at grade ten.

The only negative entries of (11) are \(-1\) at \((0,j)\) with \(3\nmid j\). Subtracting one from those six grade-ten coefficients therefore preserves nonnegativity; every other change is nonnegative. All other Fourier coefficients are unchanged. The shift occurs at \(q^0\), namely conformal weight ten, so the vacuum coefficient and positive conformal weights of nonvacuum sectors are preserved. In particular the modified sector series have nonnegative integral coefficients and the same exact lattice seed character.

This verifies a limitation of the stated modular, coefficient, and tower data. It does not identify the modified series as irreducible VOA-module characters, does not establish positive Virasoro-primary multiplicities, and does not construct a VOA violating Lin–Pei.

## Review

An independent reviewer verified (3), the three primitive lifts of the quotient short orbit, (9), and the invariant perturbation (11)–(14), then passed the complete assembled note including the exact precision in (8). A separate reviewer passed the explicit actual permutation base, its type-zero calculation, and the nonnegative coefficient argument. A direct finite enumeration checked all fifteen order-nine elliptic orbits and their reduction modulo three; the first reviewer independently checked the nine displayed long-orbit representatives. Final mathematical review status: **PASS**.
