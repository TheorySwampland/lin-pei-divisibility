# Universal coverage and tensor stabilization gate

Status: bounded audit completed on 2026-10-07, then supplemented by the independently reviewed charge-96 seed. The tensor cancellation statement below is proved from the frozen character reduction. Two fixed actual seeds now supply both prime residues. The checked primary sources provide no universal coverage theorem for the stabilized products. No new broad source scan or independent review layer was opened.

## Exact tensor gate

Let \(V\) be an actual VOA in the fixed problem at charge \(24n\), and let \(S\) be an actual strongly rational holomorphic seed at charge \(24s\) for which Lin–Pei is already proved. Write

\[
Z_V=P(j),\qquad Z_S=Q(j),\qquad a=P(0),\quad b=Q(0),
\qquad D(n)=\frac{12}{\gcd(12,n)}.
\tag{1}
\]

The frozen [constant-term lemma](../work/modular-route.md#constant-term-lemma) gives the critical dimensions modulo 24 by evaluation at \(j=0\). Since the seed satisfies \(12\mid sb\),

\[
\begin{aligned}
\text{Lin–Pei for }V\otimes S
&\iff 12\mid(n+s)ab\\
&\iff 12\mid nab\\
&\iff \frac{D(n)}{\gcd(D(n),b)}\mid a.
\end{aligned}
\tag{2}
\]

Indeed, the first two divisibility conditions differ by the known multiple \(sab\) of 12; the last equivalence cancels the gcd in \(D(n)\mid ab\). Thus, as a divisibility condition on the unknown integer \(a\), tensor stabilization retains the entire Lin–Pei target exactly when

\[
\gcd(D(n),b)=1.
\tag{3}
\]

This is an arithmetic cancellation criterion. It does not supply a theorem placing \(V\otimes S\) in a proved family. If several seeds \(S_i\) are available and Lin–Pei can independently be proved for every \(V\otimes S_i\), their combined consequence is exactly

\[
\frac{D(n)}{\gcd(D(n),b_1,\ldots,b_k)}\mid a.
\tag{4}
\]

This follows by taking the least common multiple of the divisors in (2), prime by prime. Tensor powers of one seed cannot remove a prime factor already common to \(D(n)\) and its constant \(b\).

For the nontrivial 3-primary target, (3) requires \(3\nmid b\). The seed condition then forces \(3\mid s\). For any nontrivial 2-primary target, retaining its full strength requires \(b\) odd, which forces \(4\mid s\). When \(n\) is odd and \(v_2(b)=1\), (2) retains only parity of \(a\), whereas the target requires \(4\mid a\). The subsequent actual construction below supplies the required odd-constant seed.

## Actual seed that preserves the 3-primary target

The already verified [Gemünden–Keller seed](../work/metacyclic-character-transfer.md#known-charge-72-example) has charge 72 and character

\[
Z_S=q^{-3}+12q^{-1}+200+O(q).
\tag{5}
\]

Consequently \(s=3\) and \(b\equiv200\pmod{24}\). This actual strongly rational holomorphic seed satisfies Lin–Pei. Substituting in (2) gives, for every actual \(V\) in the problem,

\[
\boxed{\text{Lin–Pei for }V\otimes S
\iff 3\mid nP(0).}
\tag{6}
\]

In particular, if \(3\nmid n\), a genuine coverage theorem for \(V\otimes S\) would prove the full 3-primary target for \(V\). This stabilization discards the entire 2-primary target. It is therefore incorrect to claim that every covered seed necessarily masks the prime 3. By contrast, the seed \(V_{E_8}^{\otimes3}\) has character \(j\), hence \(b=0\), and its tensor stabilization makes (2) automatic without constraining \(a\).

The seed in (5) has \(S_1=0\). If \(V_1=0\), then \((V\otimes S)_1=0\) as well, so the frozen [hyperbolic coverage audit](hyperbolic-invariant-source-audit-2026-10-07.md) puts this product in a singleton hyperbolic class. The seed's useful residue does not make hyperbolic coverage applicable. Tensoring a current-free \(V\) with a lattice VOA likewise leaves \(V\) as its Heisenberg commutant, rather than producing the trivial commutant of a lattice VOA.

## Actual seed that preserves the 2-primary target

The independently reviewed [iterated super-permutation construction](../work/iterated-super-permutation-odd-seed.md) supplies an actual strongly rational holomorphic VOA \(W\) with
\[
c(W)=96,\qquad \dim W_4\text{ odd},\qquad 3\mid\dim W_4.
\tag{7}
\]
Thus \(W\) satisfies Lin–Pei at \(s=4\). If \(b_W=P_W(0)\), the constant-term lemma makes \(b_W\) odd and divisible by three as well. Formula (2) gives the exact complementary cancellation
\[
\boxed{\text{Lin–Pei for }V\otimes W
\iff 4\mid nP_V(0).}
\tag{8}
\]
Combining (6) and (8), with \(S\) the fixed charge-72 seed, proves for every actual target VOA \(V\)
\[
\boxed{\text{Lin–Pei for }V
\iff
\bigl(\text{Lin–Pei for }V\otimes S
\ \text{and Lin–Pei for }V\otimes W\bigr).}
\tag{9}
\]
These are two fixed actual seeds, independent of \(V\). Their constants have no common factor with twelve. The residue requirement in (4) is therefore fully supplied. The forward implication in (9) also follows directly from (2); neither direction assumes a coverage theorem. Establishing the two product statements universally remains necessary.

## Source boundary

The latest checked versions remain Möller–Rayhaun I, [arXiv:2408.07117v1](https://arxiv.org/abs/2408.07117), II, [arXiv:2410.18166v2](https://arxiv.org/abs/2410.18166), and Gannon–Rayhaun, [arXiv:2606.05279v1](https://arxiv.org/abs/2606.05279). The earlier [hyperbolic](hyperbolic-coverage-source-2026-10-07.md) and [generalized-symmetry](hypergroup-coverage-source-2026-10-07.md) audits remain applicable.

In [Möller–Rayhaun II](https://arxiv.org/html/2410.18166v2), Theorem 5.17 proves strong-Witt equivalence exactly equivalent to inner-orbifold equivalence; Corollary 5.19 applies this within a hyperbolic genus. General same-charge holomorphic connectivity remains Conjecture 5.11. Proposition 6.1 obtains arbitrary positive strongly rational VOAs from lattice seeds by orbifolds and a commutant only assuming weak reconstruction and the Witt-trivial part of Conjecture 5.6. For the already holomorphic target, weak reconstruction is unnecessary, but the connectivity conjecture remains. None of these statements supplies prime avoidance along a covering chain.

Even a proof of unrestricted orbifold connectivity would still require arithmetic control of its particular intermediate extensions. The proved [pointed transfer](../work/pointed-extension-prime-transfer.md) and [finite-group fixed-base transfer](literature-nonpointed-transfer-gate-2026-10-07.md) require actual common bases and retain the relevant component only when the corresponding overlap index or subgroup order avoids that prime. They do not make an arbitrary common-base chain suitable.

The remaining stabilization bridge is therefore concrete: prove coverage of the two fixed products in (9), or supply other actual covered products satisfying (3) or (4). The seeds (5) and (7) supply both necessary residues; no checked theorem supplies their universal coverage. This audit neither assumes such coverage nor closes the universal conjecture.

## Check

The author checked (1)–(6) directly against the frozen constant-term lemma and actual seed record. Source inspection distinguished theorem, conjecture, and conditional proposition. Only this bounded note was added; canonical result and status files were left untouched.

Root independently read the complete saved note and checked all six equations, including the cancellation in (2), the primewise least-common-multiple identity in (4), and the Gemünden–Keller specialization (6). Root's verdict was PASS. No additional source audit or seed search was requested; integration and commit remain with root.

After the charge-96 construction passed its sole independent whole-proof review, root added (7)–(9) by direct substitution in the already reviewed criterion (2). The seed proof and primary-source checks are reused; no new construction or universal coverage is inferred.
