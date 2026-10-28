# Residual comparison for the physical critical cap

Tenth-batch research, 2026-10-28. The cofinite residual source admits an actual two-input product map, with both derived target degrees retained, and an original relative physical cap after the required precision is kept. The ternary cap uses the accepted restricted tail; the dyadic cap uses the new lifted central tail modulo sixteen. There is also a fixed-coordinate map from the original bounded functional-dual module into the dual of the primal quotient. Its residual Gram cokernel has a split weight-two detector, so this map does not establish a Gram isomorphism or vacuum primitivity. These are author derivations awaiting independent review; the universal divisibility proposition remains unresolved.

## Source and normalization

Use the accepted refined seed \(S\) over the characteristic-zero DVR \(R\), its fraction field \(K\), and its original normalized invariant form \(B\). Let \(p=2\) or \(3\), and put

\[
A=R/pR,\qquad F=S\otimes_R A,\qquad
Q=S^\#,\qquad G=Q\otimes_R A.
\tag{1}
\]

Every grade of \(S\) and \(Q\) is finite free over \(R\). The physical realization \(Q\simeq S^\vee\) therefore identifies \(G_h\) with \(F_h^\vee=\operatorname{Hom}_A(F_h,A)\). This is the ordinary functional dual of the original primal module. It does not identify \(G\) with \(F\).

Retain

\[
e=\frac{\omega}{12},\qquad
L_e=S+\frac1{12}I_\omega\subset Q\cap\frac1{12}S,\qquad
\tau=D e,\qquad
M_D=S+D L_e,\qquad D=\dim V_n.
\tag{2}
\]

The [actual cap theorem](two-marked-critical-saturation.md) gives, when \(n\in R^\times\),

\[
J_D=B(M_D,M_D)=R+\frac{D^2}{12}R,
\qquad
H_D/\operatorname{Tor}_R H_D\simeq J_D.
\tag{3}
\]

Here \(H_D\) is the sphere-current coinvariant of the two actual coefficient modules. Its vacuum is primitive exactly when \(\mathcal T_2=nD^2/12\) is integral. The original two elliptic marks have degrees \(H_0,H_1\), and the two raw critical coefficient operations have reflection center \(2n\). Neither is replaced by a self-pairing of one residual degree.

Fix \(M\ge1\). The [restricted conformal construction](restricted-conformal-tail.md) supplies a full-coordinate-stable vertex ideal

\[
I=I_M\subset F,\qquad
\operatorname{wt}_{\min}(I)\ge2pM>2,\qquad
I\subset\operatorname{rad}(\overline B).
\tag{4}
\]

Write \(W=F/I\). Its full \(C_2\) quotient is finite over \(A\). Its original primal evaluator is the descended trace on \(S\), with the original vacuum character; it is not asserted to be the graded character of \(W\).

## The original dual annihilator

The quotient dual is a canonical submodule of the original dual:

\[
W^\vee
=\operatorname{Ann}_G(I)
=\{\lambda\in G:\lambda(I)=0\}.
\tag{5}
\]

All duals are graded duals. The equality holds grade by grade without a projectivity assumption on \(W\). At the fixed marked coordinate, the annihilator is stable under the original contragredient modes and divided Möbius operators because \(I\) is stable under their opposite actions. Moreover the modes of \(I\) act trivially on \(W^\vee\): their adjoints send \(F\) into \(I\).

No same-representation full positive-coordinate action on \(Q\) is assumed. Ordinary dual frame changes remain available, but are not identified with the physical positive-coordinate action on \(L_e\); the original [dual-module construction](dual-module-node.md#the-fixed-coefficient-module) makes this distinction explicit. Thus (5)–(7) give a fixed-coordinate mode and divided-Möbius comparison, while the full coordinate covariance of the two-input product below uses \(L_e\) directly.

The primal Gram map \(\bar b:F\to G\), \(\bar b(x)=\overline B(x,-)\), consequently factors as

\[
\bar b_W:W\longrightarrow W^\vee.
\tag{6}
\]

The radical hypothesis gives (6), not invertibility of (6).

There is a further actual map that uses the special bounded dual insertion. Reduce the original inclusion \(j:L_e\hookrightarrow Q\). Its value on \(e\) is a weight-two functional, so \(j_A(e)\) annihilates \(I\) by (4). Its value on \(S\) annihilates \(I\) by the primal radical property. Since \(L_e\) is generated from \(S,e\) by the retained modes and Hasse translations, stability of the annihilator proves

\[
\boxed{
j_A:L_e\otimes_R A\longrightarrow W^\vee
\subset G.
}
\tag{7}
\]

The same conclusion holds on \(M_D\otimes_R A\). This uses the original physical inclusion into \(Q\), not a newly chosen dual lattice or a generic rank-one argument.

Equation (7) does not imply that \(I\) acts trivially on the intrinsic reduction \(L_e\otimes_R A\). Its possible kernel is exact:

\[
\ker j_A
\simeq
\operatorname{Tor}_1^R(Q/L_e,A)
\simeq
\frac{L_e\cap pQ}{pL_e}.
\tag{8}
\]

Thus the intrinsic \(I\)-action lands in (8), while its image in the quotient dual is zero. Removing this kernel is a further operation on the original dual insertion, not a harmless change of notation.

The contragredient framework in odd characteristic is developed in [Li–Mu, arXiv:1711.00986v1, §3](https://arxiv.org/html/1711.00986v1#S3). That paper assumes an odd-characteristic field. The present maps at two and over nonreduced \(A\) instead reduce the accepted integral opposite-coordinate and Hasse identities; no extension of that field theorem is assumed.

## A split residual Gram obstruction

The quotient has not changed weight two:

\[
W_2=F_2,\qquad W_2^\vee=G_2.
\tag{9}
\]

Since \(e\in S^\#\), the original identity \(B(\omega,-)=12B(e,-)\) gives

\[
\bar b_W(\bar\omega)=0.
\tag{10}
\]

On the other hand,

\[
j_A(e)(\bar\omega)=B(e,\omega)\bmod p=n\bmod pR.
\tag{11}
\]

Assume \(n\in R^\times\). Evaluation at \(\bar\omega\) therefore factors through the weight-two Gram cokernel and has the explicit section supplied by the original divided stress:

\[
\begin{aligned}
\chi_\omega:
\operatorname{coker}(\bar b_W)_2&\longrightarrow A,
&
[\lambda]&\longmapsto\lambda(\bar\omega),\\
s_\omega:A&\longrightarrow\operatorname{coker}(\bar b_W)_2,
&
a&\longmapsto\left[\frac a n j_A(e)\right].
\end{aligned}
\tag{12}
\]

Symmetry of the original form and (10) make \(\chi_\omega\) well-defined, and (11) gives \(\chi_\omega s_\omega=1_A\). Hence

\[
\boxed{
A\text{ is a split quotient of }
\operatorname{coker}(\bar b_W)_2.
}
\tag{13}
\]

This is an actual nonzero residual Gram obstruction, not just a possible radical. It survives every \(I_M\), including quotients preserving arbitrarily large finite ranges.

For the selected physical mark, (12) reads

\[
\chi_\omega([j_A(\tau)])=nD\bmod pR.
\tag{14}
\]

Consequently

\[
\boxed{
j_A(\tau)\in\operatorname{im}\bar b_W
\quad\Longleftrightarrow\quad
D\in pR
\qquad(n\in R^\times).
}
\tag{15}
\]

The forward implication is (14). For the reverse implication, \(D\in pR\) makes \(j_A(\tau)=0\). Thus no claim that the other Gram cokernel components vanish is needed.

Because \(D\) is an ordinary integer, for \(p=2,3\) and \(n\) a local unit,

\[
D\in pR
\quad\Longleftrightarrow\quad
\frac{nD^2}{12}\in R.
\tag{16}
\]

At two this uses \(2v_2(D)\ge2\); at three it uses \(2v_3(D)\ge1\). These equivalences remain valid after ramification and do not apply Frobenius to arbitrary elements of the possibly nonreduced ring \(A\).

Combining (3), (15) and (16) identifies an exact residual source target:

\[
\boxed{
\text{the actual cap vacuum is primitive}
\quad\Longleftrightarrow\quad
j_A(D e)\text{ has a lift through }\bar b_W.
}
\tag{17}
\]

The right side is a condition on the original functional-dual mark inside the cofinite residual source. The new quotient and its primal pairing radical do not establish that lift.

This equivalence uses the arithmetic of the selected integer \(D\); it is not a sewing isomorphism between the sphere cap quotient and the residual Gram cokernel. Passing further to the quotient by the full Gram radical does not bypass the problem: that radical contains \(\bar\omega\), while the original \(e\)-functional takes it to \(n\). The selected functional \(j_A(De)\) descends across this additional radical quotient exactly when \(D\in pR\), by the same argument.

## The unchanged physical stress block

There is also an explicit integral description of the obstruction before reduction. For \(n\in R^\times\), the functional \(B(e,-)/n\) takes \(\omega\) to one. It splits the original grade-two primal lattice orthogonally:

\[
S_2=R\omega\oplus S_2^0,
\qquad
S_2^0=\ker B(e,-).
\tag{18}
\]

Indeed \(B(\omega,S_2^0)=12B(e,S_2^0)=0\). The corresponding original dual decomposes as

\[
Q_2=R\frac{\omega}{12n}\oplus(S_2^0)^\#.
\]

The original Gram complex therefore has the actual direct summand

\[
\boxed{
\left[R\omega
\xrightarrow{\ 12n\ }
R\frac{\omega}{12n}\right].
}
\tag{19}
\]

The selected vector is \(\tau=nD\,\omega/(12n)\). Its original linking norm is \(nD^2/12\bmod R\). Reducing (19) modulo \(p\) makes its displayed differential zero, which produces the source of (10)–(14); it does not remove the mixed-characteristic differential \(12n\) or its linking form.

Since \(I_2=0\), the residual quotient leaves this entire local primal/dual block unchanged. In the elliptic Gram cone it occurs in the two original cohomological degrees, with the chosen residue pairing between them. A comparison that replaces (19) by a perfect quotient pairing would remove exactly the obstruction under investigation.

## What happens to the mixed coevaluation

For a finite grade \(h\), let

\[
\Omega_h\in F_h\otimes_A F_h^\vee
\]

be the reduction of the original ordinary coevaluation. Its primal projection is

\[
\beta_h=(\pi_h\otimes1)\Omega_h
\in W_h\otimes_A F_h^\vee,
\tag{20}
\]

corresponding to the actual quotient map \(\pi_h:F_h\to W_h\).

There is a precise distinction between (20) and replacing the dual leg. The tensor \(\beta_h\) lies in the image of

\[
W_h\otimes_A W_h^\vee
\longrightarrow W_h\otimes_A F_h^\vee
\tag{21}
\]

if and only if \(W_h\) is projective over \(A\). To prove the forward direction, write a lift as \(\sum_i w_i\otimes\lambda_i\); the equality with \(\pi_h\) gives \(w=\sum_iw_i\lambda_i(w)\) on \(W_h\), the finite dual-basis criterion. Conversely a finite dual basis gives the lift. This criterion uses the original tensor, rather than postulating a quotient propagator.

Over a residue field every finite grade is projective. Over \(R/pR\), projectivity of the quotient grades is an additional issue. In the selected finite range it is already settled: if \(h<2pM\), then \(I_h=0\), \(W_h=F_h\), and (20) is exactly the original mixed coevaluation. One may choose \(M\) so this includes both the grade-two bridge and the original critical grade \(n\).

Even when (21) lifts, it is a coevaluation for the ordinary quotient dual. It supplies no inverse to the residual Gram map (6). Equations (10)–(14) prohibit that inverse in the selected stress direction. The original two-dual physical cap is therefore not produced by changing the label of the dual leg.

## The selected two-input carrier

The [actual two-marked extension](two-marked-stress-cap.md) retains

\[
E_e=L_e/S,\qquad
E_e^{(2)}=L_e/12L_e,\qquad
0\longrightarrow Q_\omega
\longrightarrow E_e^{(2)}
\longrightarrow E_e
\longrightarrow0,
\tag{22}
\]

together with the derived input \([S\to L_e]\otimes_R[S\to L_e]\). Its real product modes are

\[
\overline Y_r^{(2)}([a],[b])
=[(12a)_r b]\pmod{12L_e}.
\tag{23}
\]

The selected fourth pole remains

\[
\overline Y_3^{(2)}(D[e],D[e])
=nD^2[\mathbf1]\in R/12R.
\tag{24}
\]

The companion note supplies a stronger chain-level lift. With both complexes in homological degrees one and zero, it is

\[
\widetilde\mu:
[S\to L_e]\otimes_R[S\to L_e]
\longrightarrow[L_e\xrightarrow{12}L_e]((z)),
\tag{24a}
\]

where

\[
\begin{aligned}
\widetilde\mu_0(a\otimes b)&=12Y(a,z)b,\\
\widetilde\mu_1(s\otimes b,a\otimes t)
&=Y(s,z)b+Y(a,z)t,\\
\widetilde\mu_2&=0.
\end{aligned}
\tag{24b}
\]

The mixed skew intertwiner makes every displayed value integral in \(L_e\). The target differential verifies the degree-one chain identity, and the two degree-two tensor signs cancel. These are identities of the actual fields.

Reduction modulo \(p\) leaves the target \([L_{e,A}\xrightarrow0 L_{e,A}]\). No underived reduction of (22) is asserted to remain exact at its left end; its Tor terms and both target copies remain. In particular, \(\omega\otimes e\) and \(e\otimes\omega\) are degree-one cycles because the primal \(\omega\) maps to \(12e=0\). Their fourth-pole images are \(n\mathbf1\) in the degree-one target, while \(e\otimes e\) has the same fourth-pole image in degree zero.

The complementary [residual two-marked extension](residual-two-marked-extension.md) constructs the actual central-creation tail

\[
N_M(L_{e,A})
=\sum_{r\ge1}(a_M)_{-r}L_{e,A}.
\]

Its quotient \(\widehat L_M=L_{e,A}/N_M(L_{e,A})\) is an actual \(W\)-module. Central commutation and the full mixed skew/Hasse identity make (24a) descend to

\[
[W\to\widehat L_M]
\otimes_A^{\mathbf L}
[W\to\widehat L_M]
\longrightarrow
[\widehat L_M\xrightarrow0\widehat L_M]((z)).
\tag{24c}
\]

The quotient complexes are not assumed to be flat or resolutions of their zeroth homology. Their current action is retained, without identifying the higher derived current homology of the original current algebra with that of a quotient current algebra.

Taking \(2pM>\max(n,4)\) preserves the critical grades, both stress input states and the target vacuum. Thus the critical marks retain \(nD^2\) in both target degrees: \(De\otimes De\) uses degree zero, while \(D\omega\otimes De\) and \(De\otimes D\omega\) use degree one. These are coefficient-resolution degrees, not an identification with the original elliptic \(H_0/H_1\) marks.

At three, \(R/12R\simeq R/3R\), so the residual fourth pole records the whole selected central class. At two, reduction modulo two does not by itself recover the whole extension over \(R/4R\). For the special integer mark and \(n\) odd, vanishing of \(D\bmod2\) nevertheless implies \(D^2/4\in R\), as used in (16). This does not settle the remaining dyadic factor in the original linear target \(12\mid nD\).

## Descent of the original relative cap

The intrinsic central tail can be compared with both original dual legs. Put

\[
\mathcal T_{12}=(12^{-1}R)/R\subset K/R.
\]

The original bound \(B(L_e,L_e)\subset12^{-1}R\) makes the pairing

\[
b_{\mathrm{rel}}(x,y)=B(x,y)\bmod R
\tag{25}
\]

take values in \(\mathcal T_{12}\). At three, \(3\mathcal T_{12}=0\); at two, \(4\mathcal T_{12}=0\). This is the scalar target for the respective residue-ring bilinear map, rather than the whole group \(K/R\).

At three, the actual central state \(a_M\) is primary and has regular field on \(L_e/3L_e\). The original opposite-mode adjoint therefore gives

\[
B((a_M)_{-r}x,y)\in B(L_e,3L_e)\subset R
\qquad(r\ge1).
\tag{26}
\]

The divided \(L_1\)-corrections are also multiples of three and are included in this assertion. Thus (25) descends to the two intrinsic module quotients:

\[
\boxed{
\widehat L_M\otimes_{R/3R}\widehat L_M
\longrightarrow\mathcal T_{12}.
}
\tag{27}
\]

This is the original physical residue cap. No inverse of (6) and no quotient-dual pairing is used.

At two, a regular tail only modulo two would give \(B(L_e,2L_e)\subset(1/6)R\), which need not be integral. The [lifted conformal quotient](lifted-conformal-quotient.md#full-coordinate-precision-by-a-further-finite-power) now supplies the precise deeper-tail input: choose an adequate normal power \(a=b_{2,4}^{(-1)M}\). It lies in \(I_\omega\), is central and regular on \(S/16S\), and is full-coordinate primary modulo sixteen. Its weight is \(256M\), and its primal ideal gives a full-\(C_2\)-finite quotient. Choose \(M\) so this weight exceeds \(\max(n,4)\). Then

\[
12a_r x=a_r(12x)\in16S
\quad\Longrightarrow\quad
a_rL_e\subset(16/12)S\subset4L_e
\qquad(r\ge0).
\tag{28}
\]

The full adjoint, including its divided-primary corrections, now gives \(B(a_{-r}L_e,L_e)\subset R\). If \(N_4\) is its actual negative-mode tail in \(L_e/4L_e\), the original relative cap descends to

\[
\boxed{
\widehat L_4\otimes_{R/4R}\widehat L_4
\longrightarrow\mathcal T_{12},
\qquad
\widehat L_4=(L_e/4L_e)/N_4.
}
\tag{29}
\]

The product map (24c) has the corresponding modulo-four version, with both target copies retained because \(12=0\) modulo four. The stated lifted-tail theorem is the input for (29); no perfect cap is assumed.

Both (27) and (29) preserve the original selected value

\[
b_{\mathrm{rel}}(D[e],D[e])
=\frac{nD^2}{12}\bmod R.
\tag{30}
\]

They provide an actual relative cap over the cofinite residual source, but do not make it zero. They are fixed-coordinate two-point cap comparisons; full coordinate covariance of the product source does not by itself supply the missing global holomorphic sewing relation.

The surviving stress line is particularly explicit. Under \(\mathcal T_{12}\simeq R/12R\), the scaled residual form is \(\beta(x,y)=12B(x,y)\bmod12R\), with \(\beta(e,e)=n\). When \(n\) is a local unit, the weight-two line generated by \(e\) splits orthogonally by the projection \(x\mapsto n^{-1}\beta(e,x)e\). The high tail does not alter this line. Thus the actual relative cap still contains a unit-norm stress direction: at three, if the integer \(D\) is not divisible by three, its selected norm is a unit; modulo four the vector \(2de\) can have zero norm without being zero or radical. These are graded pairing statements, not decompositions as full VOA modules.

A linear Gram lift at modulo-four precision would be stronger than the selected condition. When \(n\) is odd and \(D\equiv2\pmod4\), the two-input value (30) is zero, whereas evaluation at \(\omega\) obstructs a lift of \(De\) through the residual Gram map modulo four. Thus this higher-precision construction must retain its two-input cap, rather than substitute a primal lift of each divided state.

There is a useful precision refinement for the [selected half-rotation extension](selected-half-rotation-extension.md). Choose the same lifted tail at primal precision thirty-two. Its polar action sends \(L_e\) into \(8L_e\), and the identical adjoint estimate gives \(B(N_8,L_e)\subset2R\). Therefore the original quadratic function

\[
q_{\mathrm{rel}}(x)=\frac12B(x,x)\bmod R
\]

descends to the intrinsic quotient of \(L_e/8L_e\) by that tail. Both the cross term \(B(x,N_8)\) and the half-norm of \(N_8\) are integral, which proves the assertion directly. Its selected value is still \(nD^2/24\bmod R\); this does not make it vanish. At this precision the original product target differential is \(12\equiv4\pmod8\), so the zero-differential modulo-four target cannot be substituted into the higher-precision comparison.

## The remaining cap comparison

The new map (7) puts the original bounded functional-dual insertion into the cofinite residual quotient's ordinary dual. The actual product map (24c) and the relative caps (27), (29) retain both original marks. The exact obstruction (12)–(17) shows what remains to construct: a holomorphic relation that lifts the selected functional \(j_A(D e)\) through the original residual Gram map at modulo-\(p\) precision, or an equivalent two-marked relation annihilating (24) or (30).

The primal evaluator descended to \(W\) is still the original \(S\)-trace. Its value on the vacuum is not replaced by the quotient's character. Likewise, the ordinary quotient dual in (5) is only the target of the displayed physical map, not a replacement for the original Gram dual, original coevaluation, or mixed-characteristic linking form.

A whole splitting of (22) is already known to be too strong. The current result supplies an actual dual comparison and an exact selected obstruction, while leaving the vacuum-primitivity assertion open.
