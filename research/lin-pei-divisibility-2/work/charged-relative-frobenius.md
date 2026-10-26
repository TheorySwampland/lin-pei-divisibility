# Charged relative Frobenius reduction

Author derivation, 2026-10-27. The [entry](../ENTRY.md) was reread in full for this batch. The complete two-grade charged trace has an exact decomposition

\[
\frac{E_0}{m}=\tau_{\mathrm{rel}}^2+\Xi+2\Omega.
\]

Here \(\tau_{\mathrm{rel}}\) is one actual single-block relative trace, \(\Xi\) is an actual reflection defect, and \(\Omega\) is an explicit secondary contraction. This identity is formed directly from the full kernels before any quasiprimary projection. The original tensor-product base discriminants suffice for every displayed term; no invariant-projector conductor is added.

The reflection defect modulo two factors through explicit Frobenius classes of the original reflected coevaluations. The same classes enter both original grades. An integral norm preimage of such a class supplies a factor of two without division by a projector. A second result makes the full second kernel modulo four descend through the cokernel of the actual divided-translation map between the two base grades. Neither result proves the required cancellation universally. In particular, a perfect source form need not make the reflection class vanish, and the actual stress-square survivor remains.

## Full matrix kernel

Use the [contraction bridge](charged-cover-contraction-bridge.md), with

\[
h=nm,\qquad N=2h,\qquad
U=(V^{\otimes m})^{C_m},\qquad H=(U_{1,0})_h\cong V_n.
\tag{1}
\]

Write \(H_i=(U_{1,0})_{h+i}\). For \(u\in U_a\), retain the complete opposite-field map

\[
X_{a,i}(u):H\longrightarrow H_i,\qquad
X_{a,i}(u)x=x_{a-i-1}u
=(-1)^{a-i}\sum_{j=0}^{i}(-1)^jT^{[j]}u_{a-i+j-1}x.
\tag{2}
\]

Thus all positive charged levels and all divided-coordinate terms remain. At level zero, \(X_{a,0}(u)=(-1)^ao(u)|_H\).

The [actual reflection lift](charged-reflection-lift.md) implies that the original intertwiner \(f:U_{1,0}\to U_{-1,0}\) gives a symmetric nondegenerate bilinear form

\[
\beta_i(x,y)=B(x,f_{h+i}y)
\quad\text{on }H_i.
\tag{3}
\]

No perfect or positive integral form is assumed. The lift need not preserve a previously chosen lattice: integrality below is imposed on the original finite mode words, separately from (3). Let \(*\) denote the adjoint between the forms in (3). With actual Gram-dual bases \(d_\alpha,d^\alpha\) of \(U_a\), the bridge operators have the equivalent formulas

\[
\boxed{
\begin{aligned}
\mathcal R_{a,i}
&=\sum_\alpha X_{a,i}(d_\alpha)^*X_{a,i}(d^\alpha),\\
\mathcal C_{a,i}
&=\sum_\alpha X_{a,i}(r_0d_\alpha)^*X_{a,i}(d^\alpha).
\end{aligned}}
\tag{4}
\]

For the first formula, conjugate the opposite-charge expression for \(\mathcal R_{a,i}\) by \(f\) and use \(X^-_{a,i}(r_0u)f_h=f_{h+i}X_{a,i}(u)\). For the second, the contragredient adjoint of \(X^-_{a,i}(u)\) is \(X_{a,i}(r_0u)^*\). These are precisely the original mode words, rewritten with (3). In particular,

\[
\mathcal R_{a,i}^*=\mathcal R_{a,i},\qquad
\mathcal C_{a,i}^*=\mathcal C_{a,i}.
\tag{5}
\]

The symmetry of the actual coevaluation proves the first equality; its reflected version is symmetric because \(r_0\) is self-adjoint for the base form, proving the second.

Set

\[
\mathcal D_{a,i}=\mathcal C_{a,i}-\mathcal R_{a,i},
\qquad
\mathcal R(x,y)=\sum_{a,i\ge0}\mathcal R_{a,i}x^ay^i,
\qquad
\mathcal D(x,y)=\sum_{a,i\ge0}\mathcal D_{a,i}x^ay^i.
\tag{6}
\]

For a matrix series \(F\), abbreviate the original difference of coefficient extractions by

\[
\mathfrak e_N(F)=[x^Ny^N]F-[x^{2N}y^0]F.
\tag{7}
\]

The complete bridge is then the exact identity

\[
\frac{E_0}{m}
=\mathfrak e_N\operatorname{Tr}_H
\bigl((\mathcal R+\mathcal D)\mathcal R\bigr).
\tag{8}
\]

No scalar crossing relation, matrix commutativity, or omission of a singular return is used in (8).

## Exact square and secondary term

Define the two actual central matrices

\[
A=\mathcal R_{h,h},\qquad B=\mathcal R_{N,0},\qquad
\tau_{\mathrm{rel}}=\operatorname{Tr}_H A-\operatorname{Tr}_H B.
\tag{9}
\]

The first matrix uses base weight \(h\) and charged level \(h\); the second uses base weight \(2h\) and charged level zero. Define two finite paired sums:

\[
\begin{aligned}
\mathcal U_N
&=\sum_{\substack{a+b=N,\ i+j=N\\(a,i)<(b,j)}}
\operatorname{Tr}_H(\mathcal R_{a,i}\mathcal R_{b,j}),\\
\mathcal V_N
&=\sum_{0\le a<N}
\operatorname{Tr}_H(\mathcal R_{a,0}\mathcal R_{2N-a,0}).
\end{aligned}
\tag{10}
\]

The first sum chooses either lexicographic ordering of the two distinct index pairs. Trace cyclicity makes the value independent of which member represents each pair. The omitted fixed pairs are exactly \((h,h)\) in the first convolution and \(N\) in the second.

For a matrix over the fraction field, define \(e_2\) by
\(\det(1+tX)=1+t\operatorname{Tr}X+t^2e_2(X)+\cdots\).
Put

\[
\begin{aligned}
\Xi&=\mathfrak e_N\operatorname{Tr}_H(\mathcal D\mathcal R),\\
\Omega&=\mathcal U_N-\mathcal V_N-e_2(A)+e_2(B)
+(\operatorname{Tr}_H B)\tau_{\mathrm{rel}}.
\end{aligned}
\tag{11}
\]

Then

\[
\boxed{\frac{E_0}{m}=\tau_{\mathrm{rel}}^2+\Xi+2\Omega.}
\tag{12}
\]

For a direct proof, pair the two orders of every distinct index pair in \(\operatorname{Tr}\mathcal R^2\). This gives

\[
\mathfrak e_N\operatorname{Tr}\mathcal R^2
=\operatorname{Tr}(A^2)-\operatorname{Tr}(B^2)
+2(\mathcal U_N-\mathcal V_N).
\tag{13}
\]

Use \(\operatorname{Tr}(X^2)=(\operatorname{Tr}X)^2-2e_2(X)\) and
\((\operatorname{Tr}A)^2-(\operatorname{Tr}B)^2
=\tau_{\mathrm{rel}}^2+2(\operatorname{Tr}B)\tau_{\mathrm{rel}}\).
Adding \(\Xi\) proves (12). This argument is division-free and applies to the original noncommuting matrix coefficients.

## Original pairing conductor

Let \(R\) be a characteristic-zero DVR above two, with fraction field \(K\) and uniformizer \(\pi\). Supply graded finite free lattices \(\Lambda_a\subset U_a\), with \(\Lambda_0=R\mathbf1\), integral nondegenerate generic forms, and stability under \(r_0\), together with the finite charged module lattices needed for (2). Assume the original mode and divided-coordinate words make

\[
X_{a,i}(u)^*X_{a,i}(v)\in\operatorname{End}_R(H_R)
\qquad(u,v\in\Lambda_a)
\tag{14}
\]

for the finite indices used here. Formula (14) is a finite kernel-integrality premise. Adjointness in (3) does not independently establish it. It is supplied, for example, by the explicit adjoint mode words in the [unsplit return comparison](charged-unsplit-return-comparison.md#original-integral-kernel), with the corresponding finite module stability.

Let \(\Gamma_a\) be the actual coevaluation of \(U_a\), and retain its exact conductor

\[
\delta_a=\min\{d\ge0:\pi^d\Gamma_a\in\Lambda_a\otimes_R\Lambda_a\}.
\tag{15}
\]

Use \(\delta_0=0\); omit zero-dimensional factors from maxima. Then

\[
\pi^{\delta_a}\mathcal R_{a,i},\quad
\pi^{\delta_a}\mathcal C_{a,i},\quad
\pi^{\delta_a}\mathcal D_{a,i}
\in\operatorname{End}_R(H_R).
\tag{16}
\]

On the original tensor-product lattice
\(L_s=(\Lambda\otimes_R\Lambda)_s\), the exact coevaluation conductor is

\[
\gamma_s=\max_{a+b=s}(\delta_a+\delta_b).
\tag{17}
\]

Indeed, the grading is an orthogonal direct sum and each summand has tensor-product Gram matrix. The largest inverse Smith exponent in a nonzero tensor factor is the sum of the two largest inverse Smith exponents. Put

\[
\delta=\max(\gamma_N,\gamma_{2N}).
\tag{18}
\]

Every term in \(\pi^\delta\Xi\), \(\pi^\delta\mathcal U_N\), and \(\pi^\delta\mathcal V_N\) is integral by (16). The two central summands in (17) also imply

\[
\delta\ge2\delta_h,\qquad\delta\ge2\delta_N.
\tag{19}
\]

Since \(e_2\) is an integral homogeneous polynomial of degree two, (19) clears \(e_2(A)\), \(e_2(B)\), \(\tau_{\mathrm{rel}}^2\), and \((\operatorname{Tr}B)\tau_{\mathrm{rel}}\). Consequently (12) proves the original-conductor residue formula

\[
\boxed{
\pi^\delta\frac{E_0}{m}
\equiv\pi^\delta\tau_{\mathrm{rel}}^2+\pi^\delta\Xi
\pmod{2R}.}
\tag{20}
\]

The gain sought is therefore a relation between an actual single-block square and an actual reflection defect. This is stronger than retaining only the bound (18): every off-diagonal term of the unreflected full convolution has disappeared from the first residue, at no additional conductor cost. Modulo four those terms are retained explicitly in \(2\Omega\).

If sharper matrix-product conductors are available, (12) may be used with any common scalar that clears its displayed quadratic terms. Formula (18) is a sufficient bound from the original base lattices, not a claim that those bounds are optimal after the actual trace.

## Reflection discriminant class

Let \(I=1-r_0\). The actual isometry and coevaluation give

\[
\boxed{(I\otimes I)\Gamma_a=2(1\otimes I)\Gamma_a.}
\tag{21}
\]

To check this, expand the left side, use \((r_0\otimes r_0)\Gamma_a=\Gamma_a\), and move \(r_0\) between the two coevaluation factors. Applying the kernel (4) yields the exact quadratic reflection identity

\[
\boxed{
2\mathcal D_{a,i}
=-\sum_{\Gamma_a=\sum u\otimes v}
X_{a,i}(Iu)^*X_{a,i}(Iv).}
\tag{22}
\]

The factor two in (22) cannot simply be canceled in an integral estimate. The left side is already twice the original operator in (16). Introduce the actual cleared tensor

\[
\eta_a=\pi^{\delta_a}(1\otimes I)\Gamma_a
\in(\Lambda_a\otimes_R\Lambda_a)^{\mathfrak s},
\tag{23}
\]

where \(\mathfrak s\) exchanges the two coevaluation factors. It is symmetric because \(I\) is self-adjoint. In particular,

\[
\pi^{\delta_a}\mathcal D_{a,i}
=-\sum_{\eta_a=\sum u\otimes v}X_{a,i}(u)^*X_{a,i}(v).
\tag{24}
\]

This expression uses the original discriminant tensor, without the anti-invariant projector \((1-r_0)/2\).

Put \(\overline R=R/2R\), and let \(F\) be its Frobenius. There is a canonical quotient

\[
\mathcal T_a=
\frac{(\Lambda_a\otimes_R\Lambda_a)^{\mathfrak s}}
{(1+\mathfrak s)(\Lambda_a\otimes_R\Lambda_a)}
\cong F^*(\Lambda_a/2\Lambda_a).
\tag{25}
\]

The isomorphism sends \(1\otimes\bar u\) to \([u\otimes u]\). It follows by choosing a basis and retaining only diagonal coefficients modulo two. Define the reflection discriminant class

\[
\boxed{\mathfrak w_a=[\eta_a]\in\mathcal T_a.}
\tag{26}
\]

The class depends on the original lattice and the retained normalization \(\pi^{\delta_a}\). Increasing that exponent and then silently retaining the old scalar normalization would change the arithmetic question.

For any second kernel index \((b,j)\), let

\[
\widetilde{\mathcal R}_{b,j}=\pi^{\delta_b}\mathcal R_{b,j},\qquad
\ell_{a,i;b,j}(u,v)
=\operatorname{Tr}_H\bigl(X_{a,i}(u)^*X_{a,i}(v)
\widetilde{\mathcal R}_{b,j}\bigr).
\tag{27}
\]

This is an integral **symmetric** bilinear form on \(\Lambda_a\). Integrality follows from (14) and (16). Symmetry follows by taking the adjoint, using (5), and applying trace cyclicity. It therefore induces a linear functional

\[
\bar\ell_{a,i;b,j}:\mathcal T_a\longrightarrow\overline R,
\qquad
[u\otimes u]\longmapsto\ell_{a,i;b,j}(u,u)\pmod{2R}.
\tag{28}
\]

Norm tensors are killed modulo two because their two scalar evaluations coincide. With
\(t_{a,b}=\pi^{\delta-\delta_a-\delta_b}\)
for pairs in either original convolution, (24) proves

\[
\boxed{
\begin{aligned}
\pi^\delta\Xi\equiv{}&
-\sum_{\substack{a+b=N\\i+j=N}}
\bar t_{a,b}\,\bar\ell_{a,i;b,j}(\mathfrak w_a)\\
&+\sum_{a+b=2N}
\bar t_{a,b}\,\bar\ell_{a,0;b,0}(\mathfrak w_a)
\pmod{2R}.
\end{aligned}}
\tag{29}
\]

This is an actual discriminant-class comparison between the two grades. The **same** \(\mathfrak w_a\) carries the reflected pairing defect in both sums; its evaluators retain respectively the positive charged levels and the level-zero return. A cancellation in (29) can occur without every individual class vanishing. Neither (21) nor coevaluation symmetry proves that cancellation.

## Integral norm lift and the next factor

Suppose the relevant classes in (26) vanish. Choose integral tensors \(\theta_a\) with

\[
\eta_a=(1+\mathfrak s)\theta_a.
\tag{30}
\]

This is a finite linear tensor equation on the original lattice. In a basis, it is equivalent to every diagonal coefficient of \(\eta_a\) belonging to \(2R\): put half that already-even coefficient on each diagonal and put each off-diagonal coefficient in one triangular position. This constructs an integral norm preimage without forming a rational invariant projector.

Define the integral scalar

\[
\begin{aligned}
\Psi={}&-\sum_{\substack{a+b=N\\i+j=N}}
t_{a,b}\,\ell_{a,i;b,j}(\theta_a)\\
&+\sum_{a+b=2N}
t_{a,b}\,\ell_{a,0;b,0}(\theta_a),
\end{aligned}
\tag{31}
\]

where a bilinear form is evaluated linearly on a tensor. Symmetry in (27) gives the exact identity

\[
\pi^\delta\Xi=2\Psi,
\qquad
\boxed{
\pi^\delta\frac{E_0}{m}
=\pi^\delta\tau_{\mathrm{rel}}^2
+2(\Psi+\pi^\delta\Omega).}
\tag{32}
\]

The scalar evaluation does not depend on the norm preimages: a change with zero norm has twice its symmetric evaluation equal to zero, hence has zero evaluation over the torsion-free ring \(R\).

Thus (30), together with \(\pi^\delta\tau_{\mathrm{rel}}^2\in2R\), gives one extra dyadic factor using only the original conductor. If the square belongs to \(4R\), the exact remaining condition for a factor of four is

\[
\boxed{\Psi+\pi^\delta\Omega\in2R.}
\tag{33}
\]

This retains the secondary terms rather than inferring a factor of four from a modulo-two calculation. One can weaken (30) to cancellation of the weighted class evaluations in (29), at the cost of retaining the corresponding actual half-residue instead of the separate norm preimages.

A perfect original form does not automatically make \(\mathfrak w_a\) zero. The following finite algebra illustration identifies the missing premise. Take \(R=\mathbb Z_2\), a rank-two source with hyperbolic Gram matrix

\[
G=\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad
r_0=\begin{pmatrix}0&1\\1&0\end{pmatrix},
\qquad X(e_1)=1,\quad X(e_2)=0
\tag{34}
\]

on rank-one input and output with unit form. Here \(\delta_a=0\), \(\mathcal R=0\), \(\mathcal C=1\), and \(\mathcal D=1\). The tensor (23) is
\(e_1\otimes e_2+e_2\otimes e_1-e_1\otimes e_1-e_2\otimes e_2\), whose class is nonzero in (25). All finite form and adjoint identities hold. This is not a VOA realization or a counterexample to Lin–Pei; it shows that the pairing and symmetry hypotheses used in this reduction do not supply the required norm lift.

## Divided-translation radical

There is a separate comparison on the two original base lattices. Let

\[
D=T^{[N]}:L_N\longrightarrow L_{2N},\qquad
r_1=r_0\otimes1,\quad k=r_0\otimes r_0,
\tag{35}
\]

and assume the displayed divided operators preserve these lattices. Write \(O(d)=o_B(d)|_{H\otimes H}\) and \(\lambda(A)=\operatorname{Tr}(JA)\). The full second scalar kernel becomes a symmetric bilinear form after its original reflection is moved into the coevaluation:

\[
Q_{2N}(d,e)=\lambda\bigl(O(\tau k e)O(d)\bigr)
=\lambda\bigl(O(e)^*O(d)\bigr),\qquad
q_{2N}(d)=Q_{2N}(d,d).
\tag{36}
\]

The adjoint is now relative to \(\beta\otimes\beta\), and \(J\) is self-adjoint. This proves symmetry of (36). Its integrality follows from the original finite mode premise, not from perfection of that form. Contracting (36) with \((1\otimes r_1)\Gamma_{B_{2N}}\) is exactly the original selected second contraction.

For any homogeneous \(b\in B_N\), the derivative zero-mode identity is

\[
O(Db)=c_N O(b),\qquad
c_N=\binom{2N-1}{N}.
\tag{37}
\]

There is no sign because \(N\) is even. The factorial valuation identity gives

\[
v_2(c_N)=s_2(N)-1\ge1.
\tag{38}
\]

The inequality uses the actual auxiliary odd prime factor \(m\mid N\), so \(N\) is not a power of two. Consequently

\[
Q_{2N}(d,Db)\in2R,\qquad q_{2N}(Db)\in4R,
\tag{39}
\]

under the same mixed zero-mode integrality premise. Polarization now proves the genuine quotient statement

\[
\boxed{
q_{2N}\bmod4R\text{ factors through }L_{2N}/D(L_N).}
\tag{40}
\]

This holds for the actual, possibly nonprimitive image of \(D\); no saturation or inverse of \(D\) has been inserted.

There is also an exact coevaluation identity linking the grades. With
\(\mathsf C_s=(1\otimes r_1)\Gamma_{B_s}\)
and \(D^\dagger=L_1^{[N]}\), one has

\[
\boxed{
(D\otimes D)\mathsf C_N
=(DD^\dagger\otimes1)\mathsf C_{2N}.}
\tag{41}
\]

This is the ordinary adjoint transfer of a coevaluation; \(D\) commutes with \(r_1\). The operator \(DD^\dagger\) is not asserted to be an integral orthogonal projector. If \(c\) clears the two original coevaluations, then

\[
c\bigl(\mathsf C_{2N}-(D\otimes D)\mathsf C_N\bigr)
\tag{42}
\]

is an integral relative tensor. Replacing \(c\mathsf C_{2N}\) by (42) in its contraction with (36) changes the scalar by an element of \(4R\), by (37)–(39). Thus the second contraction has an original-lattice relative quadratic representative modulo four, with no divided-translation projector conductor. The first kernel is not identified with this representative; its actual singular returns remain in (2), (8), and (12).

## Retained stress-square term

The [actual symmetry record](charged-trace-symmetry.md#actual-even-survivor) gives the nondegenerate line
\(K(\omega_U\otimes\omega_U)\subset E_4\)
with quadratic selected trace

\[
z_{4,\,K(\omega_U\otimes\omega_U)}
=\frac{h^2\dim H}{144}.
\tag{43}
\]

The present Frobenius decomposition retains this term. The stress line in \(U_2\) contributes \(R_\omega=(h/12)I_H\) to \(\mathcal R_{2,0}\), and reflection fixes it. Its self-product in the grade-four kernel is

\[
\operatorname{Tr}(R_\omega^2)
=(\operatorname{Tr}R_\omega)^2-2e_2(R_\omega)
=\frac{h^2}{144}\left[(\dim H)^2-\dim H(\dim H-1)\right].
\tag{44}
\]

This equals (43). In the complete higher-grade row formula its translated occurrence carries the original derivative coefficients. The square term and the secondary term cannot be separately dropped at modulus four. Equation (44) concerns this actual stress-square component; it is not an evaluation of the full selected trace.

## Remaining arithmetic relation

The forward reduction is (12), with its original-conductor version (20). The square uses two actual single-block contractions. The reflection residue is the common original-discriminant class calculation (29), and an integral norm lift gives the stronger formula (32). The full second kernel additionally admits the relative quotient (40)–(42).

No universal cancellation of \(\pi^\delta\tau_{\mathrm{rel}}^2+\pi^\delta\Xi\) has been proved. The positive-level mode identities and reflected crossing can be applied to those now-specified terms, but neither an integral form nor reflection symmetry alone forces the required norm class or secondary residue to vanish. All actual coevaluations, top actions and finite lattice premises remain. No quasiprimary conductor, VOA-family scan, or unchanged proof audit was added. The universal Lin–Pei proposition remains unresolved.
