# Charged selected square state

Author derivation, 2026-10-27, batch 44, continuing from `6566892`. The [entry](../ENTRY.md) and current next step were read in full. Both blocks of the complete selected square have explicit neutral state representatives. A finite Borcherds crossing, followed by two separate symmetries of the original reflected coevaluation, removes every charged reflection label from the opposite-top representative. Its final formula uses only the original positive and negative states, their opposite-charge products, and reflection on neutral states.

This is an exact equality of states, stronger than a selected trace identity. Its integrality requires the actual finite three-sector state maps used in the formula; a bound for the selected operator alone does not supply that premise. The full original reflection defect and secondary exterior term remain. An actual lower-grade action also separates these selected square sources from the primitive Ward square source.

## Complete selected source

Use the actual magnetic extension and involution

\[
A=\bigoplus_{c\in\mathbb Z/m}P^c,\qquad P^0=U,
\qquad \sigma|_U=r,\qquad \sigma^2=1,
\]

and put

\[
h=nm,\qquad N=2h,\qquad p=N-1,\qquad
\epsilon=(-1)^h,\qquad H=P^+_h,\qquad D=\dim H.
\tag{1}
\]

Every nonzero charge starts at weight \(h\). Retain the original primary top states \(u_i\in H\), \(v^i\in P^-_h\), with \(B(u_i,v^j)=\delta_{ij}\). Define the unshortened states

\[
\begin{aligned}
\Phi
&=\epsilon\sum_i\sum_{\ell=0}^{N-2}
\binom p\ell(v^i)_\ell u_i\in U,\\
\Theta_2
&=-\epsilon\sum_i\sum_{\ell=0}^{h-1}
\binom p\ell(\sigma v^i)_\ell u_i\in P^2.
\end{aligned}
\tag{2}
\]

Thus \(\Phi\) contains every positive-weight component of the neutral singular Casimir, and \(\Theta_2\) contains the entire same-charge part. The trace-only Ward shortening is not made in (2).

For a homogeneous state \(a\) of weight \(d\), use the actual product

\[
a*_h b
=\sum_{s=0}^{h}\sum_{z=0}^{d+h}
(-1)^s\binom{h+s}{s}\binom{d+h}{z}
a_{z-h-s-1}b.
\tag{3}
\]

The [finite higher-Zhu action proof](charged-primitive-state-source.md#finite-product-on-the-selected-grade) gives

\[
o(a*_h b)|_{E_h}=o(a)o(b)|_{E_h},
\qquad E_h=\bigoplus_{a=0}^{h}A_a,
\tag{4}
\]

componentwise for inhomogeneous states. Let \(T_0,T_-\) be the two blocks of the original [selected operator](charged-single-grade-return.md#selected-two-block-alternative). The exact unshortened commutator, including its reverse rank-one term, gives

\[
\begin{aligned}
T_0&=r\,o(\Phi)|_{U_h},\\
T_-&=\sigma\,o(\Theta_2)|_{P^-_h}
=-\epsilon\sum_i(v^i)_p r(u_i)_{-1}+I_{P^-_h}.
\end{aligned}
\tag{5}
\]

The reflection in the last expression still acts on the intermediate neutral grade \(U_N\). In particular, the identity term is included in the state action; it is not subsequently discarded. Define

\[
\boxed{
F_0=(r\Phi)*_h\Phi,\qquad
F_-=(\sigma\Theta_2)*_h\Theta_2.}
\tag{6}
\]

Both states are neutral, and (4) proves

\[
\boxed{
o(F_0)|_{U_h}=T_0^2,\qquad
o(F_-)|_{P^-_h}=T_-^2.}
\tag{7}
\]

The weights of \(F_0\) lie between \(1\) and \(6h-2\); those of \(F_-\) lie between \(h\) and \(6h-2\). Some components may vanish. These bounds follow from (2) and (3), without a primary projection of either fused input.

## Symmetric coevaluation

The invariant form and the actual involution give the two tensor identities

\[
\boxed{
\sum_i v^i\otimes\sigma u_i
=\sum_i\sigma u_i\otimes v^i,
\qquad
\sum_j u_j\otimes\sigma v^j
=\sum_j\sigma v^j\otimes u_j.}
\tag{8}
\]

For example, the first tensor is the coevaluation of the symmetric form \((x,y)\mapsto B(\sigma x,y)\) on \(P^-_h\). Its duality follows from \(B(\sigma v^j,\sigma u_i)=\delta_{ij}\). The second identity is the analogous statement on \(H\).

Equations (8) are identities over the characteristic-zero field. Their use below does not assume that \(\sigma\) preserves either chosen charged lattice: after the crossing, all charged reflection labels disappear from the final state formula. No additional inverse Gram matrix is introduced.

## Finite neutral crossing

For \(0\leq\ell,t\leq h-1\) and any integer \(k\), define the following literal neutral state:

\[
\boxed{
\begin{aligned}
\mathcal N_{\ell,t,k}
={}&\sum_{i,j}\sum_{b=0}^{\ell}(-1)^b\binom\ell b
\Bigg[
(v^i)_{\ell-b}(u_j)_t
 r\bigl((u_i)_{k+b}v^j\bigr)\\
&+\sum_{q=0}^{N-1}\binom{k+b}{q}
(v^i)_{\ell-b}
 \bigl(r((u_i)_qv^j)\bigr)_{k+b+t-q}u_j\\
&-(-1)^\ell
(v^i)_{\ell+k-b}(u_j)_t
 r\bigl((u_i)_b v^j\bigr)\\
&-(-1)^\ell\sum_{q=0}^{N-1}\binom bq
(v^i)_{\ell+k-b}
 \bigl(r((u_i)_qv^j)\bigr)_{b+t-q}u_j
\Bigg].
\end{aligned}}
\tag{9}
\]

Generalized binomial coefficients are used when \(k+b<0\); they are integers. Every displayed source path uses neutral or opposite-charge products. In the first and third lines, a neutral state is acted on by a positive top state and then by a negative top state. In the second and fourth lines, a neutral state acts on a positive top state before the negative state acts. Neutral reflection is kept at its indicated intermediate placement.

The exact contracted crossing is

\[
\boxed{
\sum_{i,j}
\bigl((v^i)_\ell\sigma u_i\bigr)_k
\bigl((u_j)_t\sigma v^j\bigr)
=\mathcal N_{\ell,t,k}.}
\tag{10}
\]

To prove it, temporarily write \(a=v^i,b'=\sigma u_i,c=u_j,d'=\sigma v^j\). The finite iterate and two ordinary mode commutators give

\[
\begin{aligned}
(a_\ell b')_k(c_t d')
={}&\sum_{b=0}^{\ell}(-1)^b\binom\ell b
\Bigg[
a_{\ell-b}c_t(b'_{k+b}d')\\
&+\sum_{q=0}^{N-1}\binom{k+b}{q}
a_{\ell-b}(b'_q c)_{k+b+t-q}d'\\
&-(-1)^\ell b'_{\ell+k-b}c_t(a_b d')\\
&-(-1)^\ell\sum_{q=0}^{N-1}\binom bq
b'_{\ell+k-b}(a_qc)_{b+t-q}d'
\Bigg].
\end{aligned}
\tag{11}
\]

The commutator sums stop at \(N-1\) by nonnegative weight. Now sum over both original coevaluations. Leave the first line unchanged; interchange \(c,d'\) in the second line, interchange \(a,b'\) in the third, and make both interchanges in the fourth. Each interchange is justified separately by (8). Every inner reflected pair is then

\[
(\sigma u_i)_q(\sigma v^j)=r((u_i)_qv^j),
\]

which proves (9)–(10). In particular, dropping either of the two commutator lines before the tensor interchanges would lose part of the neutral source. No trace is taken in this proof, and no mark is cycled through a creation map.

## Neutral representative of the opposite square

Put \(d_\ell=N-\ell-1\). Expanding (6) with (3), and using the second symmetry in (8) for its right input, gives the exact state identity

\[
\boxed{
\begin{aligned}
F_-
={}&\sum_{\ell,t=0}^{h-1}
\binom p\ell\binom pt
\sum_{s=0}^{h}\sum_{z=0}^{d_\ell+h}
(-1)^s\binom{h+s}{s}\binom{d_\ell+h}{z}
\mathcal N_{\ell,t,z-h-s-1}.
\end{aligned}}
\tag{12}
\]

There is no leftover same-charge state in the right side. All higher neutral outputs are retained: for example, \((u_i)_{k+b}v^j\) in (9) can have weight as high as \(4h\). Thus (12) is not obtained by keeping only a singular low-weight part of the crossed source.

The homogeneous weight of each summand in (12) is

\[
5h-\ell-t+s-z-2,
\tag{13}
\]

which lies between \(h\) and \(6h-2\). All intermediate states in (9) for these indices have weight at most \(6h-2\). Formula (12) therefore needs only a finite set of actual three-sector state maps, although that set is larger than the two selected operator paths in (5).

## Conductor and complete return

Let \(L_0\subset U\) be a neutral vertex lattice stable under \(r\), and let \(L_\pm\) be charged lattices. Suppose that the literal neutral module actions and opposite-charge state products in both orientations preserve these lattices at the finite weights occurring in (2), (3), and (9)–(12). Choose \(u_i\in L_+\) and a common scalar \(c\) with \(cv^i\in L_-\).

Every term of \(\Phi\) has one original dual insertion. Every term of (9) has exactly two, namely \(v^i,v^j\). Integer coefficients and neutral reflection therefore prove

\[
\boxed{c\Phi\in L_0,\qquad c^2F_0,c^2F_-\in L_0.}
\tag{14}
\]

This conclusion does not require an integral charged action of \(\sigma\), an integral charge-two state lattice, or a third coevaluation. A full reflection-stable magnetic vertex order also supplies the premise. Conversely, the weaker statement \(cT_{\mathrm{sel}}\in\operatorname{End}(U_h\oplus P^-_h)\) does not imply (14); the state maps used in (12) must themselves be supplied.

Keep the complete original \(\Xi\), \(\Omega\), and the selected \(q,V\) from [the single-grade identity](charged-single-grade-return.md#selected-two-block-alternative). Substitution of (7), and then (12), yields

\[
\boxed{
\begin{aligned}
\frac{E_0}{m}
={}&\operatorname{Tr}_{U_h}o(F_0)
 +\operatorname{Tr}_{P^-_h}o(F_-)
 +\Xi+V^2\\
&+2\bigl(\Omega+e_2(T_{\mathrm{sel}})+Vq\bigr).
\end{aligned}}
\tag{15}
\]

In particular, (15) still contains every original positive-level partner and second-grade endpoint inside \(\Xi\). Their general commutator has its own retained reverse operator, as in [the positive-level formula](charged-marked-borcherds-return.md#positive-level-partner); (5) is not substituted on those other grades. The elementary-symmetric term remains the exterior correction of the actual two-block selected operator.

Because (10) and (12) are state equalities, a prescribed endomorphism inserted after \(o(F_-)\) on \(P^-_h\) can be retained there throughout. The argument does not move such an insertion through an intermediate neutral state, replace its bilinear adjoint, or identify it with a free charged index. The original tensor-Gram conductor and the state-map conductor in (14) also remain distinct until their actual source orders are compared.

## Primitive Ward source boundary

The primitive [Ward square state](charged-primitive-state-source.md#primitive-neutral-source)

\[
\theta_h=\epsilon\sum_i v^i*_h u_i,
\qquad F_h=\theta_h*_h\theta_h
\tag{16}
\]

represents \(M_h^2\), not \(T_0^2\). The distinction can be detected on an actual lower magnetic grade. Suppose first that \(V_1=0\) and \(V_2=K\omega_V\). Then \(U_2=K\omega_A\), \(r|_{U_2}=1\), and \(c_A=24h\). Define

\[
C_s=\epsilon\sum_i(v^i)_{N-s-1}u_i.
\]

The invariant form gives

\[
C_1=0,\qquad B(C_2,\omega_A)=hD,
\qquad C_2=\frac D{12}\omega_A.
\tag{17}
\]

Let \(A_\Phi=o(\Phi)\). For every primary top state \(u\), skew symmetry gives

\[
u_{-1}\omega_A=L_{-2}u+\left(\frac h2-1\right)T^2u.
\tag{18}
\]

Using \([v_p,L_{-2}]=(3h-2)v_{p-2}\) and \([v_p,T]=p v_{p-1}\), then subtracting the vacuum term in (5), gives the full identity

\[
A_\Phi\omega_A
=a_h C_2+(h-2)p\,TC_1,
\qquad
a_h=(3h-2)+(h-2)(2h-1)(h-1).
\tag{19}
\]

For \(h>2\), the reverse high-mode path from \(U_2\) is zero by the charged gap. Equations (17)–(19), followed by (4), imply

\[
\boxed{
o(F_0)\omega_A
=\left(\frac{a_hD}{12}\right)^2\omega_A\ne0.}
\tag{20}
\]

Here \(a_h>0\) for \(h>2\). The conformal-line hypothesis is realized by the accepted [one-dimensional weight-two construction](../../lin-pei-divisibility/work/one-dimensional-weight-two-voa.md#result), which establishes an actual strongly rational holomorphic target with \(n=2^{10414}\). Its existence is used as an inherited result; its construction and divisibility are not rechecked. In that target \(D=\dim V_n>0\): the Virasoro vector \(L_{-n}\mathbf1\) is nonzero, since its pairing with \(L_n\) is \(c_V(n^3-n)/12\ne0\).

In contrast, the states \(\theta_h,F_h,X_h,Y_h\) from the primitive source note act as zero on \(U_2\). Each corresponding zero-mode word has a rightmost charged zero mode landing in \(P^+_2=0\). Thus, for this actual target,

\[
\boxed{[F_0]\ne[F_h]\quad\text{in }A_h(A).}
\tag{21}
\]

The same lower-grade action separates \(F_0\) from \(X_h+Y_h\). Consequently the source for \(F_h-X_h-Y_h\) cannot simply replace the full selected source in (15). Equation (21) concerns the magnetic higher-Zhu class; it does not rule out a distinct comparison on the selected grade, a physical tensor-circle relation with further terms, or cancellation in the complete original defect.

## Retained top fusion

The new [higher associator witness](charged-higher-associator-source.md#retained-charge-two-source) contains the labelled top/top circle

\[
\gamma_h\sum_{i,j}
\mathsf C_{h,0}\bigl(\mu_-(v^i,v^j),\mu_+(u_i,u_j)\bigr),
\quad
\mu_\pm(a,b)=a_{h-1}b,
\tag{22}
\]

where \(\gamma_h=\mathsf M_h(\mathsf M_h-\epsilon)\) and \(\mathsf M_h=\binom{2h+1}{h}\). Its \(6\)-divisibility and the retained half belong to that explicit source coefficient.

The top/top part of the selected state (6) has a different labelled contraction:

\[
\binom p{h-1}^{\!2}\,\kappa_-*_h\kappa_+,
\qquad
\kappa_-=\sum_i\mu_-(v^i,\sigma u_i),
\quad
\kappa_+=\sum_j\mu_+(u_j,\sigma v^j).
\tag{23}
\]

When \(h\) is odd, \(\mu_\pm\) are alternating by the charged gap, while both coevaluations in (8) are symmetric. Hence \(\kappa_\pm=0\), although the full exterior contraction in (22) is still retained. This is the established [lowest same-charge boundary](charged-four-top-crossing.md#lowest-same-charge-casimir-component), now at its precise placement in the selected state.

Neither (22) nor (23) identifies a source with \(e_2(T_{\mathrm{sel}})\) or the Ward exterior coefficient \(\Psi_W\). Those are contractions on their specified exterior spaces, including the original reflection marks and grade selectors. The full identities (12) and (15) retain the higher source components needed for any such comparison. In particular, an even coefficient in (22) is not a justification for discarding that source in a modulo-four calculation.

The new result is the literal neutral three-sector representative (12) for the entire opposite-top square, together with (6), (7), and the actual source distinction (21). Constructing a physical tensor-circle witness for the complete combination in (15), with its original source order and all positive partners, remains open.
