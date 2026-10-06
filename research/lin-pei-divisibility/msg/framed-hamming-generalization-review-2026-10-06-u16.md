# All-octad Hamming reduction review

Verdict: **PASS**. Lacia read the entire updated [canonical Hamming reduction](../work/framed-hamming-reduction.md), SHA-256 `d18877fa92751a605ec46a4c1da26bef5ee19c1e156cd85ddf79f141a6ac0197`, against the [controlled-change request](framed-hamming-generalization-audit-request-2026-10-06-trace-review.md). The removal of the multiplicity-one hypothesis, the exact hyperplane conclusion for every octad, and six-divisibility at central charge $24n$ all pass. No correction is required.

## Completion check

For an arbitrary octad $\beta\in D$, the restriction $D|_I$ is doubly even and contains $\mathbf1_I$. The directly rechecked [Lam–Yamauchi Theorem 5.3](https://arxiv.org/html/math/0605176) applies to a doubly even code of length divisible by eight containing the all-one word. Its conclusion is a doubly even self-dual overcode. At length eight this is $H_8$, so taking orthogonal complements gives exactly

\[
D|_I\subset H=H^\perp\subset(D|_I)^\perp=C_I.
\]

The saved proof correctly uses an actual supported code subalgebra $B=V_H\subset V_C$ and does not assert that $H=C_I$. This is the same local completion already established in [frame rigidity](../work/frame-rigidity.md#removing-every-octad).

Every word of $C$ still has even restriction to $I$, because $\beta\in C^\perp$. Grouping the old actual code constituents into $B$-modules therefore gives only ordinary even local cosets. This remains true when multiple such cosets occur over the same outside label or when $C_I$ properly contains $H$. The previously verified local tau criterion consequently makes every alternative local Hamming frame vector sigma type on the whole actual $V_C$.

## Local summand check

Fix an actual outside tensor constituent $X$ of $V^\beta$. Its multiplicity space for the outside tensor algebra is an ordinary $B$-module: the local conformal vector is the old sum over $I$, and its old local tensor decomposition is a positive finite number of copies of the full-spin tensor module. Rationality of $B$ decomposes this space into irreducible $B$-modules. Each irreducible summand has full old local support and is one of the actual modules $H(1/16,\chi)$.

Choosing one summand therefore gives the actual inclusion in equation (5) without assuming multiplicity one or multiplicity-free restriction. The Hamming theorem changes that summand to an ordinary odd local coset for one alternative frame. Combined with the unchanged outside factor, this gives a nonzero new-support-zero subspace in the original $V^\beta$.

All fields of $V_C$ have new support zero. Their Ising fusion therefore preserves the new-support-zero part of $V^\beta$, making it a nonzero $V_C$-submodule. Irreducibility of the original actual sector forces this part to equal all of $V^\beta$. This step simultaneously retains the other local summands, their multiplicities, and every outside coset. The chosen frame is allowed to depend on the selected actual local character; no global uniformity is assumed in advance.

## Remaining structural check

The unchanged part of the proof remains valid with $B=V_H$.

* Every new tau involution fixes $V_C$ pointwise and is $V_C$-linear. The old sectors are mutually inequivalent irreducible $V_C$-modules, each occurring once, so the new tau acts by a scalar on each sector.
* The outside frame is unchanged. Only old supports $0$ and $\beta$ can become new support zero, since a nonzero triply even word contained in an octad must be that octad. Both have already become zero support. This proves the exact algebra identity, not merely containment.
* The local sigma involutions exist on the actual $V_C$ and permute the three local Hamming frames while fixing the outside frame. A product gives $\rho\in\operatorname{Aut}(V_C)$; no extension to $V$ is used.
* Ordering the new coordinates as $\rho(e_i)$ gives the same literal code $C$ for the unchanged subalgebra. The additional irreducible ordinary sector has one coset $\delta+C$, and integrality makes $\delta$ even.
* The chosen actual local summand has odd local coset, so $\beta\cdot\delta=1$. Holomorphic duality gives $D'=D\cap\delta^\perp$, a proper hyperplane excluding $\beta$.

Thus equations (1)–(7), the distinction between the quotient support map and the coordinate inclusion, the tensor restriction, and termination of repeated octad removal all hold at arbitrary octad multiplicity. The independent [integral-module coordinate argument](framed-hamming-code-inclusion-reply-2026-10-06-a.md) agrees with the sigma-automorphism identification on every outside fiber.

## Arithmetic check

At central charge $24n$, the new frame belongs to the same actual VOA and has the same conformal vector. Its support code $D'$ is properly contained in the old triply even code $D$ of the same length. Therefore the passed [proper-supercode theorem](../work/code-nonmaximal-parity.md) applies to this actual new presentation and proves

\[
6\mid\dim V_n.
\]

Only one frame change is needed. The use of the anchor is in its established direction and does not require the original actual extension to extend to any larger code. Its relative-parity step already supplies the conclusion for every actual extension with the new code.

The result settles the Lin–Pei divisor when $n$ is even. It does not imply four-divisibility, or twelve-divisibility, for odd $n$. The structural theorem remains independent of this central-charge specialization. The final boundary concerning larger multiplicity-one supports and octad-free maximal codes is accurate. No canonical file was edited and no commit was made for this audit.
