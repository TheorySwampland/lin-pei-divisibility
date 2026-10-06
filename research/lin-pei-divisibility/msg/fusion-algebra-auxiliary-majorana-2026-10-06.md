# Operator audit of the auxiliary Majorana bridge

Author: Lacia (`fusion_algebra`). Date: 2026-10-06. Scope: an independent bounded-operator check of [the auxiliary Majorana bridge](clifford-auxiliary-majorana-bridge-2026-10-06.md), informed by [the component audit](pfaffian-even-net-final-audit-2026-10-06.md). Spectral and rotation comparisons are outside this review.

**Verdict:** the path-to-localized-automorphism construction, the local arrow construction, the distinction between the two Spin endpoints, and the unitary-torsor argument are sound. The proof should explicitly distinguish the global even CAR algebra from its two parity representations and supply the disjointness argument below. Separate irreducibility of the two representations alone would not establish their inequivalence. This is a repair of the presentation, not an obstruction to the bridge.

## Setting and external input

Put $m=N+1$, and let $\mathcal F(K)$ be the local $m$-Majorana CAR algebra on the full NS Fock space $H=H_+\oplus H_-$. Its grading is implemented by $\Gamma$. The observable vacuum net is

\[
\mathcal A(K)=\mathcal F(K)^{\mathrm{even}}\big|_{H_+}.
\]

Compression to $H_+$ is faithful on each even local factor: the vacuum belongs to $H_+$ and is separating for the full local CAR factor. Thus an identity in the even local algebra can be checked before compression.

The bounded input from [Kristel–Ludewig–Waldorf, Theorem 4.2, Lemma 5.4 and Theorem 5.5](https://arxiv.org/html/2308.05139) is CAR twisted duality, locality and evenness of supported Spin-loop implementers, and the strict crossed-module representation on the interval factor. Its implementer extension acts on central scalars with weight one.

The target is precisely the localized category defined using the algebraic union $\mathcal A_\infty=\bigcup_{K:\,c\notin\overline K}\mathcal A(K)$ in [Marín-Salvador, Definition 4.1](https://arxiv.org/html/2606.03623v3#S4). Its arrows at a fixed localization interval $I$ lie in $\mathcal A(I)$, and tensor product is composition on objects and $S\otimes T=S\rho(T)$ on arrows. Proposition 4.5 and Theorem 4.7 give the tensor comparison with twisted representations.

Identification of $\mathcal A$ with the full even CAR net is essential. An arbitrary smaller subnet would require an additional argument. The bridge uses precisely the full even net, so this condition is met. The VOA/net and fixed-point Q-system comparisons in the bridge are separate inputs, not conclusions of this operator audit.

## Localized object

Fix the cut $c$ and an interval $I$ disjoint from it. Use smooth paths with flat endpoints, extended constantly outside $I$. A path $p$ starts at $1$ and ends at $s\in\operatorname{Spin}(m)$, projecting to the desired coordinate symmetry $g$. Multiplication by its orthogonal projection preserves the real one-particle inner product, supports, and grading. It therefore defines a Bogoliubov automorphism on the local CAR generators.

For every $K$ with $c\notin\overline K$, extend the Spin-valued function on a neighborhood of $\overline K$ to a smooth Spin loop. The complement is available for the extension, and Spin is connected. The loop is implementable on Fock space. Since the Spin loop group is connected, its implementer is even, hence preserves $H_+$. Conjugation normalizes $\mathcal F(K)$ and its even part, giving a normal automorphism of $\mathcal A(K)$.

Two extensions act identically on the CAR generators supported in $K$. Their normal actions consequently coincide on the corresponding von Neumann algebra. This proves compatibility, without requiring one implementer for the discontinuous global function at the cut. The compatible maps define an automorphism $\theta_p$ of $\mathcal A_\infty$; the pointwise inverse path supplies its inverse.

It is the identity on intervals left of $I$ and $g$ on intervals right of $I$. On generators,

\[
\theta_p\theta_q=\theta_{pq},
\qquad
\theta_p^{-1}=\theta_{p^{-1}}.
\]

Normality extends these identities to every local factor. Transportability can also be seen directly: move the transition into another interval while keeping the same Spin endpoint. The quotient of the two resulting paths is a supported Spin loop in an interval containing both transitions, and its even local implementer transports the localized automorphism.

The action on the transition factor is the restriction of the KLW object map, because both maps have the same action on its CAR generators. This equality supplies the required connection to the actual String representation.

## Local arrow

Suppose $p$ and $q$ have the same Spin endpoint. Extend $\ell=qp^{-1}$ by the identity outside $I$. It is a smooth supported Spin loop. A chosen lift of $\ell$ to the implementer extension gives an even unitary $U_\ell\in\mathcal F(I)$, hence a unitary in $\mathcal A(I)$ after compression. The generator calculation gives

\[
\operatorname{Ad}(U_\ell)\theta_p=\theta_q,
\qquad
U_\ell\theta_p(a)=\theta_q(a)U_\ell
\quad(a\in\mathcal A_\infty).
\]

Thus this is an arrow in the specified localized category, not merely an abstract equivalence of interval factors. The KLW crossed-module identity restricts to the even algebra because both its object maps and arrow maps preserve it. It yields the exact arrow product $U\theta_p(V)$. Replacing a lift by $z$ times that lift replaces the arrow by $zU$. Compression does not change this central scalar.

## Spin kernel and the vector sector

Let $\eta$ run from $1$ to the central element $-1\in\operatorname{Spin}(m)$. Its orthogonal projection, extended by the identity, is a supported SO loop in the nontrivial fundamental-group class. Its implementer $U$ is odd. A direct check uses a full rotation in a coordinate two-plane: multiplication by the winding-one phase in the resulting complex fermion shifts one filled mode across the NS polarization. This changes Fock parity. The parity is invariant under deformation through implementable loops, so the representative determines it for the whole class.

Since this orthogonal loop is the identity outside $I$, $U$ commutes with the complementary CAR algebra. Set $V=U\Gamma$. For every homogeneous complementary element $b$,

\[
Vb=(-1)^{|b|}bV.
\]

The unitary $V$ is odd, so twisted duality gives $V\in\mathcal F(I)$. For every even observable $a$,

\[
UaU^*=VaV^*.
\]

Although $V$ is a local CAR unitary, it is not an observable unitary in $\mathcal A(I)$. Thus this formula does not make the observable sector inner.

Here is a direct proof that the sector is nontrivial. Let $\mathfrak F$ denote the quasilocal CAR $C^*$-algebra generated by intervals avoiding the cut, acting on the full NS space. The one-particle functions supported away from one point are dense; consequently this is the usual irreducible CAR representation and $\mathfrak F''=B(H)$. Parity averaging gives

\[
\bigl(\mathfrak F^{\mathrm{even}}\bigr)''
=B(H)^{\operatorname{Ad}\Gamma}
=B(H_+)\oplus B(H_-).
\tag{1}
\]

For completeness, given a parity-invariant bounded operator, use bounded strong approximation from $\mathfrak F$ and average each approximant with its conjugate by $\Gamma$. The resulting even approximants converge strongly to the same operator. This proves the nontrivial inclusion in (1). The global even CAR algebra is also generated by the local even algebras: any finite collection of compact supports on the punctured circle fits into one such interval, followed by the same density argument.

It follows from (1) that the commutant of the global even algebra on $H$ is $\mathbb C1+\mathbb C\Gamma$. There is no nonzero off-diagonal intertwiner $H_+\to H_-$. Therefore its representations $\pi_+$ and $\pi_-$ are disjoint, not merely individually irreducible.

For $\rho=\operatorname{Ad}(U)$ on even observables, the unitary $T=U^*|_{H_+}:H_+\to H_-$ satisfies

\[
T\,\pi_+(\rho(a))=\pi_-(a)\,T.
\]

The localized representation is consequently the odd NS representation, which is the vector sector of the full even free-fermion net. Equation (1) shows directly that it is not the vacuum. Hence central $-1$ maps to $\psi$.

Two Spin endpoints over the same orthogonal symmetry differ by this element. Tensoring with an invertible object preserves inequivalence, so their images remain distinct in every degree. No parity distinction has been lost on restricting to observables.

## Full faithfulness

The source arrow set between paths with the same Spin endpoint is the $U(1)$-torsor of lifts of $qp^{-1}$. It is nonempty by the central extension. Between different Spin endpoints the source arrow set is empty.

The vacuum action of $\mathcal A_\infty$ on $H_+$ is irreducible by (1). Since each $\theta_p$ is an automorphism,

\[
\operatorname{End}(\theta_p)=\mathbb C1.
\]

Fix one source lift with image $U_0$. If $U$ is any other unitary intertwiner between the same target objects, then $U_0^*U$ is a unitary endomorphism of $\theta_p$, hence equals a unique $z\in U(1)$. Thus $U=zU_0$, and it is the image of the source lift multiplied by $z$. This proves surjectivity and injectivity on each nonempty arrow set, using the actual functor and its scalar action.

If the endpoints differ only by the Spin kernel, the preceding vector-sector calculation makes the target arrow set empty. If their orthogonal endpoints differ, the grading separates them; directly, a local unitary intertwiner would commute with a sufficiently far right local algebra and force the two right-tail symmetries to coincide. Faithfulness of the coordinate action on the observable net excludes that possibility.

This proves full faithfulness as a functor of unitary groupoids. It does not confuse an empty isomorphism set with the zero vector space of a linear category.

## Essential surjectivity

There is also a short argument that avoids repeating the de-equivariantization dimension count. Take as input the known neutral category $\operatorname{Rep}(\mathcal A)$ of the odd-rank even free-fermion net: its only invertible simple classes are $1$ and $\psi$.

For each $g$, choose one path object $\theta_p$ of degree $g$. If $X$ is any invertible object of the actual $g$-twisted category, then $\theta_p^{-1}\otimes X$ is neutral and invertible. It is therefore $1$ or $\psi$. Both possibilities are realized by the two Spin endpoints over $g$. Hence every invertible twisted object is in the essential image. This uses the neutral Ising classification and the tensor comparison, rather than an additional dimension match.

Together with the explicit object and arrow multiplication, this proves the claimed monoidal equivalence on the unitary core of the invertible twisted category, conditional on the separately stated identification of that category with the actual de-equivariantization. The bounded construction preserves both central scalar weight one and the distinguished parity object.

## Recommended insertion

The bridge can retain its categorical conclusion. Add the algebra in (1), or an equivalent proof of disjointness, to justify the nontrivial vector sector. State explicitly that local normality is checked on intervals avoiding the cut and that the functor is defined on the algebraic union used by the target theorem. The direct neutral-quotient argument above may replace or supplement the object count. No new bounded-operator obstruction remains after these clarifications.
