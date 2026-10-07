# Hypergroup coverage audit

Date: 2026-10-07. The unit entry and fixed problem were read in full. This is a bounded source check, with no change to the research scope.

**Finding:** Gannon–Rayhaun does not supply the missing universal connectivity theorem for arbitrary strongly rational holomorphic VOAs, including the unresolved class with $V_1=0$ and $c\ge48$.

## Source

Checked [arXiv:2606.05279v1](https://arxiv.org/abs/2606.05279v1), submitted June 3, 2026, against its [PDF](https://arxiv.org/pdf/2606.05279v1). Page numbers below are printed page numbers.

* **Claim 2.5, p. 20:** for unitary rational $V$, the correspondence concerns unitary rational conformal subalgebras and fusion categories already contained in $\operatorname{Sym}^{\dagger}(V)$ and containing $\operatorname{Rep}(V)$.
* **Claim 2.27, p. 52:** intermediate-VOA Galois correspondence presupposes a conformal extension $W\subset V$.
* **Claim 4.3, p. 84:** existence of rational $W$ at $c=8n$ with $\operatorname{Rep}(W)\simeq Z(\mathcal C)$ gives a holomorphic extension with $\mathcal C$ symmetry, via a Lagrangian algebra. This is a conditional actual extension, not universal connectivity.
* **Scope:** §2.1, p. 16 assumes unitarity; §2.2 assumes finite-group fixed-point rationality, Conjecture 2.3. §5 leaves an intrinsic rigorous noninvertible-symmetry definition for future work.

## Coverage deduction

None of those statements produces, for an arbitrary prescribed holomorphic $V$, a strongly rational conformal subalgebra also embedded in a lattice VOA, or an actual chain to one. Claim 4.3 constructs an extension from an existing realization; it does not identify that extension with every holomorphic VOA having the same central charge.

The categorical identification is insufficient: holomorphicity already makes every representation category equivalent to $\mathrm{Vec}$. That condition alone records neither the VOA multiplication nor a common subalgebra nor an orbifold chain. The project hypotheses also do not include unitarity.

## Verification

The PDF labels were checked directly, including visual inspection of p. 20. HTML prose crossreferences sometimes disagree with its boxed claim numbers; the identifiers above follow the PDF. The accessible introduction, relevant extension and Galois sections, all extracted claim boxes, and closing discussion were checked. No universal theorem was located in this paper; this is not a literature-wide nonexistence claim.
