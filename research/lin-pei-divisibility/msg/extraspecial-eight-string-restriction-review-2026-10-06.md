# Extraspecial String restriction review

Status: **PASS** after complete saved-file readback of the [String-choice restriction note](extraspecial-eight-string-restriction-audit-2026-10-06.md). The requested wording clarification now explicitly uses a hyperbolic basis for $q$, with $q(e_i)=q(f_i)=0$, for the totally singular plane list. No change to the theorem or proof was needed.

## Global extension check

The direct central-lift argument is valid for an arbitrary central $U(1)$ extension. For each Pauli generator, a different tensor factor supplies a commutator projecting to $t$ and fixed under conjugation by that generator. Hence every lift of $t$ is central. Rescaling it to an involution and quotienting by it gives a central extension of $A$ whose pullback is the original extension. This proves inflation is surjective, including any class not initially represented by a bilinear cocycle.

For a form $C$ in the inflation kernel, its values vanish whenever $B(v,w)=0$. The functional argument then forces $C(v,-)$ to be a scalar multiple of $B(v,-)$, with a scalar independent of nonzero $v$. Thus $C$ is either zero or $B$. The displayed cochain $(-1)^\varepsilon$ has coboundary $(-1)^{b\cdot c}$, proving that $B$ does inflate to zero. Therefore the complete group is precisely

\[
H^3(BG;\mathbb Z)\cong\operatorname{Alt}^2(A;\mathbb F_2)/\langle B\rangle\cong(\mathbb Z/2)^{14}.
\]

The explicit bilinear representatives and their alternating ratios are correct. Every global class has trivial factor on $(t,g)$, either by the central-lift proof or by $\pi(t)=0$.

The cited primary result was also checked directly. [Hatui--Vermani--Yadav, Theorem A and Corollary 1.1](https://arxiv.org/pdf/1711.05933) supply the stated central-product inflation theorem and the elementary abelian multiplier of rank $2m^2-m-1$ for extraspecial groups of order $p^{2m+1}$ with $m\ge2$. Splitting the three Pauli factors into two commuting central-product factors satisfies the needed common-derived-subgroup hypothesis. This corroborates the note's self-contained argument.

## Restriction and affine check

For $H=\langle t,g,h\rangle=\pi^{-1}(U)$, the subgroup classification follows from $B|_U=0$ and the linearity of $q|_U$. Every entry of the restriction table is correct. The binary rank-three image consists precisely of forms with $t$ in their radical; the mixed $C_4\times C_2$ image is its full one-dimensional class group. The nontrivial class on a rank-two binary subgroup containing $t$ is unavailable globally.

The parity-row condition and the simultaneous alternating-form equation are jointly necessary and sufficient. Once the parity rows vanish, each relevant rank-two quotient plane has exactly one remaining local bit. Requiring those bits to be evaluations of one global alternating form is the exact extension condition, with the only universal ambiguity being addition of $B$. Joint injectivity follows from the same commuting-pair kernel argument used above.

With a $q$-hyperbolic basis, the twelve off-partner basis pairs and the two additional pairs in the note are all totally singular. The first twelve determine twelve independent coefficients. The final two determine the differences of the three partner coefficients, leaving exactly their common shift, namely $B$. Thus the claimed rank-fourteen subsystem is proved directly.

The finite plane counts also agree with a direct count: there are $63\cdot30/6=315$ symplectically isotropic two-planes. The split quadratic six-space has $35$ nonzero singular vectors, and each lies with $18$ other eligible singular vectors in an ordered singular basis, giving $35\cdot18/6=105$ totally singular planes. The remaining $210$ planes have nonzero restricted square function.

## Boundary

The note correctly separates the relative cohomological freedom from absolute physical normalization. Triviality of all global changes on parity pairs cannot establish that their initial values are correct. Nor does the restriction table make independently selected plane phases globally compatible. The saved affine criterion preserves both distinctions.
