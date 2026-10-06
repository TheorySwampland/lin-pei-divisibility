# Gerbe, Fock extension, and torus normalization

The source search establishes an actual scalar-preserving gerbe-to-Fock-extension comparison and an explicit cochain-to-categorical-character comparison. It does not establish the final comparison between the normalized determinant theta section and the torus section obtained from an independently selected categorical String trivialization. Thus the selected-trivialization phase remains an obligation; the obstruction is more specific than a missing identification of anomaly classes.

## Multiplicative transgression

Waldorf, *Transgressive loop group extensions*, Theorem 5.3.1, proves an equivalence between the homotopy category of multiplicative gerbes with connection on a **connected Lie group** and fusive loop-group extensions with connection. This is an equivalence of the relevant geometric categories, not merely a classification by characteristic class. The inverse comparison preserves connection, fusion, and group multiplication. [Theorem 5.3.1](https://arxiv.org/html/1502.05089#S5.SS3)

Theorem 6.3 gives smooth Segal–Witten reciprocity: surface holonomy produces smooth sections over maps from an oriented surface to the group, compatible with gluing. These sections are not asserted to be group homomorphisms. Remark 6.2(iii) explicitly forgets the extension multiplication for this property, and Proposition 6.5 gives the defect

\[
s_\Sigma(\phi_1\phi_2)
=s_\Sigma(\phi_1)s_\Sigma(\phi_2)
\exp\!\left(-2\pi i\int_\Sigma(\phi_1,\phi_2)^*\rho\right).
\]

Consequently, this reciprocity theorem is not a theorem equating a Fock trace with a normalized determinant section. Nor is its connected-Lie-group equivalence directly a theorem about arbitrary finite-group stacks. [Section 6](https://arxiv.org/html/1502.05089#S6)

## Fock implementer

Kristel–Waldorf, *Fusion of implementers for spinors on the circle*, Theorem 6.4, identifies their operator-algebraic extension of \(L\mathrm{Spin}(d)\), equipped with its fusion product, adjusted connection, and path splitting, **canonically as a fusion extension with connection** with the transgression of the basic gerbe. The paper assumes \(d>2\), \(d\ne4\). This comparison is between actual central extensions, hence is \(U(1)\)-equivariant on their fibres. [Theorem 6.4](https://arxiv.org/html/1905.00222#S6)

The preceding comparison proof controls the residual scalar: the ratio of two flat fusion factorizations is constant on the connected path group and has value \(1\) at the constant path. This is useful absolute normalization at the extension stage. The theorem does not identify twisted genus-one Fock traces, Looijenga theta sections, or determinant sections. In particular, extension-level normalization should not be cited as the missing torus-section comparison without an additional argument.

## Finite cochain

Lupercio–Uribe, *Holonomy for Gerbes over Orbifolds*, Section 4.2, gives the inertia-line formula

\[
F(g,k)=\frac{h(g,k)}{h(k,k^{-1}gk)}
\]

when the underlying space is a point. Their Theorem 6.0.2 gives cochain-level transgression of degree \(-1\), not only a map on cohomology. Thus chosen trivialization data can be retained through transgression. [Section 4.2](https://arxiv.org/html/math/0307114#S4.SS2), [Theorem 6.0.2](https://arxiv.org/html/math/0307114#S6)

Here is a direct bar-complex derivation with explicit orientation. Write the multiplicative coboundary convention as

\[
(\delta a)(g,h,k)=\frac{a(h,k)a(g,hk)}{a(gh,k)a(g,h)}.
\]

For commuting \(g,h\), the bar chain

\[
z(g,h)=[g\mid h]-[h\mid g]
\]

is a cycle, since \(\partial[g\mid h]=[h]-[gh]+[g]\). Evaluation of a chosen trivializing cochain \(a\), with \(\delta a=\alpha\), on this oriented torus gives

\[
t_a(g,h)=\frac{a(g,h)}{a(h,g)}.
\]

This is a coordinate for the induced section of the doubly transgressed anomaly line. It is not generally an invariant function before the anomaly-line identifications are supplied. Replacing \(a\) by \(a\delta b\) leaves this coordinate unchanged for commuting pairs. Replacing \(a\) by \(a\zeta\), with \(\zeta\) a 2-cocycle, multiplies it by

\[
\epsilon_\zeta(g,h)=\frac{\zeta(g,h)}{\zeta(h,g)}.
\]

This calculation fixes the phase of a *specified cochain model*; it does not identify that cochain with the reference trivialization used in an analytic determinant construction.

Ganter–Usher, *Representation and character theory of finite categorical groups*, Examples 4.4 and 4.14, gives the corresponding exact categorical result: a normalized cochain \(\theta\) defines a rank-one projective 2-representation, and its commuting-pair character is

\[
\chi_\theta(g,h)=\frac{\theta(h,g)}{\theta(g,h)}.
\]

Theorem 4.15 identifies its categorical character as an inertia-groupoid representation; Proposition 3.5 identifies the transgressed extension cocycle. Their displayed coboundary in Example 4.4 is the inverse of the convention used above, so orientation and coboundary conventions must be aligned rather than silently comparing the two ratios. There also appears to be an internal inverse discrepancy between Definition 4.1 and Example 4.4. Neither issue changes a relative \(\{\pm1\}\)-valued discrete-torsion factor. These results concern categorical characters, not analytic Fock traces. [Section 4](https://arxiv.org/html/1407.6849v2#S4)

## Looijenga line

Ganter, *Looking for a Refined Monster*, Theorem 5.5 and Lemma 5.7, constructs the categorical-torus inertia line and identifies it with the Looijenga line. The map on an explicit presentation is

\[
(x,t,z)\longmapsto\left(tq^x,zq^{-I(x,x)/2}\right).
\]

This is a concrete comparison including the fibre scalar. However, Section 5.4 explains that the basic categorical character is discontinuous; it does not produce the desired analytic theta section. Thus the paper supplies the line comparison but explicitly does not supply the required section through its basic categorical character. [Lemma 5.7 and Section 5.4](https://arxiv.org/html/2405.16410v1#S5)

Ando, *The sigma orientation for analytic circle-equivariant elliptic cohomology*, Theorem 1.10 (= Theorem 9.1), constructs the analytic sigma orientation under its stated equivariant Spin and vanishing-\(c_2\) hypotheses. The conceptual assertion that a selected equivariant \(BO\langle8\rangle\) structure trivializes the anomaly line occurs separately in **Conjecture 1.14**. The introduction explicitly distinguishes the theorem proved by concrete formulas from that conjectural conceptual package. Accordingly, the theorem should not be upgraded to a comparison with an independently selected finite-group categorical trivialization. [Theorem 1.10 and Conjecture 1.14](https://arxiv.org/html/math/0201092#S1)

## Rank-two diagnostic

The following elementary example shows why normalization on the identity sectors cannot resolve the remaining ambiguity. Let \(K=(\mathbb Z/2)^2\), write \(x=(x_1,x_2)\), and take

\[
\zeta(x,y)=(-1)^{x_1y_2}.
\]

This is a normalized 2-cocycle and

\[
\epsilon_\zeta(x,y)=(-1)^{x_1y_2+x_2y_1}.
\]

It equals \(1\) whenever either argument is the identity, but equals \(-1\) on the two independent standard generators. Thus agreeing at \((1,1)\), or even on all sectors with an identity holonomy, leaves exactly the sign relevant to a rank-two independent commuting pair undetermined. Curvature and anomaly-class agreement also do not see this change.

For the current application, the additional input must therefore be one of the following: a theorem comparing the **same selected** String trivialization through the Fock and determinant constructions; an explicit cochain identification between their reference trivializations; or a direct calculation on an independent pair fixing this sign, combined with the established relative discrete-torsion law. The available rank-\(\le2\) invariant complex \(SU\) structure and normalized analytic trace formula make the last two approaches plausible, but do not by themselves perform that identification.
