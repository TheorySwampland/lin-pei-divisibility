# Sixteen-dimensional extraspecial Spin and current audit

Reviewer: pfaffian_bridge. Date: 2026-10-06. **Result: PASS for the corrected complete constituent** [clifford-extraspecial-sixteen-spin-current-gate-2026-10-06.md](clifford-extraspecial-sixteen-spin-current-gate-2026-10-06.md). The single-block Clifford presentation, positive global parity, uniform quarter-angle branch, both half-angle branches, and fixed current normalization all pass. The current level is $16$ for $n\ge2$; at $n=1$ its standard $A_1$ level is $32$.

This audit concerns the actual Spin/GSO and current gate. It makes no extension, spectral-comparison, or conformal-frame assertion.

## Ordered Clifford relation

Use the increasing integer order $u_1+2u_2+4u_3+8u_4$ on $\mathbb F_2^4$ and Clifford generators satisfying $e_u^2=-1$. For a fixed factor $i$, write its eight pairs as $(a_j,b_j)$, with $a_j$ having $i$th bit zero and $b_j=a_j+e_i$, ordered by $a_j$. Put

\[
f_j=\frac{e_{a_j}-e_{b_j}}{\sqrt2},
\qquad
g_j=\frac{e_{a_j}+e_{b_j}}{\sqrt2},
\qquad
x_i=\prod_j f_j,\quad z_i=\prod_j e_{b_j}.
\]

Both products are volumes of eight-dimensional negative eigenspaces, so

\[
x_i^2=z_i^2=(-1)^{8\cdot9/2}=1.
\]

For distinct factors, the projected involutions commute and have common negative eigenspace of dimension four. Counting Clifford anticommutations gives the volume-commutator sign $(-1)^{8\cdot8-4}=+1$. This checks each different-factor $XX$, $ZZ$, and $XZ$ relation.

For the same factor, $z_i f_jz_i^{-1}=g_j$. Since $x_i^{-1}=x_i$ and $z_i^{-1}=z_i$,

\[
[x_i,z_i]
=\left(\prod_j f_j\right)\left(\prod_j g_j\right)
=\prod_j f_jg_j
=\prod_j e_{a_j}e_{b_j}.
\]

The reordering into pairs has sign $(-1)^{28}=+1$. The paired order of the sixteen real basis vectors has respectively $0,4,12,28$ inversions for the four tensor positions, so its sign is positive in every case. Therefore

\[
\boxed{[x_i,z_i]=+\omega_{16}.}
\tag{1}
\]

The same calculation, using $f_je_{b_j}=(1+e_{a_j}e_{b_j})/\sqrt2$, gives

\[
x_i z_i
=\prod_j\exp\!\left(\frac{\pi}{4}e_{a_j}e_{b_j}\right).
\tag{2}
\]

This is the positive quarter-angle lift in an oriented basis, and its square is $\omega_{16}$. These exact relations prove a group homomorphism from the real Pauli extraspecial group into $\operatorname{Spin}(16)$, sending $t$ to $\omega_{16}$. Its projection is faithful, so the homomorphism itself is faithful.

## All word signs

The signs for arbitrary anisotropic labels require more than the four checks in (2). The positive hyperplane orientation argument in the constituent supplies the missing global step and is correct.

For $z\ne0$, define

\[
I_z=\{u:z\cdot u=1\},
\qquad D_z=\prod_{u\in I_z}^{\rm increasing}e_u.
\]

Solving the constraint for the least significant nonzero coordinate of $z$ gives an affine parametrization of $I_z$ by three free coordinates, preserving their increasing order. The solved coordinate depends only on more significant coordinates. Every affine map between such hyperplanes therefore induces a permutation in $\operatorname{AGL}(3,2)$ under these parametrizations. All such permutations are even: translations have four transpositions, and generating linear transvections have two.

The permutation $P_A:e_u\mapsto e_{Au}$ for $A\in GL(4,2)$ is also even, since its generating transvections have four transpositions on sixteen points. It has a Spin lift, and the preceding orientation calculation gives

\[
\operatorname{Ad}(P_A)D_z=D_{A^{-T}z}
\tag{3}
\]

with no scalar sign. This reduces products for two distinct nonzero labels to the first two coordinate labels. With the stated integer order, the relevant negative sets are

\[
I_{e_1}=\{1,3,5,7,9,11,13,15\},
\quad
I_{e_2}=\{2,3,6,7,10,11,14,15\}.
\]

The first product has $28$ cross inversions and four repeated Clifford generators. Its sign is $(-1)^{28+4}=+1$. Equal labels square to one. Hence

\[
D_zD_{z'}=D_{z+z'}.
\tag{4}
\]

Let $H$ be the normalized Walsh matrix $H_{u,v}=(-1)^{u\cdot v}/4$. Its determinant is positive, as is the determinant of the normalized three-variable Walsh matrix induced on each negative eigenspace. Thus $C_x=\operatorname{Ad}(H)D_x$ has $C_{e_i}=x_i$ with exactly the original orientation. Equation (4) makes $C_x$ the product of the indicated $X$ lifts. The identity $P_AH=HP_{A^{-T}}$ gives

\[
\operatorname{Ad}(P_A)(C_xD_z)
=C_{Ax}D_{A^{-T}z}.
\tag{5}
\]

This is an identity of Spin elements: scalar choices for lifts of conjugating matrices do not affect conjugation.

For $x\cdot z=1$, choose a basis consisting of $x$ and a basis of $\ker z$, and send it to the coordinate basis. Then $Ax=e_1$ and $A^{-T}z=e_1$. Equation (5) conjugates the entire canonical word to $x_1z_1$. By (2), **all $120$ anisotropic words have the positive quarter-angle branch**.

## Exact check

The accompanying [integer checker](clifford-extraspecial-sixteen-spin-check-2026-10-06.py) was read in full and independently run with:

    uv run python research/lin-pei-divisibility/msg/clifford-extraspecial-sixteen-spin-check-2026-10-06.py

It passed all fifteen nontrivial diagonal word orientations, all $120$ positive anisotropic Walsh minors, and all $105$ zero minors for nonzero orthogonal label pairs.

The check tests the actual Spin sign. The Clifford scalar part of $C_xD_z$ is the normalized Walsh minor, since an ordered degree-eight monomial squares to $+1$. The unnormalized anisotropic determinant $4096$ becomes $4096/4^8=1/16$, the positive eight-plane quarter coefficient. A scalar-kernel modification would reverse that sign. The determinant routine uses exact Bareiss division and tracks row-pivot signs; no floating-point determinant or sign approximation is used.

## Repeated lift and GSO action

The $3n$ copies of the single-block lift lie in mutually commuting even Clifford subalgebras. Their product is a homomorphism and sends parity to

\[
\prod_{b=1}^{3n}\omega_{16}^{(b)}
=\omega_{48n}.
\tag{6}
\]

This introduces no factor $(-1)^{3n}$. The block volumes multiply in the fixed global order, and their even degrees commute. In complex fermion rank $24n$, divisible by eight, the raw global volume has the positive chirality selected by $D_{24n}^+$.

Since $[G,G]=\langle t\rangle$ and $G/\langle t\rangle=C_2^8$, all lifts relative to the reference are indexed by the $256$ characters:

\[
s_\ell(g)=(-1)^{\ell(\bar g)}s_0(g).
\]

There are exactly $256$ lifts in total. Every character kills $t$, so all retain (6). The actual current action of Spin on $V_{D_{24n}^+}$ has kernel $\{1,\omega_{48n}\}$, with scalar $-1$ acting as the quantum involution $\tau$. Thus these give actual faithful labeled quotient actions of $C_2^8$. The only orthogonal scalars in the faithful Pauli image are $1,t$, which verifies quotient faithfulness.

## Cyclic branch

Repeating the oriented quarter chart from (5) gives exactly $a=(1/4)^{24n}$. The scalar Spin modification changes it to $a+e_j$. The frozen lattice minimum calculation gives

\[
\rho_\ell(v)=\frac{3n+\ell(v)}4,
\qquad
\operatorname{type}_\ell(v)=n+\ell(v)\pmod2
\quad(q(v)=1).
\tag{7}
\]

There is no change of reference branch when $n$ is odd.

For a nonzero singular label, the representative has positive and negative real eigenspaces both of dimension $24n$. Its actual Spin lift is one of the two orientations of the negative volume. Orient that eigenspace to agree with the actual lift, and then orient its positive complement so that the total chart is oriented. This gives an actual Spin conjugacy to

\[
b=(0^{12n},(1/2)^{12n}).
\]

It does not assume a global special-unitary pairing of the odd number $3n$ of real blocks. Reversing one real axis in each eigenspace preserves total orientation and negates the negative volume, so the two scalar Spin signs are conjugate. Their parameters are $b$ and $b+e_j$, and their exact twisted minimum is $3n/2$: half the coordinates are half-integral, and adjusting one such sign supplies either required old-lattice parity without changing the norm. Both singular branches have type zero.

Thus the actual cyclic-type function is $(n+\ell(v))q(v)$, with no full anomaly inference made here.

## Current normalization

The sixteen joint eigenspaces of all $Z_i$ are individual real lines. A commuting endomorphism is diagonal there, and the $X_i$ translations force all entries equal. Hence $\operatorname{End}_G(R)=\mathbb R$. With $3n$ copies and the product Euclidean form,

\[
\mathfrak{so}(48n)^G
=I_{16}\otimes\mathfrak{so}(3n).
\tag{8}
\]

The seed spinor summand begins at weight $3n>1$, so it contributes no current. Equation (8), after complexification, is the full weight-one Lie algebra of the actual fixed VOA.

For $3n\ge6$, the orthogonal basic form with long-root squared length two is $\frac12\operatorname{Tr}_{3n}$. Its ambient level-one pullback is

\[
\frac12\operatorname{Tr}_{48n}(I_{16}\otimes XY)
=16\left(\frac12\operatorname{Tr}_{3n}(XY)\right).
\]

This gives $D_{3n/2,16}$ for even $n$ and $B_{(3n-1)/2,16}$ for odd $n\ge3$.

At $n=1$, the standard $A_1$ basic form is $\frac14\operatorname{Tr}_3$. Its coroot has eigenvalues $2,0,-2$ in the adjoint three-space, giving trace of its square eight and normalized squared length two. The ambient restriction is therefore $32$ times this basic form. The correct smallest case is $A_{1,32}$. For all $n$, the fixed current dimension is $3n(3n-1)/2$.

## Whole-file verdict

The complete constituent and its exact checker were read, and the corrected hyperplane calculation $28+4$ was read back. All actual Spin, parity, quarter and half chart, quotient-action, and current assertions pass. The constituent correctly excludes extension existence, spectral comparison, and a conclusion about conformal frames.
