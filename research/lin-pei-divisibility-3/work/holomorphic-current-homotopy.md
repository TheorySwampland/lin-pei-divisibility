# A holomorphic current homotopy and its remaining single-factor period

The first natural-current obstruction for the actual collision transfer has an explicit reduction when its first state has weight two. Every cross-factor term and every weight-one dual contact has an integral flip-odd two-current primitive. The remaining class is exactly
\[
\varphi(T^{[2]}b)\,(\iota_1-\iota_2)[\Theta_{k,a}],
\qquad
\Theta_{k,a}=\sum_iQ(a_{-1}e_i,1;\eta_i).
\]
This holds for every \(b\in S_k\), \(k>0\), without assuming \(S_1=0\).

The anti-diagonal map on single-factor \(H_1\) is injective, by actual passive-factor matrix-element chain maps. Thus filling this collision obstruction is equivalent to filling the displayed original single-factor period. Whenever that period is filled, the tensor filling can be chosen strictly flip odd, so its next norm is zero.

The full literal holomorphic state row gives an exact undivided relation on the remaining conformal \(\Theta\) periods and an actual odd-sector circle row with its cross-state contact. These relations have not been shown to fill the general remaining period. The common \(-\alpha^2n^2I\) exterior block and the selected vacuum value are unchanged.

The unit entry was reread in full. These are author derivations awaiting independent review. The original dual frames, full modes, clearing scalar \(\alpha\), and physical cap normalization remain.

## The original current obstruction

Put \(\mathcal T=S\otimes S\), with flip \(\tau\), and write
\[
x^L=x\otimes\mathbf1,\qquad x^R=\mathbf1\otimes x,
\qquad \Delta^\pm x=x^L\pm x^R.
\]
Use the full tensor-VOA sphere source and its creator homotopy
\[
\mathsf H(\Phi\otimes X)=[X;-1;\Phi;\mathbf1_{\mathcal T}].
\]
The natural-current comparison of [undoubled-creator-comparison.md](undoubled-creator-comparison.md) requires a two-chain with boundary
\[
\mathfrak o_\Gamma=(\tau-1)Z_s(\Gamma).
\tag{1}
\]

Take
\[
a\in S_2,\qquad b\in S_k,\qquad k>0,\qquad n_*=k+2,
\]
where \(n_*\) denotes the collision output grade, not a new central-charge normalization. Let \(\varphi\in S_{n_*}^\vee\), and retain original dual bases \(e_i,\eta_i\) of \(S_k\). Set
\[
w_i=a_{-1}e_i,\qquad X_i=\Delta^-w_i,\qquad
\beta=\Delta^+b,\qquad
S_i=\varphi\otimes\eta_i+\eta_i\otimes\varphi.
\]
The completed residue calculation supplies
\[
\mathfrak o_\Gamma=d_2((\tau-1)\mathcal B_s)+\mathfrak V,
\qquad
\mathcal B_s=
\sum_i\frac{\beta\otimes X_i\otimes(\varphi\otimes\eta_i)\otimes\mathbf1_{\mathcal T}}
{z_2(z_1-z_2)},
\tag{2}
\]
with
\[
\begin{aligned}
\mathfrak V={}&
\sum_{i,r\ge1}
Q(X_i,r-1;S_i\beta_{-r-1})\\
&+\sum_{i,r\ge0}
Q(\beta,r;S_i(X_i)_{-r-2}).
\end{aligned}
\tag{3}
\]
These are the original full endpoint families of [exterior-contact-transgression.md](exterior-contact-transgression.md). No current dual-extension contact is removed in passing to (2).

## Separate factor grades simplify the complete remainder

The second family in (3) vanishes as a chain. Each \((X_i)_{-r-2}\) acts in one tensor factor and raises its grade by \(n_*+r+1\). This exceeds either original dual-factor grade \(n_*\) or \(k\), so every corresponding precomposed functional is zero.

In the first family,
\[
S_i\beta_{-r-1}
=(\varphi b_{-r-1})\otimes\eta_i
+\eta_i\otimes(\varphi b_{-r-1}).
\tag{4}
\]
The omitted potential \(\eta_i b_{-r-1}\) terms have negative source grade. The remaining first functional has grade \(2-r\). Hence only \(r=1,2\) occur.

Put
\[
\ell=\varphi b_{-2}\in S_1^\vee,\qquad
c=\varphi(T^{[2]}b)\in R.
\tag{5}
\]
For \(r=2\), \(\varphi b_{-3}=c\varphi_0\). Thus (3) is the sum of a literal weight-one-dual family and a scalar \(c\) family. The following primitives retain the former even when \(S_1\ne0\).

## A unit-coefficient primitive for the weight-one dual contact

Define the actual two-current chains
\[
\begin{aligned}
\mathcal N_i&=
\frac{a^L\otimes e_i^L\otimes(\ell\otimes\eta_i)\otimes\mathbf1_{\mathcal T}}
{z_1-z_2},\\
\mathcal E_i&=
z_1\,\omega^R\otimes w_i^L
\otimes(\eta_i\otimes\ell)\otimes\mathbf1_{\mathcal T}.
\end{aligned}
\tag{6}
\]
The singular OPE between the opposite-factor states in \(\mathcal E_i\) is zero. The Euler current acts on the passive dual of grade one with coefficient one. Its other endpoints vanish by their actual factor grades, giving
\[
d_2\mathcal E_i=Q(w_i^L,0;\eta_i\otimes\ell).
\tag{7}
\]

The normal-product residue gives
\[
d_2\mathcal N_i
=-Q(w_i^L,0;\ell\otimes\eta_i)
+\delta_{k,1}\ell(e_i)Q(a^L,0;\varphi_0\otimes\eta_i).
\tag{8}
\]
For \(k\ge2\), every endpoint in the last term has negative source grade. For \(k=1\), it is the retained vacuum endpoint of \(e_i{}_{-1}\mathbf1=e_i\).

In that case define
\[
\mathcal E_i'=
z_1\,\omega^R\otimes a^L
\otimes(\varphi_0\otimes\eta_i)\otimes\mathbf1_{\mathcal T}.
\]
Its passive dual also has grade one, so
\[
d_2\mathcal E_i'=Q(a^L,0;\varphi_0\otimes\eta_i).
\]
Consequently, with the final sum present only for \(k=1\),
\[
\boxed{
\mathcal P_1=
\sum_i(\mathcal E_i-\mathcal N_i)
+\delta_{k,1}\sum_i\ell(e_i)\mathcal E_i'
}
\tag{9}
\]
has boundary
\[
d_2\mathcal P_1
=\sum_i\left(
Q(w_i^L,0;\ell\otimes\eta_i)
+Q(w_i^L,0;\eta_i\otimes\ell)
\right).
\]
The whole \(r=1\) family of (3) is therefore \(d_2((1-\tau)\mathcal P_1)\). This primitive is strictly flip odd and its norm is zero. It uses an actual current of the second factor, not a separately imposed factor-grading quotient.

## The remaining descendant channel

For the cross-factor part of \(r=2\), put
\[
\mathcal B_\times=
\sum_i\frac{z_2}{z_1-z_2}\,
a^L\otimes e_i^L
\otimes(\varphi_0\otimes\eta_i)\otimes\mathbf1_{\mathcal T}.
\tag{10}
\]
All endpoint residues vanish by separate grades. When \(k=1\), the only apparent grade-zero exception is a current zero mode acting on the vacuum, which is zero. Therefore
\[
d_2\mathcal B_\times
=-\sum_iQ(w_i^L,1;\varphi_0\otimes\eta_i).
\tag{11}
\]

Define the actual single-factor cycle
\[
\boxed{
\Theta_{k,a}=\sum_iQ(a_{-1}e_i,1;\eta_i)
\in C_1^{\mathrm{sp}}(S).
}
\tag{12}
\]
It is canonical in the original grade-\(k\) coevaluation. The maps \(\iota_1,\iota_2\) insert this sphere source into the left or right tensor factor, with the actual vacuum and vacuum functional in the other factor.

Combining (2) and (7)–(12) gives the explicit current-period relation
\[
\boxed{
\mathfrak o_\Gamma
=d_2\mathcal F_{\mathrm{exp}}
+c(\iota_1-\iota_2)\Theta_{k,a},
\qquad
\mathcal F_{\mathrm{exp}}
=(\tau-1)(\mathcal B_s-\mathcal P_1+c\mathcal B_\times).
}
\tag{13}
\]
Every term is an actual finite two-current source with its original duals. Moreover
\[
\boxed{(1+\tau)\mathcal F_{\mathrm{exp}}=0.}
\tag{14}
\]

In particular, if \(c=0\), equation (13) is an unconditional integral filling of (1), and its next norm is zero. No projection of the complete critical coevaluation is made: for a general \(\varphi\), the original descendant coefficient \(c\) remains.

## Why the remaining single-factor period is exact

The companion [tensor-factor period construction](flip-period-tensor-source.md) gives actual passive matrix-element maps through degree two. On one-current generators the first projection is
\[
\begin{aligned}
r_1[
a\otimes b;m;\phi\otimes\eta;v\otimes w]
={}&\sum_j\eta(b_{m-j-1}w)
[a;j;\phi;v].
\end{aligned}
\tag{15}
\]
For homogeneous inputs only the grade-compatible indices occur. In degree two, the active rational kernel is multiplied by the actual passive two-point matrix element
\(\eta Y(b_1,z_1)Y(b_2,z_2)w\). Locality gives an integral Laurent/diagonal rational function; full associativity and both passive endpoints prove compatibility with \(d_2\). The divided product rule retains every Hasse relation.

These maps satisfy
\[
(r_1)_*(\iota_1)_*=1,\qquad
(r_1)_*(\iota_2)_*=0
\quad\text{on }H_1.
\tag{16}
\]
The second identity uses the actual unit-current boundary. No integral tensor-product Ext or Künneth theorem is assumed, and the possible tensor interaction kernel remains.

Thus \((\iota_1-\iota_2)_*\) is injective. Equation (13) proves the precise equivalence
\[
\boxed{
[\mathfrak o_\Gamma]=0
\quad\Longleftrightarrow\quad
c[\Theta_{k,a}]=0
\text{ in }H_1(C_\bullet^{\mathrm{sp}}(S)).
}
\tag{17}
\]
If an actual single-factor chain \(Y\) satisfies \(dY=c\Theta_{k,a}\), then
\[
\mathcal F_{\mathrm{exp}}+\iota_1Y-\iota_2Y
\tag{18}
\]
fills (1) and has norm zero. Therefore this choice also removes the next norm obstruction for the individual collision current. Compatibility with every higher source relation is not inferred merely from the existence of (18).

## The full holomorphic row acts without division

For any positive-weight homogeneous \(x\in S_d\), define the weight-sensitive linear cycle map
\[
\Theta_k(x)=
\sum_i Q(x_{-1}e_i,d-1;\eta_i).
\tag{19}
\]
Extend it linearly across the positive state grading. Every component of an ordinary circle state has positive weight.

The original literal state witness therefore gives an exact cycle identity
\[
\boxed{
\alpha\Theta_k(\omega)
=\sum_i\sum_{j=0}^{h_i}
\binom{h_i}{j}\,
\Theta_k((u_i)_{j-2}v_i),
\qquad h_i=\operatorname{wt}u_i.
}
\tag{20}
\]
All inhomogeneous state components are retained. This relation uses the full state equality, not equality of finitely many zero-mode observations.

Each term has an explicit finite two-current reduction. For \(x\in S_d\), put
\[
\mathcal B_k(x)=
\sum_i\frac{z_2^{d-1}}{z_1-z_2}\,
x\otimes e_i\otimes\eta_i\otimes\mathbf1.
\]
Then
\[
\begin{aligned}
d_2\mathcal B_k(x)
={}&-\Theta_k(x)\\
&+\sum_{i,j\ge0}
Q(e_i,d-1+j;\eta_i x_{-j-1})\\
&+\sum_{i,j\ge0}
Q(x,j;\eta_i(e_i)_{d-j-2}).
\end{aligned}
\tag{21}
\]
Both sums retain the actual endpoint functionals and are finite by their original grades. Thus (20) is a bounded relation in the established finite sphere-period presentation.

For the weight-two conformal input, the relation does not cancel \(\alpha\), and its right side has not been proved to be an integral boundary. For a general \(a\in S_2\), the fixed witness for \(\omega\) supplies no relation with the same coefficient on \(\Theta_{k,a}\); a separate actual full-state witness would be needed.

## The natural odd-sector circle row retains its cross state

There is also an actual module-level form of the holomorphic relation. The invariant state \(\Delta^+u\) acts on the negative flip module, and direct tensor-VOA creation gives
\[
\boxed{
(\Delta^+u)\circ(\Delta^-v)
=\Delta^-(u\circ v)+\kappa^-(u,v),
}
\tag{22}
\]
where, for \(u\) of weight \(h\),
\[
\kappa^-(u,v)
=v\otimes(T+h)u-(T+h)u\otimes v.
\tag{23}
\]
Both weights in \((T+h)u\) remain. This antisymmetric cross state is the additional source term; the diagonal operation is not treated as a vertex-algebra coproduct.

The entire fixed witness gives
\[
\boxed{
\alpha\Delta^-\omega
=\sum_i(\Delta^+u_i)\circ(\Delta^-v_i)
-\sum_i\kappa^-(u_i,v_i).
}
\tag{24}
\]
Vacuum-input rows are still present. If \(v_i=\mathbf1\), its first term is zero but its cross state is
\(-\Delta^-((T+h_i)u_i)\), so deleting that contact would erase the original row.

The actual elliptic current lift of (24) additionally contains its full \(q\)-dependent Ward correction, as in the retained Tate-current construction. Neither the cross state (23), those elliptic terms, nor the original-dual extension defect may be dropped when relating (24) to (20) or the natural-current lift.

Equations (20)–(24) are the new bounded holomorphic interface for the remaining period. Their complete evaluated or current-compatible filling is not established. They do not produce a divided mixed primitive, a unit clearing, or a new selected scalar evaluator.

## Selected scope

The explicit filling (13) controls the original collision transfer with \(a\in S_2\) and \(b\) of any positive weight, including the full weight-one current channel. It does not assert the same reduction for arbitrary first-state weight, or fill the separate repeated-label obstruction automatically.

All constructed tensor primitives are flip odd, so their norm is literally zero. The remaining class is an injectively retained single-factor period, acted on by the exact undivided holomorphic row. The degree-zero derived counterterm comparison remains an input; neither (13) nor (20) changes the common \(-\alpha^2n^2I\) on the critical exterior block or the selected split vacuum value.

A vacuum-preserving map to the new relative quadratic target may use these current homotopies, but its remaining period, higher source compatibility, original cap and multiplication-by-twelve kernel still require comparison. No scalar vanishing or universal Lin–Pei divisibility is inferred.
