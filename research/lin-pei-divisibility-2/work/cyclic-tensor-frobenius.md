# Cyclic tensor Frobenius class

Author derivation, 2026-10-27, batch 41. The [entry](../ENTRY.md) was read in full. This note computes the reflection discriminant class from [the relative Frobenius reduction](charged-relative-frobenius.md) for the actual neutral lattice \(U=(S^{\otimes m})^{C_m}\). The cyclic average preserves the exact largest tensor pairing conductor. Its cleared reflection tensor has an integral decomposition into a norm under exchange of the two coevaluation factors and a norm under physical reflection. Reflection-fixed necklaces contribute zero exactly.

The residual coefficients use only seed inverse Gram data. Modulo two, each reflection term has one seed diagonal coefficient at its fixed slot and squares of seed inverse Gram coefficients at its paired slots. The formulas retain every layer modulo \(2R\) when the DVR is ramified. A literal hyperbolic pair in the seed constructs nonzero neutral reflection classes at the matching conductor; the physical permutation structure does not force their vanishing.

## Seed and tensor lattice

Let \(R\) be a characteristic-zero DVR above two, with fraction field \(K\), uniformizer \(\pi\), and \(e=v_\pi(2)\). Let \(S=\bigoplus_{d\ge0}S_d\) be the normalized graded seed order used in [the permutation top construction](permutation-top-lattice.md), with \(S_0=R\mathbf1\), finite free graded pieces, and integral invariant form. Coordinate and mode stability are needed for the subsequent trace applications but are not needed for the lattice calculation here.

Choose a homogeneous basis \(e_i\) of the seed, write \(d(i)\) for its weight, and let \(C_d=G_d^{-1}\) be the inverse Gram matrix in weight \(d\). Put \(C_{ij}=0\) when \(d(i)\ne d(j)\). Retain the exact seed conductor

\[
\delta_d=\min\{b\ge0:\pi^b\Gamma_{S_d}\in S_d\otimes_RS_d\},
\qquad \delta_0=0.
\tag{1}
\]

Let \(m>3\) be the specified odd prime, so \(m\in R^\times\), and set

\[
T=S^{\otimes m},\qquad U=T^{C_m},\qquad
g(i)=i+1,\qquad r(i)=-i\quad(i\in\mathbb Z/m).
\tag{2}
\]

The physical reflection on \(U\) is the restriction of \(r\). The cyclic average

\[
p=\frac1m\sum_{t=0}^{m-1}g^t
\tag{3}
\]

is a self-adjoint integral idempotent. Thus \(U_a=pT_a\) is an orthogonal direct summand of \(T_a\), and

\[
U_a^\#=p(T_a^\#),\qquad
\Gamma_{U_a}=(p\otimes1)\Gamma_{T_a}
=(1\otimes p)\Gamma_{T_a}.
\tag{4}
\]

All coevaluations in this note are the actual form coevaluations.

## Exact conductor

Define

\[
D_a=\max_{d_0+\cdots+d_{m-1}=a}
\sum_{j=0}^{m-1}\delta_{d_j},
\tag{5}
\]

omitting compositions containing a zero-dimensional seed factor. The tensor-product Gram matrices show that \(D_a\) is the exact conductor of \(T_a\). In fact the original neutral conductor is the same:

\[
\boxed{
\min\{b\ge0:\pi^b\Gamma_{U_a}\in U_a\otimes_RU_a\}=D_a.
}
\tag{6}
\]

The upper bound follows from (4). For the lower bound, choose a composition attaining (5), and choose \(x_j\in S_{d_j}^\#\) with exact denominator \(\delta_{d_j}\). Then \(y_j=\pi^{\delta_{d_j}}x_j\) is primitive in \(S_{d_j}\), and

\[
p(x_0\otimes\cdots\otimes x_{m-1})
=\pi^{-D_a}p(y_0\otimes\cdots\otimes y_{m-1})
\in U_a^\#.
\tag{7}
\]

The tensor on the right is primitive. Indeed, map it to the degree-\(m\) symmetric algebra of \(S/\pi S\). Its image is the product \(\bar y_0\cdots\bar y_{m-1}\), since cyclic permutations have the same image and \(m\) is a unit. A symmetric algebra over the residue field is a polynomial algebra, so this product of nonzero linear factors is nonzero. Thus (7) has exact denominator \(D_a\), proving (6).

Consequently the **original exact** neutral conductor clears each individual tensor coefficient before cyclic averaging. Pairing two such coefficients modulo \(2R\) below incurs no extra conductor. Formula (6) is a statement about the ambient neutral discriminant; it does not imply that the selected charged returns meet its largest-denominator directions.

The companion [necklace conductor calculation](charged-necklace-conductor.md) gives a possibly smaller exact conductor for the reflected tensor itself by retaining only chiral necklace directions in a homogeneous Smith basis. That refinement is distinct from (6). The exact necklace formulas below can be used with that smaller clearing scalar, but the termwise parity cancellation in (19) specifically uses the original conductor \(D_a\), which clears every tensor product before summation.

## Necklace coevaluation

For a word \(x=e_{i_0}\otimes\cdots\otimes e_{i_{m-1}}\), let \(O(x)\) be its cyclic orbit, and put

\[
u_O=\sum_{y\in O}y.
\tag{8}
\]

The orbit sums of total weight \(a\) form an \(R\)-basis of \(U_a\). This includes constant words, whose orbit has size one. For words \(x=(i_j)\), \(y=(k_j)\), write

\[
K(x,y)=\prod_{j\in\mathbb Z/m}C_{i_jk_j}.
\tag{9}
\]

The coefficient matrix of \(\Gamma_{U_a}\) in the necklace basis is exactly

\[
\boxed{
H_{O,P}=\frac1m\sum_{t=0}^{m-1}K(x,g^t y),
\qquad x\in O,\ y\in P.
}
\tag{10}
\]

To prove this, use (4) in the tensor word basis. The coefficient on \(x\otimes y\) is the right side of (10), and it is constant on each pair of cyclic orbits. Therefore it is exactly the coefficient of \(u_O\otimes u_P\). No inverse of a newly formed necklace Gram matrix is needed. For an orthonormal seed word, (10) gives \(1/m\) on a nonconstant necklace and \(1\) on a constant necklace, so both orbit lengths have their actual normalization.

Reflection permutes the necklace basis. Let \(rO\) denote the reflected necklace. Define the cleared reflected difference

\[
\eta_a=\pi^{D_a}(1\otimes(1-r))\Gamma_{U_a},
\qquad
\mathfrak w_a=[\eta_a]
\in\frac{(U_a\otimes_RU_a)^{\mathfrak s}}
{(1+\mathfrak s)(U_a\otimes_RU_a)},
\tag{11}
\]

where \(\mathfrak s\) exchanges the two coevaluation factors. This is the same class as in the relative Frobenius note, with its exact original conductor. Its diagonal coefficient at \(u_O\otimes u_O\) is

\[
\boxed{c_O=\pi^{D_a}(H_{O,O}-H_{O,rO})\in R.}
\tag{12}
\]

Thus

\[
c_O=0\quad\text{if }rO=O,
\qquad c_{rO}=c_O.
\tag{13}
\]

The first assertion is exact over \(K\), not merely modulo two. The second follows from symmetry and reflection invariance of \(H\).

## Integral two-norm identity

Choose one necklace from each pair \(\{O,rO\}\) with \(rO\ne O\), and define

\[
\mathsf D_a=\sum_{\{O,rO\}}c_O\,u_O\otimes u_O.
\tag{14}
\]

Every diagonal coefficient of
\(\eta_a-(1+r\otimes r)\mathsf D_a\)
is zero, by (13). This tensor is symmetric, so its off-diagonal entries can be placed in one triangular half of an integral tensor \(\Theta_a\). Consequently

\[
\boxed{
\eta_a=(1+\mathfrak s)\Theta_a+(1+r\otimes r)\mathsf D_a,
\qquad \Theta_a,\mathsf D_a\in U_a\otimes_RU_a.
}
\tag{15}
\]

This construction uses no division by two. In the Frobenius quotient
\((U_a\otimes U_a)^{\mathfrak s}/\operatorname{im}(1+\mathfrak s)
\cong F^*(U_a/2U_a)\), equation (15) gives

\[
\boxed{
\mathfrak w_a=(1+F^*\bar r)
\sum_{\{O,rO\}}\bar c_O\,(1\otimes\bar u_O).
}
\tag{16}
\]

The reflection class is therefore always a **reflection norm** for this particular neutral lattice. It need not be zero in the coevaluation-factor norm quotient. For an integral symmetric bilinear mode evaluator \(\ell\), (15) says

\[
\ell(\eta_a)=2\ell(\Theta_a)
+\sum_{\{O,rO\}}c_O\bigl(\ell(u_O,u_O)+\ell(ru_O,ru_O)\bigr).
\tag{17}
\]

The actual comparison is now the paired reflection covariance of the mode evaluator. Treating the second sum as twice one value requires that additional covariance; it does not follow from symmetry in the two arguments of \(\ell\).

The construction of (15) uses only integrality of the cleared reflected tensor, the exact zero diagonal on reflection-fixed necklaces, and equality of the two diagonal coefficients in each chiral pair. It therefore also works at the smaller exact reflected conductor, when available. This does not make each separate tensor product in (18) integral at that smaller normalization.

## Fixed-slot formula

For a representative \(x=e_{i_0}\otimes\cdots\otimes e_{i_{m-1}}\), equations (10)–(12) give

\[
c_O=\frac{\pi^{D_a}}m
\left[
\sum_{t\in\mathbb Z/m}\prod_j C_{i_j,i_{j-t}}
-\sum_{t\in\mathbb Z/m}\prod_j C_{i_j,i_{t-j}}
\right].
\tag{18}
\]

The first product at \(t\) equals its value at \(-t\), by symmetry of the seed inverse Gram matrix and reindexing. Since \(m\) is odd, nonzero rotations pair without a fixed member. Each summand is integral after the single clearing scalar in (18), by (6). Therefore

\[
\boxed{
c_O\equiv\frac{\pi^{D_a}}m
\left[
\prod_j C_{i_j,i_j}
-\sum_{t\in\mathbb Z/m}
C_{i_{f_t},i_{f_t}}
\prod_{\{j,t-j\}} C_{i_j,i_{t-j}}^2
\right]\pmod{2R},
\quad f_t=t/2.
}
\tag{19}
\]

The product in the reflection term runs over its \((m-1)/2\) unordered two-element orbits, omitting its fixed slot \(f_t\). Each reflection contribution vanishes unless the two seed weights agree on every paired slot. Thus the reflected part consists of one seed diagonal inverse-Gram coefficient and squares of paired seed inverse-Gram coefficients. It retains actual seed pairings; paired slots are not replaced by seed dimensions.

There is also an exact support statement before reduction. For prime \(m\), a nonidentity rotation is an \(m\)-cycle. Its product in (18) can be nonzero only when every seed slot has the same weight. Hence if \(m\nmid a\), every nonidentity rotation term vanishes already over \(K\). When \(m\mid a\), those terms still cancel in pairs in (19).

## Ramified coefficient layer

Put \(B_d=\pi^{\delta_d}C_d\), an integral symmetric matrix. For the identity-rotation term of a word with weights \(d_j\), its cleared coefficient in (19) is

\[
\pi^{D_a-\sum_j\delta_{d_j}}
\prod_j(B_{d_j})_{i_ji_j}.
\tag{20}
\]

For a reflection-compatible weight pattern, write \(d_0\) for its fixed-slot weight and \(d_1,\ldots,d_{(m-1)/2}\) for its paired-slot weights. Its cleared coefficient is

\[
\boxed{
\pi^{D_a-\delta_{d_0}-2\sum_{j\ge1}\delta_{d_j}}
(B_{d_0})_{i_0i_0}
\prod_{j\ge1}(B_{d_j})_{p_jq_j}^{\,2},
\qquad d_0+2\sum_{j\ge1}d_j=a.
}
\tag{21}
\]

All exponents in (20)–(21) are nonnegative by (5). A term with exponent at least \(e=v_\pi(2)\) vanishes modulo \(2R\). In an unramified DVR only the maximal-conductor compositions survive this scalar test. In a ramified DVR the exact layers with exponents \(0,\ldots,e-1\) remain, together with any further divisibility of the displayed seed matrix entries. No replacement of \(R/2R\) by the residue field has been made.

Equations (19)–(21) reduce the neutral reflection class to fixed seed Gram data and its coefficientwise Frobenius squares. They do not assert a uniform bound on the seed weights that occur as \(m\) grows. Nor do they remove the actual scalar normalization \(D_a\).

## Literal hyperbolic necklace

The specific cyclic tensor structure admits a concrete surviving class. Suppose a positive-weight seed space \(S_j\) has an orthogonal direct summand \(Ru\oplus Rv\) with

\[
B(u,u)=B(v,v)=0,\qquad B(u,v)=q\ne0.
\tag{22}
\]

For \(1\le k\le m-1\), define the actual neutral state

\[
A_k=\sum_{t\in\mathbb Z/m}u^{(t)}v^{(t+k)}
\in U_{2j},
\tag{23}
\]

with vacuum in every other tensor slot. The physical reflection and tensor form give

\[
rA_k=A_{-k},\qquad
B(A_k,A_l)=m q^2\,\delta_{l,-k}.
\tag{24}
\]

Indeed, a nonzero pairing must match the \(u\)-slot of one word to the \(v\)-slot of the other and conversely. That forces \(l=-k\), and the remaining sum has exactly \(m\) terms. The orthogonal seed summand and the graded vacuum pairing make these blocks orthogonal to all other tensor words. In particular each \(\{k,-k\}\) gives a nondegenerate actual neutral hyperbolic block.

The coevaluation of that block and its reflected difference are

\[
\begin{aligned}
\Gamma_k&=\frac1{m q^2}
(A_k\otimes A_{-k}+A_{-k}\otimes A_k),\\
(1\otimes(1-r))\Gamma_k
&=\frac1{m q^2}
(A_k\otimes A_{-k}+A_{-k}\otimes A_k
-A_k\otimes A_k-A_{-k}\otimes A_{-k}).
\end{aligned}
\tag{25}
\]

Thus its contribution to the original cleared class is

\[
\boxed{
-\frac{\pi^{D_{2j}}}{m q^2}
\bigl(1\otimes\bar A_k+1\otimes\bar A_{-k}\bigr).
}
\tag{26}
\]

If \(D_{2j}=2v_\pi(q)\), its coefficient is a unit, and (26) is nonzero. In particular, if the seed form is self-dual through weight \(2j\) and (22) has \(q\in R^\times\), then \(D_{2j}=0\) and \(\mathfrak w_{2j}\ne0\) for every allowed \(m\). The reflection has a vacuum at its fixed slot and exchanges the \(u,v\) pair. Its single fixed tensor slot does not suppress this contribution.

This is a literal state construction in the specified neutral tensor lattice whenever the finite seed data (22) occur. It is not a family divisibility scan and makes no claim that its selected mode evaluator is nonzero. If the full conductor \(D_{2j}\) is larger, the extra factor in (26) must be retained; a nonzero unscaled block does not automatically survive the exact cleared class modulo \(2R\).

## Trace interface

For the mode functionals \(\ell_{a,i;b,j}\) in [the relative reduction](charged-relative-frobenius.md#reflection-discriminant-class), substitute the explicit paired evaluation (17) into the two original grade sums. The exchange norm contributes twice an integral scalar. The remaining residue consists only of chiral necklace pairs, with coefficients (18) or (19), and the actual sum of their two reflected diagonal mode values.

The first and second sewing grades use the same paired necklace states and the same coefficient normalization. Their positive-level and zero-level mode evaluators are still different. A relation with \(\tau_{\mathrm{rel}}^2\) must use those actual mode values, and modulus four must retain the secondary term \(2\Omega\) and the integral exchange-norm contribution in (17). No such universal cancellation is established by the tensor calculation alone.
