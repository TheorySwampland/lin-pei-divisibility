# D16 pair complete contraction review

Reviewer: Lacia, `geometry/nodal_gluing/local_structure`. Date: 2026-10-06. Verdict: **PASS**, with no mathematical correction.

This is an independent read of the **complete saved** [contraction and cusp note](nodal-d16-pair-contraction-cusp-2026-10-06.md), including the formal obstruction (25)–(26). It is broader than the preceding [symbolic review](nodal-d16-pair-cusp-algebra-review-2026-10-06.md). The frozen ordinary-residue theorem and cusp transformations were used as established input; their baseline proofs were not rerun. The full D16 coset proof was read to verify the assembly's use of its identities.

## Assembly check

* **Scope and graph.** The extra global hypothesis is the actual \((D_{16}^{+}\perp D_{16}^{+},\mathrm{swap})\) decomposition. It gives \(r=16\), \(n=m+4\), and the actual odd range \(m\ge3\). The original fourth shift is absorbed because it lies in \(Q^*\), as proved in the frozen residue note. Formula (5) retains the exact dual graph: the original momentum sum has zero \(H\)-component, and the factors \(\tau/4\) come from dividing vectors by two. The opposite-cusp sum correctly runs over all of \(J\).
* **Contraction.** The zero-zero term is exactly \(E_4(\tau)^4\Theta_J(\tau)\). For two nonzero labels, both coset theta factors are even and their product is invariant under swapping the labels. Every actual nonzero \(J\)-vector has a free four-orbit, so the weighted contribution is divisible by \(16\), including equal-label classes. The single-label families give precisely (2); the integer four-support family vanishes after pairing. No unproved invariance of an individual coset is used.
* **Critical parity.** The root series has positive odd support and the singular series positive even support. Their integral basis ranges, oscillator factor \(\Delta(4\tau)^{-m}\), and the negative-power constant-term identity yield exactly the two different critical indices in (3). Both occur for every formal \(m\ge1\).
* **Fourier and cusp.** The root transform is integer-valued after division by \(16\); the singular transform is the stated plus-type Gauss sum divided by \(128\). Representative independence, the Poisson factor \(2^{-24m-1}\), and the two distinct normalizations in (13) are correct. The initially rational cusp coefficients become integral through division by integral units and the monic coordinate change. Root antipodal parity gives \(d_{R,m}=c_{R,2m-1}\in2\mathbb Z\); the singular critical coefficient is \(d_{S,m+1}=64c_{S,2m-1}\).
* **Combined form.** The weight, basis range, constant \(143\), identity (23), and exact coefficient (24) agree. Equivalently, \(e_{2m}=c_{R,2m-1}+c_{S,2m-1}+64c_{R,2m-2}\). All needed indices lie in range already at \(m=1\), hence throughout the actual range.

## New obstruction check

For (25), both summands have weight \(12m\), integral coefficients, positive even exponent support, and zero constant. The second summand has leading basis term \(C^{2m+2}B^{4m-2}\), while every other basis term has larger \(B\)-exponent; hence its critical coefficient is exactly one. The coefficient \(2^{12m+13}\) on \(B^{6m}\) transforms to \(128\), and the other summand transforms to \(64z^{m+1}\). Thus (26) is exact.

The expression

\[
T^*=128W^{6m}+64W^{4m-2}\bigl(B'(C'+8B')\bigr)^{m+1}
\]

is integral for every \(m\ge1\), has constant \(128\), and has all positive coefficients divisible by \(64\). Nevertheless its critical \(z\)-coefficient is \(64\), which fails (4). This proves only the stated insufficiency of the listed formal conditions. The note expressly leaves coefficient positivity, actual lattice realization, and further constraints from \(\iota\) unasserted.

The separate four-orbit example also checks: a lift of \((0,a,0)\), \(a\in S\), has weights \(1,128,1,128\), giving \(258\equiv2\pmod{128}\) at an even norm exponent. It obstructs a termwise orbit argument but allows cancellation with other orbits and does not contradict the unresolved critical congruence.

The final scope is accurate: the contraction, root parity, and exact singular-cusp reformulation are proved; the additional factor two in the actual coefficient remains open. No source or canonical file was modified in this review.
