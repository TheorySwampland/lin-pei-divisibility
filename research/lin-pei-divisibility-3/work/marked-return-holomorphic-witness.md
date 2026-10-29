# The full holomorphic witness in the marked branch return

Fourteenth-batch author derivation, 2026-10-28; awaiting independent review. The [entry](../ENTRY.md) was reread in full. The complete branch-return identity and its original scalar evaluation are inputs. This note concerns the finite mode and cyclic realization of the undivided holomorphic witness. The direct elliptic-current construction is coordinated with the arithmetic branch.

Work over the original DVR \(R\) above three, with fraction field \(K\), and keep \(e=\omega/12\), \(S\subset L_e=S+I_\omega/12\), and the original physical pairing and coevaluations. Write
\[
b_i=W_i\mathcal B_i\in S,\qquad
\mathfrak r=\sum_{i=\pm}\iota_i(b_i;Te).
\]
The two \(\mathcal B_i\) are the full residues in [normal-divided-current-relation.md, (20)](normal-divided-current-relation.md#the-literal-other-mark-creation-terms), including their coordinate, density and Hasse rows. The accepted complete observation is
\[
2\epsilon(\mathfrak r)=\frac{u}{3}b+(\chi_B-16nv)c_0,
\qquad
b=\epsilon(A\otimes\mathbf1),\quad c_0=\epsilon(\mathbf1\otimes\mathbf1),
\tag{1}
\]
\[
u=40(3n+2),\qquad v=6(252n+31),\qquad
\chi_B=32n(756n+253),\qquad A=L_{-2}^2\mathbf1.
\]
The integral vacuum term in (1) stays in the full trace. Only the specified relative observation followed by \(\operatorname{num}_3\) removes it.

## Differentiating the full witness reaches the actual selected leg

Keep the actual equality of states
\[
\alpha_{\rm hol}\omega=\sum_a u_a\circ_0v_a,
\qquad 0\ne\alpha_{\rm hol}\in R.
\tag{2}
\]
Every homogeneous witness state is primal. No \(\alpha_{\rm hol}^{-1}\), \(u_a/3\), or \(v_a/3\) is introduced. There is instead an actual selected-module derivation
\[
\delta=\frac{T}{12}:S\longrightarrow L_e.
\tag{3}
\]
Indeed, \(Tv=\omega_0v\in I_\omega\) for every primal state \(v\). The translation identity gives
\(\delta(u_rv)=(\delta u)_rv+u_r\delta v\). Write \(h_a=\operatorname{wt}u_a\). Applying this derivation to the **whole state equality** (2) yields
\[
\boxed{
\alpha_{\rm hol}Te
=\sum_a\sum_{j=0}^{h_a}\binom{h_a}{j}
\left((\delta u_a)_{j-2}v_a+(u_a)_{j-2}\delta v_a\right).
}
\tag{4}
\]
This is the desired mixed-domain identity. Each summand has exactly one original \(L_e\) leg. It requires neither \(v_a/3\in L_e\) nor division of the ordinary circle witness in its original right argument. The two placements in (4) must both remain.

The terms of a circle have different state weights. Equation (4) is not a weight-two or zero-mode approximation: all state-weight rows are retained, with their cancellations supplied by (2). An actual coordinate change is applied to this whole equality. It is not replaced by a circle of separately transformed leading quasiprimary terms.

## The complete iterate before any cyclic cancellation

For a homogeneous state \(x\) of weight \(p\), set
\[
X_s=x_{p-1-s}.
\]
Thus \(X_s\) raises ordinary degree by \(s\). For homogeneous \(x,y\) of weights \(p,q\), put \(d=p+q-r-1\). The actual iterate formula gives the energy-minus-\(t\) mode
\[
\boxed{
\begin{aligned}
(x_ry)_{d-1+t}
=\sum_{\ell\ge0}(-1)^\ell\binom r\ell
\bigl(&X_{p-1-r+\ell}Y_{-t-p+1+r-\ell}\\
&-(-1)^rY_{-t-p+1+\ell}X_{p-1-\ell}\bigr).
\end{aligned}
}
\tag{5}
\]
This is the usual integral mode iterate, with generalized binomial coefficients for \(r=-2,-1\). On an actual fixed input grade, both displayed sums are finite by lower truncation. It is important to expand a complete word before restricting its endpoints to protected grades.

Apply (5) separately to the two pairs
\[
(x,y)=(\delta u_a,v_a),\qquad(x,y)=(u_a,\delta v_a),
\qquad r=j-2.
\tag{6}
\]
All intermediate grades, including grades above the original cut, occur in (5)–(6) with their original coefficients. All nonvacuum states of the witness remain. Since one member of each pair belongs to \(L_e\), every term is a genuine one-selected-leg mode word. Treating both members as arbitrary primal fields divided by twelve would lose that domain information.

There is a useful exact resummation, rather than an omission of those rows. Define
\[
U_{a,s}=(u_a)_{h_a-1-s},\quad
V_{a,s}=(v_a)_{k_a-1-s},\quad
D_{a,s}=(\delta u_a)_{h_a-s},\quad
F_{a,s}=(\delta v_a)_{k_a-s},
\tag{7}
\]
where \(k_a=\operatorname{wt}v_a\). Summing the actual \(j\)-rows in (5) gives
\[
\boxed{
\begin{aligned}
\alpha_{\rm hol}E_{-t}
=\sum_a\sum_{s\ge1}s\bigl(&D_{a,s+1}V_{a,-t-s-1}
-V_{a,-t+s-1}D_{a,1-s}\\
&+U_{a,s}F_{a,-t-s}
-F_{a,-t+s}U_{a,-s}\bigr),
\end{aligned}
}
\tag{8}
\]
with
\[
E_{-t}=(Te)_{t+2}=-\frac{t+2}{12}L_t.
\tag{9}
\]
The four terms of (8) are all required, even when the vacuum is the final physical observation.

For completeness, the two binomial cancellations are exact generating-function identities:
\[
\sum_{j=0}^{h}\binom hj z^{h+1-j}(1-z)^{j-2}
=\frac{z}{(1-z)^2},
\qquad
\sum_{j=0}^{h}(-1)^j\binom hj(1-z)^{j-2}
=\frac{z^h}{(1-z)^2}.
\tag{10}
\]
For the \(\delta u_a\) pair its weight is \(h_a+1\), while the circle coefficient remains \(\binom{h_a}{j}\); this shifts its two surviving indices by one and produces the first line of (8). Using \(\binom{h_a+1}{j}\) there would give the wrong node insertion.

The new resummation was also checked by direct coefficient comparison of (5) and (8) in 1,602 bounded-grade cases, including positive and negative shifts and both derivative placements. The identities (10) give the unrestricted algebraic proof; this finite check is not an independent review.

## The actual four-row branch return

Decompose the full primal branch state into its homogeneous pieces, \(b_i=\sum_h b_{i,h}\), and write
\[
B_{i,h,t}=(b_{i,h})_{h-1-t}.
\]
In a fixed original state frame, one closed term of the actual two-point trace is
\[
X_{i,h,m,t}=B_{i,h,t}E_{-t}:S_{m,K}\longrightarrow S_{m,K}.
\tag{11}
\]
Its intermediate grade is \(m-t\). The original coordinate, insertion-position, propagator and Hodge factors accompany (11); call their actual coefficient \(\kappa\). This notation does not set those factors to one. Coordinate transport of (4) supplies every additional frame row, to which the following calculation is applied linearly.

Suppress \(i,h,a,t\) in the next table. Multiplying (8) by the **actual** \(B_t\) gives four complete return rows:

| Sign | Original loop at grade \(m\) | Reversed loop | Reversed grade \(r\) |
| --- | --- | --- | --- |
| \(+\) | \(B_tD_{s+1}V_{-t-s-1}\) | \(V_{-t-s-1}B_tD_{s+1}\) | \(m-t-s-1\) |
| \(-\) | \(B_tV_{-t+s-1}D_{1-s}\) | \(D_{1-s}B_tV_{-t+s-1}\) | \(m-s+1\) |
| \(+\) | \(B_tU_sF_{-t-s}\) | \(F_{-t-s}B_tU_s\) | \(m-t-s\) |
| \(-\) | \(B_tF_{-t+s}U_{-s}\) | \(U_{-s}B_tF_{-t+s}\) | \(m-s\) |

Every row has coefficient \(s\kappa\). Negative-grade input or output spaces are zero by the original grading; no other channel is set to zero. In particular, the second row at \(s=1\) is a same-grade return with the selected zero mode \(D_0\). The first and third reversed grades can exceed \(m\) when \(t<0\). The unreduced iterate (5) also records all paths that cancel when passing to (8).

Rectangular cyclicity now gives the literal trace identity
\[
\boxed{
\alpha_{\rm hol}\operatorname{Tr}_{S_{m,K}}X_{i,h,m,t}
=\sum_a\sum_{s\ge1}s
\left(
\operatorname{Tr}_{r_1}R_1
-\operatorname{Tr}_{r_2}R_2
+\operatorname{Tr}_{r_3}R_3
-\operatorname{Tr}_{r_4}R_4
\right),
}
\tag{12}
\]
where \(R_\nu,r_\nu\) are exactly the reversed entries of the table. Each trace has its original physical functional dual; the original selected derivative remains inside that trace. This is an equality in \(3^{-1}R\) at the fixed integral coefficient precision. A one-point trace of \(b_i\) cannot replace its right side.

Summing (12) with **all** original coefficients, both branch signs, the external elliptic vacuum, and the original CM evaluation gives a mode realization of \(\alpha_{\rm hol}\epsilon(\mathsf J_{\rm RET})\), where
\[
\mathsf J_{\rm RET}=2\mathfrak r.
\tag{13}
\]
No factor of the sewing-loop grade \(m\) occurs on the left of (12). This is why the differentiated state witness, rather than an independent insertion of \(\alpha_{\rm hol}L_0\), is needed for this task.

## The cyclic source keeps the propagator at its physical cut

Use the full universal higher-Zhu/mode-transition category of the accepted cofinite quotient at sufficient primal precision. Retain the fields in (4), their original full coordinate rows, and the actual complete mode words before restricting their endpoints. Its universal module channels are not replaced by the particular matrix image on \(S\).

In addition to the primal category, use its actual marked transition bimodule: words with one \(L_e\) insertion and all other insertions primal. It is closed under left and right primal composition. Cyclic one-chains have either the first or the second arrow marked. The original rectangular trace is available over \(K\) with the bound \(3^{-1}R\); this does not make a dual insertion an integral endomorphism of \(S\). The accepted coefficient complexes remain attached to this bimodule, including their degree-minus-one term.

For a row in the table, factor its original loop as \(A:m'\to m\) followed by \(Y:m\to m'\), with \(A=B_tX\) and \(m'=r_\nu\). The actual cyclic boundary is
\[
b(A\otimes Y)=(AY)_m-(YA)_{m'}.
\tag{14}
\]
Summing the four one-chains with their signs and coefficient \(s\kappa\) gives an explicit finite-support chain \(\mathsf C_\alpha\) satisfying
\[
\boxed{
b\mathsf C_\alpha
=\alpha_{\rm hol}\mathsf J_{\rm RET}^{\rm mode}
-\mathsf L_\alpha^{\rm mode},
}
\tag{15}
\]
where \(\mathsf L_\alpha^{\rm mode}\) is precisely the aggregate of the four reversed rows. Equation (15) includes the original coordinate transport and any actual finite state/current presentation used for the marked source. For a formal sewing expansion it holds coefficientwise; a finite Laurent and sewing coefficient uses only finitely many actual words. No finite \(q\)-jet is identified with the entire CM evaluation.

The physical propagator must stay at its original cut. At a finite sewing precision it is the actual operator
\[
Q_N=\bigoplus_{m=0}^{N}q^m I_{S_m}.
\tag{16}
\]
Place its \(q^m I_{S_m}\) factor inside \(A\) in (14). The reversed loop then retains this factor at the same intermediate grade \(m\). Its trace is \(q^m\operatorname{Tr}_{S_{m'}}(YA)\), rather than automatically \(q^{m'}\) times an unmarked loop. More explicitly, if \(A=B_tX\), the reversed loop is exactly
\[
Y\,q^m B_tX.
\tag{17}
\]
Thus (15) is a genuine cyclic identity over \(R[q]/q^{N+1}\) with the distinguished physical propagator retained, even when \(m'>m\). No negative power of \(q\) is introduced.

For a lower return \(m'\le m\), (17) may equivalently be written as \(q^{m-m'}\) times the return with its ordinary \(q^{m'}\) propagator. This is exactly the familiar Rees factor. For an upper return, keep (17), or retain the corresponding actual coordinate/cut transport. Substituting a new \(q^{m'}\) propagator without that transport changes the original trace.

The maximum-grade Rees mixed complex can also record each entire path. With \(M=\max(m,m-t,m')\), multiply its usual one-chain by the additional nonnegative power needed to obtain
\[
q^{M-m}(AY)_m-q^{M-m'}(YA)_{m'}.
\tag{18}
\]
Both trace terms are \(q^M\operatorname{Tr}(AY)\). Formula (18) is a valid Rees relation, but it is not permission to replace the original propagator (16) or its geometric coefficients. The distinguished-cut version (17) supplies the actual multipoint trace comparison.

## The retained non-Virasoro OPE row

Moving an undivided witness mode through the actual branch factor produces a specified singular-product row. If \(b_{i,h}\) has weight \(h\) and \(u_a\) has weight \(h_a\), then
\[
\boxed{
[B_{i,h,t},U_{a,s}]
=\sum_{j\ge0}\binom{h-1-t}{j}
\bigl((b_{i,h})_ju_a\bigr)_{h+h_a-2-t-s-j}.
}
\tag{19}
\]
The analogous row with \(v_a\), and the derivative placements obtained from (4), must remain. Each sum is finite by the original OPE truncation. The modes of \(\delta u_a\) and \(\delta v_a\) satisfy
\[
D_{a,s}=\frac{s-h_a}{12}U_{a,s},\qquad
F_{a,s}=\frac{s-k_a}{12}V_{a,s}
\quad\text{over }K,
\tag{20}
\]
but their intrinsic \(L_e\) labels must be preserved when using that equality. Formula (20) alone does not make either fraction a primal operator.

In particular, the actual two-point loop containing the translated right witness state has
\[
B_{i,h,t}F_{a,-t}
=-\frac{k_a+t}{12}B_{i,h,t}V_{a,-t}.
\tag{20a}
\]
Even when \(3\mid k_a\), only the shifts with \(3\mid t\) have an automatically integral displayed scalar coefficient above three. The zero-energy observation \(F_{a,0}=-(k_a/12)V_{a,0}\) therefore does not remove its nonzero-shift return rows. The same point applies to the left derivative placement and to every full coordinate correction.

Equations (8), (19), and the full scalar/frame coefficients give a concrete list of additional mode relations to be controlled: they involve the actual nonvacuum witness states and the singular products \((b_{i,h})_ju_a\), \((b_{i,h})_jv_a\). They are not determined by the central charge and the Virasoro vacuum return table. The dependence on holomorphicity is the existence of the full state witness (2), including all of these rows.

## Compatibility with the actual elliptic current chain

The arithmetic branch supplies the direct current version, which is retained here to specify the geometric meaning of the rows above. Let \(\Gamma_a\) be its actual global current, \(a_a\) its full node action, and \(A_{a,i}\) its full action at branch \(i\). Write
\[
\sum_a a_av_a=\alpha_{\rm hol}\omega+\mathcal R_\alpha.
\tag{21}
\]
The full \(\mathcal R_\alpha\) is the elliptic period correction. The genuine one-selected-leg chain is
\[
\mathsf H_{\alpha,{\rm RET}}
=2\sum_{i,a}[\Gamma_a;b_i\otimes\delta v_a].
\tag{22}
\]
It has the exact differential
\[
\boxed{
d\mathsf H_{\alpha,{\rm RET}}
=\alpha_{\rm hol}\mathsf J_{\rm RET}
+\mathsf P_\alpha+\mathsf X_\alpha-\mathsf C_\alpha^{\rm cur},
}
\tag{23}
\]
\[
\begin{aligned}
\mathsf P_\alpha&=2\sum_i\iota_i(b_i;T\mathcal R_\alpha/12),\\
\mathsf X_\alpha&=2\sum_{i,a}\iota_i(A_{a,i}b_i;Tv_a/12),\\
\mathsf C_\alpha^{\rm cur}&=2\sum_{i,a}\iota_i(b_i;[T,a_a]v_a/12).
\end{aligned}
\tag{24}
\]
Every term has the original one-selected-leg domain. For example,
\([T,a_a]v_a=T(a_av_a)-a_a(Tv_a)\in I_\omega\). This is an actual module argument, not the assertion \(v_a/3\in L_e\).

Under the original current-to-mode realization, the cross-action \(\mathsf X_\alpha\) retains the branch OPE row (19); the node commutator retains the two derivative placements and their shifted indices in (8); \(\mathsf P_\alpha\) retains the global elliptic correction. The field identities do not delete the period term. Accordingly the complete current evaluation is
\[
\boxed{
\alpha_{\rm hol}\epsilon(\mathsf J_{\rm RET})
=\epsilon(\mathsf C_\alpha^{\rm cur}-\mathsf P_\alpha-\mathsf X_\alpha).
}
\tag{25}
\]
This is the current interpretation of the same differentiated witness, not a fixed-coefficient substitution for the CM functional. The source \(\mathsf J_{\rm RET}\) is not its scalar value.

## A concrete additional source relation that would suffice

The explicit possible cancellation is now the four-row sum \(\mathsf L_\alpha^{\rm mode}\) of (15), with its (19) OPE rows and its (24) geometric completion. Merely imposing zero on its scalar evaluation would rephrase the target. A stronger, concrete source certificate can be stated on these named words.

Work on actual characteristic-zero integral lifts of the finite-support word and current chains, with the original selected coefficient complex attached. One sufficient new non-Virasoro relation would provide an original **primal** zero-chain \(\mathsf P\) and an actual one-chain \(\mathsf H\), using the complete witness-field OPEs, such that
\[
\boxed{
\mathsf L_\alpha^{\rm mode}-\alpha_{\rm hol}\mathsf P=b\mathsf H,
\qquad
\mathsf C_\alpha+\mathsf H=\alpha_{\rm hol}\mathsf K
\quad\text{for an integral original marked chain }\mathsf K.
}
\tag{26}
\]
The second equality is literal coefficient divisibility in the actual chain source, including the selected derivative, every branch and frame row, and the coefficient/current correction. It is not divisibility after taking a scalar trace or after throwing away a residual module channel. The exact entries needing cancellation are the four table rows and their OPE coefficients (19).

Combining (15) and (26) on those torsionfree lifts gives the primitive source identity
\[
\boxed{\mathsf J_{\rm RET}^{\rm mode}-\mathsf P=b\mathsf K.}
\tag{27}
\]
After the original current comparison, (27) makes the **relative** completed return trace zero because \(\mathsf P\) is primal. If \(\alpha_{\rm hol}\) is a unit, the second assertion of (26) is automatic once its first assertion is proved. For a nonunit it is extra arithmetic content about the explicit chains. The present witness construction proves neither assertion of (26).

This is a sufficient field-dependent source relation, not an assertion that every trace-zero word has such a primitive. It is stronger than the desired scalar congruence and is testable before evaluation. The direct-current form of its first cancellation must include \(\mathsf C_\alpha^{\rm cur}-\mathsf P_\alpha-\mathsf X_\alpha\); retaining only its local Virasoro node term would not meet it.

## What the completed calculation actually proves

The new exact result is the derivative lift (4), its complete mode iterate (5), the four return rows (8)–(12), and their actual cyclic source (15) with the original propagator (17). These realize the **full undivided holomorphic witness on the original branch-return mark** without a mixed-domain assumption on \(v_a/3\).

They do not cancel the return. The accepted full trace remains
\[
\epsilon(\mathsf J_{\rm RET})=ub/3+(\chi_B-16nv)c_0.
\tag{28}
\]
Only after passing to the original relative scalar target and its specified numerator map is its marked value
\[
\operatorname{num}_3\epsilon_{\rm rel}(\mathsf J_{\rm RET})
=u\,b\pmod{3R}.
\tag{29}
\]
Equations (15) and (25) constrain \(\alpha_{\rm hol}\) times this value while retaining all lower, upper, nonvacuum, period and branch returns. If \(\alpha_{\rm hol}\in3R\), multiplication already kills the relative target; that fact supplies no primitive cancellation of (29). The ordinary supertrace of the coefficient resolution is still a different observation and is not substituted for \(\operatorname{num}_3\).

Thus a genuine additional relation must control the explicit witness-dependent return and its clearing coefficient, for example through the concrete primitive chain certificate (26). Pure Virasoro identities alone give neither that relation nor holomorphic divisibility. No vanishing of (29), no zero of the full rational scalar (28), and no Lin–Pei theorem are claimed.
