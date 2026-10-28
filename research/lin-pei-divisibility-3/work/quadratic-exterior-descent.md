# Descent of the full quadratic exterior row correction

Research date: 2026-10-28. The ninth-batch exterior correction extends to actual zero-shift current generators by a specified rank-one exterior operator. With that term and every mixed polarization retained, its evaluated parity is independent of a current presentation and unchanged by full Hasse relations and actual two-current boundaries. This is a quadratic row counterterm with an exact coherence law. On the original critical creator sum, the complete counterterm is exactly \((f+D)I\) on the vacuum-critical exterior block and \(-I\) on \(\Lambda^2S_n\).

Uncorrected scalar invariance on the full mixed Ward source is disproved by two original creation chains. Their characteristic defect is odd; the exterior counterterm records precisely that change. Scalar parity coherence does not identify the exterior source with a physical chiral boundary: the inherited antisymmetric pairing has its original factor two. The companion collision calculation supplies actual current transfers, the remaining off-grade-pair contacts, and an integral primitive of the doubled physical correction.

The unit [ENTRY.md](../ENTRY.md) was reread in full for the tenth batch. The ninth [full paired correction](exterior-paired-return.md) and [exterior parity result](exterior-return-parity.md) are adopted as inputs. The present formulas use the full sphere residue source, its original dual endpoints, and all collision terms. No perfect pairing, simple residual fiber, nonunit cancellation, or universal divisibility is inferred.

## Actual current generators and their endpoint rows

Let \(R\) be the dyadic DVR, \(S\) the conformal seed, and \(C_\bullet\) the full sphere residue complex. An actual degree-zero current generator is
\[
q=[a;m;\varphi;v],
\qquad v\in S_r,\qquad
A=a_m:S_r\longrightarrow S_s,\qquad
\varphi\in S_s^\vee.
\tag{1}
\]
The literal endpoint map
\[
B:S_s\longrightarrow S_r,\qquad B(w)=\varphi(w)v
\tag{2}
\]
is integral. It uses the original primal-dual evaluation, not a replacement primal Gram inverse. Under the canonical identification
\(S_t^\vee\otimes S_t\simeq\operatorname{End}_R(S_t)\), the full differential is
\[
d_1q=AB\big|_{S_s}-BA\big|_{S_r}.
\tag{3}
\]
If \(s=r\), this means the actual single-block commutator \([A,B]\).

Choose a finite grade range containing every endpoint and intermediate mode path in the prescribed finite source. Put \(\mathscr H=\bigoplus_{t\le N}S_t\). Extend the original corrected critical operator by zero on any extra grades:
\[
C=F+4E,\qquad
F=f\,\pi_n,\qquad f=n(2n+1),\qquad
E\in\operatorname{End}_R(\mathscr H).
\tag{4}
\]
The construction is stable on enlarging the finite range. No mode path is discarded merely because its intermediate grade is above \(n\).

Every row \(R(q)=d_1q\) has trace zero. Its characteristic defect is
\[
\delta_C(R)=e_2(R)-\operatorname{Tr}(CR).
\tag{5}
\]
This is the actual defect of the second characteristic coefficient on a trace-zero Ward relation. It is not an arbitrary chosen scalar.

## The zero-shift correction is an actual exterior cap

Suppose \(s=r\) in (1). Write
\[
t_0=\varphi(v),\qquad t_1=\varphi(Av),\qquad
t_2=\varphi(A^2v).
\]
Since \(B=v\otimes\varphi\), direct multiplication gives
\[
e_2([A,B])=t_0t_2-t_1^2.
\tag{6}
\]
There is a canonical original-source realization:
\[
w=v\wedge Av,\qquad
\psi=\varphi\wedge(\varphi\circ A),\qquad
\psi(w)=t_0t_2-t_1^2.
\tag{7}
\]
Define the integral rank-one operator
\[
\boxed{G_0(q)=-w\otimes\psi
\quad\text{on }\Lambda^2S_r.}
\tag{8}
\]
Every state and dual in (7) is obtained from the retained current and its actual endpoint. No matrix units or arbitrary scalar correction are substituted.

The scalar \(F\) is central on this physical grade, so
\[
\boxed{
\delta_C(\lambda R(q))
+\operatorname{Tr}(\lambda^2G_0(q))
=-4\lambda\operatorname{Tr}(E R(q))\in2R.}
\tag{9}
\]
This supplies the zero-shift term missing from a treatment by two different grade blocks. It does not split one physical grade into two copies.

The literal exterior dual in (7) is retained. When it is represented in the physical antisymmetric two-copy state space, the inherited pairing is twice the determinant pairing. Equation (9) is an ordinary trace identity on the specified exterior module, not permission to erase that factor in a chiral cap.

## Nonzero shifts retain both physical orientations

If \(s\ne r\), orient the pair from its lower grade \(q_i\) to its upper grade \(p_i\). Write
\[
U_i:S_{q_i}\to S_{p_i},\qquad
V_i:S_{p_i}\to S_{q_i},
\qquad
\mathcal R_i=\operatorname{diag}(U_iV_i,-V_iU_i).
\]
For an upward current, \(U_i=A,V_i=B\) and \(R(q_i)=\mathcal R_i\); for a downward current, \(U_i=B,V_i=A\) and \(R(q_i)=-\mathcal R_i\). Thus every original nonzero-shift generator has a canonical physical orientation and its sign.

Let \(X_i=U_iV_i\), \(t_i=\operatorname{Tr}X_i\), and let \(T_i=C(U_i,V_i)\) be the actual exterior cross operator on the mixed grade block. It has
\[
\operatorname{Tr}T_i=-t_i,\qquad
\operatorname{Tr}T_i^2=t_i^2.
\tag{10}
\]
Write \(f_t=f\) if \(t=n\), and \(f_t=0\) otherwise. Allowing intermediate grades above \(n\), the exact paired identity is
\[
\boxed{
\begin{aligned}
\delta_C(\mu_i\mathcal R_i)
+\operatorname{Tr}\!\left(\mu_i^2T_i^2-\mu_i d\Gamma(F)T_i\right)
={}&2\mu_i^2e_2(X_i)\\
&+2\mu_i f_{q_i}t_i
-4\mu_i\operatorname{Tr}(E\mathcal R_i).
\end{aligned}}
\tag{11}
\]
The extra \(2\mu_i f_{q_i}t_i\) is required when the critical grade is the lower endpoint. It is absent in the original window where every endpoint lies at or below \(n\). Formula (11) follows because \(d\Gamma(F)\) acts on the mixed block by \(f_{p_i}+f_{q_i}\), whereas \(\operatorname{Tr}(F\mathcal R_i)=(f_{p_i}-f_{q_i})t_i\).

## The complete correction and its exact parity

Take a finite presentation \(q=\sum_i\lambda_iq_i\) by actual current generators, with
\[
R_i=d_1q_i,\qquad R=\sum_i\lambda_iR_i=d_1q.
\]
For nonzero shifts put \(\mu_i=\lambda_i\sigma_i\), where \(R_i=\sigma_i\mathcal R_i\), and set \(T=\sum_{s_i\ne r_i}\mu_iT_i\). Let \(\mathfrak X(A,B)\) denote the actual exterior cross operator. The full correction is
\[
\boxed{
\begin{aligned}
\mathcal G_C(q)={}&T^2-d\Gamma(F)T
+\sum_{s_i=r_i}\lambda_i^2G_0(q_i)\\
&-\sum_{i<j}\lambda_i\lambda_j\mathfrak X(R_i,R_j).
\end{aligned}}
\tag{12}
\]
All these operators act on finite original exterior or mixed grade sources. The last sum includes shared grades, repeated labels, upward and downward orientations, and cross terms involving zero-shift generators.

Since every \(R_i\) has trace zero,
\(\operatorname{Tr}\mathfrak X(R_i,R_j)=-\operatorname{Tr}(R_iR_j)\).
Using (9), (11), and full characteristic polarization gives
\[
\boxed{
\delta_C(R)+\operatorname{Tr}\mathcal G_C(q)
=2\mathcal H_C(q),}
\tag{13}
\]
with the explicit integral return
\[
\begin{aligned}
\mathcal H_C(q)={}&
\sum_{\mathrm{nonzero}\ i}\mu_i^2e_2(X_i)
+\sum_{\mathrm{nonzero}\ i<j}
\mu_i\mu_j\operatorname{Tr}(T_iT_j)\\
&+\sum_{\mathrm{nonzero}\ i}\mu_i f_{q_i}t_i
-2\operatorname{Tr}(ER).
\end{aligned}
\tag{14}
\]
No assertion about the parity of a half is inferred from its double: the right side of (14) is the specified integral expression proving the factor two in (13).

The scalar parity
\[
\boxed{\gamma_C(q)=\operatorname{Tr}\mathcal G_C(q)\bmod2R
=-\delta_C(d_1q)\bmod2R}
\tag{15}
\]
therefore depends only on the actual endpoint row, even though the operator presentation in (12) can change.

## Descent through actual current and collision relations

Every full Hasse relation in the current source is respected by the mode action in (3). The full two-current differential has
\[
d_1d_2=0
\tag{16}
\]
by the actual coefficient Borcherds identity, including the diagonal-pole collision and all four endpoint residues. This is the [precise integral sphere complex](holomorphic-cycle-period.md#the-precise-integral-sphere-complex), not an ordinary current CE replacement.

For an actual finite two-current chain \(B\), equation (13) consequently yields
\[
\boxed{
\operatorname{Tr}\mathcal G_C(d_2B)
=2\mathcal H_C(d_2B)\in2R.}
\tag{17}
\]
More generally, replacing a current presentation by an equivalent Hasse presentation, or replacing \(q\) by \(q+d_2B\), leaves (15) unchanged. Every intermediate grade in the full residue expansion is retained in the chosen finite range. This proves evaluated parity coherence on actual chiral relations.

The counterterm has the exact quadratic polarization
\[
\gamma_C(q+q')-\gamma_C(q)-\gamma_C(q')
=\operatorname{Tr}\bigl(d_1q\,d_1q'\bigr)\pmod{2R},
\tag{18}
\]
and the sequential Ward-transport law
\[
\boxed{
\gamma_C(q+q')
=\gamma_C(q)+\gamma_{C+d_1q}(q')\pmod{2R}.}
\tag{19}
\]
Thus the mixed exterior term is required even at the scalar level. Additivity cannot be substituted for this quadratic rule.

In (19), the transported base \(C+d_1q\) need not have the initial form \(F+4E\). Its counterterm is realized by the specified extra exterior cap
\[
\mathcal G_{C+d_1q}(q')
:=\mathcal G_C(q')-\mathfrak X(d_1q,d_1q').
\]
Both inputs are actual original endpoint rows. Its added trace is \(\operatorname{Tr}(d_1q\,d_1q')\), so this is a source realization of the transported scalar law, not an assumption that \(d_1q\) is divisible by four.

These statements do not say that \(e_2(C)\) is constant on the Ward quotient. Its change is exactly \(-\gamma_C(q)\), which need not vanish. They also do not identify \(\mathcal G_C(q)\) itself with a physical chiral boundary. Equation (17) is evaluated parity descent; physical exterior source descent still has the original dual-cap and mode-return contacts.

## The original creator sum gives the selected exterior carrier

Let \(P=S_n\), \(D=\operatorname{rank}P\), and take the original coevaluation and its actual sphere primitive
\[
c_n=\sum_i\varphi_i\otimes u_i,\qquad
h_n=\sum_i[u_i;-1;\varphi_i;\mathbf1],\qquad
d_1h_n=c_n-Dc_0.
\tag{20}
\]
The choice of dual bases only presents the canonical tensor. For the \(i\)-th creation chain, the upper map is \(1\mapsto u_i\), the lower endpoint is \(\varphi_i\), and
\[
R_i=E_{ii}|_P\oplus(-1)|_{S_0}.
\tag{21}
\]
Every map is the original creation mode or original literal dual evaluation. In particular the vacuum multiplicity has not been replaced by independent labels before composition.

The exterior return \(T_i\) is \(-E_{ii}\) on \(S_0\wedge P\). Thus \(T=-I\) on this block. The complete cross term in (12) is
\[
\sum_{i<j}\mathfrak X(R_i,R_j)
=
\begin{cases}
-(D-1)I,&S_0\wedge P,\\
I,&\Lambda^2P,\\
0,&\text{every other block}.
\end{cases}
\tag{22}
\]
Here each critical basis vector shares the same vacuum endpoint with all \(D-1\) other labels. This is the repeated-label return that would be lost by separate vacuum copies.

Consequently the full operator is basis independent:
\[
\boxed{
\mathcal G_C(h_n)=
\begin{cases}
(f+D)I,&S_0\wedge P,\\
-I,&\Lambda^2P,\\
0,&\text{every other block}.
\end{cases}}
\tag{23}
\]
Its trace is
\[
\boxed{\operatorname{Tr}\mathcal G_C(h_n)
=D(f+D)-\binom D2.}
\tag{24}
\]
Equation (13) is exact here: \(R=d_1h_n=I_P-DI_{S_0}\), \(e_2(R)=\binom D2-D^2\), and the sum of its characteristic defect and (24) is \(-4\operatorname{Tr}(ER)\).

For even \(D\), the vacuum-critical contribution in (24) is even. Thus the actual original creator source leaves exactly \(\binom D2\bmod2R\) on its equal-grade exterior block. On the residual odd-\(n\), even-\(D\) branch, its already fixed selected class is
\[
\frac n2\binom D2
\equiv\frac{nD}{4}
\equiv q_{\mathrm{cyc}}(nD)=a_n\pmod R.
\tag{25}
\]
This compares the retained value with the existing marked evaluator; it does not replace that evaluator by a freely chosen half-trace. The original antisymmetric dual still carries its factor two.

Even two creator labels already disprove uncorrected mixed scalar invariance. If \(D\ge2\), the row of \(h_1+h_2\) has nonzero diagonal entries \(1,1,-2\), hence
\[
\boxed{
\delta_C(R_1+R_2)
=-3-2f-4\operatorname{Tr}\!\left(E(R_1+R_2)\right)
\notin2R.}
\tag{26}
\]
Its actual counterterm has trace \(2f+3\), so (13) retains the odd correction. This is a source calculation for every such pair of critical states, not a proposed counterexample to the VOA divisibility target.

## A repeated-label relation retains its full second mode path

The child [collision calculation](exterior-collision-relation.md#repeated-label-merging-has-an-explicit-lower-path) constructs an actual transfer of the operator-level presentation defect. Let the full original mode \(A=a_m\) raise grade by \(d>0\), let \(p=r+d\), and take \(v_1,v_2\in S_r\), \(\varphi\in S_p^\vee\). The literal source relation is
\[
[a;m;\varphi;v_1]+[a;m;\varphi;v_2]
=[a;m;\varphi;v_1+v_2].
\]
For the corresponding finite exterior correction \(L=G-2\mathcal H\), with the integral half-source \(\mathcal H\) defined in the child note, the split and merged presentations differ by \([T_2,T_1]\). Put \(\psi=\varphi A\). The actual invariant-current chain in the negative flip module is
\[
\Gamma_{\mathrm{merge}}
=[\Delta a;m;\varphi\wedge\psi;v_1\wedge v_2].
\]
Its full differential is
\[
\boxed{
d_1\Gamma_{\mathrm{merge}}
=c_{[T_2,T_1]}-\mathcal K_{\mathrm{merge}},
\qquad
\mathcal K_{\mathrm{merge}}
=(\varphi\wedge\varphi A^2)\otimes(v_1\wedge v_2).}
\tag{27}
\]
The retained second mode path is
\[
S_{2r-p}\xrightarrow{\,A\,}S_r\xrightarrow{\,A\,}S_p.
\tag{28}
\]
If \(p>2r\), its input grade is negative, so (27) is a genuine integral primitive of the presentation difference. Otherwise \(\mathcal K_{\mathrm{merge}}\) remains an actual mixed tensor. Its scalar evaluation is zero because its dual grade pair \((p,2r-p)\) differs from the state grade pair \((r,r)\). This proves neither its vanishing nor its being an integral sphere boundary.

The finite grade-pair matrix for \(A\) has square zero; using that square in (27) would delete (28). Full Hasse substitution preserves the entire original mode and this path. Thus the remaining term is a specific original-dual current contact absent from ordinary labelled vector-space coevaluation.

## A full collision has an actual transfer and a doubled physical primitive

For the actual diagonal-pole cell
\[
B=\frac{a\otimes b\otimes\varphi\otimes\mathbf1}
{z_2(z_1-z_2)},\qquad
a\in S_h,\quad b\in S_k,\quad h+k=n,
\]
the child [retains all five residue families](exterior-collision-relation.md#the-complete-diagonal-pole-cell). Its three nonzero endpoint rows cancel as original mixed tensors. The remaining vacuum-right cycles are retained even though their endpoint rows vanish. Its full exterior correction is \(G=f(T_0-T_2)\), with integral half-source zero.

Write \(A=a_{-1}:S_k\to S_n\), and let \(e_j,\eta_j\) be original dual bases of \(S_k\). The actual invariant-current transfer gives
\[
\boxed{
c_G=d_1\!\left(
f\sum_j[\Delta b;-1;\varphi\wedge\eta_j;
Ae_j\wedge\mathbf1]\right)-f\mathcal O,}
\tag{29}
\]
where
\[
\begin{aligned}
\mathcal O={}&
\sum_j(\varphi\wedge\eta_j)\otimes
(b_{-1}a_{-1}e_j\wedge\mathbf1)\\
&-\sum_j((\varphi b_{-1})\wedge\eta_j)\otimes
(a_{-1}e_j\wedge\mathbf1).
\end{aligned}
\tag{30}
\]
These two original-dual contacts preserve the upper mode path and its lower dual return. Their scalar evaluations vanish separately. Their source classes have not been killed. Restricting \(b_{-1}\) to its vacuum creation block would remove both and change the current action.

There is also a canonical integral statement in the full tensor-VOA sphere source. For a finite exterior operator \(L\) of trace zero, let \(j(x\wedge y)=x\otimes y-y\otimes x\), use the original exterior dual coevaluation \(e_\alpha,\epsilon^\alpha\), and set
\[
\Pi_L=\sum_\alpha
[j(Le_\alpha);-1;j^\vee(\epsilon^\alpha);
\mathbf1\otimes\mathbf1].
\]
Then the actual creation identity gives
\[
\boxed{
d_1\Pi_L=2c_L^{\mathrm{phys}},\qquad
c_L^{\mathrm{phys}}
=\frac12\sum_\alpha
j^\vee(\epsilon^\alpha)\otimes j(Le_\alpha).}
\tag{31}
\]
For the collision correction \(L=G-2\mathcal H\), this is an actual integral primitive of its double. The factor \(1/2\) is the original physical antisymmetric dual normalization: the inherited pairing is twice the exterior determinant pairing. An ordered extension of wedge duals to tensor duals supplies a different integral lift and changes the physical source by a symmetric functional. Equation (31) cannot be divided by two, and it supplies no undoubled primitive of the selected correction.

## The primal descent and the original mixed source remain distinct

The complementary [primal characteristic descent](mixed-characteristic-ward-relation.md#a-quadratic-law-on-the-finite-primal-carrier) proves a quadratic law modulo two on an actually available refined primal current source, including all its mixed mode-word polarizations and differential evaluation rows. Its value on the original corrected Ward state is \(\binom D2\bmod2R\).

The refinement makes the required primal singular products and positive Virasoro descendants even. It does not turn the endpoint \(v\otimes\varphi\) in (2) into an integral primal mode word. The literal dual conductor can increase as the primal lattice shrinks. Equations (23)–(26) show exactly why the theorem on primal mode words cannot be extended to uncorrected scalar invariance on the original mixed sphere source.

The original full holomorphic circle witness and its clearing coefficient remain part of the source. The accepted exterior characteristic relation retains \(\alpha^2n^2\binom D2\); on the current-free branch \(\alpha\) is necessarily even. Neither the primal descent nor the doubled primitive (31) permits cancellation of \(\alpha^2\), the inherited factor two, or the physical conformal pairing \(12n\). Any further divided holomorphic comparison must retain the explicit counterterm (23), the contacts (27) and (30), and their compatibility under the full collision differential.

## The finite residual source keeps this calculation

The [restricted conformal quotient](restricted-conformal-tail.md#a-cofinite-quotient-preserving-any-chosen-finite-range) supplies, over \(R/2R\), an actual vertex ideal \(I_M\) with no grades below \(4M\), and a full-\(C_2\)-cofinite quotient. Choose \(4M\) larger than every state weight and intermediate physical grade occurring in the finite relation under consideration.

Then every source state, literal dual grade, mode product, and relation in the prescribed finite calculation is unchanged after passing to that quotient. This includes the second mode path (28) and the upper return in (30). The parity calculation is therefore realized in a genuine cofinite residual VOA source, including when \(R/2R\) is nonreduced. No new parity relation is gained just by making this replacement.

The quotient's invariant form need not be perfect, and its inherited primal evaluator is not automatically its own graded trace. In particular this finite realization does not provide a physical-dual cap or a lift of the quadratic comparison modulo four.

The new source conclusion is evaluated quadratic coherence for every original finite current presentation, explicit invariant-current transfers for a full collision and a repeated-label merge, and an unconditional doubled physical primitive. Uncorrected mixed scalar invariance is false. The remaining selected relation is an undoubled physical comparison that accounts for the displayed original-dual contacts and the nonzero exterior counterterm; no universal vanishing of \(a_n\) is asserted.
