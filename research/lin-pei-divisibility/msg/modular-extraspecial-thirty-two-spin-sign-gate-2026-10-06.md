# Actual Spin sign and current gate for the real thirty-two-dimensional Pauli family

Let $R=(\mathbb R^2)^{\otimes5}$ be the real Pauli representation of $G=2_+^{1+10}$, with $t=-I_{32}$ and $A=G/\langle t\rangle=C_2^{10}$. For positive even $n$, put $k=3n/2$, so $kR$ has real dimension $48n$.

**The actual Spin and sign gate passes.** A specified block lift sends $t$ to $+\omega_{32}$, and its $k$-fold direct sum sends $t$ to $+\omega_{48n}$ even when $k$ is odd. All $1024$ Spin choices retain this parity. Every one of the $496$ anisotropic canonical words has the positive sixteen-plane quarter branch in a block. The fixed current algebra is $\mathfrak{so}(k)$ at normalized level $32$ for $k\ge6$; at $n=2$, it is $A_1$ at level $64$.

The scope is the bounded actual lift, its complete canonical quarter signs, comparison with paired special-unitary lifting, and the fixed current. No integral String class, quotient-anomaly calculation, extension existence, or sigma comparison is undertaken.

## Ordered lift

Index the orthonormal basis by $u\in\mathbb F_2^5$ in increasing order of $u_1+2u_2+4u_3+8u_4+16u_5$. Use $e_u^2=-1$ and positive volume $\omega_{32}=e_0e_1\cdots e_{31}$. The real generators act by

\[
X_i e_u=e_{u+\varepsilon_i},\qquad Z_i e_u=(-1)^{u_i}e_u.
\]

Both have sixteen negative eigenvalues. Define, with increasing index order,

\[
\widehat Z_i=\prod_{u_i=1}e_u,\qquad
\widehat X_i=\prod_{u_i=0}\frac{e_u-e_{u+\varepsilon_i}}{\sqrt2}.
\tag{1}
\]

These are their negative-eigenspace volumes, so they project to the stated generators. Each squares to $(-1)^{16\cdot17/2}=1$. For two generators from distinct tensor positions, the projected involutions commute and the common negative eigenspace has dimension $32/4=8$. Conjugating one negative-space volume by the other multiplies it by the determinant on that negative space, namely $(-1)^8=1$. All required distinct-factor commutators are therefore one.

For the same tensor position, interleaving the sixteen negative eigenvectors with their sixteen partner vectors has sign $(-1)^{\binom{16}{2}}=1$. Since

\[
\frac{e_u-e_{u+\varepsilon_i}}{\sqrt2}\,e_{u+\varepsilon_i}
=\frac{1+e_ue_{u+\varepsilon_i}}{\sqrt2},
\]

one obtains the exact identity

\[
\widehat X_i\widehat Z_i
=\prod_{u_i=0}\frac{1+e_ue_{u+\varepsilon_i}}{\sqrt2}.
\tag{2}
\]

The paired order $(u,u+\varepsilon_i)$ differs from the fixed coordinate order by

\[
2^{5-i}\binom{2^{i-1}}2
=8(2^{i-1}-1)
\]

inversions. For $i=1,\ldots,5$ these are $0,8,24,56,120$, all even. Thus (2) is a product of sixteen positive quarter rotations in an oriented real chart, and its square is exactly $+\omega_{32}$. Since both factors square to one, this is also their commutator.

All defining relations of $G$ consequently hold, giving an actual homomorphism

\[
s_R:G\longrightarrow\operatorname{Spin}(32),
\qquad s_R(t)=+\omega_{32}.
\tag{3}
\]

Reversing the tensor-bit order to use lexicographic indexing changes neither conclusion nor generator lift. Such coordinate permutations are even on the thirty-two points. On each sixteen-element index set in (1), they induce a permutation of four free binary coordinates; a coordinate interchange there has four transpositions and is again even.

## Positive hyperplane volume

For $z\ne0$ in $\mathbb F_2^5$, write

\[
I_z=\{u:z\cdot u=1\},\qquad
D_z=\prod_{u\in I_z}^{\mathrm{increasing}}e_u,
\qquad D_0=1.
\]

These ordered hyperplanes have compatible positive orientations under every binary linear coordinate change. To prove this directly, solve $z\cdot u=1$ for the least significant coordinate at which $z$ is nonzero. That coordinate depends only on higher coordinates, so the resulting affine parametrization by four free bits preserves the increasing order. An affine bijection between two hyperplanes therefore induces an affine permutation of $\mathbb F_2^4$ relative to these ordered parametrizations.

Every such permutation is even. A nonzero translation has eight transpositions; a linear transvection has four. Transvections generate $GL(4,2)$, so translations and transvections prove the assertion for $\operatorname{AGL}(4,2)$.

Let $P_Me_u=e_{Mu}$ for $M\in GL(5,2)$. The permutation $P_M$ is itself even because a linear transvection on thirty-two points has eight transpositions. It is thus in $SO(32)$ and has a Spin lift. The hyperplane orientation calculation gives

\[
P_MD_zP_M^{-1}=D_{M^{-T}z},
\tag{4}
\]

where the conjugation is the induced Clifford action, equivalently conjugation by either Spin lift of $P_M$.

The volumes also obey the exact multiplication law

\[
D_zD_{z'}=D_{z+z'}.
\tag{5}
\]

The equal-label case follows from the square of a sixteen-dimensional volume. For distinct nonzero labels, (4) reduces the calculation to $z=\varepsilon_1$, $z'=\varepsilon_2$. Their two ordered index sets have $120$ cross inversions and intersection size eight. The Clifford product sign is $(-1)^{120+8}=1$, and the remaining ordered set is their symmetric difference. This proves (5) for all labels. In particular $D_z=\prod_i\widehat Z_i^{z_i}$ with no sign omitted.

## One global quarter reference

Let $H$ be the normalized real Walsh matrix

\[
H_{u,v}=\frac{(-1)^{u\cdot v}}{\sqrt{32}}.
\]

Its determinant is $(-1)^{5\cdot16}=1$. The columns $He_v$ with $v_i=1$ express the negative eigenspace of $X_i$ in the negative basis used in (1); their coefficient matrix is the normalized four-variable Walsh matrix. That matrix has determinant $(-1)^{4\cdot8}=1$. Consequently Walsh conjugation identifies the actual specified lifts, not only their orthogonal images:

\[
C_x:=HD_xH^{-1}=\prod_i\widehat X_i^{x_i}.
\]

The complete canonical word formula is therefore

\[
\boxed{s_R(t^eX^xZ^z)=\omega_{32}^{e}C_xD_z.}
\tag{6}
\]

All conjugations here may be taken in the Clifford algebra using either Spin lift of the displayed orthogonal change of basis; its scalar ambiguity has no effect.

The Walsh identity $P_MH=HP_{M^{-T}}$ and (4) imply

\[
P_MC_xP_M^{-1}=C_{Mx},\qquad
P_M(C_xD_z)P_M^{-1}=C_{Mx}D_{M^{-T}z}.
\tag{7}
\]

Suppose $q(x,z)=x\cdot z=1$. A basis consisting of $x$ followed by a basis of $\ker z$ gives an $M$ with $Mx=\varepsilon_1$ and $M^{-T}z=\varepsilon_1$. Hence (7) conjugates the actual Spin word to $\widehat X_1\widehat Z_1$, the positive sixteen-plane word (2). There are exactly $31\cdot16=496$ such labels, and this argument proves the sign for all of them without enumeration or independent local choices.

The scalar part of every such canonical word is consequently

\[
\operatorname{Scal}(C_xD_z)=\left(\cos\frac\pi4\right)^{16}
=\frac1{256}>0.
\tag{8}
\]

This also gives an exact determinant identity for the unnormalized Walsh matrix $W=\sqrt{32}H$:

\[
\det W[I_z,I_x]=2^{32}\qquad(x\cdot z=1).
\tag{9}
\]

Indeed $C_x$ and $D_z$ have pure Clifford degree sixteen, each ordered degree-sixteen blade has square one, and their scalar pairing is the corresponding minor of $H$. Equation (9) follows from (8) by multiplying by $(\sqrt{32})^{16}=2^{40}$. Equations (6)--(9) specify one actual global Spin reference; they do not specify orbifold coherence phases.

## Repetition and special-unitary comparison

Embed $k$ block Spin groups in $\operatorname{Spin}(32k)$ and use the product of (3). The even Clifford blocks commute, so this is an actual homomorphism $s_0$ with

\[
s_0(t)=\prod_{j=1}^{k}\omega_{32,j}=+\omega_{32k}=+\omega_{48n}.
\tag{10}
\]

The equality is the ordered product of the given block volumes. It does not require $k$ even. Repeating the oriented conjugacy (7) gives the positive $24n$-plane quarter branch for every canonical anisotropic label, including $k$ odd, equivalently $n\equiv2\pmod4$.

All lifts of either fixed orthogonal representation differ by a character $G\to\{\pm1\}$. Since $G_{\mathrm{ab}}=A=C_2^{10}$, there are exactly $1024$ choices. Every character kills the commutator $t$, so all choices retain the positive parity in (3) or (10). The full family of lifts is

\[
s_\ell(g)=(-1)^{\ell(\bar g)}s_0(g),\qquad \ell\in A^*.
\tag{11}
\]

For even $k$, the canonical direct-sum lift agrees with the special-unitary lift of $(R\otimes\mathbb C)^{\oplus k/2}$. On a pair of blocks the map $h\mapsto\widehat h^{(1)}\widehat h^{(2)}$ is independent of the choice of lift $\widehat h\in\operatorname{Spin}(32)$, since both scalar signs cancel. It descends to a connected lift $SO(32)\to\operatorname{Spin}(64)$ of $h\mapsto h\oplus h$. The realification of the inclusion $SO(32)\subset SU(32)$ gives a second lift of the same map. Connectedness and equality at the identity make the two lifts equal.

The paired-real and interleaved-complex orientations agree: their permutation has $\binom{32}{2}=496$ inversions. Applying this argument to every pair proves the claimed agreement without a hidden parity sign. For odd $k$, the direct block construction already supplies the actual reference and no such pairing is used.

## Fixed current and normalization

On the positive GSO seed $V_{D_{24n}^+}$, positive volume acts trivially, while scalar Spin $-1$ is the quantum involution, trivial on the even fermion algebra. Thus the lifts above give actual quotient actions and every character has the same current restriction. The standard semispin action and its kernel are the frozen input used in the [real-sixteen physical gate](fusion-extraspecial-sixteen-anomaly-and-extension-2026-10-06.md#actual-action-and-canonical-choice); nothing in it depends on the Pauli block dimension.

The $1024$ tensor products of $I,X,Z,XZ$ form a basis of $\operatorname{End}_{\mathbb R}(R)$. The Pauli commutant is therefore $\mathbb R I_{32}$. On $R\otimes\mathbb R^k$, the fixed skew-adjoint endomorphisms are exactly

\[
I_{32}\otimes\mathfrak{so}(k).
\tag{12}
\]

The seed spinor starts in weight $3n>1$, so $V_1=\mathfrak{so}(48n)$ at level one. Central parity is trivial on these currents, making (12) precisely $(V^A)_1$ for every Spin-character choice. For $k\ge6$, its long-root-length-two form is $\tfrac12\operatorname{Tr}_{k}$, and

\[
\frac12\operatorname{Tr}_{32k}(I_{32}\otimes XY)
=32\,\frac12\operatorname{Tr}_k(XY).
\tag{13}
\]

The normalized affine level is therefore $32$. At $n=2$, $k=3$ and $\mathfrak{so}(3)=A_1$ has normalized form $\tfrac14\operatorname{Tr}_3$, since its vector representation is the $A_1$ adjoint representation. Equation (13) then gives level $64$ in the standard $A_1$ convention. In full,

\[
(V^A)_1\cong
\begin{cases}
A_{1,64},&n=2,\\
D_{3n/4,32},&4\mid n,\\
B_{(3n-2)/4,32},&n\equiv2\pmod4,\ n\ge6,
\end{cases}
\qquad \dim(V^A)_1=\frac{k(k-1)}2.
\tag{14}
\]

This is the fixed-current calculation. Transfer of the same current algebra to a particular orbifold extension additionally requires its nonvacuum summands to start above weight one; that separate physical assertion is not inferred here.

## Review and boundary

The proof treats the actual ordered generators, every canonical anisotropic word, all Spin-character choices, the odd-copy case, and both current-form normalizations. It uses a global affine-hyperplane and Walsh argument rather than extrapolation from a smaller dimension. The author and an independent reader read the entire saved proof; the [saved independent review](modular-extraspecial-thirty-two-spin-sign-review-2026-10-06.md) returns **PASS**, with no correction. Separate complete readings by the modular lead and the structural reader also returned **PASS**. No integral characteristic obstruction or new character calculation is part of this note.
