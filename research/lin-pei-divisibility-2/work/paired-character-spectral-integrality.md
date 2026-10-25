# Paired character spectral integrality

Research date: 2026-10-25. The [entry](../ENTRY.md) was reread in full for the continuation from `463b0d9`. This note extracts an integral spectral polynomial from the actual character matrix of a paired base, and interprets its power traces through holomorphic pairing extensions. It removes the global character-basis integrality premise for this spectral object and for a corresponding pointwise elliptic construction. It also identifies the remaining compatibility condition: a jointly stable lattice need not preserve useful projective blocks of the elliptic operator. No common base for an arbitrary target is constructed, and no independent audit or family scan is included.

## Actual paired base

Let \(U\) be a strongly rational CFT-type VOA of central charge \(24n\), embedded conformally in an eligible holomorphic CFT-type VOA. Suppose a specified ribbon equivalence gives

\[
\operatorname{Rep}(U)\simeq\mathcal C\boxtimes\mathcal C^{\mathrm{rev}}.
\tag{1}
\]

Write \(s=|\operatorname{Irr}(\mathcal C)|\), and arrange the actual ordinary \(U\)-module characters into an \(s\times s\) matrix

\[
X(\tau)=(f_{i,j}(\tau))_{i,j},
\tag{2}
\]

using the dual labeling on the second factor. Thus the diagonal pairing row is \(\operatorname{Tr}X\), and the paired modular action is conjugation by the factor's projective modular representation. All statements are relative to the specified pairing (1); the construction is not asserted to be an invariant of an arbitrary holomorphic target with no chosen base.

The [completion CFT theorem](holomorphic-completion-cft.md), in its recorded author-proof status, supplies eligible holomorphic pairing extensions of every \(U^{\otimes k}\). The hypotheses persist because \(U^{\otimes k}\) is embedded in the corresponding tensor power of the given host. Pairing the \(k\) factors by a \(k\)-cycle gives an actual extension \(W_k\) with

\[
Z_{W_k}(\tau)=\operatorname{Tr}X(\tau)^k=P_k(j(\tau)),
\qquad P_k\in\mathbb Z[j].
\tag{3}
\]

Its central charge is \(24nk\); its character polynomial is monic of degree \(nk\). Equation (3) follows by summing the branching labels around the cycle. More generally, for \(\pi\in S_k\), the actual pairing endpoint has character

\[
Z_{W_\pi}(\tau)
=\operatorname{Tr}\bigl(P_\pi X(\tau)^{\otimes k}\bigr)
=\prod_{c\text{ cycle of }\pi}P_{|c|}(j(\tau)).
\tag{4}
\]

No assertion that \(U\) itself factors as a tensor product of VOAs is used. Equation (4) concerns the actual tensor powers of the supplied base and their canonical pairing algebras. These endpoints need not be the original holomorphic host or tensor powers of that host.

## Integral spectral polynomial

**Theorem.** The characteristic polynomial and determinant series of (2) have integral polynomial coefficients:

\[
\boxed{
F_U(\lambda,j)=\det(\lambda I_s-X)\in\mathbb Z[j,\lambda],
\qquad
D_U(t,j)=\det(I_s-tX)\in\mathbb Z[j,t].}
\tag{5}
\]

In particular, \(F_U\) defines a finite free spectral algebra

\[
\mathscr A_U=\mathbb Z[j,\lambda]/(F_U),
\qquad \operatorname{rank}_{\mathbb Z[j]}\mathscr A_U=s.
\tag{6}
\]

This is an integral algebra extracted from the actual character matrix. It need not be reduced, and no interpretation as an integral VOA or a state-space order is claimed.

The proof retains the relevant primes directly. Write \(e_a(X)\) for the \(a\)-th elementary characteristic coefficient. It is a signed sum of principal minors. Since every entry of \(X\) has an integral Fourier expansion with a common denominator \(N\) for the exponents,

\[
e_a(X)\in\mathbb Z((q^{1/N})).
\tag{7}
\]

The exact conjugation covariance gives

\[
e_a(X(\gamma\tau))=e_a(X(\tau))
\qquad(\gamma\in\mathrm{SL}_2(\mathbb Z)).
\tag{8}
\]

In particular, translation invariance removes every nonintegral Fourier exponent in (7). The coefficient function is holomorphic in the upper half-plane and has only a finite cusp pole. It is therefore a polynomial in \(j\). Successively subtracting its leading integral Fourier coefficient times the corresponding power of the monic series \(j=q^{-1}+744+\cdots\) proves

\[
e_a(X)\in\mathbb Z[j].
\tag{9}
\]

This proves (5) without dividing by a factorial or imposing an integral modular matrix. The spectral theorem itself uses only the actual paired ordinary characters. The author completion theorem is used separately to interpret their power traces as the eligible holomorphic endpoints (3).

Equivalently,

\[
D_U(t,j)
=\exp\left(-\sum_{k\ge1}\frac{P_k(j)}k\,t^k\right)
\in\mathbb Z[j,t].
\tag{10}
\]

The expression on the right is an identity over \(\mathbb Q[j][[t]]\); its integrality here follows from the determinant proof above. No division by \(k\) is performed in a prime-local coefficient ring.

## Congruence between cyclic pairing endpoints

The integral determinant gives a further arithmetic statement across tensor powers. Let \(\phi_p:\mathbb Z[j]\to\mathbb Z[j]\) send \(j\) to \(j^p\) and fix integers. For \(p\nmid m\) and \(r\ge1\),

\[
\boxed{
P_{mp^r}(j)
\equiv P_{mp^{r-1}}(j^p)\pmod{p^r\mathbb Z[j]}.}
\tag{11}
\]

For completeness, factor the integral series (10) recursively in the form

\[
D_U(t,j)=\prod_{d\ge1}(1-a_d(j)t^d),
\qquad a_d\in\mathbb Z[j].
\tag{12}
\]

The recursion is integral because the coefficient at the next degree determines \(a_d\) with coefficient minus one. Logarithmic differentiation gives

\[
P_k(j)=\sum_{d\mid k}d\,a_d(j)^{k/d}.
\tag{13}
\]

For every \(a\in\mathbb Z[j]\), \(a^p\equiv\phi_p(a)\pmod p\). Repeated binomial expansion therefore gives

\[
a^{p^\ell u}-\phi_p(a)^{p^{\ell-1}u}
\in p^\ell\mathbb Z[j]
\qquad(\ell\ge1,\ u\ge1).
\tag{14}
\]

In (13) for \(k=mp^r\), write \(d=ep^v\), \(e\mid m\), \(0\le v\le r\). The \(v=r\) terms are multiples of \(p^r\). For \(v<r\), subtract the corresponding term of \(\phi_p(P_{mp^{r-1}})\) and apply (14) with \(\ell=r-v\), retaining the factor \(p^v\). This proves (11).

At \(j=0\), the Frobenius substitution disappears:

\[
P_{mp^r}(0)\equiv P_{mp^{r-1}}(0)\pmod{p^r}.
\tag{15}
\]

For the critical dimensions \(d_k=\dim(W_k)_{nk}\), the inherited identity \(d_k\equiv P_k(0)\pmod{24}\) yields, for example,

\[
d_{3m}\equiv d_m\pmod3,
\qquad
d_{2m}\equiv d_m\pmod2,
\qquad
d_{4m}\equiv d_{2m}\pmod4
\tag{16}
\]

when the corresponding coprimality condition in (11) holds. These compare actual cyclic-pairing endpoints at different central charges. They do not imply Lin–Pei for \(W_1\): multiplying the central-charge parameter by the relevant prime weakens the target divisor, and no forbidden downward inference is made.

## Pointwise elliptic lattice

Take \(z=i\) or \(\rho=(-1+\sqrt{-3})/2\), and write \(X_z=X(z)\). The finite-image modular representation makes the entries of \(X_z\) algebraic: take the finite modular orbit of each character entry, form its monic orbit polynomial over a number field's \(j\)-ring, and evaluate at \(j(z)\). This elementary algebraicity argument uses no prime-local integrality premise.

By (5), \(X_z\) is an integral endomorphism: it is annihilated by a monic polynomial with integer coefficients. Let \(G\) be a finite-order scalar normalization of the factor elliptic operator. For \(i\), take \(G^4=1\); for \(\rho\), take the order-three factor for \((ST)^2\). Scalar factors cancel in the paired representation. Modular covariance at the fixed point gives

\[
GX_z=X_zG.
\tag{17}
\]

Choose a number field containing these matrices and a DVR \(R\) at the relevant prime. For any full initial lattice \(L_0\), the sum

\[
L=\sum_{0\le a<s}\sum_{0\le b<\operatorname{ord}G}
X_z^aG^bL_0
\tag{18}
\]

is a full finite free \(R\)-lattice preserved by both operators. Finiteness and stability follow from (5), (17), and \(G^{\operatorname{ord}G}=1\). Thus a jointly stable pointwise lattice exists unconditionally for the supplied paired base.

This gives a direct replacement for the earlier global integral-character premise whenever the joint lattice has a useful elliptic block type. If a permutation combination \(Y\) on \(L^{\otimes d}\), reduced at three or modulo four as appropriate, factors through a projective group module, it is a conjugation norm. Since \(X_z^{\otimes d}\) commutes with the group,

\[
\operatorname{Tr}(Y X_z^{\otimes d})=0
\quad\text{in the corresponding coefficient ring}.
\tag{19}
\]

Indeed each term of a norm has the same trace against this commuting endomorphism. At three the residue field suffices, since a rational integer in the maximal ideal is divisible by three. At two retain \(R/4R\), as in [dyadic pairing lattice](dyadic-pairing-lattice.md); a rational integer in \(4R\) is divisible by four, including when \(R\) is ramified. Equation (4) identifies the left side with the actual endpoint character combination at \(z\). The standard constant-coefficient congruence then gives the same modulo-three or modulo-four relation at critical grade \(nd\).

Consequently the existing order-three rectangle and the order-four exterior/augmentation constructions apply to any jointly stable lattice obtained here. There is no requirement that the entire character column have integral coordinates in a global paired lattice. The actual endpoints are over \(U^{\otimes d}\), and their central charge is \(24nd\); neither the number of slots nor the charge is held fixed by this construction.

## Projective block compatibility remains

Joint stability alone does not preserve the useful residual blocks of a lattice chosen only for \(G\). Here is a sharp algebraic example, valid at both relevant primes and at modulus four.

Let \(q=p\), or let \(q=4\), and let \(R\) be a characteristic-zero DVR of residue characteristic \(p\) containing a primitive \(q\)-th root \(\zeta\). On \(H=K[C_q]\), take the regular operator \(G\), and let

\[
E=\frac1q\sum_{b=0}^{q-1}G^b
\tag{20}
\]

be the projector onto its invariant eigenspace. Then \(E\) commutes with \(G\), satisfies the monic equation \(E^2=E\), and

\[
\operatorname{Tr}(E^k)=1
\qquad(k\ge1).
\tag{21}
\]

Thus it meets even the strongest power-trace integrality conclusion above. There is a \(G\)-stable regular lattice \(R[C_q]\), and there are jointly \(E,G\)-stable lattices. However, no joint lattice is free of rank one over \(R[C_q]\), and its relevant reduction cannot be a free rank-one group module either.

If it did, the commuting endomorphism \(E\) would be an element of \(R[C_q]\) acting on that free module. The ring \(R[C_q]\) is local: its reduction at the maximal ideal is \(k[t]/(t-1)^q\). It has no nontrivial idempotent, contradicting the rank-one projector (20). Equivalently, its trace would be divisible by \(q\), contradicting (21). In the modulus-four formulation, a free \((R/4R)[C_4]\)-module has the same trace obstruction \(1\notin4R\). A residual full Jordan block would lift to such a free summand by the already proved lifting argument in the dyadic note, so that block must disappear on every jointly stable lattice in this rank-\(q\) example.

This is an algebraic obstruction to preserving a chosen projective block, not a proposed VOA character matrix. It proves that integrality of all cyclic-pairing traces cannot, on its own, identify a useful joint lattice with the lattice of the factor modular representation chosen independently of \(X_z\).

## Remaining construction target

The integral spectral algebra (6) and joint lattice (18) are supplied by the actual paired character matrix. The actual holomorphic endpoints provide their interpretation in (3)–(4). The remaining arithmetic condition is now compatibility between the action of that integral spectral algebra and useful projective or augmentation summands of the elliptic group action. The [canonical order approach](paired-character-order.md) measures a complementary conductor and selected norm obstruction without changing the global character data.

The new reverse-category theorem [Dong–Li–Ren–Wang, arXiv:2610.26907v1, Theorems 3.1 and 4.3](https://arxiv.org/html/2610.26907v1#S3) supplies actual opposite-category partners under its stated strongly regular and embedding/orbifold premises. It can help realize (1) when those premises are available. It does not locate a proper rational conformal base in every holomorphic target, and the spectral construction above likewise starts from an actual base rather than producing one. A universal common-base or endpoint-control mechanism remains necessary for the original Lin–Pei proposition.
