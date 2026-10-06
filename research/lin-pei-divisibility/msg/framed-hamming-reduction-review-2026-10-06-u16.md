# Hamming reduction review

Verdict: **conditional PASS, with one bibliographic correction only**. Lacia audited the full saved [Hamming frame reduction](../work/framed-hamming-reduction.md), SHA-256 `6257f0bc67bacd7f1b83d45e426f1b7a29022e6cd2133416ba3035663eb15155`, in response to the [full-file request](framed-hamming-reduction-audit-request-2026-10-06-trace-review.md). The structural theorem and its actual-module proof pass. No mathematical hypothesis, proof step, or conclusion needs repair.

The one correction is in the first Hamming-paper citation: the authors are **Lam–Sakuma–Yamauchi**, not Lam–Yamada–Yamauchi. The title and linked paper are correct. Once that author name is corrected, this is an unconditional full-file PASS.

Addendum on 2026-10-06: the corrected author name and completed-review status have been read back from the frozen canonical note, SHA-256 `0da63c36b97af2335bd5d90c34870a91cd2fda2eecf9905b8da28c048b3ce664`. The mathematical proof is unchanged. The final verdict is **PASS**.

## Source check

The linked [Lam–Sakuma–Yamauchi paper](https://www.ncts.ncku.edu.tw/math/files/paper/2007-01-03.pdf), Proposition 3.5, printed page 604, gives exactly the three local frames and the sigma involutions that permute them. Lemma 3.10, printed page 606, has a no-weight-two assumption in its statement, but its proof explicitly uses the module-level fact that a new Hamming Ising vector has trivial tau action on an ordinary local coset module precisely for an even coset. Applying that local fact separately to the constituents of the actual $V_C$ does not use the broader lemma's extra hypothesis. Thus the saved note correctly avoids applying Proposition 3.11 globally.

[Yamauchi's thesis](https://www.math.twcu.ac.jp/~yamauchi/math/phd/myphd.pdf), Proposition 7.3.13, printed page 104, explicitly gives an automorphism taking each full-support irreducible Hamming module to an ordinary odd coset module. Its proof identifies the action as a permutation of the three frames by their second Miyamoto involutions. The preceding classification identifies the underlying old-frame tensor module and its character parameter modulo $H_8$; Theorem 7.3.15 gives the stated ordinary-coset fusion action. These are complex-module assertions and provide the needed actual-module restatement of [Miyamoto's Theorem 3.16 and Lemma 3.18](https://annals.math.princeton.edu/wp-content/uploads/annals-v159-n2-p02.pdf). No real form of the ambient VOA is being assumed.

## Local algebra check

For an octad $I$, multiplicity exponent zero gives $\dim C_I=4$. Shortening–puncturing duality gives $C_I=(D|_I)^\perp$. Triply even weights imply that every word of $D|_I$ has weight divisible by four, using the displayed weight identity with $\beta$. Polarization then gives self-orthogonality, and dimension four gives self-duality. The unique Type II code at length eight is $H_8$, so (3) identifies an actual supported code algebra inside the given $V_C$.

Every old ordinary code constituent restricts to an even local coset because $\beta\in C^\perp$. The local source criterion therefore applies to each actual summand, including arbitrary outside labels and possible weight-two words elsewhere in $C$. It follows that both alternative local frames are of sigma type on the actual $V_C$. Their total conformal vector is unchanged and their fields commute with the outside frame, so they are actual full-frame replacements in $V$.

## Actual sector check

Fixing one outside tensor constituent of $V^\beta$ leaves one copy of the old full-spin local tensor module, by the multiplicity-one hypothesis. Rationality of the Hamming algebra and the explicit local classification identify its local action with a single irreducible $H(1/16,\chi)$. The primary automorphism theorem makes this actual constituent ordinary with odd local coset for one alternative frame.

The passage from one constituent to all of $V^\beta$ is valid. All fields of $V_C$ have new support zero, so Ising fusion preserves each new support under their action. The new-support-zero part inside the old sector is therefore a nonzero $V_C$-submodule. Irreducibility of that old actual sector makes it the entire sector. This uses the whole actual module and retains every outside coset; no equality of character polynomials is substituted for module identification.

For every new frame vector, its tau involution fixes $V_C$ pointwise. It is consequently $V_C$-linear on $V$. The mutually inequivalent old irreducible sectors occur once, so each is preserved and receives a scalar tau action. Thus each old sector has a definite new support. The unchanged outside frame excludes every old sector except $0$ and $\beta$ from having new support zero: these are the only triply even support words contained in an octad. Both survive with new support zero, proving the exact equality (1).

The actual graded products imply linearity of the old-support-to-new-support map, with kernel $\langle\beta\rangle$. The saved note correctly distinguishes this quotient map from the coordinate inclusion constructed later.

## Coordinate check

The alternative local frame vectors are sigma type on $V_C$, so their sigma involutions are actual automorphisms there. They restrict to the stated Hamming automorphisms and fix all outside frame vectors. Their products therefore give the claimed $\rho\in\operatorname{Aut}(V_C)$ with $\rho(F)=F'$.

Ordering $F'$ by $\rho(e_i)$ preserves the literal code $C$ of the unchanged subalgebra: apply $\rho$ to the old tensor decomposition of $V_C$. This argument needs no extension of $\rho$ to $V$.

The complementary old sector is now an irreducible ordinary $V_C$-module, hence has exactly one code coset $\delta+C$. The exact zero-support equality gives $C'=C+\langle\delta\rangle$. Integrality makes $\delta$ even. Its local odd coset gives $\beta\cdot\delta=1$, which is unaffected by the local coordinate permutation used to order the frame. Holomorphic duality then gives

\[
D'=D\cap\delta^\perp,
\qquad \dim D'=\dim D-1,
\qquad \beta\notin D'.
\]

The fourfold intersection tensor is consequently the literal restriction to this hyperplane. Termination of repeated multiplicity-one octad removal follows from the dimension drop. The stated limit is also correct: this structural theorem alone does not remove larger multiplicity-one supports or supply the remaining critical coefficient calculation.

## Scope

The proof establishes the frame change in the given actual VOA, with its actual extension multiplication and outside cosets. It does not assume that the code-subalgebra automorphism extends globally, that the support code determines all extension data, or that a character-equivalent object can replace the original module. No target file was edited and no commit was made for this audit.
