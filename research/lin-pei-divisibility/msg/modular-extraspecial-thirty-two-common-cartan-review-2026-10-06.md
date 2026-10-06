# Independent common-Cartan trace audit for the real thirty-two-dimensional family

**PASS, with the principal-logarithm normalization stated explicitly.** Let $n>0$ be even, $k=3n/2$, $N=16k=24n$, and $L=D_N^+$. Let $v,w\in C_2^{10}$ be independent anisotropic labels with $B(v,w)=0$. Use the canonical real Pauli words and their positive Spin lifts from the independently reviewed [actual Spin gate](modular-extraspecial-thirty-two-spin-sign-gate-2026-10-06.md). This note independently derives the simultaneous oriented chart, its raw ground phases, and its exact modular transformation, then reviews the entire [actual reciprocity proof](modular-extraspecial-thirty-two-ground-reciprocity-review-2026-10-06.md), including its categorical normalization.

## Simultaneous oriented chart

Write $J_v,J_w$ for the orthogonal images on $kR$. They commute and satisfy $J_v^2=J_w^2=-I$. The positive quarter result for $v$ gives an oriented chart in which $J_v$ is the standard complex structure on $\mathbb C^N$. In this chart $J_w$ is unitary, with eigenvalues $+i$ and $-i$. The product $J_vJ_w$ is a signed nonidentity Pauli word, since $v,w$ are independent, and hence has real trace zero. If the two complex multiplicities are $r_+,r_-$, then

\[
0=\operatorname{Tr}_{\mathbb R}(J_vJ_w)=2(r_--r_+),
\qquad r_++r_-=N.
\]

Thus both multiplicities equal $N/2$. Diagonalizing $J_w$ inside $U(N)$ preserves the real orientation. The simultaneous principal quarter parameters are consequently

\[
u=(1/4)^N,
\qquad a=((1/4)^{N/2},(-1/4)^{N/2}),
\qquad u\cdot a=0.
\tag{1}
\]

The candidate Spin lift for $a$ has scalar part $(\cos(\pi/4))^N>0$. The canonical lift of $w$ has the same positive scalar by the actual Spin gate. The two lifts of the given orthogonal matrix differ only by scalar $-1$, so the candidate is exactly the canonical lift. The same reasoning applies to $u$. There is no remaining orientation or Spin sign in (1).

## Raw intertwiner and ground scalar

Use the standard shifted lattice realization of the unique $v$-twisted module, with momenta $p\in L+u$. The principal raw operator $R_v(w)$ acts on a momentum state and its Heisenberg descendants by $\exp(2\pi i a\cdot p)$. It implements the stated insertion automorphism; the zero-mode shift relative to the untwisted momentum convention contributes $\exp(2\pi i a\cdot u)=1$. Its trace is

\[
F_{u,a}(\tau)
=\eta(\tau)^{-N}\sum_{p\in L+u}
e^{2\pi i a\cdot p}q^{p^2/2}.
\tag{2}
\]

The two ground momenta are exactly $u$ and $-u$. In the integer lattice coset, every coordinate has unique minimum $+1/4$; in the half-integer coset, every coordinate has unique minimum $-1/4$. Both vectors occur because $N$ is even. They have conformal weight $N/32=3n/4$, and (1) makes both raw eigenvalues equal to one. In particular,

\[
F_{u,a}(\tau)=2q^{-n/4}+\text{terms of higher exponent}.
\tag{3}
\]

Also $2a\in L$: its half-integer parity correction has $N/2=12n$ entries and is even. Therefore $R_v(w)^2=1$ on the whole shifted lattice module, since $2a\cdot u=0$ and $L$ is integral.

If $\phi_v(w)$ is a specified coherent insertion operator, irreducibility makes it a scalar multiple of $R_v(w)$. Thus its restriction to the two-dimensional ground space is a common scalar, intrinsically denoted $\lambda_v(w)$. When the coherent centralizer action is a genuine representation, $\phi_v(w)^2=1$, so $\lambda_v(w)\in\{\pm1\}$. This scalar is defined from the actual ground action, rather than from an arbitrary logarithm.

## Modular and Weyl identity

Poisson summation for the unimodular lattice $L$, together with $\eta(-1/\tau)=(-i\tau)^{1/2}\eta(\tau)$, gives the exact characteristic transformation

\[
F_{u,a}(-1/\tau)=e^{2\pi i u\cdot a}F_{a,-u}(\tau)
=F_{a,-u}(\tau).
\tag{4}
\]

There is no additional covolume, eta multiplier, or characteristic phase in (4).

Let $D$ change the signs of the second half of the $N$ Cartan coordinates, and let $P$ exchange the two halves. Both preserve $L$. For $D$, the necessary spinor-coset parity is precisely that $N/2=12n$ is even. Direct substitution gives $Du=a$, $Da=u$, $Pu=u$, and $Pa=-a$. Lattice reindexing therefore proves

\[
F_{a,u}=F_{Da,Du}=F_{u,a},
\qquad
F_{a,-u}=F_{Da,-Du}=F_{u,-a}=F_{Pu,-Pa}=F_{u,a}.
\tag{5}
\]

Equations (4)--(5) establish the claimed raw $S$ invariance and the equality with the swapped principal trace. The leading coefficient in (3) is nonzero, so the common raw function is not identically zero.

## Normalization boundary

Changing the simultaneous orthonormal chart while retaining the principal quarter logarithms only conjugates the construction. The diagonalization takes place inside $U(N)$, and the resulting Cartan zero modes represent the same principal Lie algebra logarithms of $J_v,J_w$. Hence the raw ground identity and the intrinsic coherent ground scalar do not depend on the selected eigenbasis.

The principal-logarithm condition cannot be dropped. If $d\in D_N$, then $a+d$ exponentiates to the same exact Spin element as $a$, but its raw shifted-lattice operator differs by

\[
e^{2\pi i d\cdot p}=e^{2\pi i d\cdot u}
\qquad(p\in L+u).
\tag{6}
\]

For example $d=e_1+e_2$ gives the scalar $-1$. Thus positive Spin scalar fixes the lift, but by itself does not normalize an arbitrary logarithmic realization of a twisted-module intertwiner. The strict principal chart (1) resolves this issue, and defining $\lambda_v(w)$ as the actual common ground scalar keeps it intrinsic. The raw calculation alone does not assert reciprocity of coherent ground scalars; that inference requires the separately normalized categorical modular transformation.

## Whole-proof reciprocity review

The entire saved [actual reciprocity proof](modular-extraspecial-thirty-two-ground-reciprocity-review-2026-10-06.md), all nine numbered displays, and its boundary statement have now been read independently. Its chart and raw calculation agree with the derivation above, including the logarithm warning and the intrinsic definition of $\lambda_v(w)$. No correction is required.

The primary [van Ekeren–Möller–Scheithauer source, Section 3](https://arxiv.org/html/1507.08142v3#S3), was opened directly. Propositions 3.2–3.3 fix the positive vacuum coefficient and the remaining Zhu coefficients; Theorem 3.4 gives the claimed matrix under strong rationality, self-contragredience, group-like fusion, and positivity of nonvacuum conformal weights. The established [physical constituent](fusion-extraspecial-thirty-two-anomaly-and-extension-2026-10-06.md#actual-extension-and-centralizer-normalization) supplies these hypotheses, its complete positive-weight table, and the actual coherent character decomposition. Thus the theorem applies to actual simple-module traces, with no extra scalar normalization imported from a categorical equivalence.

For the fusion group $A\times\widehat A$ and twist $\chi(v)$, the normalized matrix is $|A|^{-1}\chi(r)^{-1}\psi(v)^{-1}$. Summing it against $\chi(w)$ leaves precisely $r=w$ by finite character orthogonality. Since $A$ has exponent two, the surviving coefficient $\psi(v)^{-1}$ equals $\psi(v)$. This checks the proof's exact identity $Z_{v,w}(-1/\tau)=Z_{w,v}(\tau)$. No linear independence of the specialized characters is needed: the transformation is already supplied on all simple-module traces before the finite sums are taken.

Combining that identity with (4)--(5) and the nonzero leading coefficient (3) proves $\lambda_v(w)=\lambda_w(v)$. The case $v=w$ is tautological. Every coherent trivialization has the same verified input, so the claim applies to all of them. This establishes actual ground reciprocity, without selecting an individual sign or an absolute parity.

This bounded audit makes no integral String, sigma, or new character calculation. The complete combined review has been read back in full and passes.
