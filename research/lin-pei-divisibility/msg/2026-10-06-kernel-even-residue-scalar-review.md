# Scalar audit of the even fourth residue

This is an independent review of the [dual-theta gate](2026-10-06-arithmetic-even-dual-theta-gate.md), together with a formal obstruction to closing the remaining bit by its scalar modular conditions alone. The exact reformulation passes. A constant deformation preserves the stated scalar conditions and changes the target residue. It need not come from any actual lattice, binary gluing, or automorphism.

The full research entry and fixed problem remain the governing scope. The Markdown style skill is applied.

## Setup

Retain the hypotheses of the [even fourth-residue note](../work/order-eight-even-fourth-residue.md), and replace the seed by its completed even companion \(L_c\). In particular

\[
8\mid r,\qquad n=m+r/4,\qquad n,m\text{ odd},\qquad
0<r\le12m,\qquad \det Q=2^{4r}.
\]

The actual lattices satisfy

\[
Q^*\cap A_{\mathbb Q}=J,\qquad
J\text{ even unimodular of rank }24m,
\]

\[
\Theta_{L_c}\equiv\Theta_Q\pmod{16}.
\]

Use \(q=e^{2\pi i\tau}\), the standard theta-four normalization

\[
\theta_4(2\tau)=\frac{\eta(\tau)^2}{\eta(2\tau)},
\qquad
\theta_4(\tau)=\frac{\eta(\tau/2)^2}{\eta(\tau)},
\]

and define

\[
f=\Theta_Q\frac{\eta(\tau)^{8r-24n}}{\eta(2\tau)^{4r}},
\qquad c=f|S.
\]

The actual type-zero involution makes \(f\) a modular function for \(\Gamma_0(2)\), holomorphic away from the cusps.

## Exact transformation

The quotient between \(f\) and \(\Theta_Q/\eta^{24n}\) is

\[
\left(\frac{\eta(\tau)^2}{\eta(2\tau)}\right)^{4r}
=\theta_4(2\tau)^{4r}\equiv1\pmod{32}.
\]

The exponent here is \(4r\). An earlier draft wrote \(2r\); this harmless exact-normalization error has been corrected in the reviewed gate. Both exponents would give its stated coefficient congruence, but only \(4r\) gives the equality. Thus

\[
f\equiv Z_{L_c}\pmod{16}.
\tag{1}
\]

Poisson transformation contributes \(2^{-2r}\) from the theta determinant and \(2^{2r}\) from the eta quotient. The factors cancel, giving

\[
\boxed{
c=\Theta_{Q^*}\eta^{-24m}\theta_4(\tau)^{-2r}.
}
\tag{2}
\]

The exponent \(-2r\) in this opposite-cusp formula is correct. Since \(2r\) is divisible by sixteen,

\[
\theta_4(\tau)^{-2r}\equiv1\pmod{32\mathbb Z[[q^{1/2}]]}.
\tag{3}
\]

There is no omitted power of \(q\): the expansion of \(c\) starts at \(q^{-m}\), or at order \(-2m\) in the width-two local parameter.

## Weight-two residue

Put \(\mathcal D=E_2(\tau)-2E_2(2\tau)\). It has weight two on \(\Gamma_0(2)\), and direct quasimodular transformation gives

\[
\mathcal D|_2S=E_2(\tau)-\frac12E_2(\tau/2).
\]

The cusp widths are one and two. The residue theorem therefore gives the exact identity

\[
0=\operatorname{CT}(f\mathcal D)
+\operatorname{CT}\!\left(c(2E_2(\tau)-E_2(\tau/2))\right).
\tag{4}
\]

There is no interior pole. At an elliptic point the corresponding invariant differential is holomorphic, so there is no additional residue.

Write \(C_X=\operatorname{CT}(E_2Z_X)\). Equation (1), \(2E_2(2\tau)\equiv2\pmod{16}\), and \(24\mid\operatorname{CT}Z_{L_c}\) imply

\[
\operatorname{CT}(f\mathcal D)\equiv C_{L_c}\pmod{16}.
\tag{5}
\]

For the other term, let \(S_1(\tau)=\sum_{k\ge1}\sigma_1(k)q^k\). Modulo sixteen,

\[
2E_2(\tau)-E_2(\tau/2)\equiv1+8S_1(\tau/2),
\qquad E_2(\tau)\equiv1+8S_1(\tau).
\]

Antipodal pairing gives \(\Theta_{Q^*}\equiv\Theta_J\equiv1\pmod2\), including in their half-integral-power expansions. Consequently

\[
\begin{aligned}
&\operatorname{CT}\!\left(c(2E_2-E_2(\tau/2))\right)-C_J\\
&\quad\equiv
\operatorname{CT}\!\left(\eta^{-24m}(\Theta_{Q^*}-\Theta_J)\right)
+8\operatorname{CT}\!\left(\eta^{-24m}(S_1(\tau/2)-S_1(\tau))\right)
\pmod{16}.
\end{aligned}
\]

The last term vanishes modulo sixteen. The eta factor has integral powers, so only the even-index terms of \(S_1(\tau/2)\) contribute; their parity is unchanged because \(\sigma_1(2k)\equiv\sigma_1(k)\pmod2\). Thus (4)–(5) prove

\[
\boxed{
C_{L_c}+C_J\equiv
-\operatorname{CT}\!\left(\eta^{-24m}(\Theta_{Q^*}-\Theta_J)\right)
\pmod{16}.
}
\tag{6}
\]

This is a proved reformulation. The difference on the right counts the actual dual momenta with nonzero \(F\)-component. Their generic signed \(\nu\)-orbits have eight elements; that fact alone does not provide the extra factor of two. The pure-\(F\) contribution also remains.

## Constant deformation

Define the eta quotient

\[
\mathcal H(\tau)=\eta(\tau)^{24m-2r}\eta(2\tau)^{4r}.
\tag{7}
\]

Its exponents are nonnegative because \(r\le12m\). Its weight is

\[
k=\frac{24m-2r+4r}{2}=12m+r
=\frac{\operatorname{rank}Q}{2}.
\]

The eta congruence conditions are

\[
(24m-2r)+2(4r)=24n,\qquad
2(24m-2r)+4r=48m.
\]

Its character is trivial: \(k\) is even and \(2^{4r}\) is a square. The cusp orders are \(n\) at infinity and \(2m\) at the width-two cusp zero. Equivalently, \(\mathcal H|_kS\) starts at \(q^m\). Hence \(\mathcal H\) is a holomorphic cusp form on \(\Gamma_0(2)\), with integral expansion at infinity. Its role can also be seen directly from

\[
f=\frac{\Theta_Q}{\mathcal H}.
\tag{8}
\]

Make the simultaneous formal changes

\[
\boxed{
\Theta_Q'=\Theta_Q+24\mathcal H,\qquad
\Theta_{L_c}'=\Theta_{L_c}+24\Delta^n,
}
\tag{9}
\]

and leave \(J\) fixed. Then

\[
f'=f+24,\qquad c'=c+24
\tag{10}
\]

exactly. Thus the scalar modular covariance, the two cusp principal parts, and cusp integrality are preserved. The leading theta constants remain one.

The companion congruence is preserved as well. Indeed

\[
\frac{\mathcal H}{\Delta^n}
=\left(\frac{\eta(2\tau)}{\eta(\tau)^2}\right)^{4r}
=\theta_4(2\tau)^{-4r}\equiv1\pmod2.
\]

Therefore \(24\mathcal H\equiv24\Delta^n\pmod{16}\), and

\[
\Theta_{L_c}'\equiv\Theta_Q'\pmod{16}.
\tag{11}
\]

On the level-one side this simply gives

\[
Z_{L_c}'=Z_{L_c}+24,\qquad
P_{L_c}'(T)=P_{L_c}(T)+24.
\tag{12}
\]

It preserves integrality and the established divisibility of the ordinary polynomial constant by twenty-four, but changes

\[
P_{L_c}(0)+P_J(0)\pmod{48}
\]

by twenty-four.

For comparison with (6), the induced formal opposite-cusp theta change is

\[
\Theta_{Q^*}'-\Theta_{Q^*}
=24\eta^{24m}\theta_4(\tau)^{2r}.
\]

Its coefficients are divisible by eight, so the available generic eight-orbit divisibility is preserved. Nevertheless its contribution to the unweighted constant in (6) is exactly

\[
24\operatorname{CT}\theta_4(\tau)^{2r}=24,
\]

which changes that constant by eight modulo sixteen, as required by (12).

## Scope and review

The scalar conditions just listed cannot force the remaining cancellation. An argument using the actual binary fiber product \(Q\subset P_F\perp J\) would need additional information that excludes (9), such as an identity for its individual coset theta functions or a stronger constraint on their coefficients.

No lattice is claimed to realize the formal primed series. In particular, the deformation does not preserve an actual gluing realization, an actual order-four action on a Gram lattice, or all the additional operator and positivity data of a lattice VOA. It is not a counterexample to the desired divisibility. It shows only that the displayed scalar \(\Gamma_0(2)\) and companion-theta data leave one constant coefficient free.

The gaussian_model_whole_review agent independently derived the residue normalization and the constant deformation, arranged a further independent check of the eta quotient and its companion congruence, and passed a final readback of this complete saved file. The arithmetic supervisor independently checked the positive cusp orders and character and also passed a complete saved-file readback. Lacia freshly checked the corrected saved dual-theta gate and the complete derivation above. **Review: PASS for the reformulation and scalar obstruction; the actual-lattice residue remains open.**
