# Extraspecial thirty-two detector and extension review

**Verdict: the rank-ten detector, supplied polynomial classification, and conditional extension and current argument pass.** The [full entry](../ENTRY.md) and [bounded R32 assignment](root-extraspecial-thirty-two-next-2026-10-06.md) were read in full. This note treats \(A=C_2^{10}\), with five hyperbolic pairs, and positive even \(n\). It does not transfer an actual Spin sign from the real-sixteen family.

The physical conclusions below have explicit inputs: the actual positive-volume Spin lift of \(3n/2\) copies of \(R_{32}\), its faithful quotient action on \(V=V_{D_{24n}^{+}}\), and its actual cyclic types and minima. In particular, the expected function \(T_\ell=\ell q\) is classified here as a supplied function; its identification with the actual anomaly belongs to the separate Spin and lattice calculation. A whole-file review will check those inputs when the designated constituent is available.

## Integral detector

Let \(X_r=(BC_2)^r\). The integral Künneth sequence splits, so positive-degree homology of \(X_r\) is a finite direct sum of copies of \(\mathbb Z/2\). Universal coefficients then give \(H^4(X_r,\mathbb Z)\cong\operatorname{Ext}(H_3(X_r,\mathbb Z),\mathbb Z)\). These are the split Künneth and universal-coefficient theorems in [Hatcher, Theorem 3B.6](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=284) and [Theorem 3.2](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=204).

Here is the low-degree calculation. One has

\[
\dim H_1(X_r,\mathbb Z)=r,\qquad
\dim H_2(X_r,\mathbb Z)=\binom r2,
\]

where dimensions refer to these elementary two-groups. If \(d_r=\dim H_3(X_r,\mathbb Z)\), the tensor and Tor terms give

\[
d_{r+1}=d_r+1+\binom r2+r,\qquad d_1=1.
\]

Consequently

\[
H^4(BA,\mathbb Z)\cong
(C_2)^{10+\binom{10}2+\binom{10}3}
=(C_2)^{175}.
\tag{1}
\]

The splitting proves exponent two and excludes an order-four extension.

Write \(H^*(BA,\mathbb F_2)=\mathbb F_2[y_1,\ldots,y_{10}]\), with degree-one generators, and let \(\beta\) be the integral Bockstein. Reduction is injective on (1), and \(r\beta=\mathrm{Sq}^1\), the Bockstein relation recalled in [Hatcher, Section 3.E](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=312). The following \(175\) classes are therefore a basis:

\[
\beta(y_i^3),\qquad
\beta(y_i^2y_j)\quad(i<j),\qquad
\beta(y_iy_jy_k)\quad(i<j<k).
\tag{2}
\]

Indeed their reductions are \(y_i^4\), \(y_i^2y_j^2\), and
\(y_i^2y_jy_k+y_iy_j^2y_k+y_iy_jy_k^2\). Distinct supports show independence, and (1) supplies the dimension. Equivalently the first two families are \(\beta(y_i)^2\) and \(\beta(y_i)\beta(y_j)\).

On the cyclic line through \(v\ne0\), put \(\eta=\beta(t^3)\), the nonzero generator of \(H^4(BC_2,\mathbb Z)\). The restrictions of (2) are respectively

\[
v_i\eta,\qquad v_iv_j\eta,\qquad v_iv_jv_k\eta.
\tag{3}
\]

Evaluating at vectors of weight one, then two, then three isolates all coefficients successively. Thus the restriction map to all \(1023\) nontrivial cyclic lines is injective. The \(10+45+120=175\) lines of weight at most three already suffice. Type III is included: the cubic class restricts nontrivially on a line whose three indicated coordinates are one.

Equivalently every degree-four integral class has a unique restriction polynomial of squarefree degrees one through three, with zero constant term. Its coefficient on a nonempty support \(S\), \(|S|\le3\), is

\[
c_S=\sum_{\varnothing\ne T\subseteq S}F(1_T)
\quad\text{in }\mathbb F_2.
\tag{4}
\]

This reconstruction leaves the detector available if the actual canonical polynomial differs from the expected one.

## Supplied hyperbolic function

Use coordinates \(x_i,z_i\), \(1\le i\le5\), and write

\[
q=\sum_{i=1}^5x_i z_i,\qquad
\ell=\sum_{i=1}^5(a_ix_i+b_i z_i),\qquad
U_i=\beta(x_i),\quad V_i=\beta(z_i).
\]

Boolean reduction gives

\[
\ell q=
\sum_i(a_i+b_i)x_i z_i
+
\sum_{i\ne j}
\left(a_i x_i x_j z_j+b_i z_i x_j z_j\right).
\tag{5}
\]

Each displayed cubic has a unique complete hyperbolic pair \(\{x_j,z_j\}\). That pair and the remaining variable determine its coefficient, so there is no cancellation among these terms. For every \(i\), choose any \(j\ne i\); zero cubic part then forces \(a_i=b_i=0\). Hence

\[
\ell q=0\quad\Longleftrightarrow\quad\ell=0.
\tag{6}
\]

By the injective detector, if the actual type function is \(T_\ell=\ell q\), then its full integral anomaly is exactly

\[
\boxed{
[\omega_\ell]=
\sum_i(a_i+b_i)U_iV_i
+
\sum_{i\ne j}
\left[
a_i\beta(x_i x_j z_j)+b_i\beta(z_i x_j z_j)
\right].}
\tag{7}
\]

All \(1024\) characters give distinct classes, and every nonzero character has nonzero type-III part. Canonical anomaly zero and its uniqueness therefore follow from the stated actual-type input, not from a Spin-existence argument alone.

The elementary sum \(\sum_{x,z}(-1)^{x\cdot z}=32\) gives \(496\) anisotropic labels and \(527\) nonzero singular labels.

## Actual extension from the supplied input

Assume now that the canonical action is the actual anomaly-zero action and its twisted seed minima are

\[
\rho(v)=
\begin{cases}
3n/4,&q(v)=1,\\
3n/2,&q(v)=0,\ v\ne0.
\end{cases}
\tag{8}
\]

Let \(U=V^A\). The positive-definite even unimodular lattice VOA \(V\) is simple, regular, self-contragredient and of CFT type. Since \(A\) is finite solvable, [Carnahan–Miyamoto, Corollary 5.25](https://arxiv.org/html/1603.05645v4#S5.SS5) gives the same regularity and duality properties for \(U\). Its weight-zero space is its inherited vacuum line, so \(U\) is strongly rational and of CFT type.

Choose a coherent trivialization of the zero anomaly. [Gannon–Riesen, Theorem 3.1 and its restriction formula](https://arxiv.org/html/2410.00809v1#S3.SS1) identify the actual fixed-point module category with \(\mathcal Z(\operatorname{Vec}_A)\). Its \(1024^2=1048576\) simple modules \(M_{(v,\chi)}\), for \(v\in A\) and \(\chi\in\widehat A\), are invertible. Every character occurs once in the restriction of the unique actual \(v\)-twisted seed module \(M_v\).

| Simple-module sector | Number | Lowest-weight bound |
| --- | ---: | ---: |
| Vacuum | \(1\) | \(0\) |
| Untwisted nonvacuum | \(1023\) | \(1\) |
| Anisotropic | \(496\cdot1024=507904\) | \(3n/4\) |
| Nonzero singular | \(527\cdot1024=539648\) | \(3n/2\) |

These counts total \(1048576\). Untwisted nonvacuum summands exclude the seed vacuum; the other bounds are inherited from (8). Since \(n\ge2\), every nonvacuum simple module has positive conformal weight.

The positivity-dependent self-braiding identification in [van Ekeren–Möller–Scheithauer, Theorem 4.1](https://arxiv.org/html/1507.08142#S4) therefore gives

\[
e^{2\pi i\rho(M_{(v,\chi)})}=\chi(v).
\tag{9}
\]

In particular the magnetic subgroup \(H_0=\{(v,1):v\in A\}\) is isotropic and equals its orthogonal complement. Theorem 4.2 of the same source supplies an actual strongly rational holomorphic extension of \(U\) on its \(1024\) summands, with unchanged conformal vector and central charge \(24n\).

### Every coherent choice

Modulo gauge, the coherent choices form a torsor for

\[
H^2(A,U(1))
\cong\operatorname{Hom}(\Lambda^2A,U(1))
\cong(C_2)^{45}.
\tag{10}
\]

For a two-cocycle \(b\), its commutator \(\gamma_b(v,h)=b(v,h)/b(h,v)\) is an alternating bicharacter. Conversely every alternating binary form is represented by

\[
b(v,h)=(-1)^{\sum_{i<j}c_{ij}v_i h_j}.
\]

A symmetric cocycle defines an abelian extension by the divisible group \(U(1)\), which splits. This proves (10). Complex-valued coherent choices give the same classes: after logarithm, the positive-real factor has vanishing positive-degree finite-group cohomology by averaging.

In the fixed coordinates of (9), the changed magnetic subgroup is

\[
H_b=\{(v,\gamma_b(v,-)):v\in A\}.
\tag{11}
\]

It is a subgroup of size \(1024\). Alternation gives self-twist one and mutual pairing
\(\gamma_b(v,w)\gamma_b(w,v)=1\). If \((u,\chi)\) is orthogonal to every element of (11), then
\(\chi(v)\gamma_b(v,u)=1\) for every \(v\), which forces \(\chi=\gamma_b(u,-)\). Thus \(H_b^\perp=H_b\).

The positive simple-current extension theorem consequently gives an actual strongly rational holomorphic VOA

\[
W_b\big|_U=
\bigoplus_{v\in A}M_{(v,\gamma_b(v,-))},
\qquad c(W_b)=24n,
\tag{12}
\]

for every one of the \(2^{45}\) coherent-trivialization classes. This does not count isomorphism classes of resulting VOAs or identify their characters.

### Actual centralizer normalization

The actual projective centralizer intertwiners implement the actual seed automorphisms. Their coherent multiplier is

\[
\theta_v(h,k)=
\frac{\omega(v,h,k)\omega(h,k,v)}{\omega(h,v,k)},
\]

as in Gannon–Riesen's equation (3.1). Choose the convention \(\omega=\delta\mu\), and set

\[
r_v(h)=\frac{\mu(h,v)}{\mu(v,h)}.
\]

Substitution gives \(\theta_v=\delta r_v\). Rescaling the actual intertwiners by \(r_v(h)^{-1}\) thus gives a genuine representation \(\phi_v\) satisfying

\[
\phi_v(h)Y_{M_v}(a,z)\phi_v(h)^{-1}
=Y_{M_v}(g_h a,z).
\tag{13}
\]

In the corresponding coherent character labels it acts by \(\chi(h)\) on \(M_{(v,\chi)}\). Every such simple \(U\)-module has one weight class modulo \(\mathbb Z\), so (9) proves on the whole actual twisted module

\[
\phi_v(v)=e^{2\pi iL_0}=e^{2\pi i(L_0-n)}.
\tag{14}
\]

Here \(n\) is an integer, and inversion gives the same operator because its eigenvalues are \(\pm1\). Replacing \(\mu\) by \(\mu b\) multiplies \(r_v(h)\) by \(b(h,v)/b(v,h)\), hence multiplies the actual \(\phi_v(h)\) by \(\gamma_b(v,h)\). Alternation makes \(\gamma_b(v,v)=1\), preserving (14) for every coherent class. This is existence and normalization of actual intertwiners; it does not numerically determine a ground-character parameter \(\lambda_v\) at the other insertions.

## Current and low weight

Each graph (11) meets the untwisted electric subgroup only at the vacuum. Every other selected summand has integral weights by (9) and lowest weight at least \(3n/4\). Therefore

\[
(W_b)_1=U_1\quad(n\ge2\text{ even}),\qquad
(W_b)_2=U_2\quad(n\ge4\text{ even}).
\tag{15}
\]

No weight-two equality at \(n=2\) follows from this bound.

The spinor summand of \(V_{D_{24n}^{+}}\) begins at weight \(3n>1\), so the seed current algebra is \(\mathfrak{so}(48n)\) at level one. Put \(k=3n/2\). The \(1024\) Pauli tensor matrices span \(\operatorname{End}(\mathbb C^{32})\), since \(I,X,Z,XZ\) form a basis on each tensor factor. Thus on \(\mathbb C^{32}\otimes\mathbb C^k\) their commutant is \(I_{32}\otimes\operatorname{End}(\mathbb C^k)\). Its skew-adjoint part is \(I_{32}\otimes\mathfrak{so}(k)\). Central parity acts trivially on currents, so the actual quotient has the same invariant current algebra:

\[
U_1\cong\mathfrak{so}(k),\qquad k=3n/2.
\tag{16}
\]

The ambient current form restricts as

\[
\frac12\operatorname{Tr}_{48n}
\bigl((I_{32}\otimes X)(I_{32}\otimes Y)\bigr)
=32\,\frac12\operatorname{Tr}_k(XY).
\tag{17}
\]

For \(n\ge4\), one has \(k\ge6\), and \(\tfrac12\operatorname{Tr}_k\) is the orthogonal form normalized to long roots of squared length two. At \(n=2\), \(k=3\) and the defining representation is the adjoint representation of \(A_1\); its normalized form is \(\tfrac14\operatorname{Tr}_3\). Equations (15)–(17) consequently give

\[
\boxed{
(W_b)_1=
\begin{cases}
A_{1,64},&n=2,\\
D_{3n/4,32},&4\mid n,\\
B_{(3n-2)/4,32},&n\equiv2\pmod4,\ n\ge6,
\end{cases}
\qquad
\dim(W_b)_1=\frac{k(k-1)}2.}
\tag{18}
\]

The level is preserved because the extension has the same current products.

## Intrinsic divisor

The established [affine-level criterion](../work/voa-route.md#affine-level-criterion), independently checked in [the trace review](../work/trace-review.md), gives \(24\mid Kd_n\), where \(K\) is a normalized simple current level and \(d_n=\dim(W_b)_n\). Both possible levels here, \(32\) and \(64\), have gcd eight with \(24\). Hence

\[
3\mid d_n.
\tag{19}
\]

The full target divisor is \(D(n)=12/\gcd(12,n)\). The implication \(3\mid d_n\Rightarrow D(n)\mid d_n\) holds exactly when \(4\mid n\). In the present even family the first uncovered parameter is \(n=2\): the target is six, and the \(A_{1,64}\) current factor supplies three. This records the limitation of this current criterion and does not decide the missing factor two.

## Verification and boundary

An independent exact calculation found rank \(175\) both for the full \(1023\times175\) detector matrix and for its \(175\) rows of weights at most three. It checked (5) for all \(1024\) linear forms at all \(1024\) vectors; all functions were distinct, and only \(\ell=0\) was zero. It checked the \(496/527\) label count, the total \(1048576\) simple objects, and the divisor screen for even \(2\le n\le200\). The algebraic arguments above prove the unrestricted parameter statements.

The extension, actual centralizer normalization, and current conclusions are conditional precisely on the actual action, type function, and minima stated at the start. The Spin and chart constituent must establish those inputs independently for \(R_{32}\). No descendant, String calculation, sigma comparison, framing argument, or critical-character calculation was undertaken.

## Whole-file independent review

**Verdict: PASS without correction.** Lacia read the entire designated [R32 anomaly and extension proof](fusion-extraspecial-thirty-two-anomaly-and-extension-2026-10-06.md), all thirty numbered displays and surrounding arguments, together with the complete [Clifford constituent](clifford-extraspecial-thirty-two-spin-current-gate-2026-10-06.md) and its [saved checker](clifford-extraspecial-thirty-two-spin-check-2026-10-06.py). The actual-action, type, and minimum premises of the preceding audit are now independently verified for the specified real-thirty-two construction.

The \(1024\) tensor Pauli matrices are linearly independent and distinct up to sign; their signed set has the stated extraspecial presentation. The specified degree-sixteen negative-space volumes square to one. For distinct tensor positions the common negative eigenspace has dimension eight, which makes every required commutator positive. In a fixed position the grouping sign is \((-1)^{120}=1\), and the paired real order has \(120,56,24,8,0\) inversions in the main file's most-significant-bit convention. Thus its full Spin quarter word has square \(+\omega_{32}\), proving the exact generator relations. Repeating the even Clifford lifts on \(3n/2\) consecutive blocks preserves the positive total volume. This argument applies when that block count is odd. Every other lift differs by one of the \(1024\) characters of the quotient and preserves the central parity.

The analytic hyperplane argument fixes every word sign. Solving for the least significant supported coordinate gives the claimed order-preserving affine parametrization. On a hyperplane the translation and transvection generators have respectively eight and four transpositions, so all induced affine permutations preserve its ordered volume. Ambient \(GL(5,2)\) transformations also preserve orientation, because their transvections have eight transpositions on thirty-two points. The coordinate-pair product has \(120\) cross inversions and intersection size eight; covariance therefore proves \(D_zD_{z'}=D_{z+z'}\) with a positive sign for every pair.

Walsh conjugation sends the exact diagonal generator lift to the exact translation generator lift. Its remaining four-variable Walsh factor has positive determinant. Consequently the covariance of the full Spin word is \((x,z)\mapsto(Tx,T^{-T}z)\). A basis consisting of \(x\) and a basis of \(\ker z\), when \(x\cdot z=1\), sends that word to the positive coordinate quarter word. This establishes the actual positive branch for all \(496\) anisotropic labels, including its action on the spinor extension. The opposite bit naming of the linked constituent is an orientation-preserving linear permutation on the ambient points and their hyperplanes, so it identifies the specified lifts exactly.

A separately written calculation used the main file's bit convention and exact rational Gaussian elimination, rather than the saved checker's fraction-free elimination. It verified all \(31\) diagonal word signs, all \(1024\) blade products, all \(496\) anisotropic minors \(+2^{32}\), all \(465\) zero minors, and the five paired-order inversion counts. Dividing the positive minors by \(2^{40}\) gives the stated scalar \(1/256\).

The Spin-action kernel on the positive GSO extension is exactly \(\{1,\omega_{48n}\}\). Scalar Spin \(-1\) is the quantum involution, while a nonzero Pauli label has a nonscalar orthogonal image and acts nontrivially on adjoint currents. Therefore every character choice gives the claimed actual faithful quotient action. The actual quarter chart is \(c+\ell(v)e_1\); the two lattice cosets and their parity costs give precisely \((3n+\ell(v))/4\). Both reflection signs have minimum \(3n/2\), since a half-coordinate sign repairs either old-label parity without increasing the norm. An independent direct parity dynamic program also checked both old lattice cosets and both quantum signs for \(n=2,4,6\), without assuming the displayed two-coset simplification.

These actual minima give \(T_\ell=\ell q\) because \(n\) is even. The complete detector and class formula (19) of the main proof therefore establish actual canonical anomaly zero, its uniqueness among all \(1024\) lifts, and the nonzero type-III component of every other choice. The previously conditional anomaly conclusion is discharged.

The entire remaining argument agrees with the independent audit above. Positivity is checked for every one of the \(1048576\) simple sectors before the positive extension theorem is applied. Every one of the \(2^{45}\) coherent classes gives a size-\(1024\) Lagrangian graph and an actual strongly rational holomorphic extension. The multiplier identity \(\theta_v=\delta r_v\) is correct; its rescaling preserves actual covariance, and the weight-class argument gives the operator equality \(\phi_v(v)=e^{2\pi i(L_0-n)}\) on all of \(M_v\). Changing the trivialization multiplies the actual operator by \(\gamma_b(v,h)\), preserving self-insertion and leaving the other numerical ground-character data uncomputed.

Finally, the Pauli commutant, current form, and selected-sector bounds give precisely the current types in (27), including \(A_{1,64}\) at \(n=2\), and \(W_2=U_2\) for even \(n\ge4\). The current criterion supplies three and covers the full divisor exactly when \(4\mid n\). At \(n=2\), the current dimension three is correctly distinguished from the critical coefficient \(\dim(W_b)_2\); no claim settles its missing factor two. All stated scope boundaries are respected. No correction, descendant, or further research branch is required for this review.
