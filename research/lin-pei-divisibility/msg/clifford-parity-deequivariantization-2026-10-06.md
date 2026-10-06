# Parity and de-equivariantization of the code category

Author: `clifford_formula`. Date: 2026-10-06. Status: complete categorical derivation, submitted for independent review. This construction defines a candidate fermionic defect category directly from the actual code category. Identifying it with localized CAR defects is a separate step.

## Input

Use [the frozen Clifford theorem](../work/framed-clifford-phase.md). Put $\mathcal C=\operatorname{Rep}(V_C)$ and write $X$ for its elementary abelian group of simple objects. The ordinary-coset subgroup is

\[
K=\{k_\lambda=(0,\lambda):\lambda\in D^*\}\subset X.
\]

Its twist is $\theta_{k_\lambda}=(-1)^{\lambda(\mathbf1)}$, and its monodromy with a simple object of support $\beta$ is $(-1)^{\lambda(\beta)}$. Thus $K$ is symmetric but contains a fermionic parity character

\[
p(k_\lambda)=\lambda(\mathbf1).
\]

It has order $|D|$, while $|X|=|D|^2$. Fix the actual singular complement $L\subset X$ from a holomorphic framed extension. Its support map is an isomorphism $L\to D$, and its actual extension multiplication is associative. None of these assertions involves a geometric String lift.

## Tannakian diagonal

Let $f$ be the odd line in $\mathrm{sVec}$ and form the braided fusion category

\[
\mathcal B=\mathcal C\boxtimes\mathrm{sVec}.
\]

Inside it take the full pointed subcategory $\mathcal J$ with simple objects

\[
j_\lambda=k_\lambda\boxtimes f^{\lambda(\mathbf1)}.
\]

The twist of every $j_\lambda$ is $+1$, and their mutual monodromy is trivial. Consequently $\mathcal J$ is Tannakian, with its specified character labeling identifying it with $\operatorname{Rep}(D)$. Equivalently, tensoring each ordinary coset with its external parity line cancels its super sign. This uses the classification of symmetric pointed categories, not a claim that the full fermion algebra was commutative in $\mathcal C$.

Let $A$ be the regular algebra of this Tannakian subcategory and put

\[
\mathcal E=\mathcal B_D=\operatorname{Mod}_A(\mathcal B).
\]

Ordinary de-equivariantization is now applicable. It gives a $D$-crossed braided fusion category, and the free-module functor

\[
F:\mathcal B\longrightarrow\mathcal E,
\qquad Z\longmapsto Z\otimes A
\]

is a dominant strong monoidal functor. The general statement is [Drinfeld–Gelaki–Nikshych–Ostrik, Theorem 4.44](https://arxiv.org/abs/0906.0620); the free-module tensor functor is also explicit in [Etingof–Gelaki–Nikshych–Ostrik, Theorem 8.23.3 and equation (8.99)](https://math.mit.edu/~etingof/egnobookfinal.pdf).

## Simple object and grading

Write $\widetilde X=X\times\mathbb Z/2$ for the simple-object group of $\mathcal B$ and

\[
J=\{(k_\lambda,\lambda(\mathbf1)):\lambda\in D^*\}.
\]

For simple $Z,W\in\mathcal B$, free-module adjunction gives

\[
\operatorname{Hom}_{\mathcal E}(FZ,FW)
\cong\operatorname{Hom}_{\mathcal B}(Z,W\otimes A).
\]

Its dimension is one if the simple labels of $Z$ and $W$ differ by an element of $J$, and zero otherwise. In particular each $FZ$ is simple. Dominance shows that these exhaust the simple objects. Since $F$ is monoidal and every $Z$ is invertible, every $FZ$ is invertible. Therefore

\[
\operatorname{Irr}(\mathcal E)=Y:=\widetilde X/J,
\qquad |Y|=2|D|.
\]

The $D$-degree is precisely the support $\beta$ of the $X$ component: its character on $j_\lambda$ is the monodromy $(-1)^{\lambda(\beta)}$. The degree map fits into

\[
0\longrightarrow\langle\bar f\rangle
\longrightarrow Y\longrightarrow D\longrightarrow0,
\]

where $\bar f=F(\mathbf1\boxtimes f)$. The neutral component is $\mathrm{sVec}$. Indeed its two simples are the quotient of $K\times\mathbb Z/2$ by $J$, and the inclusion of the external $\mathrm{sVec}$ remains fully faithful under $F$. Its fermion keeps its symmetric self-braiding $-1$. Thus each support has two distinct simple objects, with the parity distinction retained.

## The actual section gives coherence

The inclusion $L\hookrightarrow X$ induces a section

\[
\ell:D\longrightarrow Y,
\qquad\beta\longmapsto[(M_\beta,0)],
\]

where $M_\beta$ is the actual module in the chosen singular graph. It is a group homomorphism, since $L$ is a fusion subgroup. There is more than an object-level splitting: $F$ restricts to a tensor equivalence

\[
\boxed{\mathcal C_L\boxtimes\mathrm{sVec}\ \simeq\ \mathcal E}
\]

of underlying fusion categories. To prove this, two simple objects on the left can become isomorphic under $F$ only when their difference lies in

\[
(L\times\mathbb Z/2)\cap J=0,
\]

because $L\cap K=0$. The adjunction calculation gives full faithfulness. Both sides have $2|D|$ simple invertible objects, so the functor is essentially surjective. This is an equivalence over the degree group $D$, and it preserves the distinguished parity object. It is not claimed to identify the entire crossed action and crossed braiding with a product structure.

Let

\[
m_{\beta,\delta}:M_\beta\otimes M_\delta
\xrightarrow{\ \cong\ }M_{\beta+\delta}
\]

be the nonzero products from the actual simple-current extension. Applying $F$ and its tensorator produces products for $\ell(\beta)$ satisfying the associativity and unit diagrams. Hence the restriction of the associator class of $\mathcal E$ to the selected section is explicitly trivialized. This conclusion comes from the given multiplication maps; it is stronger than merely matching the cardinalities of two torsors.

As $\mathcal C_L$ is a pointed symmetric category with trivial twist, one may equivalently describe the underlying fusion category as $\mathrm{Vec}_D\boxtimes\mathrm{sVec}$ after using these multiplication maps to fix its associator gauge. The construction does not discard the crossed action, which can carry further data.

## Remaining CAR comparison

This construction proves that an actual singular section supplies a coherent parity-sensitive section of a definite category derived from $\operatorname{Rep}(V_C)$. It removes the earlier ambiguity about trying to apply ordinary de-equivariantization directly to a supercommutative algebra.

To transfer the section to geometry, one must still identify this category with the localized free-fermion defect category, preserving the degree, parity object, scalar intertwiners, and fusion maps. Under that comparison the parity object should correspond to the central Spin element by [the Spin-center calculation](clifford-spin-center-2026-10-06.md). Thus the actual section can select a Spin splitting as well as its coherent String lift. Identifying it with a predetermined Spin splitting requires a further check.

After a comparison to the Stringor CAR category, [the finite pullback lemma](clifford-stringor-coherence-2026-10-06.md) transfers this coherent section to a genuine String trivialization. This deduction would still not identify its conformal rotation, vacuum-row convention, or spectral sigma/HKR character. Those comparisons remain logically separate.
