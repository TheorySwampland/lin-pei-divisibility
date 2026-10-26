# Original trace comparison for the pairing layer

Author derivation, 2026-10-27, from synchronized commit \(\mathtt{58fa43f}\). The [entry](../ENTRY.md) and current next step were read in full. This note supplies the actual comparison needed to combine the [joint block flux](layer-joint-flux.md) with the [original genus-one root return](layer-genus-one-root-return.md).

Under the hypothetical failure, every mode of every integral weight-two state annihilates all pairing layers below \(e=v_\pi(3)\), in every grade. Consequently the complete higher-layer trace of an actual inserted mode word is the coefficientwise reduction of its original VOA trace. The second-root projector insertion also has an explicit finite expression in original weight-two traces. These statements preserve the full critical rank and Casimir. They grant neither modularity to an individual layer nor vanishing of the outgoing return.

## Inherited state depth

Let \(M\) be the supplied coordinate-stable order over the DVR \(R\), with dual \(N=M^\#\), residue field \(k\), and
\[
F^s=M\cap\pi^sN,\qquad
G_s=F^s/(F^{s+1}+\pi F^{s-1}),\qquad
e=v_\pi(3).
\tag{1}
\]
Retain the hypothetical failure \(3\nmid nD\), where \(c=24n\) and \(D=\dim V_n\).

The accepted [radical-conformal argument](primary-radical-filtration.md) gives the actual premise
\[
\omega\in F^e.
\tag{2}
\]
It also gives the maximum-depth state-product bound
\[
(F^a)_jF^b\subseteq F^{\max(a,b)}.
\tag{3}
\]
These are inputs of the comparison, not conclusions of modularity of a residue-field module.

Since \(\omega_1=L_0\), equations (2)–(3) imply
\[
dM_d=\omega_1M_d\subseteq F^e.
\]
Thus
\[
M_d\subseteq F^e\quad(3\nmid d),\qquad
\boxed{M_2\subseteq F^e.}
\tag{4}
\]
For \(a\in M_2\), every integer mode \(a_j\), and every \(s<e\), equation (3) gives
\[
a_jF^s\subseteq F^e\subseteq F^{s+1}.
\]
Therefore
\[
\boxed{a_j|_{G_s}=0
\quad(a\in M_2,\ j\in\mathbb Z,\ 0\le s<e).}
\tag{5}
\]
This holds in all grades and for every mode of the state. On the higher layers, (3) does not increase depth and gives no such vanishing.

## Finite filtration trace

Let \(O\) be an actual integral operator preserving \(M\), the pairing filtration, and the relevant grading shift. A finite composition of original state modes and supplied integral coordinate distributions has these properties when its adjoint also preserves the supplied order. In particular this includes the operators used in the root-interface calculations.

Fix a grade \(h\). The finite-dimensional space \(M_h/\pi M_h\) has the finite filtration
\[
J^s_h=(F^s_h+\pi M_h)/\pi M_h,
\qquad
\operatorname{gr}_{J}^{s}(M_h/\pi M_h)=(G_s)_h.
\tag{6}
\]
If a mode word \(W\) has total degree zero and preserves this filtration, trace additivity gives
\[
\overline{\operatorname{Tr}_{M_h}W}
=\sum_{s\ge0}\operatorname{Tr}_{(G_s)_h}\bar W.
\tag{7}
\]
If \(W\) contains at least one mode of a state in \(M_2\), and all its other operators preserve the filtration, equation (5) kills its action on every \(G_s\) with \(s<e\). Hence
\[
\boxed{
\overline{\operatorname{Tr}_{M_h}W}
=\sum_{s\ge e}\operatorname{Tr}_{(G_s)_h}\bar W.
}
\tag{8}
\]
For a degree-zero insertion this specializes to
\[
\boxed{
\overline{\operatorname{Tr}_{M_h}\bigl(a_1O\bigr)}
=\sum_{s\ge e}\operatorname{Tr}_{(G_s)_h}\bigl(a_1\bar O\bigr),
\qquad a\in M_2.
}
\tag{9}
\]
More generally, \(a_jO\) is covered whenever the two degrees add to zero. An insertion at any position in a longer word is covered directly by (5); no graded trace has been declared cyclic without its shift.

Every coefficient of these identities uses only finitely many grades and pairing layers. Thus they may be summed as formal series:
\[
\boxed{
\overline{\sum_{h\ge0}\operatorname{Tr}_{M_h}W_h\,q^h}
=\sum_{h\ge0}\sum_{s\ge e}
\operatorname{Tr}_{(G_s)_h}\bar W_h\,q^h.
}
\tag{10}
\]
The same statement holds after multiplication by \(q^{-n}\). No uniform all-grade conductor and no interchange of infinite analytic sums is needed.

Base change identifies the characteristic-zero trace on \(M_h\) with the trace on \(V_h\). Equation (10) is consequently an actual original-VOA comparison. It does not assign a modular transformation law to an individual summand.

## Actual insertion and OPE class

Put
\[
T=L_{-1},\quad E=L_1,\quad U=L_2,\quad F=L_{-2},\quad H=L_0.
\]
The first-root projectors have the integral polynomial lifts
\[
C_R=H^2-H-TE,\qquad P_R=C_R^2,\qquad Q_R=1-P_R.
\tag{11}
\]
They reduce to \(P_1,Q_1\). They need not be idempotent in characteristic zero; only their supplied integral action and their stated reduction are used in (8). Similarly
\[
\Omega_R=H^2+H-FU,\qquad \Omega_R^2\bmod\pi=P_2.
\tag{12}
\]
The operators \(B_\pm=L_{\pm2}^3/3\) have their supplied integral meaning before reduction. Therefore finite words in these lifts, including \(N_5,N_7\), the compressed returns, and their state insertions, satisfy (8)–(10). An arbitrary endomorphism chosen only on a layer is not silently assumed to have such a lift.

Let \(\mathcal C_{s,h}(Z)\) be the actual corrected bilinear OPE contraction with insertion \(Z\), as defined in the [mixed-return note](pairing-layer-mixed-return.md#inserted-ope-contraction). Its evaluation is
\[
\langle\mathcal C_{s,h}(Z),\bar a\rangle
=\operatorname{Tr}_{(G_s)_h}(Z\,a_1).
\tag{13}
\]
For an insertion with a supplied integral lift, (9) identifies the complete higher-layer sum of (13) with the original inserted trace.

The covariance terms are also covered. For example the compressed term is an actual difference
\[
\Gamma_{s,h}
=\mathcal C_{s,h}(a_hb_h)
-\mathcal C_{s,h+6}(b_ha_h),
\tag{14}
\]
where \(a_h=P_hB_+P_{h+6}\), \(b_h=a_h^\dagger\). Apply (9) separately in the two displayed grades. The cross-block transport corrections in the joint-flux note have the same form.

After both blocks and all cross terms are restored, the left-side covariance is
\[
\langle\Gamma^{\mathrm{full}}_{s,h},\bar a\rangle
=\operatorname{Tr}_{(G_s)_h}(a_1B_+B_-)
-\operatorname{Tr}_{(G_s)_{h+6}}(a_1B_-B_+).
\tag{15}
\]
Equation (10) applies to its complete sum. Its negative is the source written on the right side of the state-inserted flux identity. Neither comparison removes either endpoint.

## Uninserted low-depth contribution

Uninserted dimensions require a separate term. Every ordinary Virasoro mode is a mode of \(\omega\in F^e\), so it acts by zero on \(G_s\) for \(s<e\). Since \(H\) acts on old grade \(h\) by \(h\),
\[
(G_s)_h=0\quad(s<e,\ 3\nmid h).
\]
Consequently, for some \(\ell(q)\in k[[q]]\),
\[
\boxed{
\overline{\sum_{h\ge0}\dim V_h\,q^h}
=\sum_{h\ge0}\sum_{s\ge e}\dim(G_s)_h\,q^h+\ell(q^3).
}
\tag{16}
\]
The normalized vacuum has pairing valuation zero, so \(\ell(0)=1\). This contribution is not generally absent.

At the original critical grade \(3\nmid n\), its coefficient is zero. Thus the exact integer identity remains
\[
D=\sum_{s\ge e}\dim(G_s)_n,
\tag{17}
\]
as already proved by the pairing filtration.

The first- and second-root projectors themselves vanish on the low-depth layers, because all their ordinary Virasoro factors vanish there. Therefore their uninserted traces, and words containing either such projector, also admit the comparison (8). A divided root by itself need not vanish on a low-depth layer. In particular an uninserted \(Q_1\)-sector return cannot generally discard \(\ell(q^3)\) or its divided action.

## Explicit second-root trace

The comparison makes the remaining full second-root insertion accessible to original trace covariance. No assumption \(V_1=0\) is needed here. For \(a\in M_2\), put \(v=L_1a\). Invariance gives \(L_1v=0\), and \(v_0\) is skew-adjoint. The integral state
\[
a^{\mathrm{qp}}=a-\tfrac12TL_1a
\]
is therefore quasiprimary and has the same \(B(\omega,a)\). Every insertion \(I,FU,F^2U^2,\Omega_R^2\) used below is self-adjoint. Its trace against \(o(a-a^{\mathrm{qp}})=-\tfrac12v_0\) is zero. Thus the covariance calculation may use \(a^{\mathrm{qp}}\) while retaining the original trace functional of \(a\).

Write, after reduction,
\[
f_a(q)=
\overline{\operatorname{Tr}_{V}(a_1q^H)},\qquad
\Theta=q\frac{d}{dq},\qquad
\rho(q)=\frac{q^2}{1-q^2}.
\tag{18}
\]
These are unshifted old-grade series. Define
\[
g_a(q)=
\sum_{h\ge0}\sum_{s\ge e}\operatorname{Tr}_{(G_s)_h}(P_2a_1)\,q^h.
\tag{19}
\]

The ordinary degree-two Ward calculations, performed on the original VOA before reduction, give the following first two return formulas. They are also the \(k=1,2\) specializations of the [genus-one root-return calculation](layer-genus-one-root-return.md):
\[
\begin{aligned}
\overline{\operatorname{Tr}_{V}(FU\,a_1q^H)}
&=\rho\,\Theta f_a+2\rho(1+\rho)f_a,\\
\overline{\operatorname{Tr}_{V}(F^2U^2\,a_1q^H)}
&=2\rho^2\Theta^2f_a+\rho^2\Theta f_a
  +2\rho^2(1+\rho)f_a.
\end{aligned}
\tag{20}
\]
The calculation uses the quasiprimary representative just specified, and \(\lambda(a)=B(\omega,a)\in3R\) by (2), so the ordinary scalar covariance terms vanish after reduction. The ordinary recursions at \(k=1,2\) introduce no denominator three.

Before reduction,
\[
(FU)^2=F^2U^2+FU(4H+c/2-8).
\]
Expand \(\Omega_R^2\) from (12), use (20), and use \(\Theta^3=\Theta\) on reduced integer-exponent series. This gives
\[
\boxed{
g_a(q)=
2(1+\rho+\rho^2)\Theta^2f_a(q)
+(2+\rho)\Theta f_a(q).
}
\tag{21}
\]
This is an explicit covariance expression for the complete projector-inserted trace. It is not an assertion that this expression is itself a modular form.

Since \(1-q^6=(1-q^2)^3\) in characteristic three, coefficient extraction in (21) yields
\[
\boxed{
g_{a,h}-g_{a,h-6}
=
\begin{cases}
f_{a,h}+f_{a,h-2},&h\equiv1\pmod3,\\
-f_{a,h-4}-f_{a,h-6},&h\equiv2\pmod3,\\
0,&h\equiv0\pmod3.
\end{cases}}
\tag{22}
\]
Negative-grade coefficients are zero. Hence every right side determines \(g_{a,h}\) from a finite past, and \(g_{a,h}=0\) for \(h\equiv0\).

For the actual state-valued version put
\[
\mathcal C_h=\sum_{s\ge e}\mathcal C_{s,h}(I),
\qquad
\mathcal P_h=\sum_{s\ge e}\mathcal C_{s,h}(P_2).
\]
Perfect duality and (22) give
\[
\boxed{
\mathcal P_h=
\begin{cases}
\displaystyle\sum_{j\ge0}
(\mathcal C_{h-6j}+\mathcal C_{h-2-6j}),
&h\equiv1\pmod3,\\[2mm]
\displaystyle-\sum_{j\ge0}
(\mathcal C_{h-4-6j}+\mathcal C_{h-6-6j}),
&h\equiv2\pmod3,\\[2mm]
0,&h\equiv0\pmod3.
\end{cases}}
\tag{23}
\]
Each sum is finite. The state \(\mathcal C_n\) is the original \(\bar\kappa_n\); the other \(\mathcal C_h\) are their actual old-grade OPE contractions and are not replaced by \(\bar\kappa_n\). In residue one, (23) includes the critical term itself; in residue two it uses strictly lower grades.

## Modular normalization and remaining endpoint

Only an actual original-VOA trace receives the established modularity theorem. Its normalization must still be retained. Put
\[
\chi(q)=\operatorname{Tr}_Vq^{H-n},\qquad
Z_a(q)=\operatorname{Tr}_V a_1q^{H-n},\qquad
m_a=\frac{B(\omega,a)}{12n}.
\tag{24}
\]
The accepted integral conformal-line projection under the hypothetical failure gives \(m_a\in R\). The state \(a^\circ=a^{\mathrm{qp}}-m_a\omega\) is primary of weight two, and the removed derivative changes no graded trace. The established [weight-two trace argument](../../lin-pei-divisibility/msg/weight-two-perfect-model-obstruction-2026-10-07.md#trace-identity) therefore gives the actual weight-two weakly holomorphic modular combination
\[
\boxed{
\Phi_a(q):=Z_a(q)-nm_a\chi(q)
=Z_{a^\circ}(q)+m_a\,q\frac{d}{dq}\chi(q).
}
\tag{25}
\]
For \(a=\omega\), this is \(q\,d\chi/dq\). The ordinary-weight series \(Z_a\) alone is not assigned that pure modular weight.

Equation (10) identifies \(Z_a\bmod\pi\) with its complete higher-layer inserted trace. The vacuum correction \(nm_a\chi\) still contains the uninserted term \(q^{-n}\ell(q^3)\) from (16). At the critical coefficient this term is absent because \(3\nmid n\). The zero constant coefficient of (25) then recovers the accepted relation
\[
\mathcal C_n=\bar\kappa_n
=\overline{\frac D{12}\omega}.
\tag{26}
\]
It supplies no independent vanishing of \(\bar\kappa_n\).

The companion genus-one calculation applies this comparison to the complete covariance (15), and the joint-flux note identifies its exact block decomposition. Its critical cancellation concerns the complete covariance sum, not the separate compressed \(\Gamma\). Equations (21)–(23) additionally express the surviving full second-root insertion in original one-point coefficients. The outgoing return remains a specified original inserted trace; a modular conclusion about that insertion still requires its actual covariance expression and all normalization terms.

All comparisons here use the original mode action, the actual pairing filtration, and the full critical OPE state. No finite full-state quotient, individual residual modularity, or universal divisibility conclusion has been inferred. The new formulas have the direct finite-filtration and coefficient derivations above; no unchanged certificate or family divisibility scan was rerun.
