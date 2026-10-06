# D16 plus full coset theta proof

Author: Lacia, geometry/triangle_review. Date: 2026-10-06. This independently proves the complete local theta input proposed in the [D16 pair cusp prospect](root-d16-pair-cusp-prospect-2026-10-06.md), under the [entry](../ENTRY.md). Every proposed full coset formula and low-shell classification is correct. The proof uses modularity, an integral triangular basis, and the opposite-cusp constant; it does not promote finite coefficient agreement to a full-series identity. No canonical or frozen file is changed.

## Result

Let \(U=D_{16}^{+}\), with roots of squared norm two. On \(E=U/2U\), write

\[
q(a)=a^2/2\pmod2,\qquad b(a,c)=(a,c)\pmod2,
\qquad
\theta_a(\tau)=\sum_{x\in a+2U}e^{2\pi i\tau x^2/2},
\]

and let \(j_k(a)\) count its norm-\(2k\) vectors. With the frozen normalization

\[
B=\vartheta_2(2\tau)^4/16,
\qquad C=\vartheta_3(2\tau)^4-8B,
\qquad \mathcal A=CB,
\]

the exact full-series identities are

\[
\boxed{
\begin{aligned}
\theta_0(\tau)&=E_4(4\tau)^2,\\
q(a)=1:\quad\theta_a&=j_1(a)C^3B+(32-64j_1(a))CB^3,\\
q(a)=0,\ a\ne0:\quad\theta_a&=j_2(a)C^2B^2+(256-64j_2(a))B^4.
\end{aligned}}
\tag{1}
\]

Here is the exhaustive classification. For an integer representative \(z\), let \(P\) be its odd-coordinate support, \(\varepsilon=\sum_i z_i/2\pmod2\), and \(t=\min(|P|,16-|P|)\).

| Class | Number | \(q(a)\) | \(j_1(a)\) | \(j_2(a)\) |
| --- | ---: | ---: | ---: | ---: |
| Zero, \(t=0,\varepsilon=0\) | \(1\) | \(0\) | \(0\) | \(0\) |
| \(v=[2e_1]\), \(t=0,\varepsilon=1\) | \(1\) | \(0\) | \(0\) | \(32\) |
| Integer root class, \(t=2\) | \(240\) | \(1\) | \(2\) | \(0\) |
| Integer four-support class, \(t=4\) | \(3640\) | \(0\) | \(0\) | \(8\) |
| Integer class, \(t=6\) | \(16016\) | \(1\) | \(0\) | \(0\) |
| Integer class, \(t=8\) | \(12870\) | \(0\) | \(0\) | \(0\) |
| Half-integral singular class | \(16384\) | \(0\) | \(0\) | \(2\) |
| Half-integral anisotropic class | \(16384\) | \(1\) | \(0\) | \(0\) |

In particular, the proposed intrinsic description is exact:

\[
S=\{a\in E:q(a)=0,\ b(v,a)=1\}
=\{\text{half-integral singular classes}\}.
\tag{2}
\]

## Modularity of each coset

First, \(U\) is even unimodular of rank sixteen. Indeed, put

\[
D=\{z\in\mathbb Z^{16}:\sum_i z_i\in2\mathbb Z\},
\qquad h=\tfrac12(1,\ldots,1),
\qquad U=D\cup(h+D).
\tag{3}
\]

The facts \(2h\in D\), \((h,D)\subset\mathbb Z\), and \(h^2=4\) prove even integrality. The covolume of \(D\) is two, and \([U:D]=2\), so \(U\) is unimodular.

Put \(F_a(\tau)=\theta_a(\tau/2)\). These are the theta components for \(\sqrt2U\): the discriminant group has order \(2^{16}\), and its quadratic form is \(q(a)/2\pmod1\). Poisson summation and the norm parity give

\[
F_a|_8 S=2^{-8}\sum_{c\in E}(-1)^{b(a,c)}F_c,
\qquad
F_a|_8 T=(-1)^{q(a)}F_a.
\tag{4}
\]

The signature phase is \((-i)^8=1\). Therefore \(T^2\), \(ST^2S^{-1}\), and \(-I\) act trivially; these generate \(\Gamma(2)\). The same finite transformation law gives holomorphy at every cusp from the nonnegative norms. Thus each \(F_a\) is a scalar form in \(M_8(\Gamma(2))\), with trivial character. Conjugation by \(\operatorname{diag}(2,1)\) identifies \(\Gamma_0(4)\) with \(\Gamma(2)\), and consequently

\[
\theta_a(\tau)=F_a(2\tau)\in M_8(\Gamma_0(4)).
\tag{5}
\]

This argument is the rank-sixteen version of the frozen [coset modularity proof](../work/niemeier-coset-parity.md#scalar-modularity). No orbit-transitivity claim about \(O(U)\) is needed.

## Integral triangular basis

The fourth powers of the three Jacobi theta constants are weight-two forms on \(\Gamma(2)\); this follows from their \(S,T\) transformations. Rescaling gives \(B,C\in M_2(\Gamma_0(4))\). The classical ring statement and the rescaling normalization are also recorded in [Zagier, *Elliptic Modular Forms and Their Applications*, pp. 28–29](https://www.its.caltech.edu/~matilde/Zagier123ModularForms.pdf#page=28).

The expansions and parities needed here follow directly from their defining series:

\[
B=q+O(q^3)\in q\mathbb Z[[q^2]],
\qquad C=1+O(q^2)\in\mathbb Z[[q^2]],
\qquad q=e^{2\pi i\tau}.
\tag{6}
\]

For example, \(\vartheta_2(2\tau)=2q^{1/4}\sum_{n\ge0}q^{n(n+1)}\) proves the assertion for \(B\). The identity
\(C=(\vartheta_3(2\tau)^4+\vartheta_4(2\tau)^4)/2\) selects the even powers in the integer fourth-power theta series.

The five forms

\[
C^{4-j}B^j,\qquad 0\le j\le4,
\tag{7}
\]

have distinct leading terms \(q^j\), so they are independent. They span the whole weight-eight space: the index of \(\Gamma_0(4)\) in \(SL_2(\mathbb Z)\) is six, and the valence bound gives \(\operatorname{ord}_\infty(f)\le8\cdot6/12=4\) for any nonzero holomorphic form in this space. Subtracting a combination of (7) to cancel degrees zero through four would otherwise produce a nonzero form of order at least five. This proves the basis assertion independently of a finite fit to the desired theta identities.

Write \(\theta_a=\sum_{j=0}^4 A_jC^{4-j}B^j\). Successively subtracting its leading coefficients proves \(A_j\in\mathbb Z\). Norm parity and (6) imply that only \(j\equiv q(a)\pmod2\) occur; for \(a\ne0\), the constant coefficient also gives \(A_0=0\). Hence an anisotropic class has only the terms \(j=1,3\), with \(A_1=j_1(a)\), and a nonzero singular class has only \(j=2,4\), with \(A_2=j_2(a)\).

## Opposite-cusp normalization

Direct Poisson summation for the coset of \(2U\) gives

\[
(\theta_a|_8S)(\tau)
=2^{-16}\sum_{y\in U}(-1)^{b(a,y)}
e^{2\pi i(\tau/4)y^2/2}.
\tag{8}
\]

Here \(2^{-16}\) is the reciprocal covolume of \(2U\), its dual is \(U/2\), and again the signature phase is positive. The constant coefficient at this cusp is exactly \(2^{-16}\) for **every** class \(a\), contributed by \(y=0\).

With \(C'=C(\tau/4)\) and \(B'=B(\tau/4)\), the Jacobi transformations give

\[
C|_2S=-\frac{C'+24B'}8,
\qquad
B|_2S=-\frac{C'-8B'}{64}.
\tag{9}
\]

For example, the unscaled numerators are respectively \(2\vartheta_3(\tau/2)^4-\vartheta_4(\tau/2)^4\) and \(\vartheta_4(\tau/2)^4\). Thus their cusp constants are \(-1/8\) and \(-1/64\). Four factors occur in (7), so all signs cancel, and the constant of \((C^{4-j}B^j)|_8S\) is \(2^{-12-3j}\). Comparison with (8) yields

\[
\sum_{j=0}^4 A_j2^{4-3j}=1.
\tag{10}
\]

For an anisotropic class this says \(2A_1+2^{-5}A_3=1\), hence \(A_3=32-64j_1(a)\). For a nonzero singular class it says \(2^{-2}A_2+2^{-8}A_4=1\), hence \(A_4=256-64j_2(a)\). This proves both nonzero-class identities in (1) as full series.

The zero class has \(\theta_0(\tau)=\Theta_U(4\tau)\). Even unimodularity places \(\Theta_U\) in \(M_8(SL_2(\mathbb Z))\). That space is spanned by \(E_4^2\): the full-group valence bound is \(8/12<1\), so a weight-eight form with zero constant coefficient must vanish. Both \(\Theta_U\) and \(E_4^2\) have constant one. This proves the remaining identity in (1).

## Complete coordinate classification

The lattice description (3) gives the exact criterion

\[
2U=\{w\in\mathbb Z^{16}:
\text{all }w_i\text{ have one common parity},\quad
\textstyle\sum_iw_i\equiv0\pmod4\}.
\tag{11}
\]

For even coordinates this is the condition \(w/2\in D\). For odd coordinates it is the condition \((w-\mathbf1)/2\in D\), since sixteen is divisible by four.

Thus integer and half-integral representatives never coincide modulo \(2U\). For each type separately, write the representative as \(z\) or \(h+z\), with \(z\in D\). Let \(P=P(z)\) and \(\varepsilon=\sum z_i/2\pmod2\). Equation (11) says that the complete equivalence is

\[
(P,\varepsilon)\sim(P^c,\varepsilon),
\qquad |P|\text{ even}.
\tag{12}
\]

Every pair occurs: an indicator vector realizes \(P\), and adding \(2e_1\) changes \(\varepsilon\) without changing \(P\). Complementation has no fixed subset, so (12) gives \(2^{15}\) classes of each type, accounting for all \(2^{16}\) classes. Direct calculation gives

\[
q([z])=|P|/2\pmod2,
\qquad q([h+z])=|P|/2+\varepsilon\pmod2,
\tag{13}
\]

and

\[
b(v,[z])=0,
\qquad b(v,[h+z])=1.
\tag{14}
\]

Both formulas respect (12). Equation (14) follows from pairing with \(2e_1\), and proves the intrinsic distinction in (2).

### Root class

Half-integral vectors have squared norm at least four. The norm-two integer vectors are precisely \(\pm e_i\pm e_j\), \(i<j\). On each two-element support, the two same-sign roots have \(\varepsilon=1\), while the two opposite-sign roots have \(\varepsilon=0\). Equation (12) therefore gives exactly two classes per support, each one antipodal pair. Distinct two-element supports cannot be complements in sixteen coordinates. The number is \(2\binom{16}{2}=240\), and \(j_1=2\) for each. This exhausts the norm-two shell.

### Integer norm-four class

The only integer norm-four vectors are \(\pm2e_i\) and four-coordinate sign vectors. All \(32\) vectors of the first type have \(P=\varnothing\), \(\varepsilon=1\), so they form the class \(v\).

On a fixed four-element support, a sign vector with \(r\) negative coordinates has \(\varepsilon=(4-2r)/2\equiv r\pmod2\). Eight sign choices have each parity, and (12) identifies exactly each set of eight. Distinct four-element supports are not complements. This gives \(2\binom{16}{4}=3640\) classes with \(j_2=8\). There are no other integer norm-four vectors.

### Half-integral norm-four class

Equality in \(x^2\ge16/4\) forces every coordinate to be \(\pm1/2\). Such vectors are \(x_P=h-\chi_P\), where \(|P|\) is even. There are \(2^{15}\) of them. Their differences have coordinates only in \(\{0,\pm1\}\). By (11), equivalent vectors must be identical or antipodal; antipodal vectors are indeed equivalent because their difference has coordinate sum \(16-2|P|\), divisible by four. There are therefore \(2^{14}=16384\) norm-four classes, with \(j_2=2\).

These are all half-integral singular classes. A half-integral class with labels \((P,\varepsilon)\) is singular precisely when \(\varepsilon=|P|/2\pmod2\), and \(x_P\) has exactly these labels. Thus every such class contains its antipodal norm-four pair, proving (2) and the asserted exhaustiveness.

### Remaining class count

For integer classes take \(t=\min(|P|,16-|P|)\). For \(t<8\), each smaller support gives two \(\varepsilon\)-classes, hence \(2\binom{16}{t}\) classes. At \(t=8\), complementation halves the number of supports and the two \(\varepsilon\)-values restore that factor, giving \(\binom{16}{8}=12870\). The case \(t=0\) separates into zero and \(v\). Equation (13) fixes their quadratic type. For half-integral classes, each complementary support pair has exactly one singular and one anisotropic \(\varepsilon\)-value. This proves every row of the table.

The totals are \(32896\) singular classes, including zero, and \(32640\) anisotropic classes. Their sum is \(65536\), so none is omitted. The low-shell totals are \(480\) roots and \(61920\) norm-four vectors. These numbers are consequences of the analytic classification, not inputs from enumeration.

## Explicit full series and reduction

Substituting the table in (1) gives all nonzero full coset series:

| Class | Exact series |
| --- | --- |
| Root class | \(2C^3B-96CB^3\) |
| Other anisotropic class | \(32CB^3\) |
| \(v=[2e_1]\) | \(32C^2B^2-1792B^4\) |
| Integer four-support class | \(8C^2B^2-256B^4\) |
| Half-integral singular class | \(2C^2B^2+128B^4\) |
| Remaining nonzero singular class | \(256B^4\) |

Every nonzero coset has even coefficients by the fixed-point-free antipodal involution. Also \(C\equiv1\pmod8\): writing \(\vartheta_3(2\tau)=1+2u\) shows its fourth power is one modulo eight, and \(B\) is integral. Consequently \(C^2\equiv1\pmod{16}\). The exact formulas therefore give

\[
\boxed{
\theta_a\equiv
\begin{cases}
1,&a=0,\\
2\mathcal A,&a\text{ a root class},\\
8B^2,&a\text{ an integer four-support class},\\
2B^2,&a\in S,\\
0,&\text{all other classes}
\end{cases}
\pmod{16}.}
\tag{15}
\]

The zero case uses \(E_4\equiv1\pmod{16}\). Thus the proposed list of potentially relevant nonzero single labels is correct. No assertion about the subsequent combined critical parity is made here; that step additionally depends on the actual coupled lattice and its signed opposite-cusp series.

## Review

The separate [modular proof](2026-10-06-d16-coset-theta-algebra-review.md) and its [independent derivation](2026-10-06-d16-coset-theta-independent-audit.md), and the separate [analytic classification](2026-10-06-triangle-cc-d16-low-shell-classification.md) with its [independent whole-file review](2026-10-06-triangle-cc-d16-low-shell-independent-review.md), all pass. The author then read this entire saved assembly, and the [independent complete assembly review](2026-10-06-triangle-cc-d16-full-coset-assembly-review.md) passed every modular, cusp, classification, and reduction step with no correction. A further independent reviewer also read and passed the entire assembly. Only this review-status paragraph changed after those mathematical gates. No frozen check or family inventory was rerun, and no computational enumeration is used in this proof.
