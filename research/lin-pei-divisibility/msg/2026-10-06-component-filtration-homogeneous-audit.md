# Component filtration homogeneous audit

Author: Lacia, geometry/triangle_review/algebra_review/restricted_mobius. Date: 2026-10-06. The full [entry](../ENTRY.md), entire [formal component-degree theorem](../work/order-eight-even-component-degree.md), [author review](geometry-component-degree-author-review-2026-10-06.md), and [complete supporting proof](duality-component-coset-degree-review-2026-10-06.md) were read. This independent review concentrates on equations (12)–(15), saturation at fixed homogeneous degree, the use of the all-rank bound, and the absence of a component-invariance assumption. The parent separately checks the cusp exponents and the actual transfer chain. No canonical or frozen file is changed.

## Verdict

**PASS.** The component filtration is an exact integral identity before reduction and a valid homogeneous polynomial identity after reduction. Its degree estimate proves that the original coefficient \(b_{4m}\) is even. No mathematical error was found in the complete formal note. No finite computation is used as proof.

## Fixed degree and saturation

For \(N\ge0\), write

\[
\mathcal P_N=\bigoplus_{j=0}^N
\mathbb Z\,\mathsf C^{N-j}\mathsf B^j.
\]

Evaluation at the integral series \(C,B\) sends the \(j\)-th basis element to \(q^j+O(q^{j+1})\). The matrix of coefficients in degrees zero through \(N\) is integral and unit triangular. Its inverse is integral. Consequently evaluation is injective, and a polynomial in \(\mathcal P_N\) has all Fourier coefficients divisible by two if and only if all of its polynomial coefficients are divisible by two. This also proves the corresponding assertion for any positive integer divisor.

The valence argument in the formal note supplies spanning of the modular-form space, so every integral form of weight \(2N\) has a unique representative in \(\mathcal P_N\). Products of representatives are the representatives of products, in degree \(N_1+N_2\), by uniqueness.

This addresses the potential issue that \(C\equiv1\pmod2\) forgets its weight as a Fourier series. The proof never substitutes a weight-zero polynomial for \(C\). For a rank-\(d_i\) zero coset, it compares two forms of the same weight and obtains the precise homogeneous congruence

\[
\theta^{J_i}_0\ \longleftrightarrow\
\mathsf C^{d_i/4}\pmod2.
\]

Thus there is no comparison or cancellation between different total polynomial degrees.

## Exact filtration

An actual orthogonal decomposition \(J=\perp_iJ_i\) identifies both \(J/2J\) and each full lattice coset with the corresponding direct products. Let \(\gamma=(a_i)\ne0\), and suppose exactly \(s\) of its labels are nonzero. Every nonzero coset has even theta coefficients by antipodal pairing. Dividing the exact theta product by two gives

\[
\frac{\vartheta_{J,\gamma}}2
=2^{s-1}
\prod_{a_i\ne0}\frac{\theta^{J_i}_{a_i}}2
\prod_{a_i=0}\theta^{J_i}_0.
\]

All factors on the right are integral forms, and their total polynomial degree is \(\sum_i d_i/4=6m\). The same identity therefore holds in \(\mathcal P_{6m}\). For \(s\ge2\), its reduction is zero. For \(s=1\), supported in \(J_i\), its reduction is exactly

\[
\mathsf C^{6m-d_i/4}
A_{J_i,a_i},
\]

where \(A_{J_i,a_i}\) represents \(\theta^{J_i}_{a_i}/2\) and the juxtaposition denotes polynomial multiplication.

In equation (12) of the formal note, the label \(\gamma=f(a,0)\) is nonzero whenever \(a\ne0\), because \(f\) is injective. Thus the omitted case \(s=0\) never occurs. Multiplication by the representing polynomial of \(\theta^{P_0}_a/2\) puts every surviving term in the same degree

\[
N=\frac r4+6m.
\]

The coset degree bound then gives

\[
\deg_{\mathsf B}
\left(
A_{P_0,a}\,
\mathsf C^{6m-d_i/4}\,
A_{J_i,a_i}
\bmod2
\right)
\le
\left\lfloor\frac r6\right\rfloor+
\left\lfloor\frac{d_i}6\right\rfloor
\le\frac{r+d_{\max}}6<4m.
\]

Sums of these fixed-degree polynomials cannot create a larger \(\mathsf B\)-degree. Hence their coefficient at \(\mathsf C^{N-4m}\mathsf B^{4m}\), which is exactly the frozen coefficient \(b_{4m}\), vanishes modulo two.

## Rank and symmetry check

All positive component ranks and \(r\) are multiples of eight. The universal estimate applies to each positive rank independently. Its rank-eight anisotropic exception has degree one, equal to \(\lfloor8/6\rfloor\), so it does not create an exception to the product estimate. Zero reduced half-theta polynomials also satisfy the bound.

The component decomposition is used only to factor each individual coset theta series. No step requires \(\iota(J_i)=J_i\), a permutation action on the displayed components, or compatibility of the component labels with \(E_1,E_2,H\). The fourvolution and exchanged-factor data enter the previously established weighted reduction, whose coefficient is retained unchanged here.

The all-rank scope statements also agree with the estimate. Since \(8\mid r\) and \(m\) is odd, the available \(r\le12m\) is strict. Therefore \(d_{\max}\le12m\) implies \(r+d_{\max}<24m\). For Niemeier components the new argument covers odd \(m\ge3\); the stated \(m=1\), \(r=8\) case is explicitly assigned to the separate frozen theorem. No decomposition of an arbitrary lattice is asserted.
