# EE8 extension review

Lacia independently read the complete [single EE8 neighbor derivation](2026-10-06-ee8-neighbor-child.md), including its local and global sigma swap. The construction supplies an actual cyclic-character comparison, but the neighbor retains the primitive-eighth block. The bounded proposed reduction therefore stops without proving the even companion divisor.

## Actual involution

Primitivity and unimodularity give \(\pi_ML=M^*=M/2\), so the inversion \(t\) on the chosen \(M=\sqrt2E_8\) preserves the glued lattice and \((1-t)L=M\). Its standard doubling sign is trivial because \(x^2-2(\pi_Mx)^2\) is even. The fixed-lattice standard phase is trivial, and the twisted module has unshifted \(R^*\) momenta, vacuum weight \(1/2\), and defect one.

The torus normalization of the actual \(g\) on \(V_M\) is legitimate: its restriction differs from the natural lattice permutation by a finite character, and \(1-\nu\) is invertible on \(M_{\mathbb Q}\). Conjugation supported on \(M\) fixes \(V_R\). The invariant EE8 Ising vector consequently supplies a Miyamoto involution commuting with the actual \(g\), and conjugating it back supplies the requested involution for the original lift.

The standard EE8 Ising vector, its inversion restriction, and its Weyl invariance agree with [Lam–Yamada–Yamauchi, Section 4](https://arxiv.org/html/math/0403010#S4). The restriction to \(V_R\) is the Ising vacuum action, so it is pointwise trivial. Thus the use of the local source does not require the full lattice to be rootless.

## Neighbor Cartan

The zero \(R\)-momentum part of the integral twisted weight-one space is exactly eight-dimensional, consisting of one half-oscillator acting on its one-dimensional zero-momentum ground line. The untwisted fixed space at the same momentum is \(H_R\). Hence the centralizer of \(H_R\) in the neighbor's reductive weight-one Lie algebra is precisely \(H_R\oplus U\).

Its bracket is zero: \([U,U]\) is untwisted and has zero momentum, hence belongs to \(H_R\), while invariance of the bilinear form and \([U,H_R]=0\) make it orthogonal to the nondegenerate \(H_R\). The centralizer of a toral subalgebra is reductive; an abelian such centralizer is toral. It has dimension equal to the full central charge, so the lattice characterization applies. This argument correctly retains any additional charged weight-one states.

The two extensions of \(g|_{V_L^\tau}\) to the neighbor exist by rescaling the one-dimensional odd-square intertwining operator. The initial scalar argument also correctly rules out order sixteen. It is superseded by the more exact conjugacy below.

## Sigma swap

The decisive local statements were freshly checked in [Lam–Sakuma–Yamauchi, Section 6.2](https://arxiv.org/html/math/0507371#S6.SS2) and [Shimakura, Theorem 3.19](https://arxiv.org/html/math/0311141). The first computes \(\sigma_e(\varphi_\alpha e)=w^+(\alpha)\). The input has exponential support spanning \(M\), while the output has support on one root line. A lattice lift cannot perform this change. The second identifies the lattice-lift subgroup with the stabilizer of the module class \([V_M^-]\). Therefore \(V_M^-\circ\sigma_e\not\cong V_M^-\).

This is sufficient for the global swap. Let \(A=V_L^\tau\), \(B=V_L^-\), and \(T\) be the integral twisted constituent. The automorphism \(\sigma_e\) of \(A\) fixes \(V_R\) pointwise. An isomorphism \(B\circ\sigma_e\cong B\) would restrict to the zero \(R\)-momentum space killed by all positive \(R\)-Heisenberg modes. Primitivity identifies that space exactly with \(V_M^-\), contradicting the local statement. Among the four irreducible \(A\)-modules, the vacuum is fixed, the half-integral constituent cannot be the image of the integral \(B\), and \(B\) itself has just been excluded. Thus \(B\circ\sigma_e\cong T\).

The order-two simple-current extension is unique after rescaling its odd summand. It supplies an isomorphism \(F:A\oplus T\to A\oplus B\) restricting to \(\sigma_e\) on \(A\). This proof does not assume rationality of an additional global Ising commutant.

## Cyclic consequence

Since \(g(e)=e\), the sigma automorphism commutes with \(g|_A\). Therefore \(F\widetilde gF^{-1}\) is \(g\) or \(g\tau\). The latter has the same even powers as \(g\). On odd powers, replacing \(\nu^j\) by \(-\nu^j\) on the selected \(M\) permutes the complete primitive-eighth eigenvalue set. The fixed lattice \(K\) and its actual phase are unchanged, since \(\tau|_{V_K}=1\). This verifies actual order eight, type zero, positivity, and equality of every seed twine. Canonical covariance gives equality of the two cyclic orbifold characters, and hence equality with the neighbor's cyclic orbifold character.

The map \(F\) fixes \(H_R\) and maps the twisted, zero-momentum weight-one space \(U\) onto the original \(H_M\). Consequently the new Cartan polynomial is necessarily \((X^4+1)^2\), and the scalar satisfies \(\mu^4=1\). The other lift changes \(\mu\) to \(-\mu\) and does not change this result. The valid character comparison reaches the original order-eight situation again.

## Torus strengthening

There is also an independent direct check of the proposed extension to every commuting standard lift of this single inversion. Any lift fixing \(V_R\) pointwise differs from \(\tau_e\) by a torus character supported on \(M\), and can be written as \(\tau_{T_se}=T_s\tau_eT_s^{-1}\). For two such parameters,

\[
\tau_{T_se}=\tau_{T_te}
\quad\Longleftrightarrow\quad
2(s-t)\in L\cap M_{\mathbb Q}=M.
\]

On the other hand, the exponential support of \(e\) generates \(M\), so

\[
T_se=T_te
\quad\Longleftrightarrow\quad
s-t\in M^*=M/2.
\]

These are the same condition. Thus the map from this torus orbit of EE8 Ising vectors to their actual involutions on the glued VOA is injective. After the normalization fixing \(e\), commutation of \(g\) with such an involution forces it to fix the corresponding Ising vector. The sigma-swap proof then applies unchanged. This strengthening is limited to this single inversion with pointwise-trivial action on \(V_R\); it does not claim that all possible multi-summand or shifted constructions are exhausted.

**Independent mathematical and primary-source review: PASS for the complete bounded derivation.** The even fixed-form divisor remains open.

Lacia subsequently read the complete final saved child note, including all 25 equation tags and the complex-torus formulation of the standard-lift strengthening. That readback also passes. No frozen or canonical file was changed.
