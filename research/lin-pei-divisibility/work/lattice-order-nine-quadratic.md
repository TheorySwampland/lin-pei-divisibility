# Order-nine quadratic trace

The full [entry](../ENTRY.md) and [fixed problem](../input/problem.md) govern this continuation. The Markdown style skill is applied. This note combines the integral local projector with a general quadratic Heisenberg state. It completes the Lin–Pei consequence for fixed-point-free type-zero order-nine lattice actions, including the mixed cyclotomic range left open by the earlier projection and residue arguments. It does not treat arbitrary order-nine actions with a nonzero fixed space.

## Result

Let $L$ be a positive-definite even unimodular lattice of rank $24n$, and let $\nu$ be a fixed-point-free isometry of exact order nine. Assume its standard lift $g=\widehat\nu$ has type zero, and put

\[
\chi_\nu=\Phi_3^s\Phi_9^t,\qquad
s+3t=12n,\qquad t>0.
\]

Let $W=V_L^{\operatorname{orb}(g)}$ be the canonical orbifold. Then

\[
\boxed{\frac{24}{\gcd(24,2n)}\mid\dim W_n.}
\tag{1}
\]

More strongly, if $s>0$, then

\[
\boxed{24\mid\dim W_n.}
\tag{2}
\]

If $s=0$, type zero forces $3\mid n$; the known divisor eight is sufficient for (1). An extra factor of three in $\dim W_n$ is not claimed in that pure-$\Phi_9$ case.

In the finite-order normal form $g=\widehat\nu e^{2\pi i h_0}$ with $h$ fixed by $\nu$, the hypothesis $L^\nu=0$ forces $h=0$. The result therefore includes that case and all its conjugates. The normal form itself is valid for rooted lattices as well as rootless ones by [Höhn–Möller, Theorem 2.13](https://arxiv.org/html/2010.00849v3), with its scope recorded in [lattice-normal-form.md](lattice-normal-form.md).

## Actual sector and established range

We may choose the lift in the sign-valued group $O(\widehat L)$. Such lifts exist by [Gemünden–Keller, Definitions 3.1–3.2](https://arxiv.org/html/1802.10581v1). Any other lift of this fixed-point-free isometry differs by a torus character, removable by torus conjugation since $1-\nu$ is invertible. Conjugation preserves the orbifold and its character. This choice will make the untwisted integral module below stable without an extra rationality assumption on the originally specified lift.

Every power of an odd-order standard lift is standard on its own fixed lattice; see [Gemünden–Keller, Theorem 3.3, equation (11), and Corollary 3.4](https://arxiv.org/html/1802.10581v1). Their oscillator formula gives

\[
\rho_{g^a}=\frac{3s+7t}{27}>n\quad((a,9)=1),
\qquad
\rho_{g^3}=\rho_{g^6}=\frac t3.
\tag{3}
\]

All momenta are unshifted here. The primitive inequality follows from $s+3t=12n$, since

\[
\frac{3s+7t}{27}-n=\frac{3s+t}{108}>0.
\]

Type zero implies

\[
9\rho_g=s+\frac{7t}{3}\in\mathbb Z,
\qquad 3\mid t.
\tag{4}
\]

Every nonidentity twisted module is positive. [EMS, Theorems 5.13 and 5.16](https://arxiv.org/html/1507.08142v3) supply the actual strongly rational holomorphic extension

\[
W=\bigoplus_{i\bmod9}X_{i0},\qquad
q(X_{ij})=ij/9\pmod1.
\tag{5}
\]

The [discriminant-gluing theorem](order-nine-discriminant-gluing.md#result) already proves (2) when $t<3n$. It constructs the invariant rank-four Gram-unit subspace needed by the earlier projection theorem. We therefore need only treat

\[
s>0,\qquad t\ge3n.
\tag{6}
\]

If $t>3n$, (3) makes every nonidentity critical sector zero. If $t=3n$, the only possible nonidentity critical states belong to $X_{30}$ and $X_{60}$, at their twisted ground weight. The proof below retains those selected ground spaces.

Every actual order-nine lattice orbifold already has $8\mid\dim W_n$: its specific canonical order-three intermediate has lattice input and the shifted prime-order theorem gives divisor eight there; the residual order-three congruence preserves this divisor. The complete tower and phase argument is recalled in [the projection note](lattice-order-nine-projection.md#primitive-inserted-trace). Thus it remains to prove the factor three under (6).

## Local projector and rational replacement

Put $V=L\otimes\mathbb Q$, with rational orthogonal cyclotomic decomposition

\[
V=V_3\oplus V_9.
\]

The [integral local-projector lemma](order-nine-local-projector.md) supplies an idempotent

\[
P\in\operatorname{End}_{\mathbb Z_3}(L\otimes\mathbb Z_3),
\qquad P\nu=\nu P,
\]

with constituent traces

\[
(\operatorname{Tr}_{V_3\otimes\mathbb Q_3}P,
\operatorname{Tr}_{V_9\otimes\mathbb Q_3}P)
=(2,0)\quad\text{or}\quad(2,6).
\tag{7}
\]

Its hypotheses are $\nu^9=1$ and characteristic polynomial $\Phi_3^s\Phi_9^t$ with $s>0$. The proof is an integral module argument: the two cyclotomic DVRs have common quotient $\mathbb F_3[\epsilon]/(\epsilon^2)$; Smith bases and lifting of quotient automorphisms split the module into pure rank-two/rank-six blocks and mixed rank-eight blocks. No orthogonality of $P$ is asserted or needed.

Let $B$ be the lattice form and $P^*$ its $B$-adjoint. Unimodularity makes the three-adic lattice self-dual, so $P^*$ preserves it. Since $\nu$ is an isometry, $P^*$ also commutes with $\nu$. The self-adjoint matrix

\[
S_3=\frac{P+P^*}{2}
\]

is integral over $\mathbb Z_3$, because two is a unit. It has the same exact constituent traces as $P$: the two cyclotomic spaces are orthogonal, and taking the adjoint preserves trace on each one.

Consider the affine space of $B$-self-adjoint, $\nu$-commuting endomorphisms of $V$ with the selected exact pair of traces in (7). All its defining equations are linear over $\mathbb Q$; constituent trace is rational because the cyclotomic projections are rational. This affine space has the point $S_3$ over $\mathbb Q_3$, hence its linear system is consistent over $\mathbb Q$. A rational base point and rational basis of its translation space show that its rational points are dense in its three-adic points.

Choose a rational point $S$ sufficiently close to $S_3$ that it still preserves $L\otimes\mathbb Z_3$. This is an open matrix-integrality condition. Set $R=\mathbb Z_{(3)}$. Rationality then gives

\[
S\in\operatorname{End}_R(L\otimes R),\qquad
S^*=S,\qquad S\nu=\nu S,
\]

\[
(\operatorname{Tr}_{V_3}S,\operatorname{Tr}_{V_9}S)
=(2,0)\quad\text{or}\quad(2,6).
\tag{8}
\]

In particular $\operatorname{Tr}S=2$ or eight is a three-adic unit. The matrix $S$ need not be idempotent. Everything from this point is a rational or complex VOA construction; no embedding of $\mathbb Q_3$ into $\mathbb C$ is used.

## Quadratic state and critical trace

Choose an integral basis $\beta_1,\ldots,\beta_{24n}$ of $L$ and its $B$-dual basis $\beta_1^*,\ldots,\beta_{24n}^*$, which also lies in $L$ by unimodularity. Define the weight-two Heisenberg state

\[
a_S=\frac12\sum_i
\beta_i(-1)(S\beta_i^*)(-1)\mathbf1.
\tag{9}
\]

It is independent of the chosen dual bases. Self-adjointness gives the symmetric quadratic tensor, and commutation with $\nu$ makes $a_S$ fixed by $g$. Thus $a_S\in(V_L^g)_2\subset W_2$.

This is a quadratic state, not an asserted conformal vector. The Heisenberg commutation relations give

\[
L_1a_S=0,\qquad
L_2a_S=\frac{\operatorname{Tr}S}{2}\mathbf1,
\qquad L_ja_S=0\quad(j>2).
\]

Since $c=24n$, the state

\[
u_S=a_S-\frac{\operatorname{Tr}S}{24n}\,\omega
\tag{10}
\]

is ordinary Virasoro-primary of weight two, and hence homogeneous of square-bracket weight two. Its scalar one-point trace on the holomorphic VOA $W$ is a weakly holomorphic modular form of weight two, with trivial multiplier because $c\in24\mathbb Z$. This is Zhu modularity in the conventions of [Gemünden–Keller, Theorem 2.3](https://arxiv.org/html/1802.10581v1), applied to $W$ with the trivial automorphism.

A weight-two modular form holomorphic on the upper half-plane and with poles only at the cusp has zero Fourier constant: its product with $d\tau$ is a meromorphic differential on the compact modular curve, and its only possible residue is at the cusp. The sum of residues is zero. This is also the analytic residue argument used in [Hopkins, §5.4](https://arxiv.org/pdf/math/0212397#page=16).

Taking the coefficient of $q^0$ in the one-point trace of (10), and using $L_0=n$ on $W_n$, gives

\[
\boxed{
\operatorname{Tr}_{W_n}o(a_S)
=\frac{\operatorname{Tr}S}{24}\dim W_n.
}
\tag{11}
\]

No conformal splitting, central charge assigned to $a_S$, or positivity of $S$ is needed for this identity.

## Untwisted invariant trace

For each integer grade $N$, use the ordinary monomial lattice

\[
\mathcal F_{N,R}\subset (V_L)_N
\]

spanned over $R$ by vectors

\[
\prod_{m\ge1}\prod_i\beta_i(-m)^{k_{i,m}}e^\lambda,
\qquad
\sum_{i,m}mk_{i,m}+\frac{B(\lambda,\lambda)}2=N.
\tag{12}
\]

It is finite free: positive definiteness leaves only finitely many momenta and oscillator monomials at grade $N$. An integral VOA form is not required; only this finite-grade lattice of vectors is used.

On the momentum-$\lambda$ Fock space, normal ordering in (9) gives

\[
o(a_S)=\frac12B(\lambda,S\lambda)
+\sum_{m>0}mD_{S,m},
\tag{13}
\]

where $D_{S,m}$ is the derivation on the mode-$m$ symmetric algebra induced by $S$, sending $v(-m)$ to $(Sv)(-m)$. The momentum coefficient lies in $R$ because $S$ preserves $L\otimes R$, and all oscillator matrices lie in $R$ for the same reason. Equation (13) therefore preserves $\mathcal F_{N,R}$.

The standard lift preserves this module: on oscillators it acts by the integral isometry $\nu$, and on $e^\lambda$ by a cocycle sign followed by $\lambda\mapsto\nu\lambda$. Since $a_S$ is fixed, its zero mode commutes with $g$. It consequently preserves

\[
\mathcal I_{N,R}
=\ker(g-1:\mathcal F_{N,R}\longrightarrow\mathcal F_{N,R}).
\]

This is a finite free saturated $R$-submodule, whose scalar extension to $\mathbb C$ is $(V_L^g)_N$. Taking a matrix trace in an $R$-basis yields

\[
\boxed{\operatorname{Tr}_{(V_L^g)_N}o(a_S)\in R.}
\tag{14}
\]

The argument restricts a preserved lattice to the invariant kernel; it never divides an averaged trace by nine.

## Selected cube ground dimension

We recall the exact ground-space divisibility needed at the boundary $t=3n$. It holds more generally at every integer grade by [the reviewed ground-trace argument](lattice-order-nine-leech.md#selected-cube-sector-divisibility), but only the ground case is needed here.

Let $h=g^3$, $F=L^{\nu^3}$, and $\det F=3^{a_3}$. Its ground dimension is

\[
D_h=3^{(3t-a_3)/2}.
\tag{15}
\]

The primitive twining function is

\[
T_{01}(\tau)
=\frac{\eta(\tau)^s\eta(3\tau)^{t-s}}{\eta(9\tau)^t}.
\]

Applying $\gamma=\left(\begin{smallmatrix}1&0\\3&1\end{smallmatrix}\right)$ and the exact type-zero modular covariance gives

\[
T_{31}(\tau)=\varepsilon\,3^{t/2}
\frac{\eta(\tau)^s\eta(3\tau)^{t-s}}
{\eta(\tau+1/3)^t},
\tag{16}
\]

where $\varepsilon$ is a root of unity. In the denominator transformation use $9\gamma\tau=3-1/(\tau+1/3)$; it contributes $3^{-t/2}$ before inversion, and the other weight factors cancel. The leading exponent is $(t-s)/12=t/3-n$, the actual cube ground exponent.

Let $R_0$ be the canonical $g$-trace on this ground space. Equation (16) gives $|R_0|=3^{t/2}$ and valuation $t/2$ at every place over three. Since $g$ has finite order, $|R_0|\le D_h$. The latter is an integral power of three, and (4) has $t\ge3$, so

\[
D_h\ge3^{\lceil t/2\rceil}\ge9.
\tag{17}
\]

At $t=3n$ the ground weight is the integer $n$. The canonical sector rule in (5) permits only second labels $0,3,6$ in $V_L(g^3)_n$, so the eigenvalues of $g$ there are $1,\zeta_3,\zeta_3^2$. Thus $R_0\in\mathbb Z[\zeta_3]$, and $R_0+\overline{R_0}$ is a rational integer of valuation at least $\lceil t/2\rceil\ge2$. The nine-term invariant projection reduces to three terms because its coefficients are periodic under the insertion exponent $b\mapsto b+3$. Hence

\[
\dim(X_{30})_n
=\frac{D_h+R_0+\overline{R_0}}3
\equiv0\pmod3.
\tag{18}
\]

Duality gives the same conclusion for $X_{60}$. This proves divisibility of the selected canonical constituents, not only of the complete cube-twisted module.

## Quadratic trace at the cube boundary

When $t=3n$, the weight-$n$ space of a cube-twisted module has zero fixed momentum and no oscillator excitation: its oscillator lowest weight already equals $n$, and all additional energies are nonnegative and vanish only in that case. The finite defect space carries no additional Heisenberg energy.

For a commuting self-adjoint quadratic insertion, the twisted normal-ordering constant on this ground space is

\[
\frac14\sum_{\alpha=1/3,\,2/3}
\alpha(1-\alpha)\operatorname{Tr}_{\mathfrak h_\alpha}S
=\frac{\operatorname{Tr}_{V_9}S}{18}.
\tag{19}
\]

Here $\mathfrak h_\alpha$ denotes the $e^{2\pi i\alpha}$ eigenspace of $\nu^3$. The same formula holds for $\nu^6$, which interchanges the two eigenvalues. Formula (19) is the usual free-boson vacuum-energy formula underlying [Gemünden–Keller, Theorem 3.8](https://arxiv.org/html/1802.10581v1), applied linearly to (9). To see the extension from the conformal vector explicitly, diagonalize the rational self-adjoint matrix $S$ over $\mathbb R$. Its eigenspaces are orthogonal and preserved by $\nu$, so the quadratic state is the real linear combination of their Heisenberg energy tensors. Summing their standard oscillator constants gives exactly the trace in (19).

By (8), the scalar in (19) is zero or $1/3$. By (18), each selected cube ground dimension is divisible by three. Therefore

\[
\operatorname{Tr}_{(X_{30})_n}o(a_S),\quad
\operatorname{Tr}_{(X_{60})_n}o(a_S)\in\mathbb Z.
\tag{20}
\]

If $t>3n$, these two spaces vanish and the same integrality statement is immediate. Every primitive critical space vanishes by (3). Combining (14) and (20) thus gives

\[
\operatorname{Tr}_{W_n}o(a_S)\in\mathbb Z_{(3)}.
\]

Equation (11) and $\operatorname{Tr}S\in\{2,8\}$ now imply $3\mid\dim W_n$. Combining with the known factor eight proves (2) under (6), and the already proved range $t<3n$ completes (2) whenever $s>0$.

If $s=0$, the rank equation has $t=4n$. Since $3\mid t$, one has $3\mid n$, and the conjectured divisor in (1) divides four. The known divisor eight therefore proves (1) in this last case as well.

## Consequence and scope

The theorem settles the mixed fixed-point-free residual condition identified by [lattice-order-nine-residue.md](lattice-order-nine-residue.md). In particular, for $s>0$ and $t\ge6$, its exact residue equivalence now forces

\[
27\mid P_L(0)
\]

for every actual lattice seed carrying the action in the theorem. This is a consequence of the quadratic trace and the actual orbifold, not a conjectural universal lattice congruence.

The proof uses a local integral endomorphism rather than an orthogonal sublattice. This is why it applies to the previously verified Leech and Coxeter–Todd examples with no invariant rank-four Gram-unit subspace. Symmetrization and rational approximation preserve the needed traces and local integrality; they do not produce a conformal splitting.

No conclusion for a nonzero fixed space, a nonzero rational fixed shift, arbitrary higher three-power order, or the universal strongly rational holomorphic VOA class is inferred here.

## Review

The author independently checked the local Goursat/Smith proof, requested that its order-nine hypothesis be explicit, and verified the affine rational replacement, integral monomial Fock action, invariant-kernel restriction, primary correction, and twisted ground constant. The focused reviewer `/root/literature/normal_form_check/rank120_review` then independently passed the complete saved note and local-projector companion, including the primary-source scope and sign-valued lift clarification. Its reviewer `/root/literature/normal_form_check/rank120_review/heisenberg_trace` separately checked the primary trace identity and weighted twisted anomaly, while `/root/literature/normal_form_check/rank120_review/local_trace_integrality` checked the ordinary Fock lattice, invariant kernel, and cube boundary.

The integration reviewer `/root/literature/integration_framed_check` independently read and passed the complete saved proof, including every approximation, integrality, normalization, and pure-$\Phi_9$ scope point. The supervising `/root/literature` agent independently passed the complete saved note and latest lift clarification, also checking the mixed-seed consequence. The local module lemma has its own independent review record. Final review status: **PASS**. The fixed-point-free order-nine branch is complete within the stated hypotheses; the full research problem is not declared solved.

The research lead independently read the complete saved proof and passed every step. The separate `/root/trace_review` agent, outside the author’s review subtree, then passed both this note and the local-projector proof; its local-algebra reviewer independently passed the decomposition and rational replacement. This review retained the selected-ground projection and the stronger divisor’s restriction to positive $s$.
