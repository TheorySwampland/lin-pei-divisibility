# Charged four-top opposite reduction

Author derivation, 2026-10-27, batch 44. The [entry](../ENTRY.md), current next step, and [primitive state source](charged-primitive-state-source.md) were read in full. Every four-top state occurring in its quartic \(Y_h\) has an explicit finite expression using only genuine opposite-charge outputs, neutral module actions, and divided translations of final neutral states. Thus the entire literal state \(Y_h\), and not just its selected action, is available without a charge-two state lattice or charge-two Gram inverse.

The resulting integrality statement retains exactly the original two top duals. It requires specified three-sector state maps through charged weight \(7h\) and neutral weight \(10h\), including the extra maps exhibited below. A previous bound on traced matrices or on a smaller finite collection of kernels does not supply that premise. Integral membership in a labelled magnetic or tensor circle presentation is a separate assertion and is not inferred here.

## Finite product and input

Use the actual magnetic VOA
\[
A=\bigoplus_{c\in\mathbb Z/m}P^c,\qquad P^0=U,
\qquad h=nm,\qquad m>\max(2n,3).
\]
Every nonzero charge vanishes below weight \(h\). Let \(u,u'\in P^+_h\) and \(v,v'\in P^-_h\). These are primary top states. All formulas below are actual state identities in \(A\); every final output is in \(U\).

For an integer weight \(a\geq0\), define
\[
\eta_h(a;p)=
\sum_{\nu=0}^h(-1)^\nu
\binom{h+\nu}{\nu}
\binom{a+h}{p+h+\nu+1}.
\tag{1}
\]
An ordinary binomial coefficient with lower index outside \(0,\ldots,a+h\) is zero. Thus
\[
a_0*_h b=\sum_{p=-2h-1}^{\operatorname{wt}(a_0)-1}
\eta_h(\operatorname{wt}(a_0);p)(a_0)_p b
\tag{2}
\]
for homogeneous \(a_0\). This is the same finite higher-Zhu product as in the primitive source. All coefficients are integers, including generalized binomial coefficients appearing later.

For a homogeneous neutral state \(w\), define the genuine three-sector output
\[
\mathcal N(v,w,u;r,q)=v_r(w_q u).
\tag{3}
\]
It uses a neutral action on the positive charged module followed by the actual opposite-charge state product. No projection onto the top is inserted between its two modes.

## Opposite reordering

Let \(w\in U_a\). Put
\[
\boxed{
\begin{aligned}
\mathcal P(v,u,w;r,s)
={}&\sum_{k=0}^{a-s-1}\sum_{\ell=0}^k
(-1)^{s+k+1}\binom r\ell\\
&\qquad\cdot
T^{(k-\ell)}
\mathcal N(v,w,u;r-\ell,s+k).
\end{aligned}}
\tag{4}
\]
A sum with a negative upper limit is zero. The divided translation \(T^{(j)}\) in (4) acts on the final neutral state. The exact identity is
\[
\boxed{v_r u_s w=\mathcal P(v,u,w;r,s).}
\tag{5}
\]

Indeed, skew symmetry gives
\[
u_s w=\sum_{k\geq0}(-1)^{s+k+1}
T^{(k)}w_{s+k}u.
\]
Its \(k\)-th rightmost product has charged weight \(h+a-s-k-1\); it vanishes for \(k>a-s-1\). The divided translation commutator is
\[
v_rT^{(k)}
=\sum_{\ell=0}^k\binom r\ell
T^{(k-\ell)}v_{r-\ell}.
\tag{6}
\]
Combining these exact identities proves (5). Although the intermediate skew formula contains charged translations, (4) moves all of them to final neutral outputs. No integral stability under a divided charged translation is added to the state-map premise.

Now define
\[
\boxed{
\begin{aligned}
&\mathcal W(v,v';u,u';r,t,s)\\
&\quad=
\mathcal P(v,u,v'_t u';r,s)
+\sum_{\ell=0}^{2h-1}\binom t\ell
\mathcal N(v,v'_\ell u,u';r,t+s-\ell).
\end{aligned}}
\tag{7}
\]
If \(v'_t u'=0\), the first term is zero. Both \(v'_t u'\) and \(v'_\ell u\) are genuine opposite-top products. The full four-mode word is exactly
\[
\boxed{
v_rv'_t u_su'=\mathcal W(v,v';u,u';r,t,s).
}
\tag{8}
\]
To prove this, commute only the opposite modes \(v'_t,u_s\):
\[
[v'_t,u_s]
=\sum_{\ell\geq0}\binom t\ell
(v'_\ell u)_{t+s-\ell}.
\]
The output \(v'_\ell u\) has neutral weight \(2h-\ell-1\), so \(\ell>2h-1\) vanishes. The unreordered term is \(v_r u_s(v'_t u')\), which is (5). No same-charge commutator has been replaced by a pairing or omitted.

## Four-top state

For integers \(p,s\in[-2h-1,h-1]\), put
\[
a=2h-p-1,\qquad b=2h-s-1.
\]
Both lie between \(h\) and \(4h\). For any integer \(q\), define
\[
\boxed{
\begin{aligned}
&\mathcal Q(v,v';u,u';p,q,s)\\
&\quad=
\sum_{j=0}^{b-q-1}(-1)^j\binom pj\,
\mathcal W(v,v';u,u';p-j,q+j,s)\\
&\qquad-
(-1)^p\sum_{j=0}^{b-1}(-1)^j\binom pj\,
\mathcal W(v',v;u,u';p+q-j,j,s).
\end{aligned}}
\tag{9}
\]
The mode iterate identity gives
\[
\boxed{
(v_pv')_q(u_su')
=\mathcal Q(v,v';u,u';p,q,s).
}
\tag{10}
\]
The upper limits in (9) are actual finite truncations. In the first ordering, \(v'_{q+j}(u_su')\) has charge \(+\) and weight \(h+b-q-j-1\), so \(j>b-q-1\) vanishes. In the second ordering, \(v_j(u_su')\) has that charge and weight \(h+b-j-1\), so \(j>b-1\) vanishes. This argument uses the actual charge gap, not a finite compression of an internal path.

Although the left side of (10) uses charge-two products, its right side uses only (3), opposite-top products, and final neutral translations. Formula (9), with (4) and (7) substituted, is the explicit finite state replacement.

Retain the original top bases \(u_i\), \(v^i\), with \(B(u_i,v^j)=\delta_{ij}\). The exact opposite-only source for the entire quartic state is
\[
\boxed{
\begin{aligned}
Y_h^{\mathrm{opp}}
={}&\sum_{i,j}
\sum_{p,s=-2h-1}^{h-1}
\eta_h(h;p)\eta_h(h;s)\\
&\quad\cdot
\sum_{q=-2h-1}^{\,2h-p-2}
\eta_h(2h-p-1;q)
\mathcal Q(v^i,v^j;u_i,u_j;p,q,s),\\
Y_h^{\mathrm{opp}}
={}&Y_h.
\end{aligned}}
\tag{11}
\]
This is equality of the actual neutral states, including all regular coefficients and all parentheses in the original product. It is stronger than equality of their actions on \(A_{\leq h}\).

Write \(\mathfrak S_h\) for the complete contracted associator/commutator sum in [the primitive source, equation (14)](charged-primitive-state-source.md#explicit-associator-source). Its exact retained source is now
\[
\boxed{
\mathfrak S_h=F_h-X_h-Y_h^{\mathrm{opp}},
\qquad
Y_h^{\mathrm{sel}}=F_h-X_h
=Y_h^{\mathrm{opp}}+\mathfrak S_h.
}
\tag{12}
\]
Every charged input on the right side of the first equality is used by the actual three-sector operations described above. Neither \(\mathfrak S_h\) nor the difference between \(Y_h^{\mathrm{sel}}\) and \(Y_h\) is discarded.

## Finite state-map premise

Let \(L_0\subset U\) be a neutral vertex lattice and \(L_\pm\subset P^\pm\) charged lattices in the indicated finite ranges. Let \(\gamma\) be the original common clearing scalar such that
\[
u_i\in(L_+)_h,\qquad \gamma v^i\in(L_-)_h.
\tag{13}
\]
For the oriented formulas above, the necessary finite operations are as follows.

* The opposite-top products in (7) have neutral weights \(0,\ldots,4h\). The regular product \(v'_t u'\) uses \(-2h-1\leq t\leq2h-1\) when nonzero. The singular product \(v'_\ell u\) uses \(0\leq\ell\leq2h-1\). The original \(K_{ij}\) additionally uses the true opposite orientation \(u_i{}_\ell v^j\), \(0\leq\ell<h\).
* The neutral action \(w_{s+k}u\) in (4) has input weight \(a\leq4h\), mode \(-2h-1\leq s+k\leq a-1\), and charged output weight \(h+a-s-k-1\), between \(h\) and \(7h\). Here \(0\leq k\leq a-s-1\leq6h\).
* The neutral action \((v'_\ell u)_{t+s-\ell}u'\) in (7) has input weight \(2h-\ell-1\leq2h-1\), mode \(t+s-\ell\), and charged output weight \(3h-t-s-2\). Nonzero terms lie between \(h\) and \(7h\). The displayed mode is at least \(-6h-1\), and for a nonzero charged output is at most \(2h-\ell-2\).
* Every outer map in (3) is an actual opposite product from a negative top input of weight \(h\) and a positive charged input of weight at most \(7h\) to a neutral output of weight at most \(10h\). Its exact mode index is \(r-\ell\) in (4) or \(r\) in (7). On nonzero terms these indices lie in \([-8h-1,2h-2]\).
* The divided translations in (4) act only on neutral outputs and have order at most \(6h\), with final weight at most \(10h\). They are supplied by the corresponding neutral vacuum products \(T^{(k)}w=w_{-k-1}\mathbf1\). The neutral products defining \(F_h\) also stay through weight \(10h\).

For the bounds just used, the first iterate in (9) has \(j\leq6h\), \(r=p-j\), \(t=q+j\); the second has \(j\leq4h-1\), \(r=p+q-j\), \(t=j\). Thus \(-8h-1\leq r\leq2h-2\) and \(-2h-1\leq t\leq4h-1\). Its final weight is
\[
d=4h-p-q-s-3,\qquad h\leq d\leq10h.
\]
In (4), the unshifted neutral output has weight \(d-(k-\ell)\), and the final translation restores \(d\). Negative output weights contribute zero. The nonzero outer-mode bound follows also from its charged input weight and this neutral output weight.

These are finite state-map assumptions, not merely bounds on their traces. The orientation with the two charges interchanged has the symmetric list. It is enough to supply precisely these maps; a full magnetic state lattice is not required.

Each term of (11) contains each of the two original negative top inputs exactly once. Equations (1), (4), (7), and (9) have integer coefficients. Therefore the stated finite state-map premise gives
\[
\boxed{
\gamma^2Y_h\in L_0,\qquad
\gamma^2(F_h-X_h-Y_h)\in L_0.
}
\tag{14}
\]
The existing constructions give the same bound for \(F_h\), \(X_h\), and \(Y_h^{\mathrm{sel}}\). No charge-two pairing or lattice was used to establish (14).

The enlargement of the finite map range is material. The nested source \(X_h\) alone has raised charged weights at most \(5h-1\) and neutral outputs at most \(8h-1\). The new quartic reduction can reach charged weight \(7h\); its output can reach \(10h\). A three-sector premise verified only for the smaller ranges, a bound on \(\gamma T_{\mathrm{sel}}\), or bounds only for \(\mathcal C_{a,i},\mathcal R_{a,i}\) cannot be substituted for the displayed expanded premise. Equation (14) does not bound \(\gamma\) uniformly or place the resulting states in a canonical seed tensor order.

## Neutral coefficient of a nested output

There is a direct finite formula that removes the remaining charged labels from the coefficient of every output (3). This supplies an actual canonical tensor reconstruction, with its neutral Gram tensors retained.

Write \(E^{(j)}=L_1^j/j!\) for divided positive translation. For homogeneous \(w\in U_a\), \(b_0\in U_d\), and
\[
d=2h+a-p-q-2,
\tag{15}
\]
define the following degree-zero neutral-mode word on the charged module \(P^+\):
\[
\boxed{
\begin{aligned}
\mathcal L_{p,q}^{a,d}(b_0,w)
={}&(-1)^{h+d+p+1}
\sum_{k=0}^{a-q-1}\sum_{j=0}^{\min(k,a)}
\sum_{\nu=0}^{d}
(-1)^k
\binom{2a-q-j-2}{k-j}\\
&\quad\cdot
(E^{(\nu)}b_0)_{\,2d-2h+p-k-\nu}
(E^{(j)}w)_{\,q+k-j}.
\end{aligned}}
\tag{16}
\]
The upper bounds can include zero terms. A negative upper bound means a zero sum. Its exact state-pairing identity is
\[
\boxed{
B_U\bigl(v_p(w_q u),b_0\bigr)
=B\bigl(v,\mathcal L_{p,q}^{a,d}(b_0,w)u\bigr).
}
\tag{17}
\]
Thus (16) is a concrete two-neutral-field return, not a replacement of a charged state by its selected zero mode.

Here are the full signs and descendants in the derivation. Primary adjointness gives
\[
B(v_p w_q u,b_0)
=(-1)^hB(w_q u,v_{2h-p-2}b_0).
\]
Expand the second entry by skew symmetry, move its divided translation across the pairing, and move the neutral \(b_0\)-mode back across by
\[
(b_0)_s^\dagger
=(-1)^d\sum_{\nu=0}^d
(E^{(\nu)}b_0)_{2d-s-\nu-2}.
\tag{18}
\]
Since \(L_1u=0\), positive-coordinate covariance gives the finite identity
\[
\boxed{
E^{(k)}w_q u
=\sum_{j=0}^{\min(k,a)}
\binom{2a-q-j-2}{k-j}
(E^{(j)}w)_{q+k-j}u.
}
\tag{19}
\]
This follows by taking the coefficient of \(x^ky^{-q-1}\) in
\[
e^{xL_1}Y(w,y)u
=
Y\!\left(
e^{x(1-xy)L_1}(1-xy)^{-2L_0}w,
\frac{y}{1-xy}\right)u.
\]
Its intermediate charged weight in (16) is \(h+a-q-k-1\). For \(k>a-q-1\), it is below \(h\), so the term vanishes. Combining the signs gives exactly the prefactor and \((-1)^k\) in (16). This proves (17), including every nonprimary component of both neutral inputs.

The rightmost mode in each summand raises physical weight by \(a-q-k-1\), and the next lowers it by the same amount, using (15). In the permutation realization, the literal path is
\[
V_n\longrightarrow V_{\,n+m(a-q-k-1)}
\longrightarrow V_n.
\tag{20}
\]
Only the endpoints have the original \(P_n\). A product of the two top-compressed neutral matrices is not the word in (16).

The formula uses divided positive translations of neutral states only. On a supplied coordinate-stable neutral order they are integral state operators. No separate charged divided-translation premise occurs in its final expression. This canonical coefficient calculation does not strengthen (14) by silently identifying the three-sector neutral order with that canonical order.

## Complete neutral reconstruction of the primitive source

Choose homogeneous \(B_U\)-dual bases \(e_{a,\alpha},e_a^\alpha\) in each required neutral weight. These are actual Gram duals. Let \(H=P^+_h\cong V_n\), and interpret every neutral mode below through its actual \(P^+\) action. The BDM realization computes this action from the seed and the full permutation coordinate, at every intermediate grade in (20).

Set \(\kappa_a=\binom{h-1}{2h-a-1}\) for \(h\leq a\leq2h-1\). The opposite-top transpose, with its original normalization, is
\[
\boxed{
K_{ij}
=\sum_{a=h}^{2h-1}\kappa_a(-1)^{h+a}
\sum_\alpha
\bigl(o(e_{a,\alpha})|_H\bigr)_{ji}\,e_a^\alpha.
}
\tag{21}
\]
This is the forward pairing formula of [the neutral state transpose](permutation-neutral-state-transpose.md). It uses
\[
B_U(u_i{}_{2h-a-1}v^j,b_0)
=(-1)^{h+a}B(v^j,o(b_0)u_i).
\]
The state \(e_a^\alpha\), including its actual neutral Gram denominator, remains in (21).

For \(b_0\in U_d\), define the explicit scalar functional
\[
\boxed{
\begin{aligned}
\mathscr X_{h,d}(b_0)
={}&\sum_{a=h}^{2h-1}
\kappa_a(-1)^{h+a}
\sum_\alpha
\sum_{\substack{p+q=2h+a-d-2}}
\eta_h(h;p)\eta_h(a;q)\\
&\quad\cdot
\operatorname{Tr}_H
\left(
o(e_{a,\alpha})\,
\mathcal L_{p,q}^{a,d}(b_0,e_a^\alpha)
\right).
\end{aligned}}
\tag{22}
\]
The sum over \(p,q\) is finite by the support of \(\eta_h\) in (2). It uses \(h\leq d\leq8h-1\). Equations (17) and (21) prove
\[
\boxed{
B_U(X_h,b_0)=\mathscr X_{h,d}(b_0),
\qquad
X_h=\sum_{d=h}^{8h-1}\sum_\beta
\mathscr X_{h,d}(e_{d,\beta})e_d^\beta.
}
\tag{23}
\]
For the index contraction, (21) contributes a matrix entry \(A_{ji}\), while (17) contributes \(L_{ij}\). The original sum is \(\sum_{i,j}A_{ji}L_{ij}=\operatorname{Tr}(AL)\), with the displayed order. The single trace is notation for the original contraction of two top coevaluations; it is not permission to reduce their original clearing cost.

All coefficients in (22) are now computed from actual neutral module fields. No magnetic intertwiner, unspecified nonopposite product, or selected-action equivalence remains in (23). Its two neutral Gram stages, at weights \(a\) and \(d\), have not been cancelled.

For the other term, put
\[
\beta_d=\eta_h(h;2h-d-1),\qquad
\sum_d\beta_dt^d
=t^h(1+t)^{2h}
\sum_{\nu=0}^h(-1)^\nu
\binom{h+\nu}{\nu}t^\nu.
\tag{24}
\]
The actual primitive state is
\[
\boxed{
\Theta_h
=\sum_{d=h}^{4h}\sum_\alpha
\beta_d\,
\operatorname{Tr}_H\!\bigl(o(e^{L_1}e_{d,\alpha})\bigr)
e_d^\alpha
=\theta_h.
}
\tag{25}
\]
The case \(w=\mathbf1\), \(q=-1\), in (16)–(17) checks its orientation:
\[
B_U(v_{2h-d-1}u,b_0)
=(-1)^hB(v,o(e^{L_1}b_0)u).
\]
Multiplication by the original \((-1)^h\) in \(\theta_h\) gives (25). Equivalently, its coefficient is \((-1)^d\beta_d\operatorname{Tr}_{P^-_h}o(b_0)\). The full \(e^{L_1}\) in the positive-module version is essential for nonprimary test states.

Consequently the whole selected neutral source has the actual state formula
\[
\boxed{
Y_h^{\mathrm{sel}}
=
\Theta_h*_h\Theta_h
-\sum_{d=h}^{8h-1}\sum_\beta
\mathscr X_{h,d}(e_{d,\beta})e_d^\beta.
}
\tag{26}
\]
Both terms are specified before taking any selected trace. The first is the actual neutral product, not multiplication of its matrices on \(V_n\). The second is the computed state reconstruction (23), not an arbitrary representative with the same selected action. The complete associator source is (26) minus the opposite-only state (11).

The same coefficient procedure applies to every term of (11). A term \(T^{(k)}\mathcal N(v,w,u;r,q)\), paired with \(b_0\), is evaluated by (17) with \(b_0\) replaced by \(E^{(k)}b_0\); the opposite-top state \(w\) is then supplied by the actual forward or reversed transpose. Thus (4), (7), (9), and (16) give a finite explicit canonical coefficient calculation for the entire retained associator family. The needed opposite-channel neutral weights are at most \(4h\), and the output dual weights are at most \(10h\). No charge-two Gram is introduced.

## All seed grades and remaining relation question

Equations (11), (23), and (26) are identities in the actual common neutral algebra \(U\). Its fixed embedding \(U\hookrightarrow V^{\otimes m}\) therefore makes them identities of actual tensor states. Applying the full BDM twisted-field map gives the same field on every seed grade, including the lower deck sectors. This conclusion follows from equality of states, not from faithfulness on the chosen \(V_n\), and does not transfer a magnetic ideal by its action on that one top.

The subsequent [canonical source reconstruction](charged-neutral-source-reconstruction.md) combines the two terms of (26) before estimating their neutral dual cost. A full tensor coevaluation can replace the invariant one using the actual projector \(m^{-1}\sum g^j\), with its unit normalization. The prescribed two top duals and any remaining neutral Gram denominators are still retained. A single state-map conductor on a three-sector order does not by itself control its index in the canonical seed tensor order.

The main new statement is the finite opposite-only state reduction (11), with the precise expanded premise for (14), together with the computed nested source coefficient (22). These make the complete sources available to the tensor relation calculation. They do not assert that those states belong to the Fourier tensor-circle family or that their \(2n\) endpoint returns vanish. An integral labelled circle witness, and the original complete selected and secondary arithmetic comparison, remain separate work.

For the new author check, the coefficients in (19) were expanded from the commutator with \(L_1\), for divided orders \(0,\ldots,8\); every coefficient agreed exactly as a polynomial in the input weight and mode index. The vacuum insertion checks the orientation in (25). The finite truncations, mode ranges, and state-map assumptions were checked in the displayed derivation and author readback. No unchanged certificate or VOA-family divisibility scan was rerun.
