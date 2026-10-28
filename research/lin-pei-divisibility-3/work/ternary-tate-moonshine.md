# Ternary Tate vertex algebra and the moonshine hypothesis

The cyclic permutation construction exists over every supplied conformal integral model, without a perfect invariant pairing. Its compressed vertex algebra is exactly the Frobenius base change of the original model modulo three. Odd Tate cohomology vanishes automatically, and the inherited tensor conformal vector is an explicit norm. Neither fact kills the cubic conformal vector or the marked trace source. The primary modular-moonshine results inspected below do not add a holomorphic vanishing theorem for this source.

This is a focused author derivation, not an independent review. The [entry](../ENTRY.md) was read in full; the arithmetic specialization and [global integral model](conformal-dvr-seed.md) are accepted inputs. The [companion source calculation](ternary-tate-source.md) treats the actual mixed primal-dual trace map and its detector. The present note records the universal vertex operation and the exact scope of the relevant primary literature.

## Integral Tate quotient

Let \(R\) be the localization of the number-field integer ring at a prime above three. Write

\[
A=R/3R,\qquad F:A\longrightarrow A,\quad x\longmapsto x^3.
\tag{1}
\]

The ring \(A\) need not be a field or reduced. Let \(S\) be the supplied graded conformal integral vertex algebra, with finite free grades. Put \(U=S^{\otimes_R3}\), let \(\sigma\) cyclically permute the tensor factors, and set \(N=1+\sigma+\sigma^2\).

The norm image is a vertex ideal of the fixed-point vertex algebra:

\[
a_mN(x)=N(a_mx),\qquad
N(x)_ma=N(x_ma),\qquad a\in U^{C_3}.
\tag{2}
\]

Thus

\[
T(S)=\widehat H^0(C_3,U)=U^{C_3}/N(U)
\tag{3}
\]

is a vertex algebra over \(A\). Equation (2) uses only the automorphism property and the integral modes.

Choose a homogeneous \(R\)-basis of \(S\). Its tensor cube is a permutation basis of \(U\). Every orbit has length one or three. The length-one orbits are exactly \(e\otimes e\otimes e\); their Tate groups are \(R/3R\) in even degree and zero in odd degree. Length-three orbits are regular \(R[C_3]\)-modules and have zero Tate cohomology. Consequently

\[
\widehat H^1(C_3,U)=0,
\qquad T(S)_{3h}\text{ is finite free over }A\text{ of rank }\operatorname{rank}_R S_h,
\qquad T(S)_j=0\ (3\nmid j).
\tag{4}
\]

No invariant form, semisimple reduction, or holomorphicity enters this argument.

Define the cubic diagonal

\[
\Gamma(a)=[a\otimes a\otimes a]\in T(S).
\tag{5}
\]

The mixed terms in \((a+b)^{\otimes3}\) are sums of length-three orbits. It follows that \(\Gamma\) is additive and

\[
\Gamma(ra)=r^3\Gamma(a).
\tag{6}
\]

Changing \(a\) by an element of \(3S\) does not change \(\Gamma(a)\). The basis calculation in (4) therefore gives a canonical isomorphism

\[
\boxed{
F^*(S/3S)=A\otimes_{A,F}(S/3S)
\xrightarrow{\ \sim\ }T(S),\qquad
r\otimes\bar a\longmapsto r\Gamma(a),
}
\tag{7}
\]

where the right side initially has three times the original conformal grading. This description remains valid for ramified \(R\); it does not assume that Frobenius is invertible or flat.

## Exact vertex product

The tensor-product field identity gives

\[
Y_U(a^{\otimes3},z)b^{\otimes3}
=\bigl(Y_S(a,z)b\bigr)^{\otimes3}.
\tag{8}
\]

For each coefficient, cyclically permuting the three mode indices partitions the terms into diagonal terms and length-three norms. A diagonal term with mode index \(m\) has exponent \(-3m-3\). Therefore

\[
\boxed{
\Gamma(a)_{3m+2}\Gamma(b)=\Gamma(a_mb),
\qquad
\Gamma(a)_r\Gamma(b)=0\quad(r\not\equiv2\pmod3).
}
\tag{9}
\]

This is an identity of actual vertex products, rather than an identity of characters. Compress the grading by three and define

\[
Y_{\mathrm{comp}}(u,z)=Y_{T(S)}(u,z^{1/3}).
\tag{10}
\]

Only integral powers occur by (9). Under (7), this is precisely the Frobenius-base-changed vertex algebra structure of \(S/3S\). The resulting OPE is exactly that base change; the permutation quotient does not supply an additional OPE relation.

The same coefficient argument gives the divided translation identity

\[
D_U^{[r]}\Gamma(a)=
\begin{cases}
\Gamma(D_S^{[s]}a),&r=3s,\\
0,&3\nmid r.
\end{cases}
\tag{11}
\]

Thus ordinary inherited translation vanishes, while compressed translation is supplied by the inherited third divided translation. It is not obtained by dividing an integral operator by three.

## Conformal vector

The conformal vector of the tensor-product model is

\[
\Omega=\omega\otimes\mathbf1\otimes\mathbf1
+\mathbf1\otimes\omega\otimes\mathbf1
+\mathbf1\otimes\mathbf1\otimes\omega
=N(\omega\otimes\mathbf1\otimes\mathbf1).
\tag{12}
\]

Hence \([\Omega]=0\) in \(T(S)\). This supplies a literal integral norm witness, but its source is the sum of three single-slot conformal insertions.

The compressed conformal vector is instead

\[
\omega_{\mathrm{comp}}=\Gamma(\omega),
\tag{13}
\]

which has weight six before compression and weight two afterward. It generates the Frobenius base change of the original Virasoro action. The conformal line saturation proved in [the discriminant trace calculation](discriminant-trace.md#exact-cancellation-on-the-distinguished-cyclic-source) makes \(\omega\) primitive in \(S_2\). Extending \(\omega\) to a basis in the proof of (7) shows that \(\Gamma(\omega)\) is a nonzero basis vector over \(A\). Therefore it is not a norm in \(U\).

On the compressed grade \(n\), its zero mode is multiplication by \(n^3=n\) in \(A\), so its trace is

\[
\operatorname{Tr}_{T(S)_{3n}}o_{\mathrm{comp}}(\Gamma(\omega))
=nD\pmod{3R}.
\tag{14}
\]

The vanishing of (12) says nothing about the vanishing of (14). Equating the two conformal insertions would discard both their different weights and their different Tate classes.

## Pairing boundary

An integral invariant form \(B\) on \(S\) induces a pairing on \(T(S)\), since pairing a norm with an invariant vector is divisible by three. On cubic diagonals it is

\[
B_T(\Gamma(a),\Gamma(b))=B(a,b)^3\pmod{3R}.
\tag{15}
\]

If \(G_h\) is the Gram matrix of \(B\) on \(S_h\), the Tate Gram matrix in a diagonal basis is its entrywise cube modulo three, and

\[
\det G_{T,3h}=(\det G_h)^3\pmod{3R}.
\tag{16}
\]

Because \(A\) is local, (16) is a unit exactly when \(\det G_h\) is a unit in \(R\). Thus the permutation Tate construction does not repair nonperfectness. When \(R\) is ramified, Frobenius can additionally kill nilpotent coefficients, so no exactness of Frobenius base change on a discriminant sequence is assumed.

The mixed primal-dual pairing remains available, as does the actual mixed trace-state source. They are treated in [the companion calculation](ternary-tate-source.md). They do not turn the inherited norm (12) into a norm witness for the cubic source.

## Primary theorem and its scope

The relevant source statements separate as follows.

| Source | Precise input and output | Relevance here |
| --- | --- | --- |
| [Borcherds–Ryba, *Modular Moonshine II*](https://math.berkeley.edu/~reb/papers/modular2/modular2.pdf), §2 and Theorem 3.1 | Tate cup products carry multilinear algebra identities. Propositions 2.3–2.4 obtain nondegenerate induced pairings from a self-dual integral pairing. | The vertex operation is general; nondegeneracy is additional. |
| Same paper, Theorem 4.7 | Odd Tate vanishing is proved for the listed Monster classes by transferring from Leech-lattice integral modules through the special \(2B\)-centralizer construction. | It is not a general theorem from holomorphicity and a Fricke property. |
| [Borcherds, *Modular Moonshine III*](https://math.berkeley.edu/~reb/papers/modular3/modular3.pdf), Proposition 3.1 and Lemma 3.2 | Self-dual homogeneous Monster Lie pieces make the Hodge adjoint integral; the Laplacian scalar \((m-1)n\) gives a contraction when it is a unit. | The integral adjoint is not supplied by a merely integral VOA form. |
| [Carnahan, arXiv:1710.00737v4](https://arxiv.org/html/1710.00737v4), Theorem 3.22 and Corollary 3.25 | A Monster-symmetric self-dual integral form makes the Monster modular-moonshine conclusions unconditional. | Its conclusion is specific to the moonshine module and its prime-order automorphisms. |
| Same paper, Proposition 2.40 | Integral abelian-intertwining gluing assumes \(1/N\) in the ring and self-dual generating forms. | It does not produce the required nonperfect integral gluing at the prime dividing \(N\). |
| [Griess–Lam, arXiv:1308.2270](https://arxiv.org/html/1308.2270), Lemma 7.24 and Theorem 7.26 | The \(3C\) Monster construction has a cubic-diagonal covering transversal; compression identifies its Tate vertex algebra with the indicated \(E_8\) reduction. | Its vertex-product mechanism is (9); its covering input is special to that construction. |

The derivation (1)–(16) above is given independently for the actual local coefficient ring, including possible ramification.

Borcherds–Ryba also explicitly distinguish the vanished inherited conformal vector in the Monster \(3C\) quotient from the compressed vertex algebra following Corollary 4.8. Their passage does not divide the vanished vector by three. This is the same structural distinction exhibited by (12)–(13).

## Remaining source relation

For the target, \(\tau_n=(D/12)\omega\) belongs naturally to \(S_2^\#\), and its class \(t_n\in S_2^\#/S_2\) has order dividing three locally. The desired relation is \(nt_n=0\). The universal theorem (7) provides no map identifying this discriminant quotient with a norm boundary in \(S^{\otimes3}\), and the stronger moonshine results listed above do not furnish such a map for an arbitrary eligible holomorphic VOA.

Any successful use of this construction must supply an additional integral relation involving the actual mixed trace source, or a chain-level comparison that remembers its discriminant. Odd-Tate vanishing, compression, and an integral norm witness for \(\Omega\) are already unconditional and do not provide that relation. No ternary divisibility proof is claimed here.
