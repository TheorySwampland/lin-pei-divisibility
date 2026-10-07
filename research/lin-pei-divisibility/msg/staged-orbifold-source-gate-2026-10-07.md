# Staged orbifold source gate

This bounded audit reads the [entry](../ENTRY.md), [fixed problem](../input/problem.md), [R32 family](../work/extraspecial-thirty-two-unframed-orbifold.md), and frozen [normalizer bridge](modular-extraspecial-thirty-two-actual-normalizer-2026-10-06.md). The scope was narrowed to an actual anomaly-free elementary abelian seed action $E=A\oplus B$ and its positive pointed fixed-point category. Under the hypotheses below, the proposed intersection construction gives an **actual anomaly-free $B$-orbifold**, including its coherent phase choice. It needs no general theorem about semidirect orbifolds or preservation of divisibility. No canonical status is changed; the Markdown style skill was applied.

## Source

* [Van Ekeren–Möller–Scheithauer, Theorems 4.1–4.2](https://arxiv.org/html/1507.08142#S4): if $U$ is simple, rational, $C_2$-cofinite, self-contragredient, of CFT type, has group-like fusion with finite abelian fusion group $D$, and every nonvacuum irreducible module has positive conformal weight, then its modules admit an abelian intertwining algebra structure. Every isotropic $S\leq D$ gives a strongly rational extension $U[S]$; it is holomorphic when $S=S^\perp$. The proof of Theorem 4.2 identifies its irreducible modules as the sums over cosets in $S^\perp/S$.
* [Shimakura, Theorem 2.1](https://arxiv.org/html/math/0610671#S2): simple current extensions of a common simple VOA with the same finite abelian summand set and the stated simple-current fusion rules are isomorphic over that VOA (take $g=1$). This is the needed multiplication/uniqueness statement when identifying two copies of an intermediate extension. Diagonal characters of the grading group are actual automorphisms, as shown immediately before the theorem; no lifting or splitting theorem is needed here.
* [McRae, Theorem 2.12, Proposition 4.13, and Theorems 4.14, 4.15, 4.17](https://arxiv.org/html/1910.13226#S4.SS2): categorical twisted modules for a VOA extension are actual twisted VOA modules, and induction is the tensor functor to their equivariantization. In the VOA theorem, the base is an abelian category of strongly graded generalized fixed-point modules containing the extension and admitting vertex tensor category structure. These hypotheses hold for the strongly rational fixed-point VOA constructed below. Proposition 4.13 identifies the twist by the monodromy condition $\mu_X(g\boxtimes1)\mathcal M_{W,X}=\mu_X$.
* [Gannon–Riesen, Theorems 2.2 and 3.1](https://arxiv.org/html/2410.00809v1#S2.SS2): for strongly rational $W$ and strongly rational $W^Q$, the category of all actual $Q$-twisted modules is the category of modules over the extension algebra in $\operatorname{Rep}(W^Q)$. If $W$ is holomorphic, it is $\operatorname{Vec}_Q^\omega$, with $[\omega]$ the full VOA anomaly. This will identify the associator computed below with the actual anomaly, rather than just its cyclic restrictions.

## Hypothesis and label

Let $V$ be strongly rational and holomorphic with an actual faithful action of the elementary abelian $2$-group $E=A\oplus B$. Assume its full anomaly is zero and choose coherent data giving

\[
U=V^E,\qquad D=E\oplus E^*,\qquad
q(e,\chi)=(-1)^{\chi(e)},
\tag{1}
\]

where $E^*=\operatorname{Hom}(E,\mathbb F_2)$, $U$ is strongly rational, its actual irreducible modules $M_{(e,\chi)}$ have this fusion and multiplicative conformal twist, and every nonvacuum one has positive conformal weight. The hypotheses include the actual label/coherent-data identification, not just a numerical modular matrix. Characters used as VOA automorphisms take their associated values in $\{\pm1\}$.

Fix an alternating bicharacter $\beta:E\times E\to\mathbb F_2$ and write $\beta_A=\beta|_{A\times A}$. Define

\[
H_\beta=\{(e;\beta(e,-)):e\in E\},
\qquad
L_A=\{(a,0;\beta_A(a,-),\psi):a\in A,\ \psi\in B^*\}.
\tag{2}
\]

Both have order $|E|$ and are isotropic: for $H_\beta$ this is alternation, and for $L_A$ it is $\beta_A(a,a)=0$. Hence both are Lagrangian. Their intersection is

\[
I=H_\beta\cap L_A
=\{(a,0;\beta_A(a,-),\beta(a,-)|_B):a\in A\},
\qquad |I|=|A|.
\tag{3}
\]

The $A$-orbifold with the restricted coherent choice $\beta_A$ is $W_A=U[L_A]$. Indeed, for each $a\in A$, the selected $A$-character eigenspace in the actual $a$-twisted $V$-module decomposes over $U$ into precisely the characters $(\beta_A(a,-),\psi)$, with every $\psi\in B^*$. This uses restriction of the same coherent $E$ centralizer action fixed in (1). The simple-current uniqueness theorem identifies the resulting VOA with the selected old $A$-orbifold. An independently named reference choice must first be matched to this restriction; no unspecified reference phase is identified here.

## Common VOA

Set $W_H=U[H_\beta]$ and take $C=U[I]$ inside $W_A$. The source extension theorem makes $C$ strongly rational and both $W_A,W_H$ holomorphic. The $I$-subextension inside $W_H$ is isomorphic to $C$ over $U$ by Shimakura Theorem 2.1, so the two VOAs can be regarded as extensions of the same actual $C$, including its multiplication.

The irreducible $C$-modules are

\[
N_{\bar x}=\bigoplus_{i\in I}M_{x+i},
\qquad \bar x\in D'=I^\perp/I,
\tag{4}
\]

with fusion addition and inherited conformal twist. They remain positive away from the vacuum coset. Put

\[
K=L_A/I,\qquad J=H_\beta/I.
\]

These are complementary isotropic subgroups of $D'$:

\[
D'=K\oplus J,\qquad |K|=|J|=|B|,
\qquad W_A=\bigoplus_{k\in K}N_k,
\qquad W_H=\bigoplus_{j\in J}N_j.
\tag{5}
\]

The monodromy pairing $\langle x,y\rangle=q(x+y)/(q(x)q(y))$ pairs $K$ perfectly with $J$. This follows either from nondegeneracy and complementarity or directly from (2). Explicitly, subtracting the element of $I$ with the same $a$ identifies

\[
K\cong B^*,\qquad
(a,0;\beta_A(a,-),\psi)\longmapsto
\psi-\beta(a,-)|_B.
\tag{6}
\]

Flux projection identifies $J\cong B$. With these identifications the pairing is $\langle k,j\rangle=(-1)^{k(j)}$.

## Actual quantum action

Let $Q=K^*\cong B$. Define, on the entire VOA $W_A$,

\[
\tau_\eta|_{N_k}=\eta(k)\,1
\qquad(\eta\in Q).
\tag{7}
\]

The VOA product sends $N_k\times N_l$ into $N_{k+l}$, so (7) preserves every vertex operator; it fixes the vacuum and conformal vector in $C=N_0$. All summands are nonzero, hence this is a faithful actual action, with

\[
W_A^Q=C.
\tag{8}
\]

In particular, this construction does not try to lift the original seed $B$ action or a normalizer action across a chosen extension. It constructs the required quantum $B$ action directly on $W_A$.

## Actual twisted sector and full anomaly

Let $R=\bigoplus_{k\in K}N_k$ be the extension algebra for $W_A$ in $\operatorname{Rep}(C)$. Free induction is a tensor functor

\[
F:\operatorname{Rep}(C)\longrightarrow\operatorname{Rep}_{\operatorname{Rep}(C)}(R).
\]

For $j\in J$ it gives

\[
X_j=F(N_j)=\bigoplus_{k\in K}N_{j+k}.
\tag{9}
\]

The extension algebra $R$ is separable, so its algebra-module category is semisimple. Frobenius reciprocity gives $\operatorname{Hom}_R(X_j,X_{j'})=0$ for $j\ne j'$ and $\operatorname{End}_R(X_j)=\mathbb C$, since $J\cap K=0$. Thus every $X_j$ is simple. Every simple $R$-module occurs in some $F(N_x)$, and each $x\in D'$ has a unique decomposition $j+k$; multiplication by $N_k$ identifies $F(N_{j+k})$ with $F(N_j)$. Thus the $X_j$ are exactly the simple $R$-modules.

The monodromy with $N_k\subset R$ is the scalar $\langle k,j\rangle$, independent of the summand of (9). McRae's criterion therefore makes $X_j$ an actual $g_j$-twisted $W_A$-module, where

\[
g_j(k)=\langle k,j\rangle\in\{\pm1\}.
\tag{10}
\]

The inverse convention for monodromy gives the same character here. Perfectness identifies $J$ with the actual group $Q$. Every nonidentity twisted module is positive, because no label $j+k$ then equals zero in $D'$ and all constituents in (4) are positive.

There is also a full associator check. The fusion subcategory generated by $\{N_j:j\in J\}$ has trivializable associator: the nonzero multiplication maps of the actual simple-current VOA $W_H$ give that trivialization. Hence it is tensor equivalent to $\operatorname{Vec}_J$. Restricting the tensor functor $F$ to this subcategory is fully faithful by the preceding Hom calculation and essentially surjective by (9). Consequently

\[
\operatorname{TwMod}_{Q}(W_A)
\simeq_Q\operatorname{Vec}_Q,
\qquad [\omega_Q]=0.
\tag{11}
\]

The subscript records the actual $Q$-grading (10). This proves zero full anomaly, including any type-III component; it does not infer that conclusion merely from cyclic type zero or an unmarked braided-center equivalence. In particular, every nonidentity element of this elementary abelian quantum action has cyclic type zero.

## Coherent gauging and product

Induction carries its canonical equivariant structure $\phi_j(\eta)=\tau_\eta\boxtimes1_{N_j}$. On (9), this is the exact linear centralizer action

\[
\phi_j(\eta)|_{N_{j+k}}=\eta(k),
\qquad X_j^Q=N_j.
\tag{12}
\]

Because $q(j)=q(k)=1$, the conformal twist on $N_{j+k}$ is $\langle j,k\rangle=g_j(k)$. Hence $\phi_j(g_j)=e^{2\pi iL_0}$ on the whole twisted module, with no ground-only normalization. The tensor coherence of induction and the multiplication of $W_H$ make these choices simultaneous and coherent across $j$.

Finally, McRae Theorem 4.17 identifies the inverse equivariantization functor with actual $Q$-invariants, including its tensor structure. Applying this to the multiplication maps of $W_H$ shows that the gauging has the actual VOA product of $W_H$:

\[
W_A\mathbin{\! /\! /}Q
=\bigoplus_{j\in J}X_j^Q
\cong\bigoplus_{j\in J}N_j
=W_H=U[H_\beta].
\tag{13}
\]

Equivalently, [Johnson-Freyd, §2.5](https://arxiv.org/html/1811.06495#S2.SS5) characterizes a gauging as a holomorphic extension of the fixed VOA sharing only its vacuum module with the original holomorphic VOA; here (5) supplies exactly that transversality. The induction argument above additionally proves the full anomaly and identifies the coherent data and multiplication explicitly.

## Boundary

The exact construction passes under (1) and its stated positivity/regularity hypotheses. Its application still requires the concrete enlarged seed action $E=A\oplus B$ and those hypotheses to be established, and the old selected $A$-choice to be matched with the restricted choice in (2). It supplies the actual quantum group $Q\cong B$, not a claim that the original seed $B$ action is the same action on $W_A$.

The broader source audit found categorical sequential gauging in [Cui–Galindo–Plavnik–Wang, §4, Theorem 1](https://arxiv.org/html/1510.03475v3#Thmthm1) for a specified unitary crossed extension and a semidirect product, and the equivariant-algebra splitting obstruction in [Bischoff–Jones–Lu–Penneys, Theorems 3.6–3.7 and 4.15](https://arxiv.org/html/1811.00434#S3). Neither is needed for (1)–(13). This note proves no arithmetic preservation theorem and makes no extension to arbitrary nonabelian or nonsplit staged actions.

## Independent review

The source specialist read the complete saved [actual two-stage magnetic transfer](modular-two-stage-magnetic-transfer-2026-10-07.md), including its explicit semisimplicity sentence, and the complete frozen [finite-group elliptic congruence](../work/finite-group-elliptic-congruence.md). The transfer argument passes this independent whole-file review. In particular:

* The pure $B$-electric extension is the actual $V^A$, and its discriminant quotient identifies the first-stage support with the magnetic graph of $\beta_A$. Covering all coherent first-stage choices removes the need to match an independently named numerical reference.
* The common multiplication is identified over $U$: ratios are symmetric $2$-cocycles and hence coboundaries over $\mathbb C^\times$. The displayed intersection and both complementary quotient subgroups are correct.
* The residual action is exactly $(-1)^{\psi(b)+\beta_{AB}(a,b)}$. It is a faithful VOA action, fixes precisely $C$, and restricts to the original $B$-action on $V^A$.
* Separability supplies semisimplicity before the one-dimensional endomorphism argument. The induction functor reaches all actual twisted simples with the indicated $Q$-grading; its restriction to the transverse $J$-subcategory trivializes the full associator, including type III.
* The centralizer action $h(k)$ is defined on each whole summand, obeys the distinguished-element conformal normalization, and is coherent with the actual multiplication. Its invariants yield the prescribed magnetic extension with its VOA product.
* The fixed-point rationality, full anomaly trivialization, actual magnetic decomposition, and central charge required by the frozen congruence all hold for this constructed residual action. Since $|B|$ is prime to three, the displayed three-primary transfer follows. The even-order case supplies no two-primary transfer; for positive even $n$, a required factor two can remain only when $n\equiv2\pmod4$.

This is a conditional structural result. The concrete joint seed action, its anomaly and positivity, and its current or frame properties remain separate application premises. No canonical file was modified in this source review.
