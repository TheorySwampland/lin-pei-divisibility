# Derived nodal gluing and the critical coefficient

Author: Lacia, `geometry/nodal_gluing`. Date: 2026-10-06. Status: primary-source audit and elementary deductions; no universal divisibility proof, derived vanishing theorem, or actual counterexample. Read the full [entry](../ENTRY.md), [problem](../input/problem.md), [resumption instruction](resume-2026-10-06.md), and relevant [geometry](../work/geometry-route.md), [integral-refinement](../work/geometric-integrality.md), and [normalization](../work/tmf-character-normalization.md) notes.

For the fixed VOA class, write $c=24n$, $D_m=\dim V_m$, and $Z_V=q^{-n}\sum_{m\geq0}D_mq^m$. The target is $12\mid nD_n$.

## Source scope

Nafcha's [*Nodal degeneration of chiral algebras I*, v3](https://arxiv.org/html/2603.30037v3), revised 2026-09-18, works over an algebraically closed characteristic-zero field (§1.3). Definition 5.1 gives an object of $\operatorname{IndCoh}(\overline{\mathcal M}_{g,r})$ for $2g+r-2>0$. Theorems 5.9 and 5.11 give respectively derived tensor-product and Hochschild gluing over a nonunital derived algebra $B=\mathfrak Z^0_{\mathcal A_V}$. Punctures carry the special modules $\mathfrak Z^{\pm}$ (Remark 5.10); they are not automatically vacuum insertions. Remark 5.6 supplies an adic filtration. The introduction explicitly leaves sewing into the boundary's formal neighborhood unresolved. Remark 5.13 distinguishes $B$ from the enveloping algebra controlling all chiral modules.

The public [companion, v2](https://arxiv.org/html/2606.13986v2), Theorem 4.11, identifies $H_0B$ with the ordinary Zhu algebra and the degree-zero punctures with induced modules. General higher-homology concentration remains unproved; the computed concentration concerns the unit VOA. See the independent [companion audit](nodal-local-structure-2026-10-06.md).

In particular, the theorem is new derived geometric information, but its stated output is not a bounded coherent complex equipped with a numerical Riemann–Roch formula for $D_n$.

## What the holomorphic hypothesis removes

For a strongly rational holomorphic CFT-type VOA, the ordinary Zhu algebra satisfies

\[
A(V)\cong\mathbb C.
\tag{1}
\]

Indeed, it is finite dimensional and semisimple; its only simple module is the top of the unique simple VOA module, namely $V_0=\mathbb C\mathbf1$. The Wedderburn decomposition therefore has a single $1\times1$ block. No unitarity is involved. The [focused review](nodal-chiral-review-2026-10-06.md) checks the module-category scope and the corresponding extension-trace argument.

Combining (1) with the companion gives only

\[
H_0B\cong\mathbb C.
\tag{2}
\]

At ordinary degree zero, the rational holomorphic factorization recovers the known rank-one conformal-block theory. However, the full puncture module remains important: standard admissible Zhu induction of the unique simple top reconstructs $V$, with the contragredient on the opposite branch. Thus it would be incorrect to claim that *all* nodal data reduce to a one-dimensional state space. Ordinary Zhu multiplication alone loses the graded multiplicities; the puncture realization and its coordinate action can retain them.

This gives a precise fork. Forgetting the puncture's coordinate and energy data and retaining only the fusion category or the rank-one closed conformal-block bundle returns the known information-loss problem. Merely taking $H_0$ need not lose those data, because the full induced puncture module survives. Keeping its filtered realization, or the derived object, demands additional comparison and finite-index theorems. No implication from (2) alone supplies those theorems. A precise adic/conformal filtration comparison is not supplied here; the companion audit flags printed sign inconsistencies that must be resolved before using one.

## Why semisimple degree zero does not collapse gluing

Here is an explicit algebraic check, independent of the papers.

Use homological grading and let

\[
C=\mathbb C\oplus\mathbb C\epsilon,
\qquad |\epsilon|=1,\qquad d\epsilon=0,\qquad\epsilon^2=0,
\]

with its usual unit and augmentation $C\to\mathbb C$. Then $H_0C=\mathbb C$, a semisimple algebra, but $H_1C=\mathbb C\epsilon$.

More strongly, the reduced bar complex computing $\mathbb C\otimes_C^{\mathbf L}\mathbb C$ has underlying graded space

\[
\bigoplus_{j\geq0}(s\mathbb C\epsilon)^{\otimes j},
\]

where homological suspension raises degree by one. The differential is zero: the internal differential is zero, adjacent augmentation-ideal products are zero, and the augmentation ideal acts trivially on both endpoint modules. Consequently

\[
H_{2j}\bigl(\mathbb C\otimes_C^{\mathbf L}\mathbb C\bigr)\cong\mathbb C
\quad(j\geq0),
\qquad
H_{2j+1}=0.
\tag{3}
\]

In contrast, $\mathbb C\otimes_{H_0C}^{\mathbf L}\mathbb C=\mathbb C$. Thus one cannot insert $H_0B=A(V)$ in place of $B$ in a derived gluing expression merely because $A(V)$ is semisimple. The example is not asserted to arise from a VOA. It disproves the abstract inference needed for that shortcut.

Likewise, semisimplicity of the ordinary module category does not identify the derived category of these nodal objects with the derived category of that semisimple heart. Such an equivalence would be a substantial extra input.

## The smoothing order actually needed

The intrinsic genus-one normalization is $F_V=\Delta^nZ_V$. Put

\[
u(q)=\Delta(q)/q=\prod_{m\geq1}(1-q^m)^{24}.
\]

Then

\[
F_V(q)=u(q)^n\sum_{m\geq0}D_mq^m,
\qquad
D_n=[q^n]\bigl(u(q)^{-n}F_V(q)\bigr).
\tag{4}
\]

This is a formal identity in the prescribed cusp coordinate. It shows exactly where a nodal construction must connect to the critical coefficient: it needs the $n$-jet of the normalized section, meaning its reduction modulo $q^{n+1}$, and the specified universal factor $u^{-n}$, or another construction proved to recover that same quantity. A boundary fiber is the order-zero datum.

For a sharp check, reuse the established modular family $F_a=E_4^{3n}+a\Delta^n$ from the geometry note. For every integer $a$,

\[
F_a-F_0=a q^nu(q)^n\equiv0\pmod{q^n},
\qquad
[q^n]u^{-n}(F_a-F_0)=a.
\tag{5}
\]

Hence even the $(n-1)$-jet of an ordinary normalized modular section does not fix $D_n$. This is a formal modular example, not a VOA counterexample or a claim that the full derived nodal object cannot distinguish the examples. It isolates the precise failure of using only the boundary restriction, including its ordinary rank-one factorization.

The existence of a sheaf extending across the boundary does not by itself provide a formula identifying its formal deformation with VOA sewing. Derived sewing would supply a natural comparison mechanism; an alternative explicit comparison recovering (4) could suffice. Neither can be replaced by forgetting the deformation and retaining only the derived gluing theorem at the node.

There is also a small scope issue in genus one. The theorem's stability inequality excludes $(g,r)=(1,0)$. A genus-one use must work with stable marked curves and account for the remaining puncture module. In ordinary degree zero, rational holomorphic induction gives the familiar vacuum-module comparison; the corresponding derived filling or propagation statement must be specified before treating the resulting object as the closed genus-one theory.

## What an integer-valued index still needs

A complex construction is not disqualified merely because it is over $\mathbb C$: a bounded coherent complex on a proper complex Deligne–Mumford stack has finite-dimensional cohomology, and its Euler characteristic is an integer. Such an index can legitimately force arithmetic through a Riemann–Roch formula. An integral VOA model over $\mathbb Z$ is therefore one possible route, not a logical prerequisite for every index proof.

The missing assertion here is more concrete. One needs a coefficient-sensitive object $K_V$ with finite cohomology, and a proved formula, for example

\[
\chi(K_V)=\frac{nD_n}{12}+J_V,
\qquad J_V\in\mathbb Z
\tag{6}
\]

where the integer nature of $J_V$ is established independently. Equation (6) would prove the target. The nodal-gluing construction presently supplies neither a boundedness/properness theorem sufficient for this particular Euler characteristic nor a coefficient comparison of this form. Simply declaring an infinite chiral complex's alternating dimension to be an index is not valid.

Replacing $K_V$ by the ordinary holomorphic conformal-block line also fails to achieve coefficient sensitivity: its bundle class depends on $c$, and the earlier audit already proves that the ordinary Koszul class of a zero divisor of its section depends only on the line. Derived puncture or smoothing data may avoid that loss, but their contribution must actually enter the formula.

The most useful next statement is therefore not “all higher homology vanishes.” It is a finite, filtered or equivariant comparison retaining the puncture's energy-$n$ piece, compatible with (4), together with an integer-valued geometric pushforward. Even a universal vanishing theorem by itself would not identify the varying character coefficient with an index. Retaining only the resulting closed conformal-block bundle class would still return the rank-one ordinary theory.

## Outcome

This source route remains potentially coefficient-sensitive because its puncture and derived structures retain more than the fusion category. The reviewed conclusions establish neither their universal collapse nor a critical arithmetic index. The exact new gaps are the derived deformation/comparison to the normalized $n$-jet, a finite index construction, and its arithmetic coefficient formula. These gaps lie beyond the already completed genus-two/three first-box tests and should not be filled by assuming that semisimple $\operatorname{Rep}(V)$ annihilates all chiral homology.

## Review

An independent source agent checked the bar degree calculation, the exact jet identity and modular-family example, the complex Euler-index observation, and the genus-one stability warning. The review corrected an overbroad draft sentence: taking $H_0$ alone need not lose the energy data in the puncture module; forgetting that realization and retaining only ordinary fusion or closed-block bundle data causes the loss. The current note makes this distinction. The companion's printed convention issues remain flagged, and no precise filtered identification is claimed from them.
