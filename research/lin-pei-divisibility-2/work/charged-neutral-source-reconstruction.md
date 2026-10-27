# Canonical reconstruction of the complete neutral source

Author derivation, 2026-10-27, from clean commit \(\mathtt{6566892}\). The [entry](../ENTRY.md) and current next step were read in full. The particular neutral remainder \(Y_h^{\rm sel}=F_h-X_h\) has an explicit canonical tensor reconstruction after both original top coevaluations are contracted. The subtraction occurs inside the complete numerator before any valuation bound. One internal neutral dual and one output neutral dual remain.

At the lowest ordinary weight, the complete remainder is a marked opposite-charge Casimir, with the original charge-two top-loop matrix \(\mathcal T_h\) as its mark. This is an equality of actual states. The complete reconstruction also composes with the actual integral reflection/reduction matrix, retaining cancellations among all internal and output rows. No universal numerator divisibility or primitive full-circle relation is proved.

## Canonical seed and original contraction

Let \(S\subset V\) be the actual fully coordinate-stable seed order, with integral normalized form. Put

\[
L=(S^{\otimes m})^{C_m}\subset U,
\qquad h=nm,\qquad H_R=S_n,\qquad \epsilon=(-1)^h.
\tag{1}
\]

Here \(m>\max(2n,3)\) is the original unit permutation length, with its unramified cyclotomic extension understood. The canonical positive twisted module has lattice \(S_{n+mi}\) at charged level \(i\ge0\). Its complete neutral action is integral by the [permutation top construction](permutation-top-lattice.md#canonical-top).

Choose a basis \(u_i\) of \(H_R\), with its actual opposite dual \(v^i\). This changes only the coordinates of the original coevaluation \(\sum_i u_i\otimes v^i\); its two copies in \(F_h-X_h\) are unchanged. No charge-two dual basis is introduced.

Write

\[
\rho(b)=o_{\rm tw}(b)|_{H_R},
\qquad
\mathsf Eb=\sum_{j\ge0}L_1^{[j]}b.
\tag{2}
\]

Both operations are taken componentwise when needed. The second is the supplied integral positive Möbius action and is finite on each state. The actual [neutral state transpose](permutation-neutral-state-transpose.md) supplies, for homogeneous \(b\in L_a\),

\[
\begin{aligned}
B\bigl((u_i)_{2h-a-1}v^j,b\bigr)
&=\epsilon(-1)^a\rho(b)_{ji},\\
B\left(\sum_i(v^i)_{2h-a-1}J u_i,b\right)
&=\epsilon\operatorname{Tr}_{H}\bigl(J\rho(\mathsf Eb)\bigr).
\end{aligned}
\tag{3}
\]

The second line retains every descendant \(L_1^{[j]}b\). The mark \(J\) stays in its actual position; no quasiprimary replacement is used.

## Exact weight coefficient

For the literal higher product \(*_h\) of the [primitive source](charged-primitive-state-source.md#finite-product-on-the-selected-grade), define

\[
\begin{aligned}
B_h(z)&=\sum_{s=0}^{h}(-1)^s\binom{h+s}{s}z^s,\\
p_{a,k}&=[z^k](1+z)^{a+h}B_h(z),\\
\beta_a&=p_{h,a-h}.
\end{aligned}
\tag{4}
\]

Coefficients outside the polynomial range are zero. If \(c\) has weight \(a\), \(y\) has weight \(t\), and \([d]\) denotes actual ordinary weight, direct extraction gives

\[
\boxed{(c*_h y)_{[d]}
=p_{a,d-t}\,c_{a+t-d-1}y.}
\tag{5}
\]

In particular \(p_{a,0}=1\), and the output has no weight below \(t\). For
\(\kappa_a^-=\sum_i(v^i)_{2h-a-1}u_i\), the primitive state therefore satisfies

\[
\boxed{
(\theta_h)_{[a]}=\epsilon\beta_a\kappa_a^-,
\qquad
\sum_a\beta_a z^a=z^h(1+z)^{2h}B_h(z),
\qquad h\le a\le4h.}
\tag{6}
\]

Set

\[
\gamma_a=
\begin{cases}
\binom{h-1}{a-h},&h\le a\le2h-1,\\
0,&\text{otherwise}.
\end{cases}
\tag{7}
\]

These are exactly the coefficients in \(K_{ij}=\sum_a\gamma_a(u_i)_{2h-a-1}v^j\). The truncated binomial identity
\(B_h(z)\equiv(1+z)^{-h-1}\pmod{z^{h+1}}\) gives
\(\beta_a=\gamma_a\) for \(h\le a<2h\) and \(\beta_{2h}=0\). The regular range \(2h+1\le a\le4h\) of \(\theta_h\) is still present.

## One internal neutral dual

Choose paired Smith bases of the canonical neutral lattice,

\[
B(e_{a,O},f_{a,P})=\pi^{D_{a,O}}\delta_{OP},
\qquad e_a^O=\pi^{-D_{a,O}}f_{a,O}.
\tag{8}
\]

As in the transpose construction, they can be formed from paired seed tensor bases and cyclic orbit sums. Each \(D_{a,O}\) is the sum of the seed exponents in that orbit. The orbit normalization divides only its length, a divisor of the unit \(m\). Thus both \(e\) and \(f\) are actual lattice bases.

Equations (3) and (6) give the full state expansions

\[
\begin{aligned}
(\theta_h)_{[a]}
&=\beta_a\sum_O\pi^{-D_{a,O}}
\operatorname{Tr}_H\rho(\mathsf Ee_{a,O})\,f_{a,O},\\
K_{ij}
&=\sum_{a,O}\gamma_a\epsilon(-1)^a\pi^{-D_{a,O}}
\rho(e_{a,O})_{ji}\,f_{a,O}.
\end{aligned}
\tag{9}
\]

The explicit top Gram matrices have canceled in the contracted coefficients. The neutral dual in (9) has not canceled.

For \(c\in L_a\), \(b\in L_d\), define the literal adjoint-mode state

\[
\boxed{
Q_{a,t,d}(c,b)
=(-1)^a\sum_{j\ge0}
(L_1^{[j]}c)_{a+d-t-j-1}b\in L_t.}
\tag{10}
\]

It satisfies \(B(c_{a+t-d-1}y,b)=B(y,Q_{a,t,d}(c,b))\). Every nonconformal component is retained.

The [nested opposite reduction](charged-four-top-opposite-reduction.md), specialized to the actual higher-product indices, supplies the following two-field operator:

\[
\boxed{
\begin{aligned}
\mathcal L_{a,t,d}(b,c)
={}&(-1)^t
\sum_{k=0}^{t-h}\sum_{j=0}^{k}\sum_{r\ge0}
(-1)^k\binom{a-h+t-j-1}{k-j}\\
&\quad\cdot
(L_1^{[r]}b)_{d-h+t-k-r-1}
(L_1^{[j]}c)_{a+h-t+k-j-1}\big|_H.
\end{aligned}}
\tag{11}
\]

Here \(t\ge h\), and \(r\le d\) suffices. Its defining pairing is

\[
B\bigl((v^i)_{h+t-d-1}c_{a+h-t-1}u_j,b\bigr)
=B\bigl(v^i,\mathcal L_{a,t,d}(b,c)u_j\bigr).
\tag{12}
\]

The rightmost field in (11) visits charged level \(t-h-k\), namely seed grade \(n+m(t-h-k)\). That whole intermediate grade remains. Formula (11) is not a product with a \(V_n\) projector inserted between its fields. Its entries are integral for integral \(b,c\).

## Complete subtraction before reconstruction

For \(b\in L_d\) and the internal pair \(e=e_{a,O}\), \(f=f_{a,O}\), form the actual scalar numerator

\[
\boxed{
\begin{aligned}
\mathcal N_{a,O;d}(b)
={}&\beta_a\sum_{t=h}^{4h}
\beta_t p_{a,d-t}
\operatorname{Tr}_H\rho(\mathsf Ee)\,
\operatorname{Tr}_H\rho(\mathsf E Q_{a,t,d}(f,b))\\
&-\gamma_a\epsilon(-1)^a
\sum_{t=h}^{a+3h}
p_{a,t-h}p_{h,d-t}
\operatorname{Tr}_H\bigl(\rho(e)\mathcal L_{a,t,d}(b,f)\bigr).
\end{aligned}}
\tag{13}
\]

All coefficients and all displayed actions are integral, so this numerator belongs to \(R\). Its first line retains the two original top traces. Its second contracts the original two top index pairs into the displayed single matrix trace. It introduces no new coevaluation.

The complete pairing identity is

\[
\boxed{
B\bigl((F_h-X_h)_{[d]},b\bigr)
=\sum_{a=h}^{4h}\sum_O
\pi^{-D_{a,O}}\mathcal N_{a,O;d}(b).}
\tag{14}
\]

For the first line of (13), apply (5) to \(F_h=\theta_h*_h\theta_h\), move the first mode by (10), and apply the opposite-Casimir pairing (3) to the second input. Insert only the first expansion in (9). For \(X_h=\sum_{i,j}v^i*_h(K_{ij}*_h u_j)\), the inner weight \(t\) gives the two coefficients \(p_{a,t-h}p_{h,d-t}\) and the indices in (12). The second expansion in (9) then contracts by

\[
\sum_{i,j}\rho(e)_{ji}
B(v^i,\mathcal L(b,f)u_j)
=\operatorname{Tr}_H\bigl(\rho(e)\mathcal L(b,f)\bigr).
\tag{15}
\]

This proves (14), with subtraction before any depth estimate. In particular, \(\rho(\mathsf E Q)\) in the first line remains the action of its literal fused state; it is not replaced by a product of two compressed zero modes.

The output support is \(h\le d\le10h\). The \(X_h\) term is zero for \(d>8h-1\); the remaining regular components of \(F_h\) still belong to the full state. Cancellations between different internal weights are retained in (14), including those for which no same-weight \(K_{ij}\) term exists.

## Exact canonical state cost

Use the paired output basis \(e_{d,\Lambda},f_{d,\Lambda}\) from (8). Nondegeneracy gives the actual state identity

\[
\boxed{
(F_h-X_h)_{[d]}
=\sum_\Lambda\pi^{-D_{d,\Lambda}}f_{d,\Lambda}
\sum_{a,O}\pi^{-D_{a,O}}
\mathcal N_{a,O;d}(e_{d,\Lambda}).}
\tag{16}
\]

This is a finite canonical tensor reconstruction with one internal neutral dual and one output dual. Choose the finite common internal depth
\(L_*=\max_{h\le a\le4h,O}D_{a,O}\), over nonzero grades, and combine

\[
\boxed{
Z_{d,\Lambda}
=\sum_{a,O}\pi^{L_*-D_{a,O}}
\mathcal N_{a,O;d}(e_{d,\Lambda})\in R.}
\tag{17}
\]

Then the complete state has coefficients
\(\pi^{-L_*-D_{d,\Lambda}}Z_{d,\Lambda}\) in the actual basis \(f_{d,\Lambda}\). Its least canonical clearing exponent is therefore exactly

\[
\boxed{
\delta_{\rm can}(F_h-X_h)
=\max_{d,\Lambda}
\bigl(L_*+D_{d,\Lambda}-v_\pi(Z_{d,\Lambda})\bigr)_+.}
\tag{18}
\]

Here \(v_\pi(0)=+\infty\), so exact cancellations are kept. This is the raw cost of the particular state with multiplication numerator (13), not a lower bound on the cost after adding rational full-circle states.

For the prescribed original clearing \(c=\pi^\delta\), the unresolved canonical normalization is precisely

\[
\boxed{
c^2(F_h-X_h)\in L
\iff
v_\pi(Z_{d,\Lambda})
\ge L_*+D_{d,\Lambda}-2\delta
\quad\text{for every }d,\Lambda.}
\tag{19}
\]

The literal magnetic three-sector state premise puts \(c^2(F_h-X_h)\) in its magnetic neutral lattice. It does not prove (19) for the canonical seed tensor lattice. The stronger whole-state opposite reduction also constructs the quartic \(Y_h\) using opposite-only nested products under its expanded three-sector premise, without a charge-two Gram; that remains a magnetic state statement. A selected scalar trace controls one functional of (17), not every output coefficient in (19).

## Lowest component with its actual mark

Taking the least weight in (5), and then using the actual higher-product action and charged commutator, gives the literal state

\[
(F_h-X_h)_{[h]}
=\sum_{i,j}(v^i)_{h-1}(v^j)_{h-1}
\bigl((u_i)_{h-1}u_j\bigr).
\tag{20}
\]

Retain the original charge-two top-loop matrix

\[
(\mathcal T_h)_{ki}
=\epsilon\operatorname{Tr}_{P^2_h}
(u_i)_{h-1}(v^k)_{h-1}.
\tag{21}
\]

There is an exact top-vector identity

\[
\sum_j(v^j)_{h-1}\bigl((u_i)_{h-1}u_j\bigr)
=\mathcal T_hu_i.
\tag{22}
\]

To prove it, pair the left side with \(v^k\). Move the original primary \(v^j\) across the form, and use the actual top skew relation
\((v^j)_{h-1}v^k=\epsilon(v^k)_{h-1}v^j\). The two signs cancel, leaving
\(\sum_jB((v^k)_{h-1}v^j,(u_i)_{h-1}u_j)\).
Cycling the two maps in (21) through \(P^+_h\) gives exactly this scalar. No dual basis in \(P^2_h\) is inserted.

Consequently

\[
\boxed{
(F_h-X_h)_{[h]}
=\sum_i(v^i)_{h-1}(\mathcal T_hu_i),\qquad
B\bigl((F_h-X_h)_{[h]},b\bigr)
=\epsilon\operatorname{Tr}_H
\bigl(\mathcal T_h\rho(\mathsf Eb)\bigr).}
\tag{23}
\]

In particular its canonical state reconstruction is

\[
\boxed{
(F_h-X_h)_{[h]}
=\epsilon\sum_\Lambda\pi^{-D_{h,\Lambda}}
\operatorname{Tr}_H
\bigl(\mathcal T_h\rho(\mathsf Ee_{h,\Lambda})\bigr)
f_{h,\Lambda}.}
\tag{24}
\]

This removes the explicit internal neutral dual at the boundary. The actual mark \(\mathcal T_h\) retains its original conductor and every charge-two top return; it is not replaced by its trace. Higher components still require (16).

## Complete reflected and reoriented numerator

The physical reflection \(r_0\) preserves \(L\) and its form. Hence the numerator for \((1-r_0)(F_h-X_h)\) is obtained before reconstruction by

\[
\boxed{
Z^-_{d,\Lambda}
=\sum_{a,O}\pi^{L_*-D_{a,O}}
\mathcal N_{a,O;d}(e_{d,\Lambda}-r_0e_{d,\Lambda}).}
\tag{25}
\]

This retains the complete reflection cancellation instead of estimating two states separately.

Now fix the actual finite tensor reduction and orientation procedure, including every nonprimary output and singular correction. As in the [integral correction matrix](permutation-neutral-state-transpose.md), applying that procedure to the integral basis states gives a literal finite matrix

\[
\mathcal R(f_{d,\Lambda})
=\sum_P R_{P,d\Lambda}u_P,\qquad R_{P,d\Lambda}\in R,
\tag{26}
\]

where the \(u_P\) are an actual integral output basis. This is the matrix of the chosen state construction, not a matrix chosen only to reproduce an endpoint action. Put
\(D_*=\max_{d,\Lambda}D_{d,\Lambda}\) over the finite input support and \(B_*=L_*+D_*\). First reconstruct the complete \(F_h-X_h\) numerator, then apply (26) and collect:

\[
\boxed{
\begin{aligned}
W_P
&=\sum_{d,\Lambda}
\pi^{D_*-D_{d,\Lambda}}
R_{P,d\Lambda}Z_{d,\Lambda}\\
&=\sum_{d,\Lambda,a,O}
\pi^{B_*-D_{d,\Lambda}-D_{a,O}}
R_{P,d\Lambda}
\mathcal N_{a,O;d}(e_{d,\Lambda}),\\
\mathcal R(F_h-X_h)&=\pi^{-B_*}\sum_P W_Pu_P.
\end{aligned}}
\tag{27}
\]

Every sum is formed before taking a valuation. Thus the exact canonical cost of this literal returned state is
\(\max_P(B_*-v_\pi(W_P))_+\).
Use \(Z^-\) instead when the declared input of \(\mathcal R\) is the separately formed reflection difference; if reflection is already included in (26), it is not applied a second time.

The [reflection-circle identity](charged-reflection-circle-source.md) specifies an essential part of (26). For a Fourier label \(a\) of charge \(r\ne0\), let \(r'=m-r\), \(a'=r_0a\), \(b'=r_0b\), \(A=\operatorname{wt}a\), and \(\eta=2r/m-1\). Its same-\(g\) expression is

\[
\begin{aligned}
r_0\mathsf B^g_{r,q}(a,b)
={}&\sum_{k=0}^{q}\binom\eta k
\mathsf B^g_{r',q-k}(a',b')\\
&+\sum_{k\ge q+1,j\ge0}
\binom\eta k\binom{A-r/m}{j}
a'_{j+k-q-1}b'.
\end{aligned}
\tag{28}
\]

The second line is a finite actual singular-state return and introduces no inverse pairing. It need not vanish; for \(q=0\), its leading coefficient \(\eta\) is a dyadic unit. It must occur in the actual matrix \(R_{P,d\Lambda}\) before (27) is evaluated. Keeping only the paired circles and their lower-seed endpoints would compute a different numerator.

The same [all-index state compiler](charged-reflection-circle-source.md#state-source-for-every-original-mode-block) gives literal neutral labels for every original two-mode block and the complete exterior correction. Its bilinear pieces use (3); complete products use the same combined reconstruction. This preserves the original two top coevaluations and does not identify an old scalar trace conductor with a canonical state conductor.

At the prescribed normalization, \(c^2\mathcal R(F_h-X_h)\) is integral exactly when
\(v_\pi(W_P)\ge B_*-2\delta\) for every \(P\); it lies in \(\pi L\) when these bounds improve by one. A weaker conclusion modulo full circles requires an additional actual circle witness. Neither these numerator divisibilities nor that witness follows from the selected trace identity or endpoint conditions alone.

The new finite checks cover (5), the coefficient comparison following (7), and the specialization and retained intermediate grade of (11). The transpose and nested opposite identities are used as their authors' supplied results. The new marked boundary identity is derived above. No unchanged result or VOA-family divisibility was reaudited.
