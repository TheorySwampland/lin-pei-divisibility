# Actual mode transfer through the layer complex

Author derivation, 2026-10-27, from clean commit \(\mathtt{3f2ace2}\). The [entry](../ENTRY.md) was reread in full. This note uses the split [Möbius Euler complex](layer-mobius-euler.md), the actual [root interface](pairing-layer-root-interface.md), and the nondegenerate forms on the actual higher pairing layers. It gives explicit homotopies for the original operators, rather than replacing the layers by the form-radical quotient.

The finite complex can carry every specified root operator and state zero mode, with the full action on its surviving homology. The correction to the componentwise action has two parts: exchange between the first root's Casimir blocks, and a commutator at the last translation edge. Neither is removed by contraction. A further actual state identity is available: every weight-two zero-mode trace reverses sign across each invertible translation edge, on both the regular and the Steinberg block. This gives a finite signed reconstruction of the original holomorphic Casimir. It does not make that Casimir zero.

When the original holomorphic Casimir is used, retain the hypothetical failure \(3\nmid nD\), where \(D=\dim V_n\), and put \(e=v_\pi(3)\). The accepted endpoint is \(\bar\kappa_n=\overline{(D/12)\omega}\in N_2/\pi N_2\), with \(\langle\bar\kappa_n,\bar w\rangle=\sum_{s\ge e}\operatorname{Tr}_{(G_s)_n}o_n(w)\). The operator and single-layer trace calculations below do not replace this endpoint by a different conformal state.

## Explicit filtered contraction

Work first on one actual pairing layer \(G=G_s\), over the residue field \(k\) of characteristic three. Retain
\[
T=L_{-1},\qquad E=L_1,\qquad H=L_0,\qquad
C=ET+TE+H^2,\qquad P=C^2,\qquad Q=1-P.
\tag{1}
\]
The accepted identities give \(C^2(C+1)=0\), \(P=P^2=P^\dagger\), and the orthogonal decomposition \(G=R\oplus S\), where \(R=QG\), \(S=PG\). On \(R\), \(C^2=0\). The two nonzero translation edges are
\[
T:R_{3a+1}\xrightarrow{\cong}R_{3a+2},
\qquad T^{-1}=(2+C)E,
\tag{2}
\]
\[
T^2:S_{3a+2}\xrightarrow{\cong}S_{3a+4},
\qquad (T^2)^{-1}=E^2.
\tag{3}
\]
The second is an isometry. The other block of each indicated edge is zero.

Write \(w_{2a}=3a+1\), \(w_{2a+1}=3a+2\). The exact sequence has terms \(G_{w_i}\) and differential \(d_i=T\) for even \(i\), \(d_i=T^2\) for odd \(i\). Put
\[
q_{w_i}=\begin{cases}Q,&i\text{ even},\\P,&i\text{ odd}.
\end{cases}
\tag{4}
\]
Thus \(q_{w_i}G_{w_i}\) is the outgoing block. For \(a=w_i>1\), write \(a'=w_{i-1}\), and let
\[
D_a=d_{i-1}:G_{a'}\longrightarrow G_a,
\qquad
J_a=\begin{cases}E^2P,&a\equiv1\pmod3,\\(2+C)EQ,&a\equiv2\pmod3.
\end{cases}
\tag{5}
\]
Then
\[
D_aJ_a=1-q_a,\qquad J_aD_a=q_{a'},
\qquad J_aq_a=0.
\tag{6}
\]
At \(a=1\), take the preceding term and \(J_a\) to be zero; \(P G_1=0\).

In a truncation ending at \(a\), put the final term in cohomological degree zero and retain the displayed differentials. This is obtained from the usual shifted complex by harmless changes of signs on terms. Its contracting homotopy on the term of grade \(w_i\) is \(J_{w_i}\), with zero on the first term. The homotopy sends the incoming block back along its inverse and kills the outgoing block.

Let \(\mathsf K_a\) be the direct sum of the truncations ending at \(a\) and \(a'\), both with final degree zero. The following maps specify its surviving boundary without a choice of basis:
\[
i_a:G_a\longrightarrow\mathsf K_a^0,
\qquad x\longmapsto(q_ax,J_ax),
\tag{7}
\]
\[
p_a:\mathsf K_a^0\longrightarrow G_a,
\qquad (x,y)\longmapsto q_ax+D_ay.
\tag{8}
\]
The maps are zero in the other degrees where appropriate. Let \(h_a\) be the direct sum of the two preceding contracting homotopies, and set \(\Pi_a=i_ap_a\). Equations (2)–(6) prove
\[
\boxed{
p_ai_a=1,\qquad d h_a+h_a d=1-\Pi_a,
\qquad h_a^2=h_ai_a=p_ah_a=0.
}
\tag{9}
\]
All these maps preserve the actual pairing filtration before passage to its associated graded. In particular, this is a filtered contraction onto \(G_a[0]\), not a contraction of \(G_a\) to zero.

## Actual lift and its correction

Let \(A\) be an actual homogeneous operator of old degree zero or \(\pm6\), preserving the pairing filtration. The examples are \(o(w)=w_1\) for \(w\in M_2\), and
\[
B_+=L_2^3/3,\qquad B_-=L_{-2}^3/3.
\tag{10}
\]
The quotients in (10) are supplied integral operators before reduction. If \(A:G_a\to G_b\), apply \(A\) componentwise on the two truncations to obtain a degree-zero graded map \(A^{\rm raw}:\mathsf K_a\to\mathsf K_b\). A degree-six shift moves four positions in the translation sequence, so the cohomological degrees match. Negative-grade terms are zero.

The raw map need not commute with the differential. On its nonterminal terms the defect is the actual commutator with \(T\) or \(T^2\). The boundary expression extracted by the contraction is
\[
\alpha^0=p_bA^{\rm raw}i_a
=q_bAq_a+D_bA J_a.
\tag{11}
\]
The second occurrence of \(A\) in (11) acts from the preceding grade \(a'\) to \(b'\). This expression is diagonal with respect to the two old Casimir blocks. Its difference from the actual map \(\alpha=A|_{G_a}\) is exactly
\[
\boxed{
\begin{aligned}
\Delta_A:=\alpha-\alpha^0
={}&q_bA(1-q_a)+(1-q_b)Aq_a\\
&+(1-q_b)(A D_a-D_bA)J_a.
\end{aligned}}
\tag{12}
\]
Thus block exchange and the final-edge commutator are the complete endpoint correction. They are not unspecified higher differentials.

Here is an explicit chain repair. For a homogeneous map \(F:\mathsf K_a\to\mathsf K_b\), put
\[
\delta F=d_bF-(-1)^{|F|}Fd_a,
\qquad
\mathcal H(F)=h_bF+(-1)^{|F|}\Pi_bFh_a.
\tag{13}
\]
Direct substitution in (9) gives
\[
\delta\mathcal H(F)+\mathcal H(\delta F)=F-\Pi_bF\Pi_a.
\tag{14}
\]
Consequently
\[
\boxed{
\widetilde A
=A^{\rm raw}-h_b\delta A^{\rm raw}
 +\Pi_b\delta A^{\rm raw}h_a
 +i_b\Delta_Ap_a
}
\tag{15}
\]
is a chain map inducing the full original \(A:G_a\to G_b\). Its explicit homotopy to the strict boundary lift is
\[
\widetilde A-i_b\alpha p_a=\delta\mathcal H(A^{\rm raw}).
\tag{16}
\]
For \(\alpha:G_a\to G_b\), \(\beta:G_b\to G_c\), the strict lifts compose exactly:
\[
(i_c\beta p_b)(i_b\alpha p_a)=i_c\beta\alpha p_a.
\tag{17}
\]
They send an identity to \(\Pi_a\), which differs from the identity of \(\mathsf K_a\) by the stated null-homotopy. Formula (15), rather than the raw map alone, retains every regular return.

The [divided regular return](divided-regular-return.md) gives an actual test of this correction in its stated hypothetical-failure setting. For \(x\in(G_s)_2\), \(s\ge e\), its vectors \(z=L_{-5}x\) and \(Tz=Q B_-x\) satisfy
\[
z\in R_7,\qquad B_+z=0,\qquad B_+Tz=x,
\qquad [B_+,T]z=x.
\tag{18}
\]
Thus the raw map transported through the regular edge misses a unit return into the Steinberg target. In (12), this return is an off-diagonal endpoint term. No homotopy with zero induced map on homology can remove it.

## Finite endpoint trace

For a finite complex, write \(\operatorname{str}\) for the alternating sum of traces. If \(A\) has old degree zero, the duplicate terms in the two truncations cancel in the raw supertrace:
\[
\operatorname{str}_{\mathsf K_a}(A^{\rm raw})
=\operatorname{Tr}_{G_a}A.
\tag{19}
\]
This raw map is generally not a chain map. Formula (14) gives the precise defect of identifying its trace with the diagonal endpoint transfer:
\[
\boxed{
\begin{aligned}
\operatorname{Tr}_{G_a}A-\operatorname{Tr}_{G_a}\alpha^0
&=\operatorname{str}_{\mathsf K_a}(h_a\delta A^{\rm raw})\\
&=\operatorname{Tr}_{q_{a'}G_{a'}}
  \bigl(J_a(A D_a-D_aA)\bigr).
\end{aligned}}
\tag{20}
\]
Every interior term cancels between the adjacent truncations. Only the last edge remains. Off-diagonal terms in (12) have zero trace individually, but are indispensable in products such as (18).

There is a finite common carrier for any fixed collection of these grades and operator compositions. For a consecutive finite set
\[
I=\{a_0,a_0+6,\ldots,a_m\},\qquad a_0\ge1,\quad a_j\not\equiv0\pmod3,
\]
take \(\bigoplus_{a\in I}\mathsf K_a\). Let \(\beta_\pm\) be the actual \(B_\pm\) on \(\bigoplus_{a\in I}G_a\), with arrows leaving \(I\) set to zero, and lift them by (17). The exact clipped commutator is
\[
\boxed{
[\beta_+,\beta_-]
=Q_I+\left.B_-B_+\right|_{G_{a_0}}
       -\left.B_+B_-\right|_{G_{a_m}},
}
\tag{21}
\]
where \(Q_I\) is the diagonal restriction of the full actual commutator \([B_+,B_-]\); the last two terms act only at the indicated endpoints. For \(a=3j+r\), the accepted root formula is
\[
Q_I|_{G_a}=(n+j+\delta_{r,2})I+rP_2,
\qquad P_2=(H^2+H-L_{-2}L_2)^2.
\tag{22}
\]
Taking the ordinary trace, or the supertrace of its lift, gives
\[
\sum_{a\in I}\operatorname{Tr}_{G_a}[B_+,B_-]
=t(a_m+6)-t(a_0),
\qquad t(a)=\operatorname{Tr}_{G_a}B_-B_+.
\tag{23}
\]
The zero trace of the finite clipped commutator proves (23), including its endpoints. It does not set the right side to zero. In particular, the common carrier for the two length-two returns at \(n\) contains \(n-6,n,n+6\), and the outgoing grade \(n+6\) remains present.

For completeness, insertion of an actual state zero mode gives the local finite relation
\[
\boxed{
t_w(a+6)-t_w(a)
=\operatorname{Tr}_{G_a}\bigl(o_a(w)[B_+,B_-]\bigr)
+\operatorname{Tr}_{G_a}\bigl(B_+[o(w),B_-]\bigr),
}
\tag{24}
\]
where \(t_w(a)=\operatorname{Tr}_{G_a}o_a(w)B_-B_+\). This follows by moving the rectangular map \(B_+\) through the finite trace, retaining the indicated commutator. On the quasiprimary weight-two state used by the residual route,
\[
[o(w),B_-]=2w_{-1}L_{-2}^2,
\tag{25}
\]
because the first Virasoro commutator is \([L_{-2},w_1]=-2w_{-1}\) and its second adjoint is zero. For \(w=\omega\), the source in (25) is zero on the layer since \(L_{-2}^3=0\). The endpoint flux in (24) still remains.

At the critical grade, summation over the finitely many relevant layers turns the first term of (24) into
\[
(n+\lfloor n/3\rfloor+\delta_{n\bmod3,2})
\langle\bar\kappa_n,\bar w\rangle
+(n\bmod3)\sum_s\operatorname{Tr}_{(G_s)_n}(P_2o_n(w)).
\tag{26}
\]
This uses the original holomorphic Casimir. It retains both the state-mode source and the outgoing endpoint.

## Weight-two trace reversal

The following statement concerns the actual nondegenerate layer forms. It applies to every \(w\in M_2\); quasiprimaryity is not needed for the trace conclusion. Put \(v=Ew\in M_1\). Invariance and \(T\mathbf1=0\) give \(E^2w=0\), and the actual mode identities are
\[
\begin{gathered}
[T,w_1]=-w_0,\qquad [T,w_0]=0,\\
[E,w_0]=2w_1+v_0,\qquad [E,w_1]=w_2+v_1,\\
w_1^\dagger=w_1+v_0,\qquad w_0^\dagger=w_2+v_1,
\qquad v_0^\dagger=-v_0.
\end{gathered}
\tag{27}
\]
Compression to \(R\) or \(S\) retains these covariance identities, since \(P\) commutes with \(E,T,H\). The compressed \(w_j\) need not define a closed state-mode algebra. Every trace below includes the indicated compression.

First consider \(S_h\), \(h\equiv2\pmod3\). The established string relations give \(E S_h=0\) and \(E^2T=E\) on \(S_{h+1}\). Using \([w_1,T^2]=2Tw_0\), one obtains the operator identity
\[
\boxed{
E^2(P_{h+2}w_1P_{h+2})T^2
=2P_h(w_1+v_0)P_h
=-(P_hw_1P_h)^\dagger.
}
\tag{28}
\]
Thus
\[
\operatorname{Tr}_{S_{h+2}}w_1
=-\operatorname{Tr}_{S_h}w_1.
\tag{29}
\]
This is stronger than a dimension identity: it retains the same weight-two input and its adjoint.

The regular edge has the same trace reversal, despite its nilpotent Casimir. Here is a derivation retaining that term. On \(R_h\) with \(h\equiv1\), \(E^2=0\): its image would lie in a residue-two regular space on which \(E\) is injective, and \(E^3=0\). At \(j=h-1\equiv0\), one has
\[
C_j=-ET=-TE,\qquad C_jE=EC_j=0,
\qquad EC_h=0.
\tag{30}
\]
For example \(C_jE=-TE^2\) on \(R_{j+1}\), and \(EC_j=-E^2T\) on \(R_j\), so both vanish by the just-proved assertion. Let
\[
a_h=\operatorname{Tr}_{R_h}w_1,
\qquad c_h=\operatorname{Tr}_{R_h}(Cw_1),
\qquad b_h=\operatorname{Tr}_{R_h}(w_0E).
\]
At grade \(j\), multiply the first positive commutator in (27) by \(C_j\) and take the trace. Equations (30) and rectangular cyclicity kill both terms on its left. The trace of \(C_jv_0\) is zero because \(C_j\) is self-adjoint and \(v_0\) is skew-adjoint. Therefore
\[
\boxed{c_j=0\qquad(j\equiv0\pmod3).}
\tag{31}
\]
This vanishing is proved for the particular nilpotent insertion and weight-two input; nilpotence alone would not justify it.

The inverse \(J=(2+C)E\) of the regular edge gives
\[
a_{h+1}=a_h+\operatorname{Tr}_{R_h}((2+C)Ew_0).
\tag{32}
\]
The commutator in (27), \(EC_h=0\), and the skew-adjoint current term give
\[
\operatorname{Tr}_{R_h}((2+C)Ew_0)=2b_h+a_h+2c_h.
\tag{33}
\]
Finally \(C_h=-TE\), rectangular cyclicity, \([E,w_1]=w_2+v_1\), and \(w_0^\dagger=w_2+v_1\) give
\[
c_h=c_{h-1}-b_h.
\tag{34}
\]
Substituting (31), (33), and (34) into (32) proves
\[
\boxed{
\operatorname{Tr}_{R_{3a+2}}w_1
=-\operatorname{Tr}_{R_{3a+1}}w_1.
}
\tag{35}
\]
Both blocks of the original Euler carrier have therefore been retained. On the Steinberg block (28) also controls traces of ordered products of diagonal compressed zero modes by a sign and reversal of their order. Equation (35) asserts the single-zero-mode trace relation on the regular block; no corresponding multiplicative compatibility is inferred.

## Original Casimir and precise compatibility

Let \(\tau_{s,h}(w)=\operatorname{Tr}_{(G_s)_h}o_h(w)\). The two reversal identities and \(S_1=0\) give the finite same-state formula
\[
\boxed{
\operatorname{Tr}_{(S_{G_s})_{3a+2}}o(w)
=\sum_{j=0}^{a}
\bigl(\tau_{s,3j+1}(w)+\tau_{s,3j+2}(w)\bigr).
}
\tag{36}
\]
All traces are in \(k\). The proof pairs each regular edge and each completed Steinberg edge; only the final Steinberg boundary remains. This is not an alternating Euler characteristic or an assertion of acyclicity.

Define actual trace functionals on the deflated boundary spaces by
\[
\mathfrak a_{s,q}(w)
=\operatorname{Tr}_{(S_{G_s})_{3q-1}}o(w),\qquad
\mathfrak b_{s,a}(w)
=\operatorname{Tr}_{(R_{G_s})_{3a+1}}o(w),
\qquad \mathfrak a_{s,0}=0.
\tag{37}
\]
Perfect duality identifies these functionals with vectors in \(N_2/\pi N_2\). This definition uses actual zero-mode traces and requires no new state-lattice or conformal-vector identification. At the critical grade, the accepted OPE contraction is precisely the functional \(c_s(w)=\tau_{s,n}(w)\). Equations (29) and (35) now give
\[
\boxed{
\begin{aligned}
n=3a+1:\quad \bar\kappa_n
&=\sum_{s\ge e}(\mathfrak b_{s,a}-\mathfrak a_{s,a}),\\
n=3a+2:\quad \bar\kappa_n
&=\sum_{s\ge e}(\mathfrak a_{s,a+1}-\mathfrak b_{s,a}).
\end{aligned}}
\tag{38}
\]
The signs concern the trace of the same weight-two state transported across an actual translation edge. The integer rank reconstruction still has the two positive contributions recorded in the Möbius note. For \(w=\omega\), \(\mathfrak a_{s,q}(\omega)=-\dim(S_{G_s})_{3q-1}\) and \(\mathfrak b_{s,a}(\omega)=\dim(R_{G_s})_{3a+1}\) in \(k\). Hence (38) evaluates to \(nD\), exactly as the original holomorphic Casimir requires.

There are now explicit sufficient conditions for a proposed transfer, instead of an inferred equivariance. The first three terms of (15), which repair the componentwise map to a chain map, induce the actual full map precisely when \(\Delta_A=0\) in (12). Block preservation together with vanishing of the displayed final-edge commutator on the transported block is sufficient. For preservation only of its zero-mode trace, the weaker exact condition is vanishing of the endpoint trace in (20). For weight-two inputs, (29) and (35) identify that endpoint correction with the preceding boundary trace in characteristic three. It need not vanish.

The construction gives a finite carrier for bounded path length, with an explicit boundary. A full algebra action on a fixed finite common carrier additionally requires control of every omitted return in (21), and compatibility with products of the repaired root and state maps. The strict lifts supply such products for each finite retained path, but do not prove that an outgoing physical path is zero. The actual unit return (18) shows why the off-diagonal repair cannot be replaced by a null-homotopy. The state-mode source in (24) gives the corresponding obstruction to treating a state-inserted trace as cyclic across a root shift.

The obtained relations are (12), (15), (20), and the finite same-state Casimir formulas (28), (31), (35)–(38). They retain both Casimir blocks, the old critical grade, and the original holomorphic endpoint sum. A universal cancellation of that sum, or of the outgoing root flux, is still missing. No unchanged result was reaudited and no VOA-family divisibility scan was performed; the new identities have the explicit derivations above.
