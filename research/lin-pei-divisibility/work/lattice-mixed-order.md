# Lattice orbifold of mixed order

The full [entry](../ENTRY.md) and [fixed problem](../input/problem.md) were read, and the Markdown skill is applied. This note proves further actual cyclic lattice-orbifold cases by using two different canonical subgroup towers. Each application of a lattice theorem has lattice input; subsequent steps use congruences valid for internal automorphisms of general holomorphic VOAs.

The [later elliptic congruence theorem](cyclic-elliptic-congruence.md) extends the order coverage to arbitrary powers of primes other than two and three, with explicit conditions on those two valuations. The canonical factor lemma here remains its actual tower input; the earlier order list below is a retained special case.

## Result

Let \(L\) be positive definite, even, and unimodular of rank \(24n\), with \(n\ge1\). Let \(g\in\operatorname{Aut}(V_L)\) have actual finite order \(N\) and type zero, and let \(W=V_L^{\operatorname{orb}(g)}\) be its canonical orbifold. Then

\[
\boxed{12\mid n\dim W_n}
\tag{1}
\]

holds for

\[
N\in\{6,12,14,28,26,52\}.
\tag{2}
\]

More generally, if every type-zero automorphism of lattice VOAs of order \(m\) is already known to satisfy (1), then the same is true for order \(5^a m\), for every \(a\ge0\). No coprimality assumption on \(5^a\) and \(m\) is needed. Applying this to the completed prime and order-four theorems, and to (2), gives the explicit family

\[
\boxed{N=5^a m,\qquad a\ge0,\qquad
m\in\{1,4,6,12,14,26,28,52\}\cup\{\text{all primes}\}.}
\tag{3}
\]

Order six has the stronger bounds

\[
4\mid\dim W_n\quad\text{for every }n,
\qquad
12\mid\dim W_n\quad\text{if }3\nmid n.
\tag{4}
\]

The proof does not identify the intermediate orbifolds with lattice VOAs and does not assume general divisibility preservation under an internal involution or an internal order-three automorphism.

## Canonical cyclic factor

The following lemma applies to a strongly rational holomorphic VOA \(V\) of central charge \(24n\), provided the nonvacuum fixed-point modules for the original cyclic action have positive conformal weights. For lattice input, this positivity will be verified below.

Let \(g\) have order \(N=ab\) and type zero. Use the compatible type-zero normalization of [EMS, Theorem 5.13](https://arxiv.org/html/1507.08142v3#S5), and denote the irreducible \(V^{\langle g\rangle}\)-modules by \(X_{ij}\), with indices modulo \(N\). Their fusion and conformal-weight form are

\[
X_{ij}\boxtimes X_{kl}=X_{i+k,j+l},
\qquad q(i,j)=ij/N\pmod1.
\tag{5}
\]

The canonical full orbifold is \(W=\bigoplus_{i\bmod N}X_{i0}\). The subgroup automorphism \(h=g^b\), of order \(a\), has type zero, and its canonical orbifold is

\[
U_a=V^{\operatorname{orb}(g^b)}
=\bigoplus_{x\bmod a}\ \bigoplus_{y\bmod b}X_{bx,ay}.
\tag{6}
\]

There is a specific automorphism \(k\) of \(U_a\), of order \(b\), defined by

\[
k\big|_{X_{bx,ay}}=e^{2\pi i y/b}\operatorname{id}.
\tag{7}
\]

It extends the action of \(g\) on \(V^{\langle g^b\rangle}\). It has type zero and satisfies

\[
\boxed{U_a^{\operatorname{orb}(k)}\cong W.}
\tag{8}
\]

This isomorphism fixes their common subVOA \(\bigoplus_{x\bmod a}X_{bx,0}\). The assertion holds for every factorization \(N=ab\), including when \(\gcd(a,b)>1\).

To prove (6), start with the isotropic subgroup \(J=\langle(0,a)\rangle\) of order \(b\). Its extension is \(V^{\langle g^b\rangle}\). By [EMS, Theorem 4.2 and its proof](https://arxiv.org/html/1507.08142v3#S4), the extension's irreducible modules are the sums indexed by cosets in \(J^\perp/J\). Here they are

\[
\bigoplus_{y\bmod b}X_{bx,z+ay},
\qquad x,z\bmod a,
\qquad q=xz/a\pmod1.
\]

The original VOA is the sum with \(x=0\), and \(g^b\) has eigenvalue \(e^{2\pi iz/a}\) there. This is the type-zero cyclic quadratic module of order \(a\). Its canonical orbifold selects \(z=0\), giving (6). In particular this selection is made by the compatible eigenlabel, not by taking every integer-weight constituent of a non-generator twisted sector.

The phases in (7) form a character of the isotropic subgroup indexing (6), so they define a VOA automorphism. Its fixed subVOA is the extension for

\[
I=\langle(b,0)\rangle.
\]

The corresponding quotient quadratic module is

\[
I^\perp/I
=\{(i,ay):i\bmod N,\ y\bmod b\}/\langle(b,0)\rangle
\cong\mathbb Z_b^2,
\qquad q(x,y)=xy/b\pmod1.
\tag{9}
\]

Its modules can be written explicitly as

\[
Y_{xy}=\bigoplus_{z\bmod a}X_{x+bz,ay},
\qquad x,y\bmod b.
\tag{10}
\]

Then \(U_a=\bigoplus_yY_{0y}\), with \(k\)-eigenvalue \(e^{2\pi iy/b}\), and the canonical zero-eigenlabel extension is

\[
\bigoplus_xY_{x0}=\bigoplus_{i\bmod N}X_{i0}=W.
\]

This also fixes the phase when \(b\) is composite. In the generator twisted row \(x=1\), the conformal weight of \(Y_{1y}\) is \(y/b\pmod1\); its unique integer-weight constituent is \(Y_{10}\). The compatible canonical normalization selects this constituent, and the additive fusion rule forces \(Y_{x0}=Y_{10}^{\boxtimes x}\) for every \(x\). No assertion about uniqueness of all isotropic subgroups of a composite quadratic module is needed.

Every nonzero coset in either quotient excludes \((0,0)\), so its constituents all have positive conformal weights by hypothesis. Thus positivity is inherited at each stage. EMS Theorem 4.2 supplies strong rationality of the fixed extensions, and Theorem 5.16 supplies the actual holomorphic extensions. These arguments justify iterating the factor lemma.

## Positivity for lattice input

For an arbitrary finite-order automorphism of a positive-definite lattice VOA, the [audited normal-form theorem](lattice-normal-form.md) gives a standard lattice lift times a rational shift. The same applies to each nonidentity power. The general shifted twisted-module construction in [Möller–Scheithauer, §2.2](https://www.mathematik.tu-darmstadt.de/media/algebra/homepages/scheithauer/publications/Geometric_classification.pdf) gives a positive moving-oscillator contribution whenever the underlying lattice isometry is nontrivial. If that isometry is trivial, a nonidentity torus automorphism has a shifted momentum coset excluding zero, hence positive minimum energy. Nonvacuum untwisted eigenspaces also have positive weight.

Thus all nonvacuum \(X_{ij}\) are positive for the lattice input considered here. The original orbifold and every stage of the factor lemma are actual simple, self-contragredient, rational, \(C_2\)-cofinite, CFT-type holomorphic VOAs of central charge \(24n\).

## Arithmetic carried by a quotient

Write \(d(V)=\dim V_n\) for every VOA at the fixed central charge \(24n\). The independently reviewed [internal prime congruences](involution-route.md#odd-prime-complement) give the following implications for actual canonical type-zero orbifolds:

| Internal order | Congruence used | Divisibility preserved |
| --- | --- | --- |
| \(2\) | \(d'\equiv2d\pmod3\) | \(3\mid nd\) |
| \(3\) | \(d'\equiv3d\pmod8\) | \(4\mid nd\) |
| \(5\) | \(d'\equiv5d\pmod{12}\) | \(12\mid nd\) |
| \(7\) | \(d'\equiv7d\pmod8\) | \(4\mid nd\) |
| \(13\) | \(d'\equiv d\pmod4\) | \(4\mid nd\) |

Each listed multiplier is a unit modulo the indicated modulus. For order two, the congruence follows from \(d'\equiv2d-3e\pmod{24}\). All uses concern the canonical quotient specified by (7).

The factor lemma permits iteration without asserting that an intermediate VOA is a lattice VOA. In particular, an internal canonical type-zero quotient of order \(2^a\) preserves \(3\mid nd\), and one of order \(5^a\) satisfies

\[
d'\equiv5^a d\pmod{12}.
\tag{11}
\]

The primes \(3,7,13\) preserve the required factor \(4\mid nd\) when iterated, but these congruences alone do not preserve the missing factor of three. A factor \(13\) also does not furnish a general congruence modulo eight.

## Order six

Let \(N=6\). First form

\[
U_2=V_L^{\operatorname{orb}(g^3)}
=\bigoplus_{i\in\{0,3\},\ j\in\{0,2,4\}}X_{ij}.
\]

The [lattice involution theorem](lattice-involution.md) gives \(12\mid d(U_2)\). Its residual canonical automorphism has order three, so

\[
d(W)\equiv3d(U_2)\pmod8,
\qquad 4\mid d(W).
\tag{12}
\]

Independently, form

\[
U_3=V_L^{\operatorname{orb}(g^2)}
=\bigoplus_{i\in\{0,2,4\},\ j\in\{0,3\}}X_{ij}.
\]

The [odd-prime lattice theorem](lattice-shift.md) gives \(24\mid d(U_3)\) when \(3\nmid n\), and always gives the full target \(12\mid nd(U_3)\). Its residual canonical involution preserves \(3\mid nd\). Therefore

\[
3\mid nd(W).
\tag{13}
\]

Combining (12) and (13) proves (1) and the stronger statement (4). These two towers reach the same \(W\) by (8); no unrelated intermediate orbifold is substituted.

## Order twice or four times an odd prime

Let \(a\in\{2,4\}\), \(p\in\{3,7,13\}\), and \(N=ap\). In the first tower, form the lattice-input orbifold

\[
U_a=V_L^{\operatorname{orb}(g^p)}.
\]

The lattice involution theorem for \(a=2\), and the [completed lattice order-four theorem](even-charge-orbit.md#completion-of-the-order-four-lattice-case) for \(a=4\), give

\[
12\mid nd(U_a).
\]

The residual order-\(p\) congruence preserves \(4\mid nd\), so \(4\mid nd(W)\).

For the other prime factor, use the second tower

\[
U_p=V_L^{\operatorname{orb}(g^a)}.
\]

The odd-prime lattice theorem gives \(3\mid nd(U_p)\). The residual order \(a\) is either an involution or the specific canonical tower of two involutions furnished by the factor lemma. It therefore preserves \(3\mid nd\), giving \(3\mid nd(W)\). The two coprime divisors now yield (1), proving all six orders in (2).

Only the first step in either tower invokes a lattice theorem. The intermediate \(U_a\) and \(U_p\) can be nonlattice VOAs; their quotient steps use the internal congruences above.

## Multiplication by a power of five

Suppose order \(m\) is known to satisfy (1) for every actual type-zero lattice-VOA automorphism. Let \(g\) have order \(N=5^a m\). The automorphism \(g^{5^a}\) has exact order \(m\), is type zero, and has lattice input. Set

\[
U_m=V_L^{\operatorname{orb}(g^{5^a})}.
\]

The assumed theorem gives \(12\mid nd(U_m)\). By the factor lemma, its specific residual order-\(5^a\) automorphism has canonical orbifold \(W\). Iterating the order-five congruence gives

\[
d(W)\equiv5^a d(U_m)\pmod{12},
\]

and hence (1). This proves the enlargement used in (3), even when \(5\mid m\). The order-one starting case is the lattice VOA itself, whose distinguished dimension is divisible by 24.

## Scope and review

The theorem concerns cyclic type-zero automorphisms of lattice input, including arbitrary finite shifts and presentations with lift doubling. It does not prove preservation under arbitrary internal orbifolds, does not cover every composite order, and does not allow further factors such as \(3^a\) merely because their internal congruence preserves the two-primary part. The original universal VOA problem remains separate.

The `gaussian_subspace` reviewer independently checked the two order-six towers, their quotient quadratic modules, compatible eigenlabels, positivity, and both complementary congruences. It then checked the general factor lemma without coprimality, including the generator-sector argument fixing the phase for composite quotients, and the full scope of the \(2p\), \(4p\), and \(5^a m\) deductions. Its further independent review agreed. Final mathematical review status: **PASS**.
