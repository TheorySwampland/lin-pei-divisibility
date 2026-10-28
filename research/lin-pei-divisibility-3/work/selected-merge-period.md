# The original repeated-label period

Research date: 2026-10-28. This note computes the actual repeated-label current using the accepted passive matrix-element maps through degree two in [the tensor sphere source](flip-period-tensor-source.md). The unit [ENTRY.md](../ENTRY.md) was reread in full for the thirteenth batch. Original duals, the physical antisymmetric pairing factor two, the full mode \(A=a_m\), and its double-mode contact are retained. No integral Künneth theorem is assumed. These are author derivations awaiting independent review.

## The actual current and its extension defect

Let \(a\in S_h\), let \(A=a_m\) have positive degree \(d=h-m-1\), and take \(v_1,v_2\in S_q\), \(\varphi\in S_p^\vee\), with \(p=q+d\). Put
\[
\chi=\varphi A,\qquad\rho=\varphi A^2,\qquad
X=j(v_1\wedge v_2)=v_1\otimes v_2-v_2\otimes v_1,
\qquad\alpha=\Delta a.
\]
The original negative-flip current and its ordered tensor lift are
\[
\Gamma_{\mathrm{merge}}=[\Delta a;m;\varphi\wedge\chi;v_1\wedge v_2],
\qquad I=[\alpha;m;\varphi\otimes\chi;X].
\tag{1}
\]
The original lower contact is \(\mathcal K_{\mathrm{merge}}=(\varphi\wedge\rho)\otimes(v_1\wedge v_2)\). The dual extension defect is the actual symmetric functional \(-\chi\otimes\chi\); it has not been discarded after \(\chi\wedge\chi=0\).

Let \(\mathsf H\) be the full tensor-VOA creator. The corrected natural-current cycle is exactly
\[
Z=I-\mathsf H(dI),\qquad dZ=0.
\tag{2}
\]
The term \(\mathsf H(dI)\) includes both \(\mathcal K_{\mathrm{merge}}\) and the creator of the symmetric extension defect.

## The exact passive projections

Define the original scalars and states
\[
t_i=\chi(v_i),\qquad s_i=\varphi(T^{[d]}v_i),\qquad
w=t_2v_1-t_1v_2,\qquad u=s_2v_1-s_1v_2.
\tag{3}
\]
The accepted passive chain maps give the following exact one-chain identities:
\[
\boxed{
r_LZ=[a;m;\varphi;w]
-\mathsf H_S\bigl(d[a;m;\varphi;w]\bigr),}
\tag{4}
\]
and
\[
\boxed{
r_RZ=-[\mathbf1;-1;\chi;w]
+Q(Au,d-1;\chi)-Q(u,d-1;\rho).}
\tag{5}
\]
Here \(Q(c,j;\psi)=[c;j;\psi;\mathbf1]\), and \(\mathsf H_S\) is the original single-factor creator. The unit-current term in (5) has its actual diagonal-pole primitive. The final term retains the full \(\varphi A^2\) path on \(S_{q-d}\); replacing \(A\) by its finite block \(S_q\to S_p\) would erase it.

To obtain (4)–(5), split the current into \(a^L\) and \(a^R\), and apply the passive map to every term of \(dI\) before applying the creator. In particular,
\[
dI=(\varphi\otimes\chi)\otimes\alpha_mX
-(\chi\otimes\chi+\varphi\otimes\rho)\otimes X.
\tag{6}
\]
The creator projection has contributions from the passive creation coefficient \(T^{[d]}v_i\), which are exactly the scalars \(s_i\) in (3). Formula (5) would be incorrect if either the \(\rho\)-term or the symmetric tensor \(\chi\otimes\chi\) were omitted.

Let \(o_{\mathrm{merge}}=(\tau-1)Z\). Equations (4)–(5) determine both factor projections of its class, since \(r_R=r_L\tau\). They do not determine its interaction-kernel component. The following calculation gives that component on the original source.

## The complete weight-two representative

Assume \(a\in S_2\). Positive mode degree means \(m\le0\) and
\[
d=1-m\ge1.
\]
Put
\[
S=\varphi\otimes\chi+\chi\otimes\varphi,
\qquad
c_r=(-1)^r\binom mr,
\]
\[
\beta_r=\varphi a_{m-r}\in S_{q-r}^\vee,
\qquad
\gamma_r=\chi a_{m-r}\in S_{q-d-r}^\vee,
\]
\[
\Psi_r=\beta_r\otimes\chi+\chi\otimes\beta_r
+\varphi\otimes\gamma_r+\gamma_r\otimes\varphi.
\tag{7}
\]
A functional on a negative grade is zero. At \(m=0\), all \(c_r\), \(r\ge1\), are zero. At \(m<0\), \(c_r=\binom{d+r-2}{r}\). These are the original integral Hasse coefficients.

The accepted endpoint-moving chain is
\[
\mathcal B_s=\frac{(z_1-z_2)^m}{z_2}\,
\alpha\otimes X\otimes(\varphi\otimes\chi)\otimes\mathbf1_{\mathcal T}.
\]
Its full residue calculation gives
\[
o_{\mathrm{merge}}=d_2((\tau-1)\mathcal B_s)+\mathfrak V_{\mathrm{merge}}.
\tag{8}
\]
For the present weight-two source, the entire vacuum-right representative simplifies to
\[
\boxed{
\mathfrak V_{\mathrm{merge}}
=\sum_{r=1}^{q}c_rQ(X,r-1;\Psi_r)
+(-1)^dQ(\Delta a,0;\Lambda_d),}
\tag{9}
\]
where
\[
\Lambda_d=S X_{-d}
=\ell_d\otimes\varphi_0-\varphi_0\otimes\ell_d,
\qquad
\boxed{\ell_d=(\varphi w_{-d}+\chi u_0)|_{S_1}.}
\tag{10}
\]
Indeed, the second endpoint family of the general formula has dual grade \(1-r\). Its \(r\ge2\) terms have negative grade, and its \(r=1\) term is a flip-odd functional on the rank-one tensor vacuum grade, hence zero. Its \(r=0\) term is (10). The first endpoint family gives exactly the four original dual components in (7). No mode was projected to a finite block before composing it.

The passive maps now give exact identities of vacuum-right cycles:
\[
\boxed{r_L\mathfrak V_{\mathrm{merge}}=\Theta_{\mathrm{merge}},
\qquad r_R\mathfrak V_{\mathrm{merge}}=-\Theta_{\mathrm{merge}},}
\tag{11}
\]
with the explicit single-factor period
\[
\boxed{
\begin{aligned}
\Theta_{\mathrm{merge}}={}&
\sum_{r=1}^{q}c_r\left(
Q(w,r-1;\beta_r)
+Q(u,r+d-1;\gamma_r)\right)\\
&+(-1)^dQ(a,0;\ell_d).
\end{aligned}}
\tag{12}
\]
The \(T^{[d]}\)-coefficients in \(u\), the full \(A^2\)-contact in (6), and the generalized binomial coefficients in (7) all retain their original normalization. This is the factor period of the displayed merge source; it is not identified with a selected scalar coefficient or a separately weighted holomorphic period.

## The actual interaction-kernel cycle

The product current in (9) has an integral normal-product comparison. Write \(v^L=v\otimes\mathbf1\) and \(v^R=\mathbf1\otimes v\), and set
\[
\mathcal C_r=\frac{z_2^{r-1}}{z_1-z_2}\,
v_1^L\otimes v_2^R\otimes\Psi_r\otimes\mathbf1_{\mathcal T}.
\tag{13}
\]
The inter-factor singular OPE is zero, but the diagonal-pole kernel retains the normal-product collision. The full five-residue formula gives
\[
d_2\mathcal C_r=-Q(v_1\otimes v_2,r-1;\Psi_r)+E_r,
\]
\[
\begin{aligned}
E_r={}&\sum_{j\ge0}
Q(v_2^R,r+j-1;\Psi_r(v_1^L)_{-j-1})\\
&+\sum_{j\ge0}
Q(v_1^L,j;\Psi_r(v_2^R)_{r-j-2}).
\end{aligned}
\tag{14}
\]
The two state-endpoint families vanish by the original nonnegative vacuum modes. Both dual-endpoint families in (14) remain.

The terms with passive dual grade zero in (14) are exactly
\[
\begin{aligned}
E_{r,0}={}&\iota_L\left(t_2Q(v_1,r-1;\beta_r)
+s_2Q(v_1,r+d-1;\gamma_r)\right)\\
&+\iota_R\left(t_1Q(v_2,r-1;\beta_r)
+s_1Q(v_2,r+d-1;\gamma_r)\right).
\end{aligned}
\tag{15}
\]
The complete positive-passive-grade remainder is the following finite three-family cycle:
\[
\boxed{
\begin{aligned}
K_r={}&\sum_{j=0}^{d-1}
Q(v_2^R,r+j-1;
(\varphi\circ(v_1)_{-j-1})\otimes\gamma_r)\\
&+\sum_{j=0}^{r-2}
Q(v_1^L,j;
\beta_r\otimes(\chi\circ(v_2)_{r-j-2}))\\
&+\sum_{j=0}^{d+r-2}
Q(v_1^L,j;
\gamma_r\otimes(\varphi\circ(v_2)_{r-j-2})).
\end{aligned}}
\tag{16}
\]
An upper bound below zero means the sum is empty. The passive dual grades in these three families are respectively
\[
d-j,\qquad r-j-1,\qquad d+r-j-1,
\tag{17}
\]
all strictly positive. Therefore \(r_LK_r=r_RK_r=0\) as actual vacuum-right chains, not merely after tracing.

For the weight-one dual in (10), the actual passive Euler cell
\[
E_{\ell}=z_1\omega^R\otimes a^L
\otimes(\varphi_0\otimes\ell_d)\otimes\mathbf1_{\mathcal T}
\]
has
\[
d_2E_{\ell}=Q(a^L,0;\varphi_0\otimes\ell_d).
\tag{18}
\]
Combining all five-residue comparisons gives the exact decomposition
\[
\boxed{
\mathfrak V_{\mathrm{merge}}
=(\iota_L-\iota_R)\Theta_{\mathrm{merge}}
+d_2P_{\mathrm{odd}}
+(1-\tau)K_{\mathrm{cross}},}
\tag{19}
\]
where
\[
\boxed{
P_{\mathrm{odd}}=-(1-\tau)
\left(\sum_{r=1}^{q}c_r\mathcal C_r+(-1)^dE_{\ell}\right),
\qquad
K_{\mathrm{cross}}=\sum_{r=1}^{q}c_rK_r.}
\tag{20}
\]
In particular \(NP_{\mathrm{odd}}=0\) literally. The remaining term is a specified class in the actual \(K_{\mathrm{int}}=\ker(r_L,r_R)\) of the accepted tensor source. Equations (16)–(20) compute it without an integral Künneth assumption. Neither the zero projections nor the zero norm of \((1-\tau)K_{\mathrm{cross}}\) prove that it has an integral primitive.

## A strict primitive for the low interaction degree

Every term in (16) is a crossed-dual vacuum-right cycle. For a left-factor current, write it as
\[
Q(g^L,j;\zeta_a\otimes\eta_b),\qquad
a+b=\operatorname{wt}(g)-j-1,\qquad b>0.
\]
Its actual passive Euler cell has all five residues and satisfies
\[
\boxed{
d_2\left(z_1z_2^j\omega^R\otimes g^L
\otimes(\zeta_a\otimes\eta_b)\otimes\mathbf1_{\mathcal T}\right)
=b\,Q(g^L,j;\zeta_a\otimes\eta_b).}
\tag{21}
\]
The right-factor version is its flip. Thus terms with unit passive grade have an integral primitive. A nonunit passive grade is retained unless a further actual residue identity supplies the primitive.

For the current weights occurring when the original endpoint grade is \(q\le3\), this further identity is sufficient. The only positive nonunit passive grade is \(b=2\), and then necessarily \(q=3\), \(j=0\), and \(a=0\). The complete active translation residue gives
\[
\boxed{
d_2\left(z_2\omega^L\otimes g^L
\otimes(\varphi_0\otimes\eta_2)\otimes\mathbf1_{\mathcal T}\right)
=Q(g^L,0;\varphi_0\otimes\eta_2),
\qquad g\in S_3.}
\tag{22}
\]
Its collision is \(-Q(Tg^L,1;-)\), converted to the displayed term by the full Hasse relation. The two zero endpoints vanish by creation; the infinity endpoints contain \(\varphi_0T\) and \(\varphi_0g_1\), both zero on their actual grades. Thus (22) divides no nonunit.

It follows that, for \(q\le3\), every term of \(K_{\mathrm{cross}}\) has a specified integral primitive obtained from (21) or (22), with its original coefficient \(c_r\). Let their finite sum be \(R_{\mathrm{cross}}\). Then
\[
d_2R_{\mathrm{cross}}=K_{\mathrm{cross}},\qquad
\widetilde P_{\mathrm{odd}}
=P_{\mathrm{odd}}+(1-\tau)R_{\mathrm{cross}},
\qquad N\widetilde P_{\mathrm{odd}}=0.
\tag{23}
\]
For \(m=0\), the stronger statement \(K_{\mathrm{cross}}=0\) holds for every \(q\), because all \(c_r\), \(r\ge1\), vanish. In that case one can take \(R_{\mathrm{cross}}=0\), and
\[
\Theta_{\mathrm{merge}}=-Q(a,0;\ell_1),\qquad
\widetilde P_{\mathrm{odd}}=(1-\tau)E_\ell.
\tag{24}
\]
In particular, if this displayed weight-one functional is zero, the actual merge obstruction has a complete strict flip-odd primitive without a remaining factor period.

Whenever either \(m=0\) or \(q\le3\), the full source reduction is therefore
\[
\boxed{
\mathfrak V_{\mathrm{merge}}
=(\iota_L-\iota_R)\Theta_{\mathrm{merge}}
+d_2\widetilde P_{\mathrm{odd}},
\qquad N\widetilde P_{\mathrm{odd}}=0.}
\tag{25}
\]
The accepted factor retraction through degree two proves the exact equivalence
\[
\boxed{[\mathfrak V_{\mathrm{merge}}]=0
\iff[\Theta_{\mathrm{merge}}]=0}
\tag{26}
\]
on this stated source. No vanishing of the whole \(K_{\mathrm{int}}\) is used: the particular interaction representative has been filled by the actual cells (21)–(22).

If an original single-factor two-chain \(Y\) satisfies \(d_2Y=\Theta_{\mathrm{merge}}\), the corresponding natural-current correction is the actual finite chain
\[
\boxed{
X_{\mathrm{merge}}
=(\tau-1)\mathcal B_s
+\widetilde P_{\mathrm{odd}}
+(\iota_L-\iota_R)Y,
\qquad
d_2X_{\mathrm{merge}}=(\tau-1)Z,
\qquad NX_{\mathrm{merge}}=0.}
\tag{27}
\]
This keeps the original repeated-label current, its \(\varphi A^2\) contact, and the creator of \(-\chi\otimes\chi\). On this source there is no additional norm obstruction after the indicated single-factor filling. Equation (27) does not assert that the remaining factor period always has such a filling.

## The remaining higher interaction

For larger endpoint grade, (16) is a finite explicit representative of the remaining interaction. Its odd passive-degree terms can be filled by (21) over the dyadic coefficient ring, and further terms can be simplified by actual active translation residues. This does not remove every nonunit term.

For example, the first crossed current type not eliminated by the preceding low-weight argument is
\[
Q(g^L,1;\varphi_0\otimes\eta_2),\qquad
g\in S_4,\quad\eta_2\in S_2^\vee.
\tag{28}
\]
Both the passive Euler cell and the full active translation cell give an actual annihilator two:
\[
\begin{aligned}
d_2\left(z_1z_2\omega^R\otimes g^L
\otimes(\varphi_0\otimes\eta_2)\otimes\mathbf1_{\mathcal T}\right)
&=2Q(g^L,1;\varphi_0\otimes\eta_2),\\
d_2\left(z_2^2\omega^L\otimes g^L
\otimes(\varphi_0\otimes\eta_2)\otimes\mathbf1_{\mathcal T}\right)
&=2Q(g^L,1;\varphi_0\otimes\eta_2).
\end{aligned}
\tag{29}
\]
No inverse to two is used. The actual coefficient of this type is determined by the complete three families (16), and additional state collisions may cancel it. No nonzero surviving class is claimed. What remains established for arbitrary \(q\) is the exact decomposition (19), with the specified \((1-\tau)K_{\mathrm{cross}}\) retained. Filling only the passive projections does not fill this interaction term.

The complete result is the exact general projection (4)–(5), the weight-two factor period (12), the explicit interaction representative (16), and the strict collision/merge primitive (27) in its stated range. The selected creator-cap weighting and the filling of separately weighted single-factor periods are not changed by this calculation. All physical dual and norm normalizations are the original ones.
