# Charged reflection lift

## Setting

Let $m>3$ be odd, let $U=(V^{\otimes m})^{C_m}$, and use the type-zero simple-current labeling $U_{a,b}$ from [the cyclic permutation interface](cyclic-permutation-code-interface.md). Write

$$
M_a=U_{a,0},\qquad A=\bigoplus_{a\in\mathbb Z/m}M_a.
$$

The magnetic extension $A$ is the actual simple, self-contragredient VOA, with its fixed vertex product $Y$, vacuum, conformal vector, and normalized invariant bilinear form $B$. The summands are pairwise nonisomorphic irreducible $U$-modules, with fusion $M_a\boxtimes_U M_b\cong M_{a+b}$ and one-dimensional corresponding intertwining spaces. Its restricted products $Y(M_a,z)M_b$ are nonzero. These are properties of the existing simple-current extension, not extra choices of a product on its character.

The physical reflection induces an involution $r_0\in\operatorname{Aut}(U)$ with $M_a\circ r_0\cong M_{-a}$. Here an $r_0$-semilinear map means a **complex-linear** map satisfying

$$
F_aY(u,z)v=Y(r_0u,z)F_av
\qquad(u\in U,\ v\in M_a).
$$

The lift-existence assertion is an instance of Shimakura's extension-isomorphism theorem; its kernel statement identifies the base-fixing automorphisms with the grading characters. The explicit argument below also identifies the scalar correction and the square of the lift. See [Shimakura, Theorem 2.1 and Corollary 2.2](https://arxiv.org/html/math/0610671#S2).

## Product comparison

Choose nonzero semilinear isomorphisms $F_a:M_a\to M_{-a}$, with $F_0=r_0$, and put $F=\bigoplus_aF_a$. Pull the actual product back along $F$:

$$
\widetilde Y(u,z)v=F^{-1}Y(Fu,z)Fv.
$$

This is a VOA structure with the same vacuum, conformal vector, and $U$-module action as $Y$. Consequently, on $M_a\otimes M_b$ it has the form

$$
\widetilde Y(u,z)v=\lambda(a,b)Y(u,z)v,
\qquad \lambda(a,b)\in\mathbb C^\times.
$$

The nonzero restricted products and one-dimensional fusion channels make every scalar well-defined. Comparing the two associativity identities in their common one-dimensional fusion channel gives

$$
\lambda(a,b)\lambda(a+b,c)
=\lambda(b,c)\lambda(a,b+c).
$$

The unit and skew-symmetry identities give

$$
\lambda(0,a)=\lambda(a,0)=1,
\qquad \lambda(a,b)=\lambda(b,a).
$$

Thus the discrepancy is a normalized symmetric ordinary $2$-cocycle. The associator of the simple-current category contributes the same nonzero comparison scalar to both actual products and cancels in this ratio. No new associator-trivialization hypothesis is being imposed.

For completeness, the nonvanishing premise is intrinsic to a simple simple-current extension: the product between a current and its inverse has a nonzero vacuum pairing, and associativity with that inverse rules out an identically zero product with any other current. Equivalently, all multiplication maps between the invertible simple objects are nonzero isomorphisms in their one-dimensional fusion channels.

Choose $t_0=1$ and an $m$th root

$$
t_1^m=\left(\prod_{a=0}^{m-1}\lambda(a,1)\right)^{-1}.
$$

Define $t_{a+1}=t_at_1\lambda(a,1)$. The displayed root condition gives $t_m=t_0$, and the cocycle identity gives, for all indices modulo $m$,

$$
t_{a+b}=t_at_b\lambda(a,b).
$$

Set $R|_{M_a}=t_aF_a$. Then

$$
R^{-1}Y(Ru,z)Rv
=\frac{t_at_b}{t_{a+b}}\lambda(a,b)Y(u,z)v
=Y(u,z)v.
$$

Therefore $R$ is an honest automorphism of the fixed VOA $A$, restricts to $r_0$, and sends $M_a$ to $M_{-a}$. The potential product obstruction is the class of $\lambda$ in $H^2(C_m,\mathbb C^\times)$; the explicit root construction kills it. Symmetry also records compatibility with locality.

## Square and ambiguity

Let $\widehat C_m=\operatorname{Hom}(C_m,\mathbb C^\times)$ act by grading characters, so that $\gamma(v)=\gamma(a)v$ for $v\in M_a$. Any automorphism fixing $U$ pointwise is scalar on each $M_a$ by Schur's lemma. Nonzero multiplication forces those scalars to form a character. Thus the group of automorphisms fixing $U$ pointwise is exactly $\widehat C_m$.

Since $r_0^2=1$, one has $R^2=\chi\in\widehat C_m$. Charge inversion gives

$$
R\gamma R^{-1}=\gamma^{-1}.
$$

But $R$ commutes with its own square. Applying this to $\chi$ gives $\chi=\chi^{-1}$, hence $\chi^2=1$. The character group has odd order, so

$$
\boxed{R^2=1.}
$$

This holds for **every** lift of $r_0$; it does not require a further square-root normalization. All lifts are $\gamma R$, for unique $\gamma\in\widehat C_m$, and

$$
(\gamma R)^2=R^2=1,
\qquad \gamma R\gamma^{-1}=\gamma^2R.
$$

Squaring is bijective on $\widehat C_m$, so all lifts are conjugate by grading characters. The grading group and any lift generate a dihedral group of order $2m$. For comparison, if the cyclic order were even, the same argument would place $R^2$ in the character group's $2$-torsion, and multiplying the lift by a character would not change that square.

## Chosen semilinear map

Let $P_+=M_1$, $P_-=M_{-1}$, and let $f:P_+\to P_-$ be any chosen nonzero $r_0$-semilinear map. Schur's lemma gives a scalar $c\in\mathbb C^\times$ with

$$
R|_{P_+}=cf.
$$

The restrictions of all honest lifts form the finite set $\mu_m(R|_{P_+})$. Thus an arbitrary initially prescribed $f$ need not itself be the restriction of a lift: its scalar normalization must belong to this coset. This causes no ambiguity for the operator used in the charged contraction,

$$
J(v\otimes w)=f^{-1}(w)\otimes f(v),
$$

because replacing $f$ by $cf$ leaves $J$ unchanged. Since $R^2=1$, one may therefore write

$$
J(v\otimes w)=Rw\otimes Rv
\qquad(v\in P_+,\ w\in P_-).
$$

In particular, this operator is the restriction of $(R\otimes R)\tau$ on $A\otimes A$, where $\tau$ exchanges the factors. This assertion concerns that magnetic tensor extension; extending it to a different code extension is a separate coherence problem. Scalar replacement of $f$ cancels in $J$ over the coefficient field, but can change lattices transported using $f$ as a coordinate map; that change and its conductor must be retained in an integral application.

## Reflected pairing

Every automorphism of $A$ preserves $B$, by uniqueness of the normalized invariant form. Grading characters show that $B(M_a,M_b)=0$ unless $a+b=0$. Nondegeneracy of $B$ then makes the pairing between $(M_a)_q$ and $(M_{-a})_q$ perfect over $\mathbb C$ at each conformal weight $q$.

On $H=(M_1)_h$, define

$$
B_R(u,v)=B(u,Rv).
$$

It is nondegenerate, because $R:H\to(M_{-1})_h$ is an isomorphism, and symmetric, because

$$
B_R(v,u)=B(v,Ru)=B(Rv,R^2u)=B(Rv,u)=B_R(u,v).
$$

The same argument works on every conformal-weight space of every $M_a$. It is a bilinear symmetry statement; no positivity or Hermitian structure is used.

For the arbitrary map $f$ above, $B_f(u,v)=B(u,fv)=c^{-1}B_R(u,v)$ is consequently symmetric and nondegenerate as well. In particular, if the bridge matrix is defined by

$$
F_{ji}=B(u_j,fu_i),
$$

then $F^{\mathsf T}=F$. This supplies a symmetry property that was not assumed in [the cover contraction bridge](charged-cover-contraction-bridge.md).

## Integral qualification

The complex lift theorem does not supply a preferred integral lattice or make $B_R$ unimodular. Fix a discrete valuation ring $\mathcal O$ of characteristic zero, a uniformizer $\pi$, and finite free lattices $L_+\subset H$ and $L_-\subset(M_{-1})_h$ over its fraction field. Let $C$ be the opposite-charge pairing matrix and let $T$ be the matrix of $R:L_+\otimes K\to L_-\otimes K$. Then the reflected Gram matrix is exactly

$$
G=CT.
$$

Any denominator estimate must retain the actual inverse-pairing conductor

$$
e(G)=\min\{e\ge0:\pi^eG^{-1}\text{ has entries in }\mathcal O\}.
$$

If $T\in\operatorname{GL}(L_+,L_-;\mathcal O)$, then $e(G)=e(C)$; even in that case there is no conclusion that this number is zero. In general, $G^{-1}=T^{-1}C^{-1}$ gives the explicit bound $e(G)\le e(T)+e(C)$, with $e(T)$ defined by the same inverse-matrix convention. Integrality of the Gram matrix itself must also be checked when it is needed.

There is a useful conditional integral version of the cocycle correction. Suppose all $F_a$ already identify specified component lattices over $\mathcal O$, and every $\lambda(a,b)$ is a unit of $\mathcal O$. If $m$ is invertible in $\mathcal O$, adjoining the required $m$th root is a finite étale scalar extension and every $t_a$ remains a unit. The resulting $R$ preserves those lattices after that scalar extension. The square argument adds no division by $2$. In the present application $m>3$, so this conditional statement applies at residue characteristics $2$ and $3$ whenever its lattice and unit premises are established. Existence of the generic lift after an arbitrary finite scalar extension does not establish these unit premises or preserve a previously chosen top lattice.

There is also an actual order construction once $R$ is defined over the coefficient field. If $\mathcal M$ is a normalized, graded vertex order with finite free full lattices in each weight and closure under all relevant modes, then

$$
\mathcal M^{\mathrm{st}}=\mathcal M\cap R(\mathcal M)
$$

is another normalized vertex order: it contains the vacuum and conformal vector, remains mode-closed as an intersection of two mode-closed orders, and is $R$-stable since $R^2=1$. Its finite weight pieces are full lattices. This construction can shrink the top lattice and change both the pairing and relative sewing conductors; it provides no zero-cost stability on the original order.

On any finite sum of weight spaces, $L+RL$ is also an $R$-stable lattice, but the sum need not be mode-closed. Both lattice constructions require the actual changed discriminant to be recorded. None of the pairing arguments requires an integral orthonormal basis: one may keep the Gram matrix $G$ and its induced adjoint throughout.
