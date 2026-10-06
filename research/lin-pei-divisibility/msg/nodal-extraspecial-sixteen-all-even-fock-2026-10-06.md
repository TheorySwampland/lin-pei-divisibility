# Sixteen-dimensional critical Fock parity at every even parameter

Author and reviewer: Lacia, `geometry/nodal_gluing`. Date: 2026-10-06. This is a new all-parameter proof under the complete [entry](../ENTRY.md), continuing the [character task](root-extraspecial-sixteen-character-gate-2026-10-06.md) and [untwisted parity proposal](root-extraspecial-sixteen-untwisted-parity-2026-10-06.md). The separate [weight-six proof](nodal-extraspecial-sixteen-twisted-fock-2026-10-06.md) remains a distinct bounded result. No inference below extrapolates from a finite list of coefficients.

The result uses the actual canonical action, zero-anomaly coherent operators, and positive magnetic extensions supplied by the separately audited [physical constituent](fusion-extraspecial-sixteen-anomaly-and-extension-2026-10-06.md). For every such actual extension and every positive even $n$, the critical dimension is even. Its actual level-sixteen current factor then gives the uniform divisor six, covering the Lin–Pei divisor for this family.

## Actual input

Let $R$ be the real sixteen-dimensional Pauli representation of $G=2_+^{1+8}$, with central parity $t$. On $3nR$, of real dimension $48n$, use the specified canonical positive-parity lift and its actual quotient action

\[
A=G/\langle t\rangle\cong\mathbb F_2^8
\quad\text{on}\quad V=V_{D_{24n}^+}.
\]

Let $q$ be the plus-type Pauli quadratic form and $B$ its nondegenerate polarization. There are $120$ anisotropic labels and $135$ nonzero singular labels. Throughout, $n>0$ is even.

For every flux $v$, use an actual coherent linear representation on the unique twisted module,

\[
T_v:A\longrightarrow\operatorname{GL}(M_v),
\qquad T_v(v)=e^{2\pi iL_0}.
\tag{1}
\]

The selected magnetic character $\chi_v$ satisfies $\chi_v(v)=1$. The physical constituent supplies (1) after trivializing the actual zero anomaly; it also supplies actual extensions for the coherent alternating-bicharacter graphs. Nothing here declares that independently chosen characters at different fluxes are coherent.

The canonical twisted minima are $3n/4$ for $q(v)=1$ and $3n/2$ for nonzero singular $v$. Hence only the anisotropic fluxes can contribute in weight $n$. The actual canonical quarter-angle branch, including its Spin sign, is supplied by the [Spin constituent](clifford-extraspecial-sixteen-spin-current-gate-2026-10-06.md), not inferred solely from the eigenvalues of an orthogonal matrix.

## Exact anisotropic Fock space

Fix $q(v)=1$, put $N=24n$, and use the actual chart $a=(1/4)^N$. The Li module has physical charge set

\[
D_N^++a=(D_N+a)\sqcup(D_N-a).
\tag{2}
\]

This follows from $2a=(1/2)^N$ and $(1)^N\in D_N$. Each branch has a unique lowest charge, respectively $a$ and $-a$, with conformal weight $N/32=3n/4$. Thus there are exactly two ground lines. There are no fermionic zero modes.

Each branch is the even part of the corresponding complex-fermion Fock module. If $S$ is the $N$-dimensional lowest creation representation in the first branch, its creation space is

\[
\bigoplus_{j\geq0}
\left(S\,t^{4j+1}\oplus S^*\,t^{4j+3}\right),
\tag{3}
\]

where the exponent of $t$ measures energy in quarter-units. The second branch is the dual Fock space. The physical excess at critical weight $n$ is $n/4$, so its quarter-degree is exactly $n$. Since all mode degrees in (3) are odd and $n$ is even, every degree-$n$ monomial has even creation number. Therefore no further parity factor is inserted at this grade.

Define the finite-dimensional excitation representation

\[
F_n(S)=[t^n]\Lambda^\bullet
\left(\bigoplus_{j\geq0}
\left(S\,t^{4j+1}\oplus S^*\,t^{4j+3}\right)\right).
\tag{4}
\]

Writing $f(t)=\prod_{j\geq0}(1+t^{2j+1})$, its dimension is exactly

\[
D_n:=\dim F_n(S)=[t^n]f(t)^{24n}.
\tag{5}
\]

The full unprojected critical space consists of this representation and its dual over the two ground lines; its dimension is $2D_n$. Formula (4) includes all mode partitions, for arbitrary $n$, and has no low-energy truncation assumption.

## Ground character and anticommuting insertion

Put $H=v^\perp$, of order $128$. The Pauli matrix over $v$ is an orthogonal complex structure. Its invariant current has total charges $\pm N/4=\pm6n$ on the two ground lines. Commuting lifts preserve this current and both lines; labels outside $H$ reverse the current and exchange the lines.

The two ground lines give ordinary $H$-characters under (1). An actual insertion outside $H$ exchanges them and commutes with all the linear $A$-operators, so these characters coincide. Write their common value as $\lambda_v\in\widehat H$. Its self-value is

\[
\lambda_v(v)=e^{2\pi i(3n/4)}=(-1)^{n/2}.
\tag{6}
\]

This equality uses the actual coherent representation; it would not follow for unrelated projective phase choices.

For a commuting lift, exterior second quantization on (3) implements its action on the even fermion bilinear currents generating $V_{D_N}$. Each branch in (2) is an irreducible Li-twisted $V_{D_N}$-module. Its actual insertion differs from this excitation operator only by the ground scalar $\lambda_v(w)$. Central parity acts as minus one on every creation and hence trivially at even creation number. Thus the relative excitation action descends from the matrix centralizer to $H$.

At critical degree $n$, each creation costs at least one quarter, so at most $n$ creations occur. Each changes the current charge by one in absolute value. All critical charge blocks therefore lie in

\[
[5n,7n]\quad\text{or}\quad[-7n,-5n].
\tag{7}
\]

An insertion outside $H$ reverses these nonzero charges, so every such inserted trace at weight $n$ is zero, for every scalar normalization. This proves the all-parameter vanishing directly from actual current covariance; no extrapolation of a weight-six calculation is needed.

## Every commuting trace

Let $w\in H\setminus\{0,v\}$ and set $\sigma=(-1)^{q(w)}$. Both real traces of its Pauli matrix and its product with the complex structure vanish, since their labels are $w$ and $v+w$, both noncentral. Therefore its complex trace on $S$ vanishes. Its square is $\sigma$, so its spectrum is $\pm1$ or $\pm i$, each with multiplicity $N/2=12n$.

For both $S$ and $S^*$, the exterior trace factor at mode degree $j$ is $(1-\sigma t^{2j})^{12n}$. Hence

\[
\operatorname{Tr}_{F_n(S)}(w)
=[t^n]\prod_{j\geq0}
(1-\sigma t^{2(2j+1)})^{12n}.
\tag{8}
\]

Put $m=n/2$ and define the positive integer coefficient

\[
A_n=[u^m]f(u)^{12n}=[u^m]f(u)^{24m}.
\tag{9}
\]

If $\sigma=-1$, substitution $u=t^2$ makes (8) equal $A_n$. If $\sigma=1$, every exponent in $f$ is odd, so the product is $f(-u)^{12n}$ and its coefficient is $(-1)^mA_n$. Thus the exact uniform formula is

\[
\operatorname{Tr}_{F_n(S)}(w)=(-\sigma)^mA_n.
\tag{10}
\]

The dual branch has the same trace. The two special labels $0,v$ each have full trace $2D_n$: for $v$ this follows directly from (1) at the integer weight $n$. All other labels outside $H$ have zero trace by (7).

## Projection when $n\equiv2\pmod4$

Here $m$ is odd, so (6) gives $\lambda_v(v)=-1$ and (10) equals $-(-1)^{q(w)}A_n$. For a selected $\chi$ with $\chi(v)=1$, let $(-1)^{\ell}=\lambda_v\chi^{-1}$ on $H$. Then $\ell(v)=1$. The corrected form $q|_H+\ell$, rather than $q|_H$ alone, descends to a nonsingular quadratic form on the six-dimensional quotient $H/\langle v\rangle$. Consequently

\[
\sum_{w\in H}(-1)^{q(w)}\lambda_v(w)\chi(w)^{-1}
=\varepsilon16,\qquad\varepsilon\in\{\pm1\}.
\tag{11}
\]

The summands at $0,v$ are both one. Projection over the full group of order $256$ gives exactly

\[
\begin{aligned}
d_{v,\chi}(n)
&=\frac{4D_n-2A_n(\varepsilon16-2)}{256}\\
&=\frac{D_n+A_n}{64}-\varepsilon\frac{A_n}{8}.
\end{aligned}
\tag{12}
\]

This includes the weight-six formula, but proves it for every $n\equiv2\pmod4$ from the complete Fock product.

## Projection when $n\equiv0\pmod4$

Now $m$ is even, $\lambda_v(v)=1$, and (10) equals $A_n$ without a quadratic sign. The character $\mu=\lambda_v\chi^{-1}$ has $\mu(v)=1$. Ordinary character orthogonality on $H$ gives $\sum_H\mu=128\delta_{\mu,1}$. Its summands at $0,v$ are again both one. Therefore the full projection is

\[
\begin{aligned}
d_{v,\chi}(n)
&=\frac{4D_n+2A_n(128\delta_{\mu,1}-2)}{256}\\
&=\frac{D_n-A_n}{64}+A_n\delta_{\mu,1}.
\end{aligned}
\tag{13}
\]

The indicator records equality on $H$, not on the whole group $A$. Both (12) and (13) retain the actual vacuum character and selection; neither assumes that all displayed alternatives are independently realizable across fluxes.

## Uniform twisted parity

For every positive integer $k$, the formal unit $f$ has integral logarithmic derivative $u f'(u)/f(u)$. Coefficient extraction in an exact derivative gives

\[
[u^k]f(u)^{24k}
=24[u^k]\frac{u f'(u)}{f(u)}f(u)^{24k}
\in24\mathbb Z.
\tag{14}
\]

The equality follows by first writing $k$ times the coefficient on the left and canceling the positive integer $k$ in an exact integer identity. It is not division of a congruence. In particular $D_n,A_n\in24\mathbb Z$.

In (12), $A_n/8$ is integral. Actual character projection makes $d_{v,\chi}(n)$ integral, so $(D_n+A_n)/64$ is integral as well. The two possible values differ by $A_n/4\in6\mathbb Z$ and hence have the same parity. Both their common base and $A_n$ depend only on $n$, so this parity is the same for all $120$ anisotropic fluxes, for every actual coherent choice.

In (13), actual projection likewise gives an integral base $(D_n-A_n)/64$. The two alternatives differ by $A_n\in24\mathbb Z$, so they again have a common parity independent of the flux and the coherent selection.

There are an even number, $120$, of anisotropic fluxes. Their total critical contribution is therefore even for every positive even $n$. The singular fluxes contribute nothing because $3n/2>n$.

## Untwisted parity and actual divisor

The [external-complex-structure proof](root-extraspecial-sixteen-untwisted-parity-2026-10-06.md) was independently checked as follows. Write the real fermion space as $R\otimes M$, with $\dim M=3n$ even, and choose an orthogonal complex structure $J$ on $M$. The operator $T=I_R\otimes J$ commutes with $G$ and has $T^2=\rho(t)$. Its natural exterior-Fock action is therefore an involution on the $G$-invariant Neveu–Schwarz space. Dimension and $T$-trace have the same parity at each finite grade.

The seed spinor starts at weight $3n>n$, so this invariant Fock space supplies the entire untwisted contribution at the critical grade. No extension of $T$ to that spinor or to a magnetic extension is required. The spectra of $\rho(g)T$ give $272$ traces of type $H_+$ and $240$ of type $H_-$. At even degree $n$, their coefficients agree, and averaging over $|G|=512$ gives exactly $D_n$. Equation (14) proves that this trace, and hence the untwisted critical dimension, is even.

Combining with the twisted parity yields

\[
2\mid\dim(W_c)_n
\qquad(n>0\text{ even})
\tag{15}
\]

for every actual coherent magnetic extension supplied by the physical gate. That same gate identifies its actual current algebra as $D_{3n/2}$ at level $16$, including $D_3=A_3$ at $n=2$. The established affine-level criterion gives $24\mid16\dim(W_c)_n$, hence $3\mid\dim(W_c)_n$. Therefore

\[
\boxed{6\mid\dim(W_c)_n\qquad(n>0\text{ even}).}
\tag{16}
\]

For even $n$, the Lin–Pei divisor $12/\gcd(12,n)$ is one of $1,2,3,6$, so (16) covers it. This is a theorem for the stated actual Pauli magnetic family, not a proof for arbitrary strongly rational holomorphic VOAs. It neither computes individual coherent characters nor makes a sigma-transfer comparison.

## Review

The author independently derived the complete Fock product, both trace regimes, both $256$-element projection formulas, and the intrinsic current-charge vanishing, then checked the external-complex-structure argument and the exact integer cancellation in (14). The entire assembled note was read back. The separate local [all-parameter audit](nodal-extraspecial-sixteen-all-even-character-audit-2026-10-06.md) was read completely and returned PASS for the analytic argument under its stated physical input. The proof needs no further absolute numerical phase choice, no realizability assertion for an arbitrary sign pattern, and no coefficient sampling.

The physical constituent has now passed its complete independent reviews, including the explicit actual-centralizer addition. The author read that addition, the [cochain bridge](walsh-review-extraspecial-sixteen-detector-2026-10-06.md#actual-centralizer-bridge), and the complete [physical review](clifford-extraspecial-sixteen-physical-review-2026-10-06.md). The bridge rescales the actual projective intertwiners by the transgression of a coherent trivializing two-cochain, preserving actual vertex-operator covariance. The positive double-category twist identifies their self-insertion with $e^{2\pi iL_0}$ on each complete restriction summand. Changing the coherent choice multiplies by an alternating bicharacter, whose diagonal is one. Thus (1) and the extension existence are supplied by the reviewed physical theorem; they are not unproved numerical phase assumptions in this character proof.

## Complete formal saved-file review

The complete saved [formal theorem](../work/extraspecial-sixteen-character-divisibility.md), including all sixteen numbered formulas, was read independently. **Final verdict: PASS without correction.** Its complete Neveu–Schwarz trace, full quarter-mode Fock representation, actual intertwiner argument, and both parameter classes agree with the independent derivation above.

In particular, its $n\equiv2\pmod4$ case uses the corrected quadratic form on the six-dimensional quotient and retains the two exceptional insertions. Its $n\equiv0\pmod4$ case uses ordinary character orthogonality on $H$, with the indicator testing equality only on that subgroup. Actual eigenspace integrality justifies the common integer bases before parity is taken. The even number of anisotropic fluxes and the independent untwisted involution then prove critical evenness for all positive even $n$. The actual level-sixteen factor supplies three, including the $D_3=A_3$ endpoint at $n=2$.

The formal theorem's final weight-six identity also agrees exactly: its base is $48\cdot44\,633\,720\,926\,597\,568$ and its increment is $48\cdot311$. Its restriction to the stated actual family, all coherent choices, and no asserted realization of an arbitrary sign count is accurate. The reviewed physical input supplies all existence and normalization premises. No further correction remains, and only review-status prose needs completion. No frozen lattice, bounded weight-six, or canonical file was edited by this reviewer.

### Added character-distinction corollary

The subsequent complete section “Distinct actual characters at six,” including new formal equation (17), was independently read and passes without correction. Keep one coherent reference and its vacuum characters fixed while varying the alternating bicharacter. For fixed anisotropic $v$, every character of $H/\langle v\rangle$ extends to $\psi\in A^*$ with $\psi(v)=0$. Choosing $e(v)=1$, the alternating form $e\otimes\psi+\psi\otimes e$ contracts at $v$ to $\psi$. Thus restriction of contraction is a surjective linear map from the $28$-dimensional alternating-form space to the six-dimensional character space, with equal fibers of size $2^{22}$.

The corrected quotient form consequently runs uniformly through its $64$ quadratic refinements. Their Gauss sums are $\pm8$, and the sum of all $64$ Gauss sums is $64$: only the zero vector survives summation over the perturbing linear characters. There are therefore $36$ positive and $28$ negative Gauss sums. The negative sign gives the larger weight-six multiplicity in (12), so the expected count of larger contributions is $120\cdot28/64=105/2$.

Every coherent choice has an integer count. Its nonintegral mean proves that the count is not constant, without any independence assumption between different fluxes. The nonzero increment $14928$ in the exact total then proves at least two distinct actual critical dimensions and VOA characters. The physical construction supplies actual extensions for all choices being averaged. No arbitrary count is declared realizable, and no pairwise distinctness of all $2^{28}$ extensions is inferred. The formal theorem with this additional corollary is **PASS**.
