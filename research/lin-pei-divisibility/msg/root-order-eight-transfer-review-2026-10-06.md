# Root review of the defect-one transfer

The independent root review of the [equivariant replacement](2026-10-06-dyadic-equivariant-discriminant-gate.md) and [critical transfer](2026-10-06-arithmetic-root-transfer.md) is **PASS** for their stated odd-\(P\), odd-parameter, zero-glue, defect-one scope. The author and arithmetic review remain responsible for the final assembled note. The established binary-projector and compression theorems are reused; no old computation was rerun.

## Construction

The Hermitian form has the correct sesquilinearity: shifting the second argument moves the coefficients by multiplication by \(\bar\zeta\), including the sign from \(v^4=-1\). Its constant coefficient pairing on \(O_E\) is unimodular, so the integral bilinear and Hermitian dual lattices coincide. Positivity on the two real summands and class number one make the determinant a totally positive unit of \(\mathbb Z[\sqrt2]\), hence a square of a unit in that ring and an \(E/F\)-norm. Oddness gives full norm ideal. These are precisely the three invariants in the modular Hermitian classification.

For this new consequential use, the root freshly opened [Yu's preprint](https://arxiv.org/pdf/1005.4825), checked the determinant convention on page 4, the ramified dyadic context on page 6, and Theorem 2.14 on page 7. Its hypothesis is modularity of the same scale, and its invariants are rank, norm ideal, and determinant norm class. It applies to the two unimodular lattices here. The local equivariant isometry preserves norms modulo four, so its reduction transports the quadratic discriminant form, not merely its bilinear form. The graph construction and root-reflection conclusion follow.

## Lift

Let \(\chi\) be the ratio character on \(Q\). Its restriction to \(K=\ker(\nu-1)|_Q\) is trivial. Thus the formula

\[
\widetilde\chi((\nu-1)x)=\chi(x)
\]

is well-defined. A finite-order character on a sublattice extends to a finite-order character of the ambient lattice, by Smith normal form and taking finitely many roots of unity. The resulting character of \(Q\) is represented by a rational torus vector in \(Q_{\mathbb Q}\). Choosing the conjugation sign appropriately matches the lifts on \(V_Q\). The torus vector acts on all of \(V_{L_c}\); no extension of a lattice isometry is being assumed at this step.

The same prescribed characteristic vector and the local isometry identically on \(Q_2\) retain the actual eighth-power cancellation. The primitive twisted momentum coset and oscillator multiplicities retain type zero. Every nontrivial isometry power still has a nonzero moving space, which supplies positive twisted lowest weight. Inner-kernel compression therefore applies to the companion. Its use does not depend on the theorem being proved.

All seven ordinary twining traces agree: the fixed lattice of every nonidentity power lies in \(Q\), where the complete actions now agree. The oscillator eigenvalue profiles also agree. Every nonzero pair modulo eight is in a modular orbit meeting one of these ordinary twining pairs. Canonical type-zero covariance therefore gives the stated orbifold difference divided by eight.

## Divisor

The exact binary projector and its conjugate have trace four in total, commute with \(\nu\), and have two-integral weights on the common \(A_4^*\). Only containment of both momentum projections in \(A_4^*\) is needed; primitivity and unimodularity also give the asserted equality. The common \(Q\)-contributions cancel before any orbit count.

Outside \(Q\), a nonzero weighted momentum has nonzero \(\Phi_4\) and \(\Phi_8\) components. Its ordinary orbit has size eight. An equality \(\nu^j x=-x\) would require simultaneously \(j\equiv2\pmod4\) and \(j\equiv4\pmod8\), which is impossible. Its signed orbit therefore has size sixteen, with constant norm and weight. This proves the weighted difference in \(16\mathbb Z_{(2)}((q))\). For the unweighted difference the size-eight ordinary orbit suffices.

The oscillator difference is \(4\mathcal A(q)(Z_L-Z_{L_c})\), hence lies in \(32\mathbb Z((q))\). The complete insertion difference is consequently sixteen-divisible at two. The established weight-two primary trace identity gives its constant term as the seed critical-dimension difference divided by six. The latter is therefore divisible by 32. Both seed dimensions are divisible by 24, so their difference is divisible by \(\operatorname{lcm}(32,24)=96\). Division by eight transfers the companion divisor twelve exactly.

## Promotion

The proof closes the stated odd-\(P\) branch. It does not close the even-\(P\) case, nonzero complement glue, or the universal VOA conjecture. The final note should cite the precise old binary-projector, critical-trace, lattice-divisor, and inner-kernel results and record the final author and reviewer checks. No extra numerical verification is needed for this proof.
