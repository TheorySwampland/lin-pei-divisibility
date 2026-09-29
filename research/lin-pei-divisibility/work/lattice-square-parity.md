# Square parity and a character criterion

The full [entry](../ENTRY.md) and [fixed problem](../input/problem.md) were read, and the Markdown skill is applied. This note refines the remaining parity in [the square-sector calculation](lattice-square-sector.md). It supplies an exact criterion for the stated family, rather than asserting the general order-four conjecture.

## Result

Let \(L\) be positive definite, even and unimodular of rank \(24n\), with \(n\) odd. Let \(g=\widehat\nu e^{2\pi i h_0}\) have actual order four and type zero, with \(\nu\) of order four and \(h\) fixed by \(\nu\). Write

\[
K=L^\nu,\qquad N=L\cap\ker(\nu+1),
\]

and assume that \(K=0\), or that the pairing content of \(K\) is four. Suppose also that every pairing on \(N\) is even. Write the seed lattice character as

\[
Z_L(\tau)=\frac{\theta_L(\tau)}{\eta(\tau)^{24n}}=P_L(j(\tau)),
\qquad P_L\in\mathbb Z[j].
\]

For the actual canonical order-four orbifold \(W\),

\[
\boxed{
12\mid\dim W_n
\quad\Longleftrightarrow\quad
16\mid P_L(0)
\quad\Longleftrightarrow\quad
48\mid P_L(0).
}
\tag{1}
\]

In particular the conclusion holds whenever \(P_L(0)=0\), including every seed in this family whose character has a positive factor of \(j\). It also holds for every nontrivially orthogonally decomposable seed lattice in this family, as proved below. The [verified rank-120 example](lattice-order-four-shift.md#actual-example-without-an-odd-minus-one-pairing) has \(P_L(j)=(j-720)j^4\) and satisfies both conditions.

The new structural bound also excludes the previously considered small square defects \(d=0,2\) from this actual type-zero, odd-\(n\) family.

## A sharper square-defect bound

Let \((r,t,s,s)\) be the multiplicities of \(1,-1,i,-i\), respectively. The reviewed glue argument in [the square-sector note](lattice-square-sector.md#glue-when-the-minus-one-pairing-is-even) gives

\[
F=L^{\nu^2}=\sqrt2 J,\qquad
J\text{ integral unimodular of rank }R=r+t,
\]

\[
C_J(u,\nu u)\in2\mathbb Z\qquad(u\in J),
\qquad \det N=2^{r+t}.
\tag{2}
\]

These statements include \(r=0\): then \(F=N\), and even pairing together with the elementary two-primary discriminant gives \(F=\sqrt2J\); the same Gaussian complement argument makes \(J\) even. Put

\[
d=s-R/2,\qquad R+d=12n.
\]

Apply the elementary fixed-lattice determinant bound to the isometry \(-\nu\), whose fixed lattice is \(N\). Its moving eigenvalues are \(-1\) with multiplicity \(r\), and \(i,-i\) with multiplicities \(s,s\). Thus

\[
\det N\le\det(1+\nu)|_{N_{\mathbb Q}^{\perp}}=2^{r+s}.
\]

For completeness, the bound follows from the injection

\[
L/(N\oplus N^\perp)
\longrightarrow N^\perp/(1+\nu)N^\perp,
\qquad [\lambda]\longmapsto[(1+\nu)\lambda],
\]

where \(N^\perp=L\cap N_{\mathbb Q}^{\perp}\). Its kernel is zero because \((1+\nu)(\lambda-m)=0\) implies \(\lambda-m\in N\). Unimodularity makes the order of the source equal to \(\det N\).

Using (2), this proves \(t\le s\). The earlier discriminant bound gives \(r\le t\) when \(r>0\), and this inequality is immediate when \(r=0\). Therefore

\[
\boxed{0\le t-r\le2d.}
\tag{3}
\]

The full-content-four characteristic-shift formula gives

\[
2t+3s+r\equiv0\pmod8.
\]

For \(r=0\), this is the ordinary unshifted oscillator type condition. Twice its left side is \(3(24n)+(t-r)\); hence

\[
t-r\equiv8n\pmod{16}.
\tag{4}
\]

Since \(n\) is odd, (3) and (4) imply

\[
\boxed{d\ge4.}
\tag{5}
\]

Here \(d\) is an even integer, as in the square-character formula. In particular \(d=0,2\) are excluded by the actual isometry and its type. Standalone lattices with Gaussian symmetry do not replace these hypotheses.

## Theta normalization

Use \(q=e^{2\pi i\tau}\) and put \(A=J\perp\mathbb Z^d\), an integral unimodular lattice of rank \(12n\). For this section define

\[
\Theta_A(q)=\sum_{v\in A}q^{B_A(v,v)},
\qquad
\vartheta_3(q)=\sum_{m\in\mathbb Z}q^{m^2},
\qquad
\vartheta_4(q)=\sum_{m\in\mathbb Z}(-1)^m q^{m^2},
\]

\[
\vartheta_2(q)=\sum_{m\in\mathbb Z}q^{(m+1/2)^2},
\qquad
\delta(q)=\frac{\vartheta_2(q)^4\vartheta_4(q)^4}{16}
=q\prod_{m\ge1}(1-q^{2m-1})^8(1-q^{4m})^8.
\]

Thus \(\Theta_A(q)=\theta_A(2\tau)\), whereas the even lattice series \(\theta_L(\tau)\) uses \(q^{B_L(v,v)/2}\). The integral unimodular theta expansion and its shadow transform are recorded in [Harada, equations (1)–(2), printed page 3](https://www.math.is.tohoku.ac.jp/~mharada/Paper/long-shadow.pdf). They give

\[
\Theta_A(q)
=\sum_{\ell=0}^{\lfloor3n/2\rfloor}
a_\ell\vartheta_3(q)^{12n-8\ell}\delta(q)^\ell,
\qquad a_\ell\in\mathbb Z,
\quad a_0=1.
\tag{6}
\]

Integrality follows recursively from \(\delta(q)=q+O(q^2)\) and the integral unit constant term of the other factor. Similarly,

\[
\theta_L(\tau)=\sum_{\ell=0}^{n}
c_\ell E_4(\tau)^{3(n-\ell)}\Delta(\tau)^\ell,
\qquad c_\ell\in\mathbb Z,
\quad c_0=1,
\tag{7}
\]

and \(P_L(j)=\sum_{\ell=0}^n c_\ell j^{n-\ell}\), so \(P_L(0)=c_n\).

Every nonconstant coefficient of either lattice theta series is even, by pairing opposite nonzero vectors. Since \(E_4\equiv\vartheta_3\equiv1\pmod2\), triangular comparison in (6) and (7) gives

\[
a_\ell,c_\ell\in2\mathbb Z\qquad(\ell>0).
\tag{8}
\]

## Shadow divisibility

Let \(S_A\) be the shadow coset, equivalently the half-characteristic coset of \(A\). Because \(A=J\perp\mathbb Z^d\),

\[
S_A=S_J\perp(\mathbb Z+1/2)^d.
\]

Independent sign changes in the last \(d\) coordinates act freely on every vector of this coset and preserve its norm. Thus every coefficient of \(\Theta_{S_A}(q)\) is divisible by \(2^d\).

Write

\[
V(q)=\frac{q^{-1/4}\vartheta_2(q)}2
=1+q^2+q^6+q^{12}+\cdots\in\mathbb Z[[q^2]].
\]

The shadow formula corresponding to (6) becomes

\[
\Theta_{S_A}(q)
=\sum_{\ell=0}^{\lfloor3n/2\rfloor}
b_\ell q^{3n-2\ell}
V(q)^{12n-8\ell}\vartheta_4(q^2)^{8\ell},
\qquad
b_\ell=(-1)^\ell a_\ell2^{12n-12\ell}.
\tag{9}
\]

The factors following each leading monomial are integral series with constant term one. The exponents \(3n-2\ell\) are distinct and decrease with \(\ell\). Descending induction from the largest \(\ell\) therefore proves \(b_\ell\in2^d\mathbb Z\): inspect its leading coefficient and subtract the already controlled terms. This argument proves the required integrality even when the initial expression for \(b_\ell\) has a negative power of two.

At \(\ell=n\) the power of two in (9) is zero. Consequently

\[
\boxed{2^d\mid a_n,\qquad16\mid a_n.}
\tag{10}
\]

This uses the actual \(\mathbb Z^d\) summand and (5), rather than a coefficientwise divisibility assertion for shadows of arbitrary odd unimodular lattices.

## Constant-coefficient reduction

Let \(\phi(q)=\prod_{m\ge1}(1-q^m)\), and define

\[
f(q)=\frac{\vartheta_3(q)^{12}}{\eta(2\tau)^{12}}
=q^{-1}\prod_{m\text{ odd}}(1+q^m)^{24}.
\]

The Jacobi identity \(\vartheta_2\vartheta_3\vartheta_4=2\eta(2\tau)^3\) gives \(\eta(2\tau)^{12}=\vartheta_3(q)^4\delta(q)\). Dividing (6) by \(\eta(2\tau)^{12n}\) thus gives \(\sum a_\ell f^{n-\ell}\).

Write \(z=\operatorname{CT}Z_L\), and let \(b\) denote the constant coefficient of the square twining character \(G_2\). The exact square-sector formula is

\[
G_2=\frac{\Theta_A(-q)}{\eta(2\tau)^{12n}}.
\]

The denominator is \(q^n\) times a series in \(q^2\). Since \(n\) is odd,

\[
z=\sum_{\ell=0}^n c_\ell\operatorname{CT}j^{n-\ell},
\qquad
b=-\sum_{\ell=0}^{\lfloor3n/2\rfloor}
a_\ell\operatorname{CT}f^{n-\ell}.
\tag{11}
\]

Negative powers of \(f\) have zero constant coefficient. For every positive integer \(k\),

\[
24\mid\operatorname{CT}j^k,
\qquad24\mid\operatorname{CT}f^k.
\tag{12}
\]

The first is the [reviewed lattice-character arithmetic](arithmetic-review.md). For the second, logarithmically differentiate \(F(q)=\prod_{m\text{ odd}}(1+q^m)^{24k}\). The exact coefficient relation is

\[
k[q^k]F
=24k[q^k]\left(
\sum_{m\text{ odd}}\frac{m q^m}{1+q^m}
\right)F.
\]

Cancelling \(k\) over the integers proves the second assertion of (12).

The leading positive powers in (11) agree modulo sixteen. Indeed \(E_4\equiv1\pmod{16}\), and

\[
\left(\prod_{m\text{ odd}}(1+q^m)\right)\phi(q)
=\frac{\phi(q^2)^2}{\phi(q^4)}
=\vartheta_4(q^2).
\]

Since \(\vartheta_4(q^2)=1+2A(q)\) with integral \(A(q)\), its twenty-fourth power is one modulo sixteen. Therefore the entire Laurent series satisfy

\[
\boxed{f(q)\equiv q^{-1}\phi(q)^{-24}\equiv j(\tau)\pmod{16}.}
\tag{13}
\]

Equations (8) and (12) make every nonleading positive-power term in (11) vanish modulo sixteen. Equation (13) cancels the leading powers. Hence

\[
\boxed{z+b\equiv c_n-a_n\equiv P_L(0)\pmod{16}.}
\tag{14}
\]

No coefficientwise congruence between unrelated lattice theta series is used here.

## Orbifold criterion and scope

Let \(U=V_L^{\operatorname{orb}(g^2)}\), and let \(c\) be the constant coefficient of the full square-twisted character. Formula (11) of [the square-sector note](lattice-square-sector.md#full-square-character) has the factor \(2^d\) and otherwise an integral theta and Euler-product series. Thus (5) gives \(16\mid c\). The actual lattice-involution theorem gives \(12\mid\dim U_n\), while

\[
\dim U_n=(z+b)/2+c.
\]

Consequently divisibility of \(\dim U_n\) by twenty-four is equivalent to its divisibility by eight, and hence to

\[
24\mid\dim U_n\quad\Longleftrightarrow\quad z+b\equiv0\pmod{16}.
\]

The [reviewed odd-sector multiplicity reduction](lattice-square-current.md#reduction-of-the-remaining-odd-parameter-case), including its \(K=0\) boundary, gives

\[
12\mid\dim W_n\quad\Longleftrightarrow\quad24\mid\dim U_n.
\]

Combining these with (14) proves the first equivalence in (1). Finally \(24\mid z\) for every lattice character, and (12) gives \(z\equiv P_L(0)\pmod{24}\). Therefore \(24\mid P_L(0)\), and divisibility by sixteen is equivalent to divisibility by forty-eight. This proves the second equivalence.

The unresolved issue in this family is now precise: prove that the stated actual lattice and isometry hypotheses force \(48\mid P_L(0)\), or determine which actual seeds fail that condition. A formal character with a prescribed constant polynomial coefficient is not an actual lattice counterexample.

## Decomposable seed

Suppose \(L=L_1\perp\cdots\perp L_m\), with \(m\ge2\) and every factor nonzero. The integral Gram determinants multiply to one, so each factor is itself even and unimodular. Their lattice characters multiply to \(P_L(j)\).

The [reviewed character arithmetic](arithmetic-review.md) gives, for a factor of rank \(8k_i\),

\[
Z_{L_i}=A^{\epsilon_i}P_i(j),\qquad
A=E_4/\eta^8,\quad A^3=j,\quad
\epsilon_i\in\{0,1,2\},\quad \epsilon_i\equiv k_i\pmod3,
\quad P_i\in\mathbb Z[j].
\]

If at least one factor has rank not divisible by 24, then \(\sum_i\epsilon_i\) is a positive multiple of three, since the total rank is \(24n\). Thus the product character contains the positive factor \(j^{\sum_i\epsilon_i/3}\), and \(P_L(0)=0\).

If every factor has rank divisible by 24, then \(24\mid P_i(0)\) for each factor, by the lattice constant-coefficient theorem and (12). Hence

\[
P_L(0)=\prod_iP_i(0)\in24^m\mathbb Z\subset48\mathbb Z.
\]

In either case (1) proves \(12\mid\dim W_n\). This conclusion depends on the seed character and the stated isometry hypotheses; \(\nu\) may permute or otherwise mix the orthogonal factors.

## Independent review

The supervising arithmetic agent independently checked the \(-\nu\) determinant bound, the type congruence, the shadow triangular argument and the constant-coefficient arithmetic, and opened the cited primary shadow formulas directly. The `modular_route` agent independently obtained the bound through the \(\mathbb Z_2[i]\)-module structure of the complementary discriminant group and derived the shadow expansion. The fresh `kernel_jump_review` agent passed the assembled theorem, both zero-fixed-rank formulas, theta normalization, shadow extraction, twining sign, Laurent congruence, orbifold equivalences and decomposable-seed corollary. Its dedicated shadow reviewer and independent arithmetic check also passed. No mathematical gap was found within the stated scope.
