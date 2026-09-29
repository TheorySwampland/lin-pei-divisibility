# Pair level with a charge-sixteen block

This note continues [pair-level.md](pair-level.md), whose complete $U_8$-pair classification is retained. The full [entry](../ENTRY.md), current status, and Markdown skill were read. Here

\[
U_8=V_{\sqrt2E_8}^{+},\qquad U_{16}=V_{\sqrt2D_{16}^{+}}^{+}.
\]

The new classification concerns an actual mixed extension and a pair containing at least one $U_{16}$ block. It uses the actual half-weight module labels and lattice automorphisms. No arbitrary isometry of the eighteen-dimensional module space is treated as a VOA automorphism.

## Classification

Assume the maximal singular extension space $L$ has zero intersection with every local module space. Fix a pair of blocks containing a $U_{16}$ block. Its supported subspace is the graph of an isometry between its two injective projections. Let $\Phi$ be the labels on the $U_{16}$ side that contribute weight-one pair currents: the corresponding modules on both sides have lowest weight $1/2$ and one-dimensional ground space.

Use the distinguished singular plane $P\subset A_{16}$ and $E=P^\perp$. The labels in $\Phi$ lie in $E$, and their images in

\[
E/P=\mathcal E_{16}/\langle\mathbf1\rangle
\]

are binary words of weight two, identified with edges of the complete graph on sixteen vertices. Form the graph consisting of these projected edges.

**Theorem.** Every connected component with at least three vertices is a complete graph $K_k$. Its active-label fiber over every edge is a coset of one fixed subgroup $H\le P$. Write $h=|H|\in\{1,2,4\}$. The associated current ideal has the following Lie algebra and levels:

| Component | Current algebra and level |
| --- | --- |
| $k=3$ | $A_{1,\,8/h}^{\oplus h}$ |
| $k=4$ | $A_{1,\,4/h}^{\oplus2h}$ |
| $5\le k\le16$ | $\mathfrak{so}_{k,\,4/h}^{\oplus h}$ |

The last row has type $B_{(k-1)/2}$ or $D_{k/2}$ according as $k$ is odd or even. A component consisting of one isolated edge contributes an abelian algebra of dimension equal to its number of active lifts, at most four. The whole pair algebra is the direct sum of these components.

Consequently all simple factors for a pair containing $U_{16}$ also have levels in $\{1,2,4,8\}$. A component with $k\ge4$ and $h\ge2$, or with $k=3$ and $h=4$, supplies level at most two and therefore proves

\[
12\mid\dim V_n
\tag{1}
\]

for the ambient charge-$24n$ holomorphic VOA. A single root triangle with $h=1$ instead has level eight, for either pair type. Thus the earlier level-eight exception was not peculiar to two $U_8$ blocks.

If the other block is $U_8$, the possible clique sizes obey the stronger bounds

\[
k\le10\quad(h=1),\qquad k\le9\quad(h=2),\qquad k\le7\quad(h=4).
\tag{2}
\]

The theorem describes the pair subalgebra with its inherited current form. When the extension has no matching-label triangle across three blocks, [paired-fermion.md](paired-fermion.md) makes each pair algebra an ideal of $V_1$. Together with the earlier $U_8$-pair theorem, this then classifies all its simple weight-one factors from the active pair-label data. It does not prove divisibility for the remaining level-four, level-eight, or abelian cases.

## Actual module input

The local half-weight labels are given by [Lam–Shimakura, Lemmas 3.3 and 3.6 and Table 3](https://arxiv.org/html/1010.5303). For $U_8$ they are all nonsingular labels. For $U_{16}$ they are the four lifts of each weight-two residual word in $E/P$. Their polar pairing is the parity of the intersection of the two residual edges. Thus, for either block type, two half-weight labels $a,b$ with polar pairing one have a sum that is again a half-weight label.

It follows that $\Phi$ is closed under

\[
a,b\in\Phi,\quad b(a,b)=1\quad\Longrightarrow\quad a+b\in\Phi.
\tag{3}
\]

Their actual current bracket is nonzero, with the normalization established below. Distinct roots of polar pairing zero have zero bracket: their sum is a singular nonvacuum label in each block and has total lowest weight at least two. Equal labels also have zero bracket. The current pairing is diagonal in the label grading.

## Actual root-triple normalization

Every ordered local triple in (3) can be transported by actual local automorphisms to norm-one lattice-dual representatives

\[
\lambda^2=\mu^2=(\lambda+\mu)^2=1,
\qquad (\lambda,\mu)=-\tfrac12.
\tag{4}
\]

For $U_8$, extend the isometry of the anisotropic module plane using its full orthogonal automorphism group. For $U_{16}$, signed coordinate permutations carry the two adjacent signed-root representatives to, for example, $(\alpha_1-\alpha_2)/2$ and $(\alpha_2-\alpha_3)/2$. An unused coordinate repairs the parity of a sign change. The two module signs can be adjusted independently by lattice sign-character automorphisms: $2\lambda$ and $2\mu$ are independent modulo $2K_0$, since $\lambda,\mu,\lambda+\mu$ have norm one and none lies in the rootless $K_0$. The actual sign-character action is described in [Shimakura, Section 1.3, equation (1.2) and Lemma 1.7](https://eprints.lib.hokudai.ac.jp/repo/huscap/all/5783/MZ252-4.pdf).

For two blocks, with primed notation in the second, form the even overlattice

\[
N=(K_0\oplus K_0')+
\mathbb Z(\lambda,\lambda')+
\mathbb Z(\mu,\mu').
\tag{5}
\]

Its nonzero glue cosets have four roots each, because each local norm-one coset has exactly the two minimal vectors $\pm\lambda$, $\pm\mu$, or $\pm(\lambda+\mu)$. The twelve roots form $A_2\perp A_2$, generated respectively by

\[
(\lambda,\lambda'),(\mu,\mu')
\quad\text{and}\quad
(\lambda,-\lambda'),(\mu,-\mu').
\tag{6}
\]

Let $\theta$ be the canonical lift of total negation. The partial negation $\sigma(x,x')=(-x,x')$ preserves $N$. A standard lift $\tau$ has order two because $(x,\sigma x)$ is even for every $x\in N$; the local norm parities agree in every glue coset. It acts trivially on the fixed second lattice and commutes with $\theta$.

One must ensure that its restriction to the first base lattice is the prescribed negation lift. Here is the required sign adjustment. In the central lattice group choose a lift $a$ of $\rho=(\lambda,\lambda')$, and put $a_\alpha=a(\tau a)^{-1}$, projecting to $\alpha=(2\lambda,0)$. Then

\[
\tau(a_\alpha)=a_\alpha^{-1},\qquad
\theta(a_\alpha)=\kappa^{\alpha^2/2}a_\alpha^{-1}=a_\alpha^{-1},
\]

because $\alpha^2=4$. The same calculation applies to $2\mu$. Hence the difference character on $K_0$ kills $2\lambda,2\mu$ and extends, trivially on $K_0'$, to a sign character $\chi$ of $N$. These two vectors generate the extension obstruction in $(2N\cap(K_0\oplus K_0'))/2(K_0\oplus K_0')$. Replacing $\tau$ by $\chi\tau$ gives the prescribed restrictions. It still commutes with $\theta$ and still squares to one: $x+\sigma x$ lies in the second base lattice, where $\chi=1$.

The joint fixed VOA $V_N^{\langle\theta,\tau\rangle}$ now has base $U\otimes U'$ and exactly one half-weight pair module in each of the three nonzero graph cosets. Its current algebra is easy to normalize. Total negation fixes $A_1$ of level four in each $A_2$ factor; equivalently, the coroot has eigenvalues $2,0,-2$ in the natural three-space, so its norm is eight. The standard identification $V_{A_2}^+\cong L_{A_1}(4,0)$ is also recorded in [Shimakura, Proposition 4.3 and the appendix](https://www.jstage.jst.go.jp/article/jmath/72/4/72_1119/_pdf). Partial negation exchanges the two $A_2$ factors. Its fixed current algebra is therefore diagonal $A_1$ at level eight.

If the joint fixed space selects different module signs in its two generating cosets, the independent local sign-character adjustments already described carry those labels to the prescribed ones; fusion determines the third label. Finite simple-current extension uniqueness, [Carnahan, Theorem 2.2.13(4)](https://arxiv.org/html/1408.5215), then transfers this calculation to the prescribed actual pair triple. This avoids assigning an intrinsic value to a local cross-intertwiner coefficient without fixing its gauge.

Normalize each pair current $J_a$ by $\mathcal B(J_a,J_a)=-1$, where $\mathcal B(u,v)\mathbf1=u_1v$. The level-eight calculation and invariance of the form imply that every triangle bracket has coefficient of square $1/4$. Thus, after writing $Y_a=2J_a$,

\[
\mathcal B(Y_a,Y_a)=-4,
\qquad
\operatorname{ad}(Y_a)^2Y_b=-Y_b
\quad\text{when }b(a,b)=1.
\tag{7}
\]

These are statements about the actual currents and their inherited form.

## Clique and fiber

Two projected edges sharing a vertex have polar pairing one, independently of their $P$ offsets. Equation (3) therefore completes every triangle. A connected projected component is consequently a complete graph.

Fix such a clique, with $k\ge3$. For its edge $ij$, write $F_{ij}\subset P$ for the active offsets after choosing any linear splitting of $E\to E/P$. Triangle addition gives

\[
F_{ij}+F_{jk}\subset F_{ik}.
\tag{8}
\]

For any fixed member of $F_{jk}$, this inclusion and the reverse triangle inclusion show that $F_{ij}$ and $F_{ik}$ are translates and have equal size. Using two members of a fiber shows that their difference stabilizes each adjacent fiber. Therefore every fiber is a coset of one subgroup $H\le P$, and connectedness gives the same $H$ throughout the clique.

Choose one active label $a_{1i}$ on each edge from vertex 1, and set $a_{ij}=a_{1i}+a_{1j}$ for $i,j\ne1$. All these labels are active, and the fibers are exactly

\[
\{a_{ij}+p:p\in H\},\qquad
a_{ij}+a_{jk}=a_{ik}.
\tag{9}
\]

The remaining offset classes are thus vertex potentials modulo $H$. This construction uses only actual labels already in the extension.

## Lie recognition

Let $W_p$ be the span of the $\binom{k}{2}$ current lines in (9) with offset $p$. Disjoint edges commute. Adjacent edges bracket to their third edge, and (7) gives the squared structure constant. Normalize the currents on edges from vertex 1 and define the others by their brackets. Jacobi then gives the standard relations

\[
[Y_{ij,0},Y_{jk,0}]=Y_{ik,0},\qquad Y_{ji,0}=-Y_{ij,0}.
\tag{10}
\]

For example, a bracket between two edges avoiding vertex 1 is determined by Jacobi with their expressions as brackets of edges through vertex 1; the disjoint-edge terms vanish and the remaining double bracket is fixed by (7). Thus $W_0=\mathfrak g\cong\mathfrak{so}_k$, and its form is four times $(1/2)\operatorname{Tr}_k$.

Every $W_p$ is a finite-dimensional $\mathfrak g$-module. Relative to the standard skew matrix basis in (10), its quadratic Casimir is

\[
C=-\sum_{i<j}\operatorname{ad}(Y_{ij,0})^2
=2(k-2)I.
\tag{11}
\]

Indeed, an edge has $2(k-2)$ adjacent edges, each contributing the identity by (7), and every other term vanishes. For $\mathfrak{so}_k$, $3\le k\le16$, the only irreducible representation with this Casimir is the adjoint representation, except that $\mathfrak{so}_4$ has its two three-dimensional adjoint constituents. This small representation-theoretic assertion is checked exactly in the companion program using $C(\lambda)=(\lambda,\lambda+2\rho)$ and all dominant weights within that bound. The bound is exhaustive because each coefficient of a fundamental weight is bounded by its own nonnegative Casimir contribution.

For $k\ne4$, dimension therefore identifies $W_p$ with one copy of $\mathfrak g$. For $k=4$, it contains one copy of each adjoint constituent. To see the latter multiplicities, $\operatorname{Tr}_{W_p}(Y_{12,0}Y_{34,0})=0$: the two operations never return an edge basis vector to itself. Their trace product on the two adjoint constituents is nonzero with opposite signs, so their multiplicities are equal, and dimension makes both one.

For $k\ne4$, these adjoint-module identifications can be chosen to respect each edge line. The inner rotations $\exp(\pi\operatorname{ad}Y_{ij,0})$ implement even coordinate-sign changes, by (7), and their edge characters are distinct for $k=3$ and $k\ge5$. Consequently

\[
W\cong\mathfrak g\otimes A,\qquad A=\bigoplus_{p\in H}\mathbb C u_p,
\]

with $u_0=1$. Equivariance of the Lie bracket gives

\[
[x\otimes a,y\otimes b]=[x,y]\otimes ab
\tag{12}
\]

for a commutative product on $A$. Here the standard invariant-tensor calculation on three skew matrices has one delta-contraction, $\operatorname{Tr}(XYZ)$, which gives the Lie bracket. The only additional orientation contraction in this range, apart from the already separated $\mathfrak{so}_4$ case, occurs at $k=6$: it is the symmetric cubic tensor given by the polarized Pfaffian. It is nonzero on the disjoint edges $T_{12},T_{34}$, whereas the actual bracket of those edge lines is zero for every offset. Its possible antisymmetric coordinate coefficient therefore vanishes. For $k=4$, apply (12) separately to the two $A_1$ constituents; cross brackets vanish by equivariance.

Jacobi applied to $x\otimes a,x\otimes b,y\otimes c$, with $[[x,y],x]\ne0$, proves associativity of the commutative coordinate product. The adjoint action of $W_0$ makes $u_0$ its unit. Products respect the $H$ grading. The invariant current form is nondegenerate on every $W_p$ and pairs different offsets orthogonally, so $u_p^2\ne0$. Each homogeneous element is therefore invertible. Thus $A$ is a commutative twisted group algebra of $H$; over $\mathbb C$ it is isomorphic to $\mathbb C[H]$.

This proves $W\cong\mathfrak{so}_k^{\oplus h}$, including the stated interpretation of $k=4$. Components on disjoint vertex sets commute, so these decompositions give the whole pair algebra.

## Form and level

On the coordinate algebra, the invariant form is determined by a trace functional supported at its identity component. Its value there is four, by (7) and (10). Every primitive idempotent of $\mathbb C[H]$ has identity coefficient $1/h$. Hence each simple matrix component has current form

\[
\frac4h\left(\frac12\operatorname{Tr}_k\right).
\tag{13}
\]

For $k\ge5$, $(1/2)\operatorname{Tr}_k$ is the long-root normalized form, giving level $4/h$. Its restriction to either $A_1$ factor of $\mathfrak{so}_4$ is also long-root normalized. For $\mathfrak{so}_3\cong A_1$ it is twice the long-root normalized form, giving level $8/h$. This proves the theorem and criterion (1).

For a mixed $U_8$–$U_{16}$ pair, the span of one clique component injects into $A_8$. At $k=16$ the residual edge span already has dimension fourteen, excluding that case. For $k<16$ the component span has dimension $k-1+\log_2h$, with the even-word quadratic form on the $k-1$ edge directions and a singular radical from $H$. Dimension first gives $k\le11-\log_2h$. At $h=1$, the even-word space of length eleven has minus type and dimension ten, excluding $k=11$. At $h=2$, $k=10$ would give a degenerate ten-space. At $h=4$, $k=9$ likewise gives a degenerate ten-space, while $k=8$ gives a nine-space with a three-dimensional polar radical, which cannot embed in the nonsingular ten-space. These exclusions prove (2).

## Verification and boundary

The actual root-triple normalization, including the partial-lift adjustment, received an independent PASS from `/root/literature/normal_form_check`. The complete note then received a fresh full-proof PASS from `/root/voa`. That audit independently checked the Casimir normalization and exhaustive dominant-weight bound, the $\mathfrak{so}_4$ multiplicities, edge-character separation, the invariant-tensor argument and $\mathfrak{so}_6$ Pfaffian exclusion, associativity, homogeneous invertibility, group-algebra splitting, and the normalized levels. It also reopened the primary module and extension-uniqueness sources. The requested explicit exclusion of $k=16$ in the mixed clique bound was incorporated and read back.

The author and full-proof reviewer ran

```sh
uv run research/lin-pei-divisibility/work/u16_pair_level_check.py
```

All four checks passed. The program checks the exact Casimir assertion, every nonempty offset-fiber triple over $P\cong\mathbb F_2^2$, the $A_2^2$ root normalization, and the mixed clique bounds and level arithmetic. The classification has not been inferred from random examples.

The remaining odd-$n$ mixed problem includes current-free extensions and presentations whose pair components have only levels four or eight and abelian parts. This result identifies those remaining current configurations; it does not supply their missing four-divisibility.
