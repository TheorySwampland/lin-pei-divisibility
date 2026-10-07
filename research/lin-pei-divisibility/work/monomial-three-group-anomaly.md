# Monomial three-group anomaly

Status: proved; author readback and the sole independent whole-note review passed. The [entry](../ENTRY.md) and [fixed problem](../input/problem.md) govern the argument.

## Result

Let \(H\) be a finite \(3\)-group and \(W\) a monomial complex representation of dimension \(k\). In particular, \(W\) may be \(\operatorname{Ind}_L^H\chi\) for a linear character of a subgroup. Give
\[
V=V_{E_8}^{\otimes k}
\tag{1}
\]
the associated actual monomial action: permute the \(k\) factors, and let each scalar phase act on its factor by the circle rotating all eight complex fermions in \(E_8=D_8^+\). Its full VOA anomaly is
\[
\boxed{\ \alpha(V,H)=4p_1(W_{\mathbb R})=8\lambda(W_{\mathbb R})
\quad\text{in }H^4(BH;\mathbb Z).\ }
\tag{2}
\]
The normalization is \(\lambda=p_1/2\); division by \(2\) is unique on positive-degree cohomology of a finite \(3\)-group. Equivalently, \(W_{\mathbb R}\) has its unique Spin lift, since its degree-one and degree-two mod-two group cohomology vanish. For a nonfaithful action, its anomaly means the pullback from the actual image.

This proves a full cohomology-class identity, including mixed phase and permutation contributions. It asserts no sigma-orientation character comparison.

## Actual three-primary class

Choose a monomial basis from linear-character induction on each orbit. All scalar entries are then roots of unity of \(3\)-power order. Choose \(m=3^a\), \(a\ge1\), containing them, and put
\[
A=(C_m)^k,\qquad \Gamma=A\rtimes S_k.
\tag{3}
\]
The monomial representation factors through \(\Gamma\). This group acts on \(V\) by actual automorphisms. Explicitly, write \(v=(1,\ldots,1)\in E_8\). The phase \(\zeta_m\) fixes the Heisenberg oscillators and sends \(e^\ell\) to \(\zeta_m^{(v,\ell)}e^\ell\). The pairing is integral, so this is a VOA automorphism. Since \((v,E_8)=2\mathbb Z\), the circle has an order-two kernel, which disappears on \(C_m\); hence the displayed \(\Gamma\)-action is faithful.

We do not assume rationality of \(V^\Gamma\). For every \(3\)-subgroup \(Q\le\Gamma\), solvable fixed-point regularity gives the actual twisted-module category and its anomaly \(\alpha_Q\). Use [Carnahan–Miyamoto, Corollary 5.25](https://arxiv.org/html/1603.05645v4#S5.SS5) and [Gannon–Riesen, Theorems 2.2 and 3.1](https://arxiv.org/html/2410.00809v1#S3.SS1). Subgroup restriction restricts the associator cocycle; conjugation by an actual automorphism gives the corresponding tensor equivalence. These are the same actual categorical operations used in the [regular tensor anomaly proof](regular-tensor-anomaly-cancellation.md).

Take \(Q\) to be a Sylow \(3\)-subgroup and \(d=[\Gamma:Q]\). With coefficients \(\mathbb Z_{(3)}\), define
\[
\widetilde\alpha_\Gamma=d^{-1}\operatorname{cor}_Q^\Gamma(\alpha_Q)
\in H^4(B\Gamma;\mathbb Z_{(3)}).
\tag{4}
\]
For \(g\in\Gamma\), the two restrictions to \(Q\cap gQg^{-1}\) agree after conjugation: both are the anomaly of that actual subgroup action. Thus \(\alpha_Q\) is stable. The Mackey formula and \(\operatorname{cor}_R^Q\operatorname{res}_R^Q=[Q:R]\) give
\[
\operatorname{res}_Q^\Gamma\operatorname{cor}_Q^\Gamma(\alpha_Q)
=\sum_{g\in Q\backslash\Gamma/Q}[Q:Q\cap gQg^{-1}]\,\alpha_Q
=d\,\alpha_Q.
\tag{5}
\]
Consequently (4) restricts to \(\alpha_Q\). Restriction to a Sylow subgroup is injective after localization, because transfer composed with restriction is multiplication by \(d\). The class (4) is therefore unique and restricts to the actual anomaly of every \(3\)-subgroup. This construction also applies to the permutation subgroup \(S_k\). No twisted category for a nonsolvable group is introduced.

## Phase normalization

For a single phase factor, set \(h=v/m\). Its actual inner-twisted lattice module is the shifted lattice module with momenta in \(E_8+h\), or \(E_8-h\) according to the twist convention. The norm computation is unchanged. The shifted-lattice description follows from Li's inner twist; see the general unimodular-lattice conformal-weight formula at the end of [Möller–Scheithauer, Section 2.2](https://arxiv.org/html/2112.12291v2#S2.SS2).

Since \((v,v)=8\), \((v,\ell)\in\mathbb Z\), and \((\ell,\ell)/2\in\mathbb Z\), the lowest conformal weight satisfies
\[
\rho\equiv\frac{(h,h)}2=\frac4{m^2}\pmod{\frac1m\mathbb Z},
\qquad m^2\rho\equiv4\pmod m.
\tag{6}
\]
The cyclic type identifies the anomaly with \(4x^2\in H^4(BC_m;\mathbb Z)\), where \(x\) is the first Chern class of the defining character. The convention is the type \(m^2\rho\bmod m\) of [van Ekeren–Möller–Scheithauer, Theorem 5.11, the following definition, and Theorem 5.13](https://arxiv.org/html/1507.08142#S5). Tensor-product additivity for the independent factors therefore gives the full base restriction
\[
\left.\widetilde\alpha_\Gamma\right|_A=4\sum_{i=1}^k x_i^2
=\left.4p_1(W_{\mathrm{univ},\mathbb R})\right|_A,
\tag{7}
\]
where \(W_{\mathrm{univ}}\) is the defining monomial representation of \(\Gamma\). This is tensor additivity on \(A\), not detection by its cyclic subgroups.

## Permutation normalization

For every \(k\ge3\), restriction to \(C_3=\langle(123)\rangle\) is an isomorphism
\[
H^4(BS_k;\mathbb Z_{(3)})\ \xrightarrow{\ \cong\ }\
H^4(BC_3;\mathbb Z_{(3)})\cong C_3.
\tag{8}
\]
This exact all-\(k\) statement is given in [Evans–Gannon, Section 4.8, immediately before Claim 3](https://arxiv.org/html/1804.11145#S4.SS8), from Nakaoka's restriction theorem and transfer. For \(k<3\), the left side vanishes.

The actual permutation-twisted construction of [Barron–Dong–Mason, Theorem 3.9](https://arxiv.org/html/math/9803118v2#S3) gives ground weight \(8/9\) for a \(3\)-cycle on three \(E_8\) factors. Its type is \(9(8/9)=8\equiv2\pmod3\). If \(P\) is the real permutation representation, its restriction to this \(C_3\) is a trivial real summand plus the real plane underlying the defining nontrivial character, together with further trivial summands. Hence \(p_1(P)|_{C_3}=x^2\). Applying (8) to the stable class constructed from actual \(3\)-subgroup anomalies proves
\[
\left.\widetilde\alpha_\Gamma\right|_{S_k}
=8p_1(P)
=\left.4p_1(W_{\mathrm{univ},\mathbb R})\right|_{S_k}
\quad\text{in }H^4(BS_k;\mathbb Z_{(3)}).
\tag{9}
\]
The last equality uses \(W_{\mathrm{univ},\mathbb R}|_{S_k}=P\oplus P\) after localization at \(3\); possible two-primary characteristic-class terms are immaterial. The VOA conclusion uses the actual cyclic twisted module and (8), rather than importing a conformal-net anomaly theorem.

## Mixed-term detection

Consider the integral Lyndon–Hochschild–Serre sequence, localized at \(3\), for \(A\rtimes S_k\). The low-degree fiber groups are
\[
H^1(BA;\mathbb Z)=0,\qquad
H^2(BA;\mathbb Z)\cong M,\qquad
H^3(BA;\mathbb Z)\cong\bigwedge\nolimits^2 M,
\qquad M=(\mathbb Z/m)^k,
\tag{10}
\]
with the natural permutation actions. The last identification is the dual of \(\bigwedge^2A\), identified with the displayed signed permutation module in the chosen coordinate basis.

The only possible mixed terms of total degree four are
\[
E_2^{2,2}=H^2(S_k;M)=0,\qquad
E_2^{1,3}=H^1(S_k;\bigwedge\nolimits^2M)=0.
\tag{11}
\]
For the first equality, \(M\) is induced from the trivial \(\mathbb Z/m\)-module of \(S_{k-1}\), so Shapiro reduces it to \(H^2(S_{k-1};\mathbb Z/m)=0\). Here is a direct proof of that vanishing. In a central extension of a symmetric group by an odd-order abelian group, each adjacent transposition has a unique involutive lift. If \(a,b\) are two such lifts, conjugation by \(a\) inverts \(ab\). The Coxeter relations make \((ab)^2\), for disjoint transpositions, or \((ab)^3\), for adjacent transpositions, central. Each is therefore equal to its inverse and must be trivial. The lifts satisfy the Coxeter presentation and split the extension.

For \(k\ge2\), \(\bigwedge^2M\) is induced from the one-dimensional sign module of \(S_2\times S_{k-2}\), with \(S_2\) interchanging the chosen pair and acting by \(-1\). Since \(2\) is invertible modulo \(m\), this normal \(S_2\) has neither invariants nor positive-degree cohomology on that module. The subgroup's entire cohomology vanishes by its own Lyndon–Hochschild–Serre sequence, and Shapiro proves the second equality of (11). For \(k=1\), the exterior square is zero.

It follows that restriction to \(A\) and the permutation section \(S_k\) jointly detects \(H^4(B\Gamma;\mathbb Z_{(3)})\). Indeed, a class trivial on \(A\) lies in filtration \(F^1\); (10)–(11) identify \(F^1=F^4\), the image of inflation from \(H^4(BS_k;\mathbb Z_{(3)})\). The section makes inflation injective and detects this remaining term.

Equations (7) and (9) now prove
\[
\widetilde\alpha_\Gamma=4p_1(W_{\mathrm{univ},\mathbb R})
\quad\text{in }H^4(B\Gamma;\mathbb Z_{(3)}).
\tag{12}
\]
Pulling back to \(H\) proves (2), since localization loses no positive-degree integral cohomology of a finite \(3\)-group.

## Scope

The stable-transfer construction is essential to the stated proof: it uses actual solvable subgroup orbifolds and supplies the required three-primary class without asserting a nonsolvable orbifold theorem. The mixed-term argument determines the entire class before restriction to \(H\). The [odd GSO anomaly transfer](odd-gso-anomaly-transfer.md) supplies the separate comparison through a common finite-index lattice VOA; no such comparison, anomaly trivialization, or character identity is assumed here.

The author and research lead independently checked the complete saved argument, including all twelve displays, the actual phase action and its order-two circle kernel, the stable-transfer construction, cyclic VOA normalization, symmetric-group detection, and both mixed terms. The primary-source check corrected the cyclic-type theorem numbering; the proof itself required no change.
