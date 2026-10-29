# The combined binary physical return

Fifteenth-batch author derivation, awaiting independent review. The [entry](../ENTRY.md) was reread in full. The original \(q_b,\widehat H_3\) physical marks, resolved opposite positive germ, primal cubic correction, and evaluated top-normal quotient are accepted inputs. This note assembles the selected return at the original physical normalization. It does not infer integrality of the entire canonical sixth node coefficient or replace the mixed-characteristic CM order by its four branches.

## Fixed source and comparison direction

Retain
\[
e=\omega/12,\qquad S\subset L=L_e\subset S^\#,\qquad
q_b=\mathcal C_4(b)/2,\qquad 4q_b\in S,
\]
and the original physical propagator
\[
\Omega_{\le6}(\epsilon)=\sum_{h=0}^6\epsilon^h\Omega_h.
\]
The actual original-Gram mark satisfies
\[
(\pi_0\mathsf M_q\otimes1)\Omega_{\le4}
=\epsilon^4\mathbf1\otimes q_b.
\tag{1}
\]
The full varying-\(b\) \(\mathsf M_q,\mathsf M_H\) and their lower-grade normal powers are fixed in [the higher physical cap](binary-higher-physical-cap.md). The invariant norm remains \(B(\omega,\omega)=12n\).

The geometric comparison is old-from-new. Its actual normalized opposite coordinate has
\[
q_{\rm old}
=\mathsf T_{\tau_r}\bigl(q-\delta\bar b_r H_b(q)\bigr),
\]
\[
\delta\bar b_r\equiv-r\Delta_b s^2,\qquad
\tau_r=-\theta r^2s-rbs^2,\qquad
\Delta_b=b^3-27,
\tag{2}
\]
modulo eight through normal order two, point degree five, and \(b\)-degree four. The source is \(a=0\); the entire moved target remains. After those two faces and the actual right-Weierstrass normalization, the positive residual germ is the identity at this precision. Its error on \(q_b\) is in \(8L\subset2S\).

The right-normalization Hodge power is one at this precision. The Ward scalar \(12nb^2/\Delta_b\), the global genus-two Hodge multiplier, smoothing powers, and marked-adjoint corrections remain. Raw marked transport and transport after the left cap is contracted are not added as independent paths.

## The full bounded quartic scalar factor

The new-to-old normal/Hodge factor is
\[
K_4=T^4M^{-12n},\qquad T=s'/s.
\]
The accepted higher projective data give, on the specified \(r=1\) source chart,
\[
\frac{T}{u}\equiv1+3\theta b\,s+b^2s^2,\qquad
\frac{M}{\theta}\equiv1+4\theta b\,s+b^2s^2
\pmod{8,s^3},
\]
where \(\theta^2=-3\), \(M_0=u^{-1}\), and \(u^6=-3\). Consequently
\[
\boxed{
\frac{K_4}{K_{4,0}}
\equiv1+4\theta b\,s+(2+4n)b^2s^2
\pmod{8,s^3},
\qquad K_{4,0}\equiv1\pmod8.
}
\tag{3}
\]
Indeed the second coefficient of \((T/u)^4\) is
\(4b^2+6(3\theta b)^2\equiv2b^2\), while that of
\((M/\theta)^{-12n}\) is \(4nb^2\) modulo eight; the other relevant products are zero modulo eight. This is a new combination of the saved coefficients, not a rerun of the projective extraction.

The actual order-three conjugations retain both characters, so the general branch has
\[
\boxed{
K_4/K_{4,0}
\equiv1+4\theta r^2b\,s
+r(2+4n)b^2s^2
\pmod{8,s^3}.
}
\tag{4}
\]
Thus the complete scalar frame contribution at the sixth normal order is
\(r(2+4n)b^2q_b\), with its primal part and regular endpoint retained. The fifth coefficient \(4\theta r^2b\,q_b\) must also multiply any first-order column on the chosen transport path. Keeping only the previously isolated half-column \(rb^2\mathcal C_4\) would omit that primal endpoint and this cross term.

All errors in (3)–(4), when applied to \(q_b\), are even primal in the stated finite range. This permits the selected precision calculation; it does not declare their unreduced current endpoints zero.

## The evaluated target used in the assembly

The original right one-point map gives the exact scalar
\[
\boxed{
Q(b):=\sigma_b(q_b)
=\frac{\Delta_b^2}{4}f_b''+\frac{b^2}{2}f_b',
\qquad
\sigma_b(\nabla_bq_b)=Q'(b).
}
\tag{5}
\]
These are actual evaluations of the bounded physical column, including the Ward scalar. They do not assert integrality of \(\sigma_b\) on every element of \(L\).

The companion calculation [binary-marked-return-evaluation.md](binary-marked-return-evaluation.md) derives the scalar functionals below from the original invariant translation current and full Ward lift. The current branch has now fixed one ordered generator path: lifted boundary left mark, then Ward parameter transport, then actual right translation, then \(K_4\). This path is not asserted to be the whole geometric comparison or a group action.

## The named ordered two-input return

Let \(D\) be the original invariant-translation current action,
\[
D=T-bL_0-2L_2-2bL_3-2b^2L_4-\cdots,
\qquad H=(D^2+bD)/2.
\]
Here \(H\) is the actual second coefficient of the elliptic translation, not a divided connection assumed on every module. With the original \(\epsilon=-s\), the lifted boundary left-mark row is
\[
1+\theta r^2sT-rs^2(L_{-2}+3T^{[2]}).
\]
The actual right translation is
\(1-\theta r^2sD-rs^2(bD+3H)\), and the parameter row is
\(-r\Delta s^2\nabla_b\).
Including (4) last gives the combined target columns
\[
\boxed{
\mathcal R_1=(T-D+4b)q_b,
}
\tag{6}
\]
\[
\boxed{
\begin{aligned}
\mathcal R_2={}&-L_{-2}q_b-3T^{[2]}q_b
-bDq_b-3Hq_b+3D(Tq_b)\\
&-\Delta\nabla_bq_b-12b(T-D)q_b
+(2+4n)b^2q_b.
\end{aligned}}
\tag{7}
\]
Thus this one path has normalized target
\[
q_b+\theta r^2s\mathcal R_1+rs^2\mathcal R_2
\pmod{s^3},
\tag{8}
\]
with \(K_{4,0}\) retained outside. Multiplication by the original \(s^4\) gives its normal-four/five/six row. The cross terms \(3D(Tq_b)\) and \(-12b(T-D)q_b\) are part of the same ordered product; they are not independent corrections from a second path.

On the actual separated right elliptic component, the complete outgoing-current rows give
\(\sigma(Dq_b)=\sigma(Hq_b)=\sigma(D(Tq_b))=0\).
Their full-family opposite and auxiliary endpoints are retained in the source comparison; this evaluation does not declare those endpoints zero as chains.

## Exact evaluation of that combined return

Put \(x=b^3\), \(\Delta=x-27\), and use ordinary parameter derivatives of the original vacuum \(f=f_b\). The companion calculation gives
\[
\boxed{\sigma_b(\mathcal R_1)=R_1,}
\]
\[
\begin{aligned}
R_1={}&2b\Delta^2f''
+\bigl(-(12n+1)x^2+(216n-6)x+2916n+972\bigr)f'\\
&+12nb^2\left(2x+215-\frac{36}{\Delta}\right)f.
\end{aligned}
\tag{9}
\]
For the complete second row,
\[
\boxed{\sigma_b(\mathcal R_2)=R_2,}
\]
\[
\begin{aligned}
R_2={}&-\frac{2\Delta^3}{9}f'''
+\frac{b^2\Delta((6n-193)\Delta-4)}9f''\\
&+\frac b{36}\bigl((10152n+1251)x^2
+(4475-154824n)x-3219264n-1048788\bigr)f'\\
&-\frac{3n}{\Delta}\bigl((144n+221)x^3
+(17372-1296n)x^2\\
&\hspace{35mm}-(58320n+613896)x
-314928n-513945\bigr)f.
\end{aligned}
\tag{10}
\]
Therefore the original right scalar along this named path is the single expression
\[
\boxed{
K_{4,0}\left(Q+\theta r^2sR_1+rs^2R_2\right)
}
\tag{11}
\]
through its stated selected precision. The boundary correction
\((K_{4,0}-1)Q\), its primal state representative, and the original left vacuum factor remain. The scalar expressions retain the original \(q_b\) divisions and all Ward vacuum contacts; they have not been replaced by a parity table.

The achieved actual left normalization controls its scalar vacuum factor through the required second normal precision on the specified source chart. It does not supply the nonconstant left marked-state operator in (8). In particular, the actual primal \(\mathcal W_1,\mathcal N_3\) rows have not yet been placed into this marked contraction by a demonstrated source map. Their known scalar formulas are not multiplied into (11) as substitutes for that placement.

Equations (6)–(11) are thus a sharply evaluated ordered-path return. They are not a claimed cancellation of the full selected geometric class. The nonconstant left mark, the placement of \(\mathcal W_1,\mathcal N_3\), and the opposite/auxiliary full-current endpoints must be combined with this row before it can be identified with the complete physical scalar/current comparison.

## Selected scope

The evaluated detector
\[
\operatorname{Def}_{\rm sel}
=\bigl((\delta_{g_r}\bmod s^5)_r,\ \delta_\iota\bmod s^7\bigr)
\]
kills arbitrary unmarked degree-zero \(s^6H\) exactly. It therefore does not require integral Gram contractions of the full \(\Theta_6\). The original \(\Omega_6\) representative is retained in that kernel source. Lower-grade moving-primary derivatives and all lower-normal faces remain.

The separate regular target-degree-one \(s^6\Delta^3\widehat H_3\) return is not in this degree-zero kernel. The assembly must preserve the original two-input coefficient complex, the moving CM order and its conductor, the nonflat node, and higher Tor. No selected vanishing or integral scalar Hodge evaluator is asserted.

This bounded record was closed at Owner's quota threshold. The current combined operator and exact placement limits are saved; no additional calculation or unchanged review was begun for closeout.
