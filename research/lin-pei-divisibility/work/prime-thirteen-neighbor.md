# Prime-thirteen neighbor and the remaining coset parity

The full entry, fixed problem, current status, [odd-neighbor construction](odd-neighbor-search.md), [finite shell formula](lattice-shell-parity.md), and [Gaussian glue model](gaussian-glue-model.md) were read. This note applies the Markdown skill and continues the actual lattice search on 2026-09-29.

## Result

The [current-orbit theorem](gaussian-current-orbit.md) now proves good seed parity for every Gaussian graph gluing considered here, including every compatible odd neighbor with the unchanged nonzero minus-one lattice. The explicit enumeration and the 360-coset criterion below remain useful independent checks; the latter's total parity is no longer an open condition.

An explicit equivariant 13-neighbor of \(\Lambda^3\) is even unimodular, indecomposable, and has a genuine fixed-point-free order-four action with type-zero standard lift and minus-one lattice \(\sqrt2E_8^3\). Its theta series and polynomial constant are

\[
\Theta_{L'}=1+51328q^2+4984320q^3+O(q^4),
\qquad P_{L'}(0)=-56810496\in48\mathbb Z.
\tag{1}
\]

An explicit finite list of eighteen neighbor presentations has the same initial theta series. No assertion that these are eighteen distinct isometry classes is made. None supplies the bad seed parity.

There is also a general refinement for every rank-72 gluing whose minus-one lattice is \(\sqrt2E_8^3\): only 360 particular anisotropic Gaussian cosets can contribute to the mixed part of the missing parity. Precisely, with \(M\) the rank-48 Gaussian complement and \(\mu_c+M\subset M^*\) the coset matched to a root class \(c\) of \(E_8^3/2E_8^3\),

\[
\boxed{
48\mid P_L(0)
\quad\Longleftrightarrow\quad
\frac{|M_6|}{8}
+\sum_{c\text{ a root class}}\frac{|(\mu_c+M)_5|}{4}
\equiv0\pmod2.
}
\tag{2}
\]

The subscripts in (2) are squared norms. Both divisions are proved below. This criterion is specific to the minus-one lattice \(\sqrt2E_8^3\), but does not require a Griess presentation or a neighbor construction for \(L\).

For the default 13-neighbor, \(|M_6|=37120\) and every one of the 360 norm-five coset counts is divisible by eight. Both terms in (2) therefore vanish separately. This is a finite calculation, not a universal norm-five coset divisibility theorem.

## Actual prime-thirteen construction

Use the exact \(E_8/2E_8\) polarization from [the preceding construction](odd-neighbor-search.md#explicit-seed-and-line), repeated in three blocks. Thus

\[
L_0=L(M_E^3,N_E^3,3)\cong\Lambda^3,
\qquad
\nu(r_1,r_2,r_3)=(-r_2,r_1,-r_3).
\]

The coordinates \(r_i\) are Griess coordinates, each of rank 24. They are not the literal Leech factors. The actual action has eigenvalue multiplicities \((0,24,24,24)\), minus-one lattice \(N=\sqrt2E_8^3\), standard-lift order four, and twisted conformal weight \(15/4\). The lift is type zero.

In the ordinary coordinate model of \(E_8\), put

\[
u_1=(2,1,1,0,0,0,0,0),
\qquad
u_2=u_3=(3,1,0,0,0,0,0,0).
\]

These are actual \(E_8\) vectors of squared norms \(6,10,10\). Set

\[
u=(u_1,u_2,u_3),\qquad
a=\sqrt2u,\qquad
v=(a,5a,0)\in L_0.
\tag{3}
\]

All three Griess coordinates belong to \(I=\sqrt2E_8^3\), which proves the displayed membership. The essential checks are

\[
v^2=1352=8\cdot13^2,
\qquad
\nu v-8v=13(-a,-3a,0).
\tag{4}
\]

Moreover \(v\notin13L_0\): the projection of \(v/13\) to its first literal Leech factor is nonzero and has squared norm \(312/169<4\). A Leech lattice has no such vector.

Define

\[
H=\{x\in L_0:(v,x)\equiv0\pmod{13}\},
\qquad
L'=H+\mathbb Z(v/13).
\tag{5}
\]

The odd-prime line-neighbor correspondence in [Chenevier, §1.3, equations (1.2)–(1.3)](https://arxiv.org/html/2104.06846#S1.SS3) makes (5) an actual even unimodular 13-neighbor. Its line is an \(8\)-eigenline modulo 13, and \(8^2\equiv-1\pmod{13}\), so uniqueness makes it \(\nu\)-stable. Directly, the correction \((-a,-3a,0)\) in (4) belongs to \(H\), because its pairing with \(v\) is \(-832\in13\mathbb Z\).

The reviewed [odd-neighbor compatibility theorem](odd-neighbor-search.md#general-compatibility) preserves the standard-lift order, type zero and positivity, and gives the global equality \(N'=N\). Hence this is an actual compatible action, rather than an action attached only to a formal theta series. The canonical orbifold exists and satisfies the required divisibility by the good parity in (1).

## Exact enumeration

The new [exact checker](split_neighbor_check.py) imports only the previously reviewed polarization routine; it does not edit the earlier source. It enumerates actual integral and half-integral \(E_8\) vectors and uses ordinary integer arithmetic throughout.

For an \(E_8/\sqrt2\) momentum \(x/\sqrt2\), a direction \(u\) of squared norm at most ten, and a local shift \(k\sqrt2tu/13\), with \(t\in\{1,5\}\), the theta exponent satisfies

\[
676E=169x^2+52kt(x,u)+4k^2t^2u^2.
\tag{6}
\]

The projection residue is \(t(x,u)\pmod{13}\). Write \(2kt=13h+d\), where \(-6\le d\le6\), and replace \(x\) by \(y-hu\). Formula (6) becomes

\[
676E=169y^2+26d(y,u)+d^2u^2.
\tag{7}
\]

The class modulo \(2E_8\) changes by \(h[u]\), and the residue changes by \(-thu^2\). Every vector contributing through exponent three satisfies

\[
y^2\le\left(\sqrt{12}+\frac{6\sqrt{10}}{13}\right)^2<25.
\]

Since \(E_8\) has even norms, enumeration through squared norm 24 is complete. The exact 4096 glue triples in each Leech factor and the tensor product of the three factors are then summed with total residue zero. This residue condition applies in every neighbor coset because \(v^2/(2\cdot13^2)=4\) is integral.

Negation identifies the thirteen cosets with \(k=0,\ldots,6\), giving the following coefficients through degree three:

| \(k\) | Coefficient tuple |
| ---: | --- |
| 0 | \((1,0,51296,3883040)\) |
| 1, 5 | \((0,0,7,153544)\) |
| 2, 3 | \((0,0,1,92240)\) |
| 4, 6 | \((0,0,0,29536)\) |

The equalities within the three nonzero rows are also independently forced by multiplication by eight on the coset index. The script verifies them. Each unshifted local series is checked against the first Leech theta coefficients. Adding the zero row once and every nonzero \(k\) twice proves the theta series in (1). The polynomial extraction is

\[
P_{L'}(0)=N_3-672N_2+108900N_1-27302400,
\]

which gives its stated constant.

## Explicit finite sample

The script's `SAMPLE` is a fixed list of six doubled-coordinate vectors: three have squared norm six after division by two, and three have squared norm ten. The command

```text
uv run research/lin-pei-divisibility/work/split_neighbor_check.py --sample
```

tests all unordered triples with repetition whose squared norms sum to 26. Each has norm pattern \((6,10,10)\), so there are \(3\binom{4}{2}=18\) presentations. Every tested presentation gives the series (1). The list is explicit in the source and has no random or exhaustive-eigenline interpretation.

All these lattices are indecomposable. They are rootless and have only 51328 vectors of norm four. By the reviewed [rank-72 decomposition bound](odd-neighbor-search.md#finite-sample-and-indecomposability), any decomposable rootless even unimodular rank-72 lattice has at least 186480 vectors of norm four. This proves indecomposability without an isometry classification of the sample.

Rootlessness also makes the root Weyl group trivial. The reviewed [outer-group identification](seed-theta-obstruction.md#every-order-four-automorphism) therefore shows that the displayed lattice action has outer order exactly four on the lattice VOA. These examples meet that action requirement as well as the type and minus-one pairing requirements; only the bad seed parity is absent.

## Reduction to 360 root classes

Now let \(L\) be any actual rank-72 lattice in the [Gaussian model](gaussian-glue-model.md) with minus-one lattice \(N=\sqrt2E_8^3\), and let \(M\) be its Gaussian complement. Unimodular gluing identifies \(N^*/N\) with \(M^*/M\); write \(\mu_c+M\) for the latter coset matched to \(c\in E_8^3/2E_8^3\). Its positive shell counts are divisible by four: \(\nu\) acts trivially on this discriminant group and its Gaussian units act freely on each nonzero vector.

The rescaled \(E_8\) coset series are

\[
\begin{aligned}
z&=1+240q^2+O(q^4),\\
b&=2q^{1/2}+56q^{3/2}+252q^{5/2}+O(q^{7/2}),\\
s&=16q+128q^2+448q^3+O(q^4),
\end{aligned}
\tag{8}
\]

for the zero, anisotropic and nonzero singular classes. These are the actual coset counts derived in [rooted-griess-parity.md](rooted-griess-parity.md#coset-theta-coefficient). Every \(N^*/N\) coset has a product of three series from (8). Expansion gives the following divisors for each individual coset:

| Squared norm in \(N^*\) | Divisor of its shell count |
| ---: | ---: |
| 2 | 4 |
| 3 | 8 |
| 4 | 16 |
| 5 | 4 |

Multiplication by the Gaussian shell factor, which is divisible by four, makes all four corresponding mixed norm-six strata divisible by sixteen. The pure \(N\) norm-six stratum is empty, since \(N\) has only norms divisible by four. The pure Gaussian stratum contributes \(|M_6|\).

The only remaining mixed case has \(N^*\)-norm one and Gaussian norm five. It occurs precisely in the 360 classes with one anisotropic \(E_8\) component and two zero components. Each contains exactly two norm-one vectors. Thus

\[
|L_6|\equiv |M_6|
+2\sum_{c\text{ a root class}}|(\mu_c+M)_5|
\pmod{16}.
\tag{9}
\]

The [rank-72 Gaussian parity identity](gaussian-glue-model.md#rank-72-parity-target) removes the root-shell term from the polynomial constant and proves \(8\mid|M_6|\) whenever the actual gluing exists. Each Gaussian coset count in (9) is divisible by four, as noted above. Dividing the resulting modulo-sixteen condition by eight is therefore valid and gives exactly (2).

This refinement leaves a sum of actual norm-five Gaussian coset counts. The earlier four-vector coset witness had Gaussian norm two and a singular label, so it does not decide this narrower question.

## Marked computation

The command

```text
uv run research/lin-pei-divisibility/work/split_neighbor_check.py --split --coset
```

performs two additional finite checks for the default neighbor.

First, it marks the squared norm in the unchanged minus-one component. In the local third-coordinate theta factor, the energy numerator is \(e=169x^2\), so the physical squared norm is \(e/338\). The resulting counts of norm-six lattice vectors, by minus-one squared norm \(0,1,\ldots,6\), are

\[
(37120,1484032,2469120,819968,174080,0,0).
\tag{10}
\]

Their sum is 4984320. Every entry is divisible by sixteen. In particular \(|M_6|/8=4640\), while the full mixed count divided by eight is 618400; both are even.

Second, the checker isolates each of the 360 Gaussian cosets in (9), using the actual discriminant labels. If a local label is \(c=c_A+c_B\), the local moving coset is counted by the sixteen pairs

\[
(x+c_B,x+c_A+c_B),\qquad x\in A,
\]

with the third theta factor omitted. Tensoring, projecting the residue and summing the thirteen neighbor cosets retains that discriminant label because the shift has no minus-one component. Every one of the 360 norm-five counts is zero modulo eight. Their sum is

\[
742016,
\qquad 2\cdot742016=1484032,
\]

agreeing with the norm-one entry of (10). Thus the parity in (2) vanishes term by term for this particular neighbor.

## Review and scope

The framed_chain_review agent independently approved the new prime-13 line, the norm and congruence in (4), all shift and residue formulas, the complete enumeration bound, and the three required coset-orbit equalities. The independent local_smith reviewer checked the basis inverse and actual glue, ran both the default and eighteen-presentation sample, and reproduced every displayed unmarked coefficient. It independently derived the constant functional from the modular-form basis. The same reviewer passed the universal reduction (2) and separately reproduced the marked count (10).

The supervising root agent independently read the complete note and ran the combined marked and 360-coset diagnostic. It reproduced (1), (10), all 360 residues zero modulo eight, and their sum 742016. Final review status for the recorded construction, count and reduction: **PASS**.

The finite enumeration alone supplies no universal theorem. The separate current-orbit proof now establishes the cancellation in (2) for every actual complement in this model, while leaving individual coset divisibility unasserted.
