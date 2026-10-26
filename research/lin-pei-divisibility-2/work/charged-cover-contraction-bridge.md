# Charged cover contraction bridge

Author derivation, 2026-10-27. The [entry](../ENTRY.md) was read in full. This note identifies exactly which contractions of the single-cover four-point tensor enter the original two-block charged return. The harmonic normal-product difference is not that two-block return. Its matrix lift does, however, replace one complete central summand by a Catalan combination, and leaves an exact two-term residue test at two after the actual joint conductor is retained.

The companion [harmonic contraction](charged-harmonic-contraction.md) supplies the four-point crossing relation and its polynomial/Catalan derivation. Those derivations are not repeated here. All formulas below retain the physical reflection, the selected interchange, both actual top coevaluations, matrix multiplication, and the positive charged intermediate levels in the first contraction.

## Normalization and single-cover tensor

Put

\[
h=nm,\qquad N=2h,\qquad
P^+=U_{1,0},\quad P^-=U_{-1,0},\quad
H=P^+_h\cong V_n.
\tag{1}
\]

Use the normalized invariant bilinear form \(B\), and choose bases \(u_i\in P^+_h\), \(v^i\in P^-_h\) with

\[
B(u_i,v^j)=\delta_{ij}.
\tag{2}
\]

These are invariant-form duals. The companion note uses duals for the top OPE pairing \(\beta=(-1)^hB\). Switching between the conventions multiplies every \(v^i\) by \((-1)^h\). Every four-point kernel below contains two such dual factors and is unchanged. A single Casimir state changes by that sign.

For either orientation of opposite charges, define the actual product

\[
P_r(x,y)=x_{2h-r-1}y\in U_r,\qquad r\geq0.
\tag{3}
\]

The ordinary and reflected four-index tensors are

\[
\begin{aligned}
K_r(i,j;k,l)
&=B\bigl(P_r(u_i,v^j),P_r(v^k,u_l)\bigr),\\
K_r^{\mathrm{ref}}(i,j;k,l)
&=B\bigl(r_0P_r(u_i,v^j),P_r(v^k,u_l)\bigr).
\end{aligned}
\tag{4}
\]

Reflection in the second formula acts on an actual base state. No lift of \(r_0\) to an automorphism of the whole cyclic extension is assumed.

Write \(\rho\) for the actual zero-mode action of \(U\) on \(H\), and \(\tau=e^{L_1}(-1)^{L_0}\) for the adjoint anti-involution. If \(d_\alpha,d^\alpha\) are actual Gram-dual bases of \(U_r\), then

\[
\boxed{
\begin{aligned}
K_r(i,j;k,l)
&=\sum_\alpha
\rho(d^\alpha)_{ji}\rho(\tau d_\alpha)_{kl},\\
K_r^{\mathrm{ref}}(i,j;k,l)
&=\sum_\alpha
\rho(r_0d^\alpha)_{ji}\rho(\tau d_\alpha)_{kl}.
\end{aligned}}
\tag{5}
\]

For the signs in this identity, primary adjointness and skew symmetry on the lowest space give

\[
\begin{aligned}
B(P_r(u_i,v^j),d)
&=(-1)^hB(v^j,(u_i)_{r-1}d)\\
&=(-1)^{h+r}\rho(d)_{ji}.
\end{aligned}
\tag{6}
\]

The positive skew-symmetry derivatives vanish because they would act on a charged state below weight \(h\). The other opposite product gives the same sign and the matrix \(\rho(\tau d)\). The two signs cancel in (5). Reflection is moved onto \(d^\alpha\) using invariance of the base form.

Define the two matrix partial traces

\[
\begin{aligned}
\mathcal C_r&=\sum_\alpha\rho(\tau d_\alpha)\rho(d^\alpha),\\
\mathcal R_r&=\sum_\alpha\rho(\tau d_\alpha)\rho(r_0d^\alpha).
\end{aligned}
\tag{7}
\]

Equivalently,

\[
\boxed{
(\mathcal C_r)_{ki}=\sum_aK_r(i,a;k,a),\qquad
(\mathcal R_r)_{ki}=\sum_aK_r^{\mathrm{ref}}(i,a;k,a).}
\tag{8}
\]

These are exactly the unsplit operators in [the original return comparison](charged-unsplit-return-comparison.md#unsplit-tensor-factorization-of-the-shifted-return). In particular, they retain the actual inverse base Gram matrix. Equations (4) and (5) are two expressions for the same tensors, not two independent arithmetic normalizations.

## What the harmonic scalar selects

The scalar four-point difference from the companion note has coefficients

\[
a_r=\sum_{i,j}\left[K_r(j,i;j,i)-K_r(j,j;i,i)\right].
\tag{9}
\]

Define the actual trace-weighted base return

\[
\mathcal V_r
=\sum_\alpha
\operatorname{Tr}_H\rho(\tau d_\alpha)\,\rho(d^\alpha).
\tag{10}
\]

Then (5) gives the exact identities

\[
\boxed{
\begin{aligned}
(\mathcal V_r)_{ki}&=\sum_aK_r(i,k;a,a),\\
\Delta_r&=\mathcal C_r-\mathcal V_r,\\
a_r&=\operatorname{Tr}_H\Delta_r.
\end{aligned}}
\tag{11}
\]

The retained operator \(\mathcal V_r\) is an ordinary OPE return. With the invariant-form dual convention (2), put

\[
\chi_r=\sum_aP_r(v^a,u_a).
\]

Equation (6) in the opposite orientation shows

\[
\boxed{\mathcal V_r=(-1)^{h+r}\rho(\chi_r).}
\tag{12}
\]

With OPE-dual top states, the sign becomes \((-1)^r\), as in the companion note. In particular, \(\mathcal C_0=I\), \(\mathcal V_0=(\dim H)I\), and \(\Delta_0=(1-\dim H)I\).

Thus the single-cover scalar is the trace of one antisymmetrized matrix partial contraction. It neither determines \(\mathcal C_r\) nor discards the actual state \(\chi_r\).

## Exact shifted-return contraction

Let \(f:P^+\to P^-\) be the actual \(r_0\)-semilinear module isomorphism used to define the original interchange \(J\). Set

\[
F_{ji}=B(u_j,fu_i).
\tag{13}
\]

On the two-block top, choose

\[
x_{ij}=u_i\otimes v^j,\qquad
y^{ij}=v^i\otimes u_j.
\tag{14}
\]

These are actual invariant-form duals, and also OPE-duals because their total weight \(N=2h\) is even. The selected interchange is exactly

\[
Jx_{ij}=\sum_{k,l}(F^{-1})_{kj}F_{li}\,u_k\otimes v^l.
\tag{15}
\]

Expanding both normal products in the original [shifted-return formula](charged-sewing-reduction.md#cover-and-genus-threshold) and pairing equal base grades gives

\[
\boxed{
\begin{aligned}
\frac{G_{\mathrm{sh}}}{m}
={}&\sum_{r+s=4h}\sum_{i,j,a,b,k,l}
(F^{-1})_{kj}F_{li}\\
&\quad\cdot K_r(k,a;i,a)
K_s^{\mathrm{ref}}(j,b;l,b).
\end{aligned}}
\tag{16}
\]

This exhibits both top coevaluations, the original \(J\), and the physical base reflection. In particular, it is a convolution over **all** \(r+s=4h\), rather than the single coefficient \(a_{2h}\).

By (8), equation (16) is

\[
\sum_{r+s=4h}
\operatorname{Tr}_H(\mathcal C_rF^{-1}\mathcal R_s^tF).
\tag{17}
\]

The module intertwining property of \(f\) and contragredience give

\[
F\rho(d)=\rho(\tau r_0d)^tF,
\qquad
F^{-1}\rho(d)^tF=\rho(r_0\tau d).
\tag{18}
\]

Using symmetry and \(r_0\)-invariance of the actual coevaluation in (7), this implies

\[
F^{-1}\mathcal R_s^tF=\mathcal R_s.
\tag{19}
\]

No symmetry of the matrix \(F\), positivity of its form, or extension of \(J\) is needed. Hence the complete bridge is

\[
\boxed{
\frac{G_{\mathrm{sh}}}{m}
=\operatorname{Tr}_{\mathcal M_N}(JC_{2N})
=\sum_{r+s=2N}\operatorname{Tr}_H(\mathcal C_r\mathcal R_s).}
\tag{20}
\]

The last expression agrees with the independent base-Zhu derivation. Formula (16) identifies exactly which single-cover tensor contractions it uses.

## First return and positive charged level

The first contraction requires additional matrix data. For \(u\in U_a\), define actual opposite-field maps on the two charged tops by

\[
\begin{aligned}
O^\pm_{a,i}(u):P^\pm_h&\longrightarrow P^\pm_{h+i},\\
O^\pm_{a,i}(u)x
&=x_{a-i-1}u\\
&=(-1)^{a-i}\sum_{j=0}^{i}(-1)^j
T^{[j]}u_{a-i+j-1}x,
\qquad i\geq0.
\end{aligned}
\tag{21}
\]

The last equality is finite skew symmetry; terms with \(j>i\) would lie below the charged lowest weight. The vacuum case is included: \(O^\pm_{0,i}(\mathbf1)=T^{[i]}\). Adjoints below are between the actual contragredient charge spaces at the indicated grades.

Using actual Gram-dual bases of \(U_a\), put

\[
\boxed{
\begin{aligned}
\mathcal C_{a,i}
&=\sum_\alpha
\bigl(O^-_{a,i}(d_\alpha)\bigr)^\dagger
O^+_{a,i}(d^\alpha),\\
\mathcal R_{a,i}
&=f_h^{-1}\left[
\sum_\alpha
\bigl(O^+_{a,i}(d_\alpha)\bigr)^\dagger
O^-_{a,i}(r_0d^\alpha)
\right]f_h.
\end{aligned}}
\tag{22}
\]

Both are endomorphisms of \(H\). At level zero, \(O^\pm_{a,0}(u)=(-1)^a o(u)\), so

\[
\mathcal C_{a,0}=\mathcal C_a,
\qquad
\mathcal R_{a,0}=\mathcal R_a.
\tag{23}
\]

For a base tensor of weights \(a,b\) with \(a+b=N\), its full charged skew product decomposes into the opposite-field maps with \(i+j=N\). Pairing distinct individual output grades gives zero. Applying the actual tensor-product coevaluation and then the interchange trace therefore gives

\[
\boxed{
\frac{F_0}{m}
=\operatorname{Tr}_{\mathcal M_N}(JK_N)
=\sum_{\substack{a+b=N\\i+j=N}}
\operatorname{Tr}_H(\mathcal C_{a,i}\mathcal R_{b,j}).}
\tag{24}
\]

This argument uses the original opposite charged pairings, with their actual normalization. It introduces no independent charged-level coevaluation: (21) and its adjoint are finite words in the base action and divided coordinate operators. All positive charged levels in (24) remain.

Equivalently, define the matrix series

\[
\mathcal C(x,y)=\sum_{a,i\geq0}\mathcal C_{a,i}x^ay^i,
\qquad
\mathcal R(x,y)=\sum_{a,i\geq0}\mathcal R_{a,i}x^ay^i,
\quad
\mathcal H(x,y)=\operatorname{Tr}_H(\mathcal C(x,y)\mathcal R(x,y)).
\tag{25}
\]

Every indicated coefficient is a finite sum. The exact complete defect is

\[
\boxed{
\frac{E_0}{m}
=[x^Ny^N]\mathcal H(x,y)
-[x^{2N}y^0]\mathcal H(x,y).}
\tag{26}
\]

Thus the two original contractions are coefficients of one actual matrix-kernel convolution. The single-cover harmonic relation constrains a matrix contraction in its \(y^0\) part. It does not identify the two coefficient extractions in (26).

## Matrix harmonic substitution

The companion note applies the four-point crossing identity before the final scalar trace. In the notation (11), it gives

\[
\begin{aligned}
\boldsymbol\Delta(t)&=\sum_{r\geq0}\Delta_rt^{r-2h},\\
t^{2h}(1-t)^{2h}\boldsymbol\Delta(t)
&=(2t-1)\mathbf Q(t(1-t)),\\
\deg\mathbf Q&\leq\left\lfloor\frac{3h-1}{2}\right\rfloor.
\end{aligned}
\tag{27}
\]

The coefficients \(\mathbf Q_k\) are actual endomorphisms of \(H\), with \(\mathbf Q_0=(\dim H-1)I\). Its integer coefficient change and Catalan extraction yield

\[
\boxed{
\mathcal C_N
=\mathcal V_N+
\sum_k\operatorname{Cat}_{N-k-1}\mathbf Q_k,
\qquad N=2h.}
\tag{28}
\]

No arithmetic conductor is spent on the coefficient change. The actual coefficient conductor, and the conductor of its subsequent product with \(\mathcal R_N\), are still required. No harmonic crossing relation for the reflected tensor \(K_r^{\mathrm{ref}}\) is assumed here.

The central term \(r=s=N\) in (20) can now be replaced exactly. Define the retained finite scalar

\[
\begin{aligned}
\mathfrak T={}&
\sum_{\substack{a+b=N\\i+j=N}}
\operatorname{Tr}_H(\mathcal C_{a,i}\mathcal R_{b,j})\\
&-\sum_{\substack{r+s=2N\\r\ne N}}
\operatorname{Tr}_H(\mathcal C_r\mathcal R_s)
-\operatorname{Tr}_H(\mathcal V_N\mathcal R_N).
\end{aligned}
\tag{29}
\]

Then the exact arithmetic target is

\[
\boxed{
\frac{E_0}{m}
=\mathfrak T-
\sum_k\operatorname{Cat}_{N-k-1}
\operatorname{Tr}_H(\mathbf Q_k\mathcal R_N).}
\tag{30}
\]

The scalar \(\mathfrak T\) retains the complete first contraction, every noncentral part of the second contraction, and the actual Casimir return from (12). The order of matrix multiplication in (30) is retained.

## Two-term dyadic target

Let \(R\) now be a characteristic-zero DVR above two, with uniformizer \(\pi\). Choose a joint conductor \(\delta\geq0\) which makes each of the finitely many scalar contractions displayed in (29) and each \(\operatorname{Tr}_H(\mathbf Q_k\mathcal R_N)\) integral after multiplication by \(\pi^\delta\). This is an actual conductor of the products and selected contractions; it is not supplied by good reduction of a cover or by scalar harmonic symmetry. A larger available bound can be used.

Since the odd prime \(m>3\) divides \(h=nm\), \(h\) is not a power of two. Let

\[
2^b<h<2^{b+1},\qquad
k_1=N-2^b,\qquad k_2=N-2^{b+1}.
\tag{31}
\]

The Catalan parity result from the companion note applies to (30) and gives the exact residue reduction

\[
\boxed{
\pi^\delta\frac{E_0}{m}
\equiv
\pi^\delta\mathfrak T
-\pi^\delta\operatorname{Tr}_H
\bigl((\mathbf Q_{k_1}+\mathbf Q_{k_2})\mathcal R_N\bigr)
\pmod{2R}.}
\tag{32}
\]

Consequently one additional dyadic gain for the complete trace,

\[
E_0/m\in2\pi^{-\delta}R,
\]

is equivalent to the concrete finite condition

\[
\boxed{
\pi^\delta\mathfrak T
\equiv\pi^\delta\operatorname{Tr}_H
\bigl((\mathbf Q_{k_1}+\mathbf Q_{k_2})\mathcal R_N\bigr)
\pmod{2R}.}
\tag{33}
\]

This is the strongest arithmetic consequence of the bridge alone. It replaces the entire central Catalan sum by two specified **matrix** pairings, while retaining all the other original terms and their joint conductor. It does not prove (33), provide an automatic order-four gain, or remove the base discriminants. Further progress needs a relation between the positive-level matrices in (24), the noncentral reflected convolution in (29), and these two pairings. Scalar data \(a_r\) or scalar coefficients \(\operatorname{Tr}\mathbf Q_k\) alone do not provide that relation.

The universal Lin–Pei proposition remains unresolved. The bridge is an actual tensor and mode identity, not an inference from the two constructions having the same covering genus.
