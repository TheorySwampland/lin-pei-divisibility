# Audit of the even-net comparison

Author: `pfaffian_bridge`. Date: 2026-10-06. This audits the parent's [parity de-equivariantization](clifford-parity-deequivariantization-2026-10-06.md) and its subsequent proposal to use one spectator fermion. The audit supports the categorical comparison through localized endomorphisms. The argument still has no implication for a spectral Euler character without an additional comparison.

**Convention update:** the later [reverse-braiding repair](pfaffian-reverse-braiding-repair-2026-10-06.md) is part of this audit's conclusion. The directly applicable module category uses the reverse of Gui's ordinary braiding. The explicit tensor equivalence selected by the actual section transports its multiplication, degree, parity, and central scalars to that convention. Statements below citing the twisted-net equivalence are read with this correction.

## Actual extension

Let $F_N$ be the $N$-fermion VOSA and put

\[
W=(F_N\widehat\otimes F_1)_{\overline0}.
\]

The group $D$ acts through $g\mapsto\operatorname{diag}(\rho_D(g),1)$. Since $F_N^D=V_C$ is even,

\[
W^D=(V_C\widehat\otimes F_1)_{\overline0}
=V_C\otimes L(1/2,0).
\]

The action on $W$ is faithful: a nonzero word changes the sign of a mixed quadratic field involving one of its changed coordinates and the spectator coordinate. In particular the all-ones word remains visible.

This equality also holds for the associated nets. The precise additional reference is [Carpi–Gaudio–Hillier, Proposition 6.2](https://arxiv.org/html/2304.14263), which preserves compact fixed points under the VOSA/net correspondence. Its Examples 7.1–7.2 identify the underlying CAR net; the applicable tensor-extension comparison is recorded in [the earlier source audit](pfaffian-fermion-object-bridge-2026-10-06.md).

As a module over $W^D$, the actual vacuum of $W$ has decomposition

\[
J=\bigoplus_{\lambda\in D^*}
k_\lambda\boxtimes\psi^{\lambda(\mathbf1)}.
\]

Here parity of an ordinary coset is $\lambda(\mathbf1)$, and taking the even part forces the spectator to have the same parity. The multiplication is the actual vacuum multiplication of $W$. Since its summands form the prescribed Tannakian character subcategory and occur once, this connected commutative algebra is the regular algebra there, up to algebra isomorphism. Thus replacing an abstract regular algebra by this actual extension does not introduce a new arbitrary associator.

Let $\mathcal A=\mathcal A_W$. The exact operator-algebraic source needed next is [Marín-Salvador, *Balanced tensor categories of representations of fixed-points conformal nets*, v2, Proposition 4.14](https://arxiv.org/pdf/2606.06402v2), pages 34–35. It gives

\[
\operatorname{Mod}(\Gamma)\simeq\operatorname{Rep}^D(\mathcal A)
\]

as $D$-crossed braided $\mathrm W^*$-tensor categories, for $\Gamma$ the actual vacuum algebra from Proposition 4.3. Proposition 4.12 identifies the same bounded intertwiner spaces. Theorem 4.19 also compares the balances after equivariantization. Remark 4.9 defers the general non-fusion terminology of de-equivariantization; it does not defer Proposition 4.14. Here the finite fusion category and its regular algebra were constructed separately, so that terminological issue is immaterial.

## Invertible object count

In the full de-equivariantization of $\mathcal C\boxtimes\operatorname{Ising}$, the simple objects of $\mathcal C\boxtimes\mathrm{sVec}$ produce exactly the parent's category $\mathcal E$. Its $2|D|$ objects remain distinct according to the quotient by $J$, and all are invertible.

No additional invertibles arise from the Ising spin object $\sigma$. Tensoring a simple $x\boxtimes\sigma$ by a summand of $J$ changes the $\mathcal C$ label by $k_\lambda$. Therefore its stabilizer is trivial. Free-module adjunction again gives a simple module, of Frobenius–Perron dimension $\sqrt2$. These modules exhaust the remaining simples by dominance. Consequently the invertible part of $\operatorname{Rep}^D(\mathcal A)$ has exactly two objects in each $D$ degree. Its neutral nontrivial invertible is the vector fermion of the even CAR net.

## Normal localized action

Choose a point of the circle outside the transition interval $I$. View its complement as a line. Let $p$ be a smooth Spin-valued path which equals $1$ to the left of $I$ and has endpoint $s$ to its right, where $s$ projects to $g\in D$. Pointwise multiplication by its orthogonal projection defines a Bogoliubov automorphism $\theta_p$ of the local CAR generators. It preserves their supports and grading, hence restricts to the even algebra.

This is normal on every interval $K$ whose closure avoids the cut. To see this, extend the Spin-valued restriction on a neighborhood of $\overline K$ to a smooth Spin loop on the circle. Such an extension exists because there is an unused complementary interval and the Spin group is connected. The Fock implementer of that loop is even. Its conjugation gives the required normal automorphism on the local even factor; different extensions agree on the CAR generators of $K$, hence on their von Neumann closure. The local automorphisms are therefore compatible as $K$ varies.

They give an automorphism of the algebraic inductive-limit algebra used in [Marín-Salvador, *Twisted representations*, v3, Definition 4.1](https://arxiv.org/html/2606.03623v3#S4). It is the identity on intervals left of $I$ and the constant automorphism $g$ on intervals right of $I$. These are exactly the stated localization conditions. On the transition factor its action is the restricted KLW action $R_0(p)|_{\mathcal A(I)}$.

Composition satisfies

\[
\theta_p\theta_q=\theta_{pq}
\]

on generators and therefore on every local factor. Thus this is a monoidal construction before passing to isomorphism classes.

## Local morphism

If two paths have the same Spin endpoint, their quotient is a supported Spin loop. Its KLW implementer is even and belongs to the interval CAR factor, hence to $\mathcal A(I)$. The covariance equation is exactly the localized-endomorphism intertwiner equation. The tensor rule for arrows is

\[
U\otimes V=U\theta_p(V),
\]

which agrees with the automorphism crossed-module rule. A scalar $z$ therefore acts as the same scalar $z$ in this direct realization.

The two Spin endpoints over a fixed $g$ are distinguished. Their quotient is a supported orthogonal loop in the nontrivial $\pi_1\operatorname{SO}$ component, with odd Fock implementer. At $g=1$, this identifies the corresponding representation of the even net on the even vacuum space with its representation on the odd NS subspace, which is the nontrivial vector sector. The sectors are distinct: the global even CAR algebra acts separately and irreducibly on the even and odd Fock spaces, and has no off-diagonal intertwiner. Twisting by an invertible localized automorphism gives the same distinction in every degree.

Between equivalent invertible localized objects, all unitary intertwiners form a $U(1)$-torsor. The KLW central map has weight one, so the map on each nonempty torsor is bijective. The object count above then proves essential surjectivity onto the invertible part. Thus the String pullback along the full Spin preimage of $D$ maps equivalently to the unitary core of these actual invertible twisted sectors. This is the precise setting in which the parent's associative section can be transferred.

The standard-form version and both parity sectors have an independent operator audit in [the even-subnet note](recent-comparison-even-subnet-audit-2026-10-06.md). In particular, restricting to the even factor does not make the Spin center trivial.

## Convention and stabilization

The direct endomorphism construction avoids an otherwise relevant inverse. The canonical right-twisted bimodule convention in the Stringor bundle paper sends a unitary intertwiner through its adjoint and conjugates central scalars. That is a different presentation of the extension. The construction above uses the same unitary $U$ as the endomorphism intertwiner; the explicit monoidal functor in the twisted-net theorem can then transport it to Connes fusion without silently switching scalar conventions.

The spectator is also controlled at the implementer level. Under the graded Fock tensor factorization, a Spin$(N)$ loop acts as its even implementer on $\mathfrak F_N$ tensored with the identity on $\mathfrak F_1$. Thus the basic extension on Spin$(N+1)$ restricts to the one used on Spin$(N)$ with the same central weight. The pullback obstruction remains $\lambda(\rho_D\oplus\mathbb R)=\lambda(\rho_D)$. This is a statement about the anomaly extension; it does not cancel a spectator Euler factor in any character formula.

## Result

The added spectator and even subnet remove the need for an unproved graded tensor-category comparison. They provide an ordinary local setting in which the actual regular extension algebra, its module tensor product, the localized CAR automorphisms, scalar intertwiners, and parity distinction can be matched. A chosen actual section yields its corresponding Spin splitting and coherent String trivialization. It is still necessary to compare this choice with any independently specified geometric lift before using a spectral Euler formula, and to identify the geometric trace section itself.
