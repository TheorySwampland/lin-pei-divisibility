# Extraspecial String-choice restriction

**PASS for the bounded cohomological gate.** Let $G=2_+^{1+6}$ be the real Pauli group from [the first integral gate](modular-extraspecial-eight-integral-audit-2026-10-06.md), with central parity $t$, quotient $\pi:G\to A=\mathbb F_2^6$, and nondegenerate commutator form

\[
B((a,b),(c,d))=a\cdot d+b\cdot c.
\]

Then inflation identifies the complete String-choice group as

\[
\boxed{
H^3(BG;\mathbb Z)\cong H^2(G;U(1))
\cong\frac{\operatorname{Alt}^2(A;\mathbb F_2)}{\langle B\rangle}
\cong(\mathbb Z/2)^{14}.
}
\tag{1}
\]

Every global class has trivial discrete-torsion factor on every parity pair:

\[
\boxed{\epsilon(t,g)=1\quad\text{for every }g\in G.}
\tag{2}
\]

Thus global String changes cannot tune the vacuum signs at these pairs. The result determines the relative freedom and its exact restriction image. It does not calculate the absolute phases of a reference String class or establish a physical comparison.

## Central lift in an arbitrary extension

Represent an arbitrary class of $H^2(G;U(1))$ by a central extension

\[
1\longrightarrow U(1)\longrightarrow\widetilde G\longrightarrow G\longrightarrow1.
\]

Choose lifts $\widetilde X_i,\widetilde Z_i$ of the six Pauli generators and a lift $T$ of $t$. Fix $i$ and choose $j\ne i$. Since $X_i$ commutes in $G$ with $X_j$ and $Z_j$, its chosen lift commutes with their chosen lifts up to scalars in the central kernel. Conjugation by $\widetilde X_i$ therefore fixes the commutator $[\widetilde X_j,\widetilde Z_j]$. That commutator projects to $t$ and so is a scalar multiple of $T$. Thus $\widetilde X_i$ commutes with $T$. The same argument works for $\widetilde Z_i$.

These six lifts and the central kernel generate $\widetilde G$, so $T$ is central. In particular, the commutator of a lift of $t$ with a lift of any $g$ is one. This is exactly (2), and is independent of cocycle representatives.

The coordinate-free obstruction gives the same conclusion. For any initially chosen lift $T$, commutators $[T,\widetilde g]$ lie in the central kernel; because $T^2$ lies there, they are signs and define a linear character $\chi:A\to\mathbb F_2$. Triple commutators are central. The class-three commutator identity gives

\[
\chi(u)B(v,w)+\chi(v)B(w,u)+\chi(w)B(u,v)=0.
\tag{3}
\]

This is $\chi\wedge B=0$. If $\chi\ne0$, its kernel has dimension five and cannot be totally isotropic in the symplectic six-space. Choose $v,w$ in that kernel with $B(v,w)=1$, and $u$ with $\chi(u)=1$. Equation (3) gives a contradiction. The direct Pauli argument above avoids any convention issue in writing this commutator identity.

## Descent and inflation

Because $T$ is central and $T^2\in U(1)$, rescale it so that $T^2=1$. This is possible because every element of $U(1)$ has a square root. The subgroup $\langle T\rangle$ intersects the kernel $U(1)$ trivially, since $T$ projects to the nonidentity element $t$. Hence

\[
\widetilde G/\langle T\rangle
\]

is a central $U(1)$ extension of $A$. Its pullback along $\pi$ is the original extension. Explicitly, the map $e\mapsto(\overline e,[e])$ from $\widetilde G$ to this pullback is injective and surjective, using $\langle T\rangle\cap U(1)=1$ and adjustment by central scalars. Thus inflation

\[
H^2(A;U(1))\longrightarrow H^2(G;U(1))
\tag{4}
\]

is surjective.

For an elementary abelian group $A$, the commutator bicharacter identifies $H^2(A;U(1))$ with $\operatorname{Alt}^2(A;\mathbb F_2)$: the symmetric extension part vanishes because $U(1)$ is divisible, and every alternating form has the explicit bilinear representative below. Its dimension here is $\binom62=15$.

To compute the kernel of (4) without a detection assumption, suppose the class belonging to an alternating form $C$ inflates to zero. Its commutator must vanish on every commuting pair in $G$, so

\[
C(v,w)=0\quad\text{whenever}\quad B(v,w)=0.
\tag{5}
\]

For every nonzero $v$, the functional $C(v,-)$ therefore vanishes on the kernel of the nonzero functional $B(v,-)$. Hence $C(v,-)=\lambda_v B(v,-)$ with $\lambda_v\in\mathbb F_2$. If $v,w$ are independent, bilinearity and the independence of $B(v,-),B(w,-)$ applied to $v+w$ show that $\lambda_v=\lambda_w=\lambda_{v+w}$. Thus all nonzero $v$ have the same scalar, and $C=0$ or $C=B$.

The form $B$ really is in the kernel, by the explicit cochain in the next paragraph. Therefore the kernel is exactly $\langle B\rangle$, proving the second isomorphism in (1). The first follows naturally from $0\to\mathbb Z\to\mathbb R\to U(1)\to0$ and positive-degree real cohomology vanishing for finite groups.

This also agrees with the independent primary result [Hatui--Vermani--Yadav, Theorem A and Corollary 1.1](https://arxiv.org/pdf/1711.05933): their central-product inflation theorem applies by splitting the three Pauli factors into two central-product factors, and their extraspecial multiplier formula gives rank $2\cdot3^2-3-1=14$.

## Explicit global cocycle

Order the quotient coordinates as $(a_1,a_2,a_3,b_1,b_2,b_3)$. For $C\in\operatorname{Alt}^2(A;\mathbb F_2)$, write $c_{ij}=C(e_i,e_j)$ for $i<j$ and define

\[
L_C(v,w)=\sum_{i<j}c_{ij}v_jw_i,
\qquad
\beta_C(g,h)=(-1)^{L_C(\pi g,\pi h)}.
\tag{6}
\]

The function $L_C$ is bilinear, so (6) is a normalized two-cocycle. For a commuting pair its factor is

\[
\boxed{\epsilon_C(g,h)=(-1)^{C(\pi g,\pi h)}.}
\tag{7}
\]

In particular, $\pi(t)=0$ proves (2) directly in these representatives. The phase in (7) depends only on the cohomology class, since coboundaries are symmetric on commuting pairs.

Use coordinates $g=(\varepsilon,a,b)$ for $g=(-1)^\varepsilon T_{a,b}$. The group law is

\[
(\varepsilon,a,b)(\varepsilon',c,d)
=(\varepsilon+\varepsilon'+b\cdot c,a+c,b+d).
\]

For $C=B$, equation (6) is $\beta_B(g,h)=(-1)^{b\cdot c}$. It is the coboundary of the one-cochain $f(\varepsilon,a,b)=(-1)^\varepsilon$. This is the explicit relation identifying $C$ and $C+B$ in (1). It is also the transgression of the nontrivial central character of $\langle t\rangle$.

## Restriction to a commuting subgroup

Let $g,h$ commute and put

\[
U=\operatorname{span}_{\mathbb F_2}\{\pi g,\pi h\},
\qquad H=\langle t,g,h\rangle=\pi^{-1}(U).
\]

Then $d=\dim U\le2$ and $B|_U=0$. The quadratic square function $q$ is linear on $U$. If $q|_U=0$, then $H\cong C_2^{d+1}$. If $q|_U\ne0$, then $H\cong C_4\times C_2^{d-1}$, with parity the square of an order-four generator.

Restriction of (6) is the inflation of $C|_U$. Every alternating form on $U$ extends to one on $A$, and adding $B$ changes nothing on $U$. The resulting exact image is:

| Quotient dimension and square type | Subgroup $H$ | $H^3(BH;\mathbb Z)$ | Image of global restriction |
| --- | --- | --- | --- |
| $d=0$ | $C_2$ | $0$ | $0$ |
| $d=1$, $q|_U=0$ | $C_2^2$ | $C_2$ | $0$ |
| $d=1$, $q|_U\ne0$ | $C_4$ | $0$ | $0$ |
| $d=2$, $q|_U=0$ | $C_2^3$ | $C_2^3$ | The one-dimensional subspace annihilating every pair with $t$ |
| $d=2$, $q|_U\ne0$ | $C_4\times C_2$ | $C_2$ | All of $C_2$ |

For the elementary abelian rank-three case, an alternating form on $H$ has three bits. Requiring $t$ in its radical sets two of them to zero, leaving the bit on a pair lifting a basis of $U$. For $C_4\times C_2$, its alternating bicharacter is determined by the sign on an order-four generator and an independent involution. It is automatically trivial on parity, the square of the order-four generator. Pullback from $U$ realizes either possible sign. These observations prove every entry in the table directly.

In particular, a local nonzero String change on $\langle t,g\rangle\cong C_2^2$ is unavailable globally. There is no analogue here of the dihedral global change that flipped binary parity signs.

## Joint image and an affine criterion

The local changes on different commuting subgroups are not independent. They must be restrictions of one alternating form $C$ on $A$, taken modulo $B$. Their joint restriction is injective: vanishing on every such subgroup implies (5), whose only solutions are $C=0,B$.

Fix one global Spin lift with vanishing String obstruction, and one reference global String class $\ell_0$. For each commuting subgroup $H$, suppose a local equivalence class $L_H$ is prescribed for that same restricted Spin bundle. Its difference from $\ell_0|_H$ is a class

\[
d_H\in H^3(BH;\mathbb Z)\cong H^2(H;U(1)),
\]

which is described by an alternating bicharacter $(-1)^{D_H(x,y)}$ on the abelian group $H$. There is a global String class realizing all the prescribed local classes if and only if the following simultaneous linear conditions hold:

* For every $H$ and every $x\in H$, $D_H(t,x)=0$.
* There are fifteen coefficients $c_{ij}\in\mathbb F_2$ such that, for every chosen commuting pair $g,h$ whose quotient vectors span $U$,

    \[
    D_H(g,h)=\sum_{i<j}c_{ij}
    \bigl((\pi g)_i(\pi h)_j+(\pi g)_j(\pi h)_i\bigr).
    \tag{8}
    \]

These are exact conditions on equivalence classes, not conditions on selected representative-level identifications. The first line forces each local difference into the restriction-image subspace in the table. The second line is the joint extension condition for the remaining plane bits. Every row in (8) annihilates the coefficient vector of $B$, since the pair commutes. Solutions are considered modulo that vector. If all the indicated subgroups are included, the resulting global equivalence class is unique whenever it exists, by joint injectivity. For a smaller selected collection, its remaining kernel measures any residual ambiguity.

The criterion is affine because the $D_H$ are differences from $\ell_0$. Choosing another global reference changes them by restrictions of one global $C$, leaving solvability invariant. Arbitrarily chosen independent local origins need not have zero offset.

For concreteness, fourteen totally singular quotient planes already determine a global class. Choose a hyperbolic basis $e_1,f_1,e_2,f_2,e_3,f_3$ for $q$, with $q(e_i)=q(f_i)=0$ and $B(e_i,f_j)=\delta_{ij}$, for example the Pauli coordinate basis. The twelve pairs of distinct basis vectors other than $(e_i,f_i)$ determine all off-pair coefficients. Add the two commuting pairs

\[
(e_1+e_2,f_1+f_2),
\qquad(e_1+e_3,f_1+f_3).
\tag{9}
\]

After subtracting the already known off-pair coefficients, their values determine $C(e_1,f_1)+C(e_2,f_2)$ and $C(e_1,f_1)+C(e_3,f_3)$. The remaining simultaneous shift is exactly addition of $B$. All vectors in the fourteen selected pairs have $q=0$ and are mutually orthogonal within each pair, so their full inverse images are elementary abelian rank-three subgroups. This gives an explicit rank-fourteen system without relying on a large cohomology calculation.

## Phase consequence and scope

For the even-$n$ canonical Spin family, existence of a global reference String class is already supplied by the frozen first gate. Under the established relative String-change law, equation (2) says that every normalized Euler phase on a pair $(t,g)$ is the same for all global String choices. If any prescribed local vacuum normalization differs there, no class in (1) can correct it. If these vacuum phases already match, the remaining plane phases can be adjusted only according to the single alternating-form system (8).

This is a constraint, not an absolute-normalization theorem. The present calculation does not evaluate any initial vacuum phase, infer matching from independent local framed existence, or promote the mixed $C_4\times C_2$ restriction to a spectral/physical comparison. It also does not revisit the completed Pontryagin-order or quotient-anomaly gates.

## Independent check

A reused independent reader derived the same central-lift argument, inflation quotient, exact restriction table, and joint injectivity. It checked the primary central-product theorem separately. Independent finite enumerations found $315$ isotropic quotient planes, of which $105$ are totally singular and $210$ have nonzero restricted square function; their alternating-form evaluation matrix has rank fourteen. The fourteen explicit pairs in (9) and the preceding basis-pair list also have rank fourteen. Two complete saved-file readers passed the proof and affine scope, each noting the same basis qualification in the fourteen-plane construction: the basis must be hyperbolic for $q$, not merely symplectic for $B$. That qualification is now explicit above. No mathematical change to the cohomological result or restriction image was required.
