# Mixed abelian restriction of the Pauli representation

This bounded note records local data for the canonical Spin lift of $6nR$ for the order-$128$ extraspecial Pauli group, with **$n$ even throughout**. The integral first gate is frozen and is not repeated. The calculation uses the [frozen cyclic-four comparison](../work/quartic-fermion-sigma-comparison.md) to specify a reference on one mixed subgroup. It does not claim that independently chosen local references are restrictions of a single global String class.

## Subgroup and representation

Let $A=G/\langle t\rangle$ have its split quadratic form $q$ and symplectic form $B$. Suppose two commuting elements have independent quotient images spanning a plane on which $q$ is nonzero. Since $B$ vanishes on this plane, $q$ restricts to a nonzero linear function. Choose a lift $r$ of an anisotropic vector and a lift $s$ of the unique nonzero isotropic vector in that plane. Then

\[
H=\langle t,r,s\rangle=\langle r,s\rangle\cong C_4\times C_2,
\qquad r^2=t,\qquad s^2=1,\qquad [r,s]=1.
\]

Let $\chi(r)=i$, $\chi(s)=1$, and $\psi(r)=1$, $\psi(s)=-1$. The Pauli character is $8$ at $1$, $-8$ at $t$, and zero elsewhere, so character orthogonality on $H$ gives

\[
R_{\mathbb C}|_H
=2(\chi+\chi^{-1}+\chi\psi+\chi^{-1}\psi).
\tag{1}
\]

Consequently $R|_H$ is two copies of each real rotation plane underlying $\chi$ and $\chi\psi$. Choose the orientation in which $r$ is a positive quarter-turn on every plane. The restricted $6nR$ then has the complex description

\[
W_H=d\chi+d\chi\psi,
\qquad d=12n=8m,\qquad m=\frac{3n}{2}\in\mathbb Z.
\tag{2}
\]

The assumption that $n$ is even is essential to the blockwise cyclic-four construction below.

The original canonical complex description $3nR_{\mathbb C}$ has $6n$ copies of each of the four characters in (1). Passing to (2) reverses the complex structures of $12n$ planes, $6n$ from each inverse-character family. This preserves the real orientation. At $r$, the scalar special-unitary path correction is $(-1)^{24n/4}=(-1)^{6n}=1$. At $s$, the number of reversed negative complex planes is $6n$, also even. Thus (2) induces the same restricted canonical Spin lift. Each of its two $d$-dimensional blocks is individually special unitary and satisfies the frozen cyclic-four String condition, since $d=8m$.

## One specified local String reference

Write elements of $H$ as $r^a s^c$, with $a\in\mathbb Z/4$ and $c\in\mathbb Z/2$. There are two quotient homomorphisms to $C_4$,

\[
f_0(a,c)=a,
\qquad f_1(a,c)=a+2c\pmod4.
\]

Pull back the canonical frozen cyclic-four Spin/String data of dimension $d=8m$ along $f_0$ and $f_1$, and take their orthogonal direct sum. This specifies one actual local String reference $L_H^0$ on (2).

Let $E_m(a,b)$ denote the frozen $s_0$ cyclic-four Euler value with parameter $m$. For a pair $g=r^as^c$, $h=r^bs^e$, put

\[
A=[a+2c]_4,\qquad B=[b+2e]_4.
\]

Multiplicativity of the sigma Thom class gives the exact reference value

\[
\boxed{E_H^0(g,h)=E_m(a,b)\,E_m(A,B).}
\tag{3}
\]

Equivalently, with $N=2d=24n$,

\[
E_H^0(g,h)=\eta^{-3N}i^{m(ab+AB)}
q^{m(b^2+B^2)/4}
\theta_1((a+b\tau)/4)^d
\theta_1((A+B\tau)/4)^d.
\tag{4}
\]

The scalar expression is interpreted through the frozen cubical Euler recipe, including its zero handling. In particular it is nonzero at $(r,s)$ and at every $(t,h)$.

This construction specifies one reference on the entire subgroup $H$, rather than assigning phases separately to its pairs.

## Simultaneous good block choice

If $m$ is even, both blocks in (3) already carry the good physical cyclic-four normalization. If $m$ is odd, replace both block Spin lifts $s_0$ by $s_1$. Their pulled-back Spin characters are identical:

\[
(-1)^{f_0(a,c)}=(-1)^a=(-1)^{f_1(a,c)}.
\]

They cancel in the orthogonal sum, leaving the same Spin lift on $H$.

More is true than equality of the Spin data. The frozen ratio for one changed block is $(-1)^{a+b+ab}$. Since $A\equiv a$ and $B\equiv b\pmod2$, the product of the two ratios is

\[
(-1)^{a+b+ab+A+B+AB}=1.
\tag{5}
\]

Thus the two constructions have exactly the same Euler values on all pairs. The degree-three detector in the next section shows that they are the same String equivalence class on $H$, not merely two choices with the same Spin restriction.

Consequently $L_H^0$ may always be computed as the product of the two **good** cyclic-four references. Their common parity is $t$, which maps to the square of the generator in both factors. The frozen pointwise comparisons therefore use the same parity shift, and their tensor product gives a compatible local free-fermion centralizer reference. This identifies the local normalization represented by (3); it does not identify it with a previously specified restriction of a global bosonic orbifold system.

## Local torsion and the remaining bit

Integral Künneth gives

\[
H^3(B(C_4\times C_2);\mathbb Z)
\cong\operatorname{Tor}(\mathbb Z/4,\mathbb Z/2)
\cong\mathbb Z/2.
\tag{6}
\]

Its nonzero discrete-torsion class has alternating torus factor

\[
\varepsilon((a,c),(b,e))=(-1)^{ae-bc}.
\tag{7}
\]

For example, the two-cocycle $(-1)^{ae}$ has this alternating ratio. The value at $(r,s)$ is $-1$, whereas its value at $(t,h)$ is always $+1$. Since the reference Euler value at $(r,s)$ is nonzero, this pair detects the two String classes. Equations (5)--(7) prove the claimed equality of String classes for the simultaneous block change.

Every local String lift with this fixed Spin restriction is therefore $L_H^0+\epsilon_H$, with Euler value

\[
E_H^{\epsilon_H}(g,h)
=(-1)^{\epsilon_H(ae-bc)}E_H^0(g,h),
\qquad\epsilon_H\in\mathbb F_2.
\tag{8}
\]

There is no String freedom in any $t$ row. Because $L_H^0$ has the good local normalization, every other String class with this Spin lift has the same vacuum-row values. The residual mixed bit is visible at $(r,s)$ and cannot be determined or changed by a vacuum-row condition.

The quotient $H/\langle t\rangle=C_2^2$ has one discrete-torsion generator. Its inflation to $H$ is exactly (7). Thus the residual mixed bit also has the precise interpretation of local bosonic quotient discrete torsion. This is separate from its already imposed vacuum and cyclic normalizations.

## Exact global constraint left open

Fix a String class $L_G$ on the canonical global Spin bundle and a prescribed coherent physical quotient normalization. Relative to the local reference (3), write the restriction and the prescribed local target as bits $u_H$ and $v_H$. A single global String change $\eta\in H^3(BG;\mathbb Z)$ matches these mixed restrictions exactly when

\[
\boxed{\operatorname{res}_H\eta=u_H+v_H
\quad\text{for every relevant }H\cong C_4\times C_2.}
\tag{9}
\]

Separate local existence proves none of these simultaneous equations. The fact that all $t$ rows already agree also does not solve them.

The [independently established global identification](extraspecial-eight-string-restriction-audit-2026-10-06.md) $H^3(BG;\mathbb Z)\cong\Lambda^2A^*/\langle B\rangle$ now makes (9) the finite affine problem

\[
T(\bar r,\bar s)=u_H+v_H,
\qquad T\in\Lambda^2A^*/\langle B\rangle.
\tag{10}
\]

The quotient by $B$ causes no ambiguity because $B(\bar r,\bar s)=0$ on a commuting image plane. The cohomology calculation does not supply the affine right-hand sides. Binary subgroups and dependent cyclic subgroups retain their frozen local comparisons, but their restrictions would also have to come from the same global choice.

## Boundary

The mixed subgroup, its canonical Spin restriction, one explicit cubical product reference, its good block normalization, and its single torsion bit are determined. The simultaneous block change cancels both the Spin difference and the full String difference. The remaining comparison problem is the coherent affine constraint (9), not an adjustable vacuum row on each subgroup. A separate structural triality route may make this spectral comparison unnecessary for the present family; no further comparison calculation is claimed here.

An independent reader read this complete note and [saved its passing review](extraspecial-eight-mixed-independent-review-2026-10-06.md) of the representation decomposition, canonical Spin matching, product Euler formula, simultaneous Spin and String cancellation, local detector and quotient inflation, and the bounded affine conclusion without correction. The later replacement of the conditional global cohomology statement by its completed proof link changes only the dependency status.
