# Two-state return on the pairing layer

Author derivation, 2026-10-27, from clean synchronized commit \(\mathtt{de5b177}\). The [entry](../ENTRY.md) was reread in full with the current next step. This note develops an actual two-state constraint beyond the [one-insertion root Ward calculation](layer-genus-one-root-return.md). The [fused-state commutant](layer-fused-state-commutant.md) supplies the companion state calculation; the [two-block product transfer](layer-quadratic-transfer.md) retains its separate off-block and state-product corrections.

There are two new structures. First, two integral weight-two states define an integral quadratic operator commuting with every supplied divided operation of the second root. Its difference from an actual fused-state zero mode is an explicit sum of ordinary return channels; the root-two channel cancels modulo three. Second, the complete covariance of the product of the two zero modes has an explicit integral genus-one formula. Its reduction detects this quadratic product trace, but the formula does not force vanishing in the two critical residue classes. Its stress partial contraction does vanish, agreeing with the earlier one-insertion result.

These are additional state-product identities. They do not yet force the critical arithmetic congruence. The new quadratic trace and the fused weight-four trace are retained rather than identified with the original one-point character.

## Full two-state collision

Let \(M\) be the supplied order over the DVR \(R\) above three, with central charge \(24n\), pairing layers \(G_s\), and \(e=v_\pi(3)\). The reduced conclusions below are under the hypothetical failure \(3\nmid n\dim V_n\). The original trace identities themselves are derived before reduction.

Use the original old grading \(H=L_0\), and define
\[
F_0(q)=\operatorname{Tr}_Vq^H,\qquad
f_c(q)=\operatorname{Tr}_V o(c)q^H
\]
for every homogeneous state \(c\). Let \(a,b\in M_2\), without a quasiprimary assumption, and put
\[
A_r=a_{r+1},\qquad B_r=b_{r+1},\qquad
Z_{a,b}(q)=\operatorname{Tr}_VA_0B_0q^H.
\tag{1}
\]
All traces in this note are first defined on the original characteristic-zero VOA and its integral order.

For \(m\in\mathbb Z\), the actual Jacobi commutator gives
\[
C_m(q):=\operatorname{Tr}_V[A_m,B_{-m}]q^H
=\sum_{j=0}^3\binom{m+1}{j}f_{a_jb}(q).
\tag{2}
\]
Set \(\rho_m=q^m/(1-q^m)\) for \(m>0\). Weighted trace cyclicity gives
\[
\operatorname{Tr}_VB_{-m}A_mq^H=\rho_mC_m,\qquad
\operatorname{Tr}_VA_{-m}B_mq^H=-\rho_mC_{-m}.
\tag{3}
\]
Normal ordering at old zero mode gives
\[
o(a_{-1}b)
=\sum_{m\le-2}A_mB_{-m}
+\sum_{m\ge-1}B_{-m}A_m.
\]
The exceptional \(m=-1\) term contributes \(-C_{-1}=-f_{a_0b}\) to its trace. Thus
\[
\boxed{
\begin{aligned}
Z_{a,b}
={}&f_{a_{-1}b}+f_{a_0b}\\
&-\sum_{m\ge1}\rho_m
\left[
2m f_{a_1b}+m f_{a_2b}
+2\binom{m+1}{3}f_{a_3b}
\right].
\end{aligned}
}
\tag{4}
\]
Every coefficient is a finite sum. The scalar \(a_3b\in R\mathbf1\), the current state \(a_2b\), and the weight-three state \(a_0b\) are all present before taking further trace reductions.

On a finite original grade,
\[
f_{a_0b}+f_{a_1b}
=\operatorname{Tr}[a_1,b_1]q^H=0.
\]
Also \(f_{a_2b}=0\), since a weight-one zero mode is skew-adjoint. These are trace statements, not equalities of states. With
\[
\sigma(q)=\sum_{m\ge1}m\rho_m,\qquad
\zeta(q)=2\sum_{m\ge1}\binom{m+1}{3}\rho_m,\qquad
a_3b=\mu(a,b)\mathbf1,
\]
equation (4) becomes
\[
\boxed{
Z_{a,b}=f_{a_{-1}b}-(1+2\sigma)f_{a_1b}
-\zeta\,\mu(a,b)F_0.
}
\tag{5}
\]
The kernels \(\sigma,\zeta\) have integral coefficients. In particular, \(\zeta\) is not defined by division by three in the residue field.

The genuinely new data in (4)–(5) are the actual fused states. Their traces cannot be reconstructed from \(f_a,f_b,F_0\) by the preceding one-insertion Virasoro Ward identities.

## Current contribution

For arbitrary \(a,b\in M_2\), set
\[
a^\circ=a-\tfrac12TL_1a,\qquad
b^\circ=b-\tfrac12TL_1b,\qquad
j_a=(L_1a)_0,\quad j_b=(L_1b)_0.
\tag{6}
\]
The first two zero modes are self-adjoint; \(j_a,j_b\) are skew-adjoint and commute with every Virasoro mode and its supplied divided operation. Hence
\[
\boxed{
Z_{a,b}=Z_{a^\circ,b^\circ}
+\tfrac14\operatorname{Tr}_Vj_aj_bq^H.
}
\tag{7}
\]
The same formula holds with a self-adjoint Virasoro return word inserted into the trace. Mixed terms vanish because that word commutes with the currents and trace adjointness changes their sign.

The current-current term remains in the product trace. Its complete \(B_\pm\)-covariance is zero exactly:
\[
[j_aj_b,B_+]=0.
\tag{8}
\]
Thus the covariance calculation below can use the quasiprimary pair, while the original endpoint trace still retains the additional term in (7). No assumption \(V_1=0\) is made.

## Actual quadratic root commutant

For this section, write \(a,b\) for the quasiprimary pair from (6). Put
\[
\lambda_a=B(\omega,a),\qquad
\lambda_b=B(\omega,b),\qquad
\mu=B(a,b),
\]
\[
V_a=A_0+\lambda_aI/4,\qquad
V_b=B_0+\lambda_bI/4,\qquad
X\circ Y=\tfrac12(XY+YX).
\tag{9}
\]
Here \(a_3b=\mu\mathbf1\). Let
\[
U=L_2,\quad F=L_{-2},\quad J=H+3n.
\]
The triples \((A_2,V_a,A_{-2})\) and \((B_2,V_b,B_{-2})\) transform exactly like \((U,J,F)\):
\[
[U,V_a]=2A_2,\quad [F,V_a]=-2A_{-2},\quad
[U,A_{-2}]=4V_a,\quad [F,A_2]=-4V_a.
\tag{10}
\]
The positive-positive and negative-negative brackets are zero, and the same relations hold for \(b\).

Define the actual integral operator
\[
\boxed{
\mathsf K_{a,b}
=V_a\circ V_b
-\tfrac12\bigl(A_2\circ B_{-2}+A_{-2}\circ B_2\bigr).
}
\tag{11}
\]
Direct application of (10) proves
\[
[\mathsf K_{a,b},U]=[\mathsf K_{a,b},F]
=[\mathsf K_{a,b},H]=0.
\tag{12}
\]
Consequently it commutes, before reduction, with all supplied divided powers of \(U,F\), including \(B_\pm=L_{\pm2}^3/3\). It is self-adjoint and preserves the actual pairing filtration. The fractions in (9)–(11) have only powers of two in their denominators.

This is a quadratic operator on the original state space, not a new state or a quotient representation.

## Relation to the fused state

Use the actual symmetric states and returns
\[
w=\tfrac12(a_{-1}b+b_{-1}a),\qquad
s=\tfrac12(a_1b+b_1a),\qquad
\mathsf Y=o(w)-2o(s),
\]
\[
\mathsf D_r=A_{-r}B_r+B_{-r}A_r\qquad(r\ge1).
\tag{13}
\]
The [companion state-product calculation](layer-quadratic-transfer.md) gives the exact normal-order identity
\[
o(w)=A_0\circ B_0+o(s)+\sum_{r\ge1}\mathsf D_r.
\tag{14}
\]
The sum is finite on each old grade. The singular collision at \(r=2\) gives
\[
[A_2,B_{-2}]-[A_{-2},B_2]=4o(s)+2\mu I.
\]
Therefore
\[
A_2\circ B_{-2}+A_{-2}\circ B_2
=\mathsf D_2+2o(s)+\mu I.
\tag{15}
\]
Combining (11), (14), and (15) proves the exact operator relation
\[
\boxed{
\begin{aligned}
\mathsf K_{a,b}
={}&\mathsf Y-\sum_{r\ge1}\mathsf D_r-\tfrac12\mathsf D_2
+\tfrac{\lambda_a}{4}B_0+\tfrac{\lambda_b}{4}A_0\\
&+\left(\tfrac{\lambda_a\lambda_b}{16}-\tfrac{\mu}{2}\right)I.
\end{aligned}
}
\tag{16}
\]

Under the hypothetical failure, the inherited depth theorem gives \(M_2\subseteq F^e\), \(e=v_\pi(3)\). Thus \(\lambda_a,\lambda_b,\mu\in3R\). After reducing the integral identity (16), the coefficient of \(\mathsf D_2\) is \(-3/2=0\):
\[
\boxed{
\overline{\mathsf K}_{a,b}
=\overline{\mathsf Y}
-\sum_{\substack{r\ge1\\r\ne2}}\overline{\mathsf D}_r.
}
\tag{17}
\]
This holds as an actual locally finite operator identity on every pairing layer. Every other return channel remains. The left side commutes with the divided second-root action; the [fused-state note](layer-fused-state-commutant.md) asserts only the stated ordinary commutants for its state zero modes.

The scalar terms in (16) multiply the entire uninserted character when traces are taken, including its lower-depth \(q^3\)-part. They have not been omitted before an integral normalization.

Set
\[
f(q)=\operatorname{Tr}_V(V_a\circ V_b)q^H,\qquad
k(q)=\operatorname{Tr}_V\mathsf K_{a,b}q^H,\qquad
\rho=\frac{q^2}{1-q^2},\quad \eta=1+2\rho.
\]
Equations (3) and (15) give another exact collision formula:
\[
\boxed{
k=f-\eta\left(f_s+\tfrac{\mu}{2}F_0\right).
}
\tag{18}
\]
Combining (5) and (16) gives, after the full reduction,
\[
\boxed{
\bar k=\overline{f_{\mathsf Y}}+(\sigma+\rho)\bar f_s.
}
\tag{19}
\]
Here \(f_{\mathsf Y}=\operatorname{Tr}\mathsf Yq^H\). Equations (17) and (19) distinguish the actual state-product identity from its trace consequence.

## Quadratic root covariance

Retain the integral tensor components
\[
T_0=V_a\circ V_b,\qquad
T_1=A_2\circ V_b+V_a\circ B_2,\qquad
T_2=A_2\circ B_2,
\]
and let \(T_{-1},T_{-2}\) be their adjoints. The relevant commutators are
\[
[U,T_0]=2T_1,\qquad [U,T_1]=4T_2,\qquad [U,T_2]=0,
\]
\[
[F,T_1]=-12T_0+4\mathsf K_{a,b},\qquad
[F,T_2]=-4T_1.
\tag{20}
\]
Over characteristic zero one could separate the invariant component by replacing \(T_0\) with \(T_0-\mathsf K_{a,b}/3\). That division is not used. Keep the integral trace combination
\[
y(q)=3f(q)-k(q),\qquad X=D+3n,\qquad D=q\frac{d}{dq}.
\tag{21}
\]

Define
\[
\mathsf R_j=\operatorname{Tr}_VF^jU^{j-1}T_1q^H,\qquad
\mathsf Q_j=\operatorname{Tr}_VF^jU^{j-2}T_2q^H.
\]
Weighted cyclicity and (20) give the following finite identities:
\[
\begin{aligned}
\mathsf R_1&=4\rho y,&
\mathsf Q_2&=16\rho^2y,\\
\mathsf R_2&=32\rho^2(X+3+4\rho)y,&
\mathsf Q_3&=192\rho^3(X+2+4\rho)y,\\
\mathsf R_3&=384\rho^3
\left[X^2+(7+10\rho)X+10+40\rho+32\rho^2\right]y.
\end{aligned}
\tag{22}
\]
As before, operator composition is read from right to left.

For a direct recursive derivation, write \(\mathsf S_j=\operatorname{Tr}F^jU^jT_0q^H\) and \(\mathsf A_j^K=\operatorname{Tr}F^jU^j\mathsf K_{a,b}q^H\). The first trace identities are
\[
\mathsf S_1=4\rho Xf+8\rho(1+\rho)y,\qquad
\mathsf A_1^K=4\rho Xk.
\]
The next identities are
\[
\begin{aligned}
\mathsf R_2&=\rho(24\mathsf S_1-24\mathsf R_1-8\mathsf A_1^K-4\mathsf Q_2),\\
\mathsf Q_3&=\frac{q^4}{1-q^4}
(12\mathsf R_2-48\mathsf Q_2+144\mathsf S_1-192\mathsf R_1-48\mathsf A_1^K),\\
\mathsf S_2&=8\rho(X-1)\mathsf S_1+2(1+\rho)\mathsf R_2,\\
\mathsf A_2^K&=8\rho(X-1)\mathsf A_1^K,\\
\mathsf R_3&=\rho(36\mathsf S_2-72\mathsf R_2+96\mathsf Q_2-12\mathsf A_2^K-8\mathsf Q_3).
\end{aligned}
\tag{23}
\]
For example,
\[
[T_1,F^3]=36F^2T_0-12F^2\mathsf K_{a,b}
+72FT_{-1}+96T_{-2}.
\]
Move the positive operators to the right and use adjointness to obtain the last line of (23). Substitution gives (22), including cancellation of the apparent \(1-q^4\) denominator.

Define the complete left-side product covariance by
\[
\Gamma_{T_0}(q)
=\sum_{h\ge0}q^h\left[
\operatorname{Tr}_{V_h}B_+B_-T_0
-\operatorname{Tr}_{V_{h+6}}B_-B_+T_0
\right].
\tag{24}
\]
Since
\[
[B_+,T_0]=2T_1U^2+8T_2U,
\]
moving \(T_1\) through \(U^2\) gives
\[
\Gamma_{T_0}
=q^{-6}\left(-\tfrac23\mathsf R_3+\tfrac83\mathsf Q_3\right).
\]
Now use (22), before reduction:
\[
\boxed{
\Gamma_{T_0}
=-256q^{-6}\rho^3
\left[
X^2+(5+10\rho)X+6+32\rho+32\rho^2
\right](3f-k).
}
\tag{25}
\]
All coefficients in (25) are integral, and \(q^{-6}\rho^3\) has no negative powers. The division implicit in \(B_\pm\) has been removed in characteristic zero.

For the original arbitrary pair from (6), the exact covariance is
\[
\Gamma_{a,b}
=\Gamma_{T_0}
-\tfrac{\lambda_a}{4}\Gamma_{b^\circ}
-\tfrac{\lambda_b}{4}\Gamma_{a^\circ}.
\tag{26}
\]
The scalar-scalar term and the current-current term have zero covariance. Their endpoint traces remain as described in (7) and (16).

## Reduced product source

Reduce the integral formulas (25)–(26). Since \(\lambda_a,\lambda_b\in3R\), the last two terms in (26) vanish after this normalization. Since \(3f-k\equiv-k\), the reduced source is
\[
\boxed{
\overline{\Gamma}_{a,b}(q)
=\frac1{1-q^6}\,\mathcal A\,\bar k(q),
\qquad
\mathcal A=D^2+(2+\rho)D+2\rho(1+\rho).
}
\tag{27}
\]
The reduced source has no factor \(1-D^2\) acting on the original product trace, so this formula does not force vanishing in old residue one or two.

There is a useful exact factorization over the residue field:
\[
\boxed{
\mathcal A=(1-q^2)(D-1)D(1-q^2)^{-1},
}
\tag{28}
\]
and hence
\[
\overline{\Gamma}_{a,b}(q)
=\frac1{(1-q^2)^2}(D-1)D
\left(\frac{\bar k(q)}{1-q^2}\right).
\tag{29}
\]
This identifies the product information detected by the source: \(D(D-1)\) selects the old residue-two part of the displayed weighted quadratic trace. The surrounding kernels still retain its complete old grading.

The stress partial gives a consistency relation with the original critical Casimir. For \(a=\omega\), (18) reduces to
\[
\bar k_{\omega,b}=(D+\eta)\bar f_b.
\]
Direct calculation gives
\[
\mathcal A(D+\eta)=D^3-D.
\]
The last operator is zero on every integral-degree series in characteristic three. Thus
\[
\boxed{\overline{\Gamma}_{\omega,b}(q)=0.}
\tag{30}
\]
The product source has zero stress partial; this does not make the entire two-state tensor zero.

The [original trace comparison](layer-original-trace-comparison.md) applies coefficientwise to (24): its word contains modes of the actual states in \(M_2\). Therefore (27) evaluates the complete sum of the actual layer product covariances, with both root blocks and all mixed terms retained. No per-layer modularity or separate block cancellation is asserted.

## Critical product condition and scope

The parent [fused-state calculation](layer-fused-state-commutant.md) supplies the exact additional critical value
\[
\operatorname{Tr}_{V_n}o(s)=\frac{D_n}{6}B(a,b)
\tag{31}
\]
for the quasiprimary pair. For arbitrary original inputs this becomes
\[
\operatorname{Tr}_{V_n}o(a_1b)
=\frac{D_n}{12}
\left(2B(a,b)-B(L_1a,L_1b)\right).
\tag{32}
\]
Equations (4), (16), (25), and (31) now place the original product trace, the actual fused state, and the divided root return in the same calculation. They go beyond resubstitution of a one-state Virasoro Ward identity: \(a_jb\), \(\mathsf K_{a,b}\), and the current-current term are new multiplication data.

The critical value of the product trace itself has not been determined. Formula (27) specifies its complete covariance rather than proving that covariance zero. The \(\mu/6\) normalization in (31) also shows why a scalar known to lie in \(3R\) cannot be discarded before the actual normalization: its critical fused trace can survive.

The additional state-product constraint is the actual identity (17), together with the normalized covariance (25)–(29) and the critical fused pairing (31)–(32). A universal arithmetic conclusion would need a further relation controlling the surviving quadratic trace or the retained returns \(\mathsf D_r\), including the two-block state-product correction. None is supplied merely by ordinary root commutation, by the zero stress partial (30), or by the original one-point modularity.

The new author checks compared 1,700 exact coefficients of the quadratic Ward recurrences, their integral normalization, and the stress partial, followed by 525 coefficients of the reduced source, its factorization, and stress annihilation. All passed. They are checks of the new universal operator formulas, not VOA-family divisibility scans or an audit of unchanged results.
