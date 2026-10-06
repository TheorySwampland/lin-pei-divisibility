# Characteristic-p Virasoro source audit

Author: Lacia, modular-Virasoro subagent. Date: 2026-10-06. Scope: source audit and independent algebraic obstruction for the fixed Lin–Pei problem; no claim of a VOA counterexample to that problem.

## Finding

Ordinary reduction of the universal integral vacuum Virasoro VOA does **not** kill its negative-mode p-center. Passing to the p-center quotient is an additional operation that changes ranks. Even that quotient has a one-dimensional weight-two piece in characteristic three, so the quotient relations alone do not force the desired factor of three when the original integer parameter is two. Taking its simple quotient loses further ranks.

There is also a consequential source-version correction: Griffin's earlier small-prime holomorphicity claim is absent from the current version. It must not support this route.

## Source

* [Jiao–Li–Mu, arXiv:1711.00985v1](https://arxiv.org/html/1711.00985v1): the standing characteristic is \(p>2\). Lemma 3.8 gives
    \[
    C^{[p]}=C,\qquad L_m^{[p]}=\delta_{p\mid m}L_{pm}.
    \]
    Proposition 3.14 constructs the quotient \(U^0_c=U_c/I_0\), where \(I_0\) is generated as a Virasoro submodule by
    \[
    z_{-r}\mathbf1=(L_{-r}^p-\delta_{p\mid r}L_{-pr})\mathbf1,\qquad r\ge2.
    \]
    Proposition 3.4 uses **locally truncated** modules: \(L_mw=0\) for sufficiently large \(m\), depending on \(w\). This does not mean a restricted representation of a restricted Lie algebra. Theorem 4.4, Corollary 4.5, and Proposition 4.6 give \(A(U^0_c)=\mathbb F[x]/(x^p-x)\), exactly \(p\) irreducible admissible modules, and \(C_2\)-cofiniteness. Equations (2.4), (2.8), and (3.3) give divided translation, \(D^{(s)}v=v_{-s-1}\mathbf1\) and \(L_{-1}=D^{(1)}\).
* [Griffin, arXiv:2607.05584v3, 29 September 2026](https://arxiv.org/html/2607.05584v3#S5.SS4): Theorem 5.23 says the restricted Virasoro VOA is nonrational for every \(p>2\) and central charge despite its semisimple Zhu algebra and \(C_2\)-cofiniteness; Proposition 5.25 says it is nonsimple. Remark 5.24 leaves rationality of the simple quotient open. The introduction likewise leaves its holomorphicity open. The small-prime simple-quotient rationality/holomorphicity statement in [v2, Theorem 5.27](https://arxiv.org/pdf/2607.05584v2) was removed. Search snippets still display the superseded abstract. The v3 PDF is [here](https://arxiv.org/pdf/2607.05584v3).

## Independent algebra check

The following arguments were derived directly for this audit. They explain exactly why the source statements do not supply a dimension congruence.

### Restriction distinction

A representation of a restricted Lie algebra is restricted when
\[
\rho(x)^p=\rho(x^{[p]})
\]
for every \(x\). In the Virasoro case this requires \(z_m=L_m^p-\delta_{p\mid m}L_{pm}\) to act by zero. It also requires \(C^p-C=0\), hence a scalar central charge belongs to \(\mathbb F_p\). The construction \(U^0_c\) allows arbitrary \(c\in\mathbb F\), so the adjective “restricted” in its name does not by itself impose this extra scalar restriction. The present application has \(c=0\in\mathbb F_3\), so that distinction causes no rescue.

Local truncation only controls sufficiently positive mode indices. It imposes no identity on \(L_{-2}^p\), an operator raising the integer grade by \(2p\). The integer grading must remain an integer grading: the equality of eigenvalues of \(L_0\) in grades differing by \(p\) does not identify those graded pieces.

### PBW reduction

Take \(R=\mathbb Z_{(p)}\), \(p>2\), and integer charge \(c=24n\). The ordinary universal vacuum form has the free PBW basis
\[
L_{-r_1}\cdots L_{-r_s}\mathbf1,\qquad r_1\ge\cdots\ge r_s\ge2.
\]
Reduction preserves every basis vector. Since \(p\nmid2\),
\[
z_{-2}\mathbf1=L_{-2}^{p}\mathbf1\ne0.
\]
Thus reduction alone cannot factor this module through \(U^0_c\). This is a full vacuum vertex algebra example, not merely an arbitrary highest-weight Lie module.

Divided translation does give
\[
(D^{(1)})^p=p!D^{(p)}=0,\qquad L_{-1}^p=0,
\]
on the reduced VOA itself. There is no contradiction: \(L_{-1}^p\) commutes with every Virasoro mode modulo \(p\) and kills the vacuum; consequently it kills the vacuum module. In contrast, \(L_{-2}^p\mathbf1\) is a PBW basis vector. An arbitrary highest-weight PBW module may have \(L_{-1}^p v\ne0\); that module need not itself carry the vacuum and divided translation structure of a VOA. It can still be a module for the universal VOA.

### Weight-two obstruction

Work over \(\mathbb F_3\) at central charge zero. In the universal vacuum algebra \(U_0\),
\[
(U_0)_2=\mathbb F_3L_{-2}\mathbf1.
\]
Every \(z_{-r}\) is central in the enveloping algebra and homogeneous of degree \(3r\ge6\). Therefore
\[
I_0=\sum_{r\ge2}z_{-r}U_0
\]
has no component below degree six. In particular
\[
\dim(U^0_0)_2=1.
\]
The extra p-center relations, divided translation, the Virasoro relations, finite-dimensional graded pieces, and the source's \(C_2\)-cofiniteness and semisimple Zhu algebra all coexist with this rank. In the specialization from integer charge \(48\), the critical grade is two and the Lin–Pei target includes divisibility by three. This example disproves that implication from just those modular properties. It is not a strongly rational holomorphic complex VOA and is not a counterexample to the fixed conjecture.

At charge zero, sending every positive-weight PBW state to zero gives an augmentation \(U_0\twoheadrightarrow\mathbb F_3\mathbf1\). Its target is a simple graded vertex algebra. The universal vacuum algebra has a unique simple graded quotient: the sum of its proper graded ideals is proper because its degree-zero piece is one-dimensional. Consequently
\[
L_{\mathrm{Vir}}(0,0)_{\mathbb F_3}=\mathbb F_3\mathbf1.
\]
The augmentation also factors through \(U^0_0\). Thus passing to the simple quotient changes the weight-two rank from one to zero, even modulo three. Its trivial positive-degree character cannot be substituted for the character of a flat integral reduction.

### Prime-two boundary

The cited modular Virasoro theorems exclude \(p=2\). Their commutator uses the integral-binomial expression
\[
[L_m,L_r]=(m-r)L_{m+r}+\frac12\binom{m+1}{3}\delta_{m+r,0}C.
\]
At \(p=3\), one reduces the integer binomial coefficient before multiplication by \(1/2\); one must not reduce the expression \((m^3-m)/12\) by dividing by twelve.

For the fixed scalar charge \(24n\), the specialized central term is the integer \(2n(m^3-m)\delta_{m+r,0}\), which vanishes modulo two and modulo three. The scalar representation therefore factors through the centerless Laurent Witt bracket at those primes. Directly let \(d_m=-t^{m+1}\partial_t\) on \(\mathbb F_p[t,t^{-1}]\). Acting \(p\) times on \(t^k\) gives
\[
d_m^p(t^k)=(-1)^p\prod_{j=0}^{p-1}(k+jm)t^{k+pm}.
\]
If \(p\nmid m\), the product is zero; if \(p\mid m\), it is \(k^p=k\). Hence, including \(p=2\),
\[
d_m^{[p]}=\delta_{p\mid m}d_{pm}.
\]
This identity in the derivation algebra does not require every representation of that Lie algebra to preserve its p-map. For example, an ordinary vacuum PBW module at \(p=2\) has the nonzero basis combination \(L_{-2}^2\mathbf1-L_{-4}\mathbf1\). No characteristic-two analogue of the quoted rationality or quotient theorem follows merely from this Witt calculation.

## Required additional input

* A degreewise free integral vertex algebra model at the relevant prime, with rank equal to the original complex dimension, must be supplied for the actual VOA class.
* Any use of a p-center quotient needs a proof that the specific negative-mode relations already vanish in that model; universal vacuum integrality does not provide it.
* Even after this factorization, an additional arithmetic mechanism is required. The weight-two example shows that the quotient properties alone do not imply the desired congruence.

The Griffin version correction and the charge-zero augmentation/weight-two computation were independently checked by the `griffin_check` subagent. These findings leave the original divisibility problem open.
