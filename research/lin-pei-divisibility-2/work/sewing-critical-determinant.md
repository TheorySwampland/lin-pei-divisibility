# Sewing and the critical determinant

Status: new structural restrictions on extracting the critical determinant from actual OPE sewing. The cyclic fixed sector and its Tate obstruction are explicit; no universal cancellation or Lin–Pei proof is established. Written 2026-10-22.

## Scope

Let \(V\) be any VOA in the [specified class](../input/01-lin-pei-divisibility.md), with \(c=24n\), and write \(d_h=\dim V_h\). The exact geometric target from [the determinant criterion](universal-geometry.md#critical-determinant-criterion) is a trivialization of \(\lambda^{nd_n}\) on the smooth complex elliptic moduli stack. This note considers actual vertex tensors and their contraction, rather than the linear state bundle alone.

The formal sewing construction uses the normalized invariant bilinear form \(B\), its inverse tensors on the homogeneous spaces, and genus-zero vacuum correlation functions. This is the construction in Carpi–Codogni, [arXiv:2605.26972v1, Section 3 and Section 5.8](https://arxiv.org/html/2605.26972v1). Their all-genus modularity theorem is used only in its complex setting; no integral sewing theorem is assumed. The deductions below are elementary consequences of the specified tensors.

## The actual three-point tensor and its parity

Let \(Q_h=\ker L_1\cap V_h\) be the quasi-primary space, and use the ordinary mode convention \(Y(a,z)=\sum_{r\in\mathbb Z}a_rz^{-r-1}\). Define

\[
T_h(a,b,c)=B(a_{h-1}b,c),
\qquad a,b,c\in Q_h.
\tag{1}
\]

**Lemma.** For equal-weight quasi-primary inputs, \(T_h\) is cyclically invariant, and a transposition of two inputs multiplies it by \((-1)^h\). It is symmetric for even \(h\) and alternating for odd \(h\).

**Proof.** Skew symmetry gives

\[
a_{h-1}b
=\sum_{j\geq0}\frac{(-1)^{h+j}}{j!}
L_{-1}^{\,j}b_{h-1+j}a.
\]

Pairing with \(c\in\ker L_1\) kills the terms with \(j>0\). Hence \(T_h(a,b,c)=(-1)^hT_h(b,a,c)\). Invariance of \(B\), using that \(a\) is quasi-primary, also gives

\[
B(a_{h-1}b,c)=(-1)^hB(b,a_{h-1}c)
=(-1)^hT_h(a,c,b).
\]

The two transpositions generate the permutation group, and their product gives cyclic invariance. ∎

Thus the local order-three symmetry of a three-point block has eigenvalue 1 for every \(h\). The order-two sign is the ordinary symmetry or antisymmetry of the actual OPE tensor. In a theta contraction, which uses two copies of (1), these two signs multiply to 1. Neither identity supplies a determinant of \(Q_h\), let alone a determinant of the full \(V_h\).

The restriction to \(Q_h\) is essential: descendants have the additional coordinate-change terms supplied by positive Virasoro operators. Formula (1) is an actual OPE tensor on an intrinsic subspace, but it is not asserted to equal the full coefficient of a trivalent sewing graph with all three edge grades \(h\).

## Closed contractions retain no preferred volume form

Fix finitely many grades and all the vertex tensors required for a particular sewing coefficient. Choose \(B\)-orthonormal bases. Changes of these bases form a product of orthogonal groups; write \(G_h=\mathrm O(V_h,B_h)\) for one factor. This is a change-of-presentation group, not an asserted subgroup of \(\operatorname{Aut}(V)\). Transporting the vertex products as well as the bases gives an isomorphic VOA.

At a closed internal edge of grade \(h\), the inverse metric contracts two \(V_h\) indices. Under any \(g\in G_h\), the two matrix factors cancel against the inverse metric. Consequently every completely contracted vacuum coefficient, including those containing nonvacuum OPE vertices, is invariant under \(G_h\). Differentiating with respect to sewing parameters and taking sums, products, or rational functions of such scalar coefficients preserves this invariance.

**Restricted extraction obstruction.** A formula for a nonzero volume tensor in \(\det V_h\) cannot consist of a rational expression in these closed scalar contractions multiplied by a fixed coordinate volume.

Indeed, the rational scalar is unchanged under a reflection \(g\in G_h\), while the coordinate volume changes by \(\det g=-1\). Such a formula cannot transform naturally under change of presentation. Equivalently, a determinant covariant is a semi-invariant, whereas the closed contractions considered here are invariants.

This does not prove that all-genus vacuum amplitudes are incapable of implying an orientation theorem. Reconstruction, a nonzero open tensor with \(d_h\) external legs, or an additional derived construction may use information in a different way. The obstruction is to the specified scalar extraction rule. In particular, taking more closed contractions of actual OPE coefficients does not by itself turn a square trivialization into an oriented determinant.

## A cyclic sewing sector survives as fixed data

There is a more direct obstruction to obtaining divisibility by counting orbits of a stable-curve symmetry. The [cyclic sewing calculation](sewing-symmetry-prime.md) uses an actual genus-three stable curve with dual graph \(K_4\).

For the order-three automorphism, put grade \(h\) on a triangle and vacuum on the three spokes. For the order-four automorphism, put grade \(h\) on a square and vacuum on the two diagonals. Vacuum propagation turns every active three-point block into \(B_h\). Contraction around the cycle is the trace of the identity:

\[
\sum_{i_1,\ldots,i_\ell}
\delta_{i_1i_2}\delta_{i_2i_3}\cdots\delta_{i_\ell i_1}
=d_h,
\qquad \ell=3,4.
\tag{2}
\]

All surviving labels satisfy \(i_1=\cdots=i_\ell\), so the cyclic group fixes them individually. A sewing Euler derivative at one active edge gives \(h\,d_h\); summing the derivatives to make the operator invariant gives \(\ell h\,d_h\), with the factor \(\ell\) already inserted by that sum. Thus the desired \(n\,d_n\) appears in a genuine OPE sewing sector, but cyclic symmetry supplies no free orbit decomposition of it.

Under the additional assumption of a perfect integral lattice and reduction to characteristic \(p\), the corresponding ordinary cyclic tensor space has nonzero Tate classes. For \(C_3\) on \(M^{\otimes3}\) over \(\mathbb F_3\), its fixed diagonal basis tensors give

\[
\dim\widehat H^0(C_3,M^{\otimes3})=\dim M.
\tag{3}
\]

For \(C_4\) on \(M^{\otimes4}\) over \(\mathbb F_2\), the length-one and length-two orbits instead give

\[
\dim\widehat H^0(C_4,M^{\otimes4})
=\frac{d(d+1)}2,\qquad d=\dim M.
\tag{4}
\]

These spaces are not projective when \(d>0\), even if their total dimensions satisfy the desired numerical divisibility. The extra integral lattice in this paragraph is not a consequence of the target VOA hypotheses. Its purpose is to show that even granting it would not make the raw cyclic sewing tensor projective.

## Ordinary Serre duality does not supply the missing orientation

A proposed cohomological repair must specify its complex. For ordinary curve cohomology there is an exact determinant calculation.

Let \(C\) be a smooth proper curve, \(L\) a line bundle, and \(W\) a finite-dimensional vector space of dimension \(d\). With the convention \(\det R\Gamma=\det H^0\otimes(\det H^1)^{-1}\),

\[
\det R\Gamma(C,W\otimes L)
\simeq
(\det W)^{\chi(L)}
\otimes\bigl(\det R\Gamma(C,L)\bigr)^d.
\tag{5}
\]

This follows by applying \(\det(W\otimes U)=(\det W)^{\dim U}\otimes(\det U)^d\) in the two cohomological degrees. If \(L^2\simeq K_C\), the coefficient line is Serre self-dual, but \(\chi(L)=0\), so (5) loses the \(W\)-determinant completely. If \(L=K_C^h\), then

\[
\chi(L)=(2h-1)(g-1),
\]

but its Serre partner is \(K_C^{1-h}\), not itself for integral \(h\). Pairing the two does not orient a single state determinant.

For singular cohomology with constant coefficients, the corresponding exponent is \(\chi(C)=2-2g\), which is even. Thus the usual cup-product symplectic pairing detects an even power of \(\det W\), and it cannot detect the residual order-two determinant line from [the earlier geometric analysis](universal-geometry.md#the-residual-class-is-the-sign-of-the-two-torsion-cover).

These calculations exclude a direct appeal to ordinary Serre or Poincaré duality. They make no claim about the richer chiral-homology complex whose differential contains actual vertex products.

## Remaining construction

The new concrete obstruction is the fixed cyclic sector (2), together with the explicit Tate classes (3)–(4). A proof based on projectivity would need an additional differential, quotient, or relative complex whose nonvacuum OPE maps cancel those diagonal classes while retaining an Euler characteristic equal to \(n\,d_n\). A proof based on a determinant would need an actual determinant covariant or orientation rather than a rational scalar extraction from closed contractions.

No such cancellation or orientation is constructed here. The calculations preserve the full VOA scope and locate the missing use of nonvacuum products more precisely; they do not establish a counterexample to Lin–Pei.

The subsequent [Tate collision construction](tate-ope-differential.md) supplies actual nonvacuum chain maps and a contraction after adjoining a moving origin, without dividing by three or four. Returning to the fixed-origin target retains the obstruction as an explicit relative norm cycle. The missing requirement is now a finite trace comparison for that relative class; acyclicity of the enlarged, infinite-rank module does not supply it.
