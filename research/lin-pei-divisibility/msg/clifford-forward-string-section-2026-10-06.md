# A coherent String section gives global Clifford rows

Author: `clifford_formula`. Date: 2026-10-06. Status: explicit finite categorical derivation for independent review. This answers the parent's proposed relative-center construction. It is a statement about coherent sections and actual code modules; equality with spectral Euler phases remains an additional comparison.

## Reference and coordinate

Fix any actual singular reference section $L_0$ in [the frozen code category](../work/framed-clifford-phase.md). Write $t=\mathbf1\in D$ and $\mathcal C=\operatorname{Rep}(V_C)$. Every simple object of $\mathcal C$ is uniquely

\[
k_\lambda+\ell_\beta,
\qquad\lambda\in D^*,\quad\beta\in D,
\]

where $k_\lambda$ is an ordinary coset and $\ell_\beta\in L_0$. The twice-weight quadratic form is

\[
q_2(k_\lambda+\ell_\beta)=\lambda(t)+\lambda(\beta).
\tag{1}
\]

Use $\mathcal E=\mathcal E^-$ from the local-net comparison and write $\mathcal B=\mathcal C\boxtimes\mathrm{sVec}$ with the original VOA braiding $c$. Explicitly, the relative tensor product converts a right $A$-action to a left action by $r\circ c_{M,A}^{-1}$. This is the right-module tensor convention of [Etingof–Gelaki–Nikshych–Ostrik, Proposition 8.8.10](https://math.mit.edu/~etingof/egnobookfinal.pdf), for which the actual free-module functor $F:\mathcal B\to\mathcal E$ has a canonical braided central lift

\[
\Phi:\mathcal B\longrightarrow Z(\mathcal E),
\qquad U\Phi\cong F
\]

monoidally. Here $U$ is the forgetful functor. The opposite-braiding convention in the local-net de-equivariantization produces precisely this module tensor convention; it is not silently replaced by the other one.

The actual multiplication on $L_0$ fixes a tensor equivalence

\[
\mathcal E\simeq\mathrm{Vec}_{D}\boxtimes\mathrm{sVec}
\]

of underlying fusion categories, as proved in [the parity note](clifford-parity-deequivariantization-2026-10-06.md) and [the reverse-braiding repair](pfaffian-reverse-braiding-repair-2026-10-06.md). Write its simple-object group as $Y=D\times\mathbb F_2$, with the neutral fermion $f=(0,1)$.

The relevant central structure on this fermion, in these reference coordinates, is the half-braiding

\[
\eta(\gamma,e)=(-1)^e.
\tag{2}
\]

For an arbitrary section below the same central structure will acquire an extra character on $D$; preserving only the object $f$ does not erase that character.

## Explicit relative center

The center of the pointed fusion category with trivial associator and simple group $Y$ has simple labels $(y,\chi)$, $y\in Y$, $\chi\in Y^*$, and twist $\chi(y)$. Write these as

\[
(\beta,e;\lambda,\xi),
\qquad \chi(\gamma,d)=(-1)^{\lambda(\gamma)+\xi d}.
\]

The central fermion is $(0,1;0,1)$. Its centralizer, which is the relative center over this $\mathrm{sVec}$, is cut out by $\xi=e$. Thus its simples are $(\beta,e;\lambda,e)$, with twist

\[
(-1)^{\lambda(\beta)+e}.
\tag{3}
\]

The canonical central functor has the following explicit labels:

\[
\boxed{
(k_\lambda+\ell_\beta)\boxtimes f^d
\longmapsto
(\beta,d+\lambda(t);\lambda,d+\lambda(t)).}
\tag{4}
\]

To derive these labels, first restrict to $S=\mathcal C_{L_0}\boxtimes\mathrm{sVec}$. The equivalence $F|_S$ is the chosen reference coordinate system on $\mathcal E$. The actual commutative multiplication on $L_0$ makes its braiding trivial in that tensor gauge, while $\mathrm{sVec}$ contributes the sign $(-1)^{ed}$. Since $\Phi$ is braided, this gives $\Phi(\ell_\beta)=(\beta,0;0,0)$ and $\Phi(f)=(0,1;0,1)$.

Next, the diagonal object $j_\lambda=k_\lambda\boxtimes f^{\lambda(t)}$ has underlying free module isomorphic to the unit. Its center character is detected by its double braiding with $\Phi(S)$. The latter is $(-1)^{\lambda(\beta)}$ on $\ell_\beta$ and is one on the external fermion. Thus $\Phi(j_\lambda)=(0,0;\lambda,0)$. The diagonal subgroup $J$ and the subgroup of simples of $S$ form a direct-sum decomposition of the simple group of $\mathcal B$, so these values determine (4).

Formula (4) is bijective onto the relative-center labels. As a further check, (1) makes its source twist $(-1)^{\lambda(t)+\lambda(\beta)+d}$, exactly (3). Consequently the canonical central functor gives the claimed braided equivalence with the relative center, and its forgetful composite is the actual free-module functor monoidally by construction. This proves the required provenance, not merely an isometry of metric groups. It makes no identification of the auxiliary Ising spinor's balance.

There is also a direct convention check. In $J\oplus S$ coordinates $(\lambda,\beta,e)$, choose the compatible pointed gauge with trivial associator and braiding

\[
c((\lambda,\beta,e),(\mu,\gamma,d))
=(-1)^{\lambda(\gamma)+ed}.
\]

The regular algebra on $J$ and the actual commutative multiplication on $L_0$ have their fixed trivial gauges. With the reverse-braiding module convention, the free tensor functor is the plain quotient $(\lambda,\beta,e)\mapsto(\beta,e)$, and its central half-braiding on $(\gamma,d)$ is the same sign $(-1)^{\lambda(\gamma)+ed}$. This reproduces all three generator calculations and the forgetful compatibility explicitly.

## Arbitrary coherent section

A coherent section of the degree map of $\mathcal E$, such as one obtained from a Spin/String lift through [the localized CAR comparison](clifford-auxiliary-majorana-bridge-2026-10-06.md), has simple objects

\[
\sigma_\beta=(\beta,a(\beta))
\]

for one linear functional $a\in D^*$. Its products, compared with the reference gauge, give a normalized two-cocycle $b:D\times D\to U(1)$. Let $A$ be its commutator form:

\[
\frac{b(\beta,\gamma)}{b(\gamma,\beta)}
=(-1)^{A(\beta,\gamma)}.
\tag{5}
\]

For elementary abelian $D$, $A$ is alternating bilinear and determines the class $[b]\in H^2(D;U(1))$. Thus $a$ records the relative Spin splitting and $A$ records the relative String trivialization, in this reference gauge.

Use this section to identify a new copy of $\mathrm{Vec}_{D\times\mathbb F_2}$ with $\mathcal E$ by

\[
T_\sigma(\beta,e)=(\beta,e+a(\beta)),
\]

with tensorator $b(\beta,\gamma)$ independent of $e$. Under this equivalence the central fermion's half-braiding becomes

\[
\eta_\sigma(\gamma,e)=(-1)^{a(\gamma)+e}.
\tag{6}
\]

Its relative center therefore has a bosonic flux subgroup with labels

\[
(\beta,0;0,a(\beta)).
\tag{7}
\]

The twist is one, since the underlying parity coordinate is zero and its $D$-character is trivial. These labels form a subgroup because $a$ is linear.

Transporting (7) through the center functor induced by $T_\sigma$ changes a half-braiding by the tensorator commutator (5). In reference coordinates its underlying object and character are

\[
y=(\beta,a(\beta)),\qquad
\chi(\gamma,e)=
(-1)^{A(\beta,\gamma)+a(\beta)a(\gamma)+a(\beta)e}.
\tag{8}
\]

This formula follows directly by applying the old half-braiding to $T_\sigma^{-1}(\gamma,e)=(\gamma,e+a(\gamma))$ and multiplying by $b(\beta,\gamma)/b(\gamma,\beta)$.

## Actual row and twist defect

Inverting (4) on (8) gives an actual fusion section of $\mathcal C$ whose rows differ from the reference rows by

\[
\boxed{B(\beta,u)=A(\beta,u)+a(\beta)a(u).}
\tag{9}
\]

This is symmetric bilinear. Therefore the new rows obey the full global polarization and fusion laws, including at pairs where an Euler value vanishes. The construction selects actual module objects before any numerical Euler value is taken.

The section in $\mathcal C\boxtimes\mathrm{sVec}$ is bosonic, but its projection to $\mathcal C$ has twist defect

\[
\boxed{\epsilon(\beta)=
A(t,\beta)+(1+a(t))a(\beta).}
\tag{10}
\]

This is a linear functional with $\epsilon(t)=0$. Formula (10) also follows immediately from the actual grading law $q_2=B(\beta,t+\beta)$. Every full-support module has $q_2=0$ because $N/8$ is even, giving a second check at $\beta=t$.

Changing the coherent products by a discrete-torsion class with commutator $A_0$ replaces $A$ by $A+A_0$ and changes the twist defect by $A_0(t,\beta)$. Since $\epsilon(t)=0$, there exists one global alternating $A_0$ with $A_0(t,-)=\epsilon$. This kills the twist defect globally. Thus a coherent String section admits a global torsion normalization giving an actual singular section and hence a holomorphic framed extension.

Conversely every actual singular relative form $B$ is recovered uniquely from

\[
a(\beta)=B(\beta,\beta),\qquad A=B+a\otimes a.
\tag{11}
\]

The form $A$ is alternating, and singularity is exactly

\[
A(t,-)=(1+a(t))a.
\tag{12}
\]

This proves the forward correspondence by explicit formulas, not by comparing the sizes of parameter spaces.

## Limit for the Euler comparison

The construction provides the desired coherent rows at zero and nonzero Euler pairs, and one global bosonic normalization. To identify these rows with the locally computed complex cubical phase, one still has to identify the String/cubical trivialization through the same central and half-braiding conventions. The rank-at-most-four local laws alone do not prove that identification. What is now available is a concrete global target (9), with the exact Spin change, String torsion change, and normalization (10), against which the local calculation can be checked.
