# Screening repair of the centered BRST grading

An actual screening operator of total momentum \(-Q\) can be constructed for every \(n\ge2\). For even \(n\), it gives an isomorphism between two complete BRST momentum sectors of Euler index \(\dim V_n\). For odd \(n\), a universal screening involving the stress tensor gives the required momentum and acts by an explicit nonzero scalar on the critical Virasoro-primary subspace. These comparisons repair part of the momentum mismatch in [the original BRST construction](brst-denominator.md). They do not yet construct a centered Lie bracket or trivialize the eta multiplier.

The constructions use the actual VOA \(V\), of central charge \(24n\), and require no unitary structure. The new derivations have not received an independent proof review.

## Setup

Put
\[
U=\mathbb Ze\oplus\mathbb Zf,\quad e^2=f^2=0,\quad(e,f)=1,\quad
Q=e+(n-1)f.
\]
The shifted lattice conformal structure has
\[
h_Q(ae+bf)=ab-(n-1)a-b,\qquad c_{U,Q}=26-24n. \tag{1}
\]
Let \(\mathcal F_\alpha\) denote its momentum-\(\alpha\) Heisenberg Fock space. A conformal-weight-one primary \(\sigma\) has a zero mode commuting with all Virasoro operators. Tensoring it with the identity on the ghost factor gives a BRST chain map of ghost degree zero and momentum shift equal to that of \(\sigma\). This concerns an operator between sectors; it does not require a physical state at that momentum.

The relative index is
\[
I(\alpha)=\sum_g(-1)^{g+1}\dim H^g_{\mathrm{rel}}(\alpha)
=c\!\left(-\frac{(\alpha-Q)^2}{2}\right), \tag{2}
\]
where \(Z_V=\sum c(j)q^j\) and \(c(0)=D=\dim V_n\).

The scalar normalization of each displayed screening path is chosen so that its common lattice-cocycle factor on the indicated source sector is one. Without this convention the stated matrix coefficients acquire the same nonzero cocycle scalar.

## Pure screening charge

A pure exponential \(e^s\), \(s=ae+bf\in U\), has conformal weight one exactly when
\[
\boxed{(a-1)(b-n+1)=n.} \tag{3}
\]
It is automatically primary. Thus its screening charges are determined by the signed divisors of \(n\).

For odd \(n\), both factors in (3) are odd, so \(a\) is even. Every integral sum of pure screening charges then has even \(e\)-coordinate and cannot equal \(-Q\). The stress-tensor construction below removes this restriction.

For even \(n\), define
\[
s_0=-f,\qquad s_1=-e+\left(\frac n2-1\right)f,\qquad
k=\frac{3n}{2}-2.
\]
Then
\[
h_Q(s_0)=h_Q(s_1)=1,\qquad (s_0,s_1)=1,\qquad s_1+ks_0=-Q. \tag{4}
\]
The exponential fields have regular mutual OPE, so their zero modes \(S_0,S_1\) commute. Hence
\[
S=S_1S_0^k \tag{5}
\]
is an actual degree-zero BRST chain map of momentum \(-Q\).

## Null screening isomorphism

The map \(S_0=(e^{-f})_0\) is an isomorphism
\[
\boxed{\mathcal F_{e+bf}\longrightarrow\mathcal F_{e+(b-1)f}} \tag{6}
\]
for every complex \(b\) for which the indicated Fock intertwiner is taken. In particular, it applies to all integer sectors used here.

More generally, suppose \(s^2=0\), \((s,\alpha)=-1\), and choose a conjugate isotropic vector \(t\) with \((s,t)=1\). Identify the oscillator polynomial spaces of \(\mathcal F_\alpha\) and \(\mathcal F_{\alpha+s}\). Up to a nonzero cocycle scalar, the zero mode is
\[
P\longmapsto
[z^0]\exp\left(\sum_{m>0}\frac{s_{-m}}m z^m\right)
P(t_{-m}-z^{-m},s_{-m}). \tag{7}
\]
The leading term is \(P\); every other term removes at least one \(t\)-oscillator and introduces only \(s\)-oscillators. Thus the operator is \(I+N\), with \(N\) nilpotent on each finite oscillator level. Its inverse there is a finite geometric series. The screening property makes this a Virasoro-module isomorphism. No positivity or irreducibility is used.

This is a characteristic-zero statement. Equation (7) alone does not say the inverse preserves an independently specified integral lattice.

## Even charge comparison

Set
\[
\alpha_+=e+2(n-1)f,\qquad \alpha_-=(n-1)f. \tag{8}
\]
The map (5) is a Virasoro-module isomorphism
\[
\boxed{\mathcal F_{\alpha_+}\xrightarrow{\ \sim\ }\mathcal F_{\alpha_-}.} \tag{9}
\]
The \(k\) null screenings first take the ground state to that of \(\mathcal F_{e+(n/2)f}\). At this momentum the pairing with \(s_1\) is \(-1\), so \(S_1\) has a nonzero ground-state coefficient.

For \(n=2\), \(s_1=-e\) is also null, and (7) applies. For even \(n\ge4\), split the Heisenberg space orthogonally into the \(s_1\) direction and its complement. The complement is unchanged by \(S_1\). The parallel one-boson Virasoro central charge and highest weight on both sides are
\[
c_\parallel=1+\frac{3n^2}{n-2}
=25+\frac{3(n-4)^2}{n-2}\ge25,\qquad
h_\parallel=\frac{n-1}{2(n-2)}>0. \tag{10}
\]
Both parallel Fock modules are irreducible Verma modules. Indeed, write \(c_\parallel=1+6(b+b^{-1})^2\) with \(b>0\). Every degenerate highest weight is
\[
h_{r,s}=\frac{(b+b^{-1})^2-(rb+sb^{-1})^2}{4}\le0,\qquad r,s\ge1.
\]
The positive \(h_\parallel\) is therefore nondegenerate by the Kac determinant. The map from its Verma module to the Fock module is injective, and equality of their oscillator characters makes it surjective. The nonzero screening between the two parallel modules is an isomorphism. A primary reference for the determinant criterion is [Gorelik–Kac, *On simplicity of vacuum modules*, the Virasoro determinant discussion](https://www.wisdom.weizmann.ac.il/~gorelik/simp.pdf).

Tensoring (9) with \(V\) and the ghost system gives an isomorphism of complete BRST complexes, preserving the relative condition and every ghost degree. Since
\[
\alpha_+-Q=(n-1)f,\qquad \alpha_--Q=-e,
\]
both centered momenta are isotropic. Thus (9) compares actual cohomology groups of the same index \(D\).

## Failure of the reflection power

The two centered momenta in (9) are interchanged by reflection in \(Q\), which is integral on \(\mathbb Ze\oplus\mathbb Z(n-1)f\). Powers of \(S\) nevertheless do not supply a reflection intertwiner on all its sectors.

For even \(n\ge4\), put \(t=(n-2)/2\), and take
\[
\alpha_r=e+(r+1)(n-1)f,\qquad r\ge2.
\]
Its centered momentum is \(r(n-1)f\); reflection is the shift \(\alpha_r\mapsto\alpha_r-rQ\). The endpoint Fock ground states have equal conformal weights.

Because \(S_0,S_1\) commute, \(S^r=S_1^rS_0^{kr}\). The null screenings take the first ground state to another ground state \(e^{\alpha'_r}\), but
\[
(s_1,\alpha'_r)=(r-1)t-1\ge0. \tag{11}
\]
The field \(Y(e^{s_1},z)e^{\alpha'_r}\) has no negative power of \(z\), so its zero mode vanishes:
\[
\boxed{S^r e^{\alpha_r}=0\qquad(n\ge4\text{ even},\ r\ge2).} \tag{12}
\]
Thus \(S^r\) is not an isomorphism of the reflected Fock sectors. Reordering the zero modes does not help. A different contour or renormalized screening would require a new operator and normalization.

## Odd charge repair by the stress tensor

For odd \(n\ge3\), take
\[
s=-e+\frac{n+1}{2}f,\qquad h_Q(s)=-2,\qquad k=\frac{3n-1}{2}. \tag{13}
\]
There is a universal weight-one primary
\[
\boxed{\begin{aligned}
\sigma={}&(T\omega)\otimes e^s+\frac43\,\omega\otimes f_{-1}e^s\\
&+\mathbf1\otimes\left[
\frac{16n}{5}(f_{-3}+f_{-2}f_{-1})
+\frac{32n}{45}f_{-1}^3\right]e^s.
\end{aligned}} \tag{14}
\]
Here \(T=L_{-1}\) on \(V\), and \(\omega\) is its original conformal vector.

Write the four coefficients after \(T\omega\) as \(A,B,C,E\). Since \((f,s)=-1\), \((f,Q)=1\), and \(f^2=0\), the primary conditions reduce to
\[
\begin{array}{ll}
L_1:&4-3A=0,\quad3B-3C=0,\quad2C-9E=0,\\
L_2:&12nA+3B-8C=0,\\
L_3:&48n-15B=0.
\end{array} \tag{15}
\]
Their solution is (14); higher positive Virasoro modes vanish by degree. This directly proves the screening property.

The field \(e^{-f}\) has regular OPE with \(\sigma\): its pairing with \(s\) is \(1\), and all auxiliary oscillators in (14) are in the null \(f\) direction. Consequently \(S_0\) and \(\sigma_0\) commute, and
\[
\boxed{S_{\mathrm{odd}}=\sigma_0S_0^k} \tag{16}
\]
has ghost degree zero and total momentum \(s-kf=-Q\).

It is nonzero. On the ground state at \(\alpha_+\), the intermediate momentum after \(S_0^k\) is \(e+(n-3)f/2\), whose pairing with \(s\) is \(2\). The ground-state coefficient at \(\alpha_-\) is
\[
\frac{16n}{5}-\frac{16n}{5}+\frac{32n}{45}=\frac{32n}{45}\ne0. \tag{17}
\]
The terms come from \(\tfrac12\partial^2f\), \((\partial f)f\), and \(f^3\). This proves a nonzero chain operator between the same two sectors of index \(D\). It does not prove that it induces an isomorphism on their full cohomology.

## Exact action on a critical primary

For a Virasoro primary \(v\in V_n\), the state \(c_1v\otimes e^{\alpha_+}\) is already a closed physical representative, and
\[
\boxed{
S_{\mathrm{odd}}\bigl(c_1v\otimes e^{\alpha_+}\bigr)
=\frac{2n}{45}\,c_1v\otimes e^{\alpha_-}.} \tag{18}
\]
After the null screenings the exponential contributes \(z^2\). The \(T\omega\) field contributes \(-2L_0\) to the residue, the \(\omega f_{-1}\) term contributes \(\tfrac43L_0\), and the last three terms contribute \(32n/45\). Every other possible residue contains \(L_m v\) with \(m>0\), which vanishes. Negative matter modes would require negative auxiliary oscillator level. The scalar is therefore
\[
-2n+\frac43n+\frac{32n}{45}=\frac{2n}{45}.
\]
Thus the integral-coefficient state \(45\sigma\) acts by \(2n\) on this primary subspace. A general vector of \(V_n\) needs longitudinal corrections to be physical, and those corrections can contribute to the screened trace. Equation (18) must not be extended to the full \(D\)-dimensional space without that calculation.

## Critical relative cohomology

The index at momentum \(Q\) can be upgraded to a vector-space statement:
\[
\boxed{H^1_{\mathrm{rel}}(Q)\simeq V_n,\qquad
H^g_{\mathrm{rel}}(Q)=0\quad(g\ne1).} \tag{19}
\]
In the light-cone filtration, the leading relative differential has coefficients \(P_m=\alpha^+-(m+1)Q^+\). At \(\alpha=Q\), choose \(Q^+=1\), giving \(P_m=-m\ne0\) for every nonzero integer \(m\). The quartet contraction removes both longitudinal oscillator families and the nonzero ghost oscillators, leaving \(V\otimes c_1e^Q\). Total conformal weight zero selects \(V_n\). The filtration is finite at fixed total level; its first cohomology page has one ghost degree, so no later differential survives.

This is the algebraic contracting-homotopy argument in [*BRST cohomology of timelike Liouville theory*, §3.3–3.4, equations (3.31)–(3.37)](https://arxiv.org/html/2002.01722v2). It uses inverse nonzero \(P_m\), not a positive Hermitian form. The later physical restriction to Hermitian momenta in that paper is unnecessary here. No integral contraction is claimed.

## Remaining bracket and arithmetic condition

The screening maps are genuine charge repairs, but a centered bracket \(S[x,y]\) still needs Jacobi. Being a BRST chain map does not automatically make its Jacobiator a BRST boundary. On cohomology, a higher \(L_\infty\) operation cannot compensate a nonzero Jacobiator because the induced differential is zero.

Taking a screening cone also changes the index. With the convention
\[
\operatorname{Cone}\!\left(S:C_{\mathrm{rel}}(\alpha+Q)
\longrightarrow C_{\mathrm{rel}}(\alpha)\right),
\]
the shifted Euler index is \(I(\alpha)-I(\alpha+Q)\). At \(\alpha=Q\), it is
\[
D-\dim V_1. \tag{20}
\]
Separate odd Koszul variables for commuting screenings likewise multiply the momentum Euler series by finite difference factors. Such a construction must recover the omitted contribution before proving a statement about \(D\).

The even-sector isomorphism (9) preserves the observable, and (18) gives an explicit odd-sector action on critical primaries. Neither provides an integral normalization on the entire physical space, a centered bracket satisfying Jacobi, or a trivialization of \(\chi_\eta^{\,nD}\). These are the remaining tasks for this repair route.
