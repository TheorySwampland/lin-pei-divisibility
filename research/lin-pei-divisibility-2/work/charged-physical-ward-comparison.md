# Charged physical Ward comparison

Author derivation, 2026-10-27, batch 45, continuing from synchronized `3e3b2d6`. The [entry](../ENTRY.md) and current next step were read in full. The two physical-square states and the primitive Ward remainder admit a common finite neutral coefficient table. The opposite physical square has a single-trace numerator with its reflected inner state. The primitive quartic has two different contractions, one a product of traces and one a single trace. Both retain every raised charged intermediate grade.

The resulting four-row comparison is an integer unimodular change of actual state coordinates. It isolates the complete primitive witness and two explicit physical comparison rows without identifying their actions with their states. The complete dyadic source is obtained by retaining the original placement of each row and adjoining all original positive-level, exterior, vacuum, and marked records. No cancellation of that complete augmented source is proved.

## Common finite coefficient

Use the actual magnetic extension, neutral reflection, and original top coevaluation

\[
h=nm,\quad N=2h,\quad p=N-1,\quad
\epsilon=(-1)^h,\quad H=P^+_h,\quad
\sum_i u_i\otimes v^i,\quad B(u_i,v^j)=\delta_{ij}.
\tag{1}
\]

The actual top states have weight \(h\), and every nonzero charge starts at that weight. The unit permutation length satisfies \(m>\max(2n,3)\). Let \(r=\sigma|_U\), and retain the supplied canonical seed tensor order \(L=(S^{\otimes m})^{C_m}\).

The [neutral reconstruction](charged-neutral-source-reconstruction.md#exact-weight-coefficient) gives integer coefficients

\[
\begin{aligned}
B_h(z)&=\sum_{j=0}^{h}(-1)^j\binom{h+j}{j}z^j,\\
p_{a,k}&=[z^k](1+z)^{a+h}B_h(z),\\
\mathsf b_a&=p_{h,a-h},\\
\nu_a&=\mathbf1_{1\le a\le p}\binom pa,\\
\gamma_a&=\mathbf1_{h\le a\le p}\binom{h-1}{a-h}.
\end{aligned}
\tag{2}
\]

Out-of-range polynomial coefficients are zero. For homogeneous inputs of weights \(a,t\),

\[
(x*_h y)_{[d]}=p_{a,d-t}\,x_{a+t-d-1}y.
\tag{3}
\]

Put \(C_a=\epsilon\sum_i(v^i)_{N-a-1}u_i\). Then the unshortened physical and primitive inputs are

\[
\Phi=\sum_a\nu_aC_a,\qquad
\theta_h=\sum_a\mathsf b_aC_a.
\tag{4}
\]

Here \(\mathsf b_a\) is the coefficient called \(\beta_a\) in the neutral reconstruction. In particular, \(\nu\) and \(\mathsf b\) are different full coefficient sequences. The regular components of \(\theta_h\) through weight \(4h\) remain in (4).

Choose the actual paired neutral bases

\[
B(e_{a,O},f_{a,P})=\pi^{D_{a,O}}\delta_{OP},
\qquad 0\le a\le4h,
\tag{5}
\]

including the vacuum basis in weight zero. Write

\[
\rho(w)=o_{\rm tw}(w)|_H,\qquad
\mathsf Ew=\sum_{j\ge0}E^{(j)}w,\qquad E^{(j)}=L_1^j/j!.
\tag{6}
\]

All sums in (6) are finite on a state. The actual opposite-product transpose gives the two distinct coefficient rules

\[
\begin{aligned}
B((u_i)_{N-a-1}v^j,e)&=\epsilon(-1)^a\rho(e)_{ji},\\
B((v^j)_{N-a-1}u_i,e)&=\epsilon\rho(\mathsf Ee)_{ji}.
\end{aligned}
\tag{7}
\]

The first rule, after neutral reflection, uses \(\rho(re)\). The second uses the full positive Möbius transform \(\rho(\mathsf Ee)\). These matrices are not identified.

## Full neutral return

For \(w\in U_a\), \(b\in U_d\), and
\(d=2h+a-r-s-2\), retain the explicit two-neutral-field return from [the opposite reduction](charged-four-top-opposite-reduction.md#neutral-coefficient-of-a-nested-output):

\[
\begin{aligned}
\Lambda_{r,s}^{a,d}(b,w)
={}&(-1)^{h+d+r+1}
\sum_{k=0}^{a-s-1}\sum_{j=0}^{\min(k,a)}\sum_{q=0}^{d}
(-1)^k\binom{2a-s-j-2}{k-j}\\
&\quad\cdot
(E^{(q)}b)_{2d-2h+r-k-q}
(E^{(j)}w)_{s+k-j}\big|_H.
\end{aligned}
\tag{8}
\]

Its actual pairing is

\[
B\bigl(v_r(w_su),b\bigr)
=B\bigl(v,\Lambda_{r,s}^{a,d}(b,w)u\bigr).
\tag{9}
\]

There is no projection to \(H\) between the two modes in (8). The rightmost mode visits charged weight \(h+a-s-k-1\); every such grade is retained. Empty sums and divided positive translates below weight zero contribute zero.

The first and third lines of the physical opposite crossing have the other order \(v_r u_s w\). Combining the actual [opposite reordering](charged-four-top-opposite-reduction.md#opposite-reordering) with adjointness of divided translation gives a second explicit return:

\[
\boxed{
\begin{aligned}
\Pi_{r,s}^{a,d}(b,w)
={}&\sum_{k=0}^{a-s-1}\sum_{j=0}^{k}
(-1)^{s+k+1}\binom rj\\
&\quad\cdot
\Lambda_{r-j,s+k}^{a,d-k+j}
\bigl(E^{(k-j)}b,w\bigr),\\
B(v_ru_sw,b)&=B(v,\Pi_{r,s}^{a,d}(b,w)u).
\end{aligned}}
\tag{10}
\]

The equality moves a divided translation only from a final neutral state to its paired neutral output. It introduces neither a charged translation lattice nor a top projection. Formula (10), including its indices and output weight \(d-k+j\), is the first new return used below.

For later use define the actual adjoint-mode state

\[
Q_{a,t,d}(w,b)
=(-1)^a\sum_{j\ge0}
(E^{(j)}w)_{a+d-t-j-1}b\in U_t.
\tag{11}
\]

It satisfies \(B(w_{a+t-d-1}y,b)=B(y,Q_{a,t,d}(w,b))\).

## Physical square numerator

Retain the literal states from [the selected-square comparison](charged-selected-square-state.md):

\[
F_0=(r\Phi)*_h\Phi,\qquad
F_-=(\sigma\Theta_2)*_h\Theta_2.
\tag{12}
\]

Their actions are respectively \(T_0^2\) on \(U_h\) and \(T_-^2\) on \(P^-_h\). Every use below of (12) is a state calculation.

For \(e=e_{a,O}\), \(f=f_{a,O}\), define

\[
\boxed{
\mathcal N^0_{a,O;d}(b)
=\nu_a\sum_{t=1}^{p}\nu_t p_{a,d-t}
\operatorname{Tr}_H\rho(\mathsf Ee)\,
\operatorname{Tr}_H\rho\bigl(\mathsf E Q_{a,t,d}(rf,b)\bigr).}
\tag{13}
\]

Expansion of the first Casimir by (5) and (7), followed by (11) for its mode, proves

\[
B((F_0)_{[d]},b)
=\sum_{a,O}\pi^{-D_{a,O}}\mathcal N^0_{a,O;d}(b).
\tag{14}
\]

Reflection is on the actual first fused input \(f\) in (13). Moving it to a top matrix without its actual adjoint is not part of this identity.

The opposite square has a different contraction. Put

\[
d_\ell=N-\ell-1,\qquad q_a=N-a-1,
\qquad 0\le\ell,t<h.
\tag{15}
\]

For the actual higher-product range \(-2h-1\le k\le d_\ell-1\), with \(d=d_\ell+d_t-k-1\), define the following full endomorphism of \(H\), linear in \(b,w\):

\[
\boxed{
\begin{aligned}
\mathcal B_{\ell,t,k}^{a,d}(b,w)
={}&\sum_{j=0}^{\ell}(-1)^j\binom\ell j
\Bigl[
\mathbf1_{a=N-k-j-1}\Pi_{\ell-j,t}^{a,d}(b,w)\\
&+\binom{k+j}{q_a}
\Lambda_{\ell-j,k+j+t-q_a}^{a,d}(b,w)\\
&-(-1)^\ell\mathbf1_{a=N-j-1}
\Pi_{\ell+k-j,t}^{a,d}(b,w)\\
&-(-1)^\ell\binom j{q_a}
\Lambda_{\ell+k-j,j+t-q_a}^{a,d}(b,w)
\Bigr].
\end{aligned}}
\tag{16}
\]

The two binomial terms are set to zero unless \(0\le q_a\le N-1\); otherwise the usual integral generalized-binomial convention applies. A term with a false indicator is zero before its return operator is evaluated.

Let \(\mathcal N_{\ell,t,k}\) denote the four-term actual neutral state in [the finite neutral crossing](charged-selected-square-state.md#finite-neutral-crossing). Equations (7), (9), and (10) give the new coefficient identity

\[
\boxed{
B(\mathcal N_{\ell,t,k},b)
=\sum_{a=0}^{4h}\sum_O
\pi^{-D_{a,O}}\epsilon(-1)^a
\operatorname{Tr}_H
\left(\rho(re_{a,O})\mathcal B_{\ell,t,k}^{a,d}(b,f_{a,O})\right).}
\tag{17}
\]

In the first crossing term the reflected inner state has weight \(N-k-j-1\); in the third it has weight \(N-j-1\). These give the two indicators in (16). In the other terms its mode is \(q_a\), giving the two binomial coefficients. Its coefficient in (7) is \(\epsilon(-1)^a\rho(re)_{ji}\). The outside pairing gives the \((i,j)\)-entry of \(\Pi\) or \(\Lambda\), so the original two top coevaluations contract to exactly the single trace in (17).

Taking the actual weight coefficient in the full higher product makes its outer coefficient particularly simple:

\[
\boxed{
(F_-)_{[d]}
=\sum_{\ell,t=0}^{h-1}
\binom p\ell\binom pt\,
p_{d_\ell,d-d_t}
\mathcal N_{\ell,t,d_\ell+d_t-d-1}.}
\tag{18}
\]

Thus define the explicit numerator

\[
\boxed{
\begin{aligned}
\mathcal N^-_{a,O;d}(b)
={}&\epsilon(-1)^a
\sum_{\ell,t=0}^{h-1}\binom p\ell\binom pt\,
p_{d_\ell,d-d_t}\\
&\quad\cdot
\operatorname{Tr}_H\left(
\rho(re)\mathcal B_{\ell,t,d_\ell+d_t-d-1}^{a,d}(b,f)
\right).
\end{aligned}}
\tag{19}
\]

Then \(B((F_-)_{[d]},b)=\sum_{a,O}\pi^{-D_{a,O}}\mathcal N^-_{a,O;d}(b)\). Formulas (16)–(19) retain the entire raised-state correction. In particular, replacing \(\Lambda\) or \(\Pi\) by a product of compressed zero modes changes this numerator. The physical row uses neutral states through weight \(6h-2\), with inner neutral weight at most \(4h\).

## Primitive quartic numerator

Set

\[
W=F_h-X_h,\qquad Y=Y_h^{\rm opp}=Y_h,
\tag{20}
\]

where the second equality is the full [opposite-only state reduction](charged-four-top-opposite-reduction.md#four-top-state). The supplied complete numerator of \(W\), in the notation above, is

\[
\begin{aligned}
\mathcal N^W_{a,O;d}(b)
={}&\mathsf b_a\sum_{t=h}^{4h}\mathsf b_t p_{a,d-t}
\operatorname{Tr}\rho(\mathsf Ee)\,
\operatorname{Tr}\rho(\mathsf E Q_{a,t,d}(f,b))\\
&-\gamma_a\epsilon(-1)^a
\sum_{t=h}^{a+3h}p_{a,t-h}p_{h,d-t}\,
\operatorname{Tr}\left(
\rho(e)\Lambda_{h+t-d-1,a+h-t-1}^{a,d}(b,f)
\right).
\end{aligned}
\tag{21}
\]

The subtraction in (21) is the actual state \(F_h-X_h\), made before reconstruction or valuation. It is not the statement that this state equals \(Y_h\).

For the full \(Y_h\), two ordered four-top words have different coefficient contractions. For the words occurring in its finite opposite reduction, \(t\ge-2h-1\). With \(d=4h-r-t-s-3\), define

\[
\begin{aligned}
\mathcal U_{r,t,s}^{a,d}(b;e,f)
={}&\mathbf1_{a=N-t-1}
\operatorname{Tr}\rho(\mathsf Ee)\,
\operatorname{Tr}\Pi_{r,s}^{a,d}(b,f)\\
&+\binom t{q_a}
\operatorname{Tr}\left(
\rho(\mathsf Ee)\Lambda_{r,t+s-q_a}^{a,d}(b,f)
\right),\\[1mm]
\mathcal V_{r,t,s}^{a,d}(b;e,f)
={}&\mathbf1_{a=N-t-1}
\operatorname{Tr}\left(
\rho(\mathsf Ee)\Pi_{r,s}^{a,d}(b,f)
\right)\\
&+\binom t{q_a}
\operatorname{Tr}\rho(\mathsf Ee)\,
\operatorname{Tr}\Lambda_{r,t+s-q_a}^{a,d}(b,f).
\end{aligned}
\tag{22}
\]

Again the binomial term is absent unless \(0\le q_a\le N-1\). Applying the actual opposite reordering to each word, then (7), (9), and (10), proves

\[
\boxed{
\begin{aligned}
\sum_{i,j}B\bigl((v^i)_r(v^j)_t(u_i)_su_j,b\bigr)
&=\epsilon\sum_{a,O}\pi^{-D_{a,O}}
\mathcal U_{r,t,s}^{a,d}(b;e,f),\\
\sum_{i,j}B\bigl((v^j)_r(v^i)_t(u_i)_su_j,b\bigr)
&=\epsilon\sum_{a,O}\pi^{-D_{a,O}}
\mathcal V_{r,t,s}^{a,d}(b;e,f).
\end{aligned}}
\tag{23}
\]

For the first ordering, its unreordered inner state is \(\sum_j(v^j)_tu_j\), while the outside coevaluation is separately summed over \(i\); this gives the product of traces in \(\mathcal U\). Its commutator term crosses the two indices and gives the single trace. For the second ordering these two contractions exchange their roles. This proves (22)–(23), including the distinct index placements; trace cyclicity is not used to interchange the two contractions.

For \(h\le A,B\le4h\), put

\[
\ell_A=N-A-1,\qquad s_B=N-B-1,\qquad
k=A+B-d-1.
\tag{24}
\]

The finite four-top iterate now gives the explicit complete numerator

\[
\boxed{
\begin{aligned}
\mathcal N^Y_{a,O;d}(b)
={}&\epsilon\sum_{A,B=h}^{4h}
\mathsf b_A\mathsf b_Bp_{A,d-B}
\Bigg[
\sum_{j=0}^{d-A}(-1)^j\binom{\ell_A}{j}
\mathcal U_{\ell_A-j,k+j,s_B}^{a,d}(b;e,f)\\
&\hspace{19mm}
-(-1)^{\ell_A}\sum_{j=0}^{B-1}(-1)^j\binom{\ell_A}{j}
\mathcal V_{\ell_A+k-j,j,s_B}^{a,d}(b;e,f)
\Bigg].
\end{aligned}}
\tag{25}
\]

A negative upper limit denotes an empty sum. The first cutoff is \(B-k-1=d-A\), and the second is \(B-1\), exactly the charged-gap cutoffs in the supplied opposite reduction. Hence

\[
B(Y_{[d]},b)
=\sum_{a=0}^{4h}\sum_O\pi^{-D_{a,O}}
\mathcal N^Y_{a,O;d}(b).
\tag{26}
\]

All regular coefficients of the two inner higher products are still in \(\mathsf b_A\mathsf b_B\). The output support is \(h\le d\le10h\), and the raised charged paths can reach weight \(7h\), as in the actual opposite reduction. Formula (25) uses its state equality, rather than replacing \(Y_h\) by \(F_h-X_h\) on a selected grade.

## Exact four-row comparison

Define three actual neutral states by their now-explicit finite coefficient tables:

\[
\begin{aligned}
\mathfrak S&=W-Y=F_h-X_h-Y_h,\\
R_0&=F_0-W,\\
R_-&=F_--Y.
\end{aligned}
\tag{27}
\]

Their internal numerators, before any output reconstruction, are respectively

\[
\boxed{
\mathcal N^{\mathfrak S}=\mathcal N^W-\mathcal N^Y,
\qquad
\mathcal N^{R_0}=\mathcal N^0-\mathcal N^W,
\qquad
\mathcal N^{R_-}=\mathcal N^--\mathcal N^Y.}
\tag{28}
\]

Equations (13), (16), (19), (21), (22), and (25) specify every coefficient on the right. In particular, (28) is a computation of the comparison outputs, not a condition that they should vanish.

The complete actual state relation is

\[
\boxed{
\begin{pmatrix}\mathfrak S\\R_0\\R_-\\Y\end{pmatrix}
=
\begin{pmatrix}
0&0&1&-1\\
1&0&-1&0\\
0&1&0&-1\\
0&0&0&1
\end{pmatrix}
\begin{pmatrix}F_0\\F_-\\W\\Y\end{pmatrix},
\qquad
\begin{aligned}
F_0&=\mathfrak S+R_0+Y,\\
F_-&=R_-+Y,\\
W&=\mathfrak S+Y.
\end{aligned}}
\tag{29}
\]

The displayed integer matrix has determinant one, and its inverse is given on the right together with the unchanged last row. Thus (29) is an integral change of coordinates of the whole four-state tuple. The same matrix acts on every homogeneous output, every contracted internal numerator, and every parameter coefficient. No selected zero-mode identity is used to establish it.

The primitive state \(\mathfrak S\) has its full integer [associator](charged-higher-associator-source.md) and [commutator](charged-higher-commutator-source.md) source. Those witnesses are retained as the first row of (29). Their magnetic circle membership does not identify the other three rows, or make the first row a physical tensor circle.

There is also a direct state comparison with the physical Borcherds correction. Let

\[
\mathfrak Q_h(a,b)=a*_h b-b*_h a-\{a,b\}_0
\]

be the supplied actual higher-product commutator defect, extended componentwise. The exact physical anti-state is therefore

\[
\boxed{
\begin{aligned}
F_0-rF_0
&=(1-r)(\mathfrak S+R_0+Y),\\
\mathfrak J_\Phi
&=(1-r)(\mathfrak S+R_0+Y)
-\mathfrak Q_h(r\Phi,\Phi).
\end{aligned}}
\tag{30}
\]

The second equality is literal in the state space. The last defect must be retained in a source calculation even though its higher-Zhu action vanishes on the specified magnetic grades. This supplies the complete state row behind the marked \(\mathfrak J_\Phi\) action; it does not divide its translation correction by two.

## Common canonical output

For each of the four rows \(\bullet\in\{0,-,W,Y\}\), (14), (19), (21), and (26) give the same actual reconstruction rule:

\[
\boxed{
(F^\bullet)_{[d]}
=\sum_\Lambda\pi^{-D_{d,\Lambda}}f_{d,\Lambda}
\sum_{a=0}^{4h}\sum_O
\pi^{-D_{a,O}}\mathcal N^\bullet_{a,O;d}(e_{d,\Lambda}).}
\tag{31}
\]

Here \(F^W=W\), \(F^Y=Y\), and the support is contained in \(1\le d\le10h\). This is equality of actual states because it determines their pairing with every basis vector in every output weight. It is not reconstruction from one selected trace or one module action.

Choose a common finite internal depth

\[
L_* =\max_{0\le a\le4h,O}D_{a,O},
\qquad
Z^\bullet_{d,\Lambda}
=\sum_{a,O}\pi^{L_*-D_{a,O}}
\mathcal N^\bullet_{a,O;d}(e_{d,\Lambda}).
\tag{32}
\]

Every entry \(Z^\bullet\) is integral under the canonical neutral-action premise. Apply the integer matrix in (29) to these four entries before taking a valuation. It gives exactly
\(Z^{\mathfrak S},Z^{R_0},Z^{R_-},Z^Y\), with all cancellations among internal weights and coevaluation indices retained.

For the complete four-row tuple, its exact raw canonical clearing exponent is

\[
\boxed{
\delta_{\rm can}
=\max_{\bullet,d,\Lambda}
\left(L_*+D_{d,\Lambda}-v_\pi(Z^\bullet_{d,\Lambda})\right)_+.}
\tag{33}
\]

The maximum is unchanged by (29), because that matrix and its inverse are integral. This assertion concerns the augmented four-state tuple. Adjoining the primitive comparison rows \(W,Y\) to the two physical states is additional state data; their canonical cost is not inferred from a bound for the two selected physical operators.

Under the literal finite three-sector state premise, with neutral reflection and the expanded ranges of the opposite reduction, every displayed state has its original two-dual clearing \(c^2\). The outer states use neutral weights through \(10h\), inner neutral weights through \(4h\), and charged weights through \(7h\). This gives magnetic state integrality without a charge-two Gram or a third coevaluation. To use that same \(c^2\) in the canonical tensor order, the exact remaining test is

\[
v_\pi(Z^\bullet_{d,\Lambda})
\ge L_*+D_{d,\Lambda}-2v_\pi(c)
\quad\text{for every retained row and output.}
\tag{34}
\]

Neither selected matrix integrality nor an uninserted scalar cancellation proves these coefficient inequalities. A weaker statement modulo actual circles requires its own explicit circle columns.

## Complete dyadic placement

The two appearances of \(Y\) in (29) have different physical placements. Keep the actual functionals

\[
\tau_0(s)=\operatorname{Tr}_{U_h}o(s),\qquad
\tau_-(s)=\operatorname{Tr}_{P^-_h}o(s),\qquad
\tau_r(s)=\operatorname{Tr}_{U_h}r\,o(s).
\tag{35}
\]

Then the exact physical square and primitive Ward placements are

\[
\boxed{
\begin{aligned}
\mathcal Q_{\rm sel}
&=\tau_0(\mathfrak S+R_0)
 +\tau_-(R_-)+(\tau_0+\tau_-)(Y),\\
P_W&=\tau_r(X_h+\mathfrak S+Y).
\end{aligned}}
\tag{36}
\]

In particular, \((\tau_0+\tau_-)(Y)\) has not become \(2\tau_0(Y)\), and the primitive external reflection in \(\tau_r\) remains. The state identity (29) does not identify those modules or their marks.

All positive partners can be retained explicitly. Let \(\mathsf L_{a,i}(v,u)\) be the actual state compiler of [every original two-mode block](charged-reflection-circle-source.md#state-source-for-every-original-mode-block), and put

\[
\begin{aligned}
G_a={}&\mathbf1_{a\le N}\sum_{i=0}^{N}
\mathsf L_{a,i}(\mathcal R_{N-a,N-i})
-\mathsf L_{a,0}(\mathcal R_{2N-a,0}),
\qquad 0\le a\le2N,\\
\tau_a^\beta(s)&=\operatorname{Tr}_{A_a}\beta_a o(s)\iota_a,
\qquad
\tau_a^\alpha(s)=\operatorname{Tr}_{A_a}\alpha_a o(s)\iota_a.
\end{aligned}
\tag{37}
\]

Here \(\alpha_a,\beta_a\) are the original necklace maps. The weighted compiler in the first line means the full original matrix-index sum. Its coefficient \(\mathcal R\) contains the other original top coevaluation. The two summands retain exactly the extractions \([x^Ny^N]\) and \([x^{2N}y^0]\), including their endpoints.

At a common valid selected clearing \(c\), the complete dyadic target is therefore

\[
\boxed{
\begin{aligned}
\operatorname{Tr}\mathsf M_c+2\mathsf S_c
={}&c^2\Bigl[
\tau_0(\mathfrak S+R_0)
+\tau_-(R_-)+(\tau_0+\tau_-)(Y)
-\epsilon\sum_{a=0}^{2N}\tau_a^\beta(G_a)\Bigr]\\
&+2\Bigl[c^2\Omega+e_2(cT_{\rm sel})
+\epsilon c^2\sum_{a=0}^{2N}\tau_a^\alpha(G_a)\Bigr].
\end{aligned}}
\tag{38}
\]

The exact unreduced source also retains \((cV)^2+2c^2Vq\), as in the original [complete selected identity](charged-relative-norm-return.md#selected-conductor). Their accepted divisibility removes them only from its displayed modulo-four scalar statement. The original exterior contribution \(\Omega\), the actual \(e_2\), all \(G_a\), and their source records are unchanged by (29).

Equation (38) uses the supplied action of the actual compiler only to evaluate its prescribed original operator record. It does not assert a state equality between that compiler and another tensor lift of the original path. When both lifts are present, their actual labelled difference must remain as an additional comparison row. Applying (29) to the square rows and the identity to this difference row preserves that distinction.

Likewise, every moved reflection-invariant neutral mode \(D\) has its actual marked transport record

\[
\operatorname{Tr}_{A_b}(\beta_bDL\iota_b)
-\operatorname{Tr}_{A_a}(\beta_aLD\iota_a)
=2\operatorname{Tr}_{A_b}(H_DL\iota_b),
\tag{39}
\]

with the full Borcherds raised-state correction attached to the input return. The coefficient formulas above do not make such a mark move. If a downstream circle reduction makes one, (39) and the [full mode correction](charged-primitive-mode-cocycle.md#full-borcherds-correction) supply its additional first and secondary rows. Setting the raised correction to zero already violates the actual conformal-vector commutator, so it is not an optional source simplification.

## Complete paired state comparison

The simultaneous [paired source tuple](charged-paired-source-tuple.md) supplies the actual divided-square source \(q\), its full circle-containing and singular outputs \(q_C,q_J\), and two neutral state outputs

\[
\mathsf Q_h(q)=\sum_{i=0}^{N}s_{h,i}*_h s_{h,N-i},
\qquad
\mathsf Q_N(q)=-s_{N,0}*_N s_{N,0},
\qquad
s_{g,i}=\epsilon\sum_j\mathsf L_{g,i}(v^j,u_j).
\tag{40}
\]

These state rows can be included in the same explicit coefficient reconstruction. To give their actual coefficients, put

\[
\begin{aligned}
\phi_{g,s}(z)
&=(1+z)^g\sum_{j=0}^{g-s}(-1)^j
\binom{g+s+j}{j}z^{-g-s-j-1},\quad 1\le s\le g,\\
K_g^\star(z)
&=\sum_{j=0}^{g}(-1)^j\binom{g+j}{j}
(1+z)^{h+g}z^{-g-j-1}.
\end{aligned}
\tag{41}
\]

For \(b_0=g-h-i\), the literal two ordered kernels of the compiler are

\[
\boxed{
(K^-_{g,i},K^+_{g,i})=
\begin{cases}
((1+z)^h\phi_{g,b_0}(z),0),&b_0>0,\\
(K_g^\star(z),0),&b_0=0,\\
((1+z)^{h+s-1},\ \mathbf1_{s\le g}(1+z)^h\phi_{g,s}(z)),
&b_0=-s<0.
\end{cases}}
\tag{42}
\]

An absent second kernel is zero before evaluating \(\phi\). Thus
\(\mathsf L_{g,i}(v,u)=\operatorname{Res}K^-_{g,i}Y(v,z)u+\operatorname{Res}K^+_{g,i}Y(u,z)v\) as an actual state identity. In the last case, the full polynomial may be used: modes at least \(N\) annihilate the opposite top product. Formula (42) is obtained by substituting the actual cross-level state kernel and the finite singular sum in the compiler, not from its action formula.

Set

\[
\begin{aligned}
k^\pm_{g,i;a}&=[z^{N-a-1}]K^\pm_{g,i}(z),\\
\mu_{g,i;a}(e)
&=k^-_{g,i;a}\operatorname{Tr}\rho(\mathsf Ee)
+(-1)^a k^+_{g,i;a}\operatorname{Tr}\rho(e),\\
p^{[g]}_{a,k}
&=[z^k](1+z)^{a+g}
\sum_{j=0}^{g}(-1)^j\binom{g+j}{j}z^j.
\end{aligned}
\tag{43}
\]

Equation (7) gives \(B((s_{g,i})_{[a]},e)=\mu_{g,i;a}(e)\), and \(p^{[h]}=p\). Consequently the complete two state rows in (40) have explicit numerators

\[
\boxed{
\begin{aligned}
\mathcal N^{Q_h}_{a,O;d}(b)
={}&\sum_{i=0}^{N}\sum_{t=0}^{4h}
p^{[h]}_{a,d-t}\,
\mu_{h,i;a}(e)\,
\mu_{h,N-i;t}\bigl(Q_{a,t,d}(f,b)\bigr),\\
\mathcal N^{Q_N}_{a,O;d}(b)
={}&-\sum_{t=0}^{6h}
p^{[N]}_{a,d-t}\,
\mu_{N,0;a}(e)\,
\mu_{N,0;t}\bigl(Q_{a,t,d}(f,b)\bigr).
\end{aligned}}
\tag{44}
\]

The first formula is zero for \(a>4h\), the second for \(a>6h\). Pairing and reconstruction proceed exactly as in (31). These are actual state coefficients for all original positive levels in the first extraction and the complete level-zero second endpoint. The output bounds are \(10h\) and \(16h\), respectively. Vacuum inputs and outputs are included.

Now form the actual additional comparison states

\[
\Delta_h=\mathsf Q_h(q)-F_0,
\qquad
\Delta_N=\mathsf Q_N(q)-F_-.
\tag{45}
\]

Their numerators are \(\mathcal N^{Q_h}-\mathcal N^0\) and \(\mathcal N^{Q_N}-\mathcal N^-\). Together with (29), they give an integer unimodular six-row change, whose inverse is the explicit state relation

\[
\boxed{
\begin{aligned}
\mathsf Q_h(q)&=\Delta_h+\mathfrak S+R_0+Y,\\
\mathsf Q_N(q)&=\Delta_N+R_-+Y,\\
F_0&=\mathfrak S+R_0+Y,\qquad F_-=R_-+Y,\\
W&=\mathfrak S+Y.
\end{aligned}}
\tag{46}
\]

The last row \(Y\) is unchanged. This is the direct actual-state comparison between both complete paired-source outputs, both physical squares, and the primitive Ward source. It keeps the two computed lift corrections instead of replacing either paired-source state by a selected-action representative.

Let \(\tau_{r,a}(s)=\operatorname{Tr}_{U_a}r\,o(s)\), and retain the actual marked exterior evaluator \(\mathsf T\) of the paired source. Its entire source evaluation becomes

\[
\boxed{
\begin{aligned}
\frac{E_0}{m}
={}&\tau_{r,h}(\Delta_h+\mathfrak S+R_0+Y)
+\tau_{r,N}(\Delta_N+R_-+Y)\\
&+\mathsf T(q_C)+\mathsf T(q_J)+2\mathsf T(q).
\end{aligned}}
\tag{47}
\]

The actual finite tuple for this presentation is therefore

\[
\boxed{(\Delta_h,\Delta_N,\mathfrak S,R_0,R_-,Y; q_C,q_J,q),}
\tag{48}
\]

with the fixed rows in (47), together with the old source records and the physical rows in (38). In particular, \(\tau_{r,N}\) on the second line of (46) is not changed into \(\tau_-\). The six-row change transforms the old linear evaluation rows by its inverse; it does not assign a new physical mark to a state. Every mixed singular and quadratic singular term in \(q_C,q_J\), and every original positive partner in \(q\), stays in (48).

For the six fused states, the common reconstruction uses internal neutral weights \(0,\ldots,6h\) and output weights \(0,\ldots,16h\). Equations (32)–(34) apply with these enlarged ranges. The paired rows \(q_C,q_J,q\) retain their own actual tensor coefficients and state-order comparison from the paired-source construction. A sufficient common three-sector state premise extends neutral closure through \(16h\), with the charged ranges already stated for the opposite reduction. Each row still has exactly its two original top dual insertions. The enlarged range and any additional canonical coefficient clearing are part of the retained datum.

There is a sharp actual obstruction to deleting one of the new rows. Formula (42) gives

\[
\varepsilon_0(s_{g,i})
=D\,\mathbf1_{i\ge g}
\binom{N+i-g-1}{i-g}.
\]

The exact [paired-source vacuum calculation](charged-paired-source-tuple.md#exact-vacuum-row) then proves

\[
\boxed{\varepsilon_0(\Delta_h)=D^2,\qquad
\varepsilon_0(\Delta_N)=0.}
\tag{49}
\]

Both physical-square states have positive weight. Thus, whenever \(D\ne0\), \(\Delta_h\) is a nonzero actual state and cannot be removed by neutral higher-circle or divided-translation relations, all of which have zero vacuum augmentation. At a normalization where \(cD\) is a unit it also survives their residue-prime span. This is a specific obstruction to the proposed labelwise replacement \(\mathsf Q_h(q)\rightsquigarrow F_0\), not an obstruction to all mixed relations in the full tuple.

The companion exterior row must remain even at this constant-label specialization. With the paired-source notation \(d_a=\dim U_a\), \(\alpha_a=\operatorname{Tr}_{U_a}r\), its exact calculation is
\(\mathcal P_{\rm vac}+2\Psi_{\rm vac}=D\sum_{a+b=N}d_a\alpha_b\), with \(\mathcal O_{\rm vac}=0\) and the explicit integral \(\Psi_{\rm vac}\) retained there. Neither (49) nor the positivity of \(F_0,F_-\) permits discarding that secondary source.

## Finite augmented extraction

The concrete complete carrier is (48), with coefficients (13), (19), (21), (25), and (44), the actual compiler and comparison rows in (37)–(39), and every fixed original source record. All coefficient sums are formed in this whole tuple before extraction. The six-row integer change acts as the identity on the quadratic exterior and source-record rows.

Consequently any finite integral coefficient-span extractor for the entire fractional parameter carrier applies to this tuple with exactly the same scalar coefficients. Its output is the combined tuple, not independently vanishing assertions about its summands. If an additional relation between its evaluated coordinates is used, that relation needs an explicit exact column in the carrier.

For the [augmented source Bockstein test](ramified-source-bockstein-certificate.md#retaining-the-original-source-record), keep the actual matrix

\[
\widehat d=
\begin{pmatrix}d&0\\S&\Pi_{\rm src}\end{pmatrix}.
\tag{50}
\]

The state component contains the retained outputs above. The lower component records the actual old coevaluation, marked, endpoint, and secondary returns of every supplied column at their original clearings. The comparisons (29) and (46) change target coordinates and the corresponding column coordinates by the same integral invertible matrix; they change no original record. They therefore preserve the exact residue-cycle lifting problem once this common actual carrier and its integral normalization are supplied. The [joint fractional carrier](joint-fractional-source-carrier.md) applies its single coefficient extractor to these augmented rows; no phase or marked record is tested after being detached from the complete coefficient tuple.

This does not construct a primitive circle witness for the target. In particular, a witness for the row \(\mathfrak S\) alone leaves \(R_0,R_-\), the two placements of \(Y\), and all complementary rows in (38). The already established actual lower-grade detector in [the selected-square boundary](charged-selected-square-state.md#primitive-ward-source-boundary) proves that \(R_0\) cannot universally be deleted as a state: on that accepted target, \(W\) annihilates \(U_2\) while \(F_0\) does not. The new formulas compute the complete correction rather than repeating that detector as a substitute for the comparison.

The new finite checks compared the compact opposite-square coefficient (18) with its direct higher-product expansion in 2,114 cases, checked all four reflected crossing terms and their output weights in 1,568 cases, and checked the four coevaluation contraction patterns in (22)–(23) in 840 integer matrix instances. A further 860 checks verified the new compiler-kernel vacuum coefficient and state support, including the two outputs in (49); both displayed coordinate changes were checked against their integral inverses. These checks concern the new coefficient and index bookkeeping. The proofs above are valid for arbitrary \(h\); no unchanged theorem or VOA-family divisibility was audited.

The resulting interface is the explicit common numerator table, the exact six-row source change (46), and the complete tuple (48), with both dyadic evaluations (38) and (47) retained. A physical circle witness or surviving detector for that full augmented tuple, at its original state and source clearings, remains to be constructed.
