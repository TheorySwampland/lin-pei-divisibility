# Cubical formula for a complex sign representation

Status: new derivation for independent review. This addresses the spectral Euler evaluation for a specified complex lift. It does not identify the geometric or Clifford reference phase.

## Augmentation lemma

Let $K=(C_2)^k$, let $R(K)=\mathbb Z[K^*]$, and let $I$ be its augmentation ideal. Choose basis characters $\chi_i$, put $u_i=1-\chi_i$, and write $u_S=\prod_{i\in S}u_i$. The $u_S$ form an integral basis of $R(K)$ and satisfy $u_i^2=2u_i$. Consequently

\[
I^3=\left\{\sum_{\varnothing\ne S}a_Su_S:
4\mid a_{\{i\}},\quad 2\mid a_{\{i,j\}}\right\}.
\tag{1}
\]

For a rank-zero virtual sign representation $v$, the conditions $c_1(v)=c_2(v)=0$ are equivalent to $v\in I^3$. To check this, let $x_i=c_1(\chi_i)\in H^2(BK;\mathbb Z)$. Then

\[
c_1(v)=-\sum_i a_i x_i.
\]

Thus $c_1=0$ means all $a_i$ are even. With this condition,

\[
c_2(v)=\sum_i\frac{a_i}{2}x_i^2-\sum_{i<j}a_{ij}x_ix_j.
\tag{2}
\]

The displayed degree-four classes are linearly independent over $\mathbb F_2$. Possible additional Bockstein triple classes do not occur in Chern classes of sums of sign lines. Equation (2) gives exactly (1). For the computation, $c(a_i(1-\chi_i))=(1+x_i)^{-a_i}$, so its degree-four coefficient is $\binom{a_i+1}{2}x_i^2\equiv(a_i/2)x_i^2$; the pair term has $c_2(u_i u_j)=-x_i x_j$; products with at least three factors have $c_1=c_2=0$.

Moreover $I^3$ is generated additively by the triple differences

\[
C(\alpha,\beta,\gamma)=(1-\alpha)(1-\beta)(1-\gamma),
\tag{3}
\]

where characters may repeat. The generators $4u_i$ and $2u_i u_j$ are $u_i^3$ and $u_i^2u_j$. Longer products reduce to triples using $(1-\alpha)(1-\beta)=(1-\alpha)+(1-\beta)-(1-\alpha\beta)$.

## Specified reference lift

Take an actual complex sign representation $W$ of dimension $N$ with $c_1=c_2=0$. Choose an explicit expression

\[
W-N=\sum_a n_a C(\alpha_a,\beta_a,\gamma_a).
\tag{4}
\]

The universal triple difference over $(BU(1))^3$ has its canonical $BU\langle6\rangle$ lift, obtained from the product of three connective-$K$ Euler classes. Pull these lifts back and add them with the coefficients $n_a$ to obtain a particular lift $\ell_0$ of $W-N$. A stable identification realizing (4) is included in this construction; no independence of the expression is asserted. Any other lift over the fixed $SU$ bundle differs by $H^3(BK;\mathbb Z)$.

## Euler value as a line map

Let $E$ be the height-two elliptic spectrum used for HKR characters, with elliptic curve $C$, and write $J=\mathcal I_C(0)$ and $\omega=J|_0$. The canonical algebraic cubical structure is a nowhere-zero section

\[
s\in\Gamma(C^3;\Theta^3J),\qquad
(\Theta^3J)_{a,b,c}
=\frac{J_0J_{a+b}J_{a+c}J_{b+c}}{J_aJ_bJ_cJ_{a+b+c}}.
\]

Fix an HKR character point, giving a homomorphism $p:K^*\to C[2]$ over the character coefficient ring. If $W=\sum_\chi m_\chi\chi$, put $\mathcal L(W)=\bigotimes_\chi J_{p(\chi)}^{\otimes m_\chi}$. Equation (4) identifies

\[
\mathcal L(W)\otimes\omega^{-N}
\cong\bigotimes_a(\Theta^3J)_{p(\alpha_a),p(\beta_a),p(\gamma_a)}^{\otimes n_a}.
\]

Let $\tau_{\ell_0}$ be the product of the corresponding $s^{n_a}$ under this identification. Apply the tensor product of the canonical maps $J_{p(\chi)}\to\mathcal O$, which come from the ideal inclusion $J\hookrightarrow\mathcal O_C$. The candidate exact formula is

\[
\boxed{\Xi_p(e_\sigma(W,\ell_0))
=\left(\bigotimes_\chi[J_{p(\chi)}\to\mathcal O]^{\otimes m_\chi}\right)
(\tau_{\ell_0})\in\omega^{-N}.}
\tag{5}
\]

This formula is a direct deduction from the construction of the sigma orientation: [Ando–Hopkins–Strickland, §2.3.3, §2.4.5, Corollary 2.52 and Theorem 2.59](https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/musix2.pdf#page=23) identify the Thom line of the universal triple difference with $\Theta^3J$ and its sigma Thom section with the algebraic cubical section restricted to the formal group. HKR evaluation is pullback to the chosen torsion point. Pullback commutes with tensor products and with the zero-section map. This gives (5) on each triple and then on their specified sum. No continuation from a complex analytic equality is required.

Negative $n_a$ invert only nowhere-zero cubical sections of invertible lines. They do not invert an Euler value. In particular, if an actual summand has $p(\chi)=0$, the map $J_0\to\mathcal O$ is zero, so (5) vanishes with no undefined quotient.

If $\ell=\ell_0+u$, the established Ando–French change-of-lift theorem multiplies (5) by the corresponding Weil-pairing/discrete-torsion factor. Thus this gives a spectral recipe for every specified complex lift.

## Analytic interpretation and remaining comparison

On a complex elliptic curve, the same algebraic cubical section is described by the theta-function cubical expression. The universal identification is also stated in [Berwick-Evans–Tripathy, Theorem 7.11](https://arxiv.org/html/1908.02868#S7.SS3), while Proposition 6.10 identifies its analytic Euler section with the relevant level-one supercharacter. The useful direction here is from the algebraic section to its analytic expression; the complex analytic theorem alone would not determine a completed height-two class.

What remains is to identify the $c_2$-trivialization and Spin convention induced by the actual Clifford section with $\ell_0+u$ in this recipe. Matching scalar theta factors without matching that lift still does not establish the desired phase equality. The formula is submitted for an independent audit of the Thom-line direction, the $\omega^{-N}$ degree, and the use of the fixed lift in (4).
