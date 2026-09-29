# Niemeier coset parity

## Result

Let \(J\) be positive definite even unimodular of rank 24, including the Leech lattice. On \(V=J/2J\), use

\[
q(a)=a^2/2\pmod2,\qquad b(a,c)=(a,c)\pmod2.
\]

For \(r>0\), define the actual coset counts and their half-count parities by

\[
j_a(r)=\#\{x\in a+2J:x^2=2r\},\qquad
\alpha_a(r)=j_a(r)/2\pmod2.
\tag{1}
\]

Opposite vectors stay in the same coset, so these half-counts are integers. Write

\[
R_a=\sum_{\rho\in J_2}(-1)^{b(a,\rho)},\qquad |J_2|=24h.
\tag{2}
\]

The following identities hold for every such lattice:

\[
\boxed{
\begin{aligned}
q(a)=1:\quad
j_a(3)&=2-4j_a(1)+R_a/8,\\
j_a(5)&=512-210j_a(1)+20j_a(3);\\[2pt]
a\ne0,\ q(a)=0:\quad
j_a(4)&=R_a+48-24j_a(2).
\end{aligned}}
\tag{3}
\]

In particular,

\[
\boxed{\alpha_a(4)=\alpha_a(5)=0\quad(a\in V).}
\tag{4}
\]

On anisotropic classes, \(16\mid R_a\) and

\[
\boxed{\alpha_a(3)=1+R_a/16\pmod2.}
\tag{5}
\]

Thus the norm-six parity is determined by finite root incidence. The norm-four parity is described geometrically below for every rooted Niemeier lattice. These results reduce the five-term Gaussian gluing sum to three terms, without assuming any additional divisibility of Gaussian coset counts.

## Root incidence and integral division

Every root class contains exactly one opposite pair of roots. Indeed two distinct sign classes of norm two in the same coset would give two nonzero even lattice vectors \((x+y)/2\), \((x-y)/2\) whose squared norms sum to two, which is impossible. Therefore \(\alpha_a(1)\) is exactly the indicator of a root class.

Put

\[
d_a=\#\{\{\pm\rho\}\subset J_2:b(a,\rho)=1\}
=\sum_{\substack{c\in V\\b(a,c)=1}}\alpha_c(1).
\]

Then

\[
R_a=24h-4d_a.
\tag{6}
\]

The Niemeier root moment identity, [Borcherds, Lemmas 2.2.4–2.2.5, printed page 17](https://math.berkeley.edu/~reb/papers/thesis/thesis.pdf), gives for any lift \(v\in a+2J\)

\[
\sum_{\{\pm\rho\}\subset J_2}(v,\rho)^2=hv^2.
\]

Modulo four, this says \(d_a\equiv hv^2\pmod4\). Hence

\[
\begin{cases}
d_a\equiv2h\pmod4,&q(a)=1,\\
d_a\equiv0\pmod4,&q(a)=0.
\end{cases}
\tag{7}
\]

In particular \(R_a\) is divisible by sixteen on anisotropic classes, and by eight on singular classes. Thus the division in (5) is an ordinary integer division. Equivalently, on anisotropic classes,

\[
\alpha_a(3)=1+\frac{6h-d_a}{4}\pmod2.
\tag{8}
\]

The first identity in (3), together with evenness of \(j_a(3)\), independently proves the same divisibility of \(R_a\).

## Scalar modularity

Use the classical Jacobi theta constants, with \(\vartheta_3(z)=\sum_{m\in\mathbb Z}e^{\pi iz m^2}\), and put \(q=e^{2\pi i\tau}\). First consider

\[
F_a(\tau)=\sum_{x\in a+2J}e^{\pi i\tau x^2/2}.
\]

These are the theta components of \(\sqrt2J\). Poisson summation and evenness give the weight-12 transformations

\[
F_a|_{12}S=2^{-12}\sum_{c\in V}(-1)^{b(a,c)}F_c,
\qquad
F_a|_{12}T=(-1)^{q(a)}F_a.
\tag{9}
\]

There is no signature phase, since the rank is 24. Thus \(T^2\), \(ST^2S^{-1}\) and \(-I\) act trivially on the vector of components; these generate \(\Gamma(2)\). Positive definiteness and the same transformations give holomorphy at the cusps. Consequently every \(F_a\) is a scalar modular form of weight 12 on \(\Gamma(2)\), with trivial character.

The original coset series is

\[
\theta_a(\tau)=F_a(2\tau)=\sum_{r\ge0}j_a(r)q^r,
\]

with \(j_0(0)=1\) and all other constant coefficients zero. Conjugating \(\Gamma_0(4)\) by \(\operatorname{diag}(2,1)\) gives \(\Gamma(2)\), so \(\theta_a\in M_{12}(\Gamma_0(4))\).

Define the integral weight-two series

\[
\begin{aligned}
B(\tau)&=\vartheta_2(2\tau)^4/16
=q+4q^3+6q^5+O(q^7),\\
C(\tau)&=\vartheta_3(2\tau)^4-8B(\tau)
=1+24q^2+24q^4+O(q^6).
\end{aligned}
\tag{10}
\]

The theta-ring description in [Zagier, *Elliptic Modular Forms and Their Applications*, printed pages 28–29](https://www.its.caltech.edu/~matilde/Zagier123ModularForms.pdf) shows that the seven monomials \(C^{6-j}B^j\), \(0\le j\le6\), span this weight-12 space. Their distinct leading powers \(q^j\) prove linear independence. Thus

\[
\theta_a=\sum_{j=0}^{6}A_j C^{6-j}B^j.
\tag{11}
\]

The coefficients \(A_j\) are integers by the unit triangular leading expansions. Every vector in \(a+2J\) has \(x^2/2\equiv q(a)\pmod2\); since \(C\) is even in \(q\) and \(B\) is odd, only indices \(j\equiv q(a)\pmod2\) occur. For \(a\ne0\), also \(A_0=0\).

## The other cusp

Poisson summation for the original coset gives

\[
\theta_a(-1/\tau)
=2^{-24}(-i\tau)^{12}
\sum_{x\in J}(-1)^{b(a,x)}e^{\pi i\tau x^2/4}.
\tag{12}
\]

Write \(Q=e^{2\pi i\tau/4}\). The sum on the right begins \(1+R_aQ+O(Q^2)\). The Jacobi transformations give

\[
C(-1/\tau)=\frac{(-i\tau)^2}{8}E,
\qquad
B(-1/\tau)=\frac{(-i\tau)^2}{64}H,
\]

where

\[
\begin{aligned}
E&=2\vartheta_3(\tau/2)^4-\vartheta_4(\tau/2)^4
=1+24Q+O(Q^2),\\
H&=\vartheta_4(\tau/2)^4=1-8Q+O(Q^2).
\end{aligned}
\]

Comparing the constant and linear coefficients in (11)–(12) yields

\[
\sum_j A_j2^{6-3j}=1,\qquad
\sum_j A_j2^{6-3j}(144-32j)=R_a.
\tag{13}
\]

For \(q(a)=1\), the allowed indices are \(1,3,5\), and direct expansion at infinity gives

\[
j_a(1)=A_1,\qquad
j_a(3)=124A_1+A_3,\qquad
j_a(5)=6366A_1+84A_3+A_5.
\tag{14}
\]

The constant equation in (13) is

\[
A_5=512-4096A_1-64A_3.
\]

Its linear equation then gives \(R_a=1024A_1+8A_3-16\). Substitution into (14) proves both anisotropic identities in (3).

For \(a\ne0\), \(q(a)=0\), the allowed indices are \(2,4,6\). Here

\[
j_a(2)=A_2,\qquad j_a(4)=104A_2+A_4.
\]

Eliminating \(A_6\) from (13) gives \(R_a=128A_2+A_4-48\), proving the singular identity in (3).

On anisotropic classes, the norm-ten identity is divisible by four, since \(j_a(1)\) and \(j_a(3)\) are even. On nonzero singular classes, the norm-eight identity is divisible by eight by (7). The zero class has \(j_0(4)=|J_2|=24h\). Wrong-parity coefficients vanish identically. These observations prove (4); dividing the norm-six identity by two proves (5).

## Norm-four geometry

Assume that \(J\) is rooted, and let \(R\subset J\) be its root lattice. If \(a+2J\) has no norm-four vector, then \(\alpha_a(2)=0\). Otherwise choose \(x\in a+2J\) with \(x^2=4\), and put \(k=j_a(2)/2\).

Two distinct norm-four sign classes in one coset are orthogonal. Indeed the two nonzero vectors \((x+y)/2\), \((x-y)/2\) have positive even norms summing to four, so both are roots. Conversely every unordered decomposition \(x=\rho+\sigma\) into orthogonal roots gives another sign class represented by \(\rho-\sigma\). Therefore

\[
k=1+\#\{\{\rho,\sigma\}:\rho,\sigma\in J_2,
\ (\rho,\sigma)=0,\ \rho+\sigma=x\}
=1+\frac12\#\{\rho\in J_2:(x,\rho)=2\}.
\tag{15}
\]

In particular \(x\notin R\) gives \(k=1\). If \(x\in R\), its norm is distributed either as two roots in different irreducible components or as a norm-four vector in one component. The complete list is

| Location and type of \(x\) | \(k=j_a(2)/2\) | \(\alpha_a(2)\) |
| --- | ---: | ---: |
| Outside \(R\) | 1 | 1 |
| Roots in two different components | 2 | 0 |
| One \(A_\ell\) component, \(\ell\ge3\) | 3 | 1 |
| One \(D_\ell\) component, vector type \(2e_1\) | \(\ell\) | \(\ell\bmod2\) |
| One \(D_\ell\) component, four-coordinate type | 4 | 0 |
| One \(E_6\) component | 5 | 1 |
| One \(E_7\) component | 6 | 0 |
| One \(E_8\) component | 8 | 0 |

Here the \(e_i\) are orthonormal in the usual root coordinates. No norm-four vector lies in an individual \(A_1\) or \(A_2\) root lattice.

For completeness, the \(A_\ell\) vector has two coordinates \(+1\) and two coordinates \(-1\); exactly four roots pair to two with it. In \(D_\ell\), the norm-four vectors are \(2e_i\) or four signed unit coordinates. These give respectively \(2(\ell-1)\) and six roots in the last set of (15). The two-component case gives exactly two such roots.

Every norm-four vector in \(E_6\), \(E_7\) or \(E_8\) is an orthogonal sum of roots. The irreducible root moment identity gives \(\sum_\rho(x,\rho)^2=8h\). If no root paired to \(\pm2\), then \(E_6\) and \(E_7\) would give a sum at most \(\operatorname{rank}(R)h<8h\). In \(E_8\), equality would force all pairings to be \(\pm1\), contradicted by any root triple \(\rho,\sigma,\rho+\sigma\) of type \(A_2\). A root pairing to two supplies the required decomposition.

The perpendicular root systems to a root in \(E_6,E_7,E_8\) are respectively \(A_5,D_6,E_7\); their Weyl groups are transitive on roots. Hence the Weyl group is transitive on orthogonal root pairs in each exceptional type. It remains to evaluate (15) for one representative. In the usual \(E_8\) coordinates choose \(x=2e_1\); impose orthogonality to \(e_7+e_8\) for \(E_7\), and also to \(e_6-e_7\) for \(E_6\). The respective counts of roots pairing to two are \(14,10,8\). Equation (15) gives \(8,6,5\), completing the table.

As a check on the anisotropic formula, for a root class the same root moment gives

\[
j_a(1)/2=1,\qquad j_a(3)/2=h-2,\qquad
j_a(5)/2=20h+6.
\]

The last expression is even, consistently with (4).

## Gaussian gluing consequence

In the [rank-72 Gaussian glue model](gaussian-glue-model.md), let \(f:J/2J\to M/\pi M\) be the actual gluing isometry, and let \(\beta_{f(a)}(s)\) be one quarter of the positive norm-\(2s\) Gaussian coset count. These are integers from the Gaussian unit action. The model's mixed-shell sum reduces to

\[
\boxed{
S_3(f)\equiv\sum_{a\in V}
\left(
\alpha_a(1)\beta_{f(a)}(5)
+\alpha_a(2)\beta_{f(a)}(4)
+\alpha_a(3)\beta_{f(a)}(3)
\right)\pmod2.
}
\tag{16}
\]

The first coefficient is the root-class indicator; the second is given by the norm-four table when a representative exists; and the third, on anisotropic classes, is the finite root-incidence expression (5) or (8). The other parities vanish by (4). This is an exact simplification of actual lattice data, not an assertion that the sum vanishes.

These exact identities remain valid, and the [Gaussian current-orbit theorem](gaussian-current-orbit.md) now proves \(48\mid P_L(0)\) for the actual Gaussian model, resolving the absolute seed-parity question to which (16) contributed.

The [Leech specialization](leech-glue-parity.md) has no roots, so \(R_a=0\) and every anisotropic class has \(j_a(3)=2\), \(j_a(5)=552\). The present identities apply uniformly to rooted Niemeier lattices as well.

## Independent review

The `niemeier_coset_review` agent and its theta helper independently derived the exact modular identities. Both the supervising derivation and the theta helper checked the coefficient normalization; the helper also justified the trivial-character scalar modularity directly from Poisson summation. The fresh `niemeier_coset_whole_review` agent passed the complete assembled proof and reopened the Zagier and Borcherds sources. Its independent geometry reviewers passed the complete norm-four classification, both conceptually and by enumerating all exceptional norm-four vectors: 270 in \(E_6\), 756 in \(E_7\), and 2160 in \(E_8\), with the asserted pairing counts. Final review status: **PASS**.
