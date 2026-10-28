# Evaluation of the physical coherence and the holomorphic row

The physical coherence has a sharp universal obstruction and a new literal holomorphic transgression. In the universal Virasoro mode category, \(\varphi_0[L_1\mid T]\mathbf1\) is detected integrally with value one, so pure Virasoro, unit and associativity chains cannot fill it. For a target, the full holomorphic state witness instead transports its original \(\alpha\)-multiple to an explicit cycle of zero-mode products, with every \(L_1\)-descendant term retained.

The corresponding finite higher chain at the critical grades has an exact weighted observation \(\alpha\operatorname{Tr}([C,L_1]T)\). For the actual corrected Ward-column operator \(C=F+4E\), this particular observation is even. This is a new partial cancellation obtained with the original normalization. It does not prove vanishing of the full characteristic row defect \(e_2(R_0)-\operatorname{Tr}(CR_0)\), or of the split vacuum class.

These are author derivations awaiting independent review. The unit entry was reread in full. The accepted physical sphere construction is used as input. The original \(\alpha\), mixed coevaluations, physical pairing and selected contact are retained.

## The original coherence and its complete endpoint curvature

Write \(T=L_{-1}\), and use the Euler-relative source of [physical-grading-sphere-source.md](physical-grading-sphere-source.md). For an equal-grade tensor \(c=\varphi\otimes v\), it contains
\[
J(c)=[\omega;1;\varphi;v],\qquad db_c=J(c).
\]
The vacuum quantities are
\[
e=\varphi_0\otimes\mathbf1,\qquad
q_\omega=J(e),\qquad
b=b_e,\qquad
B_\omega=z_2^2\omega\otimes\omega\otimes\varphi_0\otimes\mathbf1,
\]
with \(dB_\omega=2q_\omega\). Thus \(r_\omega=2b-B_\omega\) is the retained degree-two coherence.

There is a complete version before the endpoint is replaced by the vacuum. Put
\[
B(c)=z_2^2\omega\otimes\omega\otimes\varphi\otimes v.
\]
The collision and all four endpoint residues give
\[
\boxed{d_2B(c)=2J(c)+\mathcal E(c),}
\tag{1}
\]
where
\[
\begin{aligned}
\mathcal E(c)={}&
[\omega;2;\varphi\circ T;v]
-[\omega;2;\varphi;Tv]\\
&-[\omega;0;\varphi\circ L_1;v]
+[\omega;0;\varphi;L_1v].
\end{aligned}
\tag{2}
\]
The collision is \(-Q(T\omega,2;-)\), and the Hasse relation turns it into \(2J(c)\). Formula (2) lists both endpoints of both currents; none has been replaced by a scalar dimension.

Consequently
\[
d_{\mathrm E}(2b_c-B(c))=-\mathcal E(c).
\tag{3}
\]
At the vacuum every term in (2) vanishes, recovering \(r_\omega\). At a nonzero physical grade it is a specified curvature, not a cycle obtained by forgetting the endpoints.

For \(A\in\operatorname{End}_R(S_m)\), keep the actual decorated coevaluation
\[
c_A=\sum_i\varphi_i\otimes Au_i.
\]
Let \(e_1[u;j;\varphi;v]=\varphi(u_jv)\) be the original raw endpoint observation. Direct evaluation of the four terms gives
\[
\boxed{
e_1\mathcal E(c_A)
=2\operatorname{Tr}_{S_m}\bigl((TL_1-L_1T)A\bigr)
=-4m\operatorname{Tr}(A).
}
\tag{4}
\]
Thus
\[
e_1d_2B(c_A)=-2m\operatorname{Tr}(A).
\]
The prescribed quarter of the curvature (4) is integral. This calculation does not cancel the separate half-class \(nD/4\bmod R\) carried by the critical grading-cell transfer.

The same formulas apply block by block to the actual finite operator on \(\bigoplus_{m\le n}S_m\). If \(G|_{S_m}=mI\), the total curvature observation is \(-4\operatorname{Tr}(GA)\). All descendant and lower-grade blocks remain in this expression.

## An evaluated universal obstruction

The companion [Virasoro physical coherence calculation](virasoro-physical-coherence.md) constructs two actual integral PBW module extensions with physical \(L_0\), and a normalized bar two-cocycle \(\Psi\) satisfying
\[
z_\omega=\varphi_0[L_1\mid T]\mathbf1,
\qquad
\boxed{\Psi(z_\omega)=1.}
\tag{5}
\]
The cocycle uses the literal dual endpoint and satisfies the full four-term bar associativity identity. Every state mode acts on the PBW lattices, so it respects full state, unit and Hasse relations. It gives a split free \(R\)-summand in the universal physical bar \(H_2\).

One of its actual evaluated three-arrow identities is
\[
\begin{aligned}
d\bigl(\varphi_0[L_1\mid L_1\mid L_{-2}]\mathbf1\bigr)
={}&\varphi_0[L_1\mid L_1]\omega
-3z_\omega\\
&+\varphi_0[L_1^2\mid L_{-2}]\mathbf1 .
\end{aligned}
\tag{6}
\]
The three terms on the right have \(\Psi\)-values \(3,1,0\), respectively. The endpoint \(\omega\) therefore prevents the apparent unit-coefficient annihilation at two. Dropping it would change the evaluated chain.

This is a universal Virasoro obstruction. The extra state relations of a full holomorphic target may change the class, and the PBW detector is not asserted to extend through them. The following construction uses precisely such an additional full-state relation.

## A full holomorphic row gives a finite translation identity

Retain the original literal witness
\[
\alpha\omega=\sum_i u_i\circ v_i,\qquad
0\ne\alpha\in R,
\tag{7}
\]
with homogeneous \(u_i,v_i\) of weights \(h_i,k_i\). Use the same fields and clearing as [holomorphic-trace-source.md](holomorphic-trace-source.md); no new clearing is substituted. Put
\[
U_{i,s}=(u_i)_{h_i-1-s},\qquad
V_{i,s}=(v_i)_{k_i-1-s}.
\]
The complete ordinary-circle identity gives
\[
\alpha L_0
=\sum_i\sum_{s\ge1}s
\bigl(U_{i,s}V_{i,-s}-V_{i,s}U_{i,-s}\bigr).
\tag{8}
\]
It is a literal operator identity on every finite grade. Its use of the full state row, rather than merely matching a finite set of vacuum-mode observations, remains essential.

Commute (8) with \(T\). Since
\[
[U_{i,s},T]=(h_i-1-s)U_{i,s+1},
\]
the result is
\[
\boxed{
\begin{aligned}
\alpha T
=\sum_{i,s\ge1}s\bigl[
&(h_i-1-s)U_{i,s+1}V_{i,-s}\\
+&(k_i-1+s)U_{i,s}V_{i,1-s}\\
-&(k_i-1-s)V_{i,s+1}U_{i,-s}\\
-&(h_i-1+s)V_{i,s}U_{i,1-s}
\bigr].
\end{aligned}
}
\tag{9}
\]
On source grade \(m\), all terms with \(s>m+1\) vanish. Every path has final grade \(m+1\), and the intermediate grades lie between zero and \(m+1\). The witness fields can have higher weights and remain in (9). No intermediate grade is projected away.

On source grade zero, the actual negative-grade arrows vanish, leaving
\[
\boxed{
\alpha T|_0
=\sum_i\bigl(k_iU_{i,1}V_{i,0}
-h_iV_{i,1}U_{i,0}\bigr)|_0.
}
\tag{10}
\]
Thus the degree-one vacuum obstruction is coupled to actual top zero-mode products, rather than inferred to vanish from generic holomorphicity.

## An explicit bar-three transgression to the top relation

All bars in this section belong to the full physically graded mode category of the target. The complete differential is
\[
\begin{aligned}
d\,\varphi[a\mid b\mid c]v
={}&\varphi[a\mid b](cv)-\varphi[a\mid bc]v\\
&+\varphi[ab\mid c]v-(\varphi\circ a)[b\mid c]v.
\end{aligned}
\tag{11}
\]
Define the actual finite three-chain
\[
\mathcal W_0=
\sum_i\varphi_0
\left(
k_i[L_1\mid U_{i,1}\mid V_{i,0}]
-h_i[L_1\mid V_{i,1}\mid U_{i,0}]
\right)\mathbf1.
\tag{12}
\]
The right endpoint terms vanish because a positive-weight zero mode kills the vacuum. Rows with a vacuum field have the corresponding zero coefficient or zero raising mode, so the displayed formula includes them correctly. The left endpoint terms vanish because \(L_1S_1=0\).

Set
\[
\widehat U_{i,0}=o(L_1u_i),\qquad
\widehat V_{i,0}=o(L_1v_i).
\]
The complete Virasoro mode commutator on source grade zero is
\[
L_1U_{i,1}=h_iU_{i,0}+\widehat U_{i,0},
\qquad
L_1V_{i,1}=k_iV_{i,0}+\widehat V_{i,0}.
\tag{13}
\]
The term with a rightmost \(L_1\) is zero because its target grade is negative. No quasiprimary projection is made.

Combining (10)–(13) gives the literal higher-chain identity
\[
\boxed{d\mathcal W_0=\mathcal Z_{\mathrm{top}}-\alpha z_\omega,}
\tag{14}
\]
where
\[
\begin{aligned}
\mathcal Z_{\mathrm{top}}
=\sum_i\varphi_0\bigl\{
&h_ik_i([U_{i,0}\mid V_{i,0}]
-[V_{i,0}\mid U_{i,0}])\\
&+k_i[\widehat U_{i,0}\mid V_{i,0}]
-h_i[\widehat V_{i,0}\mid U_{i,0}]
\bigr\}\mathbf1.
\end{aligned}
\tag{15}
\]
In particular \(\mathcal Z_{\mathrm{top}}\) is an actual two-cycle. This is a new transgression from the physical coherence to finitely many full-state zero-mode relations. Every \(L_1\)-descendant term in (15) is required.

The zero-mode top action factors through the ordinary Zhu algebra, as in [Zhu's original construction, §§2.1–2.2](https://www.ams.org/jams/1996-9-01/S0894-0347-96-00182-8/S0894-0347-96-00182-8.pdf). Over \(K\), holomorphic rationality makes that algebra \(K\), and every positive-weight state acts trivially on its vacuum top. Integrally, these same classes can have nonzero torsion. Thus (15) is supported on actual integral top-action torsion, not on new freely chosen scalar parameters. There is no assertion that this torsion vanishes or that \(\alpha\) can be canceled.

The generic zero-mode vanishing can give a further finite clearing for the finitely many fields in (15), using their literal Zhu witnesses. Doing so only gives another cleared boundary for (14). It does not change the original selected class and is not used as a saturation argument.

## The critical lift retains every endpoint

Write (9), on a specified source grade \(m\), as
\[
\alpha T=\sum_\lambda c_\lambda A_\lambda B_\lambda,
\qquad c_\lambda\in R.
\tag{16}
\]
Here the four families of \(A_\lambda,B_\lambda,c_\lambda\) are exactly those displayed in (9), including their integer weights and signs. Using the original dual frame of \(S_m\), form
\[
\mathcal W_m=
\sum_{i,\lambda}c_\lambda\,
\varphi_i[L_1\mid A_\lambda\mid B_\lambda]u_i.
\tag{17}
\]
Its full boundary is
\[
\boxed{
\begin{aligned}
d\mathcal W_m
={}&
\sum_{i,\lambda}c_\lambda\,
\varphi_i[L_1\mid A_\lambda](B_\lambda u_i)\\
&-\alpha\sum_i\varphi_i[L_1\mid T]u_i\\
&+\sum_{i,\lambda}c_\lambda\,
\varphi_i[L_1A_\lambda\mid B_\lambda]u_i\\
&-\sum_{i,\lambda}c_\lambda\,
(\varphi_i\circ L_1)[A_\lambda\mid B_\lambda]u_i.
\end{aligned}
}
\tag{18}
\]
This is the actual higher chain before any vacuum or critical observation. The first and last lines cannot be discarded at positive grade. For \(m\le n\), all paths occur in the finite collection of actual seed grades through \(n+1\).

For an actual finite block operator \(C\), extended by zero outside its stated grades, define the raw two-arrow observation
\[
F_C(\varphi[a\mid b]v)=\varphi(Cabv).
\tag{19}
\]
It is an observation on the retained arrow representatives. It is not declared to descend through normalized scalar identity bars. Applying it to the complete four-term differential gives the exact Ward formula
\[
F_Cd(\varphi[a\mid b\mid c]v)
=\varphi([C,a]bcv).
\tag{20}
\]
Consequently (16) and (18) yield
\[
\boxed{
F_C(d\mathcal W_m)
=\alpha\operatorname{Tr}_{S_m}([C,L_1]T).
}
\tag{21}
\]
The operator \(C\) in the second term of the commutator acts on the actual intermediate grade \(m+1\). This retains the opposite endpoint rather than replacing \(C\) by a scalar on every path.

## This specific corrected Ward contact is even

Now take the actual operator from [graded-characteristic-correction.md](graded-characteristic-correction.md#an-actual-ward-column-lifts-the-selected-characteristic-source):
\[
C=F+4E,\qquad
F=f\,\mathrm{pr}_{S_n},\qquad
E\in\operatorname{End}_R\!\left(\bigoplus_{m=0}^nS_m\right),
\tag{22}
\]
with its complete descendant and lower-grade blocks. Extend both by zero above grade \(n\). No perfect physical Gram matrix is inserted.

Put
\[
a_m=\operatorname{Tr}_{S_m}(L_1T),\qquad d_m=\operatorname{rank}S_m.
\]
Rectangular trace cyclicity and \([L_1,T]=2L_0\) give
\[
a_m-a_{m-1}=2m\,d_m,\qquad a_0=0,
\]
and hence the actual integral identity
\[
\boxed{a_m=2\sum_{r=1}^m r\,d_r\in2R.}
\tag{23}
\]
This recurrence includes the full return through grade \(m+1\); no intermediate state is omitted.

The \(F\) part of (21) is
\[
\operatorname{Tr}_{S_m}([F,L_1]T)
=f\bigl(\delta_{m,n}-\delta_{m+1,n}\bigr)a_m.
\tag{24}
\]
Every remaining contribution has the displayed factor four from (22). Therefore
\[
\boxed{F_C(d\mathcal W_m)\in2R}
\tag{25}
\]
for the actual corrected column and the fixed original \(\alpha\).

This is a completed evaluated cancellation modulo two for the particular higher coherence (18). It uses the actual mode-return recurrence, not division by \(\alpha\), a perfect reduction, or a scalar replacement for \(C\). It does not assert that the half of (21) is zero, and it does not remove the split vacuum half-class.

## Relation to the characteristic row defect

For an actual packed Ward row \(R_0\), the characteristic operation still changes by
\[
e_2(C+R_0)-e_2(C)
=e_2(R_0)-\operatorname{Tr}(CR_0),
\qquad \operatorname{Tr}R_0=0.
\tag{26}
\]
Equation (25) controls the specific holomorphic coherence observation derived in (21). It has not been identified with every term of (26). In particular, the exterior part \(e_2(R_0)\) remains a second-order contact, while (21) comes from the full weighted two-arrow Ward observation.

The actual [exterior lift of the circle row](dyadic-exterior-correction.md) retains its additional state contact
\[
\kappa(u,v)=((T+\operatorname{wt}u)u)\otimes v
+v\otimes((T+\operatorname{wt}u)u).
\]
Its even-shift lower-grade return is part of any comparison between (14)–(25) and (26). No diagonal or exterior functor is applied to a truncated critical operator identity in place of that full state relation.

The split vacuum class \(-2n\binom D2[e^{\otimes4}]\) remains as established in the physical source. The new results are the complete endpoint curvature (1)–(4), the universal evaluated obstruction (5)–(6), the literal holomorphic bar-three transgression (14), and the even corrected-column observation (25). A further actual relation must identify the remaining top-action/exterior contact with the full characteristic row defect while preserving its original selected value.
