# Perron spectral norm obstruction

Research date: 2026-10-25. The [entry](../ENTRY.md) was reread in full for the continuation from `9030c89`. This note determines what actual character positivity contributes to the [joint elliptic lattice](paired-character-spectral-integrality.md). It forces a distinguished elliptic fixed line, rather than eliminating the earlier projector obstruction. A separated spectral root gives a precise obstruction to a selected norm certificate. The possible useful support is the non-étale part of the integral spectral fiber. No general failure of the structural route or of Lin–Pei is inferred.

## Actual positive character matrix

Retain a supplied strongly rational conformal base \(U\), of central charge \(24n\), inside an eligible holomorphic host, with specified ribbon equivalence

\[
\operatorname{Rep}(U)\simeq\mathcal C\boxtimes\mathcal C^{\mathrm{rev}}.
\tag{1}
\]

Let \(X(\tau)=(f_{a,b}(\tau))\) be its actual character matrix in the paired simple-label convention of [spectral integrality](paired-character-spectral-integrality.md). The paired action of the modular generator is

\[
X(-1/\tau)=S X(\tau)S^{-1},\qquad S^4=1,
\tag{2}
\]

where the factor matrix \(S\) has its positive vacuum normalization. Categorical positivity from the [conformal-base theorem](nonunitary-extension.md#conformal-subalgebra-theorem) gives

\[
S_{0a}=S_{a0}=\frac{d_a}{\sqrt{\operatorname{Dim}\mathcal C}}>0.
\tag{3}
\]

No positive Hermitian VOA structure is required. Only these categorical matrix entries are used.

Set \(X_i=X(i)\). Every entry is strictly positive and real: it is the convergent ordinary trace at the real nome \(q=e^{-2\pi}\), and every module is nonzero with nonnegative graded multiplicities. Therefore Perron–Frobenius gives a simple positive eigenvalue \(\lambda\), strictly dominating the other eigenvalues in modulus, and right and left eigenvectors \(v,w\) with strictly positive entries. Normalize \(w^{\mathsf T}v=1\).

By (2), \(S\) preserves the one-dimensional Perron eigenspace. If \(Sv=\alpha v\), then the vacuum coordinate and (3) give

\[
\alpha v_0=\sum_a S_{0a}v_a>0.
\]

Since \(\alpha^4=1\), it follows that \(\alpha=1\). The left eigenvector gives the same conclusion using the positive vacuum column. Thus

\[
\boxed{Sv=v,\qquad w^{\mathsf T}S=w^{\mathsf T}.}
\tag{4}
\]

The Perron projector

\[
E=v w^{\mathsf T}
\tag{5}
\]

has strictly positive entries, rank one, and commutes with \(S\). Consequently ordinary Fourier positivity does not rule out an elliptic fixed projector. It canonically produces one over the algebraic coefficient field. Whether this projector is integral at two is the separate issue considered next.

The integral spectral theorem gives

\[
F_i(t)=\det(t-X_i)=F_U(t,1728)\in\mathbb Z[t].
\tag{6}
\]

In particular, \(\lambda\) is an algebraic integer. Neither \(\lambda\) being a unit at a prime above two nor its reduction being separated from the other spectral roots follows from (3)–(6); both conditions below are explicitly retained when used.

## Separated spectral component

Work in a finite coefficient extension containing the matrices and \(\lambda\), at a DVR \(R\) above two. Write

\[
F_i(t)=(t-\lambda)Q(t),\qquad Q\in R[t].
\tag{7}
\]

The coefficients of the monic quotient are integral because \(\lambda\) and the coefficients of \(F_i\) are integral. The Perron root is simple in characteristic zero, so \(Q(\lambda)=F_i'(\lambda)\ne0\).

Assume now that this root is separated in the residue field:

\[
Q(\lambda)\in R^\times.
\tag{8}
\]

This is a local assumption about this one spectral component; it is weaker than the entire fiber being étale. For every lattice \(L\) preserved by \(X_i\), the spectral projector has the formula

\[
\boxed{E=\frac{Q(X_i)}{Q(\lambda)}\in\operatorname{End}_R(L).}
\tag{9}
\]

Indeed \(Q(X_i)\) vanishes on the other generalized eigenspaces and acts by \(Q(\lambda)\) on the Perron line. This also proves that the formula is independent of the choice of right and left eigenvectors in (5). On every jointly \(X_i,S\)-stable lattice,

\[
L=EL\oplus(1-E)L,
\qquad \operatorname{rank}_R EL=1,
\qquad S|_{EL}=1.
\tag{10}
\]

Thus the separated positive spectral component is an unavoidable trivial group summand on any joint lattice. Choosing a different integral basis cannot absorb it into a regular \(C_4\)-block.

Let

\[
Y=\sum_{\pi\in S_d}c_\pi P_\pi,
\qquad c_\pi\in\mathbb Z,
\qquad \varepsilon(Y)=\sum_\pi c_\pi.
\tag{11}
\]

If \(Y\bmod4\) on \(L^{\otimes d}/4L^{\otimes d}\) factors through a projective \((R/4R)[C_4]\)-module, it is a conjugation norm. Compress it by the integral equivariant projector \(E^{\otimes d}\). Every tensor permutation acts as the identity on the rank-one summand \((EL)^{\otimes d}\), while the norm of an endomorphism of that line is multiplication by four. Hence

\[
\boxed{Y\text{ a modulus-four norm on a joint lattice}
\quad\Longrightarrow\quad4\mid\varepsilon(Y).}
\tag{12}
\]

The final divisibility is in \(\mathbb Z\): membership in \(4R\) contracts to divisibility by four, including ramified \(R\). The statement uses (8); it does not claim that the Perron projector is always integral.

The same argument applies to any separated rank-one spectral component commuting with a cyclic group of prime order. Its group character need not be trivial, because conjugation on its one-dimensional endomorphism space is trivial. It forces \(p\mid\varepsilon(Y)\) for a residue-characteristic-\(p\) norm certificate. Perron positivity is the additional actual-VOA input identifying the distinguished component and its \(S\)-character in the dyadic setting. No corresponding entrywise positivity at \(\tau=\rho\) is asserted.

## Étale fiber and discriminant support

There is a sharper conclusion if the full spectral fiber is étale at the relevant prime. Suppose

\[
\operatorname{disc}F_i\in R^\times.
\tag{13}
\]

After a finite unramified extension and completion, every spectral root has an integral rank-one projector of the form (9). Every jointly stable lattice therefore splits into rank-one eigenspaces of \(X_i\). Since \(S\) commutes with \(X_i\), it acts on each by a fourth root of unity. These roots all reduce to one in residue characteristic two. Thus the residual \(C_4\)-module has only \(J_1\) blocks:

\[
\boxed{\text{étale spectral fiber}
\quad\Longrightarrow\quad
\overline S=1\text{ on every joint lattice}.}
\tag{14}
\]

Over the full quotient \(R/4R\), the lattice is a sum of rank-one character modules. On a matrix entry between two such characters, the conjugation norm is multiplication by the sum of the four powers of their ratio. That sum is either four or zero before reduction. Therefore the norm operator on the entire endomorphism module is zero modulo four. A norm certificate must consequently be an ordinary zero operator modulo four in this decomposition; the projective-block mechanism adds no extra cancellation.

For the order-three elliptic operator at \(\rho\), the same conclusion holds when \(F_U(t,0)\) is étale at three: after splitting the spectral roots, the residual group acts trivially and its norm is zero. The earlier raw rectangle then reduces to the ordinary rank identity, rather than a new modular-representation relation.

Accordingly, a useful projective-block certificate on a joint lattice must be supported on a non-étale spectral component. In the dyadic Perron component this requires

\[
v_R\bigl(F_i'(\lambda)\bigr)>0
\tag{15}
\]

whenever the intended coefficient combination has \(\varepsilon(Y)\not\equiv0\pmod4\). This identifies a necessary support for the remaining mechanism. It does not show that (15) is sufficient, and it does not rule out relations with zero augmentation that use other spectral components.

## Literal reverse partner

The projector shape occurs in an actual common-base construction. Suppose strongly rational VOAs \(B,C\) are actual reverse partners, with positive module weights in the applicable mirror theorem, and \(B\otimes C\) embeds in a holomorphic CFT-type VOA \(W\) through the canonical diagonal pairing. Assume \(c(B)+c(C)=24n\). In the paired labeling the character matrix is

\[
X(\tau)=f_B(\tau)f_C(\tau)^{\mathsf T}.
\tag{16}
\]

It has rank one, with its sole nonzero eigenvalue

\[
a(\tau)=\operatorname{Tr}X(\tau)=Z_W(\tau)=P_W(j(\tau)).
\tag{17}
\]

At \(i\), \(a_i=P_W(1728)>0\) is an ordinary integer, and

\[
F_i(t)=t^{s-1}(t-a_i),
\qquad
E=X_i/a_i,
\qquad
F_i'(a_i)=a_i^{s-1}.
\tag{18}
\]

Thus, for \(s>1\), the Perron component is separated precisely when \(a_i\) is a unit at the chosen prime. The derivative criterion is automatic when \(s=1\), where the whole representation is already one-dimensional. A unit value is an explicit premise here, not a consequence of positivity. At two it is equivalent to \(\dim W_n\) being odd, since \(P_W(1728)\equiv\dim W_n\pmod4\).

All cyclic pairing endpoints over \((B\otimes C)^{\otimes d}\) have character \(Z_W^d\), and permuting the actual \(C\)-factors identifies the corresponding VOA extensions with \(W^{\otimes d}\); this is the established [literal mirror-pair limitation](common-base-construction.md#diagonal-and-coset-construction). Hence every selected permutation trace is

\[
\sum_\pi c_\pi Z_{W_\pi}(i)
=\varepsilon(Y)a_i^d.
\tag{19}
\]

If \(a_i\) is odd, (12) says that every jointly integral modulus-four norm certificate has \(4\mid\varepsilon(Y)\). Its numerical congruence in (19) is then automatic. Combinations with \(\varepsilon(Y)=0\) are exact zero-character relations in this literal construction. Positivity, the integral spectral polynomial, and the existence of all pairing endpoints do not create an additional arithmetic constraint here.

There is also a second-bit limitation even after parity has been obtained. If \(a_i\equiv2\pmod4\), then

\[
a_i^d\equiv0\pmod4\qquad(d\ge2).
\tag{20}
\]

Consequently any comparison using only these higher cyclic pairing traces modulo four loses the distinction between \(a_i\equiv0\) and \(a_i\equiv2\). Taking an odd tensor exponent preserves the relevant central-charge parity but does not repair this loss. For this literal base, recovering the missing dyadic bit requires an observable retaining linear information about \(a_i\), not only its powers of degree at least two.

## Exact selected denominator in the unit case

The rank-one construction also calculates the obstruction in the [canonical arithmetic order](paired-character-order.md). Let \(\mathcal O\subset M\) be its arithmetic order inside a chosen invariant tensor matrix order, and suppose the selected invariant permutation combination \(Y\) has a norm preimage in \(M\). Write

\[
\delta_Y=\min\{h\ge0:\varpi^hY\in N\mathcal O\},
\qquad e=v_\varpi(2).
\tag{21}
\]

The existing theorem gives \(\delta_Y\le2e\). Every row in \(\mathcal O\) has integral elliptic value. Applying its normalized trace to a norm preimage of \(\varpi^{\delta_Y}Y\) and using (19) gives

\[
\delta_Y+v_\varpi(\varepsilon(Y))+d\,v_\varpi(a_i)\ge2e.
\tag{22}
\]

In particular, if both \(a_i\) and \(\varepsilon(Y)\) are units, then

\[
\boxed{\delta_Y=2e.}
\tag{23}
\]

The selected norm class has the full dyadic denominator in this case. It cannot satisfy the sufficient bound \(\delta_Y<e\) by a choice of arithmetic normalization. If \(a_i\) is a unit and \(v_2(\varepsilon(Y))=1\), then (22) gives \(\delta_Y\ge e\), again excluding that bound. These are conditional exact/lower-bound statements; no odd critical dimension is asserted for a target whose Lin–Pei divisor requires evenness.

## Categorical lower bound on uniform conductor

There is a separate lower bound on the uniform lattice-width estimate from the canonical-order theorem. Let \(H_0\) be the original factor-label lattice, let \(H\) be any factor lattice preserved by the normalized modular \(S\)-matrix, and let \(w\) be the width of its elementary-divisor exponents relative to \(H_0\). In Smith coordinates,

\[
\operatorname{End}_R(H)
\subseteq\varpi^{-w}\operatorname{End}_R(H_0).
\tag{24}
\]

Put \(\mathfrak D=\sqrt{\operatorname{Dim}\mathcal C}\). Since \(S\in\operatorname{End}_R(H)\) and its original vacuum entry is \(S_{00}=1/\mathfrak D\), (24) gives

\[
\boxed{w\ge v_\varpi(\mathfrak D).}
\tag{25}
\]

For \(m\) tensor slots, the exact full-order conductor cost in the canonical-order note is \(mw\). In particular, if \(\operatorname{Dim}\mathcal C\) is an even rational integer and \(m\ge2\), then

\[
mw\ge m\,v_\varpi(\mathfrak D)
=\frac m2v_\varpi(\operatorname{Dim}\mathcal C)
\ge e.
\tag{26}
\]

Therefore the uniform full-order estimate cannot meet the strict inequality needed to retain modulus four in this range, regardless of which modular-stable lattice is chosen. This does not bound the actual Fourier-coefficient defect or the selected class \(\delta_Y\) from below by \(mw\): both can be strictly smaller. It shows precisely why improvement must use actual coefficients or the selected spectral trace, rather than the full matrix-order conductor alone. Passing to a ramified coefficient extension rescales both sides and does not change this conclusion.

The new reverse-category realizations can supply actual pairs such as (16), but the preceding calculations explain why the mere availability of a reverse partner does not resolve the arithmetic selection problem. An entangled base with genuinely different endpoint values, a selected trace cancellation on its non-étale spectral component, or additional physical multiplication data remains necessary. The [spectral trace-ideal calculation](selected-spectral-trace.md) gives a complementary route to numerical cancellation without asserting that a full norm class vanishes.
