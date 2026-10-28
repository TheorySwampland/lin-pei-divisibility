# Marked cyclic polarization in the finite mode return

At fixed total propagator degree \(3n\), the total Euler mark is the integral scalar \(n\). It preserves the factor of three in every complete nonconstant cyclic orbit, including an original physical-dual observation that is transported together with the three legs. A physical mark attached to one leg has an explicit conjugation defect. A bare one-leg energy mark is a useful exception: its three conjugates add to the total energy, so it also preserves the factor of three on a grade divisible by three.

Moving an intrinsic energy mark through a path of shift \(3t\) produces a separate \(-t\)-weighted Ward term. The full finite primitive \(\Psi_N\) retains this term, the zero-frequency physical-mark commutator, and every vacuum cut. The cyclic contraction of the creator cube also retains the exact seam \(D^3-D\). None of these identities cancels the fixed holomorphic scalar \(\alpha^3\) or proves a new divisor from scalar telescoping.

The [entry](../ENTRY.md) was read in full. The inputs are the actual [finite kernel primitive](ternary-resonant-boundary-relation.md), the [ordinary and cyclic mode expansions](ternary-resonant-mode-return.md), and the [coherent cube](ternary-cyclic-cube-homotopy.md). All maps below use their original modes and literal functional-dual coevaluations. These are author derivations awaiting independent review.

## Original coevaluation and cyclic transport

Let \(R\) be the arithmetic DVR above three, \(P_r=S_r\), and \(U=S^{\otimes3}\). Write \(H=L_0^{(1)}+L_0^{(2)}+L_0^{(3)}\), and let \(\sigma\) be right cyclic permutation of the three sheets. All retained grades in the finite comparison lie between zero and \(N\).

For an actual finite free grade \(U_d\), retain
\[
c_d^U=\sum_a\varphi_a\otimes e_a,
\qquad
c_d^U(T)=\sum_a\varphi_a\otimes Te_a.
\tag{1}
\]
The \(\varphi_a\) are the literal duals of the original basis. Under the invariant form they are the original elements of \(U_d^\#\); no perfect seed pairing is substituted. Permute the dual and primal labels together. Then
\[
\sigma c_d^U(T)=c_d^U(\sigma_dT\sigma_d^{-1}).
\tag{2}
\]

For an actual insertion \(B_d\), let \(M_Bc_d^U(T)=c_d^U(B_dT)\). The insertion may be defined over \(K\) when a physical-dual state requires this; integrality of its value must then be checked in its specified target. The ordinary and cyclic contractions are
\[
\tau_{\epsilon,B}(T)
=\operatorname{Tr}_{U_d}(\epsilon_dB_dT),
\qquad \epsilon=1,\sigma.
\tag{3}
\]
This convention places the mark before the cyclic seam. Moving it to the other side changes its leg by conjugation, exactly as in the next identity.

Put \(\mathsf N=1+\sigma+\sigma^2\), acting by simultaneous permutation of every retained label. The actual coevaluation identity is
\[
M_B\sigma^jc_d^U(T)
=\sigma^jM_{\sigma^{-j}B\sigma^j}c_d^U(T).
\tag{4}
\]
Consequently, for either contraction in (3), or for any cyclically invariant linear observation \(F\) of these coevaluations,
\[
\boxed{
\begin{aligned}
F M_B\mathsf N c_d^U(T)
&=F M_{B^{\mathrm{orb}}}c_d^U(T),\\
B^{\mathrm{orb}}
&=B+\sigma^{-1}B\sigma+\sigma^{-2}B\sigma^2,\\
F M_B\mathsf N c_d^U(T)-3FM_Bc_d^U(T)
&=F M_{\Delta_B}c_d^U(T),\qquad
\Delta_B=B^{\mathrm{orb}}-3B.
\end{aligned}}
\tag{5}
\]
There is no averaging or division in (4)–(5). In particular, an invariant mark has \(\Delta_B=0\). If the observation takes values in an \(R\)-module \(A\), the conclusion is membership in \(3A\); vanishing follows when \(3A=0\). It does not follow merely from describing a generally fractional physical-dual value as a trace.

These identities apply before scalar return. To see their compatibility with the actual primitive, use arbitrary homogeneous tensor inputs
\[
u=a_1\otimes a_2\otimes a_3,
\qquad v=b_1\otimes b_2\otimes b_3.
\]
The full mode expansions, the path differential, and the coevaluations (1) all commute with simultaneous cyclic permutation of the three pairs \((a_i,b_i)\). Every coefficient \(a_{m,k}\) or \(\ell_{m,0}\) in \(\Psi_N\) is scalar. Therefore the supplied finite formula gives the literal relation
\[
\boxed{
\Psi_N(\mathsf N x)=\mathsf N\Psi_N(x),
\qquad
d\Psi_N(\mathsf N x)=\mathsf N\mathcal Z_N(x),
}
\tag{6}
\]
for each retained tensor of mode-input labels \(x\). Expanding a cube or polarizing its labels therefore keeps complete cyclic orbits in the actual mode-path source, not merely in its matrix character.

## A mark on one leg

On \(U_{3r}\), put \(E=H/3=rI\). This is an integral operator on this grade, without defining \(H/3\) integrally on every grade. An invariant physical insertion \(P\) gives the invariant mark \(EP\), and hence
\[
FM_{EP}\mathsf N x=3r\,FM_Px.
\tag{7}
\]

For an unsymmetrized insertion \(B=A^{(1)}\), its orbit sum is
\[
B^{\mathrm{orb}}=A^{(1)}+A^{(2)}+A^{(3)}.
\tag{8}
\]
There is generally no integral average of (8), and the last line of (5) is its exact defect. A one-leg energy mark has more structure:
\[
\boxed{
\sum_{j=0}^2\sigma^{-j}L_0^{(1)}\sigma^j
=H=3rI\quad\text{on }U_{3r},
\qquad
FM_{L_0^{(1)}}\mathsf N x=3rF(x).
}
\tag{9}
\]
Thus failure of one-leg invariance alone does not remove the factor of three for energy. Its discrepancy from three copies of the first placement is exactly
\[
3F M_{rI-L_0^{(1)}}x.
\tag{10}
\]
The same conclusion holds for \(L_0^{(1)}P\) when \(P\) is invariant. It is not valid for a general physical insertion tied to the first leg.

There is a direct original-mode version of (8). For the ordinary return, let \(A_i:P_{m_i}\to P_{m_i}\) be the retained two-mode matrices. Its one-leg marked orbit sum is
\[
\boxed{
\sum_{i=1}^3
\operatorname{Tr}_{P_{m_i}}(B_{m_i}A_i)
\prod_{j\ne i}\operatorname{Tr}_{P_{m_j}}A_j.
}
\tag{11}
\]
For the cyclic return retain the actual rectangles
\[
C_i:P_{m_i}\longrightarrow P_{m_{i+1}},
\qquad m_4=m_1.
\]
In the mode expansion these are precisely
\[
C_i^+=b_{m_{i+1}-k_i}a_{k_i-m_i},
\qquad
C_i^-=a_{m_{i+1}-k_i}b_{k_i-m_i},
\tag{12}
\]
and all the intermediate \(P_{k_i}\) remain. For either sign separately, the three marked placements sum to
\[
\boxed{
\operatorname{Tr}_{P_{m_1}}
\left(
B_{m_1}C_3C_2C_1
+C_3B_{m_3}C_2C_1
+C_3C_2B_{m_2}C_1
\right).
}
\tag{13}
\]
With convention (3), the last summand is the first-leg placement before the seam. Its difference from one third of (13) need not be integral. More usefully, (13) minus three times that last summand is the exact six-mode Ward defect
\[
\boxed{
\operatorname{Tr}_{P_{m_1}}
\left(
(B_{m_1}C_3-C_3B_{m_3})C_2C_1
+2C_3(B_{m_3}C_2-C_2B_{m_2})C_1
\right).
}
\tag{14}
\]
Every factor in (14) is an original rectangular mode return with its original functional dual. For \(B_m=mI\), (11) and (13) are their respective unmarked returns multiplied by \(m_1+m_2+m_3\). If that sum is \(3r\), both retain the factor of three, even when individual slot shifts have mixed signs.

## Marked boundary before contraction

Let \(X:U_r\to U_s\), \(Y:U_s\to U_r\), where \(s=r+k\), and retain the weighted path
\[
p=(Y\mid X),
\qquad dp=q^k[YX]_r-[XY]_s.
\tag{15}
\]
Brackets mean the actual operator endpoint, equivalently its original coevaluation (1). The canonical rectangular coevaluation identity
\[
(1\otimes X)c_r^U=(X^\vee\otimes1)c_s^U
\tag{16}
\]
justifies changing the cut with the literal functional dual. It does not use a perfect invariant-form pairing.

Insert \(B_s\) at the upper vertex and define \(p_B=(Y\mid B_sX)\). Directly from the two endpoint operators,
\[
\boxed{
M_Bdp=dp_B+q^k[(B_rY-YB_s)X]_r.
}
\tag{17}
\]
This is the finite marked operator/coevaluation relation. An actual physical zero mode gives an actual additional mode insertion in \(p_B\); if it is fractional, (17) is read in the original generic-fiber source with that same denominator retained.

For completeness, the cyclic seam need not commute with an individual polarized path. Let
\[
S_\epsilon(Y)=\epsilon_rY-Y\epsilon_s.
\]
The exact weighted contraction of (17), including this possible seam, is
\[
\boxed{
\begin{aligned}
\tau_{\epsilon,B}(dp)
=q^s\operatorname{Tr}_{U_r}\bigl(
&\epsilon_r(B_rY-YB_s)X\\
&+S_\epsilon(Y)B_sX
\bigr).
\end{aligned}}
\tag{18}
\]
Here \(\tau\) on an endpoint of grade \(d\) includes its propagator \(q^d\). Formula (18) follows from rectangular trace cyclicity, with no cyclic identification of the two source endpoints. For a full cube mode, \(Y\) intertwines the sheet cycle and the second line is zero. If the path is expanded into individual mixed tensor terms, that line must be retained until the complete equivariant sum is restored.

## The complete marked primitive

Use the exact coefficients and paths of the [kernel primitive](ternary-resonant-boundary-relation.md#primitive-for-the-complete-kernel-row):
\[
\begin{aligned}
\Psi_N={}&-\sum_{k=1}^N\sum_{m=0}^{N-k}
a_{m,k}q^mR_{r,k}
+\sum_{m=1}^N\ell_{m,0}q^mp_{N-m,0},\\
r={}&N-m-k,\qquad s=r+k,\\
R_{r,k}={}&(V_{-k}\mid U_k)-(U_{-k}\mid V_k),\\
p_{r,0}={}&(U_0\mid V_0),
\qquad d\Psi_N=\mathcal Z_N.
\end{aligned}
\tag{19}
\]
In particular \(dR_{r,k}=q^kE_{r,k}-C_{s,k}\), where
\[
E_{r,k}=(V_{-k}U_k-U_{-k}V_k)|_{U_r}.
\]

Define the actual marked paths
\[
R_{r,k;B}
=(V_{-k}\mid B_sU_k)-(U_{-k}\mid B_sV_k),
\qquad
p_{r,0;B}=(U_0\mid B_rV_0),
\tag{20}
\]
and let \(\Psi_{N;B}\) be (19) with these paths substituted, using exactly the same coefficients. Set
\[
W_{r,k}(B)
=(B_rV_{-k}-V_{-k}B_s)U_k
-(B_rU_{-k}-U_{-k}B_s)V_k.
\tag{21}
\]
Applying (17) term by term gives the finite relation
\[
\boxed{
\begin{aligned}
M_B\mathcal Z_N-d\Psi_{N;B}
={}&-\sum_{k=1}^N\sum_{m=0}^{N-k}
a_{m,k}q^{m+k}[W_{r,k}(B)]_r\\
&+\sum_{m=1}^N\ell_{m,0}q^m
[[B_{N-m},U_0]V_0]_{N-m}.
\end{aligned}}
\tag{22}
\]
Equation (22) is before any scalar contraction. It retains the actual zero-frequency commutator and the terms \(r=0\). It can therefore be paired with a trilinear observation of the original physical-dual labels without declaring those faces zero first.

For cube inputs all the left factors in (20) intertwine \(\epsilon=1,\sigma\). Their marked-path boundaries have zero corresponding contraction by (18). Thus the full marked value is exactly
\[
\boxed{
\begin{aligned}
\tau_{\epsilon,B}(\mathcal Z_N)=q^N\biggl[
&-\sum_{k=1}^N\sum_{m=0}^{N-k}
a_{m,k}\operatorname{Tr}_{U_r}(\epsilon_rW_{r,k}(B))\\
&+\sum_{m=1}^N\ell_{m,0}
\operatorname{Tr}_{U_{N-m}}
(\epsilon_{N-m}[B_{N-m},U_0]V_0)
\biggr].
\end{aligned}}
\tag{23}
\]
For a polarized subterm that has not restored equivariance, add the explicit seam contribution from (18). Equations (22)–(23) do not assume that an invariant physical mark commutes with the VOA modes.

## Energy transfer and fixed total degree

First restrict to the resonant subcategory, so \(r=3a\), \(k=3t\), \(s=3(a+t)\). For the intrinsic mark \(E_d=(d/3)I\), (17) and (21) give
\[
\boxed{
E_rY-YE_s=-tY,
\qquad W_{r,3t}(E)=-tE_{r,3t},
\qquad
\tau_{\epsilon,E}(dR_{r,3t})
=-tq^{r+3t}\operatorname{Tr}_{U_r}(\epsilon_rE_{r,3t}).
}
\tag{24}
\]
This is the exact change-of-grade defect. It survives at the lower vacuum grade \(r=0\). The energy part of the zero-frequency term is zero, whereas a general physical mark still has the commutator in the second line of (22).

For a combined physical and energy mark \(B_d=E_dP_d\), the actual transport commutator is
\[
\boxed{
B_rY-YB_s
=a(P_rY-YP_s)-tYP_s.
}
\tag{25}
\]
The first term is the physical insertion's Ward term; the second is its energy transfer. Cyclic invariance of \(P\) preserves the orbit factor in each complete orbit but does not set either term to zero.

Now fix \(N=3n\). Both endpoints of a term \(q^mp\) in (19) have the same total propagator degree:
\[
m+k+r=m+s=3n.
\tag{26}
\]
The total Euler mark \(\mathcal E=(q\partial_q)/3\) of the full unshifted return is therefore the integral scalar \(n\) on the complete selected source. At the lower and upper cut, respectively, it decomposes as
\[
\frac r3+\frac{m+k}{3}
=\frac s3+\frac m3=n.
\tag{27}
\]
The extra \(k/3=t\) in the lower propagator supplies the opposite of (24). This is an explicit coefficient-and-state transport identity. If \(m\) or \(k\) is not divisible by three, the separate summands in (27) need not be integral; their total \(n\) is integral. One must not apply an integral \(H/3\) observation independently to every nonresonant grade of the full \(\Psi_{3n}\).

For every retained mixed tensor \(x\) of this fixed total degree and every invariant observation \(F\),
\[
\boxed{
F\mathcal E\mathsf N x=3nF(x).
}
\tag{28}
\]
This proves survival of the mixed-orbit factor for the total mark. It does not identify a physical state-frame insertion with the scalar \(n\) after a cut change while omitting (24)–(25). The scalar telescoping of the fully compensated mark is automatic and supplies no independent divisor.

Restoring the original physical factor \(q^{-3n}\), the same unshifted mark is
\[
\frac13(q\partial_q+3n).
\tag{29}
\]
The physical coefficient has exponent zero, but the mark in (29) is still \(n\). Replacing it by the cylinder derivative alone discards the vacuum-shift contact.

## The projected mixed observation

For the parent's retained pairs \((g_i,\varphi_i)\), write
\[
u_i=\varphi_i(L_1^{[3]}g_i),
\qquad w_i=\varphi_i(L_1L_2g_i),
\]
and keep the integral trilinear observation
\[
\Lambda
=\sum_iw_i\prod_{j\ne i}u_j
-\sum_iu_i\prod_{j\ne i}w_j.
\tag{30}
\]
Every functional in (30) is the original dual on its stated output grade. Applying the same two operators on every leg makes \(\Lambda\) cyclically invariant before reduction. Consequently, whenever the actual mode/coeval transport to these labels is the complete equivariant one of (6),
\[
\boxed{
\Lambda(\mathsf N x)=3\Lambda(x),
\qquad
\Lambda(\mathcal E\mathsf N x)=3n\Lambda(x).
}
\tag{31}
\]
Both vanish in \(R/3R\). A raw mixed tensor with \(\Lambda(x)=1\) is consistent with (31); it is its complete orbit that has the additional factor.

For an unsymmetrized physical leg, replace (31) by the exact \(\Delta_B\) term in (5), or by its original-mode forms (11)–(14). For a cut change, pair the actual tensor identity (22), retaining (24)–(25) and the constant Laurent row. If a prior normalization divides a norm by three, its observation is the retained primitive value \(\Lambda(x)\); (31) is not a license to delete that divided value. The separate cap normalization, point transport, and legwise frame factors are outside this norm argument and remain unchanged.

## Literal creator cube and cyclic seam

Let \(D=\operatorname{rank}P_n\), choose the original basis \(u_i\) with literal dual \(\varphi_i\), and set
\[
c_i=\varphi_i\otimes u_i,
\qquad c_n=\sum_{i=1}^Dc_i,
\qquad
h_i=z^{-1}u_i\otimes\varphi_i\otimes\mathbf1.
\tag{32}
\]
The actual sphere residue gives \(dh_i=c_i-c_0\); hence \(h_n=\sum_i h_i\) satisfies \(dh_n=c_n-Dc_0\).

Use the full signed cube primitive
\[
\mathcal K(c,v,h)
=hcc+vhc+vvh+hhc+hvh-hhh,
\qquad
\mathbb D\mathcal K(c,v,h)=c^{\otimes3}-v^{\otimes3},
\tag{33}
\]
with its three bidegrees as in the coherent cube note. Put
\[
\mathcal K_n=\mathcal K(c_n,Dc_0,h_n),
\qquad
\mathcal K_i=\mathcal K(c_i,c_0,h_i).
\]
Select one representative of each nonconstant cyclic orbit of basis triples and define the actual finite coevaluation tensor
\[
\Omega_n=\sum_{[(i,j,k)]\text{ nonconstant}}c_i\otimes c_j\otimes c_k,
\qquad
\nu_D=\frac{D^3-D}{3}\in\mathbb Z.
\tag{34}
\]
The quotient defining \(\nu_D\) is the integer count of these orbits, not division of a holomorphic clearing scalar. Direct expansion gives
\[
\boxed{
\begin{aligned}
c_n^{\otimes3}-D^3c_0^{\otimes3}
={}&\sum_i(c_i^{\otimes3}-c_0^{\otimes3})
+\mathsf N(\Omega_n-\nu_Dc_0^{\otimes3}),\\
\mathbb D\left(\mathcal K_n-\sum_i\mathcal K_i\right)
={}&\mathsf N(\Omega_n-\nu_Dc_0^{\otimes3}).
\end{aligned}}
\tag{35}
\]
Thus the seam correction is present in a finite labelled coevaluation relation, together with its actual coherent primitive. Replacing the vacuum coefficient \(D^3\) by \(D\) without the last term of (35) changes that relation.

Let \(\Gamma_1\) pair each functional with its own state and let \(\Gamma_\sigma\) use the cyclic seam. On the original basis terms,
\[
\Gamma_1(c_i\otimes c_j\otimes c_k)=1,
\qquad
\Gamma_\sigma(c_i\otimes c_j\otimes c_k)
=\delta_{ij}\delta_{jk}\delta_{ki}.
\tag{36}
\]
Therefore
\[
\boxed{
\Gamma_1(c_n^{\otimes3})=D^3,
\quad
\Gamma_\sigma(c_n^{\otimes3})=D,
\quad
\Gamma_\sigma\mathbb D\mathcal K_n=D-D^3=-3\nu_D.
}
\tag{37}
\]
The original vacuum endpoint still has coefficient \(D^3\). Its prescribed propagator \(q^{3n}\), followed by the original physical factor \(q^{-3n}\), leaves exactly the same seam (37).

The intrinsic energy mark \(H/3\) takes value \(n\) on the critical triple and zero on the vacuum triple. Hence
\[
\Gamma_{\sigma,E}\mathbb D\mathcal K_n=nD,
\qquad
\Gamma_{\sigma,E}\mathbb D\left(\mathcal K_n-\sum_i\mathcal K_i\right)=0.
\tag{38}
\]
The latter equality follows because every nonconstant basis triple has zero cyclic contraction, while the intrinsic vacuum mark is zero. Thus correcting the unmarked seam does not eliminate the marked diagonal source. If the vacuum propagator is also given its transported total Euler mark, its contribution is \(nD^3\), and the corresponding complete cyclic difference is instead \(n(D-D^3)\). The difference between these two evaluations is the literal vacuum energy-transfer term, not a new relation on \(nD\).

For the full grade \(U_{3n}\), the original graded coevaluation is
\[
c_{3n}^U
=c_n^{\otimes3}
+\mathsf N\sum_{[(r,s,t)]\text{ nonconstant},\ r+s+t=3n}
c_r\otimes c_s\otimes c_t.
\tag{39}
\]
In (39), \(c_r\) denotes the full canonical coevaluation of \(P_r\), rather than the individual basis term in (32). The extra grade orbits are retained actual norms. Their cyclic identity contraction is zero because a cyclic cap can close only equal grades. The critical basis seam \(D^3-D\) in (35) remains separately present.

## Fixed holomorphic row

Apply the finite relation to each original witness pair, retaining
\[
\alpha\omega=\sum_i a_i\circ b_i,
\qquad
\sum_i(a_i^{\otimes3})\circ_2(b_i^{\otimes3})
=\alpha^3\omega^{\otimes3}+\mathsf N\Xi_\alpha.
\tag{40}
\]
The mixed norm in (40) has the marked factor of three exactly under the hypotheses of (5), (7), or (28). Its divided norm value remains available when the selected normalization calls for it. The actual finite boundary is still (22), including its physical-mark and energy contacts; the creator comparison is still (35), including its vacuum norm correction.

Equations (22), (31), and (35) provide the finite source interface for pairing the parent's symmetric mixed unit-layer functional with the marked return. They establish when the orbit factor survives and identify every local failure of that statement. They do not divide by \(\alpha\), replace the original physical dual, or infer the ternary target from an unmarked or fully compensated scalar telescope.
