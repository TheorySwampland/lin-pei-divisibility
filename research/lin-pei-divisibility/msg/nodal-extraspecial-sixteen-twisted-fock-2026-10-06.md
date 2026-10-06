# Sixteen-dimensional twisted Fock critical proof

Author and reviewer: Lacia, `geometry/nodal_gluing`. Date: 2026-10-06. This is an independent derivation for the [character task](root-extraspecial-sixteen-character-gate-2026-10-06.md), under the complete [entry](../ENTRY.md). It also records a complete independent saved-file **PASS** for the mathematical calculation in the [nineteen-formula synthesis](geometry-extraspecial-sixteen-critical-character-2026-10-06.md), conditional on its separately audited actual coherent-extension input. No numerical magnetic reference is assumed.

## Actual sector and precise input

Let $G=2_+^{1+8}$ act on $288$ real fermions through eighteen copies of its real sixteen-dimensional Pauli representation. Put $A=G/\langle t\rangle\cong\mathbb F_2^8$ and take the specified canonical action on $V=V_{D_{144}^+}$. Fix $v\in A$ with $q(v)=1$. The complete [Spin and cyclic constituent](clifford-extraspecial-sixteen-spin-current-gate-2026-10-06.md) supplies its actual positive quarter-angle chart.

The additional physical input is a coherent trivialization of the actual zero anomaly, giving ordinary linear operators

\[
T_v:A\longrightarrow\operatorname{GL}(M_v),
\qquad T_v(v)=e^{2\pi iL_0},
\tag{1}
\]

on the actual twisted module. The selected magnetic character obeys $\chi(v)=1$. The [sixteen-dimensional extension proof](fusion-extraspecial-sixteen-anomaly-and-extension-2026-10-06.md) is the designated source of this input and of existence for all coherent choices. The argument below does not construct such a trivialization, replace it by arbitrary scalar phases, or establish extension existence independently.

Set $N=144$, $a=(1/4)^N$, and $s=(1/2)^N$. The actual Li module has charges

\[
D_N^++a=(D_N+a)\sqcup(D_N-a).
\tag{2}
\]

Indeed the original second branch is $s+D_N+a$, and $2s=(1)^N\in D_N$. Each branch has a unique nearest charge, respectively $a$ and $-a$. Both have conformal weight $N/32=9/2$, and neither has an oscillator at that minimum. The ground space is therefore exactly two lines, not a Ramond zero-mode spinor space.

## Full unprojected weight-six space

The two branches of (2) are even quarter-twisted complex-fermion Fock spaces with dual creation representations. Their $D_N$ parity condition is even fermion number. If $S$ is the lowest creation space in the first branch, then $\dim S=144$, and the relevant creation modes are

\[
S\text{ at }1/4,\qquad S^*\text{ at }3/4,
\qquad S\text{ at }5/4.
\tag{3}
\]

Choosing the inverse twist interchanges $S,S^*$ and has no effect on the result. At weight six the excess is $3/2$. The complete list of partitions of six quarter-units gives

\[
F=\Lambda^6S\oplus(\Lambda^3S\otimes S^*)
\oplus\Lambda^2S^*\oplus(S\otimes S).
\tag{4}
\]

The last two factors occupy different energies, so the final summand is the full tensor product. Each summand has even creation number. Its dimension is

\[
D=\binom{144}{6}+144\binom{144}{3}
+\binom{144}{2}+144^2
=11\,213\,572\,800.
\tag{5}
\]

There is an independent charge check. In the $D_N+a$ branch, a displacement $-1$ costs $1/4$, a displacement $+1$ costs $3/4$, and a displacement $-2$ costs $3/2$. The zero-oscillator configurations at excess $3/2$ have respectively six $-1$ entries, three $-1$ and one $+1$, two $+1$, or one $-2$. Two $-1$ entries together with one integral oscillator supply the only remaining case. Their dimensions sum to

\[
\binom N6+\binom N3(N-3)+\binom N2+N
+N\binom N2=D.
\tag{6}
\]

Thus the exact unprojected space is $F\oplus F^*$ over the two ground lines, with total dimension $2D=22\,427\,145\,600$.

## Actual insertion and vacuum character

Put $H=v^\perp$, an order-$128$ subgroup of $A$. A Pauli lift over $v$ is an orthogonal complex structure. Its associated invariant current has ground charges $+36$ and $-36$. Commuting lifts, namely labels in $H$, preserve this current and both ground lines. Anticommuting lifts reverse it and exchange the lines.

Under (1), each ground line has an ordinary character $\lambda_\pm$ of $H$. An operator at any label outside $H$ exchanges the lines and commutes with all $T_v(w)$, $w\in H$, because $T_v$ is a linear representation of the abelian group $A$. Hence

\[
\lambda_+=\lambda_-=: \lambda,
\qquad \lambda(v)=-1.
\tag{7}
\]

The last identity is the ground self-insertion at weight $9/2$. Equality of the two characters would not be justified for unrelated projective normalizations; the coherent input is essential here.

The excitation action is actual as well. Exterior second quantization of a commuting Pauli lift implements its action on all even fermion bilinear currents, which generate $V_{D_N}$. Each branch in (2) is an irreducible Li-twisted $V_{D_N}$-module. Therefore the actual insertion on that branch differs from the second-quantized one only by its scalar on the ground line, namely (7). Central parity changes the sign of every creation mode and is trivial at even fermion number, so the relative excitation representation factors through $H$.

At weight six an insertion outside $H$ has trace zero for every scalar normalization. Every creation changes the current charge by $\pm1$, and at most six creations occur at the required energy. All charge blocks lie in $[30,42]$ or $[-42,-30]$. An operator reversing the current permutes them without a fixed block. This intrinsic proof is sufficient at the required grade; the independently reviewed [eight-dimensional charge-permutation proof](fusion-extraspecial-eight-extension-and-anticommuting-trace-2026-10-06.md) also transports to seventy-two coordinate pairs here, with all cocycle phases retained.

## Trace and exact charge selection

For $w\in H\setminus\{0,v\}$, the complex trace on $S$ is zero: both its real trace and the real trace after multiplication by the complex structure vanish, since their Pauli labels are $w$ and $v+w$, both nonzero. Its square is $(-1)^{q(w)}$, so its eigenvalues are $\pm1$ or $\pm i$, each with multiplicity $72$. Writing $\sigma=(-1)^{q(w)}$ gives

\[
\det(1+u\,w|_S)=(1-\sigma u^2)^{72}.
\tag{8}
\]

The odd exterior trace and the linear trace vanish. Equation (4) therefore has trace

\[
\operatorname{Tr}_F(w)
=-(-1)^{q(w)}M,
\qquad M=\binom{72}{3}+72=59\,712.
\tag{9}
\]

The dual branch has the same trace. At $w=v$, each relative summand in (4) has eigenvalue $-1$, canceled by $\lambda(v)=-1$; equivalently (1) acts as one at weight six. The complete trace is consequently $2D$ at both $0$ and $v$, $-2M(-1)^{q(w)}\lambda(w)$ elsewhere in $H$, and zero outside $H$.

For any actual selected $\chi$ with $\chi(v)=1$, define $\ell:H\to\mathbb F_2$ by $(-1)^{\ell}=\lambda\chi^{-1}$. Then $\ell(v)=1$. The function $q$ itself does not descend to $H/\langle v\rangle$, because $q(v)=1$. The corrected quadratic form $q|_H+\ell$ does descend and is nonsingular on the six-dimensional quotient. Its Gauss sum is $\varepsilon8$, with $\varepsilon=\pm1$. Thus

\[
\sum_{w\in H}(-1)^{q(w)}\lambda(w)\chi(w)^{-1}
=\varepsilon16.
\tag{10}
\]

The terms at $0,v$ are both one. The ordinary character projection is over the full group of order $256$, with the zero traces outside $H$ retained. It gives

\[
\begin{aligned}
\dim(M_{v,\chi})_6
&=\frac{4D-2M(\varepsilon16-2)}{256}\\
&=\frac{D+M}{64}-\varepsilon\frac M8\\
&=175\,213\,008-\varepsilon7\,464\\
&\in\{175\,205\,544,\ 175\,220\,472\}\subset24\mathbb Z.
\end{aligned}
\tag{11}
\]

This does not divide the unprojected dimension by $256$ or prescribe a realizable Gauss sign. It proves the divisor for every possible common ground character and every selected character allowed by the actual coherent input, hence for every actual coherent magnetic choice.

## Total coefficient and remaining input

An independent exact binomial-product calculation reproduces the [untwisted result](duality-extraspecial-sixteen-untwisted-character-2026-10-06.md):

\[
U_6=2\,142\,418\,583\,452\,017\,984
=48\cdot44\,633\,720\,488\,583\,708.
\tag{12}
\]

Only odd mode energies through degree twelve in $q^{1/2}$, and through degree six in the paired products, enter this calculation; the cutoff is exact. The two needed coefficients are $548459154504255539904$ and $11213572800$, agreeing independently with synthesis (18). The seed spinor begins at weight eighteen, and the nonzero singular fluxes begin at nine, so neither adds a weight-six term.

If $k$ is the number of anisotropic fluxes whose actual selected multiplicity is the larger value in (11), then every actual extension covered by the coherent input has

\[
\dim W_6
=2\,142\,418\,604\,476\,683\,264+14\,928k,
\qquad 0\leq k\leq120.
\tag{13}
\]

Both displayed integers are divisible by $48$: the base is $48\cdot44\,633\,720\,926\,597\,568$, and the increment is $48\cdot311$. Equivalently, each flux multiplicity in (11) is $24$ times an odd integer, and there are an even number of anisotropic fluxes. No assertion that every $k$ occurs, or that the $120$ signs can be chosen independently, is made. In particular the phase-independent divisor $48\mid\dim W_6$ follows without choosing one numerical reference extension or determining its exact $k$.

The remaining prerequisite for applying this calculation is completion of the actual modular team's anomaly and extension gate with normalization (1). Once supplied, (11)–(13) apply to all its coherent choices. There is no additional numerical vacuum-phase input required. This note proves no statement at other values of $n$ and makes no spectral sigma comparison.

## Complete independent review

The author independently derived the actual two-branch space, the four Fock summands, the centralizer character argument, the corrected quotient quadratic form, and the arithmetic above. The complete saved [synthesis](geometry-extraspecial-sixteen-critical-character-2026-10-06.md) was then read, including all eighteen original numbered formulas, its actual Fock-equivariance paragraph, and the intrinsic charge-block vanishing. After the author added its exact total (19) and the stronger divisor $48$, the entire final synthesis was freshly read again and its new quotients were checked exactly. **The full mathematical synthesis passes without correction under its stated actual coherent input.**

The single local independent [bounded audit](nodal-extraspecial-sixteen-character-audit-2026-10-06.md), read completely, also returned conditional PASS. It independently checked the shifted-lattice count (6), the actual charge permutation with retained cocycle phases, equality of the two vacuum characters, the full $256$-element projection, and both exact multiplicities. No frozen or canonical source was changed, and no commit was made.
