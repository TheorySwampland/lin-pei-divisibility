# Eight-divisibility for odd lattice order

Status: an averaged quadratic current proves divisibility by eight for every actual canonical type-zero orbifold of a positive-definite even unimodular lattice VOA by an automorphism of odd order. The proof uses separate integrality of quadratic eigenvalues and contragredient pairing; it does not require an integral form on the full orbifold. Independent focused, primary-source, and whole-note review passed.

## Theorem

Let \(L\) be positive definite, even and unimodular of rank \(24n\), with \(n\ge1\). Let \(g\in\operatorname{Aut}(V_L)\) have odd order \(N\) and type zero. Its canonical cyclic orbifold \(W\) is an actual strongly rational holomorphic VOA of charge \(24n\), and
\[
\boxed{8\mid\dim W_n.}
\tag{1}
\]
There is no restriction on the prime factors of \(N\), the fixed-space rank, or the fixed-direction shift. This supplies the two-part needed for [every odd dihedral rotation order](finite-group-character-induction.md#composite-rotation-order). It does not prove the unresolved three-part for arbitrary orders divisible by nine.

Use the [lattice automorphism normal form](lattice-normal-form.md) to conjugate
\[
g=\widehat\nu\exp(2\pi i h_0),\qquad h\in(L^\nu)\otimes\mathbb Q.
\tag{2}
\]
The isometry order \(d=|\nu|\) divides \(N\). Since \(d\) is odd, its standard lift has order \(d\), and (2) has commuting factors. Hence
\[
Nh\in L.
\tag{3}
\]
The positivity and actual-extension assertions follow from [the general lattice factor audit](lattice-mixed-order.md#positivity-for-lattice-input) and [EMS, Theorem 5.16](https://arxiv.org/html/1507.08142v3#S5).

Write \(R=\mathbb Z_{(2)}\), and let \(\overline R\subset\mathbb C\) be the ring of elements integral over \(R\). In particular \(\overline R\cap\mathbb Q=R\).

## Averaged quadratic current

Unimodularity gives \(u,v\in L\) with \(B(u,v)=1\): take a lattice basis vector and its vector in the dual basis. Put
\[
u_r=\nu^ru,\qquad v_r=\nu^rv,
\qquad
a=\frac1N\sum_{r=0}^{N-1}u_r(-1)v_r(-1)\mathbf1.
\tag{4}
\]
This state belongs to \((V_L^g)_2\). Define the real self-adjoint endomorphism
\[
Sx=\frac1N\sum_{r=0}^{N-1}
\bigl(u_rB(v_r,x)+v_rB(u_r,x)\bigr).
\tag{5}
\]
Then \(S\nu=\nu S\), \(S(L\otimes R)\subset L\otimes R\), and \(\operatorname{Tr}S=2\). In the quadratic-state convention
\[
a_S=\frac12\sum_t\beta_t(-1)(S\beta_t^*)(-1)\mathbf1,
\]
for dual lattice bases, equation (4) is exactly \(a=a_S\).

The Heisenberg relations give \(L_1a=0\), \(L_2a=\mathbf1\), and \(L_ja=0\) for \(j>2\). Thus
\[
a-\frac{\omega}{12n}
\]
is an ordinary primary vector of weight two. Its scalar one-point function on \(W\) is weakly holomorphic of weight two, so its Fourier constant vanishes. The [quadratic primary-trace argument](lattice-order-nine-quadratic.md#quadratic-state-and-critical-trace) therefore gives
\[
\boxed{\operatorname{Tr}_{W_n}o(a)=\frac{\dim W_n}{12}.}
\tag{6}
\]
We will prove that its left side belongs to \(2\overline R\).

## Untwisted trace

Set \(A=o(a)\), and take all traces in this section on the same finite-dimensional space \(E=(V_L)_n\). Define
\[
t_k=\operatorname{Tr}_E(g^kA),\qquad 0\le k<N.
\]
The ordinary Fock monomials over a lattice basis, tensored with lattice momentum vectors, give an explicit integral module spanning \(E\). The modes of a lattice current act on these monomials with integer coefficients: annihilators are the appropriate mode number times integral pairings and polynomial derivatives. A standard lift acts by integral oscillator matrices and cocycle signs. Equation (3) makes the shift phases \(N\)-th roots of unity. Consequently the matrices of \(g\) and \(A\) preserve this module after extension to \(R[\zeta_N]\), and
\[
t_k\in R[\zeta_N]\subset\overline R.
\tag{7}
\]
No integral or unimodular bilinear form on that module is asserted.

The invariant complex VOA bilinear form restricts nondegenerately to \(E\). It gives \(g^*=g^{-1}\), and \(A^*=A\), because \(a\) has weight two and \(L_1a=0\). Ordinary finite-dimensional matrix adjoints and cyclicity of trace on \(E\) therefore imply
\[
t_k=\operatorname{Tr}_E((g^kA)^*)
=\operatorname{Tr}_E(Ag^{-k})=t_{-k}.
\tag{8}
\]

The trace \(t_0\) belongs to \(2R\). To see this before averaging in (4), the zero mode of \(u_r(-1)v_r(-1)\mathbf1\) is
\[
u_r(0)v_r(0)+\sum_{m>0}
\bigl(u_r(-m)v_r(m)+v_r(-m)u_r(m)\bigr).
\tag{9}
\]
The momentum term has equal integer contributions from \(\lambda\) and \(-\lambda\); its zero-momentum contribution is zero. For each \(m\), the two displayed oscillator composites are adjoints, since \(z(m)^*=-z(-m)\) for a weight-one current. Both composites are endomorphisms of the same space \(E\), and each has integer matrix trace by the monomial construction. Their equal traces therefore sum to an even integer. This is not a cyclic trace argument between different grades: the adjoint is taken after forming each grade-preserving composite. Only finitely many \(m\) act nontrivially on \(E\).

Averaging by odd \(N\) preserves membership in \(2R\). Since \(A\) commutes with \(g\), projection and (8) now give
\[
\boxed{
\operatorname{Tr}_{(V_L^g)_n}A
=\frac1N\left(t_0+2\sum_{k=1}^{(N-1)/2}t_k\right)
\in2\overline R.
}
\tag{10}
\]
The integrality in (7) and the equality in (8) have separate justifications; an integral self-dual form is not needed.

## Twisted eigenvalue integrality

Fix \(i\) modulo \(N\). Write \(\sigma=\nu^i\), \(M=|\sigma|\), \(K_i=L^\sigma\), and let \(P_j\) project onto the \(e^{2\pi i j/M}\)-eigenspace of \(\sigma\):
\[
P_j=\frac1M\sum_{k=0}^{M-1}e^{-2\pi i jk/M}\sigma^k.
\tag{11}
\]
All entries of these projectors lie in \(R[\zeta_M]\), and \(P_j^*=P_{-j}\) for the lattice bilinear form.

Every power \(\widehat\nu^{\,i}\) is standard on \(K_i\). Indeed, its scalar on a fixed lattice vector is a cocycle sign, while \(\widehat\nu^{\,i}\) has odd order, so that sign must be one. The shifted twisted-module construction therefore has momenta
\[
\lambda\in K_i^*-ih.
\tag{12}
\]
Primitivity and unimodularity give \(K_i^*=\pi_iL\), where
\(\pi_i=M^{-1}\sum_{k=0}^{M-1}\sigma^k\). Since \(M\) and \(N\) are odd, (3) implies
\[
\lambda\in L\otimes R.
\tag{13}
\]
The usual lattice twisted construction, including the shift and finite defect factor, is recorded in [Möller–Scheithauer, §2.2](https://www.mathematik.tu-darmstadt.de/media/algebra/homepages/scheithauer/publications/Geometric_classification.pdf). The same momentum convention was audited in [the shifted quadratic calculation](lattice-order-nine-shift-quadratic.md#twisted-energy-and-denominator).

The eigenvalues of \(A\) on the full \(g^i\)-twisted module have the form
\[
\frac12B(\lambda,S\lambda)
+\sum_{\ell>0}\ell\,\mu_\ell
+\Delta_i(S),
\qquad
\Delta_i(S)=\frac14\sum_{j=1}^{M-1}
\frac{j(M-j)}{M^2}\operatorname{Tr}(SP_j).
\tag{14}
\]
Here \(\ell\in M^{-1}\mathbb Z_{>0}\), and \(\mu_\ell\) is a sum, with nonnegative integral multiplicities, of eigenvalues of \(S\) on the corresponding oscillator eigenspace. The finite defect factor carries no extra Heisenberg energy. Formula (14) follows from the standard Heisenberg vacuum anomaly, applied linearly to \(a_S\): diagonalize the real self-adjoint \(S\); its orthogonal eigenspaces are preserved by \(\nu\), and sum their energy tensors with their eigenvalues as coefficients. This is the same calculation justified in [the general quadratic spectrum formula](lattice-order-nine-shift-quadratic.md#twisted-energy-and-denominator), using the vacuum-energy formula underlying [Gemünden–Keller, Theorem 3.8](https://arxiv.org/html/1802.10581v1#S3.SS3).

Each term in (14) is integral over \(R\). First,
\[
\frac12B(\lambda,S\lambda)
=\frac1N\sum_r B(u_r,\lambda)B(v_r,\lambda)\in R
\tag{15}
\]
by (13). Second, all eigenvalues of \(S\) are integral over \(R\), since \(S\) preserves the finite free module \(L\otimes R\). Multiplying by the odd-denominator frequencies preserves this property.

For the vacuum term, commutation of \(P_j\) with \(\nu\) and the definition (5) give
\[
\operatorname{Tr}(SP_j)=B(v,P_ju)+B(v,P_{-j}u).
\]
The coefficients \(j(M-j)\) are invariant under \(j\mapsto M-j\). Thus, after summing, the factor \(1/4\) in (14) becomes
\[
\boxed{
\Delta_i(S)=\frac1{2M^2}\sum_{j=1}^{M-1}
j(M-j)B(v,P_ju)\in\overline R.
}
\tag{16}
\]
The key arithmetic is that \(j(M-j)\) is even when \(M\) is odd. Equation (16) does not replace \(\operatorname{Tr}(SP_j)\) by \(2B(v,P_ju)\) pointwise; it uses the paired sum. For \(M=1\), the sum is empty.

The vacuum normalization can also be checked directly. [Bakalov–Kac, twisted associativity (3.19) and Heisenberg relations (4.21), (4.23)](https://arxiv.org/pdf/math/0402315v3) give, for a paired current of fractional mode \(\theta=j/M\), the contraction
\[
B(x,y)z_2^{-2}(1+t)^{-\theta}
\bigl(t^{-2}+\theta t^{-1}\bigr)
=B(x,y)z_2^{-2}
\left(t^{-2}+\frac{\theta(1-\theta)}2+O(t)\right),
\qquad t=\frac{z_1-z_2}{z_2}.
\]
After subtracting the untwisted double pole, its constant is exactly the \(\theta(1-\theta)/2\) contribution for the mixed quadratic state in (4). Summing the projected currents and averaging reproduces (16).

Therefore every eigenvalue of \(A\) on a finite homogeneous piece of the twisted module belongs to \(\overline R\). Since \(a\) is fixed by \(g\), its zero mode preserves each selected orbifold eigenspace. The trace on that eigenspace is consequently a sum of integral eigenvalues and belongs to \(\overline R\). No division by its projector order, or integral form on the twisted defect representation, is needed.

## Contragredient pairing

Use the canonical type-zero modules \(X_{ij}\) of [EMS, Theorem 5.13](https://arxiv.org/html/1507.08142v3#S5). Their fusion and duality give
\[
W=\bigoplus_{i\bmod N}X_{i0},\qquad
X_{00}=V_L^g,\qquad
(X_{i0})^*\cong X_{-i,0}.
\tag{17}
\]
The selected zero-eigenlabel summands are used here even for nongenerator twists; they need not be the whole integer-weight parts of those twisted modules.

Because \(a\) is quasiprimary of even weight, its zero modes on the two contragredient modules are transposes. Their traces at weight \(n\) are equal. All nonzero labels pair without a fixed label, since \(N\) is odd. By the twisted integrality just proved, their total trace belongs to \(2\overline R\). Equation (10) gives the same conclusion for \(X_{00}\). Hence
\[
\operatorname{Tr}_{W_n}A\in2\overline R.
\]
Together with (6), this means
\[
\frac{\dim W_n}{24}\in\overline R\cap\mathbb Q=\mathbb Z_{(2)},
\]
which proves (1).

## Scope

This proof retains the critical twisted states; it makes no claim that every nontrivial twisted ground weight exceeds \(n\). For example, a rational \(\Phi_{15}\) block has oscillator vacuum weight \(14/45\) in rank eight, which is smaller than its share \(8/24\) of the critical weight. The proof also accommodates nonzero fixed lattices and inner shifts without needing a fixed current in the resulting orbifold.

Combined with the dihedral character identity, (1) gives \(4\mid\dim(V_L^{\operatorname{orb}(D_{2m})})_n\) for every odd \(m\), whenever the coherent full dihedral orbifold exists. The three-part remains a separate issue: the existing cyclic lattice theorem supplies it when \(v_3(m)\le1\), and it is unnecessary when \(3\mid n\). Thus every such dihedral lattice orbifold satisfies Lin–Pei whenever \(v_3(m)\le1\) or \(3\mid n\).
