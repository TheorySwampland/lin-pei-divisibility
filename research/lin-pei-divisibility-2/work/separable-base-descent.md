# Descent to a separable physical base

**Continuation update, 2026-10-24.** The [socle-bosonization argument](socle-bosonization.md), combined with the established spectral-flow obstruction, now proves [CFT type of every standing holomorphic completion and its étale subextension](holomorphic-completion-cft.md). This supersedes the completion-vacuum gap mentioned below. The earlier calculations retain their stated scope; the new author proof has not received independent review, and Lin–Pei divisibility remains unresolved.

Research date: 2026-10-23. This continuation from `9e0a74f` reread the [entry](../ENTRY.md) in full. It studies whether the categorical separability of the holomorphic extension algebra can repair the physical bialgebroid in [The matrix weak-Hopf bridge](matrix-weak-hopf-bridge.md). The actual free-module construction yields a semisimple endomorphism algebra, but a normalized physical bimodule retraction is obstructed by the Euler element. The same obstruction survives matrix amplification and cannot be replaced by a bounded projective resolution. Two further calculations show precisely why a rank-one Morita corner and derived residue base change lose the physical multiplication or projector. These are author derivations, without a separate review. A different separable-base construction remains open.

## Standing datum

Let \(U\subset H\) be the conformal inclusion from the preceding note, with connected étale Lagrangian algebra \(A=H\) in the pseudounitary fusion category \(\mathcal C=\operatorname{Rep}(U)\). Put

\[
B=H_0,\qquad \lambda(b)=\beta_H(b,1),\qquad
P(b)=\lambda(b)1,\qquad \lambda(1)=1.
\tag{1}
\]

Assume the hypothetical non-CFT case: \(B\) is commutative local Frobenius of dimension \(d>1\). Write \(\mathfrak m=\operatorname{rad}B\), \(k=B/\mathfrak m=\mathbb C\), and \(\eta:B\to k\) for the residue map. The normalized socle element \(s\) and Frobenius Euler element satisfy

\[
\lambda(sx)=\eta(x),\qquad
\lambda(s)=1,\qquad s\in\mathfrak m,\qquad s^2=0,
\qquad e_B=ds.
\tag{2}
\]

These identities follow from \(\operatorname{Tr}_B(M_x)=d\eta(x)=\lambda(e_Bx)\), as in the preceding note. Here \(M_x\) denotes regular multiplication by \(x\).

Two bimodule structures on \(E=\operatorname{End}_{\mathbb C}(B)\) occur below. They must be distinguished. A physical bimodule retraction uses input and output composition,

\[
b\cdot T\cdot c=M_b T M_c.
\tag{3}
\]

The base bimodule of the constructed bialgebroid instead uses its source and target maps,

\[
b\cdot T\cdot c=M_{bc}T.
\tag{4}
\]

The former structure governs the categorical endomorphism envelope; the latter governs residue base change of the bialgebroid.

## The envelope supplied by actual free modules

The ground-state functor on \(\mathcal C\) is represented, as a linear functor, by

\[
K=\bigoplus_{X\in\operatorname{Irr}(\mathcal C)}X_0^*\otimes X,
\qquad \operatorname{Hom}_{\mathcal C}(K,X)\cong X_0.
\tag{5}
\]

Choose the left-module convention and form the free \(A\)-module \(Q=A\otimes K\). Adjunction gives

\[
\operatorname{Hom}_A(Q,A)
\cong\operatorname{Hom}_{\mathcal C}(K,A)
\cong B.
\tag{6}
\]

Categorical separability makes the category of \(A\)-modules semisimple. Connectedness makes the regular module \(A\) simple. Therefore the \(A\)-isotypic summand \(Q_0\) of \(Q\) is \(A\otimes B^*\), and

\[
\operatorname{End}_A(Q_0)^{\mathrm{op}}
\cong\operatorname{End}_{\mathbb C}(B)=E.
\tag{7}
\]

This is the actual categorical source of the semisimple envelope. Physical multiplication embeds \(B\) in this envelope by \(b\mapsto M_b\).

**Proposition.** With the bimodule structure (3), every \(B\)-bimodule map \(q:E\to B\) has

\[
q(I_E)=e_B t
\tag{8}
\]

for some \(t\in B\). Consequently, there is no \(B\)-bimodule retraction of the regular inclusion \(B\hookrightarrow E\) when \(d>1\).

To prove this, Frobenius duality supplies the bimodule isomorphism

\[
\Theta:B\otimes B\xrightarrow{\sim}E,
\qquad \Theta(a\otimes c)(x)=a\lambda(cx).
\tag{9}
\]

If \(t=q(\Theta(1\otimes1))\), bimodule linearity forces

\[
q(\Theta(a\otimes c))=act.
\tag{10}
\]

For Frobenius dual bases \(u_i,v_i\), the identity operator is \(\Theta(\sum_i u_i\otimes v_i)\). Hence (10) gives (8). A retraction would have \(q(I_E)=1\), so it would require \(e_Bt=1\). This is impossible because \(e_B\) is nilpotent. Conversely, if \(e_B\) were invertible, (10) with \(t=e_B^{-1}\) would supply a retraction. Thus invertibility of the Euler element is the exact criterion for this bimodule splitting.

For \(R=M_r(B)\subset S=M_r(E)\), any \(R\)-bimodule map \(q:S\to R\) restricts along the \(e_{11}\)-corner to a \(B\)-bimodule map \(q_0:E\to B\). Matrix units force \(q\) to be entrywise \(q_0\), so

\[
q(I_S)=e_BtI_r.
\tag{11}
\]

Thus matrix amplification cannot produce the missing normalized physical retraction. The categorical splitting of \(Q\) used in (7) is valid, but it does not imply a splitting compatible with the separate physical \(B\)-bimodule structure.

## A bounded envelope resolution is also impossible

The failure of (8) cannot be repaired by resolving \(B\) using finitely many copies or summands of the same envelope.

Indeed, \(B^e=B\otimes B\) is again local Frobenius: the tensor product of the Frobenius forms is nondegenerate, and its maximal ideal is \(\mathfrak m\otimes B+B\otimes\mathfrak m\). A finite-dimensional Frobenius algebra is self-injective. Any finite projective resolution over a self-injective algebra splits successively from its final projective term, so a module of finite projective dimension is already projective.

If \(B\) were projective over local \(B^e\), it would be free. Comparing dimensions would give

\[
d=n d^2
\tag{12}
\]

for a positive integer \(n\), contrary to \(d>1\). Therefore

\[
\boxed{\operatorname{pd}_{B^e}B=\infty.}
\tag{13}
\]

By (9), the envelope \(E\) is free of rank one over \(B^e\). Hence no bounded resolution of \(B\) by finite sums or direct summands of \(E\) exists. Matrix Morita equivalence transports this statement to \(R=M_r(B)\) and \(S=M_r(E)\).

This conclusion concerns the specified projective envelope terms. It does not prohibit a linear or monoidal realization of a semisimple category over a nonseparable base; the preceding bialgebroid already provides one. It rules out replacing the missing physical bimodule splitting by a bounded resolution made from (7).

## The rank-one corner loses the source algebra

Morita reduction of the total semisimple algebra \(E\) is possible. The physical projector itself is a full rank-one idempotent:

\[
P^2=P,\qquad PEP=\mathbb CP.
\tag{14}
\]

Fullness is explicit: the rank-one operators

\[
M_x P M_y(z)=x\lambda(yz)
\tag{15}
\]

span \(E\), by Frobenius nondegeneracy. Thus \(P\) gives an ordinary Morita equivalence between \(E\) and \(\mathbb C\).

It does not transport the physical source map to an algebra map. Compression gives

\[
PM_bP=\lambda(b)P.
\tag{16}
\]

At the normalized socle element,

\[
(PM_sP)^2=P,
\qquad PM_{s^2}P=0.
\tag{17}
\]

Thus the compressed source fails multiplication already on a square-zero element. This distinguishes Morita equivalence of the total algebra from a Morita change preserving its physical base and projector. Any dg or uncurved \(A_\infty\) comparison inducing (16) on degree-zero cohomology has the same obstruction.

## Derived residue base change fails at degree zero

Now use the actual bialgebroid base action (4), and form the derived base-change complex

\[
L=k\otimes_B^{\mathbf L}E\otimes_B^{\mathbf L}k.
\tag{18}
\]

Under the vector-space identification \(E\cong B\otimes B^*\), both base actions in (4) operate on the first factor. Consequently

\[
L\simeq B^*\otimes_{\mathbb C}
\bigl(k\otimes_B^{\mathbf L}k\bigr),
\qquad H^0(L)\cong B^*.
\tag{19}
\]

The canonical degree-zero map is

\[
q_0:E\longrightarrow H^0(L),\qquad q_0(T)=\eta\circ T.
\tag{20}
\]

The socle and physical projector satisfy

\[
q_0(M_s)=0,
\qquad PM_s(x)=\eta(x)1,
\qquad q_0(PM_s)=\eta=q_0(I_E)\ne0.
\tag{21}
\]

Therefore no algebra structure on \(H^0(L)\) can make \(q_0\) multiplicative: the product of \(q_0(P)\) with \(q_0(M_s)=0\) must vanish, whereas the prescribed image of \(PM_s\) does not.

**Corollary.** No dg or uncurved \(A_\infty\) algebra structure on the complex (18) admits an \(A_\infty\) morphism from \(E\) inducing the prescribed map (20).

An \(A_\infty\) morphism induces an algebra map on cohomology, so (21) cannot be corrected by higher operations. This basic consequence of the first two morphism identities is stated in [Keller, §2.5](https://webusers.imj-prg.fr/~bernhard.keller/publ/IntroAinfEdinb.pdf). The conclusion concerns uncurved structures, for which the required cohomology and its physical degree-zero interpretation exist.

The higher homology in (18) is also explicit:

\[
H^{-i}(L)\cong B^*\otimes\operatorname{Tor}_i^B(k,k).
\tag{22}
\]

Every \(\operatorname{Tor}_i^B(k,k)\) is nonzero. A minimal free resolution has differential entries in \(\mathfrak m\), so its tensor product with \(k\) has zero differentials. If the resolution terminated, self-injectivity of \(B\) would successively split it and make \(k\) projective. Over local \(B\), that would force \(B=k\). Thus (18) is unbounded, beginning with

\[
H^{-1}(L)\cong B^*\otimes\mathfrak m/\mathfrak m^2\ne0.
\tag{23}
\]

A bounded complex cannot model this derived base change. Keeping the entire unbounded complex still leaves the degree-zero contradiction (21).

## A perfect derived Morita change cannot replace the base

There is a separate obstruction to replacing \(B\) itself by a separable algebra through a bounded perfect tilting construction.

**Proposition.** Let \(B\) be any finite-dimensional local algebra. A nonzero bounded complex \(T\) of finite projective \(B\)-modules satisfying

\[
\operatorname{Hom}_{K^b(\operatorname{proj}B)}(T,T[n])=0
\quad\text{for every }n\ne0
\tag{24}
\]

is homotopy equivalent to \(B^r\) placed in one degree.

Split off contractible summands to obtain a minimal complex. Its terms are free and its differential matrices have entries in \(\mathfrak m\). Suppose the first and last nonzero terms occur in degrees \(a<b\). The degree-\((b-a)\) term of its endomorphism complex is

\[
\operatorname{Hom}_B(T^a,T^b).
\tag{25}
\]

There is no outgoing differential, while every incoming boundary has matrix entries in \(\mathfrak m\). A matrix-unit map with coefficient \(1\) therefore survives in cohomology, contradicting (24). Thus the minimal complex has only one nonzero term.

If \(\operatorname{Perf}(S)\simeq\operatorname{Perf}(B)\) for a nonzero finite-dimensional separable algebra \(S\), the image of its regular module would satisfy (24). Hence, up to the left/right opposite convention,

\[
S\cong\operatorname{End}(T)\cong M_r(B).
\tag{26}
\]

For \(B\ne\mathbb C\), this has nonzero radical \(M_r(\mathfrak m)\), contradicting separability. This rules out derived Morita replacement of the physical base. It does not contradict the valid Morita reduction of the total algebra in (14).

## Remaining comparison

The categorical separability of \(A\) supplies the actual semisimple envelope (7). To use that envelope to repair the physical bialgebroid, one would need a comparison that preserves the physical multiplication and projector. Formula (8) excludes a normalized physical bimodule retraction, (13) excludes a bounded projective replacement using the envelope, (17) excludes the direct projector corner, and (21) excludes derived residue descent preserving the specified operator map. A bounded perfect change of the base itself is excluded by (26).

These results do not assert that every possible separable-base realization is impossible. They locate the failure of the natural categorical, Morita, and derived constructions considered here. A successful different construction would need new VOA compatibility that is absent from categorical semisimplicity alone, while also satisfying the matrix-action eligibility criterion from the preceding note.
