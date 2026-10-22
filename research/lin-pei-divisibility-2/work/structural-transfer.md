# Structural elliptic transfer

Research date: 2026-10-22. The full [entry](../ENTRY.md) and [input guide](../input/README.md) govern this exploration. The supplied unitary VOA–net theorem is used at commit 1581d4c. The new forward result is a uniform congruence among several actual holomorphic extensions of one unitary base, obtained from the residual elliptic representation and a rectangular Young symmetrizer. It can apply when every scalar comparison between two pairing extensions fails. A second result identifies why tensor stabilization with a cancellable auxiliary factor cannot repair that scalar failure. Neither result proves universal connectivity or the original nonunitary conjecture.

## One-prime arithmetic descent

Let \(U\) be strongly rational of central charge \(24n\), and let \(f\) be its column of ordinary irreducible-module characters, normalized by \(q^{L_0-n}\). Choose a number field \(K\), a prime \(\mathfrak p\mid3\), and put \(R=(\mathcal O_K)_{\mathfrak p}\). Assume its actual finite-image character representation \(\sigma\) has matrices in \(\operatorname{GL}_r(R)\). The Fourier coefficients of \(f\) are integers; fractional exponents have a common denominator and only finitely many are negative.

Every modular translate of an entry of \(f\) is an \(R\)-linear combination of these entries. The product over its finite modular orbit is a monic polynomial in the entry whose coefficients are invariant modular functions. Those coefficients are holomorphic on the upper half-plane, have a finite cusp pole, and have Fourier coefficients in \(R\). Successively subtracting their leading Laurent coefficients times powers of \(j\) puts them in \(R[j]\). Thus every entry of \(f(\rho)\), for \(\rho=(-1+\sqrt{-3})/2\), is integral over \(R\).

Let \(a_\nu\in\mathbb Z^r\) be branching rows of actual strongly rational holomorphic extensions \(V_\nu\supset U\), and \(c_\nu\in\mathbb Z\). For either elliptic stabilizer \(\gamma=ST\) or \((ST)^2\), suppose

\[
\sum_\nu\overline{c_\nu}\,\overline{a_\nu}
\in\operatorname{row}_k(\overline{\sigma(\gamma)}-I),
\qquad k=R/\mathfrak pR.
\tag{1}
\]

Then

\[
\boxed{\sum_\nu c_\nu\dim(V_\nu)_n\equiv0\pmod3.}
\tag{2}
\]

Indeed, lift a certificate in (1) to \(R\), evaluate at \(\rho\), and reduce at a maximal ideal above \(\mathfrak pR\) in the integral closure in a finite field extension containing the character values. The character column is fixed by \(\sigma(\gamma)\). The rational integer \(\sum_\nu c_\nu Z_{V_\nu}(\rho)=\sum_\nu c_\nu P_{V_\nu}(0)\) lies in that ideal, whose contraction to \(\mathbb Z\) is \((3)\). The inherited identity \(\dim(V_\nu)_n\equiv P_{V_\nu}(0)\pmod{24}\) proves (2).

Only one prime above three is needed. Ramification at three is permitted; certificates at all residue-field factors are unnecessary for this rational-integer conclusion. A residue-field extension used in the calculation is also harmless, since solvability of a linear system descends to its original field. This sharpens the sufficient lifting conditions in the old [nonpointed transfer note](../../lin-pei-divisibility/msg/2026-10-07-nonpointed-transfer-gate.md), without changing its established congruences. Reduction at a prime above two would give parity only, not the factor four.

## Actual pairing extension

Suppose \(U\) is unitary and has a specified unitary ribbon equivalence

\[
\operatorname{Rep}(U)\simeq
\mathcal C^{\boxtimes m}\boxtimes
(\mathcal C^{\mathrm{rev}})^{\boxtimes m},
\tag{3}
\]

where \(\mathcal C\) is a unitary modular tensor category. An actual common base \(U\) is a premise; abstract categorical factorization does not construct it.

For every \(\pi\in S_m\), pair the \(j\)-th factor with the \(\pi(j)\)-th reversed factor. Tensor products of the canonical diagonal algebra give a normalized haploid commutative \(C^*\)-Frobenius algebra \(L_\pi\), with underlying object

\[
L_\pi=\bigoplus_{i_1,\ldots,i_m}
(X_{i_1}\boxtimes\cdots\boxtimes X_{i_m})
\boxtimes
(X^*_{i_{\pi^{-1}(1)}}\boxtimes\cdots
\boxtimes X^*_{i_{\pi^{-1}(m)}}).
\tag{4}
\]

The diagonal algebra is the canonical full-center algebra under \(\mathcal Z(\mathcal C)\simeq\mathcal C\boxtimes\mathcal C^{\mathrm{rev}}\); its Lagrangian property is the canonical-algebra case of [Davydov–Müger–Nikshych–Ostrik, Proposition 4.8 and Remark 4.9(ii)](https://arxiv.org/pdf/1009.2117#page=17). In the unitary category its evaluation multiplication and adjoint give the normalized Q-system. Tensor product and permutation preserve those properties. Its dimension is \(\operatorname{Dim}(\mathcal C)^m\), whose square is the global dimension of (3); the local-module category is trivial.

The supplied [finite-index extension correspondence](../input/openai/unitary-voa-conformal-nets/08-exhaustion.tex) therefore constructs a simple unitary CFT-type VOA \(V_\pi\supset U\), with branching object (4), for every \(\pi\). Each is strongly rational by [Creutzig–McRae–Shimizu–Yadav, Theorem 4.10, v2](https://arxiv.org/pdf/2409.14618v2#page=47): it is simple, nonnegatively graded, and contains a strongly rational conformal VOA. Its local-module category is trivial, so it is holomorphic. Thus all pairing endpoints exist once the unitary base (3) is supplied.

Let \(H\) be the simple-object label space of \(\mathcal C\) after reduction at the chosen prime. With dual labeling in the reversed factors, the paired character space is

\[
E_m=\operatorname{End}_k(H^{\otimes m}),
\qquad b_\pi(Z)=\operatorname{Tr}(P_\pi Z),
\tag{5}
\]

where \(b_\pi\) is the branching row and \(P_\pi\) permutes tensor factors. This equation fixes the permutation convention in (4); alternatively one may replace every permutation by its inverse.

Choose a scalar normalization \(M\) of the reduced categorical \(ST\) matrix with \(M^6=I\), and put \(G=M^2\). Then \(G^3=I\). Scalar factors cancel between the two halves, and the paired elliptic operator for \((ST)^2\) is

\[
\sigma((ST)^2)=\operatorname{Ad}_{G^{\otimes m}}.
\tag{6}
\]

The actual paired character matrices and an integral lattice as in (1) are hypotheses of the arithmetic statement. Their categorical identification uses the ribbon equivalence (3) and the central-charge normalization \(c(U)=24n\), as in the old nonpointed note. In particular the paired categorical matrices have trivial total anomaly, and the modular relation fixes the common sign of the character \(S\)-matrix. A finite residue-field extension for the scalar normalization is harmless.

## Rectangular transfer

Write the reduced elliptic Jordan decomposition as

\[
H=J_1^{\oplus a}\oplus J_2^{\oplus b}\oplus J_3^{\oplus c},
\qquad d=(a+1)(b+1).
\tag{7}
\]

Here \(J_s\) is the size-\(s\) unipotent block. Take \(m=d\) in (3), or \(m>d\) and use the following operators on the first \(d\) factors. Fill a rectangle with \(a+1\) rows and \(b+1\) columns by \(1,\ldots,d\), in row order. Let \(\mathcal R,\mathcal K\subset S_d\) be its row and column permutation groups. Define the integral, unnormalized Young element

\[
Y_{a,b}=
\left(\sum_{r\in\mathcal R}r\right)
\left(\sum_{s\in\mathcal K}\operatorname{sgn}(s)s\right)
=\sum_{\pi\in S_d}c_\pi\pi.
\tag{8}
\]

Then the actual holomorphic pairing extensions obey

\[
\boxed{\sum_{\pi\in S_d}c_\pi\,\dim(V_\pi)_n\equiv0\pmod3.}
\tag{9}
\]

Since \(\mathcal R\cap\mathcal K=\{1\}\), the products \(rs\) in (8) are distinct and \(c_\pi\in\{0,1,-1\}\), with \(c_{\mathrm{id}}=1\). There is no factorial denominator. Thus if every other nonzero term in (9) has the required three-primary divisibility, the identity-pairing endpoint does too. This is a relation for every possible elliptic Jordan type, conditional on the actual base and integral modular lattice.

### Stable super vector space

Consider finite \(kC_3\)-modules modulo maps factoring through projective modules. Tensoring a projective module with any module remains projective: the map \(g\otimes w\mapsto g\otimes g^{-1}w\) converts the diagonal action on \(kC_3\otimes W\) to the regular action on its first factor. Thus this stable quotient is a symmetric tensor category.

The block \(\varepsilon=J_2\), with \(Gu=u\), \(Gv=v+u\), behaves as an odd line there. Define

\[
\omega(1)=u\otimes v-v\otimes u,\qquad
p(u\otimes v)=\tfrac12,\quad
p(v\otimes u)=-\tfrac12,\quad p(u\otimes u)=p(v\otimes v)=0.
\tag{10}
\]

Both maps are equivariant, \(p\omega=1\), and \(\ker p=\operatorname{Sym}^2\varepsilon=J_3\) is projective. Hence \(\varepsilon^{\otimes2}\simeq1\) stably, and the flip acts as \(-1\). The only nontrivial associativity check for this odd line is

\[
(p\otimes1)(1\otimes\omega)
=(1\otimes p)(\omega\otimes1)
=-\tfrac12\,1_\varepsilon=1_\varepsilon
\quad\text{in characteristic three}.
\tag{11}
\]

It follows that sending the even line to \(J_1\) and the odd line to \(J_2\) defines a symmetric tensor functor from super vector spaces into this stable category. The functor need not be full; additional stable maps between \(J_1\) and \(J_2\) are not being discarded by an unjustified semisimplification. Under it, the residual object \(J_1^a\oplus J_2^b\) is the image of \(k^{a|b}\).

The raw rectangular Young element (8) acts as zero on the super tensor power \((k^{a|b})^{\otimes d}\). Over characteristic zero this is the super hook theorem, explicitly in [Lehrer–Zhang, Theorem 2.3 and equation (2.7)](https://www.cambridge.org/core/journals/nagoya-mathematical-journal/article/second-fundamental-theorem-of-invariant-theory-for-the-orthosymplectic-supergroup/C0A3AB442E2DAB0D9F7EECD88DF8AE3E). Its signed permutation matrices and (8) have integer entries in the standard super basis. Since their resulting matrix is zero over \(\mathbb Q\), it is identically zero over \(\mathbb Z\) and after reduction to characteristic three. No normalized idempotent or division by a hook length is used.

Consequently the operator \(Y_{a,b}(P)=\sum_\pi c_\pi P_\pi\) on \(H^{\otimes d}\) is zero in the stable category: it factors through a projective module. The \(J_3\) summands in (7) already vanish in that category.

### From a stable identity to an elliptic certificate

For any \(kC_3\)-module \(F\), an equivariant endomorphism factoring through a projective module is in the image of the conjugation norm

\[
N_{\operatorname{End}}(h)
=h+GhG^{-1}+G^2hG^{-2}
=(\operatorname{Ad}_G-I)^2h.
\tag{12}
\]

Here is a direct proof of the needed direction. A projective is a summand of \(kC_3\otimes L\) with regular action on the first factor, so it suffices to factor through that free module. Write an equivariant map \(F\to kC_3\otimes L\) using its identity coefficient \(a:F\to L\); its coefficient at \(g\) is \(a g^{-1}\). An equivariant map back is determined by \(b:L\to F\), with its value at \(g\otimes\ell\) equal to \(g b(\ell)\). Their composite is \(\sum_g g(ba)g^{-1}\), exactly (12).

Apply this to \(F=H^{\otimes d}\). The stable identity proves

\[
\sum_\pi c_\pi P_\pi
\in\operatorname{im}
\bigl(\operatorname{Ad}_{G^{\otimes d}}-I\bigr).
\tag{13}
\]

The nondegenerate trace pairing turns (13) into the row certificate for \(\sum_\pi c_\pi b_\pi\); inverse conjugation has the same image. Equation (1) proves (9). The relation also follows from the full \(ST\) stabilizer, since \(\operatorname{im}(T^2-I)\subseteq\operatorname{im}(T-I)\). Charge conjugation introduces no missing condition.

For \(b=0\), the rectangle is a column and (9) is the alternating relation on \(a+1\) endpoints' tensor slots. One can see this case directly: \(H=k^a\oplus Q\), so its alternating operator vanishes on \((k^a)^{\otimes(a+1)}\), while the remaining permutation-stable direct summand is projective. For \(a=0\) it is the symmetric relation on \(b+1\) slots. If \(a=b=0\), \(d=1\) and the diagonal extension itself has coefficient divisible by three.

The old exact [\(SU(4)_3\) calculation](../../lin-pei-divisibility/msg/2026-10-07-global-dimension-jordan-obstruction.md) supplies \(H=J_1^2\oplus J_3^6\) at one explicit prime, with an integral modular lattice there. Thus any actual base (3) for this category with \(m=3\) has six actual endpoints satisfying

\[
D_{\mathrm{id}}+D_{(123)}+D_{(132)}
\equiv D_{(12)}+D_{(13)}+D_{(23)}\pmod3,
\qquad D_\pi=\dim(V_\pi)_n.
\tag{14}
\]

This uses an inherited one-category computation to demonstrate a new mechanism, rather than performing another family verification. For \(m=2\), that same residual representation obstructs every scalar comparison of the diagonal and crossed rows. It does not obstruct (14). If \(U\) literally factors into repeated identical VOA factors and their partners, permuting factors can make all \(V_\pi\) isomorphic and the relation tautological; (3) alone does not assert such a VOA factorization.

## Tensor stabilization obstruction

A complementary exact theorem allows arbitrary auxiliary representations and even different auxiliary rows. Let \(M^6=I\) act on \(H\), and suppose \(G=M^2\) has at least two Jordan blocks of sizes one or two. On \(E=\operatorname{End}(H\otimes H)\), put

\[
\sigma=\operatorname{Ad}_{M\otimes M},\qquad
A(Z)=\operatorname{Tr}Z,\qquad B(Z)=\operatorname{Tr}(PZ).
\tag{15}
\]

For any auxiliary space \(W\), any invertible \(T_W\), any \(\alpha,\beta\in W^*\), and any \(t\in k\),

\[
\boxed{
tB\otimes\beta-A\otimes\alpha
\in\operatorname{row}(\sigma\otimes T_W-I)
\quad\Longleftrightarrow\quad
\alpha,\ t\beta\in\operatorname{row}(T_W-I).
}
\tag{16}
\]

**Proof.** Let \(C=M^3\), an involution. Since \(M=CG^2\), choose the Jordan decomposition of \(G\) separately on the \(C=\pm1\) spaces. Projectors \(e_i,e_j\) onto two distinct residual blocks commute with \(M\). Their dimensions \(d_i,d_j\in\{1,2\}\) are units in \(k\). The fixed endomorphisms

\[
x=(d_id_j)^{-1}(e_i\otimes e_j),\qquad y=Px
\]

satisfy

\[
(A(x),B(x))=(1,0),\qquad (A(y),B(y))=(0,1).
\tag{17}
\]

Pulling a certificate in (16) back through the equivariant maps \(w\mapsto x\otimes w\) and \(w\mapsto y\otimes w\) gives \(-\alpha\) and \(t\beta\) as row differences. Conversely, if \(\alpha=u(T_W-I)\), \(t\beta=v(T_W-I)\), then

\[
(B\otimes v-A\otimes u)(\sigma\otimes T_W-I)
=tB\otimes\beta-A\otimes\alpha,
\]

because \(A\sigma=A\), \(B\sigma=B\). ∎

This is already the full \(ST\) stabilizer; its powers include charge conjugation. The witnesses in (17) are charge-conjugation even as endomorphisms. Auxiliary rows need not themselves be invariant for (16).

For a common actual holomorphic auxiliary \(S\), its reduced elliptic character vector is fixed by \(T_W\). If \(\alpha=\beta\) and \(P_S(0)=\alpha f_S(\rho)\not\equiv0\pmod3\), then \(\alpha\) is not a row difference and (16) excludes every scalar certificate. This is exactly the cancellation condition for the polynomial constant under literal tensor product. If \(t\ne0\) and a certificate exists, both stabilized endpoint rows are individually row differences; their elliptic values vanish separately even on correlated invariant character vectors.

This also explains what happens when an auxiliary category is chosen to remove the Jordan obstruction. If \(H\) has residual multiplicities \((a,b)\) and \(K\) has \((x,y)\), then

\[
J_2\otimes J_2=J_1\oplus J_3
\quad\Longrightarrow\quad
(a',b')=(ax+by,ay+bx),\quad
a'+b'=(a+b)(x+y).
\tag{18}
\]

For the old \(SU(4)_3\) witness the pair is \((2x,2y)\): every nonprojective auxiliary retains the scalar obstruction. A projective auxiliary removes it, but its invariant pairing rows are norms, hence row differences; its holomorphic elliptic value is zero modulo three and cannot be cancelled. The stronger statement (16) allows auxiliaries that depend on the input or differ at the two ends.

These claims concern modular-row certificates on the displayed tensor common base. An entangled common subalgebra or additional identities specific to actual VOA characters can escape them. They do not rule out every tensor-assisted proof.

## Connectivity boundary

[Möller–Rayhaun, arXiv:2410.18166v2, Definition 4.3 and Conjecture 5.6](https://arxiv.org/html/2410.18166v2#S5) distinguish actual common-subalgebra chains from Witt equivalence; the converse remains conjectural. Their proved inner version preserves the Heisenberg commutant, so it cannot universally replace a current-free target by a lattice seed. Remark 4.16 explains that finite-dimensional interface data can generate an infinite-rank symmetry category, and therefore need not provide the finite character representation used here. Remark 8.3 and Example 8.17 also warn against replacing general connectivity by a chain using one fixed prime.

The needed structural construction is now more specific: an actual common base whose branching rows connect the target to controlled endpoint values in the elliptic coinvariant space. The rectangle relation (9) supplies a uniform mechanism for any residual elliptic type; the two-endpoint tensor obstruction (16) identifies a shortcut that cannot supply this connection. The supplied theorem realizes every pairing Q-system over an existing unitary base, but does not construct such a base for an arbitrary target. Abstract Witt triviality and a relative index do not specify these branching-row classes. The nonunitary portion of the original task remains separate.

The new arguments received author readback; no independent audit or numerical family scan was commissioned.
