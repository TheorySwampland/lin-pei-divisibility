# Eight-dimensional extraspecial integral gate

**The decisive first gate passes.** For the faithful eight-dimensional real Pauli representation $R$ of $G=2_+^{1+6}$, put $P=p_1(R)$. Then

\[
\boxed{\operatorname{ord}(P)=2,\qquad
\lambda(6nR)=3nP,\qquad
\lambda(6nR)=0\ \Longleftrightarrow\ n\text{ is even}.}
\tag{1}
\]

In particular, the obstruction vanishes for every $n\equiv2\pmod4$. There are sixty-four Spin lifts of $6nR$; all have positive normalized parity and all have the same class in (1). This is the integral topological first gate requested in [the eight-dimensional prospect](root-extraspecial-eight-next-2026-10-06.md). No subsequent spectral comparison or VOA-extension construction is asserted here.

## Actual Pauli representation

Let

\[
X=\begin{pmatrix}0&1\\1&0\end{pmatrix},
\qquad
Z=\begin{pmatrix}1&0\\0&-1\end{pmatrix},
\qquad R=(\mathbb R^2)^{\otimes3}.
\]

For $x,z\in\mathbb F_2^3$, write

\[
T_{x,z}=X_1^{x_1}X_2^{x_2}X_3^{x_3}
Z_1^{z_1}Z_2^{z_2}Z_3^{z_3}.
\]

The $128$ distinct matrices $\pm T_{x,z}$ form $G$. The multiplication, square, transpose, and commutator formulas are

\[
\begin{aligned}
T_{x,z}T_{x',z'}&=(-1)^{z\cdot x'}T_{x+x',z+z'},\\
T_{x,z}^2&=(-1)^{q(x,z)}I,\qquad q(x,z)=x\cdot z,\\
T_{x,z}^{\mathsf T}&=(-1)^{q(x,z)}T_{x,z},\\
[T_v,T_w]&=(-1)^{B(v,w)}I,
\qquad B((x,z),(x',z'))=x\cdot z'+z\cdot x'.
\end{aligned}
\tag{2}
\]

The form $B$ is nondegenerate. Hence the center and commutator subgroup are both $\langle t\rangle=\{\pm I\}$, and $G/\langle t\rangle=A=\mathbb F_2^6$. The square form is the split quadratic form $q$, giving the plus type. Each displayed generator $X_i$ or $Z_i$ has four negative eigenvalues and determinant one. Thus $R$ is oriented and its complexification $W=R\otimes_{\mathbb R}\mathbb C$ has $c_1(W)=0$.

## Exterior-square decomposition

The four matrices $I,X,Z,XZ$ form a basis of $\operatorname{End}_{\mathbb R}(\mathbb R^2)$. Their tensor products $T_{x,z}$ therefore form a basis of $\operatorname{End}_{\mathbb R}(R)$. Under conjugation by $T_v$, the line spanned by $T_w$ has sign character

\[
\chi_w(v)=(-1)^{B(v,w)}.
\]

The invariant Euclidean inner product identifies $\Lambda^2R$ equivariantly with the skew-symmetric endomorphisms. By the transpose formula in (2), these are precisely the lines with $q(w)=1$. Consequently

\[
\boxed{\Lambda^2R\cong\bigoplus_{q(w)=1}\mathbb R_{\chi_w}.}
\tag{3}
\]

There are $(4^3-2^3)/2=28$ such labels, agreeing with $\dim\Lambda^2R=28$. The identification by $B$ exchanges the two coordinates in each hyperbolic pair; the corresponding form on the character group is still $q=\sum_i x_i z_i$. Thus (3) is exactly the sum of the twenty-eight anisotropic sign characters of $A$, pulled back to $G$.

## Integral second-Chern cancellation

Let $a_1,b_1,a_2,b_2,a_3,b_3\in H^2(BA;\mathbb Z)$ be the first Chern classes of the six coordinate sign characters. They are killed by two. For a label $w=(x,z)$, its line class, after the harmless hyperbolic coordinate exchange above, is

\[
c_w=\sum_i(x_i a_i+z_i b_i).
\]

Let $S=\{w:q(w)=1\}$. We compute the actual integral polynomial

\[
c_2\left(\bigoplus_{w\in S}\mathbb C_{\chi_w}\right)
=\sum_{\{v,w\}\subset S}c_vc_w.
\tag{4}
\]

Each coordinate occurs in exactly sixteen labels of $S$: fixing it to one leaves four other coordinates arbitrary, and its partner is then determined by $q=1$. Two coordinates in the same hyperbolic pair occur together in ten labels, since the remaining split four-space must have $q=0$, with $(4^2+2^2)/2=10$ possibilities. Two coordinates from different hyperbolic pairs occur together in eight labels: for each choice of the remaining hyperbolic pair, their two unfixed partners satisfy one nonzero linear equation and have two solutions.

It follows that the coefficient of a coordinate square in (4) is

\[
\binom{16}{2}=120.
\]

For two distinct coordinates the mixed coefficient is the number of ordered incidences in two distinct labels. It is therefore

\[
16\cdot16-10=246
\quad\text{or}\quad
16\cdot16-8=248,
\]

according as the coordinates are paired or unpaired. Every coefficient is even. Every quadratic monomial in the $a_i,b_i$ is killed by two. Thus the expression (4) vanishes in integral cohomology already on $BA$, and in particular after inflation to $BG$:

\[
\boxed{c_2(\Lambda^2W)=0\in H^4(BG;\mathbb Z).}
\tag{5}
\]

This is stronger than merely observing that the exterior square splits into sign lines. It retains the integral products and proves their cancellation, rather than concluding only that (5) is two-torsion.

For a complex rank-eight bundle the splitting principle gives the integral identity

\[
c_2(\Lambda^2W)=6c_2(W)+21c_1(W)^2.
\tag{6}
\]

Indeed, the exterior-square roots are $u_i+u_j$; their sum is $7c_1(W)$ and their sum of squares is $7c_1(W)^2-12c_2(W)$. The second elementary symmetric polynomial gives (6). Since $c_1(W)=0$, equation (5) implies $6c_2(W)=0$, or $6P=0$.

Positive-degree integral cohomology of $G$ is annihilated by $|G|=128$, by restriction to the trivial subgroup followed by transfer. Hence $128P=0$. Bézout's identity $2=43\cdot6-2\cdot128$ now proves the global bound

\[
\boxed{2P=0.}
\tag{7}
\]

There is also an independent representation-ring check of the last reduction. The group has exponent four, and $W$ is the complexification of a real representation. Thus its character satisfies $\chi_W(g^3)=\chi_W(g^{-1})=\chi_W(g)$, giving $\psi^3W=W$. The integral splitting-principle identity $c_2(\psi^3W)=9c_2(W)$ proves $8P=0$. Combined with $6P=0$, this again gives $2P=0$ without a group-cohomology exponent calculation.

## Exactness on a quaternion subgroup

Consider the two actual matrices

\[
i=X_1Z_1,
\qquad j=Z_1X_2Z_2.
\]

They satisfy $i^2=j^2=-I$ and $ij=-ji$, so they generate a quaternion subgroup $Q\cong Q_8$ with central element $t=-I$. The real algebra they generate is $\mathbb H$. Hence the eight-dimensional real module restricts to two copies of its defining quaternionic module, without a one-dimensional summand:

\[
R|_Q\cong\mathbb H\oplus\mathbb H.
\]

If $U$ denotes the defining complex two-dimensional representation of $Q_8$, then $\mathbb H\otimes\mathbb C\cong U\oplus U$. Consequently

\[
P|_{BQ}=-4c_2(U).
\tag{8}
\]

The defining quaternion action is free on $S^3$. Its integral sphere-bundle Gysin sequence identifies this particular $c_2(U)$ with a generator of $H^4(BQ_8;\mathbb Z)=\mathbb Z/8$: integration from $H^3(S^3/Q_8;\mathbb Z)$ to $H^0(BQ_8;\mathbb Z)$ is multiplication by the covering degree eight. Thus (8) is nonzero of exact order two. Together with the global cancellation (7), this proves $\operatorname{ord}(P)=2$. Restriction supplies only the lower bound; it is not used as a detection claim for global vanishing.

## Spin lift and precise String range

The determinant-one representation $W=R\otimes\mathbb C$ has underlying real representation $2R$. The complex and two-block real orientations agree: interleaving the two real bases makes $8\cdot7/2=28$ transpositions. Its canonical special-unitary Spin lift therefore gives the exact integral identity

\[
\lambda(2R)=-c_2(W)=P.
\]

Taking $3n$ such complexified blocks yields the proposed Spin lift of $6nR$ and

\[
\lambda(6nR)=3nP.
\tag{9}
\]

This formula comes from the actual special-unitary lift; it does not divide a torsion class by two inside $H^4(BG;\mathbb Z)$.

The complex dimension of $W^{\oplus3n}$ is $24n$, and $t$ acts as $-I$ on it. The determinant-one half-turn correction is $(-1)^{12n}=1$, so its Spin image is the positive Clifford volume of the ordered real representation. Once this lift exists, all lifts form a torsor under

\[
\operatorname{Hom}(G,C_2)
=\operatorname{Hom}(A,C_2)\cong C_2^6.
\]

Every character kills the commutator $t$, so all sixty-four lifts have the same positive parity. Central Spin-character twisting also preserves $\lambda$, by the previously verified universal identity: in degree four, central multiplication has no mixed term on $B\operatorname{Spin}\times BC_2$, and $\lambda$ restricts to zero on the central kernel through the weight-two Spin circle.

Since $P$ has exact order two, equation (9) is zero exactly when $n$ is even. Thus every normalized Spin lift is String-admissible for every even $n$, including $n\equiv2\pmod4$, and none is String-admissible for odd $n$. For a fixed admissible Spin lift, the equivalence classes of String trivializations form a torsor under $H^3(BG;\mathbb Z)$; no uniqueness claim is made here.

## Independent check and boundary

Two reused readers independently obtained the Pauli exterior-square decomposition, the counts $16,10,8$, the vanishing integral second-Chern polynomial, and the exact quaternion lower bound. One also obtained the Adams-operation check of (7), recorded in its [saved integral-obstruction proof](modular-extraspecial-eight-integral-obstruction-2026-10-06.md). The supervising reader independently found the same polynomial cancellation.

The author read this entire saved file and passed it. The finite-group reader then independently read the complete saved file and returned **PASS with no correction**, explicitly checking the global integral cancellation, both annihilator arguments, the quaternion lower bound, the oriented special-unitary lift, all sixty-four parity-normalized choices, and the exact even-$n$ String range. The author also read and passed the full saved integral-obstruction companion. The requested first gate is complete.

A distinct [half-spin proof](modular-extraspecial-eight-spinor-integral-gate-2026-10-06.md) constructs an actual positive-parity lift of $R$ itself to $\operatorname{Spin}(8)$. The half-spin representation on which parity acts trivially factors through $A$, while the universal integral identity $c_2(S^+)=-p_1(R)$ gives $2P=0$. Its entire saved proof was independently read here and passed, including the common Clifford commutator sign and the torsion-free universal degree-four argument. Thus the crucial upper bound has both the exterior-square proof above and a separate half-spin proof.

The half-spin proof also passed a separate entire-file review, saved in [the half-spin integral gate review](modular-extraspecial-eight-spinor-integral-review-2026-10-06.md). That reviewer checked the explicit Clifford lift independently, including all generator squares and pair commutators, and the integral identity before pullback. Both first-gate proofs and their completed review records are frozen.

The result decides the requested topological first gate positively at $n\equiv2\pmod4$. It does not identify the full bosonic quotient anomaly, construct an orbifold extension, or choose compatible String normalizations on the later mixed abelian subgroups.
