# The automorphism character of the invariant form

Research date: 2026-10-23. This note tests a possible finite-orbifold shortcut to the [current-lifting problem](current-torus-lift.md). It gives the exact obstruction to self-contragredience of a cyclic fixed algebra and proves that holomorphicity kills this obstruction on every involution. Consequently the invariant-form character of an algebraic torus must be divisible by two. This does not prove that the character is trivial. A specific shifted-lattice calculation also prevents using an unqualified fixed-point self-duality assertion outside CFT type.

The [entry](../ENTRY.md) was read in full. This is a new argument and a source-scope check needed for this route, not a family divisibility scan or an independent audit of earlier results.

## The form character

Let \(H\) be a simple self-contragredient VOA with finite-dimensional homogeneous pieces. Its nondegenerate invariant bilinear form \(\beta\) is unique up to scalar. Therefore every conformal automorphism acts by a similitude:

\[
\beta(gx,gy)=\chi(g)\beta(x,y).
\tag{1}
\]

When \(H\) is finitely generated, \(\chi\) is an algebraic character of its algebraic automorphism group. This is the character already constructed from the socle in the [torus-lifting note](current-torus-lift.md#the-socle-character). No vacuum normalization is assumed here; in the critical conformal structure the vacuum has norm zero.

The adjoint of \(g\) on every homogeneous piece is

\[
g^\dagger=\chi(g)g^{-1}.
\]

Taking the ordinary finite-dimensional trace gives

\[
\operatorname{Tr}_{H_r}g
=\chi(g)\operatorname{Tr}_{H_r}g^{-1}.
\tag{2}
\]

This identity uses only the invariant form. In particular, finite order alone does not force \(\chi(g)=1\).

## Cyclic fixed-point duality

Suppose \(g\) has order \(N\), write \(\zeta=e^{2\pi i/N}\), and decompose

\[
H=\bigoplus_{j\in\mathbb Z/N}H^{(j)},
\qquad g|_{H^{(j)}}=\zeta^j,
\qquad \chi(g)=\zeta^k.
\tag{3}
\]

Put \(U=H^{(0)}\). Equation (1) pairs \(H^{(j)}\) only with \(H^{(k-j)}\), and the pairing between these two pieces is nondegenerate. Its invariance under \(U\) gives the actual contragredient-module identification

\[
\bigl(H^{(j)}\bigr)'\cong H^{(k-j)},
\qquad U'\cong H^{(k)}.
\tag{4}
\]

The cyclic case of [Dong–Mason quantum Galois theory](https://arxiv.org/abs/hep-th/9412037) makes the eigenspaces nonzero, irreducible and pairwise inequivalent as \(U\)-modules. Thus

\[
\boxed{\quad U\cong U'\quad\Longleftrightarrow\quad\chi(g)=1.\quad}
\tag{5}
\]

This also explains the obstruction to averaging. If \(\chi(g)\ne1\), the invariant form restricted to \(U\times U\) is identically zero, and averaging the full form over the cyclic group gives zero. Semisimplicity of the group representation does not change this fact.

## Holomorphicity excludes an anti-isometric involution

Now assume \(H\) is holomorphic and \(C_2\)-cofinite. The twisted modular-invariance input stated without CFT type in [Möller, Section 2, equation (1)](https://arxiv.org/html/1803.03702v1#S2) gives, for every finite-order \(g\),

\[
Z_{1,g}(-1/\tau)=\lambda_g Z_{g,1}(\tau),
\qquad \lambda_g\ne0,
\tag{6}
\]

where the right-hand character belongs to the unique nonzero irreducible twisted module. Its positive-dimensional coefficients imply that this character is not identically zero. Therefore \(Z_{1,g}\) cannot vanish identically.

If \(g^2=1\) and \(\chi(g)=-1\), equation (2) makes every homogeneous twining trace zero, contradicting (6). Hence

\[
\boxed{\quad g^2=1\ \Longrightarrow\ \chi(g)=1.\quad}
\tag{7}
\]

More generally, (7) holds for any finite-order \(g\) conjugate to \(g^{-1}\) in the conformal automorphism group: conjugacy equates the two traces in (2), and (6) forces the multiplier to be one. In particular, the cyclic fixed algebra of every involution is self-contragredient by (5). No positivity assertion about the twisted lowest weight is needed for this conclusion.

## The torus character has a half

Let \(T\) be an algebraic torus of conformal automorphisms. Every element of \(T[2]\) is an involution, so (7) says that \(\chi|_T\) vanishes on the two-torsion subgroup. Writing \(T\cong(\mathbb C^\times)^r\), this is exactly the assertion that all exponents of its character are even:

\[
\chi|_T=2\eta\quad\text{in }X^*(T)
\tag{8}
\]

for a unique integral character \(\eta\). Equivalently, \(\chi(t)=\eta(t)^2\). Every integral cocharacter derivation \(E\) consequently satisfies

\[
d\chi(E)\in2\mathbb Z.
\tag{9}
\]

The centered representations \(t\mapsto\eta(t)^{-1}g_t\) on the homogeneous vector spaces preserve \(\beta\). Their weights occur in opposite pairs. This centering is a statement about representations on vector spaces: it generally moves the vacuum and is not a new action by vertex algebra automorphisms.

For the hypothetical critical completion, \(d\chi(D)=-1\) remains possible because the current \(D\) is not known to be an integral cocharacter. Equation (9) constrains the rational torus directions constructed in the previous batch, but does not put any of them in the current image. A nonzero even character remains compatible with this argument. It supplies neither a repeated divisibility argument nor a real-spectrum current.

## A concrete boundary on a fixed-point assertion

The distinction in (5) matters when applying published non-CFT orbifold statements. [Carnahan–Miyamoto, Corollary 5.25](https://arxiv.org/html/1603.05645v4#S5.SS5), states fixed-point self-duality for a simple regular nonnegatively graded self-dual VOA; the opening of its Section 5.4 treats self-duality of the fixed algebra as following from the invariant-form assumption. Without preservation of that form, the following actual shifted-lattice calculation conflicts with that unrestricted implication. Thus this implication cannot be used as a shortcut here without resolving the discrepancy. No issue with its ordinary CFT-type application is asserted.

Take \(L=\mathbb Z\alpha\), \((\alpha,\alpha)=2\), and shift its conformal vector by \(h=\alpha/2\). The grading of a momentum state is

\[
\operatorname{wt}_h(e^{m\alpha})=m^2-m\ge0.
\tag{10}
\]

[Dong–Mason, Theorems 3.1, 4.1 and 4.4](https://arxiv.org/pdf/math/0411526), give the shifted VOA construction, regularity and the criterion for self-duality. Here \(h\in L^*\) and \(2h\in L\), so this is an integer-graded, regular, simple, self-contragredient VOA. Its top is

\[
H_0=\mathbb C1\oplus\mathbb Ce^\alpha,
\qquad (e^\alpha)^2=0.
\]

The current \(\alpha(-1)1\) satisfies \(L_1^h\alpha(-1)1=-2\,1\). Thus every invariant functional has \(\lambda(1)=0\); a nonzero one is normalized by \(\lambda(e^\alpha)=1\).

Let \(g\) fix the oscillator algebra and act on \(e^{m\alpha}\) by \(\zeta^m\), with \(\zeta\) a primitive cube root. This is a conformal automorphism and \(\chi(g)=\zeta\). Its fixed algebra is the shifted lattice theory for \(3L\) with the same \(h\). It is regular and nonnegatively graded, but \(2h=\alpha\notin3L\), so it is not self-contragredient. Directly, its top is \(\mathbb C1\) while \(L_1^h\alpha(-1)1=-2\,1\), leaving no nonzero invariant form.

This example is not holomorphic and does not meet the research target. For a unimodular lattice, integer shifted grading requires \(h\in L^*=L\); a nonzero such shift makes \(e^h\) have weight \(-\lVert h\rVert^2/2\), so it cannot provide a nonnegative holomorphic counterexample. The example is used only to fix the self-duality scope of the proposed orbifold shortcut.

The remaining holomorphic question is whether \(\chi(g)=1\) for every finite-order automorphism, or at least enough of them to kill the torus character. The present argument proves this on involutions and inverse-conjugate elements. Extending it to arbitrary torus torsion would trivialize \(\chi|_T\) and contradict the nonzero character already constructed from a non-CFT completion; that extension is not established here.
