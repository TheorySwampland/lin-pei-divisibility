# Character control in holomorphic completion

## Result

No eligible Lin–Pei counterexample was constructed. This batch gives general obstructions to converting a holomorphic completion at central charge \(8m\), \(3\nmid m\), into a counterexample at a multiple of \(24\).

* Every tensor product of holomorphic VOAs whose total central charge is \(24n\), and which contains a factor with central charge not divisible by \(24\), has character polynomial divisible by \(j\). Thus its critical coefficient is divisible by \(24\), independently of unitarity.
* For the three-cycle on \(H^{\otimes3}\), where \(c(H)=8m\) and \(3\nmid m\), the fixed VOA has **only the original tensor cube** as a holomorphic bosonic conformal extension. Every genuinely twisted sector has nonintegral conformal weight. Thus this natural attempt to remove the tensor factor of \(j\) produces no new endpoint.
* More generally, every holomorphic extension of \((H^{\otimes3})^G\), for every \(G\le S_3\), still has zero augmentation. The full symmetric-group fixed base adds just one possible endpoint, which retains a holomorphic tensor factor of central charge \(8m\).

These are mechanism-level statements for arbitrary strongly rational holomorphic complex seeds. They do not inspect individual divisibility examples. The arguments below are author derivations from standard modularity and cyclic-orbifold results, awaiting independent review.

The complementary [host-character analysis](reverse-host-character-control.md) tracks the recent reverse-realization constructions. It shows that coset reassociation preserves the actual holomorphic host, while a matched mirror extension can change that host at the same central charge. Its precise character change is controlled by an actual branching matrix, not by reverse-category existence alone.

## Character factor at the elliptic point

Let \(H\) be strongly rational and holomorphic of central charge \(8m\), \(m\ge1\). Put

\[
\gamma(\tau)=\frac{E_4(\tau)}{\eta(\tau)^8},
\qquad \gamma^3=j,
\qquad r\in\{0,1,2\},\quad r\equiv m\pmod3.
\]

Then

\[
\boxed{Z_H(\tau)=\gamma(\tau)^r P_H(j(\tau)),
\qquad P_H\in\mathbb Z[j],
\qquad \deg P_H=\frac{m-r}{3}.}
\tag{1}
\]

Here \(P_H\) is monic. This extends the familiar polynomial-in-\(j\) expression to all holomorphic central charges; no positive Hermitian form is used.

For completeness, the one-dimensional modular representation has \(S=1\), since \(Z_H(i)>0\), and \(T=e^{-2\pi i m/3}\). Let \(\rho=e^{2\pi i/3}\). The transformation \(ST:\tau\mapsto-1/(\tau+1)\) fixes \(\rho\), has derivative \(e^{-2\pi i/3}\) there, and acts on the character by \(e^{-2\pi i m/3}\). If the vanishing order of \(Z_H\) at \(\rho\) is \(v\), comparison of the first nonzero Taylor coefficient gives

\[
v\equiv m\pmod3,
\qquad v\ge r.
\tag{2}
\]

The quotient \(Z_H/\gamma^r\) is consequently a modular function holomorphic on the upper half-plane, including the zeros of \(E_4\), with its only possible pole at the cusp. It is a polynomial in \(j\). Moreover,

\[
\gamma=q^{-1/3}(1+248q+\cdots)
\]

has integral coefficients and leading unit. Formal division shows that the quotient has integral Laurent coefficients. Subtracting successive monic powers of \(j=q^{-1}+744+\cdots\) proves \(P_H\in\mathbb Z[j]\), with the degree stated in (1). The VOA modularity input is the same one used in the [effective-central-charge note](extension-effective-charge.md#hypothesis).

Now let \(H_1,\ldots,H_s\) be such VOAs, with \(c(H_a)=8m_a\), and suppose

\[
\sum_a m_a=3n.
\]

Write \(r_a=m_a\bmod3\) in \(\{0,1,2\}\). Multiplying (1) gives the exact identity

\[
Z_{\bigotimes_a H_a}
=j^{b}\prod_a P_{H_a}(j),
\qquad b=\frac{1}{3}\sum_a r_a\in\mathbb Z_{\ge0}.
\tag{3}
\]

If any factor has central charge not divisible by \(24\), then \(b\ge1\). Hence

\[
P_{\bigotimes_a H_a}(0)=0,
\qquad
24\mid\dim\left(\bigotimes_aH_a\right)_n.
\tag{4}
\]

The final implication uses the accepted character congruence \(\dim V_n\equiv P_V(0)\pmod{24}\). Thus an arbitrary nonunitary completion at central charge \(8\) or \(16\) modulo \(24\) cannot become a counterexample by holomorphic tensor correction. The statement is stronger than stabilization by a specified lattice: every holomorphic correction has the same forced elliptic zero.

## Cyclic permutation cannot give the first repair

An apparent repair is to replace the tensor cube by a new holomorphic extension of its permutation-fixed subalgebra. The anomaly excludes that repair uniformly.

Let \(g\) be the \(k\)-cycle on \(H^{\otimes k}\). The Barron–Dong–Mason permutation construction gives

\[
L_0^{(g)}=\frac1k L_0^H+rac{c(H)(k^2-1)}{24k},
\qquad
\rho_g=\frac{m(k^2-1)}{3k}.
\tag{5}
\]

See [*Twisted sectors for tensor product vertex operator algebras associated to permutation groups*, arXiv:math/9803118](https://arxiv.org/abs/math/9803118), Section 3, especially its conformal-field calculation (3.6). This construction does not require unitarity.

The cyclic type is

\[
t_k=k^2\rho_g
=\frac{mk(k^2-1)}3\pmod k.
\tag{6}
\]

If \(3\nmid m\), reaching total central charge divisible by \(24\) requires \(3\mid k\). In that case

\[
t_k\equiv-\frac{mk}{3}\not\equiv0\pmod k.
\tag{7}
\]

Therefore the usual type-zero cyclic orbifold is unavailable for every such cycle length. This does not rule out all other isotropic extensions when \(k>3\); the exact stronger statement at the minimal length is as follows.

Take \(k=3\) and set \(V=H^{\otimes3}\), \(U=V^{\langle g\rangle}\). All nontrivial twisted modules have positive lowest weight \(c(H)/9\), and all non-vacuum untwisted eigenspaces begin in positive degree. Thus the hypotheses of cyclic-orbifold theory are satisfied. With \(t=8m\bmod3\in\{1,2\}\), van Ekeren–Möller–Scheithauer, [arXiv:1507.08142v3, Theorem 5.13](https://arxiv.org/html/1507.08142v3), gives the nine simple \(U\)-modules \(W^{(i,j)}\) with twists determined by

\[
q(i,j)=\frac{ij}{3}+\frac{i^2t}{9}\pmod1,
\qquad i,j\in\{0,1,2\}.
\tag{8}
\]

For \(i=1,2\), the numerator \(3ij+i^2t\) is nonzero modulo three, so \(q(i,j)\notin\mathbb Z\). No genuinely twisted module can occur in an integrally graded extension. The only twist-trivial modules are

\[
W^{(0,0)},\quad W^{(0,1)},\quad W^{(0,2)}.
\]

They form the order-three untwisted isotropic subgroup. A holomorphic extension must be Lagrangian, so it uses that full subgroup; its simple-current structure is unique up to isomorphism over \(U\). This is precisely the original \(V\). Equivalently, the fusion group is cyclic of order nine with a unique Lagrangian subgroup. The isotropic-extension statement is Theorem 5.16 of the same source; uniqueness is the simple-current extension theorem already used in [minimum-zero realization](minimum-zero-realization.md).

Consequently every holomorphic bosonic extension of this \(U\) has character

\[
Z_H^3=j^rP_H(j)^3,
\]

and retains zero augmentation. This excludes the complete three-cycle fixed-base construction, not merely one preferred choice of projection or discrete torsion.

The complementary note proves the same arithmetic conclusion for **all** holomorphic extensions of the \(S_3\)-fixed base. The anomaly restricts nontrivially to \(C_3\) and trivially to \(C_2\). The classification of holomorphic extensions of a twisted group double by subgroups on which the anomaly is trivial leaves only the trivial subgroup and one conjugacy class of \(C_2\), with no \(H^2(C_2,\mathbb C^\times)\) choice. These two possibilities are realized by

\[
H^{\otimes3}
\quad\text{and}\quad
H\otimes\bigl(H^{\otimes2}\bigr)^{\operatorname{orb}(C_2)}.
\tag{9}
\]

The second factor in the latter endpoint has central charge \(16m\), so (3) again forces a factor of \(j\). The subgroup cases \(1,C_2,C_3,S_3\) exhaust \(G\le S_3\). The primary classification is Evans–Gannon, [arXiv:1804.11145v1, Corollary 2 and Section 3.2](https://arxiv.org/html/1804.11145v1); the [complementary proof](reverse-host-character-control.md) records the exact VOA hypotheses. All groups used here are solvable, so no general finite-group orbifold-rationality conjecture is invoked.

### Adding a compensating holomorphic factor

There is a further natural repair: choose a holomorphic \(K\) so that \(B=H\otimes K\) has central charge \(24a\), then apply a type-zero three-cycle to \(B^{\otimes3}\). This does give an actual new holomorphic extension in general, but it cannot violate the target.

Put \(Z=Z_B\) and \(D_B=\operatorname{CT}Z\). Equation (3) gives \(P_B(0)=0\), hence \(24\mid D_B\). The standard cyclic extension has character

\[
Z_{\mathrm{orb}}(\tau)=\frac13\left(
Z(\tau)^3+2Z(3\tau)
+2\sum_{r=0}^{2}Z\left(\frac{\tau+r}{3}\right)
\right).
\tag{10}
\]

Indeed the first two terms are the untwisted fixed trace, while each of the two twisted sectors contributes its integral-weight projection. No phase correction is needed because \(c(B)/24=a\) is integral. Therefore

\[
\dim(V_{\mathrm{orb}})_{3a}
=\frac{\operatorname{CT}Z^3+8D_B}{3}
\in8\mathbb Z.
\tag{11}
\]

Here \(24\mid\operatorname{CT}Z^3\) because \(P_B(0)^3=0\). The target for the resulting central charge \(72a\) only requires the divisor \(4/\gcd(4,a)\), so (11) proves it. This closes the compensating-factor version of the three-cycle repair as well; it does not claim arithmetic conservation for other algebra replacements.

## A residue can change under a different extension

The preceding obstruction is specific to tensor correction and the stated cyclic mechanism. It must not be upgraded to character conservation under all Lagrangian replacements.

There is an actual eligible pair showing that even \(P(0)\bmod24\) can change at the same central charge and over a common rational base. Let \(L\) be the Niemeier lattice with root system \(A_2^{12}\), and let \(\theta\) be the standard lift of \(-1\). Its lattice VOA has

\[
\dim(V_L)_1=24+12\cdot6=96.
\]

In the \(\mathbb Z_2\)-orbifold, the fixed weight-one space has one vector for each pair of opposite roots and none from the Cartan space. Its dimension is therefore \(36\). The twisted sector begins at \(24/16=3/2\), so its integral part adds no weight-one vector. The resulting strongly rational holomorphic VOA \(K\) has \(K_1\cong A_{1,4}^{12}\); the construction and its hypotheses are recorded in Kawasetsu–Lam–Lin, [arXiv:1611.07655v2, Introduction and Section 2](https://arxiv.org/html/1611.07655v2).

At central charge \(24\), these exact characters are

\[
Z_{V_L}=j-648,
\qquad Z_K=j-708.
\]

Thus two actual holomorphic extensions of \(V_L^+\) give

\[
P_K(0)-P_{V_L}(0)=-60\equiv12\pmod{24}.
\tag{12}
\]

Both satisfy Lin–Pei. This one construction is used only to disprove a proposed general conservation principle: central charge, holomorphic representation category, and a common rational base do not determine the augmentation modulo \(24\). It is not a divisibility survey. It is also not asserted to be an instance of the more specific matched-mirror branching formula in the complementary note.

## What remains constructive

The [accepted holomorphic-completion theorem](../../lin-pei-divisibility-2/work/holomorphic-completion-cft.md) supplies CFT type for the paired algebraic endpoints in its stated scope; no old zero-weight gap is reopened here. The remaining issue is the actual seed, reverse theory or replacement algebra, and its branching character.

The [host-character note](reverse-host-character-control.md) gives the exact character expression for a matched mirror extension. After matching dual labels, if the old host has character \(f^{\mathsf T}g\) and \(b\) is the branching matrix of the new local modules, the new host has character

\[
f^{\mathsf T}b^{\mathsf T}b\,g.
\]

Hence its critical-coefficient change is the finite quantity

\[
\operatorname{CT}\left(f^{\mathsf T}(b^{\mathsf T}b-I)g\right),
\tag{13}
\]

whose reduction modulo \(24\) is also the augmentation change. An actual extension algebra and branching matrix are required; a matrix commuting with modular data alone does not construct the endpoint.

No such minimum-zero nonunitary construction with a violating value of (13) was found. The useful new restriction is that merely correcting a holomorphic completion's central charge by tensoring loses the entire residue, every three-copy permutation-fixed-base completion retains that loss, and the compensating-factor three-cycle construction still satisfies the target. A different actual algebra replacement is necessary to change the relevant arithmetic; the recent reverse-realization closure results do not prescribe its value.
