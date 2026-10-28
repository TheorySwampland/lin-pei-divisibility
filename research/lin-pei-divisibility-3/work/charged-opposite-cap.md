# Charged elliptic opposite cap

Research date: 2026-10-28. The full [entry](../ENTRY.md) was read for the thirteenth batch. This note studies the opposite-cap composition of the actual [two-field elliptic operation](nonlocal-graded-intertwiner.md), independently of the finite-grade extension problem for its [partial integral Koszul map](derived-heisenberg-projection.md). The new derivations are author derivations awaiting review.

## An exact exchange relation

Keep the actual charge lattice with \((h,h)=12\), the charged commutant ground space \(U=M_8[d]\), and \(D=d+2/3\in\mathbb Z\). The bound \(d\ge4/3\) gives \(D\ge2\). Dress each input with momentum \(-h/3\); its original VOA field has charge \(-4\) and weight \(D\). For dressed inputs \(u,v\), write

\[
O_{u,v}(s,t)=Y(u,st)Y(v,s),\qquad
G(t)=\varepsilon^{-1}t(t-1)^{2D-4},
\]

where \(\varepsilon\) is the original lattice cocycle factor. The fixed original evaluation is

\[
\Phi_{u,v}=I_t\operatorname{CT}_s\left(s^{2D-2}G(t)O_{u,v}(s,t)\right).
\tag{1}
\]

Every identity below is an identity of rational matrix coefficients, after taking the stated finite source and target grades. It does not assert equality of incompatible radial formal expansions.

The curve automorphism

\[
\iota:(t,y)\longmapsto(t^{-1},-y/t)
\]

preserves \(y^3=t(t-1)\), and \(\iota^*\omega=-\omega\) for the original differential \(\omega=dt/y^2\). Since the coefficient evaluator is defined by \([f\omega]=I(f)[\omega]\), functoriality gives

\[
\boxed{I(f(t^{-1}))=I(f(t)).}
\tag{2}
\]

The original density satisfies the exact equality

\[
(st)^{2D-2}G(t^{-1})=s^{2D-2}G(t),
\tag{3}
\]

because \(2D-4\) is even. Applying \((s,t)\mapsto(st,t^{-1})\) interchanges the two insertion points. Ordinary locality of the actual dressed VOA fields identifies the rational continuations of their two orders. Hence

\[
\boxed{\Phi_{u,v}=\Phi_{v,u}.}
\tag{4}
\]

The source coherent translation

\[
T(s,t)=\exp\left(-\sum_{m>0}\frac{s^{-m}(t^{-m}+1)}{3m}h_m\right)
\]

is unchanged by the same transformation. Thus the full characteristic-zero map \(F_{u,v}=\mathcal E(O_{u,v}T)\), its original-ground mark, and its known integral restriction obey the same exchange equality. No factor from the nonunit oscillator commutator is changed.

Consequently the charged parameter space of this operation is the actual symmetric square \(\operatorname{Sym}^2U\). This does not follow by setting the charged braiding to one: the lattice dressing, the density in (3), the fixed differential, and ordinary locality jointly produce the equality. The two-field reverse operation obeys the same relation, with its original charge-\(+4\) fields and source charge \(-7\).

The actual reverse density is

\[
r^{2D+2}\varepsilon_+^{-1}u^3(u-1)^{2D-4}.
\tag{5}
\]

It is unchanged by \((r,u)\mapsto(ru,u^{-1})\), so this statement uses the physical reverse shift \(-2\), not a copy of the forward density.

## The exact symmetric cap

Put \(V=M_4[d]\), let \(t=\dim U=\dim V\), and retain the original nondegenerate pairing \(U\otimes V\to K\). Here \(K\) can be the arithmetic fraction field or \(\mathbb C\). Choose dual bases \(u_i,v^i\) over \(K\). Let \(A_{ij}:H_1\to H_5\) and \(B^{ij}:H_5\to H_1\) be the actual forward and reverse maps for those paired inputs, where

\[
H_1=M_1[E],\quad H_5=M_5[E],\quad E=n-\frac1{24}.
\]

Equation (4) gives \(A_{ij}=A_{ji}\) and \(B^{ij}=B^{ji}\). The complete opposite-cap returns are therefore

\[
\boxed{
R_1=\sum_i B^{ii}A_{ii}+2\sum_{i<j}B^{ij}A_{ij},\qquad
R_5=\sum_i A_{ii}B^{ii}+2\sum_{i<j}A_{ij}B^{ij}.
}
\tag{6}
\]

These are precisely the original ordered tensor-square cap sums. The factor two comes from the original symmetric-square Gram matrix; it is not a normalization of the fields or periods. Indeed, in the symmetric subspace of \(U^{\otimes2}\), use

\[
w_{ii}=u_i\otimes u_i,\qquad
w_{ij}=\frac{u_i\otimes u_j+u_j\otimes u_i}{2}\quad(i<j),
\]

and the corresponding \(z^{ij}\) in \(V^{\otimes2}\). Their tensor pairing has diagonal entries \(1\) and \(1/2\), respectively. Its coevaluation is \(\sum_iw_{ii}\otimes z^{ii}+2\sum_{i<j}w_{ij}\otimes z^{ij}\). Since two is a three-unit, this compression is harmless at three, but it does not change any original nonunit Gram divisor. For example, when the original pairing has diagonal entries \(g_i\), (6) reads

\[
R_1=\sum_i\frac{B_{ii}A_{ii}}{g_i^2}
+2\sum_{i<j}\frac{B_{ij}A_{ij}}{g_i g_j}.
\tag{7}
\]

The entire antisymmetric field-parameter summand is killed. For nonzero \(H_1\), a claimed inverse on the full source \(U^{\otimes2}\otimes H_1\) is therefore impossible when \(t\ge2\). This does not rule out a special scalar return on the outer spaces \(H_1,H_5\); it shows exactly which part of a categorical tensor-square snake cannot survive the actual graded elliptic operation.

Using the complete cap as a single finite linear map also introduces an auxiliary multiplicity. The natural map has source \(\operatorname{Sym}^2U\otimes H_1\) and target \(H_5\), so its ordinary index is

\[
\frac{t(t+1)}2\dim H_1-\dim H_5.
\tag{8}
\]

It is not the original selected index unless a separate multiplicity comparison is supplied. The factor \(t(t+1)/2\) is congruent to one modulo three only when \(t\equiv1\pmod3\); otherwise it is zero modulo three. No universal congruence for \(t\) is assumed.

## The retained local neutral return

The symmetric cap does not remove the neutral OPE. In the fixed original opposite fusion channel write

\[
\sum_i\mathcal Y(v^i,z)u_i
=z^{-2d}\sum_{j\ge0}a_jz^j\in C((z^{1/3})).
\tag{9}
\]

The original cap normalization and \(C_1=0\) give

\[
a_0=t\mathbf1,\qquad a_1=0,\qquad
\boxed{a_2=\frac{2dt}{c_C}\omega_C+p_2,\quad c_C=24n-1,}
\tag{10}
\]

where \(p_2\) is an actual weight-two Virasoro primary. To derive the coefficient, apply \([L_2,\mathcal Y(v,z)]=z^3\partial_z\mathcal Y(v,z)+3dz^2\mathcal Y(v,z)\) to the ground input. Its vacuum coefficient gives \(L_2a_2=dt\mathbf1\), whereas \(L_2\omega_C=(c_C/2)\mathbf1\). The weight-one vanishing gives \(L_1a_2=0\), so the remainder is primary. No positivity of the pairing or unitary structure is used.

The equality \(E=c_C/24\) makes the actual selected zero-mode contact especially explicit:

\[
\boxed{
o(a_2)|_{H_x}=\frac{dt}{12}\,1_{H_x}+o(p_2)|_{H_x}
\quad(x=1,5).
}
\tag{11}
\]

For the minimal possible charged weight \(d=4/3\), the displayed stress coefficient is \(t/9\). This is a coefficient in the original characteristic-zero OPE return, not a nonintegrality assertion for the complete elliptic cap. The actual \(p_2\) contribution, all higher \(a_j\), and their full period coefficients remain.

In the fixed paired iterate channel with independent collision parameters \(x_1,x_2\), after retaining the common singular factor \(x_1^{-2d}x_2^{-2d}\), the double-vacuum coefficient is \(t^2\,1\); the first single-neutral returns are

\[
t\,x_1^2Y(a_2,z_1)+t\,x_2^2Y(a_2,z_2).
\tag{12}
\]

Transporting this iterate channel to the original four-field ordering retains its fixed associativity, braiding, and lattice-cocycle scalar. Equation (12) does not set that scalar to one and does not replace the complete four-field function by its two leading terms. The two placements in (12) are symmetric under exchanging the field pairs, so the symmetric cap in (6) leaves them present. Antisymmetric cancellation cannot remove this first neutral return.

## The full Möbius channel has a different local system

There is a further obstruction to extracting an identity coefficient by a finite Möbius-primary calculation. Let the two outer vectors be Möbius primary of common weight \(p\), and resolve the intermediate \(M_9\)-space into its actual Möbius-primary spaces \(P_9(h)\). For one such primary channel, the original descendant Gram factor is \(k!(2h)_k\). The Ward recurrence gives the normalized matrix block

\[
F_h(t)=t^{h-d-p}\,
{}_2F_1(h+d-p,h+d-p;2h;t),
\tag{13}
\]

multiplied by the two actual primary coupling matrices and the original inverse Gram matrix between \(P_9(h)\) and its contragredient \(P_3(h)\). The two numerator factors in (13) are the two descendant couplings; none is removed. The full actual product is the sum over all these channels in its convergence region. The analytic continuation of full intertwiner products is supplied by [Huang's convergence and extension theorem](https://arxiv.org/abs/math/0206206).

For the critical fractional class, \(p\equiv-1/24\), \(h\equiv5/8\), and \(d\equiv1/3\) modulo integers. The kernel-weighted individual block \((t-1)^{2d-2}F_h(t)\) has exponents at \(t=1\)

\[
2d-2\equiv\frac23,\qquad
2p-2\equiv-\frac1{12}\pmod1.
\tag{14}
\]

The actual charged product, after its full OPE is summed, has exponent \(h(M_4)-2\equiv1/3\pmod1\) there. Thus an individual Möbius block is not a section of the cubic local system used by the elliptic evaluator. The original cubic loaded cycle cannot be applied to separate blocks as though they had the same endpoint loading. Fixed external grade does not itself truncate the intermediate primary sum. This is a concrete reason that finite outer dimension does not authorize deletion of the higher OPE returns before evaluating the period.

For comparison only, the open-segment integral of an individual block, where initially convergent, has the explicit [Gauss-summation](https://dlmf.nist.gov/15.4.E20) value

\[
\int_0^1t^{h-d-p}(1-t)^{2d-2}
{}_2F_1(h+d-p,h+d-p;2h;t)\,dt
=\frac{
\Gamma(h-d-p+1)\Gamma(2d-1)\Gamma(2h)\Gamma(2p-1)
}{
\Gamma(h+d-p)\Gamma(h-d+p)\Gamma(h+d+p-1)
}.
\tag{15}
\]

This follows by the beta integral, cancellation of one numerator and denominator in the resulting \({}_3F_2(1)\), and Gauss summation. It is not the algebraic evaluator coefficient of that block: the monodromy discrepancy (14) prevents that identification. In particular, no gamma factor in (15) replaces the original Hodge scale or cap.

## The exact remaining index relation

Finite rectangular trace cyclicity gives the genuine complete relation

\[
\operatorname{Tr}_{H_1}R_1=\operatorname{Tr}_{H_5}R_5.
\tag{16}
\]

For any proposed common scalar \(\lambda\), put \(N_x=\lambda1_{H_x}-R_x\). Then

\[
\boxed{
\lambda(\dim H_1-\dim H_5)
=\operatorname{Tr}_{H_1}N_1-\operatorname{Tr}_{H_5}N_5.
}
\tag{17}
\]

Therefore an integral, three-unit scalar return together with modulo-three vanishing of the complete defect trace would imply the desired ternary index. Equations (9)–(15) identify actual contributions that such a claim must control. Neither exchange symmetry, categorical invertibility, nor the integral existence of an individual chain map establishes that defect-trace vanishing. The partial Koszul map's torsion extension and the physical cap's integral descent remain separate issues.

Each elliptic factor retains the original Hodge scale \(\omega=3u^{-1}\omega_{\mathrm{good}}\), with valuation \(3/4\). The inverse quantum trace retains its factor \(\zeta_3^{-b}\) under elliptic translation. Neither is modified by (2)–(4).

The new result is the exact exchange relation, its original symmetric-cap compression, and the concrete surviving neutral and Möbius-channel conditions above. No universal inverse, acyclicity, index cancellation, or eligible counterexample has been obtained.
