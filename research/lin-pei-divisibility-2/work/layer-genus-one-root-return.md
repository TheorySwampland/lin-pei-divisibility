# Genus-one root return on the pairing layer

Author derivation, 2026-10-27, from clean synchronized commit \(\mathtt{58fa43f}\). The [entry](../ENTRY.md) was reread in full with the current next step. This note starts from the actual inserted identity in [the mixed-return calculation](pairing-layer-mixed-return.md), and uses the [original-trace comparison](layer-original-trace-comparison.md) and the [joint block flux](layer-joint-flux.md).

The complete covariance term has a new cancellation. After comparison with the original VOA and integral reduction, its one-point series is
\[
\frac{1-D^2}{1-q^6}f_w(q),\qquad D=q\frac{d}{dq},
\]
so every old coefficient of residue one or two vanishes. This is the complete sum over the pairing layers and all block contributions, not a vanishing of the individual compressed covariance terms.

The full divided return, including an arbitrary weight-two insertion, also has an explicit integer-valued differential expression in the original one-point series and character. Its integrality imposes no additional condition on those integral input series. General compressed returns admit a finite mode-word recursion in the same two series, but this does not make their traces modular. A formal weight-two modular pole test shows that the remaining outgoing coefficient need not vanish merely by the available holomorphicity condition.

## Original integral trace

Work under the hypothetical failure \(3\nmid nD_n\), where \(D_n=\dim V_n\), \(c=24n\), and the supplied DVR \(R\) lies above three. Retain the actual coordinate-stable order, its pairing filtration, and all layers \(G_s\). The [original-trace comparison](layer-original-trace-comparison.md) proves
\[
M_2\subseteq F^e,\qquad e=v_\pi(3).
\tag{1}
\]
Every mode of a state in \(M_2\) therefore acts by zero on \(G_s\) for \(s<e\), at every old grade. For any integral filtration-preserving mode word \(O\), this gives the coefficientwise comparison
\[
\sum_{s\ge e}\operatorname{Tr}_{(G_s)_h}(w_1O)
=\overline{\operatorname{Tr}_{M_h}(w_1O)}.
\tag{2}
\]
Only finitely many layers occur in each coefficient. The uninserted character does not satisfy the same positive-depth comparison: its lower-depth part remains.

As in the mixed-return note, the self-adjoint insertions considered here kill the zero-mode trace of \(TM_1\). Thus arbitrary \(w\in M_2\) can be replaced by the integral quasiprimary
\[
w-\tfrac12TL_1w.
\]
For the calculation assume \(L_1w=0\), and put
\[
W_r=w_{r+1},\qquad
\lambda=\lambda(w)=B(\omega,w),\qquad
F_0(q)=\operatorname{Tr}_Vq^H,\qquad
f_w(q)=\operatorname{Tr}_V W_0q^H.
\tag{3}
\]
Here \(H=L_0\), and both series use the original old grading. Equation (1) implies \(\lambda\in3R\). No form or module has been deflated.

Write
\[
U=L_2,\quad F=L_{-2},\quad J=H+3n,\quad
B_+=U^3/3,\quad B_-=F^3/3,
\]
\[
\rho=\frac{q^2}{1-q^2},\qquad
X=D+3n,\qquad
\phi_w=f_w+\frac{\lambda}{4}F_0.
\tag{4}
\]
The divided operators in (4) are integral before reduction. The denominators \(1-q^m\) used below are invertible formal power series, and four is a unit in \(R\).

## Full scalar return

Define the original characteristic-zero traces
\[
A_k(q)=\operatorname{Tr}_V F^kU^kq^H,\qquad A_0=F_0.
\]
The integral Virasoro bracket gives
\[
[U,F^k]=4kF^{k-1}(J+k-1).
\]
Rectangular trace cyclicity, followed by moving \(J\) past \(U^{k-1}\), gives
\[
(q^{-2}-1)A_k
=4k(X-k+1)A_{k-1}.
\tag{5}
\]
Consequently
\[
A_3=384\,\mathcal M X F_0,\qquad
\mathcal M=\rho(X-2)\rho(X-1)\rho.
\tag{6}
\]
Operator composition is read from right to left; in particular \(X\) differentiates any \(\rho\) to its right.

Using \(D\rho=2\rho(1+\rho)\) gives the normal form
\[
\boxed{
\mathcal M=
\rho^3(X+1)(X+2)+6\rho^4(X+2)+12\rho^5.
}
\tag{7}
\]
Thus the division by nine in the actual product \(B_-B_+\) simplifies before reduction:
\[
\boxed{
\mathcal T(q):=\operatorname{Tr}_VB_-B_+q^H
=\mathcal G F_0,
}
\tag{8}
\]
\[
\boxed{
\mathcal G=
256\left[
\rho^3\binom{X+2}{3}
+\rho^4X(X+2)+2\rho^5X
\right].
}
\tag{9}
\]
The binomial in (9) is the diagonal integer-valued operator: on \(q^h\) it is \(\binom{h+3n+2}{3}\). Formula (9) has integral coefficients for every integral input series \(F_0\), independently of any VOA realization. Therefore integrality of this particular full trace supplies no additional character congruence.

For example, its coefficient is the finite integral convolution
\[
\begin{aligned}
[q^h]\mathcal T
=256\sum_{m=3}^{\lfloor h/2\rfloor}
\Bigg[
&\binom{m-1}{2}\binom{h-2m+3n+2}{3}\\
&+\binom{m-1}{3}(h-2m+3n)(h-2m+3n+2)\\
&+2\binom{m-1}{4}(h-2m+3n)
\Bigg]\dim V_{h-2m}.
\end{aligned}
\tag{10}
\]
This is an original trace identity, not a transport from an affine character.

## Weight-two insertion

The weight-two commutator is
\[
[L_m,W_r]=(m-r)W_{m+r}
+\lambda\binom{m+1}{3}\delta_{m+r,0}I.
\tag{11}
\]
Set \(V_0=W_0+\lambda I/4\). The three operators \(W_2,V_0,W_{-2}\) obey
\[
[U,V_0]=2W_2,\quad [F,V_0]=-2W_{-2},\quad
[U,W_{-2}]=4V_0,\quad [F,W_2]=-4V_0,
\]
\[
[U,W_2]=[F,W_{-2}]=0.
\tag{12}
\]
Define
\[
R_k=\operatorname{Tr}_VF^kU^{k-1}W_2q^H,\qquad
S_k=\operatorname{Tr}_VF^kU^kV_0q^H.
\]
Here \(S_0=\phi_w\). The cyclicity calculation gives
\[
R_1=4\rho\phi_w,
\]
\[
R_k=4k\rho\bigl(S_{k-1}-(k-1)R_{k-1}\bigr),
\qquad k\ge2,
\tag{13}
\]
\[
S_k=4k\rho(X-k+1)S_{k-1}+2q^{-2}\rho R_k,
\qquad k\ge1.
\tag{14}
\]
For (13), expand
\[
[W_2,F^k]=4kF^{k-1}V_0+4k(k-1)F^{k-2}W_{-2}.
\]
Moving \(V_0\) through the positive powers gives the first correction. Adjointness identifies the trace of \(F^{k-2}W_{-2}U^{k-1}\) with \(R_{k-1}\), giving the coefficient in (13). This uses the invariant bilinear form, not positivity.

Since \([D,\rho]=2q^{-2}\rho^2\), induction in (13)–(14) proves
\[
\boxed{
S_k=XR_k,\qquad
R_k=4k\rho(X-k+1)R_{k-1},
\qquad R_3=384\,\mathcal M\phi_w.
}
\tag{15}
\]
The second recurrence is used for \(k\ge2\), with the displayed \(R_1\).

It follows that the complete inserted return is
\[
\mathcal T_w(q)
:=\operatorname{Tr}_VB_-B_+W_0q^H
=\frac{128}{3}\left(X\mathcal M\phi_w
-\frac{\lambda}{4}\mathcal M X F_0\right).
\tag{16}
\]
This formula is evaluated in characteristic zero. Its integral normal form is
\[
\boxed{
\mathcal T_w=\mathcal L\phi_w-\frac{\lambda}{4}\mathcal G F_0,
}
\tag{17}
\]
\[
\boxed{
\begin{aligned}
\mathcal L=256\Bigg[
&\rho^3\left(\binom{X+2}{3}+(X+1)(X+2)\right)\\
&+\rho^4(2X+9)(X+2)
+2\rho^5(5X+18)+20\rho^6
\Bigg].
\end{aligned}
}
\tag{18}
\]
For instance \(\mathcal L=(128/3)X\mathcal M\), and (7) gives (18) by moving \(X\) to the right. Every coefficient in (17) is integral for arbitrary integral \(f_w,F_0,\lambda\). The original division by nine has not been performed in the residue field.

## Complete covariance cancellation

Use the left-side covariance convention of [the joint flux](layer-joint-flux.md):
\[
\Gamma^{\rm full}_{s,h}
=\mathcal C_{s,h}(B_+B_-)
-\mathcal C_{s,h+6}(B_-B_+).
\tag{19}
\]
Here \(\mathcal C_{s,h}\) is the actual corrected bilinear OPE coevaluation insertion. On the original VOA, its evaluation at \(w\) is
\[
\begin{aligned}
\Gamma_h(w)
&=\operatorname{Tr}_{V_{h+6}}B_-[W_0,B_+]\\
&=-2\operatorname{Tr}_{V_{h+6}}B_-W_2U^2.
\end{aligned}
\tag{20}
\]
Thus \(\Delta\mathcal T+\Gamma\) is the inserted commutator; the source placed on the right side of a transport equation has the opposite sign.

Equations (15) and (20) give the exact original series
\[
\boxed{
\Gamma_w(q):=\sum_{h\ge0}\Gamma_h(w)q^h
=-256q^{-6}\mathcal M\phi_w.
}
\tag{21}
\]
The right side has no negative powers: \(\mathcal M\) starts in degree six. It is integral by (7). Now reduce this integral expression. Since \(\lambda\in3R\), \(X\equiv D\), and
\[
q^{-6}\rho^3\equiv\frac1{1-q^6}\pmod3,
\]
equation (7) gives
\[
\boxed{
\overline{\Gamma_w(q)}
=\frac{1-D^2}{1-q^6}\,\bar f_w(q).
}
\tag{22}
\]
The coefficients of \(D\bar f_w\) use the actual integer old grades. Multiplication by \(1/(1-q^6)\) does not change their residue class. Hence
\[
\boxed{
[q^h]\overline{\Gamma_w(q)}=0
\quad\text{whenever }3\nmid h.
}
\tag{23}
\]

Apply the original-trace comparison (2), and use perfect duality with \(M_2/\pi M_2\). The resulting actual state-class cancellation is
\[
\boxed{
\sum_{s\ge e}\Gamma^{\rm full}_{s,h}=0
\quad\text{in }M_2^\#/\pi M_2^\#,
\qquad h\equiv1,2\pmod3.
}
\tag{24}
\]
Only the complete sum is claimed. The proof passes through the original characteristic-zero trace and its integral normalization; it is not a per-layer argument. The [joint-flux decomposition](layer-joint-flux.md) retains both \(P\)- and \(Q\)-covariances, the cross-block transition covariances, and the off-diagonal inserted terms in (24).

For \(h=3a+r\), \(r=1,2\), put \(a_h=n+a+\delta_{r,2}\). The exact full commutator and (24) now give
\[
\begin{aligned}
&\sum_{s\ge e}\left[
\mathcal C_{s,h+6}(B_-B_+)-\mathcal C_{s,h}(B_-B_+)
\right]\\
&\hspace{15mm}
=a_h\sum_{s\ge e}\mathcal C_{s,h}(I)
+r\sum_{s\ge e}\mathcal C_{s,h}(P_2).
\end{aligned}
\tag{25}
\]
At \(h=n\), the first sum on the right is exactly the full holomorphic Casimir \(\bar\kappa_n\). Both original critical blocks remain. The parent [trace-comparison calculation](layer-original-trace-comparison.md) expresses the complete \(P_2\) insertion in past coefficients of \(f_w\); it does not identify it with an unweighted dimension.

## Common recursion for compressed return

The remaining terms also have a common original-series expression, without assigning modularity to a layer or projector. Lift
\[
\widetilde C=H^2-H-TE,\qquad
\widetilde P=\widetilde C^2,\qquad
\widetilde Q=I-\widetilde P
\tag{26}
\]
as integral operators before reduction. They reduce to the actual projectors \(P,Q\). In characteristic zero \(\widetilde P\) need not be an idempotent, and no original VOA submodule is defined by its image.

Expand an inserted trace of any fixed Virasoro mode word, with one \(W\)-mode. For a positive-index first mode \(Y_m\), weighted cyclicity gives
\[
\tau(Y_mZ)=\frac{\tau([Y_m,Z])}{1-q^m}.
\tag{27}
\]
A cyclic rotation supplies the corresponding explicit power of \(q\) when the chosen mode is not first. The Virasoro bracket and (11) reduce the word length in every term of the numerator. There is never a commutator of two \(W\)-modes. The recursion ends in
\[
\tau(H^j)=D^jF_0,\qquad
\tau(H^jW_0)=D^jf_w.
\tag{28}
\]
Thus every fixed inserted mode word is a finite differential expression in the same \(f_w\) and \(\lambda F_0\), with rational \(q\)-kernels generated by \(1/(1-q^m)\).

Apply this recursion to the literal integral lifts of the compressed \(u\), \(N_5\), \(N_7\), and the covariance differences in the mixed-return note. Their full state insertions agree with the positive-depth layer sums by (2). Their projector positions remain in the word before expansion. The scalar \(P\)-compressed traces also have zero lower-depth contribution because every ordinary Virasoro mode, and hence \(P\), acts by zero there. A \(Q\)-only uninserted divided return can retain a lower-depth \(q^3\)-series.

When the expanded word contains both \(B_-\) and \(B_+\), its apparent factor \(1/9\) must still be evaluated on the original integral trace before reduction. Equations (17)–(18) remove that denominator explicitly for the full product. No corresponding coefficientwise integrality theorem for every separate compressed differential expression is asserted here.

Formula (27) is a finite closure procedure for the traces. It does not turn these rational \(q\)-kernels into modular forms. After substituting all of the Ward expressions, the complete commutator identity is the same trace identity; it is not an additional independent arithmetic constraint.

## Holomorphic input and remaining coefficient

Let
\[
\chi=q^{-n}F_0,\qquad Z_w=q^{-n}f_w.
\]
The original VOA modular trace theorem applies to its actual one-point functions, as in [Zhu's modular-invariance theorem](https://www.ams.org/jams/1996-9-01/S0894-0347-96-00182-8/S0894-0347-96-00182-8.pdf). It is important to retain the vacuum correction:
\[
\boxed{
g_w=Z_w-\frac{\lambda}{12}\chi
\quad\text{is the weight-two combination.}
}
\tag{29}
\]
Indeed, \(w=m_w\omega+w^\circ\), with \(m_w=\lambda/(12n)\) and \(w^\circ\) Virasoro-primary, gives
\[
g_w=m_wD\chi+Z_{w^\circ}.
\]
Under the hypothetical failure \(m_w\in R\). The uninserted \(\chi\) in (29) still contains its lower-depth part.

The vanishing constant term of (29) is the accepted full critical identity
\[
[q^n]f_w=\frac{\lambda}{12}D_n.
\tag{30}
\]
The rational kernels in (18) also sample earlier coefficients of \(f_w\). Equation (30), or even the weight-two modular condition in (29), does not automatically annihilate their outgoing value.

For a concrete test of that implication, take the formal weight-two modular series at \(n=4\)
\[
f(q)=q^4\left(-\tfrac12D\,j(q)^2\right).
\tag{31}
\]
It has nonnegative old support beginning at two, with
\[
f_2=1,\qquad f_3=744,\qquad f_4=0.
\]
Set \(\lambda=0\). Formula (18) gives
\[
\boxed{
[q^{10}]\mathcal L f=765952\equiv1\pmod3.
}
\tag{32}
\]
Only the displayed polar coefficients are needed for this value. Thus an allowed weight-two modular pole and zero critical coefficient can still give a nonzero outgoing root return. This is a test of the modular-form implication, not a claimed realization by a VOA state or a counterexample to Lin–Pei divisibility.

The achieved new constraint is the complete state-valued covariance cancellation (24). The surviving outgoing return and \(P_2\) insertion in (25) are now explicit original one-point functionals. Their separate critical values remain, and their universal equality after substitution is a re-expression of Ward covariance. An additional actual state-product relation would have to constrain those retained one-point data.

The new author checks compared 12,936 exact coefficients of (7), (9), (18), and (21) on formal divided root strings, and 1,032 coefficients of the reduction, covariance support, and full commutator source. All passed. The formal modular pole test (32) was evaluated separately. These are checks of the newly derived operators, not VOA-family divisibility scans or an audit of unchanged results.
