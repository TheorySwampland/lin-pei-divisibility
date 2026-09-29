# Lattice automorphism normal form

Audit date: 2026-09-29. The relevant result applies to arbitrary even positive definite lattices, including lattices with roots and lattices whose roots do not span the full real space. Thus a theorem for all rationally shifted lattice lifts of prime order can cover all prime-order automorphisms of lattice VOAs.

## Primary theorem

[Höhn–Möller, arXiv:2010.00849v3, Theorem 2.13](https://arxiv.org/html/2010.00849v3#S2.Thmthm13) states the required finite-order conjugacy normal form for every even positive definite lattice \(L\):

\[
k g k^{-1}=\widehat\nu\,\exp(2\pi i h(0)),
\qquad
h\in (L^\nu)\otimes_{\mathbb Z}\mathbb Q.
\]

Here \(\widehat\nu\) is a standard lift, and \(\nu\) belongs to the subgroup \(H_\Delta\subset O(L)\) preserving a chosen simple-root system. [Proposition 2.10](https://arxiv.org/html/2010.00849v3#S2.Thmthm10) identifies the outer automorphism group with \(O(L)/W\), where \(W\) is the root Weyl group; \(H_\Delta\) maps isomorphically onto this quotient. Theorem 2.13 explicitly allows a reductive weight-one Lie algebra, despite intermediate Proposition 2.8 having a semisimplicity assumption.

The assertion needed here is existence of this representative. No uniqueness of the shift orbit is required. Neither unimodularity, rank 24, type zero nor unitarity is a hypothesis of this normal-form theorem.

## Order argument

Assume \(g\) has prime order \(p\), and put \(g_0=kgk^{-1}\) in the displayed form. The standard Heisenberg Cartan subalgebra is

\[
\mathcal H=\{x(-1)\mathbf1:x\in L\otimes_{\mathbb Z}\mathbb C\}.
\]

The inner torus element \(\exp(2\pi i h(0))\) acts trivially on \(\mathcal H\), whereas \(\widehat\nu\) acts there as \(\nu\). Restricting \(g_0^p=1\) to \(\mathcal H\) gives

\[
\nu^p=1.
\]

Consequently \(|\nu|\in\{1,p\}\). This is a direct argument on the Cartan subalgebra, so no choice of a Weyl-group coset representative can introduce an underlying lattice-isometry order larger than \(p\) in this normal form. Equivalently, \(\nu\) represents the image of \(g_0\) in the outer quotient through the splitting \(H_\Delta\).

For arbitrary finite order \(N=|g|\), the identical argument gives \(|\nu|\mid N\).

## Lift doubling

The order of the standard lift \(\widehat\nu\) need not equal the order of \(\nu\). The correction is part of the allowed shift; it does not change the preceding conclusion about \(\nu\).

For an odd prime \(p\) and \(|\nu|=p\), the standard lift has order \(p\), and commutativity gives

\[
g_0^p=\exp(2\pi i p h(0)).
\]

Hence \(ph\in L'\), the dual lattice. For a unimodular lattice this becomes \(ph\in L\).

For \(p=2\), an involution \(\nu\) may have a standard lift of order 4. In that case

\[
\widehat\nu^{\,2}\exp(4\pi i h(0))=1
\]

is the necessary cancellation condition. It is not valid to replace it with \(2h\in L'\) unless the standard lift itself has order 2. [Höhn–Möller, Proposition 2.15](https://arxiv.org/html/2010.00849v3#S2.Thmthm15) gives precisely these two cases; its displayed shift uses the opposite exponential sign, which is accommodated by replacing \(h\) with \(-h\).

If \(\nu=1\), take the standard lift to be the identity. Then \(g_0\) is a pure torus shift and \(ph\in L'\).

## Consequence for the orbifold argument

Suppose a proof establishes Lin–Pei divisibility for every order-\(p\), type-zero automorphism

\[
\widehat\nu\exp(2\pi i h(0))
\]

of \(V_L\), where \(L\) is even positive definite unimodular of rank \(24n\), \(\nu\) has order \(1\) or \(p\), and \(h\) is rational and \(\nu\)-fixed. Provided the proof includes the involution lift-doubling case, the normal form upgrades its automorphism scope to **all** order-\(p\), type-zero automorphisms of those lattice VOAs.

Indeed, conjugation transports the fixed-point subalgebra, the twisted modules and their conformal gradings. It therefore preserves the twisted conformal weight and type, and transports the cyclic orbifold extension whenever that extension satisfies the assumed construction hypotheses. The resulting character and its constant coefficient are unchanged.

The required divisibility arguments are now proved and independently reviewed in [the odd-prime note](lattice-shift.md), [its review](lattice-shift-review.md), and [the involution note](lattice-involution.md). Their combination with this reduction covers every type-zero prime-order automorphism of the stated lattice VOAs. It does not assert that an arbitrary strongly rational holomorphic VOA is a prime cyclic lattice orbifold.

## Verification boundary

The complete Section 2.3 and the preceding finite-order normal-form statements were inspected in the primary v3 HTML. The v3 source is dated 2026-02-02 and explicitly repairs a missing finite-order assumption in an earlier intermediate statement; the application here has finite order throughout. The Leech-lattice normal form was not used to infer the rooted-lattice claim.

An independent review also checked the mixed reductive case. The restriction of \(g\) preserves the center and the semisimple derived algebra of \((V_L)_1\). The semisimple conjugation argument lifts through the inner automorphism group; the center already belongs to the full Cartan subalgebra. The remaining torus conjugation projects the shift to the \(\nu\)-fixed space. This argument does not require \(L\) itself to split as a direct sum along its root span.
