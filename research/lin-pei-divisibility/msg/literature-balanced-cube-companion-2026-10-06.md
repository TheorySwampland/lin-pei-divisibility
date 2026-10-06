# A companion preserving both fixed lattices

This is a new proof candidate for focused independent review. It is stronger than the fixed-space companion in [the earlier neighbor message](literature-balanced-neighbor-2026-10-06.md), but still does not claim the missing factor three for the original lattice.

Use the complete hypotheses of the frozen balanced reduction. Thus $r=8a$, $t=r+4c$, $c>0$, $n=3a+c$, and $c\equiv a\pmod3$. Let

\[
K=L^\nu=J(9),\qquad F=L^{\nu^3}=B(3),
\]

where $J$ and $B$ are actual positive even unimodular lattices of ranks $r$ and $3r$. Let $\tau=\nu|_F$, also regarded as an isometry of $B$. The frozen regular splitting shows that $B\otimes\mathbb Z_3$ is a free $\mathbb Z_3[C_3]$ module of rank $r$ with perfect invariant form, and $B^\tau=J(3)$.

## Equivariant discriminant form

The proposed key point is

\[
\boxed{(A_F,-q_F,\tau)\cong
(A_{A_2^{3r}},q_{A_2^{3r}},\text{$r$ disjoint three-cycles}).}
\tag{1}
\]

Here $A_F=B/3B$ and $q_F(x)=Q_B(x)/3$. Work over $A=\mathbb F_3[C_3]$, with $\bar z=z^{-1}$ and maximal ideal $\mathfrak m=(z-1)$, where $\mathfrak m^3=0$. A free orbit basis for $B\otimes\mathbb Z_3$ has a Hermitian group-Gram matrix $H$. Its augmentation is a Gram matrix of $J$ because the $\tau$-norm of each orbit vector is a basis vector of $B^\tau=J(3)$. Since $\det J=1$, this augmented rank-$r$ form over $\mathbb F_3$ is isometric to the identity form.

After a constant basis change, $H\equiv I\pmod{\mathfrak m}$. Write $H=I+T$. Then $T^3=0$, so in characteristic three $H^3=I$. Since $H$ is Hermitian, taking the change-of-basis matrix to be $H$ itself gives

\[
H^*HH=H^3=I.
\]

Thus the ordinary reduced bilinear form of $B$ is equivariantly the coefficient pairing on $A^r$, namely the dot product on $r$ regular triples. Finally $-q_F$ has coefficient $-1/2\equiv1\pmod3$, matching the $A_2$ discriminant generator of value $1/3$. This proves (1), provided the stated regular basis and augmentation interpretation are retained as in the frozen splitting argument. There is no global orthogonal regular splitting assumption here.

## Actual companion

Let $N=N(E_6^4)$ be the rank-24 lattice constructed from the tetracode in the new sharp-neighbor note, with the pure $\Phi_9^4$ Weyl action. Set

\[
C_{\mathrm a}=A_2^{3r}\perp N^c.
\]

Group the $A_2$ factors into $r$ triples and act on each by $(x_0,x_1,x_2)\mapsto(cx_2,x_0,x_1)$, with $c$ the Coxeter element of $A_2$. This has characteristic polynomial $\Phi_9$ and induces a three-cycle on its discriminant triple. On $N^c$ use the pure ninth action. Hence the moving profile is $\Phi_9^t$, with exactly the discriminant action on the right of (1).

Glue $F\perp C_{\mathrm a}$ along an equivariant anti-isometry (1). The result $L_{\mathrm a}$ is an actual positive even unimodular lattice of rank $24n$ with an order-nine isometry $\nu_{\mathrm a}$. Both constituent embeddings are primitive, so

\[
L_{\mathrm a}^{\nu_{\mathrm a}^3}=F,
\qquad L_{\mathrm a}^{\nu_{\mathrm a}}=F^\tau=K,
\]

as actual lattices, with the same induced action on $F$. Its rational profile and type-zero vacuum energy agree with those of $L$.

The unimodular $N^c$ factor splits off globally, leaving an even unimodular lattice $L_{\mathrm{reg}}$ of rank $9r=72a$. Consequently

\[
P_{L_{\mathrm a}}(j)=P_{L_{\mathrm{reg}}}(j)(j-432)^c,
\qquad27\mid P_{L_{\mathrm a}}(0).
\tag{2}
\]

The factor $j-432$ is the actual rank-24 $E_6^4$ lattice character. No classification or existence of an arbitrary formal theta polynomial is used.

## Exact comparison and remaining gate

All primitive and cube untwisted standard-lift twining functions are determined by the actual fixed lattices $K,F$ and the rational eigenvalue profile. They are therefore identical for the original lattice and this companion. Type-zero canonical modular covariance covers every nonzero pair of labels in $(\mathbb Z/9)^2$ by the primitive and cube orbits. Thus their actual canonical orbifold characters obey

\[
\boxed{Z_W-Z_{W_{\mathrm a}}=\frac{P_L(j)-P_{L_{\mathrm a}}(j)}9.}
\tag{3}
\]

In particular the polynomial difference on the right is integral, since both actual orbifold characters lie in $\mathbb Z[j]$. The balanced theorem and (2) give $24\mid\dim(W_{\mathrm a})_n$. The original remaining factor three is now equivalent to

\[
27\mid P_L(0)-P_{L_{\mathrm a}}(0),
\]

which (3) alone does not establish. The useful advance would be an actual same-fixed-lattice, same-profile companion for every original input, together with a precise reduction to their theta difference. A geometric congruence for that difference is still missing and must not be silently inferred from matching local data.
