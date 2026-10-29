# The translated witness and its right Zhu product

Fifteenth-batch author derivation, 2026-10-28; awaiting independent review. The [entry](../ENTRY.md) was reread in full. The complete branch trace and the [four-row differentiated witness](marked-return-holomorphic-witness.md) are inputs. This note seeks an actual primitive or a new intrinsic trace relation, rather than restating the previous sufficient cancellation criterion.

Keep the original DVR \(R\) above three, \(S\subset L_e=S+I_\omega/12\), \(e=\omega/12\), and the full undivided witness
\[
\gamma\omega=\sum_a u_a\circ_0v_a,
\qquad 0\ne\gamma\in R.
\tag{1}
\]
For one homogeneous pair, put \(h=\operatorname{wt}u\), \(k=\operatorname{wt}v\), and use the original energy modes \(U_s=u_{h-1-s}\), \(V_s=v_{k-1-s}\). The selected derivative modes are
\[
D_s=\frac{s-h}{12}U_s,\qquad F_s=\frac{s-k}{12}V_s.
\tag{2}
\]
Their intrinsic meaning remains \(D_s=(Tu/12)_{h-s}\), \(F_s=(Tv/12)_{k-s}\), so every four-row word still has one actual \(L_e\) leg.

## The exact combined return

Substitution in the four-row formula and reindexing its first pair gives
\[
\frac1{12}\sum_{r\ge1}\bigl[h-r(h+k+t+1)\bigr]U_rV_{-t-r}
\]
\[
\qquad+\frac1{12}\sum_{r\ge0}\bigl[h+r(h+k+t+1)\bigr]V_{-t+r}U_{-r}.
\tag{3}
\]
The \(r=0\) term is \(hV_{-t}U_0/12\). It is retained. The original branch operator, propagator, coordinate factors, and physical dual contraction multiply every term exactly as before. Reindexing is performed before any endpoint or module-channel quotient.

## The right Zhu product is the new named state row

Define the actual right-action Zhu product
\[
u\star^-v
=\operatorname{Res}_z\frac{(1+z)^{h-1}}{z}Y(u,z)v
=\sum_{j\ge0}\binom{h-1}{j}u_{j-1}v.
\tag{4}
\]
This is an integral finite state sum by truncation. Its energy-minus-\(t\) mode is
\[
N_t(u,v)=\sum_{r\ge1}\bigl(U_rV_{-t-r}+V_{-t+r}U_{-r}\bigr)+V_{-t}U_0.
\tag{5}
\]
The complete ordinary circle row is
\[
C_t(u,v)=\sum_{r\ge1}r\bigl(U_rV_{-t-r}-V_{-t+r}U_{-r}\bigr).
\tag{6}
\]
Consequently (3) is exactly
\[
\boxed{\frac{hN_t(u,v)-(h+k+t+1)C_t(u,v)}{12}.}
\tag{7}
\]

There is a literal full-state identity behind this expression:
\[
\boxed{
h(u\star^-v)=(h+k+1-L_0)(u\circ_0v).
}
\tag{8}
\]
Indeed, the \(j\)-th circle state has weight \(h+k+1-j\), and \(j\binom hj=h\binom{h-1}{j-1}\). Thus (8) is an exact integral weight-row identity, with no scalar trace and no division.

For an inhomogeneous state, apply its energy-indexed mode separately to each homogeneous component. Then the mode of \((T+L_0)a\) at energy \(-t\) is \(-t\) times the mode of \(a\). Equation (8) therefore makes (7) the mode of \(T(u\circ_0v)/12\). Summing (1) returns \(\gamma Te\), with \(\gamma\) unchanged.

More explicitly, the complete witness gives
\[
\begin{aligned}
\sum_a h_a(u_a\star^-v_a)
&=\sum_a(h_a+k_a+1)(u_a\circ_0v_a)-2\gamma\omega\\
&=\sum_a(h_a+k_a-1)(u_a\circ_0v_a).
\end{aligned}
\tag{9}
\]
This is an exact integral state relation. Substitution in (7) returns
\(-\gamma(t+2)L_t/12=\gamma E_{-t}\). Thus the coefficient simplification is Euler and translation covariance of the original circle, not a new holomorphic vanishing. It keeps every homogeneous state row and retains \(\gamma\).

## An actual integral primitive for the zero-mode seam

There is a nontrivial but limited source cancellation. Define the ordinary Zhu product and its energy-minus-\(t\) mode by
\[
u*v=\sum_{j\ge0}\binom hj u_{j-1}v,
\qquad Z_t(u,v)=(u*v)_{\text{energy }-t}.
\tag{10}
\]
The exact state difference and its mode are
\[
u*v-u\star^-v
=\sum_{j\ge0}\binom{h-1}{j}u_jv,
\]
\[
\boxed{N_t(u,v)-Z_t(u,v)=-[U_0,V_{-t}].}
\tag{11}
\]
For example, the ordinary-star expansion has \(U_0V_{-t}\), while (5) has \(V_{-t}U_0\); all other directed rows agree. Formula (11) also follows directly from the original mode commutator. It does not set the zero-mode return to zero.

The required divided zero mode has an intrinsic selected state. Put
\[
\boxed{H_u=\frac{L_0u}{12}=\frac h{12}u\in L_e.}
\tag{12}
\]
Indeed, \(L_0u=\omega_1u\in I_\omega\). Let \(H_0\) be its energy-zero mode, so \(H_0=(h/12)U_0=-D_0\). Therefore both \((h/12)(u*v)\) and \((h/12)(u\star^-v)\) are actual one-selected-leg products with left input \(H_u\). One need not assume \(h/12\in R\).

Fix an original branch mode \(B_t\), an actual physical cut at grade \(m\), and its retained propagator \(Q_m=q^mI_{S_m}\). On the full marked transition bimodule, the following one-chain is integral:
\[
\boxed{\mathfrak h_{u,v;B,m,t}=H_0\otimes Q_mB_tV_{-t}.}
\tag{13}
\]
The first arrow is the actual selected zero mode; the second is a complete primal loop. All original scalar and coordinate coefficients multiply this chain, and all intermediate grades remain in its second arrow.

Since \(H_0\) has energy zero, it commutes with the propagator at its own cut. The Hochschild differential is exactly
\[
\boxed{
b\mathfrak h_{u,v;B,m,t}
=Q_mB_t[H_0,V_{-t}]
-Q_m[B_t,H_0]V_{-t}.
}
\tag{14}
\]
Expanding the right side gives
\(H_0Q_mB_tV_{-t}-Q_mB_tV_{-t}H_0\), which is the literal cyclic boundary of (13). Hence the precise signed seam comparison is
\[
\boxed{
\frac h{12}Q_mB_t\bigl(N_t-Z_t\bigr)
=-b\mathfrak h_{u,v;B,m,t}
-Q_m[B_t,H_0]V_{-t}.
}
\tag{15}
\]
This supplies an actual integral homotopy for one part of the derivative-placement comparison. It is stronger than equality of two scalar traces. It does not change the physical cut, replace \(q^m\) by a new endpoint power, or suppress a nonvacuum channel.

If \(3\mid h\), then \(H_u\in S\) above three. In that case this particular seam chain and its contact are primal. This observation applies only to (13)–(15); it does not make the whole four-row witness primal.

## The remaining term is a specified non-Virasoro branch contact

For a homogeneous part \(b_{i,H}\) of the actual branch state and
\(B_t=(b_{i,H})_{H-1-t}\), the remaining contact has the exact mode expansion
\[
\boxed{
[B_t,H_0]V_{-t}
=\sum_{j\ge0}\binom{H-1-t}{j}
\bigl((b_{i,H})_jH_u\bigr)_{H+h-2-t-j}V_{-t}.
}
\tag{16}
\]
Every singular-product state in this finite sum is the actual selected state
\[
(b_{i,H})_jH_u=\frac h{12}(b_{i,H})_ju\in L_e.
\tag{17}
\]
These are the witness-dependent non-Virasoro rows left after the integral primitive (13). They do not vanish by cyclicity: (14) moves the original commutator into them. A one-point trace of the branch factor cannot evaluate (16).

All branch signs, the factor two in \(J_{\rm RET}\), the full frame coefficients, the selected physical dual, and the external elliptic vacuum remain when summing (15). The residual term is the aggregate of the explicitly given expressions (16), together with the ordinary-star and weighted-circle rows in (7). No field in the fixed witness has been replaced by a Virasoro vacuum approximation.

## The primitive retains both selected-leg domains

The mode homotopy (13) is intrinsic in the full source with one selected leg. It must not be promoted automatically to a current homotopy with that leg fixed at the original node. Let
\[
\mathscr M_O=S^{\otimes3}\otimes L_e
\]
be the original node-selected domain, and let \(\mathscr M_i\) have \(L_e\) at branch \(i\), primal states at the other branches, and \(S\) at the node. The contact (17) naturally belongs to \(\mathscr M_i\), with \(v\) at the node.

Its exact additional domain class belongs to the concrete quotient
\[
\boxed{
\mathscr D_i=(\mathscr M_O+\mathscr M_i)/\mathscr M_O
}
\tag{18}
\]
inside the original generic tensor source. A typical numerator is
\[
\left[\frac h{12}(b_{i,H})_ju\otimes v\right]\in\mathscr D_i,
\tag{19}
\]
with the omitted branch factors primal. This quotient is retained as a coefficient domain; no flatness or vanishing of its coefficient/current Tor is assumed.

Scalar movement in the generic tensor rewrites (19) as
\((b_{i,H})_ju\otimes hv/12\). A sufficient condition for that representative to return to \(\mathscr M_O\) is the literal inclusion
\[
hv\in12S+I_\omega.
\tag{20}
\]
The exact condition on the displayed whole tensor is that its numerator
\(h(b_{i,H})_ju\otimes v\) belong to \(S_i\otimes(12S+I_\omega)_O\) in the ambient numerator module, with the other branch factors retained. Branch divisibility or cancellation in the aggregate can make this hold even when (20) fails. The original relation \(k v=L_0v\in I_\omega\) does not imply the factorwise sufficient condition (20) when \(3\mid k\). Thus the new cyclic primitive supplies neither an unproved mixed-domain lift nor permission to move the selected denominator back to the node. The branch contact and its domain class are both part of the remaining result; the full ramified quotient (18) is not replaced by an asserted tensor injection.

## The clearing scalar has not acquired an integral primitive

The aggregate of the actual chains (13), with its original coefficients, is explicitly
\[
\mathfrak h_\gamma
=2\sum_{i,a,m,t}\kappa_{i,a,m,t}
(H_{u_a})_0\otimes Q_mB_{i,t}V_{a,-t},
\tag{21}
\]
interpreted coefficientwise with all homogeneous and coordinate rows retained. It has an integral selected lift, but its displayed coefficients contain \(L_0u_a/12\), not a common exhibited factor \(\gamma\). Nothing in (8), (9), or (14) proves a literal equality \(\mathfrak h_\gamma=\gamma\mathfrak k\) with \(\mathfrak k\) in the original integral chain domain. Dividing (21) by \(\gamma\) is therefore not an available operation.

All operations in this calculation are \(R\)-linear in the complete witness. Scaling the witness scales (7), (9), (15), and (21) by the same scalar. This explains the exact limit of the result: these operations construct an integral homotopy of the seam, while preserving the original clearing conductor.

The geometric current comparison consequently still retains its complete equation
\[
dH_{\gamma,\rm RET}
=\gamma J_{\rm RET}+\mathcal P_\gamma+\mathcal X_\gamma-\mathcal C_\gamma
\tag{22}
\]
from [holomorphic-marked-return.md](holomorphic-marked-return.md#the-full-return-chain-and-its-three-corrections). The local right-star identity does not construct a global current with no elliptic period. Its branch action includes (16), and its comparison with the fixed-node domain includes (18). Thus the differentiated period and every current-label correction in (22) remain.

The bounded positive result is the right-product identification (8) and the literal integral seam primitive (13)–(15). The exact remaining non-Virasoro term is (16), with the domain class (19) and the unchanged global correction (22). No primitive after division by \(\gamma\), no cancellation of the full marked return, and no holomorphic divisibility theorem follow from this calculation.
