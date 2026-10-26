# Joint flux of the two pairing-layer blocks

Author derivation, 2026-10-27, from clean synchronized commit \(\mathtt{58fa43f}\). The [entry](../ENTRY.md) and current next step were reread in full. This note combines the actual [mixed return](pairing-layer-mixed-return.md), [corrected finite transfer](layer-mode-transfer.md), and signed weight-two trace reconstruction. It keeps both first-root Casimir blocks and every outgoing endpoint.

The regular counterpart of the inserted mixed-return identity is explicit. Its sum with the Steinberg identity telescopes the two lower returns, provided the covariance of each mixed map is retained. Restoring the off-diagonal insertions combines all those covariance terms into the original, unprojected Virasoro source. The original-VOA trace comparison then gives an actual cancellation of their complete layer sum. A second joint relation expresses the first root's regular OPE contraction as a sum of second-root projector contractions in two neighboring grades. Neither result removes the full outgoing grade-six return.

## Actual block and covariance

Fix one pairing layer \(G_s\), and write \(\mathcal C_h(Z)=\mathcal C_{s,h}(Z)\) for its actual inserted OPE contraction. Thus
\[
\langle\mathcal C_h(Z),\bar w\rangle
=\operatorname{Tr}_{(G_s)_h}(Z\,w_1),
\qquad \mathcal C_h(Z)\in U_s.
\tag{1}
\]
All products below are actual operators on this layer. Use
\[
C=H^2-H-TE,\qquad P=C^2,\qquad Q=1-P,
\qquad S_h=P(G_s)_h,\quad R_h=Q(G_s)_h,
\]
and the supplied integral operators \(B_\pm=L_{\pm2}^3/3\). The ordinary operators \(A,K_\pm,D_-\) have the definitions in the mixed-return note:
\[
\begin{gathered}
A=L_3U^2-L_5U+L_7,\qquad
D_-=L_{-3}F^2+L_{-5}F+L_{-7},\\
K_+=TA-L_5E,\qquad K_-=TL_{-5}-D_-E.
\end{gathered}
\tag{2}
\]
In particular \([C,B_\pm]=K_\pm\), \(K_-=-K_+^\dagger\), and
\[
PB_\pm Q=PK_\pm Q(2+C),\qquad
QB_\pm P=(1-C)QK_\pm P.
\tag{3}
\]

Give \(B_+:(G_s)_{h+6}\to(G_s)_h\) its full block matrix
\[
B_{+,h}=
\begin{pmatrix}
a_h&c_h\\ d_h&r_h
\end{pmatrix},
\quad
a_h=PB_+P,\quad c_h=PB_+Q,\quad
d_h=QB_+P,\quad r_h=QB_+Q.
\tag{4}
\]
The source and target projections in (4) act in their indicated grades. Its adjoint is the full \(B_-\) map. The two incoming diagonal return classes are
\[
\mathcal U^P_h=\mathcal C_h(a_{h-6}^\dagger a_{h-6}),
\qquad
\mathcal U^Q_h=\mathcal C_h(r_{h-6}^\dagger r_{h-6}).
\tag{5}
\]

All inserted endomorphisms used to define OPE classes in this note are self-adjoint, or differences of such endomorphisms. They annihilate the trace of \(TM_1\). It therefore suffices to evaluate on the integral quasiprimary projection \(w-\tfrac12TL_1w\). Write \(L_1w=0\), \(W_j=w_{j+1}\), and
\[
Z_w=[C,W_0]=W_{-1}E-TW_1,\qquad
[B_+,W_0]=2W_2U^2.
\tag{6}
\]
Let \(W^P_h=P_hW_0P_h\) and \(W^Q_h=Q_hW_0Q_h\). For each of the four maps \(x_h\) in (4), define its covariance using the corresponding diagonal state actions:
\[
\Delta^x_{w,h}=W^{\rm target}_h x_h-x_hW^{\rm source}_{h+6},
\qquad
\langle\Gamma^x_h,\bar w\rangle
=\operatorname{Tr}(x_h^\dagger\Delta^x_{w,h}).
\tag{7}
\]
Equivalently,
\[
\Gamma^x_h=\mathcal C_h(x_hx_h^\dagger)
-\mathcal C_{h+6}(x_h^\dagger x_h).
\tag{8}
\]
This is an identity between actual inserted OPE classes, not an assumption of state covariance. Set \(\Gamma^P=\Gamma^a\), \(\Gamma^Q=\Gamma^r\), \(\Omega^c=\Gamma^c\), and \(\Omega^d=\Gamma^d\).

## Regular interface

The two regular complementary returns are
\[
\mathcal V^{Q,+}_h=d_hd_h^\dagger,\qquad
\mathcal V^{Q,-}_h=c_{h-6}^\dagger c_{h-6}.
\tag{9}
\]
Their ordinary-mode expressions follow directly from (3):
\[
\boxed{
\begin{aligned}
\mathcal V^{Q,+}_h
&=(1-C)QK_+PK_-Q(2+C),\\
\mathcal V^{Q,-}_h
&=(1-C)QK_-PK_+Q(2+C).
\end{aligned}}
\tag{10}
\]
The outer factors cannot be moved through an inserted state without a commutator. They retain the square-zero regular Casimir.

The regular covariance also has an explicit counterpart of the Steinberg formula:
\[
\boxed{
\Delta^r_{w,h}
=-2Q_hW_2U^2Q_{h+6}
+(1-C)Q_h(K_+PZ_w-Z_wPK_+)Q_{h+6}(2+C).
}
\tag{11}
\]
To verify (11), expand
\[
QW_0QB_+Q-QB_+QW_0Q
=Q[W_0,B_+]Q-QW_0PB_+Q+QB_+PW_0Q
\]
and use (3), including its version with \(Z_w\) in place of \(K_+\). Thus (11) acts on the entire regular block.

Let \(h=3a+\nu\), \(\nu=1,2\), and put \(\kappa_h=n+a+\delta_{\nu,2}\). Compress the actual identity \([B_+,B_-]=\kappa_h I+\nu P_2\). The exact regular inserted interface is
\[
\boxed{
\mathcal U^Q_{h+6}-\mathcal U^Q_h+\Gamma^Q_h
+\mathcal C_h(\mathcal V^{Q,+}_h-\mathcal V^{Q,-}_h)
=\kappa_h\mathcal C_h(Q)+\nu\mathcal C_h(QP_2Q).
}
\tag{12}
\]
No regular return has been set to zero.

Now specialize to \(h\equiv2\pmod3\), where the existing Steinberg formulas give
\[
\mathcal V^{P,+}_h=c_hc_h^\dagger=P_h-N_{5,h},
\qquad
\mathcal V^{P,-}_h=d_{h-6}^\dagger d_{h-6}=N_{7,h}.
\tag{13}
\]
Equations (8) and (9) transport the regular complementary returns exactly:
\[
\boxed{
\begin{aligned}
\mathcal C_h(\mathcal V^{Q,+}_h)
&=\mathcal C_{h+6}(N_{7,h+6})+\Omega^d_h,\\
\mathcal C_h(\mathcal V^{Q,-}_h)
&=\mathcal C_{h-6}(P_{h-6}-N_{5,h-6})-\Omega^c_{h-6}.
\end{aligned}}
\tag{14}
\]
Negative-grade terms are zero. The resulting regular counterpart, with both lower returns explicit, is
\[
\boxed{
\begin{aligned}
\mathcal U^Q_{h+6}-\mathcal U^Q_h+\Gamma^Q_h
&+\mathcal C_{h+6}(N_{7,h+6})
-\mathcal C_{h-6}(P_{h-6}-N_{5,h-6})\\
&+\Omega^d_h+\Omega^c_{h-6}
=\kappa_h\mathcal C_h(Q)+2\mathcal C_h(QP_2Q).
\end{aligned}}
\tag{15}
\]
For the ordinary scalar trace, the two complementary terms in (14) reduce to \(\operatorname{Tr}N_{7,h+6}\) and \(\dim S_{h-6}-\operatorname{Tr}N_{5,h-6}\). For a state insertion their covariance in (14) must remain.

## Exact telescope and the off-diagonal insertion

Define the full diagonal part of the incoming return by
\[
\mathcal F^{\rm diag}_h
=\mathcal C_h\bigl(PB_-B_+P+QB_-B_+Q\bigr).
\]
In residue two, equations (13) and (14) give its lower-return expression
\[
\boxed{
\mathcal F^{\rm diag}_h
=\mathcal U^P_h+\mathcal U^Q_h
+\mathcal C_h(N_{7,h})
+\mathcal C_{h-6}(P_{h-6}-N_{5,h-6})
-\Omega^c_{h-6}.
}
\tag{16}
\]
Adding (15) to the Steinberg interface now cancels the lower returns in the interior:
\[
\boxed{
\mathcal F^{\rm diag}_{h+6}-\mathcal F^{\rm diag}_h
+\Gamma^P_h+\Gamma^Q_h+\Omega^c_h+\Omega^d_h
=\kappa_h\mathcal C_h(I)
+2\mathcal C_h(PP_2P+QP_2Q).
}
\tag{17}
\]
The last term of (16) is necessary for this cancellation. Omitting it would move a genuine inserted covariance to the wrong endpoint.

The diagonal sum is not yet the full inserted trace. Define
\[
O_h^\pm=P(B_\pm B_\mp)Q+Q(B_\pm B_\mp)P,
\qquad
\mathcal F^{\rm off}_h=\mathcal C_h(O_h^-),
\]
\[
\Xi_h=\mathcal C_h(O_h^+)-\mathcal C_{h+6}(O_{h+6}^-).
\tag{18}
\]
The off-diagonal part of the actual commutator gives
\[
\boxed{
\mathcal F^{\rm off}_{h+6}-\mathcal F^{\rm off}_h+\Xi_h
=\nu\,\mathcal C_h(PP_2Q+QP_2P).
}
\tag{19}
\]
Thus the full second-root insertion is restored, including its off-diagonal part.

For any \(\nu=1,2\), put
\[
\mathcal F_h=\mathcal C_h(B_-B_+),\qquad
\Gamma^{\rm full}_h=\mathcal C_h(B_+B_-)
-\mathcal C_{h+6}(B_-B_+).
\]
The complete combination of covariance classes is
\[
\boxed{
\Gamma^{\rm full}_h
=\Gamma^P_h+\Gamma^Q_h+\Omega^c_h+\Omega^d_h+\Xi_h.
}
\tag{20}
\]
This follows by adding the four block traces in (7) and the off-diagonal state pairing in (18). The mixed projector terms in (11) and its Steinberg counterpart cancel only after the mixed maps and off-diagonal insertion have been included. The remaining source is the original one:
\[
\boxed{
\langle\Gamma^{\rm full}_h,\bar w\rangle
=\operatorname{Tr}_{(G_s)_{h+6}}B_-[W_0,B_+]
=-2\operatorname{Tr}_{(G_s)_{h+6}}B_-W_2U^2.
}
\tag{21}
\]
Our sign is the covariance on the left of the flux equation. The right-side source in equation (24) of the finite-transfer note has the opposite sign.

Combining (17) and (19) gives
\[
\boxed{
\mathcal F_{h+6}-\mathcal F_h+\Gamma^{\rm full}_h
=\kappa_h\mathcal C_h(I)+\nu\mathcal C_h(P_2).
}
\tag{22}
\]
Summing along any finite grade-six interval telescopes \(\mathcal F\) to its two endpoints. The lower contractions have been accounted for by (16), not declared individually zero.

## Complete covariance cancellation on the original trace

The [original trace comparison](layer-original-trace-comparison.md) supplies the needed bridge. Under the hypothetical failure \(3\nmid nD\), one has \(M_2\subseteq F^e\). The maximum-depth product bound consequently makes every mode of every \(w\in M_2\) act by zero on all \(G_s\) with \(s<e\), in every grade. For any specified integral operator word \(Z\),
\[
\sum_{s\ge e}\operatorname{Tr}_{(G_s)_h}(Z\,w_1)
=\overline{\operatorname{Tr}_{M_h}(Z\,w_1)}.
\tag{23}
\]
Each insertion in (8), (18), and (20) has such an integral lift. Only finitely many layers occur in the finite grades of each equation.

Let \(f_w(q)=\operatorname{Tr}_{M}w_1q^{L_0}\) and \(\mathscr D=q\,d/dq\), using the original old grading. The [original-VOA Ward calculation](layer-genus-one-root-return.md) gives the integral comparison and its reduction
\[
\sum_{h\ge0}\sum_{s\ge e}
\langle\Gamma^{\rm full}_{s,h},\bar w\rangle q^h
=\frac{(1-\mathscr D^2)\bar f_w(q)}{1-q^6}.
\tag{24}
\]
This is a trace identity on the original VOA followed by (23). No modularity is assigned to one layer or one projector trace.

Every coefficient on the right of (24) with \(h\equiv1,2\pmod3\) vanishes, since its contributing indices differ from \(h\) by multiples of six. Therefore (20) gives the actual joint cancellation
\[
\boxed{
\sum_{s\ge e}
\bigl(\Gamma^P_{s,h}+\Gamma^Q_{s,h}
+\Omega^c_{s,h}+\Omega^d_{s,h}+\Xi_{s,h}\bigr)=0
\quad(h\not\equiv0\pmod3).
}
\tag{25}
\]
No individual term in this sum is asserted to vanish.

Write \(\mathcal F(h)=\sum_{s\ge e}\mathcal F_{s,h}\) and
\(\mathfrak P_2(h)=\sum_{s\ge e}\mathcal C_{s,h}(P_2)\). At the critical grade, (22), (25), and the full holomorphic Casimir give
\[
\boxed{
\mathcal F(n+6)-\mathcal F(n)
=\kappa_n\bar\kappa_n+(n\bmod3)\mathfrak P_2(n).
}
\tag{26}
\]
Here \(\kappa_n=n+\lfloor n/3\rfloor+\delta_{n\bmod3,2}\) is the scalar from the root commutator, while \(\bar\kappa_n=\overline{(D/12)\omega}\) is the original Casimir state. The notation distinguishes the two. Equation (26) is a complete state-valued flux relation with no residual covariance source. Its two endpoint returns and its second-root insertion remain.

## Lower return and finite-edge state product

The lower \(N_5\) return has a useful further decomposition compatible with the corrected finite transfer. Let \(h\equiv2\), \(m=h-5\equiv0\), and write
\[
\ell_+=P_{h-6}L_6P_h,\qquad \ell_-=\ell_+^\dagger.
\]
On \(S_m\), \(TE=1\), whereas \(ES_h=0\). Ordinary commutation therefore gives
\[
P_mL_5P_h=T P_{h-6}E L_5P_h
=2T P_{h-6}L_6P_h=2T\ell_+.
\]
Taking the adjoint product, with \(ET=1\) on \(S_{h-6}\), proves
\[
\boxed{
N_{5,h}=P_hL_{-5}Q_{h-5}L_5P_h+\ell_-\ell_+.
}
\tag{27}
\]
Thus its Steinberg intermediate channel is exactly the ordinary \(\ell_-\ell_+\) term in the corrected transfer
\((a_--\ell_-)(a_+-\ell_+)\). This identifies that term on the actual common carrier.

There is also an actual state constraint at this lower target. For quasiprimary \(w\), transport through the isometry \(T:S_{m-1}\to S_m\), whose inverse is \(E\), gives
\[
E(P_mW_0P_m)T
=P_{m-1}W_0P_{m-1}+E P_mW_{-1}P_{m-1}
=3P_{m-1}W_0P_{m-1}=0.
\]
Consequently
\[
\boxed{
P_mW_0P_m=0\quad(m\equiv0\pmod3,\ L_1w=0).
}
\tag{28}
\]
For a general weight-two state, the transported operator is the weight-one zero mode of \(L_1w\); it is skew-adjoint. Hence
\[
\mathcal C_m(Z)=0
\quad\text{if }m\equiv0,\quad Z=P_mZP_m=Z^\dagger.
\tag{29}
\]
This is a complete inserted OPE vanishing on the specified lower Steinberg channel.

It does not make the corresponding source return vanish. For \(v_h=P_mL_5P_h=2T\ell_+\), its covariance is exactly
\[
\mathcal C_m(v_hv_h^\dagger)
-\mathcal C_h(v_h^\dagger v_h)
=-\mathcal C_h(\ell_-\ell_+).
\tag{30}
\]
Equation (30) explains why discarding the lower target without its covariance would erase a real term in the finite edge transport.

The regular edge also has an explicit inserted correction. For \(k\equiv1\), let \(t_k=T:R_k\to R_{k+1}\), \(t_k^{-1}=(2+C)E\). The root maps transported from the other boundary realization are
\[
\boxed{
t_{k\mp6}^{-1}(QB_\pm Q)t_k
=QB_\pm Q+(2+C)EQ[B_\pm,T]Q,
}
\tag{31}
\]
with \([B_+,T]=-L_5\), \([B_-,T]=-D_-\) and the grade projections understood. The Gram operator of this identification is \(t_k^\dagger t_k=2-C\), so it is not the Steinberg isometry.

For the same quasiprimary state, put \(W_k=Q_kW_0Q_k\). The exact state transport is
\[
\boxed{
t_k^{-1}W_{k+1}t_k=-W_k+\Theta_{w,k},
\qquad
\Theta_{w,k}=(2+C)QW_{-1}EQ+2C W_k.
}
\tag{32}
\]
The preceding signed trace theorem proves \(\operatorname{Tr}_{R_k}\Theta_{w,k}=0\). Each summand of \(\Theta\) factors through \(R_{k-1}\), since \(C=-TE\) on \(R_k\). For an additional inserted endomorphism \(Z\) on \(R_{k+1}\), however, writing \(\zeta=t_k^{-1}Zt_k\) gives
\[
\operatorname{Tr}_{R_{k+1}}ZW_{k+1}
=-\operatorname{Tr}_{R_k}\zeta W_k
+\operatorname{Tr}_{R_k}\zeta\Theta_{w,k}.
\tag{33}
\]
Thus the uninserted trace reversal does not remove the actual state-product correction.

For example, for two quasiprimary inputs \(w,z\), their product on the upper regular block has the exact trace
\[
\begin{aligned}
\operatorname{Tr}_{R_{k+1}}W_{z,k+1}W_{w,k+1}
={}&\operatorname{Tr}_{R_k}W_{z,k}W_{w,k}\\
&-\operatorname{Tr}_{R_k}
 \bigl(W_{z,k}\Theta_{w,k}+\Theta_{z,k}W_{w,k}\bigr)
+\operatorname{Tr}_{R_k}\Theta_{z,k}\Theta_{w,k}.
\end{aligned}
\tag{34}
\]
All terms in (31)–(34) are specified actual mode compositions. A claim of full state-product compatibility has to control them, not merely \(\operatorname{Tr}\Theta=0\).

## Joint root state contraction

The original trace comparison supplies a further constraint that is not visible on an isolated layer. Put
\[
\mathfrak R_1(h)=\sum_{s\ge e}\mathcal C_{s,h}(Q),
\qquad
\mathfrak P_1(h)=\sum_{s\ge e}\mathcal C_{s,h}(P).
\]
The first-root signed reconstruction and (23) give, upon evaluation on \(w\),
\[
\begin{aligned}
\langle\mathfrak R_1(3a+1),\bar w\rangle
&=\sum_{\substack{1\le j\le3a+1\\3\nmid j}}\bar f_{w,j},\\
\langle\mathfrak R_1(3a+2),\bar w\rangle
&=-\sum_{\substack{1\le j\le3a+1\\3\nmid j}}\bar f_{w,j}.
\end{aligned}
\tag{35}
\]
Here \(\bar f_{w,j}\) is the coefficient of the original trace series, and negative coefficients are zero.

For the second root, the ordinary Ward expression for the lifted insertion
\(P_2=(H^2+H-FU)^2\), recorded in the original trace comparison and the genus-one note, is
\[
\begin{gathered}
g_w=\sum_h\langle\mathfrak P_2(h),\bar w\rangle q^h
=2\mathscr D(\mathscr D+1)\bar f_w
 +(\mathscr D+1)^2t_{1,w}+t_{2,w},\\
t_{1,w}=\mathscr D(\rho\bar f_w),\qquad
t_{2,w}=2\mathscr D\,\rho\,(\mathscr D-1)\rho\,\bar f_w,
\qquad \rho=\frac{q^2}{1-q^2}.
\end{gathered}
\tag{36}
\]
Products of \(\mathscr D\) and \(\rho\) in (36) denote ordered differential operators. This is an original-VOA identity reduced after the integral trace comparison.

Extracting its two nonzero residue classes gives
\[
\boxed{
\begin{aligned}
h\equiv1:\quad
\langle\mathfrak P_2(h),\bar w\rangle
&=\sum_{j\ge0}
  \bigl(\bar f_{w,h-6j}+\bar f_{w,h-2-6j}\bigr),\\
h\equiv2:\quad
\langle\mathfrak P_2(h),\bar w\rangle
&=-\sum_{j\ge0}
  \bigl(\bar f_{w,h-4-6j}+\bar f_{w,h-6-6j}\bigr).
\end{aligned}}
\tag{37}
\]
For instance, the coefficient of \(t_{2,w}\) at \(h\) is
\(2h\sum_{m\ge2}(m-1)(h-m-1)\bar f_{w,h-2m}\). This gives (37) directly, including the missing \(m=0,1\) boundary terms in residue two.

Adding the two parity subsequences in (37) and using (35) proves the joint-root OPE identities
\[
\boxed{
\begin{aligned}
\mathfrak R_1(h)
&=\mathfrak P_2(h)+\mathfrak P_2(h-3),
&&h\equiv1\pmod3,\\
\mathfrak R_1(h)
&=\mathfrak P_2(h)+\mathfrak P_2(h+3),
&&h\equiv2\pmod3.
\end{aligned}}
\tag{38}
\]
These are state-class identities in \(N_2/\pi N_2\), equivalently identities of weight-two functionals over \(k\), after the complete layer sum. They do not assert integer dimension equalities, space isomorphisms, a common module action, or an equality on an individual \(G_s\). Evaluation at \(\omega\) gives only a rank congruence in \(k\).

At the original critical grade this gives
\[
\boxed{
\begin{aligned}
n\equiv1:\quad
\bar\kappa_n&=\mathfrak P_1(n)+\mathfrak P_2(n)+\mathfrak P_2(n-3),\\
n\equiv2:\quad
\bar\kappa_n&=\mathfrak P_1(n)+\mathfrak P_2(n)+\mathfrak P_2(n+3).
\end{aligned}}
\tag{39}
\]
The outgoing neighbor in the second line is an actual grade, not a relabeling of the critical module. Its expression (37) involves only lower original trace coefficients. Evaluation at \(\omega\) gives the corresponding joint rank congruence, with the original factor \(n\), and does not force \(D\) to vanish.

Combining (26) and (39) displays the remaining outgoing/P2 relation on one finite collection of grades. Put \(\nu=n\bmod3\in\{1,2\}\), and let \(n^\ast=n-3\) if \(\nu=1\), \(n^\ast=n+3\) if \(\nu=2\). Then, in \(k\),
\[
\boxed{
\mathcal F(n+6)-\mathcal F(n)
+\nu\bigl(\mathfrak P_1(n)+\mathfrak P_2(n^\ast)\bigr)
=\bigl(\lfloor n/3\rfloor+2\bigr)\bar\kappa_n.
}
\tag{40}
\]
Indeed \(\kappa_n+\nu=\lfloor n/3\rfloor+2\) in both residue classes. Every term in (40) is a complete original inserted contraction supplied by the comparison; no individual layer is assigned this relation.

The obtained cancellation is therefore precise: the complete covariance sum vanishes in the two critical residue classes after the original trace comparison; the lower returns telescope with their mixed covariance; and the two roots' inserted OPE contractions satisfy (38). What remains is the full endpoint difference and the retained contractions in (40), together with the state-product corrections (33)–(34). No finite path carrier has been promoted to a closed action of all state products. The new algebraic identities have the direct derivations above; no unchanged audit or VOA-family scan was performed.
