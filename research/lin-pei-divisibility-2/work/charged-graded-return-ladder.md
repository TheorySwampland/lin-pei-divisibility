# Charged graded return ladder

Author derivation, 2026-10-27, batch 42. The [entry](../ENTRY.md) was reread in full. Full graded cyclicity closes the complete charged comparison on a finite cycle of actual inserted states. It gives exact recurrences at every physical grade, including all growing grades used by the original defect. The cycle is a finite orbit of source insertions, not a finite-dimensional space through which the vertex products propagate.

For the complete defect, the cycle alternates the actual \(Z_0\) and \(Z_2\) sources. Its coefficient change is integral and invertible on every finite grade horizon. Thus a supplied common source-trace conductor transfers with no extra cost, but the recurrence does not establish that source-integrality premise or the missing mixed-source cancellation.

## Graded cyclicity with its shift

Let \(W=\bigoplus_{a\ge0}W_a\) have finite-dimensional grades, let \(R\) be an invertible grade-preserving map, and suppose \(X\) lowers weight by \(d\), while \(Y\) raises it by \(d\). All negative grades are zero. For an actual VOA application, \(R\) is an automorphism and \(X,Y\) are actual modes.

Set \(X_j=R^{-j}XR^j\), and define formal trace series

\[
F_j(t)=\operatorname{Tr}_W(t^{L_0}R X_jY),\qquad
Z_j(t)=\operatorname{Tr}_W(t^{L_0}R[X_j,Y]).
\tag{1}
\]

Cyclicity between the two actual grades gives

\[
\begin{aligned}
\operatorname{Tr}_{W_a}(R YX_j)
&=\operatorname{Tr}_{W_{a-d}}(X_jR Y)\\
&=\operatorname{Tr}_{W_{a-d}}(R X_{j+1}Y).
\end{aligned}
\]

Consequently

\[
\boxed{F_j(t)-t^dF_{j+1}(t)=Z_j(t).}
\tag{2}
\]

This is coefficientwise finite-dimensional cyclicity. It needs no analytic trace-class assumption and drops no intermediate grade.

If \(X_r=\lambda X_0\), iteration gives

\[
\boxed{
(1-\lambda t^{rd})F_0(t)
=\sum_{j=0}^{r-1}t^{jd}Z_j(t).
}
\tag{3}
\]

For \(d>0\), the inverse of the left scalar is its formal geometric series, with constant coefficient one. In particular, a two-state orbit is handled without dividing by two. At \(d=0,\lambda=1\), (3) is a source relation and does not determine \(F_0\). This resonance must be retained.

When \(X=x_p\), \(Y=y_q\), and \(p+q=\mathrm{wt}(x)+\mathrm{wt}(y)-2\), the commutator in (1) is the zero mode of the finite actual state

\[
\sum_{\ell\ge0}\binom p\ell x_\ell y.
\tag{4}
\]

Thus the sources below are actual singular OPE states, not renamed two-mode return operators.

## Reflected single-block recurrence

Use \(A=\bigoplus_{c\in\mathbb Z/m}P^c\), \(P^0=U\), the actual reflection \(\sigma\), and

\[
h=nm,\qquad N=2h,\qquad H=P^1_h.
\]

Fix top states \(u\in H\), \(v\in P^{-1}_h\), with the original pairing normalization. For an integer shift \(d\), put

\[
p=h+d-1,\qquad q=h-d-1.
\tag{5}
\]

The mode \(u_q\) raises physical weight by \(d\), and \(v_p\) lowers it by \(d\). Write

\[
F_d(t)=(-1)^h\operatorname{Tr}_A
\left(t^{L_0}\sigma v_pu_q\right).
\tag{6}
\]

Only charge zero contributes to this trace. In terms of the original reflected matrix entry,

\[
[t^a]F_d(t)=(\mathcal R_{a,a+d-h})_{v,u},
\tag{7}
\]

with a negative charged level interpreted as zero.

Define the actual inserted-state series

\[
\begin{aligned}
Z_d(t)
&=(-1)^h\operatorname{Tr}_A t^{L_0}\sigma\,
o\left(\sum_{\ell=0}^{N-1}
\binom{h+d-1}{\ell}v_\ell u\right),\\
S_d(t)
&=(-1)^h\operatorname{Tr}_A t^{L_0}\sigma\,
o\left(\sum_{\ell=0}^{h-1}
\binom{h-d-1}{\ell}(\sigma u)_\ell v\right).
\end{aligned}
\tag{8}
\]

The first trace is on \(U\). The second is supported on \(P^1\): its inserted state has charge \(-2\), and the final reflection returns that charge shift to the original block. The upper bound \(h-1\) is the actual charge-two gap.

Apply (2) to \(R=\sigma\), \(X=v_p\), and \(Y=u_q\). The second orbit source is minus \(S_d\). Indeed, conjugating its entire trace by \(\sigma\) changes \([(\sigma v)_p,u_q]\) into \([v_p,(\sigma u)_q]\). Hence

\[
\boxed{
(1-t^{2d})F_d(t)=Z_d(t)-t^dS_d(t).
}
\tag{9}
\]

For \(d>0\), this is the explicit all-grade formula

\[
\boxed{
[t^a]F_d
=\sum_{r\ge0}
\left([t^{a-2rd}]Z_d-[t^{a-(2r+1)d}]S_d\right).
}
\tag{10}
\]

Every sum is finite. It moves through the actual physical grades; no projection to \(V_n\) is inserted along the path.

The primary adjoint identity from [positive-level reciprocity](charged-positive-level-reciprocity.md#reflection-of-the-charged-level) gives \(F_d-F_{-d}=Z_d\). Therefore the negative shift is also recovered from the same sources:

\[
\boxed{
[t^a]F_{-d}
=\sum_{r\ge1}[t^{a-2rd}]Z_d
-\sum_{r\ge0}[t^{a-(2r+1)d}]S_d
\qquad(d>0).
}
\tag{11}
\]

At \(d=0\), the exact conclusion is \(Z_0=S_0\). It does not determine the zero-mode product trace \(F_0\). In particular, a recurrence for nonzero shifts is not a replacement for the resonant zero-mode Ward problem.

The state family in (8) is finite for fixed \(m,u,v\). All dependence on \(d\) is through the displayed integer binomial coefficients. Equations (10)–(11) control all neutral and charged grades from the graded traces of that finite family, rather than only a fixed small neutral grade. The source traces still range over all physical grades.

## The relative coefficient

Collect (6)–(11) as matrices on the original top \(H\), using its fixed basis and literal opposite dual. For \(d=h\),

\[
F_h(0)=I_H,\qquad
S_h(t)\in t^h\operatorname{End}(H)[[t]],\qquad
F_{-h}(t)\in t^{2h}\operatorname{End}(H)[[t]].
\tag{12}
\]

The first equality is the literal vacuum return. The support statements use the nonzero-charge lower weight \(h\). Equations (10)–(11) consequently give

\[
\mathcal R_{h,h}=[t^h]Z_h,\qquad
\mathcal R_{N,0}=I_H-[t^h]S_h.
\]

Thus

\[
\boxed{
\tau_{\mathrm{rel}}
=\operatorname{Tr}_H\left([t^h](Z_h+S_h)-I_H\right).
}
\tag{13}
\]

This recovers the actual single-grade target from [the single-grade return](charged-single-grade-return.md), including its rank-one correction. What (9) adds is the full graded recurrence and the explicit higher-grade sums (10)–(11). It does not identify the neutral and same-charge sources in (13).

## Ordinary charge cycle

There is an analogous all-grade formula for the unreflected kernel. Define

\[
\begin{aligned}
C_{d,c}(t)
&=(-1)^h\operatorname{Tr}_{P^c}
\left(t^{L_0}v_pu_q\right),\\
A_{d,c}(t)
&=(-1)^h\operatorname{Tr}_{P^c}t^{L_0}\,
o\left(\sum_{\ell=0}^{N-1}\binom{h+d-1}{\ell}v_\ell u\right).
\end{aligned}
\tag{14}
\]

In particular, \([t^a]C_{d,0}=(\mathcal C_{a,a+d-h})_{v,u}\). Cycling the reversed product through its actual charge-\((c-1)\) intermediate space gives

\[
\boxed{
C_{d,c}=A_{d,c}+t^dC_{d,c-1}.
}
\tag{15}
\]

For \(d>0\), the complete cyclic solution is

\[
\boxed{
(1-t^{md})C_{d,c}
=\sum_{r=0}^{m-1}t^{rd}A_{d,c-r}.
}
\tag{16}
\]

For a negative shift \(d=-e<0\), its expansion at \(t=0\) is instead

\[
\boxed{
(1-t^{me})C_{-e,c}
=-\sum_{r=1}^{m}t^{re}A_{-e,c+r}.
}
\tag{17}
\]

At shift zero, (15) gives \(C_{0,c}-C_{0,c-1}=A_{0,c}\), hence \(\sum_cA_{0,c}=0\), while leaving a common charge-independent return undetermined.

Equivalently, resolving the charge projector into \(g^j\) gives
\((1-\zeta^{j}t^d)C_{d,j}^{\mathrm{tw}}=A_{d,j}^{\mathrm{tw}}\).
Equations (15)–(17) state that comparison without introducing Fourier denominators. Their source states are neutral, but their traces run over all magnetic sectors. A three-sector integrality premise cannot silently be enlarged to those extra sector actions.

## Complete two-state cycle

Now use exactly the tensor extension, top coevaluation and interchange from [the charge-averaged state return](charged-average-state-return.md):

\[
\mathcal T=A\otimes A,\qquad r=1\otimes\sigma,
\qquad z_I=Jx_I,\qquad y^I\in\overline{\mathcal M}_N.
\]

Put

\[
X_I=(z_I)_{2N-1},\qquad
X'_I=(rz_I)_{2N-1}=rX_Ir,\qquad
Y_I=(y^I)_{-1}.
\tag{18}
\]

The \(X\)'s lower weight by \(N\); \(Y\) raises it by \(N\). Their charges are respectively \((1,-1)\), \((1,1)\), and \((-1,1)\). Retain the actual finite states

\[
\begin{aligned}
Z_0&=\sum_{I,\ell=0}^{2N-1}
\binom{2N-1}{\ell}(z_I)_\ell y^I,\\
Z_2&=\sum_{I,\ell=0}^{2N-1}
\binom{2N-1}{\ell}(rz_I)_\ell y^I.
\end{aligned}
\tag{19}
\]

For each first charge \(c\), define the scalar formal trace series

\[
\begin{aligned}
F_c(t)&=\sum_{a\ge0}t^a\sum_I
\operatorname{Tr}_{(P^c\otimes U)_a}(rX_IY_I),\\
H_c(t)&=\sum_{a\ge0}t^a\sum_I
\operatorname{Tr}_{(P^c\otimes P^{-1})_a}(rX'_IY_I),\\
Z_{0,c}(t)&=\sum_{a\ge0}t^a
\operatorname{Tr}_{(P^c\otimes U)_a}(r\,o(Z_0)),\\
Z_{2,c}(t)&=\sum_{a\ge0}t^a
\operatorname{Tr}_{(P^c\otimes P^{-1})_a}(r\,o(Z_2)).
\end{aligned}
\tag{20}
\]

Every displayed composition closes on the indicated block after reflection. These are traces at all physical grades, not only at the top of the charged module.

The two exact cyclicity relations are

\[
\boxed{
F_c=Z_{0,c}+t^NH_{c+1},\qquad
H_c=Z_{2,c}+t^NF_{c+1}.
}
\tag{21}
\]

For the first relation, the reversed product \(rY_IX_I\) cycles through \((P^{c+1}\otimes P^{-1})_{a-N}\), and \(X_Ir=rX'_I\). For the second it cycles through \((P^{c+1}\otimes U)_{a-N}\), and \(X'_Ir=rX_I\). These facts supply both the weight shift and the charge shift in (21).

As \(m\) is odd, (21) traverses one \(2m\)-cycle. In particular,

\[
\boxed{
(1-t^{2mN})F_c
=\sum_{r=0}^{m-1}
\left(t^{2rN}Z_{0,c+2r}
+t^{(2r+1)N}Z_{2,c+2r+1}\right).
}
\tag{22}
\]

The analogous formula for \(H_c\) exchanges the two source types. This is a finite orbit of actual inserted states. The propagation grades remain unbounded.

One can also derive (22) before the charge average. For \(R_j=g^j\otimes\sigma\), put \(\alpha_j=\zeta^{-j}\), and write

\[
\begin{aligned}
\widetilde F_j&=\sum_c\zeta^{jc}F_c,&
\widetilde H_j&=\sum_c\zeta^{jc}H_c,\\
\widetilde Z_j&=\operatorname{Tr}_{\mathcal T}(t^{L_0}R_j o(Z_0)),&
\widetilde W_j&=\operatorname{Tr}_{\mathcal T}(t^{L_0}R_j o(Z_2)).
\end{aligned}
\]

The two automorphism-orbit equations are

\[
\widetilde F_j-\alpha_jt^N\widetilde H_j=\widetilde Z_j,\qquad
\widetilde H_j-\alpha_jt^N\widetilde F_j=\widetilde W_j,
\]

so

\[
(1-\alpha_j^2t^{2N})\widetilde F_j
=\widetilde Z_j+\alpha_jt^N\widetilde W_j.
\tag{23}
\]

The charge-sector form (21) avoids dividing either by two or by a character difference. Adding and subtracting the two orbit equations also gives the exact factorizations

\[
(1-\alpha_jt^N)(\widetilde F_j+\widetilde H_j)
=\widetilde Z_j+\widetilde W_j,\qquad
(1+\alpha_jt^N)(\widetilde F_j-\widetilde H_j)
=\widetilde Z_j-\widetilde W_j.
\tag{23a}
\]

These identities use no factor \(1/2\). However, the original complete relative trace averages \(\widetilde F_j-\alpha_j\widetilde H_j\), not \(\widetilde F_j-\widetilde H_j\). Recovering that combination by inverting the sum-and-difference basis change would introduce its determinant \(-2\). The charge shift in the second term must therefore remain; (23a) alone does not simplify the selected grade-\(N\) coefficient at two.

The complementary [inserted modular transformation](charged-inserted-modular-transform.md) develops a modular carrier for these same actual source traces, including the same-charge insertion without a new factor of one half. The graded ladder here is formal and does not depend on that modular carrier.

## Recovering the complete original defect

Put \(B=U\otimes U\), and define the full reversed neutral series

\[
G_0(t)=\sum_{a\ge0}t^a\sum_I
\operatorname{Tr}_{B_a}(rY_IX_I).
\]

The actual cyclicity already used in (21) gives

\[
G_0(t)=t^NH_1(t).
\tag{24}
\]

Consequently the full relative series and its original selected coefficient are

\[
\boxed{
\mathscr E(t)=F_0(t)-t^{-N}G_0(t)=F_0(t)-H_1(t),
\qquad
E_0/m=[t^N]\mathscr E(t).
}
\tag{25}
\]

There is no negative-power issue in (25): the reversed product is zero below physical weight \(N\).

For a compact cyclic form, put

\[
J_{2r}=Z_{0,\,2r\bmod m},\qquad
J_{2r+1}=Z_{2,\,2r+1\bmod m},\qquad
J_{j+2m}=J_j.
\]

Then (22) gives the exact all-grade expression

\[
\boxed{
\mathscr E(t)
=\frac{\displaystyle\sum_{j=0}^{2m-1}
t^{jN}(J_j(t)-J_{j+1}(t))}
{1-t^{2mN}}.
}
\tag{26}
\]

At the original grade, only the first two numerator positions can contribute. The physical charge gap gives

\[
[t^0]Z_{2,1}=[t^0]Z_{0,2}=0.
\]

Thus

\[
\boxed{
E_0/m=[t^N]\bigl(Z_{0,0}-Z_{2,1}\bigr),
}
\tag{27}
\]

with every state and rank correction exactly as in the established same-grade comparison. Equation (26) adds the full higher-grade ladder; it does not turn (27) into a vanishing statement.

## Exact conductor transfer

Fix a finite physical-grade horizon \(B\). For any common scalar \(c\), the following are equivalent:

* Every coefficient through degree \(B\) of all \(cF_a,cH_a\), for all magnetic charges \(a\), is integral.
* Every coefficient through degree \(B\) of all \(cZ_{0,a},cZ_{2,a}\) is integral.

The forward implication is (21) by subtraction. For the converse, recurse in physical grade using the positive shift \(N\), or expand the geometric denominator in (22). All coefficients of this change are integers. Thus the optimal common scalar trace conductor on the **whole orbit** is unchanged. The selected difference in (25) can have a smaller conductor by cancellation; equality is not asserted for that selected difference.

In particular, integral source traces give integral \(F_0,H_1,\mathscr E\) at the same horizon with no extra factor of \(2\), \(m\), or an intermediate Gram determinant. An actual full reflection-stable magnetic model supplies a source-trace bound at its retained tensor-top conductor, as in the charge-averaged state note. No uniform-in-\(m\) bound is obtained here.

The original three-sector maps or a bound only for neutral composed kernels do not automatically control all source traces in (20). The source-integrality premise remains explicit. The transformation (21) is invertible on a finite horizon, so formal cyclicity itself imposes no new congruence between the two independent source coefficients in (27).

## Full seed trace and its moving projector

The same issue can be stated directly in the [common seed transfer](charged-seed-transfer.md). Let \(\mathscr W_m^\epsilon(z,x)\) denote its rational power before the two external \(P_n\)'s. Define the full graded seed trace coefficientwise by

\[
\mathscr T_m^\epsilon(s;z,x)
=\operatorname{Tr}_V\left(s^{L_0}\mathscr W_m^\epsilon(z,x)\right).
\tag{28}
\]

For a fixed seed grade and fixed formal coefficient, this means the finite rational calculation prescribed there. It is not an analytic trace over a completed Hilbert space. The original scalar kernel is exactly

\[
\boxed{
\operatorname{Tr}_H M^\epsilon_{a,i}
=[s^n z^a x^{mi}](1-x^m)^{-N}
\mathscr T_m^\epsilon(s;z,x).
}
\tag{29}
\]

For the reflected fixed-shift series, the same formula becomes

\[
\operatorname{Tr}_H F_d(t)
=[s^n x^{m(d-h)}](1-x^m)^{-N}
\mathscr T_m^1(s;t/x^m,x).
\tag{30}
\]

The substitution is interpreted coefficientwise in \(t\), so it selects exactly \(i=a+d-h\).

Graded cyclicity retains an explicit moving projector. If a mode word \(D\) raises seed weight by \(b\), and \(A\) lowers it by \(b\), then

\[
\boxed{
\operatorname{Tr}_{V_r}(A D)
=\operatorname{Tr}_{V_{r+b}}(D A).
}
\tag{31}
\]

The intermediate projections on the two sides are respectively
\(P_r A P_{r+b}D P_r\) and
\(P_{r+b}D P_r A P_{r+b}\).
Equivalently,

\[
\operatorname{Tr}_V(s^{L_0}A D)
=s^{-b}\operatorname{Tr}_V(s^{L_0}D A).
\tag{32}
\]

For a sum of shifts, its exact form is

\[
\operatorname{Tr}_V(s^{L_0}A D)
=\operatorname{Tr}_V\left(
s^{L_0}(s^{-L_0}D s^{L_0})A\right).
\tag{33}
\]

On a seed field the conjugation in (33) is

\[
s^{-L_0}Y(c,w)s^{L_0}
=Y(s^{-L_0}c,w/s).
\tag{34}
\]

For a sewing pair, both its state labels and its outer and inner positions are rescaled. The new outer positions are \(\zeta^j/s\), not the original unit roots. Equations (31)–(34) are applied after resolving homogeneous modes and the prescribed rational coefficients; they do not license an uncontrolled exchange of infinite expansions.

Thus the full seed trace has genuine cyclicity, but taking \([s^n]\) moves it to seed grade \(n+b\). It cannot keep the same \(P_n\) at every step. The trace of a product of two original top kernels also retains its actual \(P_n\) at the junction; it is not obtained by simply joining two rational powers and erasing that projector.

The new recurrences (9), (16), and (21) use the actual graded shifts rather than discarding them. They provide exact all-range source identities and conductor-preserving coefficient changes. They do not supply a uniform finite propagation space, a uniform selected conductor, or the missing mixed-source arithmetic relation.

## Author check

The shift and charge indices in (21)–(27) were additionally checked on finite graded operator systems with the stated charges, reflection, and actual lower-weight support pattern. The check used \(m=5,7\), shifts \(N=2,4\), and horizons beyond a full \(2m\)-cycle; 2,191 trace, cyclic-shift, finite-cycle, and target-coefficient comparisons passed. This checks the new formal recurrence indices, not a family of VOAs or any unchanged research result.
