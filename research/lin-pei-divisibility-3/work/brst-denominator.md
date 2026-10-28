# Borcherds multiplier and shifted BRST obstruction

The Lin–Pei residue has an exact interpretation as the multiplier of a scalar Borcherds product. The usual product exists for every integral character polynomial, including formal characters with a forbidden residue. A critical BRST construction also exists at every central charge \(24n\), without positivity, but its Euler multiplicity is centered at a nonzero momentum while its OPE grading remains additive. These two facts identify a concrete missing comparison: criticality and integral BRST indices do not by themselves give the unshifted automorphic denominator or trivialize its multiplier.

This note gives derivations for the multiplier and the shifted BRST index. It does not prove the universal divisibility assertion. The new derivations have not received an independent proof review.

## Scalar product

Write

\[
f(\tau)=Z_V(\tau)=\sum_{k\ge-n}c(k)q^k,
\qquad D=c(0)=\dim V_n.
\]

Only \(f\in\mathbb Z[j]\) is needed in this section. Let \(J=j-744\), and let \(J_r=rT_rJ=q^{-r}+O(q)\) be the normalized Faber function. Then

\[
f=D+\sum_{r=1}^{n}c(-r)J_r.
\tag{1}
\]

Indeed, subtracting the right side leaves a holomorphic modular function with zero constant coefficient. The Hecke convention is

\[
rT_rg(\tau)=\sum_{ad=r}\sum_{b=0}^{d-1}
g\!\left(\frac{a\tau+b}{d}\right).
\]

Define the full determinant-\(r\) modular polynomial by

\[
\mathcal H_r(j(z_1),j(z_2))
=\prod_{ad=r}\prod_{b=0}^{d-1}
\left(j(z_1)-j\!\left(\frac{az_2+b}{d}\right)\right).
\tag{2}
\]

Here all determinant-\(r\) cosets are included, not just primitive matrices. The factors are permuted by the modular group in the second variable; the product is separately invariant in both variables. Its coefficients are rational integers, as follows from its integral cyclotomic Fourier expansion and Galois invariance. Its degree in the first \(j\)-variable is \(\sigma_1(r)\).

The \(II_{2,2}\) scalar Borcherds product, with a fixed chamber and normalization, is

\[
\boxed{
\Psi_f(z_1,z_2)
=\eta(z_1)^D\eta(z_2)^D
\prod_{r=1}^{n}\mathcal H_r(j(z_1),j(z_2))^{c(-r)}.}
\tag{3}
\]

One way to obtain (3) is to use multiplicativity of the lift in (1). The lift of 1 is \(\eta(z_1)\eta(z_2)\), directly from its two isotropic product factors. The lift of \(J\) is \(j(z_1)-j(z_2)\). Applying the determinant-\(r\) multiplicative Hecke operation gives (2). Equivalently, expanding logarithms of those finite products gives the coefficients of the lift of \(rT_rJ\). The general existence and weight statement is [Borcherds, *Automorphic forms with singularities on Grassmannians*, Theorem 13.3; Example 13.5 identifies the lift of \(J\)](https://math.berkeley.edu/~reb/papers/aut/aut.pdf).

The power \(\Psi_f^{2n}\) has integral weight \(nD\) in each modular variable. Let

\[
\eta(\gamma z)^2=\chi_\eta(\gamma)(cz+d)\eta(z)^2,
\qquad \gamma=\begin{pmatrix}a&b\\c&d\end{pmatrix}\in SL_2(\mathbb Z).
\]

The character \(\chi_\eta\) has order twelve, with

\[
\chi_\eta(T)=e^{2\pi i/12},\qquad
\chi_\eta(S)=-i.
\]

Since the polynomial factor in (3) is modular invariant, the multiplier in either variable is exactly

\[
\boxed{\chi_\eta^{\,nD},\qquad
\operatorname{ord}(\chi_\eta^{\,nD})=
\frac{12}{\gcd(12,nD)}.}
\tag{4}
\]

Thus the target is equivalent to triviality of this multiplier on the product subgroup \(SL_2(\mathbb Z)\times SL_2(\mathbb Z)\). This statement does not assert a trivial character on every extra component of the full orthogonal group.

The Weyl vector in the chamber where \(\operatorname{Im}z_1\) is sufficiently larger than \(\operatorname{Im}z_2\) has coordinates

\[
\rho_f=
\left(\frac D{24}-\sum_{r=1}^{n}\sigma_1(r)c(-r),\;
\frac D{24}\right).
\tag{5}
\]

The first coordinate follows from the leading \(q_1^{-\sigma_1(r)}\) of (2); its remaining leading coefficient is one. The second comes from the eta factor. Consequently

\[
\boxed{2n\rho_f\in\mathbb Z^2
\quad\Longleftrightarrow\quad 12\mid nD.}
\tag{6}
\]

This is a precise arithmetic reformulation, rather than an independent integrality theorem for \(\rho_f\).

## Limitation of the scalar lift

Replacing \(f\) by \(f+1\) preserves every polar coefficient, and therefore every interior divisor and its multiplicity in (3), while

\[
\Psi_{f+1}=\eta(z_1)\eta(z_2)\Psi_f.
\tag{7}
\]

Both lifts exist. The integral exponents in their infinite products also remain integral. Their cusp multipliers differ by the basic eta multiplier. In particular, existence of the lift, integral divisor multiplicity, and finite order of the character cannot force the Lin–Pei residue. Borcherds explicitly permits nontrivial characters in Theorem 13.3 and its subsequent remark.

For a positive integral formal character, addition of one also preserves coefficient positivity and the complete polar part. This operation is not claimed to preserve VOA realizability. It shows exactly where a theorem about actual OPE data must enter: a construction from an eligible VOA must trivialize (4), or put \(2n\rho_f\) in the integral translation lattice for a reason unavailable to arbitrary \(f\in\mathbb Z[j]\).

## Critical BRST construction at general charge

Let \(U=II_{1,1}=\mathbb Ze\oplus\mathbb Zf\), with \(e^2=f^2=0\), \(e\cdot f=1\). For \(n\ge2\), take

\[
Q=e+(n-1)f,\qquad Q^2=2(n-1).
\]

Change the conformal vector of the lattice vertex algebra to

\[
\omega_{U,Q}=\omega_U+Q(-2)\mathbf1.
\]

The resulting Virasoro operator and momentum ground-state weight are

\[
L_m^Q=L_m^0-(m+1)Q_m,
\quad c_{U,Q}=2-12Q^2=26-24n,
\quad h_Q(\alpha)=\frac{\alpha^2}{2}-(Q,\alpha).
\tag{8}
\]

These are the conformal-shift formulas of [Dong–Mason, *Shifted Vertex Operator Algebras*, §3](https://arxiv.org/html/math/0411526v1), here applied directly to the momentum-graded indefinite lattice vertex algebra. The full state space is not a positive-energy VOA. Each fixed momentum sector is bounded below and has finite-dimensional graded pieces, which is all the coefficient calculation below uses.

The matter algebra \(V\otimes V_{U,Q}\) has charge 26. Tensoring with the ordinary \(bc\) system gives a nilpotent BRST differential. This does not require a positive Hermitian form. The general cohomological product and bracket construction is [Lian–Zuckerman, *New Perspectives on the BRST-algebraic Structure of String Theory*, §2](https://arxiv.org/html/hep-th/9211072v1). Its operations preserve additive momentum because the BRST current and the ghost fields have momentum zero.

For \(n=1\), one can take \(Q=0\), recovering the ordinary critical construction. The obstruction below concerns \(n\ge2\).

## Exact relative Euler index

Use ghost number zero and conformal weight zero for the \(SL_2\)-invariant ghost vacuum. The relative ghost Fock space is \(\ker b_0\), so its generators omit \(c_0\). Its supercharacter is

\[
\begin{aligned}
\sum_g(-1)^g\operatorname{Tr}_{\mathcal F_{\rm rel}^g}q^{L_0}
&=(1-q^{-1})(1-q)\prod_{m\ge2}(1-q^m)^2\\
&=-q^{-1}\prod_{m\ge1}(1-q^m)^2.
\end{aligned}
\tag{9}
\]

Here \(c_1\) contributes \(1-q^{-1}\), \(c_{-1}\) contributes \(1-q\), and \(b_{-m},c_{-m}\), \(m\ge2\), supply the remaining factors. Multiplication by the two Heisenberg oscillator characters cancels the product exactly. Taking total \(L_0=0\) therefore yields the finite relative Euler index

\[
\begin{aligned}
I_Q(\alpha)
&:=\sum_g(-1)^{g+1}\dim H^g_{\rm rel}(\alpha)\\
&=[q^0]\;q^{h_Q(\alpha)-1}\sum_{m\ge0}\dim V_mq^m\\
&=\dim V_{\,n-(\alpha-Q)^2/2}
=c\!\left(-\frac{(\alpha-Q)^2}{2}\right).
\end{aligned}
\tag{10}
\]

An out-of-range state dimension is zero. At every fixed \(\alpha\), the total-weight-zero relative complex is finite-dimensional: matter energy is bounded below, and the smallest ghost energy is \(-1\). Thus Euler–Poincaré in (10) does not require a no-ghost vanishing theorem or concentration in one ghost number. In particular, this is an actual index calculation for every eligible \(V\), including the nonunitary case.

## Additive grading obstruction

Equation (10) gives exactly the coefficients of \(f\) after recentering the momentum at \(Q\). That recentering fails to preserve the OPE grading. If \(\widetilde H_\beta=H_{\beta+Q}\), any OPE-induced bracket has

\[
\boxed{
[\widetilde H_\beta,\widetilde H_\gamma]
\subseteq\widetilde H_{\beta+\gamma+Q},}
\tag{11}
\]

wherever that bracket is defined. This holds for the absolute Lian–Zuckerman bracket and for any induced operation on a relative subquotient. Retaining other ghost numbers does not change the momentum shift.

There is a direct asymmetry in the original additive grading:

\[
\boxed{I_Q(Q)=D>0,\qquad
H^g_{\rm rel}(-Q)=0\quad\text{for every }g.}
\tag{12}
\]

For the second statement, \(h_Q(-Q)=3(n-1)\); even the ghost state of smallest energy leaves total energy at least \(3(n-1)-1>0\). For the first, (10) applies and \(V_n\ne0\) for \(n\ge2\), already from the nonzero Virasoro descendants of the conformal vector. Equivalently, its putative opposite multiplicity would be \(\dim V_{4-3n}=0\).

Thus the relative index is not the root multiplicity of a symmetrizable Lie algebra with a nondegenerate invariant form pairing opposite additive momenta. The background-charge contragredient pairing instead pairs \(\alpha\) with \(2Q-\alpha\). This follows directly from the adjoint of a Heisenberg zero mode:

\[
h_0^\dagger=-h_0+2(Q,h)I.
\tag{13}
\]

The same issue is visible before taking BRST cohomology. Since

\[
L_1^Qh(-1)\mathbf1=-2(Q,h)\mathbf1,
\]

Virasoro invariance forces \(B(\mathbf1,\mathbf1)=0\) for every invariant bilinear form when \(Q\ne0\). This excludes a vacuum-normalized form, not every possible invariant form; a shifted form can pair the vacuum with momentum \(2Q\).

Nor can an invertible ghost-number-zero cohomology class of momentum \(-Q\) repair (11) by multiplication. Its entire relative complex is already zero by (12). Even before imposing the differential, a ghost-number-zero state has ghost energy at least zero, so it cannot cancel \(h_Q(-Q)>0\).

These are explicit obstructions to identifying this particular critical BRST construction with the scalar product (3). They do not exclude all modified BRST constructions, screening extensions, curved products, or other kinds of denominator identity. Such a modification would have to change the momentum operation or add new cohomology and then establish a new comparison with the original character and its multiplier.

## A separate lattice criterion

Borcherds [Theorem 11.2](https://math.berkeley.edu/~reb/papers/aut/aut.pdf) gives a useful different statement. Let \(K\) be a positive definite even lattice and let \(N\mathbb Z\) be the ideal generated by \((K,K)\). If a dual-Weil-representation modular form \(F\), of weight \(-\operatorname{rank}(K)/2\), is weakly holomorphic with integral polar coefficients, then

\[
24\mid N\,[q^0]\langle F,\Theta_K\rangle.
\tag{14}
\]

Consequently an actual theta decomposition \(Z_V=\langle F,\Theta_K\rangle\) satisfying those premises proves the target whenever \(N\mid2n\). Existence of such a decomposition with the required lattice content is an additional hypothesis, especially when \(V_1=0\).

Artificial tensoring by the charge-24 lattice theory \(E_8^3\) gives \(F=f/\Delta\), \(\Theta_K=E_4^3\), and hence only

\[
24\mid[q^0]\,j f.
\]

That congruence already holds for every \(f\in\mathbb Z[j]\) and cannot constrain \(D\). The available lattice theorem therefore does not automatically repair the shifted BRST obstruction.

## Remaining mechanism

The next useful theorem would construct from actual VOA multiplication either a trivialization of \(\chi_\eta^{nD}\), or an unshifted integral denominator whose Weyl vector is \(2n\rho_f\). The background-charge construction gives the exact desired integer as an Euler index, but (11)–(13) prevent importing the ordinary Borcherds root-lattice argument. The universal problem remains unresolved.
