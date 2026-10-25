# Native coordinate spectrum

Research date: 2026-10-25. The [entry](../ENTRY.md) and latest checkpoint were read. The actual coordinate states have a binomial, rather than divided-power, multiplication law in the native level-zero Zhu algebra. Retaining those lower-weight terms gives a precise arithmetic finiteness criterion: the special native algebra is finite exactly when its actual coordinate relations leave finitely many points of \(\mathbb Z_p\). When the native completion is finite, its coordinate subalgebra is one free vacuum factor together with finitely many cyclic \(\pi\)-torsion factors, evaluated at distinct nonzero \(p\)-adic points.

This result does not identify the native coordinate image with the original \(C_2\)-image. That identification already fails generically in weight two for every target VOA in the problem. The theorem retains the native relation corrections and states exactly where a new comparison is still required.

## Actual algebra and scope

Work over the completion \(R\) of the selected coefficient DVR; this is flat scalar extension of the selected graded lattice, with no rescaling. Let \(\pi\) be its uniformizer, \(k\) its residue field of characteristic \(p\), and \(K\) its fraction field. Denote the actual associative native level-zero algebra by \(Z\). At three this is within the accepted [native presentation scope](native-completion-defect.md). Its generic fiber is the holomorphic vacuum algebra

\[
Z\otimes_RK=K,
\qquad Z\longrightarrow R
\tag{1}
\]

with the displayed map given by the physical vacuum action.

At two, the statements below apply if an associative native target with these same state relations is supplied. The integral state identities at two proved in the companion note do not by themselves assert associativity of the full native target; no such premise is added silently.

The [coordinate binomial theorem](coordinate-binomial-zhu.md) constructs the actual algebra map

\[
\phi:B_R\longrightarrow Z,
\qquad
B_R=\bigoplus_{m\ge0}R\binom Xm,
\qquad \binom Xm\longmapsto[q_m].
\tag{2}
\]

Here \(q_m=(-1)^m[t^m]U(z+t/z)\mathbf1\) is the same integral coordinate state used in the divided-power presentation. The coefficient algebra in (2) is closed under multiplication by the integral binomial-product formula; it is not the polynomial algebra \(R[X]\).

For the selected model, \(Z\) is generated as a left \(B_R\)-module by at most

\[
d=\prod_iL_i
\tag{3}
\]

bounded nonconformal monomial states. This follows from the filtered lifting theorem in the companion note. No centrality of \(\phi(B_R)\) inside the whole native algebra is required below.

## Binomial functions modulo a prime power

For every positive integer \(b\), evaluation gives

\[
\boxed{
B_R/\pi^bB_R
\cong\operatorname{LC}(\mathbb Z_p,R/\pi^bR),}
\tag{4}
\]

where \(\operatorname{LC}\) denotes locally constant functions. The values \(\binom\lambda m\), for \(\lambda\in\mathbb Z_p\), belong to \(\mathbb Z_p\): approximate \(\lambda\) by nonnegative integers in the fixed rational polynomial, and use that \(\mathbb Z_p\) is closed. Each finite binomial polynomial is continuous, and its reduction modulo \(\pi^b\) is locally constant.

Here is an elementary proof of (4), including the torsion assertion. If \(f=\sum_{m=0}^M a_m\binom Xm\) vanishes at every \(\lambda\) modulo \(\pi^b\), its finite differences at the nonnegative integers give \(a_m=\Delta^m f(0)\in\pi^bR\). Thus evaluation is injective on the quotient.

For surjectivity first work modulo \(\pi\). Lucas reduction identifies \(\binom\lambda{p^j}\bmod p\) with the \(j\)-th base-\(p\) digit of \(\lambda\). Products of

\[
1-\left(\binom X{p^j}-a_j\right)^{p-1}
\tag{5}
\]

therefore give the characteristic functions of residue classes modulo \(p^s\), for their specified digits \(a_j\). Every locally constant function factors through one such finite partition, so these indicators span all functions modulo \(\pi\).

Each indicator lifts to an idempotent modulo \(\pi^b\). To see this without a denominator assumption, lift it arbitrarily to an element \(e\); the error \(e^2-e\) lies in the nilpotent ideal \((\pi)\). The element \(2e-1\) is a unit, since its square is \(1+4(e^2-e)\). Successive corrections by the inverse of this unit produce an idempotent after finitely many steps, with all inverses expanded by a finite geometric series. Evaluation of this idempotent in the local ring \(R/\pi^b\) is exactly zero or one, with the prescribed reduction. Thus it is the same residue-class indicator at this modulus. Multiplying by constants in \(R/\pi^b\) proves surjectivity in (4).

## The actual closed spectral set

Put \(\overline Z=Z/\pi Z\), and define the actual reduced coordinate image

\[
C_p=\operatorname{im}(B_R/\pi B_R\longrightarrow\overline Z).
\tag{6}
\]

This is the image inside the reduced native target. It is not replaced by the reduction of the integral image without a saturation argument. Using (4), let \(J_p\) be the kernel and set

\[
S_V=\{\lambda\in\mathbb Z_p:
f(\lambda)=0\text{ for every }f\in J_p\}.
\tag{7}
\]

The set is closed. The vacuum augmentation in (1) shows that \(0\in S_V\).

For any ideal \(J\) of \(\operatorname{LC}(\mathbb Z_p,k)\), it is exactly the ideal of functions vanishing on its common zero set \(S\). Indeed, if \(f\) vanishes on \(S\), its clopen support is covered by the nonzero loci of elements of \(J\). Compactness gives a finite such cover. On the nonzero locus of a locally constant function one can invert its nonzero values; hence the indicator of that locus belongs to \(J\). Taking a finite union of these indicators and multiplying by \(f\) puts \(f\) in \(J\). Conversely every element of \(J\) vanishes on \(S\) by definition. Restriction of locally constant functions to a closed subset of \(\mathbb Z_p\) is surjective, by extending each member of a finite clopen partition. Consequently

\[
\boxed{C_p\cong\operatorname{LC}(S_V,k).}
\tag{8}
\]

In particular, this actual image is reduced, despite the possible nilpotents and torsion in the native target. Every relation in \(J_p\) retains all the lower-weight terms in the corresponding binomial polynomial of the actual \([q_m]\).

Reduction of the finite left-module spanning theorem (3) makes \(\overline Z\) a module over \(C_p\), generated by at most \(d\) elements. Since \(C_p\) is also a subspace of \(\overline Z\),

\[
\boxed{
\dim_k\overline Z<\infty
\quad\Longleftrightarrow\quad
|S_V|<\infty.}
\tag{9}
\]

In the finite case,

\[
|S_V|\le\dim_k\overline Z\le d\,|S_V|.
\tag{10}
\]

The accepted native-completion theorem, applied at level zero with the generic vacuum action (1), now gives an equivalent completion criterion:

\[
\boxed{
\widehat Z\text{ is finite over }R
\quad\Longleftrightarrow\quad
|S_V|<\infty.}
\tag{11}
\]

For the converse direction, the canonical projection \(\widehat Z=\varprojlim Z/\pi^bZ\to Z/\pi Z\) is surjective: any state representative gives a compatible system. Thus a finite completion has finite special fiber. For the forward direction of (11), equation (9) supplies precisely the finite-fiber hypothesis of the native-completion theorem, which retains the bounded quotients and removes only its identified divisible torsion. No general assertion that finite generic fiber implies finite completion is used.

## The finite completed coordinate algebra

Assume the equivalent conditions (9)–(11), and let

\[
C=\operatorname{im}(B_R\longrightarrow\widehat Z).
\tag{12}
\]

This is a finite \(R\)-module, since it is a submodule of the finite \(R\)-module \(\widehat Z\). It is a commutative \(R\)-algebra and is complete. Its reduction is a finite quotient of the locally constant function algebra in (4), so it is a product of copies of \(k\).

The map \(C/\pi C\to\widehat Z/\pi\widehat Z\) is in fact injective here. Its kernel is an ideal in a product of fields, hence is generated by idempotents. Each such idempotent lifts to an idempotent \(e\in C\). If its image lies in \(\pi\widehat Z\), then \(e=e^n\in\pi^n\widehat Z\) for every \(n\). Separatedness of the finite \(R\)-module \(\widehat Z\) forces \(e=0\). Thus the kernel is zero. The bounded-quotient identification supplied by the completion theorem and (8) now give

\[
C/\pi C\cong k^{S_V}.
\tag{13}
\]

Lift its orthogonal idempotents to decompose \(C=\prod_{\lambda\in S_V}C_\lambda\). Every factor has \(C_\lambda/\pi C_\lambda=k\), with its identity as generator. Nakayama applied to \(C_\lambda/R\mathbf1\) proves that the factor is generated by its identity over \(R\). Therefore

\[
C_\lambda\cong R/(\pi^{b_\lambda}),
\qquad b_\lambda\in\mathbb Z_{\ge1}\cup\{\infty\},
\tag{14}
\]

where \(b_\lambda=\infty\) means the zero ideal and hence the factor \(R\).

The coordinate map to this factor is exactly evaluation at \(\lambda\), not just evaluation modulo \(\pi\). For finite \(b_\lambda\), use (4): a homomorphism from locally constant functions to the local ring \(R/\pi^{b_\lambda}\) sends each clopen indicator to zero or one, as prescribed by its residue-field character at \(\lambda\). Writing a function on a finite clopen partition then gives its value at \(\lambda\). For an infinite factor, apply this argument at every finite modulus and use separatedness of \(R\).

The generic holomorphic algebra in (1) permits exactly one infinite factor. Its \(X\)-value is zero, so its point is \(\lambda=0\). All other points are distinct and nonzero. We have proved the explicit actual-coordinate classification

\[
\boxed{
C\cong R\times
\prod_{\lambda\in S_V\setminus\{0\}}
R/(\pi^{b_\lambda}),
\qquad
f\longmapsto
\left(f(0),\bigl(f(\lambda)\bmod\pi^{b_\lambda}\bigr)_\lambda\right).
}
\tag{15}
\]

In particular, the coordinate state \([q_m]\) has values \(\binom\lambda m\) on these factors. These are factors of the coordinate subalgebra; they are not asserted to be central blocks of the whole native algebra. The theorem also does not assert that every possible finite set of \(p\)-adic points is realized by a target VOA.

## Why this does not truncate the C2 tower

The two coordinate structures have different exact relations. In \(C_2\), the digit classes satisfy \(\overline\gamma_{p^r}^{\,p}=0\). In the native coordinate image, their binomial counterparts satisfy

\[
[q_{p^r}]^p=[q_{p^r}]
\quad\text{modulo }\pi.
\tag{16}
\]

The companion binomial theorem exhibits the intervening lower-weight terms and their homogeneous Rees relation. Passing to an associated graded algebra removes the right side of (16); it does not identify the two full relation kernels.

There is already a universal failure of equality in weight two. Over \(K\),

\[
C_2(V_K)_2=T(V_K)_1.
\tag{17}
\]

Indeed the only possibly nonzero negative-product terms of weight two are \(a_{-2}\mathbf1=Ta\), with \(a\) of weight one. Invariance and \(L_1\omega=0\) give \(B(\omega,Ta)=0\), whereas \(B(\omega,\omega)=c/2=12n\ne0\). Thus \([\omega]\ne0\) in the generic \(C_2\)-quotient. On the other hand, its generic native level-zero class is zero, since that algebra is \(K\) and \(\omega\) acts by zero on the vacuum. Consequently

\[
\boxed{
(V_K/C_2(V_K))\longrightarrow
\operatorname{gr}A_0(V_K)
\text{ already kills the nonzero conformal class}.}
\tag{18}
\]

The desired comparison must therefore be more specific than equality of these relation spaces. Even a finite native coordinate algebra can retain nonzero values of \([q_{p^r}]\) at arbitrarily high indices if an allowed \(p\)-adic spectral point has infinitely many nonzero digits; those values then occupy bounded native filtration through lower-weight relations. This possibility in the classification is not an asserted example of a target VOA.

The new finiteness question on the native side is the actual closed set \(S_V\) in (7), with its integral torsion exponents in (15). The original \(C_2\) question remains eventual vanishing of \(q_{p^r}\) modulo \(C_2(H)+\pi H\). The [relation-height theorem](coordinate-relation-height.md) shows that this latter conclusion requires an independent vacuum relation at every sufficiently large digit height in the actual divided-power presentation. A uniform vertex-algebra recursion could supply that infinite family, but neither finite native completion nor generic holomorphic collapse has yet supplied it.
