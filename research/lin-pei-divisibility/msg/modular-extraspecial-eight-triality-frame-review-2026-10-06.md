# Independent review of the block triality frame

**PASS.** The reviewer read the entire saved [triality-frame proof](modular-extraspecial-eight-triality-frame-gate-2026-10-06.md), including its actual-action and Spin-lift inputs, and independently checked the claimed frame construction. The result applies to the stated canonical action and all its Spin-character twists for every positive integer $n$.

## Actual embedding and action

The inclusion

\[
\bigotimes_{j=1}^{6n}\operatorname{Fer}(R_j)^{\mathrm{even}}
\subset\operatorname{Fer}(48n)^{\mathrm{even}}
\subset V_{D_{24n}^+}
\]

is an actual conformal subalgebra inclusion. Each block is $L_{\mathfrak{so}_8}(1,0)$, has central charge four, and contributes its fermion stress tensor. Their stress tensors sum to that of the full seed. The equivalent full-rank lattice inclusion $D_4^{\perp6n}\subset D_{24n}^+$ confirms that there is no missing conformal summand.

The given global action projects to $R(g)^{\oplus6n}$ on the fermions. It therefore preserves each block and acts on its current $u(-1/2)v(-1/2)\mathbf1$ by applying $R(g)$ to both factors. These currents generate the simple affine block. This proves the restriction identity on the entire block. A scalar Spin sign and the quantum involution both act trivially there, so the argument does not presume an unproved equality of global lifts on the spinor extension.

## Triality and invariance

The reviewed dimension-eight Spin homomorphism sends $t$ to the positive volume element $\omega_8$. The real positive half-spin representation kills this element. Compact triality gives an automorphism $\tau$ with this half-spin representation as its vector representation; consequently $p\tau\widehat\rho$ factors through $A=C_2^6$.

The derivative $d\tau$ preserves the normalized invariant form, hence the affine commutation relations and the Sugawara vector. Its action on the vacuum module descends through the unique maximal proper submodule. Thus it is an actual conformal automorphism $T$ of the simple block. Equality

\[
T\alpha(h)T^{-1}=\alpha(\tau(h))
\]

holds on the generating current algebra and therefore on every state. This is sufficient even though triality need not preserve the spinor glue defining the full seed.

The resulting real matrices are commuting orthogonal involutions. One orthonormal basis diagonalizes all of them; changing the sign of a basis vector makes the diagonalizer orientation preserving when needed. Diagonal fermion signs fix each quadratic one-fermion Ising vector. Pulling those vectors back through the block automorphism gives eight individually fixed Ising vectors whose sum is the block conformal vector.

Applying the construction in all $6n$ blocks produces $48n$ mutually commuting Ising factors with sum $\omega_V$. Their products remain the products already defined in the embedded subalgebra. No automorphism of the full lattice VOA extending the block trialities is needed.

## Source check

The reviewer opened the primary sources cited in the proof and checked the relevant statements:

* [Ganter--Laures, §4.3, printed pp. 11--12](https://d-nb.info/1269681176/34#page=11) gives the real eight-dimensional vector and half-spin covers, their three central kernels, and the outer automorphisms lifting the half-spin covers.
* [Yang, §5, equations (5.1)--(5.2)](https://arxiv.org/pdf/1605.07223#page=10) states the induced diagram automorphism on the universal and simple affine VOAs.
* [Loney, §5.4, equations (5.46)--(5.48)](https://arxiv.org/pdf/1209.0018#page=62) identifies the even Neveu--Schwarz vacuum representation and describes triality preserving that vacuum summand.
* [Feingold--Ries--Weiner, §2, Theorem 1 and the following page](https://arxiv.org/pdf/hep-th/9501114#page=5) gives the irreducible central-charge-one-half even fermion vacuum module and its conformal vector. With unit-normalized fermions, its displayed coefficient becomes the $1/2$ used in the proof.

## Scope

The established inclusion is

\[
L(1/2,0)^{\otimes48n}\subset V^A
\]

with the same conformal vector. Every actual conformal VOA extension of $V^A$ therefore contains this full frame. In particular, any strongly rational holomorphic bosonic orbifold extension under consideration is framed and falls within the already reviewed framed divisibility theorem.

This verdict does not establish extension existence for an anomalous action, an absolute global String reference, or a sigma comparison for the original Pauli representation. Those are separate assertions and are not necessary for the structural conclusion. No mathematical correction is requested.
