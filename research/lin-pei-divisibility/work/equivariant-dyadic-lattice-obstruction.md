# Equivariant dyadic lattice obstruction

Status: proved and frozen after primary source checks, complete author readback, and root's sole independent whole-proof review, all passed without mathematical correction. This concerns a direct lattice bridge and does not disprove the fixed divisibility conjecture.

## Result

Put
\[
L=E_8\perp E_8\perp E_8,\qquad
g=(-1,1,1),\qquad
A=V_L,\qquad B=V_{D_{24}^{+}}.
\tag{1}
\]
Let \(\widehat g\) be the standard lift acting as inversion on the first lattice factor and as the identity on the other two. It has order two and cyclic type zero.

**Proposition.** There is no pair consisting of a \(g\)-stable full-rank sublattice \(T\subset L\) of odd index and a \(C_2\)-equivariant conformal VOA embedding
\[
V_T\longrightarrow B
\tag{2}
\]
for an inner \(C_2\)-action on \(B\), where the action on \(V_T\) is the restriction of \(\widehat g\) along the prescribed lattice inclusion \(V_T\subset A\).

The target embedding in (2) may be arbitrary conformal; it need not initially be presented by an inclusion of lattices. The source endpoint is the stated actual lattice inclusion. In particular, no equivariant common lattice of odd endpoint indices connects this supplied lattice action to the inner \(D_{24}^{+}\) seed. The [full Semispin automorphism lemma](semispin-full-automorphism.md) makes the inner qualification on the target action redundant, but that strengthening is not needed in the proof.

## Local obstruction

For a lattice \(M\), write \(M_2=M\otimes\mathbb Z_2\). Odd-index inclusions become equalities over \(\mathbb Z_2\). Thus an equivariant common lattice of odd endpoint indices would give an equivariant isometry
\[
(L_2,g)\cong((D_{24}^{+})_2,w)
\tag{3}
\]
for an involution \(w\in W(D_{24})\). The negative kernel on the left is \(E_8\otimes\mathbb Z_2\), a unimodular lattice of rank eight.

The Weyl group \(W(D_{24})\) consists of signed permutations with an even number of sign changes. An involution has \(a\) negative fixed coordinates, \(b\) positive fixed coordinates, and \(k\) two-cycles. The two signs on each two-cycle have product \(+1\); consequently \(a\) is even. Matching the negative eigenspace dimension in (3) gives
\[
a+k=8,\qquad a+b+2k=24,\qquad b=16-k\ge8.
\tag{4}
\]

Use
\[
D_{24}=\{x\in\mathbb Z^{24}:\textstyle\sum_i x_i\in2\mathbb Z\},
\qquad
D_{24}^{+}=D_{24}\cup\bigl((\tfrac12,\ldots,\tfrac12)+D_{24}\bigr).
\tag{5}
\]
A vector in the negative kernel of \(w\) has zero entries on all \(b\) positive fixed coordinates. Since \(b>0\), it cannot lie in the half-integral coset in (5); this remains true over \(\mathbb Z_2\). On each two-cycle the remaining coordinates have the form \((t,t)\) or \((t,-t)\). Such a pair contributes squared norm \(2t^2\) and an even coordinate sum. The sole parity condition is therefore that the sum of the \(a\) negative fixed coordinates be even. Directly, without a change of signed coordinate basis,
\[
\ker(w+1\mid(D_{24}^{+})_2)
\cong
\begin{cases}
(D_a)_2\perp(A_1)_2^{\perp k},&a\ge2,\\
(A_1)_2^{\perp8},&a=0.
\end{cases}
\tag{6}
\]
Here \(A_1\) has Gram matrix \((2)\). The corresponding determinant is \(4\cdot2^k\) when \(a\ge2\), and \(2^8\) when \(a=0\). It is never a \(2\)-adic unit. An equivariant isometry in (3) would identify this negative kernel with the unimodular source kernel, a contradiction.

## Target embedding

It remains to obtain (3) from an arbitrary target embedding (2). Let \(\mathfrak h_T=T\otimes\mathbb C\) be the distinguished Heisenberg space of \(V_T\), and let \(\mathfrak h\) be its image in \(B_1\cong\mathfrak{so}_{48}(\mathbb C)\). The target, restricted along (2), is a weak \(V_T\)-module. By [Dong–Li–Mason, Theorem 3.16](https://arxiv.org/html/q-alg/9508018), it is a direct sum of standard lattice modules. Every Heisenberg zero mode is diagonalizable on those modules, hence also on the invariant finite-dimensional space \(B_1\). Thus \(\mathfrak h\) is a toral abelian subalgebra of dimension \(24\), and is a Cartan subalgebra.

An inner VOA automorphism carries \(\mathfrak h\) to the standard Cartan of \(B\): the weight-one zero-mode group induces the full inner automorphism group of \(B_1\). Conjugate the embedding and the supplied target action together. The resulting linear map \(f:\mathfrak h_T\to D_{24}^{+}\otimes\mathbb C\) is an isometry, since a VOA homomorphism preserves the Heisenberg products \(u_1v=(u,v)\mathbf1\). For each \(\alpha\in T\), the nonzero image of \(e^\alpha\) is annihilated by all positive Heisenberg modes and has Heisenberg charge \(f(\alpha)\). In the standard Heisenberg decomposition of \(B\), such a vector is a scalar multiple of \(e^\beta\) for some \(\beta\in D_{24}^{+}\). Therefore \(f(\alpha)=\beta\), and \(T'=f(T)\) is an actual full-rank sublattice of \(D_{24}^{+}\).

Both endpoint lattices are unimodular, so
\[
[D_{24}^{+}:T']^2=\det T'=\det T=[L:T]^2.
\tag{7}
\]
The target lattice index is consequently odd. Equivariance makes the conjugated target involution preserve the standard Cartan. Since it is inner, its Cartan action is some \(w\in W(D_{24})\), and \(f(g\alpha)=wf(\alpha)\) for every \(\alpha\in T\). Tensoring the two odd-index lattice inclusions with \(\mathbb Z_2\) now gives precisely (3), which the local obstruction excludes. This proves the proposition. ∎

## Actual lift

For \(\alpha=(\alpha_1,\alpha_2,\alpha_3)\in L\), the integer
\((\alpha,g\alpha)=-\alpha_1^2+\alpha_2^2+\alpha_3^2\) is even. [van Ekeren–Möller–Scheithauer, Proposition 7.4, printed p.29](https://arxiv.org/pdf/1507.08142v3#page=29), therefore makes the standard lift an actual involution. The tensor-product lift specified after (1) is standard. It preserves \(V_T\) for every \(g\)-stable sublattice \(T\).

Only the eight moving Heisenberg directions contribute a twisted oscillator shift; the fixed tensor factors contain their ordinary vacua. The same paper's [Theorem 7.6, printed p.30](https://arxiv.org/pdf/1507.08142v3#page=30), and its [cyclic type convention, printed p.18](https://arxiv.org/pdf/1507.08142v3#page=18), give
\[
\rho(A(\widehat g))=\frac8{16}=\frac12,
\qquad
t=2^2\rho=2\equiv0\pmod2.
\tag{8}
\]
Thus the actual cyclic action is anomaly-free, and its nonidentity twisted module has positive conformal weight. The obstruction is not caused by a missing lift or an anomaly.

## Scope

This closes the universal direct odd-index lattice bridge already at rank \(24\) and group \(C_2\). The obstruction is integral at \(2\); the negative dimensions alone agree. It does not exclude an even-index common lattice, a multistep orbifold path, or a nonlattice common subalgebra.

The prescribed source inclusion is essential to the statement proved here. Unlike the rootless source in the frozen [order-three bridge obstruction](equivariant-lattice-bridge-obstruction.md), \(V_{E_8^{\oplus3}}\) has a nonabelian weight-one algebra. Allowing an arbitrary conformal source embedding could change its distinguished Cartan and would no longer force the negative eigenlattice \(E_8\). No obstruction to that broader construction is asserted.

## Review

The bounded auxiliary check independently obtained and verified the local negative-kernel calculation, including the exclusion of the half-integral coset over \(\mathbb Z_2\), both determinant cases, and the actual involution/type-zero calculation. The author directly checked the two primary sources cited above. Complete saved-file author readback passed all eight numbered displays, the target Cartan and charge argument, the equality of endpoint indices, and the distinction between the prescribed source inclusion and an arbitrary conformal source embedding; the readback also clarified that the proposition excludes a pair of maps. Root's sole independent whole-proof review passed the complete note and all eight displays without mathematical correction, independently checking every involution cycle case, the local half-coset exclusion and determinant, the weak-module-to-Cartan and charge-lattice argument, the equality of indices, and the actual standard lift and cyclic type. That review directly checked Dong–Li–Mason's Theorem 3.16 and van Ekeren–Möller–Scheithauer's Proposition 7.4, Theorem 7.6, and type definition. The note is frozen. No canonical result or other frozen proof is changed by this note.
