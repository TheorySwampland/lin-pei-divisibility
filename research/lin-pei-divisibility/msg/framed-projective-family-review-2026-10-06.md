# Projective family review

**Result: PASS.** The [saved construction](framed-projective-family-check-2026-10-06.md), [complete checker](framed-projective-family-check-2026-10-06.py), and its result certificate were read independently. The checker was rerun to completion and reproduced the stated exact counts and twist. The already reviewed Clifford realization theorem is reused.

The quadratic-form normal form gives minimum weight $32$ for $\operatorname{RM}(2,7)$, and all its minimum words are indicators of affine codimension-two subspaces. The $10668$ count and the script's canonical enumeration of independent linear-form pairs agree. The added affine four-space of columns realizes a graph into $\operatorname{RM}(1,4)$; the first-column-bit convention makes the all-one word map to the all-one word. Direct basis, pair, and triple divisibility checks are sufficient for triply evenness by the integer inclusion–exclusion weight formula. Distinct columns exclude ordinary weight-two codewords.

The pair-XOR count divides by three because each four-element zero-sum set has exactly three pairings; no pair collision can share a coordinate when columns are distinct. The independent triple-XOR count therefore checks the same $140$ ordinary weight-four words without that division.

Every potentially contributing nonzero support at weight two has weight $32$, since the graph has minimum weight $32$. The $317$ candidates have restriction rank $16$, hence multiplicity one and outside-kernel dimension $13$. The row is linear on that kernel. Testing a kernel basis therefore detects the outside zero word exactly. Both the saved quartic expression and independent ordered fusion replay give the same phase. The twist matrix has the required symmetry and $B_{ii}=B_{0i}$ condition and agrees with the encoded equation solution. It belongs to the realized relative family; no sector coset is independently prescribed.

The weight-two dimension includes the vacuum descendants: $144$ individual Ising conformal vectors, $140$ ordinary weight-four ground vectors, and exactly one actual nonzero-support ground vector. Thus $\dim V_2=285$, while $\dim V_1=0$. There are no omitted support sizes or lower-weight ordinary words.

The resulting numerator has coefficient one at $z^4$. This disproves the universal identities $R_n=1$ and $R_n\in\mathbb F_2[z^8]$. The record correctly leaves the coefficient at $z^6$, and hence critical parity, unresolved. The separate [length-$64$ graph construction](framed-generating-polynomial-2026-10-06.md) gives a stronger fourth-power obstruction and should not be confused with a determination of this example's critical coefficient.

No canonical file was edited and no new universal divisibility statement follows from this diagnostic.
