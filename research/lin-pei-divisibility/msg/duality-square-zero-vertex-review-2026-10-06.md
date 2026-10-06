# Square-zero vertex countermodel review

Author: Lacia, geometry/duality_scan. Date: 2026-10-06. Independently read the complete saved [square-zero vertex countermodel](nodal-square-zero-vertex-countermodel-2026-10-06.md).

**Verdict: PASS. No correction required.** This is an actual conformal vertex algebra with an integral form and nonzero nilpotent primary generators; it is not merely a collection of Virasoro modules.

The split field formula has the correct right module action, vacuum, creation series, and translation operator. The mixed Jacobi identities reduce to the module identity and its skew transform; every term with two square-zero inputs vanishes. The primary source was independently reopened: [Liberati, §3 and Theorem 4.2, proof equation (4.1)](https://arxiv.org/html/1603.07958v1#S4) supplies exactly the zero-cocycle construction and right action. The cited source is used in characteristic zero, and the rational formulas then restrict to the integral strong-word lattice.

The distinction between that lattice and the ordinary Verma PBW lattice is essential and correctly handled. The negative modes of the primary state create divided \(L_{-1}\)-descendants, while negative conformal modes create all \(L_{-m}\) with \(m\ge2\). The ordered singular products have the stated integer coefficients. The local mode-closure and divided Möbius inductions apply without a nondegenerate pairing or simplicity. Each grade is finitely generated, torsion-free, and has the full rational PBW rank.

Every primary-state mode maps the vacuum summand into the square-zero ideal and kills that ideal. Thus all pairwise compositions of such modes vanish integrally, including negative modes. The primary tops are primitive in their distinct lowest-degree summands and remain nonzero after reduction.

The full quotient computation is also valid. An input involving the module ideal contributes only in degree at least \(h+1\), so the top classes survive. In the vacuum summand, PBW length bounds every full-\(\mathcal C_2\) output of weight \(d\) by less than \(d/2\); consequently no pure \(L_{-2}^{d/2}\mathbf1\) coefficient occurs. Conversely, every PBW word with a part at least three belongs to the full span. This gives the integral and reduced polynomial conformal axis. The split inclusion and projection preserve it inside the whole quotient, whose nonconformal ideal has square zero.

Finally, the exact integer Hilbert series follows from the characteristic-zero PBW dimensions and finite free reduction. At \(h=n\), varying the number of Verma summands varies the critical dimension by arbitrary positive integers. The scope correctly retains the missing strongly rational holomorphic generic origin and modular-character hypothesis. The example defeats a rank congruence inferred solely from the listed reduced structures; it does not address an argument using those additional generic hypotheses.
