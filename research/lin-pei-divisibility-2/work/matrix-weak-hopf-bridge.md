# The matrix weak-Hopf bridge

**Continuation update, 2026-10-24.** The [socle-bosonization argument](socle-bosonization.md), combined with the established spectral-flow obstruction, now proves [CFT type of every standing holomorphic completion and its étale subextension](holomorphic-completion-cft.md). This supersedes the completion-vacuum gap mentioned below. The earlier calculations retain their stated scope; the new author proof has not received independent review, and Lin–Pei divisibility remains unresolved.

The subsequent [separable-base descent note](separable-base-descent.md) studies the actual free-module envelope and the natural Morita and derived attempts to preserve this note's physical projector. It identifies exact multiplication and bimodule-splitting obstructions; a different separable-base realization remains open.

Research date: 2026-10-23. This continuation from `516ca1c` reread the [entry](../ENTRY.md) in full and advances the matrix-action proposal in [The zero-weight fusion sector](zero-weight-algebra-sector.md). It gives an exact criterion for a connected pseudounitary weak Hopf algebra to act on a matrix algebra over a local algebra. It also constructs an actual multiplication-compatible bialgebroid action containing the physical Frobenius projector, and computes the obstruction to converting that action into a weak-Hopf action. These are author derivations, without a separate review. No unrestricted VOA vacuum theorem or Lin–Pei divisibility theorem follows yet.

## The physical datum

Retain the conformal-base setting

\[
U\subset H,\qquad A=H\in\mathcal C=\operatorname{Rep}(U),
\qquad B=H_0.
\tag{1}
\]

Here \(A\) is connected étale and Lagrangian, \(\mathcal C\) is pseudounitary, and \(B\) is a finite-dimensional commutative local Frobenius algebra. Write

\[
\lambda(b)=\beta_H(b,1),\qquad \lambda(1)=1,
\qquad P(b)=\lambda(b)1.
\tag{2}
\]

The proposed bridge asks for a connected pseudounitary weak Hopf algebra \(W\), related to \(\mathcal C_A\), and a unital module-algebra action on \(M_r(B)\), containing an operator \(p\) with

\[
p\cdot(bI_r)=\lambda(b)I_r.
\tag{3}
\]

The earlier radical argument shows that such an action with (3) forces \(B=\mathbb C\). The new results below determine when the matrix action itself exists and exhibit the exact structure that realizes (3) before the weak-Hopf requirement is imposed.

## An exact criterion for a matrix action

**Theorem.** Fix a finite-dimensional connected pseudounitary weak Hopf algebra \(W\) over \(\mathbb C\), and a nonzero finite-dimensional commutative local algebra \(B\). The following conditions are equivalent.

1. For some \(r\ge1\), \(M_r(B)\) admits a unital \(W\)-module algebra action.
2. For some \(s\ge1\), \(M_s(\mathbb C)\) admits a unital \(W\)-module algebra action.
3. \(W\) is coconnected and \(\operatorname{Rep}(W^{*\mathrm{cop}})\) admits an ordinary fiber functor to \(\operatorname{Vec}\).

Connectedness means that the tensor unit \(W_t\) of \(\operatorname{Rep}(W)\) is simple. Coconnectedness means that the dual weak Hopf algebra is connected.

### Reduction to the residue algebra

[Nikshych, Theorem 6.1.3](https://arxiv.org/pdf/math/0304098) makes the Jacobson radical of a finite-dimensional module algebra stable under a pseudounitary weak Hopf algebra. Therefore an action in condition 1 descends to

\[
M_r(B)/M_r(\operatorname{rad}B)\cong M_r(\mathbb C),
\tag{4}
\]

which proves condition 2. Conversely, extend an action on \(M_s(\mathbb C)\) by

\[
h\cdot(X\otimes b)=(h\cdot X)\otimes b.
\tag{5}
\]

The module-algebra and weak-unit identities persist on \(M_s(\mathbb C)\otimes B\), proving condition 1.

### Coconnectedness is forced

For any action in condition 1, the map

\[
j:W_t\longrightarrow M_r(B),\qquad j(z)=z\cdot I_r
\tag{6}
\]

is a nonzero morphism from the simple unit and therefore injective. It is an algebra morphism. If \(z\in W_t\cap W_s\), the two base-action identities give

\[
z\cdot X=j(z)X=Xj(z).
\tag{7}
\]

Thus \(j(W_t\cap W_s)\subseteq Z(M_r(B))=B I_r\). The intersection is a commutative semisimple algebra, so its embedding in local \(B\) forces it to be \(\mathbb C1\). This is exactly coconnectedness. The identities in (7) are [Lomp, Lemma 3.3(1)](https://archive.mpim-bonn.mpg.de/3870/1/preprint_2009_30.pdf); the equivalence \(W_t\cap W_s=\mathbb C\) is [Nikshych, Remark 2.4.2](https://arxiv.org/pdf/math/0304098).

### The rank-one module category

Put \(K=W^{*\mathrm{cop}}\). A left \(W\)-module algebra \(D=M_s(\mathbb C)\) is equivalently a left \(K\)-comodule algebra, say

\[
\delta(d)=d_{(-1)}\otimes d_{(0)}.
\tag{8}
\]

It makes \(D\text{-mod}\) a module category over \(\operatorname{Rep}(K)\). Explicitly,

\[
X\odot M=\delta(1)(X\otimes M),
\qquad d\cdot(x\otimes m)=d_{(-1)}x\otimes d_{(0)}m.
\tag{9}
\]

The coproduct and weak-unit axioms supply associativity and the unit constraint. If \(V\) is the unique simple \(D\)-module, define

\[
F(X)=\operatorname{Hom}_D(V,X\odot V).
\tag{10}
\]

Evaluation identifies \(F(X)\otimes V\) with \(X\odot V\). The module associator therefore makes \(F\) strong monoidal. It is faithful: if a nonzero simple \(X\) acted by zero, rigidity and the unit summand in \(X^*\otimes X\) would make the identity functor act by zero. Hence (10) is an ordinary fiber functor, proving condition 3.

Conversely, a fiber functor makes \(\operatorname{Vec}\) an indecomposable exact \(\operatorname{Rep}(K)\)-module category. [Henker, Proposition 10.2.2, printed page 109](https://edoc.ub.uni-muenchen.de/13148/1/Henker_Hannah.pdf#page=119), realizes every such module category as \(D\text{-mod}\) for a finite-dimensional \(K\)-comodule algebra \(D\). Since its ordinary module category is \(\operatorname{Vec}\), \(D\) is a single matrix algebra. Dualizing its coaction proves condition 2. This use of Proposition 10.2.2 does not require the additional assumptions in the later classification theorem of that thesis.

## Consequence for the fusion category

The theorem supplies a criterion independent of \(B\). Allowing the weak-Hopf presentation to vary, a fusion category \(\mathcal F\) admits such a matrix action precisely when

\[
\boxed{\mathcal F\text{ is categorically Morita equivalent to }
\operatorname{Rep}(L)\text{ for an ordinary semisimple Hopf algebra }L.}
\tag{11}
\]

Indeed, \(\operatorname{Rep}(W)\) and \(\operatorname{Rep}(W^{*\mathrm{cop}})\) are Morita dual for the canonical base module category. Conversely, realize a chosen module category and its dual by weak-Hopf reconstruction, then apply the theorem. The reconstruction and duality are described in [Etingof–Nikshych–Ostrik, §2.5](https://arxiv.org/pdf/math/0203060). Integrality is Morita invariant by their Theorem 8.35. Thus any eligible \(\mathcal F\) has

\[
\operatorname{FPdim}(X)\in\mathbb Z
\quad\text{for every simple }X\in\mathcal F.
\tag{12}
\]

In particular, a nonintegral \(\mathcal C_A\) cannot be implemented by the proposed action on any \(M_r(B)\), even before condition (3) is requested. Matrix amplification enlarges the possibility beyond asking that a particular weak Hopf algebra be ordinary, but it does not accommodate arbitrary fusion categories.

Existence alone supplies no physical averaging. The extension (5), which proves existence for every \(B\), has

\[
p\cdot(bI_s)=b\bigl(p\cdot I_s\bigr).
\tag{13}
\]

If it satisfied (3), the case \(b=1\) would give \(p\cdot I_s=I_s\), and then \(b=\lambda(b)1\) for all \(b\). Thus this construction cannot produce (3) unless \(B=\mathbb C\).

There is also no automatic passage to a symmetry of the center. If a connected weak-Hopf action on \(M_r(B)\) preserves \(B I_r\), then (6) embeds the semisimple target base into that local center. Hence \(W_t=\mathbb C\), so \(W\) is already ordinary Hopf. A genuinely weak matrix action must move some central element outside the center.

## A construction containing the physical projector

There is nevertheless an exact multiplication-compatible action containing (2). Its tensor product is over \(B\), and its base is not assumed separable.

Set

\[
E=\operatorname{End}_{\mathbb C}(B),\qquad
M_b(x)=bx.
\tag{14}
\]

Give \(E\) source and target maps both equal to \(b\mapsto M_b\), so its base bimodule structure is

\[
b\cdot T\cdot c=M_{bc}T.
\tag{15}
\]

There is a natural isomorphism

\[
\begin{aligned}
\alpha:E\otimes_B E&\longrightarrow
\operatorname{Hom}_{\mathbb C}(B\otimes B,B),\\
\alpha(T\otimes S)(x,y)&=T(x)S(y).
\end{aligned}
\tag{16}
\]

Both sides identify with \(B\otimes B^*\otimes B^*\). Define

\[
\alpha(\Delta_B(T))(x,y)=T(xy),
\qquad \epsilon_B(T)=T(1).
\tag{17}
\]

These formulas make \(E\) a left bialgebroid over \(B\). Here is a direct verification of the relevant compatibility. The Takeuchi condition follows from \(T(xby)=T(xby)\), with multiplication by \(b\) placed in either input. Multiplicativity of \(\Delta_B\) is the identity

\[
T(S(xy))
=\sum T_{(1)}(S_{(1)}(x))\,T_{(2)}(S_{(2)}(y)).
\tag{18}
\]

The coproduct of the unit is \(1\otimes_B1\). Both iterated coproducts evaluate as \(T(xyz)\), proving coassociativity. The two counit equations follow by setting one input equal to \(1\), and the counit compatibility is

\[
\epsilon_B(TS)=T(S(1))
=\epsilon_B\bigl(T M_{\epsilon_B(S)}\bigr).
\tag{19}
\]

Choose Frobenius dual bases \(u_i,v_i\), normalized by

\[
\sum_i u_i\lambda(v_i y)=y.
\tag{20}
\]

Then the coproduct has the explicit expression

\[
\boxed{\Delta_B(T)=\sum_i T M_{u_i}\otimes_B P M_{v_i}.}
\tag{21}
\]

Act on \(M_r(B)\) entrywise. Formula (17) gives

\[
T\cdot(XY)=\sum(T_{(1)}\cdot X)(T_{(2)}\cdot Y),
\qquad T\cdot I_r=T(1)I_r,
\tag{22}
\]

and, exactly as desired,

\[
P\cdot(bI_r)=\lambda(b)I_r.
\tag{23}
\]

This is the depth-two construction for the inclusion

\[
N=M_r(\mathbb C)\subset M=M_r(B).
\tag{24}
\]

Indeed, \(M\cong N^{\dim B}\) as an \(N\)-bimodule, so the extension is centrally projective and in particular depth two. Its centralizer and operator algebra are

\[
C_M(N)=B I_r,
\qquad \operatorname{End}_{N-N}(M)\cong E.
\tag{25}
\]

These are exactly the base and endomorphism algebra in [Kadison–Szlachányi, Example 3.4 and Theorem 4.1, equations (60)–(66)](https://arxiv.org/pdf/math/0108067). Matrix amplification leaves both the physical base and the operator algebra unchanged.

## The physical Casimir cannot perform the conversion

Write

\[
C_B=\sum_i u_i\otimes v_i,
\qquad e_B=\sum_i u_iv_i.
\tag{26}
\]

The centralizing identity for \(C_B\) makes the following map well defined:

\[
\sigma:E\otimes_B E\longrightarrow E\otimes_{\mathbb C}E,
\qquad
\sigma(T\otimes_B S)=\sum_i M_{u_i}T\otimes M_{v_i}S.
\tag{27}
\]

Let \(q:E\otimes_{\mathbb C}E\to E\otimes_B E\) be the quotient. Then

\[
q\sigma(T\otimes_B S)=T\otimes_B M_{e_B}S.
\tag{28}
\]

Thus this is a splitting only for an index-one Frobenius system. That is the normalization required for the separable-base conversion in [Kadison–Szlachányi, Proposition 9.4](https://arxiv.org/pdf/math/0108067).

The physical system fails more sharply when \(B\) is local and \(d=\dim B>1\). Let \(\eta:B\to\mathbb C\) be the residue character and let the normalized socle element \(s\) satisfy

\[
\lambda(sb)=\eta(b).
\tag{29}
\]

The Frobenius trace formula and locality give

\[
\lambda(e_Bb)=\operatorname{Tr}_B(M_b)=d\eta(b),
\qquad e_B=ds,\qquad s\in\operatorname{rad}B,\qquad s^2=0.
\tag{30}
\]

For the lifted coproduct \(\widetilde\Delta=\sigma\Delta_B\), its unit value is

\[
D:=\widetilde\Delta(1)=\sum_i M_{u_i}\otimes M_{v_i}.
\tag{31}
\]

The Casimir identities give

\[
C_B^2=(e_B\otimes1)C_B=d\,s\otimes s,
\qquad
D^2=d\,M_s\otimes M_s\ne0,
\qquad D^3=0.
\tag{32}
\]

In particular, \(D\) is nonzero nilpotent and cannot satisfy \(D^2=D\). Thus \(\widetilde\Delta\) fails multiplicativity already at the unit. Its attempted module-algebra identity also has a visible defect:

\[
\mu\bigl(\widetilde\Delta(T)\cdot(x\otimes y)\bigr)
=e_B T(xy).
\tag{33}
\]

The same factor appears for matrix multiplication in (22). For the expectation \(M_r(B)\to M_r(\mathbb C)\) obtained entrywise from \(\lambda\), the Frobenius dual bases are \(u_iI_r,v_iI_r\), with index \(e_B I_r\). Increasing \(r\) does not remove (30)–(33). Changing \(\lambda\) by multiplication with a unit of \(B\) only multiplies \(e_B\) by a unit, so it remains nilpotent.

More generally, a weak Hopf algebra has a separable target base. A conversion retaining this base \(B\) is therefore impossible when local \(B\ne\mathbb C\), regardless of the chosen Frobenius coordinates. The calculation above identifies the precise failure of the canonical physical conversion.

## What the construction does and does not supply

Even the total algebra \(E=\operatorname{End}_{\mathbb C}(B)\) in (14) is semisimple. Its finite module category, with tensor product determined by (17), is tensor equivalent to \(\operatorname{Vec}\): every module is \(B\otimes V\), and multiplication identifies

\[
(B\otimes V)\otimes_B(B\otimes W)
\cong B\otimes(V\otimes W)
\tag{34}
\]

as \(E\)-modules. The tensor unit is the simple \(E\)-module \(B\). Thus a semisimple total operator algebra, an abstract pseudounitary fusion representation category, and the operator (23) coexist in this explicit generalized action. They do not imply radical preservation without the weak-Hopf realization over a separable base. This is a finite-dimensional algebra construction, not a VOA counterexample.

Ordinary categorical reconstruction from the étale algebra \(A\) produces a different algebra. For a generator \(G\) of \(\mathcal C\), the standard weak fiber functor sends \(A\) to

\[
\operatorname{Hom}_{\mathcal C}(G,A\otimes G)
\cong\operatorname{End}_A(A\otimes G),
\tag{35}
\]

up to the opposite convention. This algebra is semisimple because \(\mathcal C_A\) is semisimple. For the ground-state representer \(K=\bigoplus_X X_0^*\otimes X\), adjunction gives \(\operatorname{Hom}_A(A\otimes K,A)\cong B\) as vector spaces. Accordingly, the \(A\)-isotypic block of \(\operatorname{End}_A(A\otimes K)\) is a full endomorphism algebra of that vector space. It does not identify the physical local algebra \(B\) with a corner of a semisimple algebra: \(B\) sits there through its regular multiplication, whose centralizer is another copy of \(B\).

The remaining physical requirement is therefore concrete. One must replace the base \(B\) in (17) by a separable base while retaining both the actual matrix multiplication and (23), or construct a different eligible weak-Hopf action satisfying (3). The criterion (11) rules out doing this with a nonintegral \(\mathcal C_A\). Separability of \(A\) alone supplies (35), and does not supply either of the required comparisons.
