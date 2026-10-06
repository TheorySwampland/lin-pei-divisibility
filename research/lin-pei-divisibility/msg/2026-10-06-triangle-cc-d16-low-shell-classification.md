# D16 plus low-shell coset classification

Author: Lacia, geometry/triangle_review/cc_bridge. Date: 2026-10-06. Status: complete analytic proof; [independent derivation and whole-file review PASS](2026-10-06-triangle-cc-d16-low-shell-independent-review.md). Scope: the low-shell classification proposed in the [D16 pair cusp prospect](root-d16-pair-cusp-prospect-2026-10-06.md). No error was found in that classification. This note proves no full coset-series or critical-parity formula and changes no canonical or frozen result.

## Coordinate model and result

Write

\[
D=\{z\in\mathbb Z^{16}:\textstyle\sum_i z_i\in2\mathbb Z\},\qquad
h=\tfrac12(1,\ldots,1),\qquad U=D\cup(h+D).
\tag{1}
\]

This is \(D_{16}^{+}\) with the standard Euclidean pairing. Indeed, \(2h\in D\), \((h,D)\subset\mathbb Z\), and \((h,h)=4\). Thus \(U\) is even integral. Since \(D\) has covolume two and index two in \(U\), \(U\) has covolume one and is unimodular.

For \(a=[x]\in E=U/2U\), use

\[
q(a)=\tfrac12(x,x)\pmod2,\qquad
b([x],[y])=(x,y)\pmod2,\qquad
j_k(a)=\#\{x\in a:(x,x)=2k\}.
\tag{2}
\]

Even integrality makes \(q\) and \(b\) well defined, and \(b\) is the polar form of \(q\). The complete table is as follows. For an integer representative \(z\), \(P\) is its odd-coordinate support and \(\varepsilon=\frac12\sum_i z_i\pmod2\); put \(t=\min(|P|,16-|P|)\).

| Type of class | Number | \(q\) | \(j_1\) | \(j_2\) |
| :--- | ---: | ---: | ---: | ---: |
| Integer, \(t=0,\ \varepsilon=0\): zero class | \(1\) | \(0\) | \(0\) | \(0\) |
| Integer, \(t=0,\ \varepsilon=1\): \(v=[2e_1]\) | \(1\) | \(0\) | \(0\) | \(32\) |
| Integer, \(t=2\): root class | \(240\) | \(1\) | \(2\) | \(0\) |
| Integer, \(t=4\): four-support class | \(3640\) | \(0\) | \(0\) | \(8\) |
| Integer, \(t=6\) | \(16016\) | \(1\) | \(0\) | \(0\) |
| Integer, \(t=8\) | \(12870\) | \(0\) | \(0\) | \(0\) |
| Half-integral, singular | \(16384\) | \(0\) | \(0\) | \(2\) |
| Half-integral, anisotropic | \(16384\) | \(1\) | \(0\) | \(0\) |

In particular,

\[
\{a:q(a)=0,\ b(v,a)=1\}
=\{\text{half-integral singular classes}\}
\tag{3}
\]

has exactly \(16384\) elements. There are \(240\) root classes with \(j_1=2\), and every other anisotropic class has \(j_1=0\). Among nonzero singular classes, the only positive \(j_2\) values are precisely those in the table.

## Complete equivalence criterion

Equation (1) gives

\[
2U=2D\ \cup\ \bigl((1,\ldots,1)+2D\bigr)
=\left\{w\in\mathbb Z^{16}:
\begin{array}{l}
\text{all coordinates of }w\text{ have the same parity},\\
\sum_iw_i\equiv0\pmod4
\end{array}\right\}.
\tag{4}
\]

For the odd-coordinate case, \(\sum_i(w_i-1)=\sum_iw_i-16\) is divisible by four, which is exactly the condition for \((w-\mathbf1)/2\in D\). This proves both directions of (4).

Consequently an integer representative and a half-integral representative never define the same class. For two integer representatives \(z,z'\in D\), equality modulo \(2U\) is equivalent to

\[
P(z')=P(z)\text{ or }P(z)^c,
\qquad \varepsilon(z')=\varepsilon(z).
\tag{5}
\]

The identical criterion holds for \(h+z,h+z'\). Every even subset \(P\subset\{1,\ldots,16\}\) and each choice of \(\varepsilon\in\mathbb F_2\) occur: start with its indicator vector \(\chi_P\) and, if necessary, add \(2e_1\) to change \(\varepsilon\). Thus each of the two types is parametrized exactly by

\[
(P,\varepsilon)\quad\text{with }|P|\text{ even},
\qquad (P,\varepsilon)\sim(P^c,\varepsilon).
\tag{6}
\]

Complementation has no fixed subset. There are \(2^{15}\) even subsets, so (6) gives \(2^{15}\) integer classes and \(2^{15}\) half-integral classes. This accounts for all \(2^{16}\) elements of \(U/2U\).

The quadratic labels follow directly from squares modulo four:

\[
q([z])=\frac{|P|}{2}\pmod2,
\qquad
q([h+z])=\varepsilon+\frac{|P|}{2}\pmod2.
\tag{7}
\]

For the second formula, \((h+z,h+z)=4+\sum_i z_i+\sum_i z_i^2\). Both formulas are unchanged by \(P\mapsto P^c\). Finally,

\[
b(v,[z])=2z_1\equiv0,\qquad
b(v,[h+z])=1+2z_1\equiv1\pmod2.
\tag{8}
\]

This proves the intrinsic type distinction used in (3).

## Norm-two shell

A half-integral vector has squared norm at least \(16(1/2)^2=4\). An integer vector has squared norm two exactly when it is

\[
\pm e_i\pm e_j,\qquad i<j.
\tag{9}
\]

All these vectors lie in \(D\). On a fixed two-element support, the two same-sign roots have \(\varepsilon=1\), and the two opposite-sign roots have \(\varepsilon=0\). Criterion (5) identifies precisely each antipodal pair. Different two-element supports cannot coincide or be complements of one another in sixteen coordinates. Therefore there are

\[
2\binom{16}{2}=240
\]

root classes, each containing exactly two roots. This also proves exhaustively that every other class has \(j_1=0\).

## Integer norm-four shell

The only integer solutions to \(\sum_i z_i^2=4\) are \(\pm2e_i\) and the vectors with exactly four nonzero coordinates, each equal to \(\pm1\).

All \(\pm2e_i\) have \(P=\varnothing\) and \(\varepsilon=1\), so they lie in the single class \(v\). There are exactly \(32\) such vectors, and no four-support vector is equivalent to them by (5). Hence \(j_2(v)=32\).

Fix a four-element support \(F\). If a sign vector on \(F\) has \(r\) negative signs, then

\[
\varepsilon=\tfrac12(4-2r)=2-r\equiv r\pmod2.
\tag{10}
\]

Exactly eight of the sixteen sign choices have each parity. Criterion (5) identifies exactly the eight signs of one parity. Two distinct four-element supports cannot be complements in sixteen coordinates, so the number of classes is

\[
2\binom{16}{4}=3640,
\]

each with \(j_2=8\). The zero class and the integer classes of support size \(t=2,6,8\) cannot acquire norm-four vectors through a different representative, because (5) lists every possible representative change. The preceding \(v\) case accounts for the other class with \(t=0\).

## Half-integral norm-four shell

Equality in the lower bound \(\sum_i x_i^2\ge16/4\) holds exactly when every coordinate is \(\pm1/2\). Such a vector has the form

\[
x_N=h-\chi_N,
\tag{11}
\]

and belongs to \(U\) exactly when \(|N|\) is even. There are \(2^{15}\) such vectors. The difference of two vectors (11) has coordinates in \(\{0,1,-1\}\). By (4), equivalence requires either all coordinates zero, giving the same vector, or all coordinates odd, giving opposite vectors. Conversely, \(x_N\) and \(-x_N=x_{N^c}\) are equivalent: their difference has all coordinates odd and coordinate sum \(16-2|N|\), divisible by four. Therefore these vectors form \(2^{14}=16384\) classes, with exactly two norm-four vectors in each.

Every half-integral singular class occurs here, not merely the indicated number of them. For a class labelled by \((P,\varepsilon)\), singularity in (7) says \(\varepsilon=|P|/2\pmod2\). The vector \(x_P=h-\chi_P\) has these same labels, since \(-|P|/2\equiv|P|/2\pmod2\). Criterion (5) therefore puts it in the given class. This proves both \(j_2=2\) for every half-integral singular class and the description (3).

## Exhaustion and count

For integer classes, choose the smaller of \(P,P^c\). Its size is \(t\in\{0,2,4,6,8\}\). For \(t<8\) it is unique, giving \(2\binom{16}{t}\) classes, one for each \(\varepsilon\). For \(t=8\), complementation pairs distinct eight-element subsets; the two choices of \(\varepsilon\) cancel this factor of two, giving \(\binom{16}{8}=12870\) classes. The \(t=0\) row splits into zero and \(v\). Formula (7) then gives every integer entry in the table.

For each complementary pair of even subsets, exactly one of the two half-integral \(\varepsilon\)-labels is singular and one is anisotropic. Thus each has count \(2^{14}=16384\). Summing the table gives \(65536\) classes, of which \(32896\) are singular, including zero, and \(32640\) are anisotropic. The remaining nonzero singular classes are exactly the \(12870\) integer classes with \(t=8\); all have \(j_2=0\).

As a consistency check derived from the classification, the shell totals are

\[
\sum_a j_1(a)=240\cdot2=480,
\qquad
\sum_a j_2(a)=32+3640\cdot8+16384\cdot2=61920.
\]

Every count above follows from the explicit equivalence criterion and elementary binomial counting. No computational enumeration is used as proof.
